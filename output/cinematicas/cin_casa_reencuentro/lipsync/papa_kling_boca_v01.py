"""Sincroniza la boca de Papá (clip de Kling) con su voz, reusando bocas del mismo clip.

Uso: python papa_kling_boca_v01.py <dir_cuadros> <seguir.json> <voz.wav> <dir_salida> <informe.json>
Para cada cuadro t se elige con Viterbi un cuadro fuente s (pose parecida, apertura pedida por la
voz) y se pega su boca y mentón, alineados con ECC, dentro de una elipse difuminada. Nunca se
funden cuadros enteros.
"""
import sys, json
from pathlib import Path
import numpy as np, cv2
from scipy.io import wavfile

dcu, fseg, fvoz, dsal, finf = sys.argv[1:6]
dsal = Path(dsal); dsal.mkdir(parents=True, exist_ok=True)
S = json.load(open(fseg)); fs = [Path(dcu) / n for n in S['cuadros']]; N = len(fs)
W = [np.array(w, np.float32) for w in S['W']]
osc = np.array(S['oscuro_boca'], float)
FPS = 24
CERRADA, ABIERTA = 300.0, 720.0
ab = np.clip((osc - CERRADA) / (ABIERTA - CERRADA), 0, 1)

# --- voz -> apertura objetivo por cuadro
sr, y = wavfile.read(fvoz); y = y.astype(np.float64) / (32768.0 if y.dtype == np.int16 else 1.0); y = y if y.ndim == 1 else y.mean(1)
dbs = np.full(N, -120.0)
for t in range(N):
    a, b = int(t / FPS * sr), int((t + 1) / FPS * sr)
    seg = y[a:b]
    if len(seg): dbs[t] = 20 * np.log10(np.sqrt((seg ** 2).mean()) + 1e-9)
# volumen relativo a cada frase: máximo de los ±0,5 s; 14 dB por debajo del máximo = boca cerrada
loc = np.array([dbs[max(0, t - 12):t + 13].max() for t in range(N)])
obj = np.clip((dbs - (loc - 14)) / 14, 0, 1)
obj[dbs < -38] = 0
# siseos (s, sh): mucha energía arriba de 3 kHz -> dientes juntos, boca apenas abierta
for t in range(N):
    seg = y[int(t / FPS * sr):int((t + 1) / FPS * sr)]
    if len(seg) < 64: continue
    F = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))) ** 2; f = np.fft.rfftfreq(len(seg), 1 / sr)
    if F[f > 3000].sum() / (F.sum() + 1e-12) > 0.5:
        obj[t] = min(obj[t], 0.15)

# --- cuadros enderezados al sistema del cuadro 1
def enderezar(i, img):
    return cv2.warpAffine(img, W[i], (img.shape[1], img.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
imgs = [cv2.imread(str(p)) for p in fs]
x0, y0, x1, y1 = S['CARA']
caras = np.stack([cv2.cvtColor(enderezar(i, im), cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1].astype(np.float32) for i, im in enumerate(imgs)])
pose = np.zeros((N, N))
for i in range(N):
    pose[i] = np.abs(caras - caras[i]).mean(axis=(1, 2))
pose /= np.median(pose[pose > 0])

# --- Viterbi sobre s(t)
A, B = 3.0, 1.5
U = A * np.abs(ab[None, :] - obj[:, None]) + B * pose   # U[t, s]
U += 0.02 * np.abs(np.arange(N)[None, :] - np.arange(N)[:, None]) / 10
U[np.arange(N), np.arange(N)] -= 0.25   # el cuadro propio no necesita pegado
D = np.full((N, N), np.inf); P = np.zeros((N, N), int); D[0] = U[0]
idx = np.arange(N)
for t in range(1, N):
    salto = 0.25 + 0.01 * np.abs(idx[:, None] - idx[None, :])       # de s' a s
    np.fill_diagonal(salto, 0.08)
    for s in range(N - 1): salto[s, s + 1] = 0.0
    tot = D[t - 1][:, None] + salto
    P[t] = tot.argmin(0); D[t] = tot.min(0) + U[t]
s = [int(D[-1].argmin())]
for t in range(N - 1, 0, -1): s.append(int(P[t][s[-1]]))
s = s[::-1]

# --- máscara de boca + mentón en coords del cuadro 1
CX, CY, RX, RY = 683, 352, 62, 60
TOPE = 307          # debajo de la punta de la nariz: la nariz siempre es la del cuadro propio
m1 = np.zeros(imgs[0].shape[:2], np.float32)
cv2.ellipse(m1, (CX, CY), (RX, RY), 0, 0, 360, 1.0, -1)
m1[:TOPE] = 0
m1 = cv2.GaussianBlur(m1, (0, 0), 3)
anillo1 = np.zeros(imgs[0].shape[:2], np.uint8)
cv2.ellipse(anillo1, (CX, CY - 10), (RX + 40, RY + 30), 0, 0, 360, 255, -1)
cv2.ellipse(anillo1, (CX, CY), (RX - 14, RY - 14), 0, 0, 360, 0, -1)

def compuesta(A_, B_):   # mapa inverso: q en t -> W_s · W_t^-1 · q
    a = np.vstack([A_, [0, 0, 1]]); b = np.vstack([B_, [0, 0, 1]])
    return (a @ np.linalg.inv(b))[:2].astype(np.float32)

crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-6)
H, Wd = imgs[0].shape[:2]
eccs = []
for t in range(N):
    out = imgs[t].copy()
    if s[t] != t:
        M = compuesta(W[s[t]], W[t])
        src = cv2.warpAffine(imgs[s[t]], M, (Wd, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
        anillo = cv2.warpAffine(anillo1, W[t], (Wd, H), flags=cv2.INTER_NEAREST + cv2.WARP_INVERSE_MAP) if False else None
        # anillo y máscara al cuadro t: q_t = W_t · p1
        anillo = cv2.warpAffine(anillo1, W[t], (Wd, H), flags=cv2.INTER_NEAREST)
        mt = cv2.warpAffine(m1, W[t], (Wd, H), flags=cv2.INTER_LINEAR)
        gt = cv2.cvtColor(imgs[t], cv2.COLOR_BGR2GRAY).astype(np.float32)
        gs = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY).astype(np.float32)
        w = np.eye(2, 3, dtype=np.float32)
        try:
            cc, w = cv2.findTransformECC(gt, gs, w, cv2.MOTION_EUCLIDEAN, crit, anillo, 5)
            src = cv2.warpAffine(src, w, (Wd, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
        except cv2.error:
            cc = -1
        eccs.append((t, s[t], round(float(cc), 3)))
        out = (src * mt[..., None] + imgs[t] * (1 - mt[..., None])).astype(np.uint8)
    cv2.imwrite(str(dsal / fs[t].name), out)

json.dump({'fuente': s, 'objetivo': obj.round(3).tolist(), 'apertura_fuente': ab[s].round(3).tolist(),
           'correlacion': float(np.corrcoef(obj, ab[s])[0, 1]), 'ecc_pegado': eccs}, open(finf, 'w'))
print('correlación', round(float(np.corrcoef(obj, ab[s])[0, 1]), 3), '(sin tocar:', round(float(np.corrcoef(obj, ab)[0, 1]), 3), ')')
print('fuente', s)
print('ecc mín', min([e[2] for e in eccs]) if eccs else None)

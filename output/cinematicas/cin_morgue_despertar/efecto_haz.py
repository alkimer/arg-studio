# Efecto previo al despertar (2026-12-21, pedido de Marco): sobre la placa inicial 4K, el tubo parpadea, baja un haz de luz
# dorada sobre la camilla de Cristian, caen notas de la música real (sprite item_sonido_animacion_realmusic) que se meten
# en la sábana, un pulso de luz recorre el cuerpo de los pies a la cabeza y el haz se apaga. Después sigue el despertar v4.
# v2 (2026-12-21, Marco: «más dramático, que las luces titilen más, que el rayo dure 2 s más»): tubo que titila
# fuerte con la sala a oscuras y chispazos, haz de ~5 s que también titila, más notas, pulso más fuerte.
# Uso: python3 efecto_haz.py <despertar_v4.mp4> <salida_sin_audio.mp4>
import sys, subprocess, math, random, cv2, numpy as np
R = '/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_morgue_despertar/'
NOTAS = '/Users/marcoustarroz/PycharmProjects/arg-studio/output/items/item_sonido_animacion_realmusic/sonido_animacion_realmusic.png'
src, out = sys.argv[1], sys.argv[2]
W, H = 3840, 2160
X0, Y0, W43, H43 = 648, 134, 2544, 1908
vac = cv2.imread(R + 'placas/p_vacia_4k.png')
ini = vac.copy(); ini[Y0:Y0+H43, X0:X0+W43] = cv2.imread(R + 'placas/p_inicio_tapado_4x3.png')
base = ini.astype('f4') / 255
dentro = np.zeros((H, W), 'f4'); dentro[Y0:Y0+H43, X0:X0+W43] = 1
yy, xx = np.mgrid[0:H, 0:W].astype('f4')
# --- geometría (4K) ---
CX = 2340.0                     # centro de la camilla derecha
CUERPO = (2065, 2616, 1092, 1400)
Y_TOPE, Y_PISO = Y0, 1330.0     # el haz viene de arriba del cuadro y muere sobre la sábana
def ancho(y): return 190 + (y - Y_TOPE) / (Y_PISO - Y_TOPE) * 230      # medio ancho del haz
hw = ancho(yy)
borde = np.clip(1 - np.abs(xx - CX) / hw, 0, 1) ** 1.6
caida = np.clip(1 - (yy - Y_PISO) / 140, 0, 1)                              # se funde al llegar a la camilla
HAZ = (borde * caida * dentro)
HAZ = cv2.GaussianBlur(HAZ, (0, 0), 18)
# rayos internos que tiemblan
rng = np.random.default_rng(7)
DORADO = np.array([0.45, 0.78, 1.0], 'f4')         # BGR: dorado cálido
# brillo sobre la sábana (elipse)
def elipse(cx, cy, rx, ry): return np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))
GLOW_CAMA = elipse(CX, 1250, 330, 130) * dentro
TUBO = elipse(1988, 228, 600, 260) * dentro
# --- notas ---
hoja = cv2.imread(NOTAS, cv2.IMREAD_UNCHANGED)
notas = []
for r in range(2):
    for c in range(3):
        n = hoja[r*512:(r+1)*512, c*512:(c+1)*512]
        a = n[..., 3]; ys, xs = np.where(a > 10)
        n = n[ys.min():ys.max()+1, xs.min():xs.max()+1]
        notas.append(n)
def pegar(img, spr, cx, cy, alto, ang, alfa):
    h0, w0 = spr.shape[:2]; s = alto / h0
    M = cv2.getRotationMatrix2D((w0/2, h0/2), ang, s)
    sz = int(max(h0, w0) * s * 1.5) + 4
    M[0, 2] += sz/2 - w0/2; M[1, 2] += sz/2 - h0/2
    t = cv2.warpAffine(spr, M, (sz, sz), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0)).astype('f4') / 255
    x1, y1 = int(cx - sz/2), int(cy - sz/2)
    a = t[..., 3:4] * alfa
    img[y1:y1+sz, x1:x1+sz] = img[y1:y1+sz, x1:x1+sz] * (1 - a) + t[..., :3] * a
    # halo cálido alrededor de cada nota
    return img
random.seed(27)
CAEN = []                                           # (cuadro de salida, x relativo, nota, giro, tamaño, fase)
for k in range(30):
    CAEN.append((44 + k * 2.3 + random.uniform(-1, 1), random.uniform(-0.75, 0.75), k % 6,
                 random.uniform(-25, 25), random.uniform(95, 135), random.uniform(0, 6.28)))
VIAJE = 26                                          # cuadros que tarda una nota en caer
# --- línea de tiempo (24 fps) ---
QUIETO, PARPADEO, ENTRA, PULSO_I, PULSO_F, SALE, TOTAL = 8, (8, 40), (36, 44), 112, 130, (128, 144), 144
def env(f, a, b): return float(np.clip((f - a) / (b - a), 0, 1))
frames = []
for f in range(TOTAL):
    img = base.copy()
    # tubo que parpadea (baja toda la luz un instante)
    if PARPADEO[0] <= f < PARPADEO[1] + 70:
        r = random.Random(f * 13)
        fuerte = 1.0 if f < PARPADEO[1] else 0.45            # sigue titilando, más suave, mientras cae el haz
        if r.random() < 0.55 * fuerte:
            img *= (0.28 if f < PARPADEO[1] else 0.6)        # se apaga el tubo: la sala a oscuras
        elif r.random() < 0.35 * fuerte:
            img = img + (TUBO * 0.9)[..., None] * np.array([1.0, 1.0, 0.85], 'f4') + 0.06   # fogonazo
        if f < PARPADEO[1] and r.random() < 0.25:            # chispazo en el tubo
            img = img + (elipse(r.uniform(1750, 2230), 235, 60, 40) * 1.5)[..., None]
    i_haz = env(f, *ENTRA) * (1 - env(f, *SALE))
    if i_haz > 0:
        tiembla = 0.8 + 0.2 * math.sin(f * 0.9) + 0.12 * math.sin(f * 2.7) + (0.35 if random.Random(f * 7).random() < 0.18 else 0)
        luz = HAZ * i_haz * tiembla
        img = img + luz[..., None] * DORADO * 0.75                      # suma de luz
        img = img * (1 - 0.25 * luz[..., None]) + 0.25 * luz[..., None] * DORADO   # tinte cálido
        img = img + (GLOW_CAMA * i_haz * 0.30)[..., None] * DORADO
        # motas de polvo dorado en el haz
        for p in range(40):
            py = Y_TOPE + ((p * 97 + f * (6 + p % 5)) % (Y_PISO - Y_TOPE))
            px = CX + math.sin(p * 1.7 + f * 0.08) * ancho(py) * 0.8
            cv2.circle(img, (int(px), int(py)), 3 + p % 3, tuple(float(v) for v in DORADO * 0.9 * i_haz), -1, cv2.LINE_AA)
    # notas cayendo
    for (s0, rx, k, giro, alto, fase) in CAEN:
        t = (f - s0) / VIAJE
        if 0 <= t <= 1:
            y = Y_TOPE + 40 + (1230 - Y_TOPE - 40) * (t ** 1.3)
            x = CX + rx * ancho(y) * 0.8 + math.sin(fase + t * 7) * 35
            alfa = min(1, t * 5) * (1 - env(t, 0.82, 1.0))
            img = pegar(img, notas[k], x, y, alto * (1 - 0.35 * t), giro + math.sin(fase + t * 9) * 18, alfa)
            if t > 0.85:                                                  # chispa al entrar en la sábana
                img = img + (elipse(x, 1235, 45, 22) * (1 - env(t, 0.85, 1.0)) * 0.9)[..., None] * DORADO
    # pulso de vida: recorre el cuerpo de los zapatos (adelante) a la cabeza (atrás)
    if PULSO_I <= f < PULSO_F + 6:
        t = env(f, PULSO_I, PULSO_F)
        cy = CUERPO[3] - 40 - t * (CUERPO[3] - CUERPO[2] - 60)
        g = elipse(CX, cy, 300, 70) * (1 - env(f, PULSO_F, PULSO_F + 6)) * dentro
        img = img + (g * 1.2)[..., None] * DORADO
        if f >= PULSO_F - 2: img = img + (GLOW_CAMA * 0.5 * (1 - env(f, PULSO_F - 2, PULSO_F + 6)))[..., None] * DORADO
    img *= dentro[..., None] + (1 - dentro[..., None]) * (base > -1)                 # fuera del área pintada, igual
    frames.append((np.clip(img, 0, 1) * 255).round().astype('u1'))
# --- despertar v4, salteando 8 de sus 12 cuadros quietos ---
cap = cv2.VideoCapture(src); i = 0; resto = []
while True:
    ok, fr = cap.read()
    if not ok: break
    if i >= 8: resto.append(fr)
    i += 1
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '24', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-an', out], stdin=subprocess.PIPE)
for fr in frames + resto: p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
print('efecto', len(frames), 'despertar', len(resto), 'total', len(frames) + len(resto), 'seg', (len(frames) + len(resto)) / 24)

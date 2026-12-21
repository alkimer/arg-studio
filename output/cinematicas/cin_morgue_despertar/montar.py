# Montaje de cin_morgue_despertar (2026-12-21): crudo MiniMax 4:3 → pantalla 16:9 del juego (bordes negros iguales a la captura 4K),
# fichas repuestas desde la placa real, 12 cuadros quietos al inicio y fundido de 8 cuadros a la placa final exacta.
# Uso: python3 montar.py <crudo.mp4> <salida.mp4> [corte]
# corte = cuadro del crudo donde termina el fundido a la placa final (v2: 132, porque después la cara se deforma).
import sys, subprocess, cv2, numpy as np
R = '/Users/marcoustarroz/PycharmProjects/arg-studio/output/cinematicas/cin_morgue_despertar/'
src, out = sys.argv[1], sys.argv[2]
CORTE = int(sys.argv[3]) if len(sys.argv) > 3 else None
X0, Y0, W, H = 324, 67, 1272, 954             # recorte 4:3 (x=648 y=134 w=2544 h=1908 en 4K) a 1080
vac = cv2.resize(cv2.imread(R + 'placas/p_vacia_4k.png'), (1920, 1080), interpolation=cv2.INTER_AREA)
fin = cv2.resize(cv2.imread(R + 'placas/p_fin_cristian_4k.png'), (1920, 1080), interpolation=cv2.INTER_AREA)
ini43 = cv2.resize(cv2.imread(R + 'placas/p_inicio_tapado_4x3.png'), (W, H), interpolation=cv2.INTER_AREA)
ini = vac.copy(); ini[Y0:Y0+H, X0:X0+W] = ini43
s = W / 1440
fichas = [(300, 745, 405, 815), (1022, 730, 1132, 800)]          # en coordenadas 1440x1080
mask = np.zeros((H, W), 'f4')
for a, b, c, d in fichas: mask[int(b*s)-3:int(d*s)+3, int(a*s)-3:int(c*s)+3] = 1
mask = cv2.GaussianBlur(mask, (0, 0), 2)[..., None]
cap = cv2.VideoCapture(src); fr = []
while True:
    ok, f = cap.read()
    if not ok: break
    g = cv2.resize(f, (W, H), interpolation=cv2.INTER_LANCZOS4).astype('f4')
    g = g * (1 - mask) + ini43.astype('f4') * mask
    o = vac.copy(); o[Y0:Y0+H, X0:X0+W] = g.round().clip(0, 255).astype('u1'); fr.append(o)
if CORTE: fr = fr[:CORTE + 1]
N = len(fr); seq = [ini] * 12
for i, f in enumerate(fr):
    a = min(1, (i + 1) / 6)                       # entrada: de la placa inicial al crudo en 6 cuadros
    f = (f * a + ini * (1 - a)) if i < 6 else f
    b = max(0, (i - (N - 9)) / 8)                 # salida: al final exacto del juego en 8 cuadros
    f = f * (1 - b) + fin * b
    seq.append(np.asarray(f).round().clip(0, 255).astype('u1'))
seq += [fin] * 4
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1920x1080', '-r', '24', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-an', out], stdin=subprocess.PIPE)
for f in seq: p.stdin.write(f.tobytes())
p.stdin.close(); p.wait(); print('cuadros', len(seq), 'seg', len(seq) / 24)

"""Despertar v8 para Unity (22/12/2026, Marco: «ok, usala en el mashup y en el juego»). La toma 17 nueva de la intro Mashup
(haz dibujado + Kling 3 Pro + Veo 3.1, 1080p 16:9) armada en el cuadro 4K del juego con el recorte 4:3 (x=648 y=134 w=2544 h=1908)
y franjas negras afuera, como la v7:
- el haz (efecto_haz.py, 144 cuadros) sale entero en 4K nativo;
- después, los cuadros de output/intros/mashup/revisiones/toma17-flow-v01/toma17-kling-veo-v03.mp4 desde el 40, escalados a
  2544x1431 (filas 222-1653); las franjas de arriba (88 filas) y de abajo (389) que el 16:9 no tiene salen de la placa
  (sala quieta: Cristian nunca llega ahí), corridas cuadro a cuadro al color del video (mediana de la diferencia en una banda
  de 16 filas del borde, solo píxeles quietos, suavizada en el tiempo) y con 32 filas de fundido en la costura;
- fundido de 6 cuadros entre el haz y el video, como en la intro.
Uso: /opt/anaconda3/bin/python3 montar_v8.py <salida_mudo.mp4>"""
import sys, subprocess, cv2, numpy as np
from pathlib import Path
R = Path(__file__).resolve().parent; T17 = R.parents[1]/'intros/mashup/revisiones/toma17-flow-v01'
out = sys.argv[1]
src = (R/'efecto_haz.py').read_text().split('# --- despertar v4')[0]
sys.argv = ['efecto_haz.py', 'x', out]; g = {'__name__': 'haz'}; exec(compile(src, str(R/'efecto_haz.py'), 'exec'), g)
haz = g['frames']; DESDE, FUN = 40, 6
X0, Y0, W43, H43 = 648, 134, 2544, 1908
for h in haz: h[:Y0] = 0; h[Y0 + H43:] = 0; h[:, :X0] = 0; h[:, X0 + W43:] = 0   # franjas negras fijas, como la v7 (el destello las aclaraba)
YA, YB = 222, 1653; BAND, FEA = 16, 32
a = cv2.imread(str(R/'placas/p_inicio_tapado_4x3.png')).astype('f4'); b = cv2.imread(str(R/'placas/p_fin_cristian_4x3.png')).astype('f4')
quieto = np.abs(a - b).max(2) < 3                                   # píxeles iguales en las dos placas
cap = cv2.VideoCapture(str(T17/'toma17-kling-veo-v03.mp4')); k = []; i = 0
while True:
    ok, fr = cap.read()
    if not ok: break
    if i >= DESDE: k.append(cv2.resize(fr, (W43, YB - YA), interpolation=cv2.INTER_LANCZOS4))
    i += 1
# corrimiento de color por cuadro en la costura de arriba y la de abajo
def off(f, y0, y1):
    py0, py1 = y0 - Y0, y1 - Y0; m = quieto[py0:py1]; d = f[y0 - YA:y1 - YA].astype('f4')[m] - b[py0:py1][m]
    d = d[np.abs(d).max(1) < 25]; return np.median(d, 0)
ot = np.array([off(f, YA, YA + BAND) for f in k]); ob = np.array([off(f, YB - BAND, YB) for f in k])
ker = np.ones(9) / 9; sm = lambda o: np.stack([np.convolve(np.pad(o[:, c], 4, mode='edge'), ker, 'valid') for c in range(3)], 1)
ot, ob = sm(ot), sm(ob); print('corrimiento arriba', ot.min(0).round(1), ot.max(0).round(1), 'abajo', ob.min(0).round(1), ob.max(0).round(1))
fondo = np.zeros((2160, 3840, 3), 'f4'); fondo[Y0:Y0 + H43, X0:X0 + W43] = b
wt = np.clip(np.arange(YB - YA)[:, None] / FEA, 0, 1); wb = np.clip((YB - YA - 1 - np.arange(YB - YA))[:, None] / FEA, 0, 1)
alfa = np.minimum(wt, wb)[..., None]                                # 0 en el borde del 16:9, 1 a 32 filas adentro
def cuadro(j):
    f = fondo.copy(); f[Y0:YA, X0:X0 + W43] += ot[j]; f[YB:Y0 + H43, X0:X0 + W43] += ob[j]
    reg = f[YA:YB, X0:X0 + W43]; mix = np.where(np.arange(YB - YA)[:, None, None] < (YB - YA) // 2, ot[j], ob[j])
    f[YA:YB, X0:X0 + W43] = k[j] * alfa + (reg + mix) * (1 - alfa)
    return np.clip(f, 0, 255).round().astype('u1')
todo = haz[:len(haz) - FUN]
for j in range(FUN):
    w = (j + 1) / (FUN + 1); todo.append((haz[len(haz) - FUN + j] * (1 - w) + cuadro(j) * w).round().astype('u1'))
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '3840x2160', '-r', '24', '-i', '-',
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-an', out], stdin=subprocess.PIPE)
for fr in todo: p.stdin.write(fr.tobytes())
n = len(todo)
for j in range(FUN, len(k)): p.stdin.write(cuadro(j).tobytes()); n += 1
p.stdin.close(); p.wait(); print('haz', len(haz), 'video', len(k) - FUN, 'total', n, round(n / 24, 2), 's')

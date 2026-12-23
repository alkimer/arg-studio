"""Sigue la cabeza de Papá en los cuadros de Kling y mide cuánto abre la boca.

Uso: python papa_kling_seguir_v01.py <dir_cuadros> <salida.json>
La parte de arriba de la cara (frente, ojo, nariz) se alinea con ECC euclídeo cuadro a cuadro;
la boca y la mandíbula quedan fuera de la máscara porque se mueven al hablar.
"""
import sys, json
from pathlib import Path
import numpy as np, cv2

d = Path(sys.argv[1]); fs = sorted(d.glob('*.png'))
CARA = (585, 160, 730, 310)        # x0,y0,x1,y1 en el cuadro 1: frente, ojo y nariz
BOCA = (648, 300, 718, 362)        # rectángulo de la boca en el cuadro 1

def gris(p):
    im = cv2.imread(str(p)); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    verde = (im[..., 1] > 180) & (im[..., 2] < 120) & (im[..., 0] < 120)
    return im, g, verde

im0, g0, v0 = gris(fs[0])
mask0 = np.zeros(g0.shape, np.uint8); x0, y0, x1, y1 = CARA; mask0[y0:y1, x0:x1] = 255
mask0[v0] = 0
W = [np.eye(2, 3, dtype=np.float32)]   # mapa: coords cuadro1 -> coords cuadro i
prev_g, prevW = g0, W[0]
crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
ccs = [1.0]
for p in fs[1:]:
    im, g, v = gris(p)
    # alineo contra el cuadro 1 empezando desde la estimación anterior (sin acumular error)
    w = prevW.copy()
    try:
        cc, w = cv2.findTransformECC(g0, g, w, cv2.MOTION_EUCLIDEAN, crit, mask0, 5)
    except cv2.error:
        cc = -1
    W.append(w); ccs.append(float(cc)); prevW = w

def mapear(w, x, y):
    return w @ np.array([x, y, 1.0])

aper = []
for p, w in zip(fs, W):
    im, g, v = gris(p)
    # enderezo el cuadro al sistema del cuadro 1 y mido en la caja fija
    inv = cv2.invertAffineTransform(w)
    gr = cv2.warpAffine(g, w, (g.shape[1], g.shape[0]), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP)
    bx0, by0, bx1, by1 = BOCA
    r = gr[by0:by1, bx0:bx1]
    aper.append(int((r < 45).sum()))
json.dump({'cuadros': [p.name for p in fs], 'W': [w.tolist() for w in W], 'ecc': ccs, 'oscuro_boca': aper,
           'CARA': CARA, 'BOCA': BOCA}, open(sys.argv[2], 'w'))
print('ecc min', round(min(ccs), 3), 'en', int(np.argmin(ccs)) + 1)
print('oscuro', aper)

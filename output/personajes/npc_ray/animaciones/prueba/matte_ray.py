"""Recorte por clave verde de una toma Luma de Ray dormido y armado de hojas de sprites.
Uso: python3 matte_ray.py <nombre> <mp4>
Cuadros a 12 fps; celdas en coordenadas del sprite original (1776x888) a escala 0.4.
"""
import sys, os, json, glob, subprocess
import numpy as np
from PIL import Image
from scipy import ndimage as nd

NOMBRE, MP4 = sys.argv[1], sys.argv[2]
BASE = '/Users/marcoustarroz/PycharmProjects/arg-studio/output/personajes/npc_ray/animaciones/'
TMP = f'/private/tmp/claude-501/s/693082908057/scratchpad/ray/{NOMBRE}_f/'
os.makedirs(TMP, exist_ok=True)
[os.remove(p) for p in glob.glob(TMP + '*.png')]
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', MP4, '-vf', 'fps=12', TMP + 'f_%03d.png'], check=True)
fs = sorted(glob.glob(TMP + 'f_*.png'))

REF = Image.open(BASE + 'referencia/ray_dormido_00.png').convert('RGBA')
MARGEN = len(sys.argv) > 3 and sys.argv[3] == 'margen'
E_, OX_, OY_ = (0.65, 200, 400) if MARGEN else (0.788288, 260, 340)
ESC_V = E_ * 1280 / 1920          # sprite -> video
OX, OY = OX_ * 1280 / 1920, OY_ * 1280 / 1920
K = 0.2                                 # sprite -> celda
X0, Y0, X1, Y1 = -60, -420, 2600, 930    # ventana en coords del sprite
CW, CH = 532, 272                       # celda (múltiplos de 4)
# pivote: centro del sprite (888,444)
PIV = ((888 - X0) * K / CW, 1 - (444 - Y0) * K / CH)

def a_celda(img_video):
    # recorta del video la ventana y la lleva a escala de celda
    s = K / ESC_V
    box = (OX + X0 * ESC_V, OY + Y0 * ESC_V, OX + X1 * ESC_V, OY + Y1 * ESC_V)
    return img_video.transform((CW, CH), Image.AFFINE,
                               (1 / s, 0, box[0], 0, 1 / s, box[1]), resample=Image.BICUBIC,
                               fillcolor=(0, 177, 64))

ref_c = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
r2 = REF.resize((round(1776 * K), round(888 * K)), Image.LANCZOS)
ref_c.paste(r2, (round(-X0 * K), round(-Y0 * K)), r2)
R = np.asarray(ref_c).astype('float32')

def matte(V):
    r, g, b = V[..., 0], V[..., 1], V[..., 2]
    verde = g - np.maximum(r, b)
    a = np.clip(1 - (verde - 25) / 45, 0, 1)
    m = a > 0.5
    lb, n = nd.label(m)
    if n:
        sz = np.bincount(lb.ravel()); sz[0] = 0
        m = np.isin(lb, np.where(sz > 0.05 * sz.max())[0])
    m = nd.binary_fill_holes(m)
    a = np.where(nd.binary_dilation(m, iterations=2), a, 0)
    a = np.maximum(a, nd.binary_erosion(m, iterations=2).astype('float32'))
    # despill
    lim = np.maximum(r, b)
    g2 = np.where(g > lim, lim, g)
    borde = nd.binary_dilation(m, iterations=2) & ~nd.binary_erosion(m, iterations=3)
    g2 = np.where(borde, np.minimum(g2, (r + b) / 2 + 4), g2)
    a = np.minimum(a, np.clip(nd.gaussian_filter(nd.binary_erosion(m, iterations=1).astype('float32'), 0.8) * 1.3, 0, 1))
    xe = ((1280 - OX) / ESC_V - X0) * K - 2  # borde derecho del video en la celda
    a = a * np.clip((xe - np.arange(CW)) / 14, 0, 1)[None, :]
    return np.dstack([r, g2, b]), a

cuadros = []
for f in fs:
    V = np.asarray(a_celda(Image.open(f).convert('RGB'))).astype('float32')
    c, a = matte(V)
    cuadros.append((c, a))

# corrección de color: llevar el video a los colores del sprite (por canal, sobre el cuerpo del cuadro 0)
c0, a0 = cuadros[0]
sel = (a0 > 0.9) & (R[..., 3] > 240)
gan = [np.median(R[..., i][sel] + 1) / np.median(c0[..., i][sel] + 1) for i in range(3)]
gan = np.clip(gan, 0.8, 1.25)

n = len(cuadros)
FUNDE = 4  # cuadros de fundido con la referencia en cada punta
out = []
for i, (c, a) in enumerate(cuadros):
    c = np.clip(c * gan, 0, 255)
    img = np.dstack([c, a * 255])
    w = 0
    if i < FUNDE: w = 1 - i / FUNDE
    if i >= n - FUNDE: w = max(w, (i - (n - FUNDE - 1)) / FUNDE)
    if w > 0:
        # mezcla premultiplicada con la referencia
        pa, pr = img[..., 3:] / 255, R[..., 3:] / 255
        A = pa * (1 - w) + pr * w
        C = (img[..., :3] * pa * (1 - w) + R[..., :3] * pr * w) / np.maximum(A, 1e-4)
        img = np.dstack([C, A * 255])
    out.append(Image.fromarray(np.clip(img, 0, 255).astype('uint8'), 'RGBA'))

dest = BASE + NOMBRE + '/'
os.makedirs(dest + 'cuadros', exist_ok=True)
[os.remove(p) for p in glob.glob(dest + 'cuadros/*.png') + glob.glob(dest + '*_sheet_*.png')]
for i, im in enumerate(out):
    im.save(f'{dest}cuadros/ray_{NOMBRE}_{i:02d}.png')
# hojas de 4x4 como máximo (3040x2160)
COL, FIL = 3, 7
hojas = []
for h in range(0, n, COL * FIL):
    grupo = out[h:h + COL * FIL]
    filas = (len(grupo) + COL - 1) // COL
    sh = Image.new('RGBA', (CW * COL, CH * filas), (0, 0, 0, 0))
    for j, im in enumerate(grupo):
        sh.paste(im, ((j % COL) * CW, (j // COL) * CH))
    letra = 'abcdefgh'[h // (COL * FIL)]
    p = f'{dest}ray_{NOMBRE}_sheet_{letra}.png'
    sh.save(p, optimize=True); hojas.append(os.path.basename(p))
json.dump({'cuadros': n, 'fps': 12, 'celda': [CW, CH], 'columnas': COL, 'pivote': PIV, 'ppu': 20,
           'hojas': hojas, 'ganancia_color': [float(x) for x in gan], 'fundido_puntas': FUNDE},
          open(dest + f'ray_{NOMBRE}_sheet.json', 'w'), indent=1)
# vista previa
prev = Image.new('RGBA', (CW // 2 * 6, CH // 2 * 2), (60, 60, 60, 255))
for j, k in enumerate(np.linspace(0, n - 1, 12).astype(int)):
    t = out[k].resize((CW // 2, CH // 2))
    prev.paste(t, ((j % 6) * CW // 2, (j // 6) * CH // 2), t)
prev.convert('RGB').save(f'/private/tmp/claude-501/s/693082908057/scratchpad/ray/{NOMBRE}_prev.jpg')
print(NOMBRE, n, 'cuadros', hojas, 'ganancia', gan, 'pivote', PIV)

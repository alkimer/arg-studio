# 2026-12-06: rehace las hojas chofer_va/chofer_vuelve con el recorte de Mask2Former (scripts/segmentar_persona_m2f.py)
# en lugar de la resta contra la placa vacía, que cortaba cabezas y agujereaba el pantalón.
# Uso: python3 scripts/recorte_chofer_va_vuelve.py va|vuelve  (S = carpeta con p_<modo>/ de la segmentación)
# Recorte nuevo del chofer (va / vuelve): persona = Mask2Former, puerta = rectángulo del vano como antes,
# sombra de contacto = oscurecimiento del piso contra la placa vacía, solo alrededor de los pies.
import sys, glob, os, json, numpy as np
from PIL import Image
from scipy import ndimage as nd

MODO = sys.argv[1]
S = os.environ.get('SEG_DIR', '/private/tmp/claude-501/s/009250565578/scratchpad/seg/')
D = '/Users/marcoustarroz/PycharmProjects/arg-studio/output/personajes/npc_chofer_ambulancia/animaciones/va_y_vuelve/'
E = np.asarray(Image.open(D + 'referencia/placa_vacia_4x3.png').convert('RGB')).astype('float32')
PR = np.zeros(E.shape[:2], bool); PR[44:583, 156:325] = True           # vano de la puerta (igual que matte_vy.py)
PRa = np.clip(nd.gaussian_filter(PR.astype('float32'), 2.0), 0, 1)
Le = E.mean(2)
src = D + f'candidata_{MODO}_t1/cuadros/'
fs = sorted(glob.glob(src + '*.png')); n = len(fs)
out = S + f'nuevo_{MODO}/'; os.makedirs(out, exist_ok=True)
yy = np.indices(E.shape[:2])[0]
for i, f in enumerate(fs):
    j = i if MODO == 'va' else n - 1 - i
    old = np.asarray(Image.open(f).convert('RGBA'))
    if j <= 2:                                   # empalme con el sprite quieto: se deja como estaba
        Image.fromarray(old).save(out + os.path.basename(f)); continue
    V = old[..., :3].astype('float32')
    P = np.asarray(Image.open(S + f'p_{MODO}/' + os.path.basename(f))).astype('float32') / 255
    m = P > 0.5
    m = nd.binary_closing(m, iterations=2)
    hoyo = nd.binary_fill_holes(m) & ~m                       # huecos cerrados: solo se rellenan si no son fondo
    dif = nd.gaussian_filter(np.abs(V - E).max(2), 1.5)
    lbh, kh = nd.label(hoyo)
    for c in range(1, kh + 1):
        sel = lbh == c
        if sel.sum() < 120 or np.median(dif[sel]) > 30: m |= sel
    lb, k = nd.label(m)
    if k:
        sz = np.bincount(lb.ravel()); sz[0] = 0; big = lb == np.argmax(sz)
        near = nd.binary_dilation(big, iterations=12)
        m = np.isin(lb, [c for c in range(1, k + 1) if sz[c] > 150 and (near & (lb == c)).any()])
    a = np.clip(nd.gaussian_filter(nd.binary_erosion(m, iterations=1).astype('float32'), 0.9), 0, 1)
    # sombra de contacto
    s = np.zeros_like(a)
    if m.any():
        ys = np.where(m.any(1))[0]; yb = ys.max(); alto = yb - ys.min()
        pies = m & (yy > yb - 0.12 * alto)
        zona = nd.binary_dilation(pies, iterations=45) & (yy > yb - 0.10 * alto) & (yy < yb + 28) & ~m & ~PR
        r = (V.mean(2) + 10) / (Le + 10)
        s = np.clip((0.93 - r) / 0.5, 0, 0.75) * zona
        s = nd.gaussian_filter(nd.median_filter(s, 5), 2.5)
    A = np.maximum(np.maximum(a, PRa), s)
    rgb = np.where((a > 0.02)[..., None] | PR[..., None], V, 0)                 # sombra = negro con alfa
    rgb = np.where(((s > a) & ~PR)[..., None], 0, rgb)
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), A * 255]).astype('uint8'), 'RGBA').save(out + os.path.basename(f))

# hojas con el mismo armado que las actuales (mismo keep, recorte, escala y celda → mismos rectángulos en Unity)
info = json.load(open(D + f'chofer_{MODO}_sheet.json'))
x0, y0, x1, y1 = info['recorte_canvas']; esc = info['escala']; cw, ch = info['celda']; cols = info['cols']; per = info['cuadros_por_hoja']
fr = sorted(glob.glob(out + '*.png'))
cells = []
for kk in info['keep']:
    im = Image.open(fr[kk]).crop((x0, y0, x1, y1)).resize((round((x1 - x0) * esc), round((y1 - y0) * esc)), Image.LANCZOS)
    c = Image.new('RGBA', (cw, ch)); c.paste(im, (0, 0)); cells.append(c)
for h in range(0, len(cells), per):
    sh = Image.new('RGBA', (cw * cols, ch * info['filas']))
    for q, c in enumerate(cells[h:h + per]): sh.paste(c, ((q % cols) * cw, (q // cols) * ch))
    sh.save(S + f'chofer_{MODO}_sheet_{chr(97 + h // per)}.png', optimize=True)
print(MODO, n, 'hojas', (len(cells) + per - 1) // per)

# 2026-12-06: hojas con TODOS los cuadros de cada movimiento de Jim y Frames (antes 32 de 61, con cuadros
# sostenidos de 2-3 tiempos). Mismo recorte que la hoja original (<mov>_sheet.json), celda al 72 % (el personaje
# ocupa ~430 px a 1080p y la celda original medía ~750), hasta 4096 px por hoja.
# Uso: python3 scripts/hojas_completas_jim_frames.py [--verificar] [nombre ...]   (sin nombres: todos)
#   --verificar: solo compara los cuadros de candidata_t1/cuadros con las celdas de las hojas actuales.
# Escribe <mov>_full_<a..>.png y <mov>_full.json en la carpeta de cada movimiento.
import glob, json, math, sys
import numpy as np
from PIL import Image

B = 'output/personajes/'
FACTOR = 0.72
MOVS = [  # (carpeta, nombre, carpeta de cuadros)
    ('npc_jim/animaciones/idle_3', 'jim_idle3', 'candidata_t1/cuadros'),
    ('npc_jim/animaciones/gira_frames', 'jim_giraframes', 'candidata_t1/cuadros'),
    ('npc_jim/animaciones/idle_5', 'jim_idle5', 'candidata_t1/cuadros'),
    ('npc_jim/animaciones/idle_6', 'jim_idle6', 'candidata_t1/cuadros'),
    ('npc_jim/animaciones/gira_cristian', 'jim_giracristian', 'corto/cuadros'),
    ('npc_jim/animaciones/habla_3', 'jim_habla3', 'candidata_t1/cuadros'),
    ('npc_jim/animaciones/habla_4', 'jim_habla4', 'candidata_t1/cuadros'),
    ('npc_frames/animaciones/idle_1', 'frames_idle1', 'candidata_t1/cuadros'),
    ('npc_frames/animaciones/idle_2', 'frames_idle2', 'candidata_t1/cuadros'),
    ('npc_frames/animaciones/mate', 'frames_mate', 'candidata_t1/cuadros'),
    ('npc_frames/animaciones/habla_1', 'frames_habla1', 'candidata_t1/cuadros'),
    ('npc_frames/animaciones/habla_2', 'frames_habla2', 'candidata_t1/cuadros'),
]
verificar = '--verificar' in sys.argv
solo = [a for a in sys.argv[1:] if not a.startswith('--')]
for carpeta, nombre, cdir in MOVS:
    if solo and nombre not in solo: continue
    d = B + carpeta + '/'
    info = json.load(open(d + nombre + '_sheet.json'))
    fs = sorted(glob.glob(d + cdir + '/*.png'))
    x0, y0, x1, y1 = info['recorte_canvas']; esc = info['escala']; cw, ch = info['celda']
    if verificar:
        peor = 0
        for k, src in enumerate(info['keep']):
            hoja = Image.open(d + f'{nombre}_sheet_{chr(97 + k // info["cuadros_por_hoja"])}.png').convert('RGBA')
            q = k % info['cuadros_por_hoja']; c, r = q % info['cols'], q // info['cols']
            cel = np.asarray(hoja.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))).astype(int)
            im = Image.open(fs[src]).convert('RGBA').crop((x0, y0, x1, y1)).resize((round((x1 - x0) * esc), round((y1 - y0) * esc)), Image.LANCZOS)
            ref = np.zeros((ch, cw, 4), int); a = np.asarray(im).astype(int); ref[:a.shape[0], :a.shape[1]] = a
            vis = (cel[..., 3] > 0) | (ref[..., 3] > 0)
            peor = max(peor, np.abs(cel - ref)[vis].max() if vis.any() else 0)
        print(f'{nombre}: {len(fs)} cuadros, usa {len(info["keep"])}, máx. diferencia con la hoja = {peor}')
        continue
    esc2 = esc * FACTOR
    iw, ih = round((x1 - x0) * esc2), round((y1 - y0) * esc2)
    cw2, ch2 = int(math.ceil(iw / 4) * 4), int(math.ceil(ih / 4) * 4)
    n = len(fs)
    cols = max(1, min(n, 4096 // cw2)); filas_max = 4096 // ch2
    por_hoja = cols * filas_max
    hojas = []
    for h in range(0, n, por_hoja):
        lote = fs[h:h + por_hoja]
        filas = math.ceil(len(lote) / cols)
        sh = Image.new('RGBA', (cw2 * cols, ch2 * filas))
        for j, f in enumerate(lote):
            im = Image.open(f).convert('RGBA').crop((x0, y0, x1, y1)).resize((iw, ih), Image.LANCZOS)
            sh.paste(im, ((j % cols) * cw2, (j // cols) * ch2))
        nm = f'{nombre}_full_{chr(97 + h // por_hoja)}.png'
        sh.save(d + nm, optimize=True); hojas.append([nm, sh.size[0], sh.size[1], len(lote)])
    px, py = info['pivote']
    ax = px * cw / esc; ay_desde_arriba = (1 - py) * ch / esc      # pivote en px del recorte (escala 1)
    piv = [ax * esc2 / cw2, 1 - ay_desde_arriba * esc2 / ch2]
    ppu_old = None
    out = {'cuadros': n, 'celda': [cw2, ch2], 'cols': cols, 'por_hoja': por_hoja, 'hojas': hojas,
           'pivote': [round(piv[0], 5), round(piv[1], 5)], 'factor_ppu': esc2 / esc, 'keep_viejo': info['keep'],
           'cuadros_por_hoja_viejo': info['cuadros_por_hoja']}
    json.dump(out, open(d + nombre + '_full.json', 'w'), indent=1)
    print(nombre, n, 'celda', cw2, ch2, 'hojas', [(h[0], h[1], h[2]) for h in hojas], 'pivote', out['pivote'])

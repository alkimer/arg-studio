# 2026-12-06: hojas del idle y el habla del chofer con TODOS los cuadros (61 a 12 fps), en lugar de 24 con cuadros
# sostenidos (se veía a saltos y lento). Celda al 60 % (280x492, el chofer ocupa ~390 px a 1080p), 8x8 en una hoja.
# Uso: python3 scripts/hoja_chofer_completa.py   (escribe chofer_<anim>_full.png en cada carpeta de animación)
import glob, json
from PIL import Image
B = 'output/personajes/npc_chofer_ambulancia/animaciones/'
CW, CH, COLS, ROWS = 280, 492, 8, 8
for carpeta, pref in [('idle_respira', 'respira'), ('idle_panza', 'panza'), ('habla_1', 'habla1'), ('habla_2', 'habla2')]:
    fs = sorted(glob.glob(f'{B}{carpeta}/candidata_t1/cuadros/chofer_{pref}_*.png'))
    sh = Image.new('RGBA', (CW * COLS, CH * ROWS))
    for j, f in enumerate(fs):
        im = Image.open(f).convert('RGBA')
        im = im.resize((CW, round(im.height * CW / im.width)), Image.LANCZOS)
        c = Image.new('RGBA', (CW, CH)); c.paste(im, (0, CH - im.height))
        sh.paste(c, ((j % COLS) * CW, (j // COLS) * CH))
    sh.save(f'{B}{carpeta}/chofer_{pref}_full.png', optimize=True)
    print(pref, len(fs), sh.size)

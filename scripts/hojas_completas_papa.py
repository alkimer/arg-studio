# 2026-12-06: hojas con TODOS los cuadros (61) del tamborileo, las piernas y el habla de Papá, en lugar de 24 con
# cuadros sostenidos. Celda al 66 % (Papá ocupa ~500 px a 1080p y la celda original medía 884), pivote abajo al centro.
# Uso: python3 scripts/hojas_completas_papa.py  -> <pref>_full_<a..>.png y <pref>_full.json en cada carpeta
import glob, json, math
from PIL import Image

B = 'output/personajes/npc_papa_cristian/animaciones/'
FACTOR = 0.66
MOVS = [('hablar_sentado', 'papa_hablar', 'candidata_t1', 'papa_habla'),
        ('idle_tamborileo', 'papa_tamborileo', 'candidata_t3', 'papa_tamb'),
        ('idle_piernas', 'papa_piernas', 'candidata_t1', 'papa_pier')]
for carpeta, pref, cand, sprite_viejo in MOVS:
    d = B + carpeta + '/'
    cj = json.load(open(d + 'clip.json'))
    fs = sorted(glob.glob(f'{d}{cand}/cuadros/{pref}_*.png'))
    cw, ch = cj['celda']
    iw, ih = round(cw * FACTOR), round(ch * FACTOR)
    cw2, ch2 = int(math.ceil(iw / 4) * 4), int(math.ceil(ih / 4) * 4)
    cols, filas_max = 4096 // cw2, 4096 // ch2
    por_hoja = cols * filas_max
    hojas = []
    for h in range(0, len(fs), por_hoja):
        lote = fs[h:h + por_hoja]; filas = math.ceil(len(lote) / cols)
        sh = Image.new('RGBA', (cw2 * cols, ch2 * filas))
        for j, f in enumerate(lote):
            im = Image.open(f).convert('RGBA').resize((iw, ih), Image.LANCZOS)
            sh.paste(im, ((j % cols) * cw2, (j // cols) * ch2 + ch2 - ih))
        nm = f'{pref}_full_{chr(97 + h // por_hoja)}.png'
        sh.save(d + nm, optimize=True); hojas.append([nm, sh.size[0], sh.size[1], len(lote)])
    out = {'cuadros': len(fs), 'celda': [cw2, ch2], 'cols': cols, 'hojas': hojas, 'pivote': [round(0.5 * iw / cw2, 5), 0.0],
           'factor_ppu': iw / cw, 'keep_viejo': cj['cuadros_origen'], 'cuadros_por_hoja_viejo': 12, 'sprite_viejo': sprite_viejo}
    json.dump(out, open(d + pref + '_full.json', 'w'), indent=1)
    print(pref, len(fs), 'celda', cw2, ch2, [(h[0], h[1], h[2]) for h in hojas])

"""Arma una grilla de storyboard 3x2 sobre el lienzo de sb_v6.png (bordes, fondo y geometría).

Uso: python3 armar_grilla.py salida.png  — la lista PANELES de abajo define cada casillero.
Cada fuente es ('grilla', archivo, n) para reusar el casillero n de una grilla anterior,
o ('suelto', archivo, x0) para un panel 16:9 suelto recortado desde la columna x0.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

AQUI = __file__.rsplit("/", 1)[0] or "."
COLS = [(36, 895), (938, 1815), (1858, 2717)]
FILAS = [(29, 675), (788, 1428)]          # zona de imagen
EPIG = [(682, 749), (1436, 1502)]         # franja del epígrafe
CREMA = (243, 238, 219)
TINTA = (20, 18, 16)

PANELES = [
    ("grilla", "sb_v6.png", 1, "7:30"),
    ("suelto", "p2_v9.png", None, "Espejo"),
    ("suelto", "p2_v8.png", 330, "Desayuno"),
    ("suelto", "p4_v9.png", 150, "Confiscado"),
    ("grilla", "sb_v6.png", 4, "No escucha"),
    ("suelto", "p6_v9.png", 250, "Oh oh"),
]


def caja(n):
    (x1, x2), (y1, y2) = COLS[(n - 1) % 3], FILAS[(n - 1) // 3]
    return x1, y1, x2, y2


def main(salida):
    lienzo = Image.open(f"{AQUI}/sb_v6.png").convert("RGB")
    d = ImageDraw.Draw(lienzo)
    f_num = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 62, index=1)
    f_epi = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 52, index=0)
    for n, (tipo, arch, arg, texto) in enumerate(PANELES, 1):
        x1, y1, x2, y2 = caja(n)
        W, H = x2 - x1, y2 - y1
        src = Image.open(f"{AQUI}/{arch}").convert("RGB")
        if tipo == "grilla":
            img = src.crop(caja(arg))
        else:
            m = 45  # los paneles sueltos traen su propio marco: se recorta
            src = src.crop((m, m, src.size[0] - m, src.size[1] - m))
            sw, sh = src.size
            cw = int(sh * W / H)
            x0 = (sw - cw) // 2 if arg is None else arg
            img = src.crop((x0, 0, x0 + cw, sh)).resize((W, H), Image.LANCZOS)
        lienzo.paste(img, (x1, y1))
        # número
        d.rectangle((x1, y1, x1 + 71, y1 + 71), fill=CREMA)
        d.rectangle((x1 + 66, y1, x1 + 71, y1 + 71), fill=TINTA)
        d.rectangle((x1, y1 + 65, x1 + 71, y1 + 71), fill=TINTA)
        d.text((x1 + 33, y1 + 34), str(n), font=f_num, fill=TINTA, anchor="mm")
        # epígrafe
        ey1, ey2 = EPIG[(n - 1) // 3]
        d.rectangle((x1, ey1, x2, ey2), fill=CREMA)
        d.text(((x1 + x2) // 2, (ey1 + ey2) // 2), texto, font=f_epi, fill=TINTA, anchor="mm")
    lienzo.save(salida)


if __name__ == "__main__":
    main(sys.argv[1])

#!/usr/bin/env python3
"""Ícono de cursor del verbo "Arrastrar", con el mismo estilo que los íconos de AC (icon-use, icon-look, icon-talk):
círculo gris claro con borde negro y un glifo oscuro adentro. El glifo es una flecha gruesa hacia la derecha con dos
líneas de movimiento atrás.

Sale en Assets/ARG2026/UI/Cursores/icon-arrastrar.png (32×32, se dibuja a 256 y se achica).

    python3 scripts/icono_arrastrar.py
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/UI/Cursores/icon-arrastrar.png"
GRANDE = 256
OSCURO = (34, 34, 34, 255)
CLARO = (200, 200, 200, 255)


def main() -> None:
    im = Image.new("RGBA", (GRANDE, GRANDE), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((8, 8, GRANDE - 9, GRANDE - 9), fill=OSCURO)
    d.ellipse((30, 30, GRANDE - 31, GRANDE - 31), fill=CLARO)
    # flecha
    d.rectangle((104, 110, 160, 146), fill=OSCURO)
    d.polygon([(150, 80), (204, 128), (150, 176)], fill=OSCURO)
    # líneas de movimiento
    for y, x0 in ((96, 70), (128, 54), (160, 70)):
        d.rounded_rectangle((x0, y - 8, 92, y + 8), 8, fill=OSCURO)
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    im.resize((32, 32), Image.LANCZOS).save(SALIDA)
    print(SALIDA)


if __name__ == "__main__":
    main()

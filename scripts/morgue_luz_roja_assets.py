"""Assets de la luz roja de la plataforma de la morgue (2026-12-11).

- caja-luz-roja.png: copia de caja-luz-verde.png con el LED y su brillo pasados de verde a rojo.
- El sonido de error ya no se genera acá: es plataforma_error.mp3 (Freesound, CC0, LIC-007 en
  gdd/licencias.json), que suena en cada destello de la ActionList "Luz roja: error".

Uso: python3 scripts/morgue_luz_roja_assets.py [ruta del proyecto Unity]
"""
import colorsys
import sys
from pathlib import Path

import numpy as np
from PIL import Image

UNITY = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "UnityProjects/ARG2026")
VIS = UNITY / "Assets/ARG2026/Scenes/Visuals/Morgue"


def sprite_rojo():
    im = np.asarray(Image.open(VIS / "caja-luz-verde.png").convert("RGB")).astype(float) / 255
    h, s, v = np.vectorize(colorsys.rgb_to_hsv)(im[..., 0], im[..., 1], im[..., 2])
    # El LED y su halo: tono verde (90°-160°). La caja es oliva (~60°) y no se toca.
    deg = h * 360
    peso = np.clip((deg - 75) / 20, 0, 1) * np.clip((175 - deg) / 20, 0, 1)
    peso *= np.clip((s - 0.25) / 0.25, 0, 1)
    # Solo el LED y su halo: los bordes verdosos de la caja quedan como están.
    hgt, wid = h.shape
    yy, xx = np.mgrid[0:hgt, 0:wid]
    cy, cx = 715, 630  # centro del LED en el PNG (px desde arriba-izquierda)
    dist = np.hypot(yy - cy, xx - cx)
    peso *= np.clip((330 - dist) / 110, 0, 1)
    # Tono fijo en rojo (un corrimiento dejaba rosado el verde amarillento) y mezcla en RGB por
    # el peso, para que el halo no pase por tonos intermedios (azul, violeta).
    r, g, b = np.vectorize(colorsys.hsv_to_rgb)(np.zeros_like(h), s, v)
    rojo = np.stack([r, g, b], -1)
    out = im * (1 - peso[..., None]) + rojo * peso[..., None]
    out = (out * 255).round().clip(0, 255).astype(np.uint8)
    assert hgt % 4 == 0 and wid % 4 == 0, "lados múltiplos de 4"
    Image.fromarray(out).save(VIS / "caja-luz-roja.png")


if __name__ == "__main__":
    sprite_rojo()
    print("ok")

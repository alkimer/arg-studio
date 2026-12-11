"""Assets de la luz roja de la plataforma de la morgue (2026-12-11).

- caja-luz-apagada.png: la caja con el LED apagado (el fondo ya trae el LED pintado en rojo; sin
  esta tapa, apagar la luz roja seguía mostrando rojo y no se veía el titileo).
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


def sprite_apagado():
    """La caja con el LED apagado: tapa el LED rojo pintado en el fondo para que el titileo se vea."""
    im = np.asarray(Image.open(VIS / "caja-luz-verde.png").convert("RGB")).astype(float) / 255
    h, s, v = np.vectorize(colorsys.rgb_to_hsv)(im[..., 0], im[..., 1], im[..., 2])
    deg = h * 360
    verde = np.clip((deg - 75) / 20, 0, 1) * np.clip((175 - deg) / 20, 0, 1) * np.clip((s - 0.2) / 0.2, 0, 1)
    hgt, wid = h.shape
    yy, xx = np.mgrid[0:hgt, 0:wid]
    dist = np.hypot((yy - 715) / 1.05, xx - 630)
    nucleo = np.clip((150 - dist) / 25, 0, 1) * verde        # el vidrio del LED
    verdoso = np.clip((deg - 68) / 12, 0, 1) * np.clip((175 - deg) / 20, 0, 1) * np.clip((s - 0.08) / 0.15, 0, 1)
    halo = np.clip((380 - dist) / 120, 0, 1) * verdoso * (1 - nucleo)
    # LED apagado: vidrio rojo oscuro, sin brillo
    r, g, b = np.vectorize(colorsys.hsv_to_rgb)(np.full_like(h, 0.0), np.full_like(s, 0.55), v * 0.28 + 0.04)
    led = np.stack([r, g, b], -1)
    # halo verde -> oliva de la caja (sin luz que lo tiña)
    r, g, b = np.vectorize(colorsys.hsv_to_rgb)(np.full_like(h, 58 / 360), s * 0.8, v * 0.92)
    oliva = np.stack([r, g, b], -1)
    out = im * (1 - nucleo - halo)[..., None] + led * nucleo[..., None] + oliva * halo[..., None]
    out = (out * 255).round().clip(0, 255).astype(np.uint8)
    Image.fromarray(out).save(VIS / "caja-luz-apagada.png")


if __name__ == "__main__":
    sprite_rojo()
    sprite_apagado()
    print("ok")

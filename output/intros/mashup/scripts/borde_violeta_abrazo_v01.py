#!/usr/bin/env python3
"""Saca el borde violeta (resto del croma) del abrazo de Cristian y Wipi (25/12/2026).

Con el acercamiento de cámara del final de la cutscene de la casa se veía en la mano de Cristian y en la maceta. En los
píxeles claros donde el azul supera al verde, baja el azul hasta el verde. No toca silueta ni pivote. Idempotente.
Escribe sobre los sprites del repo y los de Unity (los anteriores quedan en git).
"""
import shutil
from pathlib import Path
import numpy as np
from PIL import Image

SRC = Path(__file__).resolve().parents[1] / "arte/reencuentro-wipi-juego-v02/sprites/cris2_abrazo_DR"
DST = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2/cris2_abrazo_DR"
for f in sorted(SRC.glob("*.png")):
    a = np.asarray(Image.open(f).convert("RGBA")).astype(int).copy()
    R, G, B = a[..., 0], a[..., 1], a[..., 2]
    m = (B > G + 4) & (R > G) & (R > 60)
    a[..., 2] = np.where(m, G, B)
    Image.fromarray(a.astype(np.uint8)).save(f, optimize=True)
    shutil.copyfile(f, DST / f.name)

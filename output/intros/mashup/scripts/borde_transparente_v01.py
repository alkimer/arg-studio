#!/usr/bin/env python3
"""Limpia los píxeles casi transparentes del borde de los sprites que se ven de cerca en el reencuentro (25/12/2026).

Con alfa 1-11 traían colores al azar; al comprimir a BC7, Unity los convertía en puntitos claros y rayas finas alrededor de
Wipi. Alfa < 12 pasa a 0, y los píxeles translúcidos toman el color del píxel opaco más cercano. No cambia tamaño ni pivote.
Escribe sobre el repo y sobre Unity. No usar en sprites con humo.
"""
import shutil
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

SP = Path(__file__).resolve().parents[1] / "arte/reencuentro-wipi-juego-v02/sprites"
AS = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters"
for n in ("wipi_girada_izq_idle", "wipi_me_voy_con_vos_v03", "cris2_cuclillas_DR", "cris2_abrazo_DR"):
    dst = next(AS.rglob(n))
    k = 0
    for f in sorted((SP / n).glob("*.png")):
        if not (dst / f.name).exists():
            continue
        if (dst / f.name).read_bytes() != f.read_bytes():
            d, s = (np.asarray(Image.open(p).convert("RGBA")) for p in (dst / f.name, f))
            assert d.shape == s.shape and np.abs(d.astype(int) - s).max() == 0, f"{f.name}: el de Unity es otro"
        a = np.asarray(Image.open(f).convert("RGBA")).copy()
        a[a[..., 3] < 12, 3] = 0
        i = distance_transform_edt(a[..., 3] < 200, return_distances=False, return_indices=True)
        a[..., :3] = a[..., :3][i[0], i[1]]
        Image.fromarray(a).save(f)
        shutil.copyfile(f, dst / f.name); k += 1
    print(n, k, "→", dst)

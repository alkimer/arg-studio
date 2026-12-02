#!/usr/bin/env python3
"""Prepara partituras para el minijuego del órgano de la iglesia de López Lecube.

El minijuego lee todas las imágenes (.png / .jpg) de
    ~/UnityProjects/ARG2026/Assets/StreamingAssets/Partituras/
ordenadas por nombre: el orden del libro es el orden alfabético (por eso conviene numerarlas: 01_..., 02_...).

Muchas imágenes generadas por IA traen el «cuadriculado de transparente» PINTADO (blanco y gris), no transparencia
de verdad. Este script lo borra: vuelve transparente todo píxel gris/blanco que toque el borde de la imagen,
y deja el papel intacto. Escribe PNG con alfa.

Uso:
    python3 scripts/partituras_limpiar.py <carpeta_o_imagenes...>
    python3 scripts/partituras_limpiar.py ~/Downloads/partituras_10_canciones
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

DESTINO = Path.home() / "UnityProjects/ARG2026/Assets/StreamingAssets/Partituras"


def limpiar(origen: Path, destino: Path) -> float:
    im = Image.open(origen).convert("RGBA")
    a = np.asarray(im).astype(np.int16)
    rgb = a[..., :3]
    gris = (rgb.max(-1) - rgb.min(-1) < 24) & (rgb.min(-1) > 120)   # blanco o gris, casi sin color
    if a[..., 3].min() < 255:                                         # ya tenía transparencia real
        gris |= a[..., 3] < 10
    etiquetas, _ = ndimage.label(gris)
    borde = np.unique(np.concatenate([etiquetas[0], etiquetas[-1], etiquetas[:, 0], etiquetas[:, -1]]))
    fondo = np.isin(etiquetas, borde[borde > 0])
    fondo = ndimage.binary_closing(fondo, iterations=1, border_value=1) | fondo   # sin pelusa entre cuadros ni borde opaco
    alfa = np.where(fondo, 0, 255).astype(np.uint8)
    alfa = ndimage.uniform_filter(alfa.astype(np.float32), 3).astype(np.uint8)   # borde suave
    out = a.astype(np.uint8).copy()
    out[..., 3] = np.minimum(out[..., 3], alfa)
    destino.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(out).save(destino.with_suffix(".png"))
    return fondo.mean()


def main(args):
    if not args:
        print(__doc__)
        return 1
    archivos = []
    for x in map(Path, args):
        archivos += sorted(p for p in x.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg")) if x.is_dir() else [x]
    for f in archivos:
        frac = limpiar(f, DESTINO / f.name)
        print(f"{f.name}: {frac:.0%} del cuadro quedó transparente")
    print(f"→ {DESTINO}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

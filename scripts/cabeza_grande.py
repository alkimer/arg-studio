#!/usr/bin/env python3
"""Agranda la cabeza de Cristian en los sprites v2, cuadro por cuadro, sin IA (2026-12-08).

El diseño tiene la cabeza ~20% chica (la cara mide 8,5% del alto; en un adulto, ~10%). El autor eligió +15%.
La cabeza se escala desde la base del cuello: la escala sube suave de 1 en el cuello a `escala` en el mentón
(rampa de ~3% del alto), así la unión con el cuello de la camisa no hace escalón. Lo de abajo del cuello no se toca.
El lienzo crece hacia arriba y el pivote se recalcula, así los pies quedan donde estaban.

    python3 scripts/cabeza_grande.py walk_R [--escala 1.15] [--sufijo cab115]
        → output/personajes/npc_tocho/animaciones_v2/cris2_walk_R_cab115/ + vista previa antes/después
"""
import argparse, json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent / "output/personajes/npc_tocho/animaciones_v2"


def cuello(alfa: np.ndarray) -> tuple[int, int, float]:
    """(fila de arriba de la figura, fila del cuello, x del centro del cuello)."""
    fig = alfa > 128
    ys = np.where(fig.any(1))[0]
    top, bot = ys.min(), ys.max()
    H = bot - top
    w = np.array([np.ptp(np.where(fig[y])[0]) if fig[y].any() else 0 for y in range(top, bot)])
    i0, i1 = int(H * .09), int(H * .20)
    cy = top + i0 + int(np.argmin(w[i0:i1]))
    xs = np.where(fig[cy])[0]
    return top, cy, (xs.min() + xs.max()) / 2


def agrandar(img: np.ndarray, cy: int, cx: float, escala: float, rampa: float, pad: int) -> np.ndarray:
    h, w = img.shape[:2]
    out_h = h + pad
    yy, xx = np.mgrid[0:out_h, 0:w].astype(np.float32)
    y0 = cy + pad                          # fila del cuello en el lienzo nuevo
    d = y0 - yy                            # distancia hacia arriba desde el cuello
    t = np.clip(d / rampa, 0, 1)
    s = 1 + (escala - 1) * (t * t * (3 - 2 * t))   # smoothstep
    s = np.where(d > 0, s, 1.0)
    src_y = np.where(d > 0, cy - d / s, yy - pad)
    src_x = np.where(d > 0, cx + (xx - cx) / s, xx)
    return cv2.remap(img, src_x.astype(np.float32), src_y.astype(np.float32), cv2.INTER_LANCZOS4,
                     borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("anim")
    ap.add_argument("--escala", type=float, default=1.15)
    ap.add_argument("--sufijo", default="cab115")
    ap.add_argument("--cuello", type=int, help="px del pelo al cuello; por defecto se mide. En los clips de hablar va "
                    "el del idle de esa dirección (su info.json), así la cabeza no cambia de tamaño al empezar a hablar")
    a = ap.parse_args()
    reg = json.loads((BASE / "registro.json").read_text())
    nombre = f"cris2_{a.anim}"
    # Orden NUMÉRICO: con orden alfabético, más de 100 cuadros quedan 10, 100…109, 11… y la animación salta
    # (pasó con el idle de frente, 181 cuadros, 2026-12-09).
    fs = sorted((BASE / nombre).glob(f"{nombre}_[0-9]*.png"), key=lambda f: int(f.stem.rsplit("_", 1)[1]))
    imgs = [np.asarray(Image.open(f).convert("RGBA")) for f in fs]
    datos = [cuello(im[..., 3]) for im in imgs]
    # fila del cuello estable: mediana de su distancia a la punta del pelo (la detección cuadro a cuadro tiembla)
    off = a.cuello or int(np.median([cy - top for top, cy, _ in datos]))
    alto_cab = max(off, 1)
    rampa = 0.03 * (imgs[0].shape[0])
    pad = int(np.ceil(alto_cab * (a.escala - 1))) + 8
    pad += (-(imgs[0].shape[0] + pad)) % 4          # lados múltiplos de 4
    dst = BASE / f"{nombre}_{a.sufijo}"
    dst.mkdir(exist_ok=True)
    for f in dst.glob("*.png"):
        f.unlink()
    nuevos = []
    for k, (im, (top, _, cx)) in enumerate(zip(imgs, datos)):
        n = agrandar(im, top + off, cx, a.escala, rampa, pad)
        nuevos.append(n)
        Image.fromarray(n).save(dst / f"{nombre}_{a.sufijo}_{k:02d}.png", optimize=True)
    h0 = imgs[0].shape[0]
    px, py = reg[a.anim]["pivote"]
    piv = [px, round(py * h0 / (h0 + pad), 5)]
    (dst / "info.json").write_text(json.dumps({"origen": nombre, "escala": a.escala, "pad_arriba": pad,
                                               "pivote": piv, "cuello_desde_arriba": off}, indent=1))
    # vista previa: antes | después, sobre gris
    cuadros = []
    for v, n in zip(imgs, nuevos):
        lienzo = Image.new("RGBA", (v.shape[1] * 2 + 40, n.shape[0]), (128, 128, 128, 255))
        lienzo.alpha_composite(Image.fromarray(v), (0, pad))
        lienzo.alpha_composite(Image.fromarray(n), (v.shape[1] + 40, 0))
        c = lienzo.convert("RGB")
        cuadros.append(c.resize((c.width * 480 // c.height, 480)))
    cuadros[0].save(dst / f"{nombre}_{a.sufijo}_preview.gif", save_all=True, append_images=cuadros[1:],
                    duration=42, loop=0)
    print(f"{dst.name}: {len(nuevos)} cuadros {nuevos[0].shape[1]}x{nuevos[0].shape[0]}, pivote {piv}, cuello a {off}px")


if __name__ == "__main__":
    sys.exit(main())

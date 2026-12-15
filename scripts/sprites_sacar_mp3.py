#!/usr/bin/env python3
"""Cristian saca el MP3 del saco y apunta con los brazos estirados, de perfil a la izquierda (2026-12-15).

Cuándo se ve: al hackear un parlante (morgue). Camina al punto, mira a la izquierda, corre SacarMP3_L, sale el rayo
de la punta del aparato y GuardarMP3_L (los mismos cuadros al revés) lo devuelve a la pose quieta.

Origen: video MiniMax H3 Lite (AIMLAPI, 5 s, 768P) cuyo primer cuadro es la imagen quieta L y el último la pose con
los brazos estirados (Nano Banana Pro Edit):
    ~/Documents/BlenderProjects/cris_walk_media/cris_v2_sacar_mp3_L_minimax.mp4

Igual que sprites_v2.py + cabeza_grande.py, con dos diferencias:
  · la pantalla del MP3 es verde oscura: lo que es verde pero oscuro se conserva opaco.
  · el centro del cuello sale del pelo (que casi no se mueve) y no del ancho de la silueta: la mano y el MP3 pasan por
    la fila del cuello y harían saltar la cabeza.

    python3 scripts/sprites_sacar_mp3.py      (necesita opencv: usar un venv con cv2)
"""
import json
import shutil

import cv2
import numpy as np
from PIL import Image

import cabeza_grande as cg
from sprites_v2 import ALTO, SALIDA, UNITY, igualar_color, leer, medidas
from sprites_video import escalar, quitar_verde

VIDEO = "cris_v2_sacar_mp3_L_minimax.mp4"
NOMBRE = "cris2_sacar_mp3_L_cab115"
# El video trae 12 cuadros reales por segundo: los cuadros nuevos son los pares (desde 0). Se saltea parte de la espera
# con la mano adentro del saco (30–36).
CUADROS = [0, 6, *range(8, 30, 2), *range(38, 74, 2)]
ESCALA_CABEZA = 1.15


def recortar(rgb: np.ndarray) -> np.ndarray:
    out = quitar_verde(rgb)
    firme = cv2.erode((rgb[..., 1] < 140).astype(np.uint8), np.ones((5, 5), np.uint8)) > 0
    out[firme] = np.dstack([rgb, np.full(rgb.shape[:2], 255, np.uint8)])[firme]
    # solo la figura: fuera las motas sueltas del fondo
    n, et, st, _ = cv2.connectedComponentsWithStats((out[..., 3] > 20).astype(np.uint8))
    chicas = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] < 400]
    out[np.isin(et, chicas)] = 0
    return out


def pelo(img: np.ndarray, top: int) -> float:
    """Centro horizontal del pelo: los primeros 60 px de la figura."""
    return float(np.where(img[top:top + 60, :, 3] > 128)[1].mean())


def ojos_marrones(img: np.ndarray, off: int) -> np.ndarray:
    """El video le pinta el iris celeste: en la cara, lo que tira a celeste pasa a marrón oscuro con su misma luz."""
    out = img.copy()
    top = int(np.where((img[..., 3] > 128).any(1))[0].min())
    cara = out[top + int(off * .4):top + int(off * .75)]
    r, g, b = (cara[..., i].astype(int) for i in range(3))
    m = (np.maximum(g, b) - r > 5) & (r + g + b > 135) & (cara[..., 3] > 200)
    luz = (r + g + b) / 3
    for i, f in enumerate((.85, .62, .45)):
        cara[..., i] = np.where(m, luz * f, cara[..., i]).astype(np.uint8)
    return out


def main() -> None:
    F = leer(VIDEO)
    t0, b0, _ = medidas(recortar(F[0]))
    s = ALTO / (b0 - t0)
    imgs = [escalar(recortar(F[k]), s) for k in CUADROS]
    _, suela, cx_torso = medidas(imgs[0])

    ref_dir = SALIDA / "cris2_idle_L_cab115"
    ref = np.asarray(Image.open(ref_dir / "cris2_idle_L_cab115_00.png").convert("RGBA"))
    info_idle = json.loads((ref_dir / "info.json").read_text())
    imgs = igualar_color(imgs, ref, base=imgs[:1])

    off = info_idle["cuello_desde_arriba"]
    imgs = [ojos_marrones(im, off) for im in imgs]
    top0, _, cx0 = cg.cuello(imgs[0][..., 3])
    pelo0 = pelo(imgs[0], top0)
    pad = 60
    out = []
    for im in imgs:
        top = int(np.where((im[..., 3] > 128).any(1))[0].min())
        cx = cx0 + pelo(im, top) - pelo0
        out.append(cg.agrandar(im, top + off, cx, ESCALA_CABEZA, 0.03 * (ALTO + 20), pad))

    # caja única, lados múltiplos de 4
    py, px = suela + pad, cx_torso
    cajas = [Image.fromarray(i).getbbox() for i in out]
    x0, y0 = min(c[0] for c in cajas) - 8, min(c[1] for c in cajas) - 8
    x1, y1 = max(c[2] for c in cajas) + 8, max(max(c[3] for c in cajas) + 2, py + 4)
    W, H = -(-(x1 - x0) // 4) * 4, -(-(y1 - y0) // 4) * 4
    y0 = y1 - H
    pivote = [round((px - x0) / W, 5), round((y1 - py) / H, 5)]

    dst = SALIDA / NOMBRE
    uni = UNITY / NOMBRE
    for d in (dst, uni):
        d.mkdir(parents=True, exist_ok=True)
    cuadros = []
    for k, im in enumerate(out):
        c = Image.new("RGBA", (W, H))
        c.alpha_composite(Image.fromarray(im).crop((x0, y0, x0 + W, y0 + H)))
        c.save(dst / f"{NOMBRE}_{k:02d}.png", optimize=True)
        shutil.copy(dst / f"{NOMBRE}_{k:02d}.png", uni / f"{NOMBRE}_{k:02d}.png")
        cuadros.append(Image.alpha_composite(Image.new("RGBA", (W, H), (90, 110, 100, 255)), c).convert("RGB").resize((W // 2, H // 2)))

    # punta del MP3 en el último cuadro: lo más a la izquierda de la figura
    a = np.asarray(Image.open(dst / f"{NOMBRE}_{len(out) - 1:02d}.png"))[..., 3] > 128
    xi = int(np.where(a.any(0))[0].min())
    # la altura, del medio del aparato: filas ocupadas 60 px hacia adentro
    ys = np.where(a[:, xi + 60])[0]
    punta = [round(xi / W, 4), round(1 - float(ys.min() + ys.max()) / 2 / H, 4)]
    info = {"frames": len(out), "fps": 12, "tam": [W, H], "pivote": pivote, "punta_mp3": punta, "video": VIDEO, "cuadros": CUADROS}
    (dst / "info.json").write_text(json.dumps(info, indent=1))
    ida_vuelta = cuadros + [cuadros[-1]] * 14 + cuadros[::-1] + [cuadros[0]] * 8
    ida_vuelta[0].save(dst / f"{NOMBRE}_preview.gif", save_all=True, append_images=ida_vuelta[1:], duration=83, loop=0)
    print(info)


if __name__ == "__main__":
    main()

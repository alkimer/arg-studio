#!/usr/bin/env python3
"""idle_kurt: humo, Cristian aparece vestido como Kurt Cobain, saca la guitarra, la rompe contra el piso y vuelve
(autor, 2026-12-15). El humo y el armado son los de sprites_idle_axl.py.

  · Video MiniMax H3 Lite (AIMLAPI, 6 s, 768P), de npc_tocho/kurt/kurt_inicio.png a kurt_final.jpg:
        ~/Documents/BlenderProjects/cris_walk_media/cris_v2_kurt_D_minimax.mp4
  · Para gastar menos memoria, cada cuadro va recortado a su medida con su propio pivote (pivotes.txt) y a 75 px por
    unidad, que es la resolución real del video.

    python3 scripts/sprites_idle_kurt.py      (necesita opencv: usar un venv con cv2)
"""
import json
import shutil

import cv2
import numpy as np
from PIL import Image

import sprites_idle_axl as base
from limpiar_bordes import limpiar_borde, recortar_limpio
from sprites_sacar_mp3 import recortar
from sprites_v2 import SALIDA, UNITY, leer

VIDEO = "cris_v2_kurt_D_minimax.mp4"
NOMBRE = "cris2_idle_kurt_D"
CUADROS = list(range(0, 124, 2))   # 12 fps; después del 92 ya está quieto con el mango en la mano
GOLPE = 62                     # cuadro del video en que la guitarra pega contra el piso
MOVIDOS = (56, 58, 60, 62, 64)   # cuadros borroneados por la velocidad
ALTO = 1165                    # px de suela a pelo en el primer cuadro, a 100 px por unidad
PPU = 75
LUZ = .95
base.W, base.H = 1200, 1720
base.PX, base.PY = 600, 1600
# volutas extra: los pedazos del piso (izquierda) y el mango (derecha)
EXTRA = [(x, y, r, i % 10, 47. * i, 1 - 2 * (i % 2), .08 * (i % 5)) for i, (x, y, r) in enumerate(
    [(-1.3, .03, 1.), (-1.75, .05, 1.), (-2.2, .03, 1.), (-2.5, .06, .8), (-1.55, .0, .9), (-2.0, .0, .9), (-1.2, .12, .9),
     (1.3, .30, 1.), (1.7, .27, 1.), (2.0, .22, .9), (1.35, .42, 1.), (1.9, .36, .9), (1.5, .50, .9), (1.6, .18, .8),
     (-1.35, .45, 1.), (-1.3, .34, .9),
     (2.1, .70, 1.), (2.6, .73, .9), (1.7, .66, 1.), (2.5, .24, 1.), (2.85, .22, .8), (2.4, .33, .9),
     (-2.8, .04, .9), (-2.75, .0, .8), (-2.4, .0, .9), (2.2, .14, .8)])]
base.VOLUTAS = base.VOLUTAS + EXTRA


def limpiar(rgb: np.ndarray) -> np.ndarray:
    """recortar + dos arreglos para el cuadro movido del guitarrazo: nada en Kurt es verde (el verde nunca supera al rojo
    y al azul), y los agujeros chicos que el croma abre dentro de la figura se rellenan con el color de alrededor."""
    rec = recortar(rgb)
    r, g, b = (rec[..., i].astype(int) for i in range(3))
    rec[..., 1] = np.minimum(g, np.maximum(r, b)).astype(np.uint8)
    fig = (rec[..., 3] > 128).astype(np.uint8)
    cerr = cv2.morphologyEx(fig, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    verde = (rgb[..., 1].astype(int) > 215) & (rgb[..., 0] < 60) & (rgb[..., 2] < 60)
    hueco = ((cerr > 0) & (rec[..., 3] < 250) & ~verde).astype(np.uint8)
    if hueco.any():
        rec[..., :3] = cv2.inpaint(rec[..., :3].copy(), cv2.dilate(hueco, np.ones((3, 3), np.uint8)), 5, cv2.INPAINT_TELEA)
        rec[..., 3] = np.maximum(rec[..., 3], cv2.GaussianBlur(hueco * 255, (3, 3), 0))
    return rec


def kurt() -> list[Image.Image]:
    F = leer(VIDEO)
    a0 = recortar_limpio(F[0])
    ys, _ = np.where(a0[..., 3] > 128)
    top, bot = ys.min(), ys.max()
    pies = np.where((a0[bot - (bot - top) // 14:bot, :, 3] > 128).any(0))[0]
    cx, s = (pies.min() + pies.max()) / 2, ALTO / (bot - top)
    out = []
    for k in CUADROS:
        rec = limpiar_borde(limpiar(F[k]), isla=30) if k in MOVIDOS else recortar_limpio(F[k])
        rec[..., :3] = (rec[..., :3] * LUZ).astype(np.uint8)
        im = Image.fromarray(rec).convert("RGBa")
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).convert("RGBA")
        out.append(base.colocar(im, cx * s, bot * s))
    return out


def main() -> None:
    ref = SALIDA / "cris2_idle_D_cab115"
    idle = Image.open(ref / "cris2_idle_D_cab115_00.png").convert("RGBA")
    piv = json.loads((ref / "info.json").read_text())["pivote"]
    cris = base.colocar(idle, piv[0] * idle.width, (1 - piv[1]) * idle.height)
    A = kurt()
    total, cambio = base.CRECE + base.TAPA + base.ABRE, base.CRECE + 1
    figuras = [cris] * cambio + A + [cris] * (total - cambio)
    out = [cris]
    for k, f in enumerate(figuras):
        c = f.copy()
        for ini in (0, len(A)):
            if 0 <= k - ini < total:
                c.alpha_composite(Image.fromarray(base.humo(k - ini)))
        out.append(c)
    out.append(cris)

    dst, uni = SALIDA / NOMBRE, UNITY / NOMBRE
    for d in (dst, uni):
        d.mkdir(parents=True, exist_ok=True)
        for v in d.glob("*.png"):
            v.unlink()
    e, pivotes, prev, area = PPU / 100, [], [], 0
    for k, c in enumerate(out):
        prev.append(Image.alpha_composite(Image.new("RGBA", c.size, (70, 84, 80, 255)), c).convert("RGB").resize((c.width // 2, c.height // 2)))
        c = c.convert("RGBa").resize((round(c.width * e), round(c.height * e)), Image.LANCZOS).convert("RGBA")
        caja = c.getchannel("A").point(lambda v: 255 if v > 3 else 0).getbbox()
        px, py = base.PX * e, base.PY * e
        x0, y1 = caja[0] - 3, max(caja[3] + 3, round(py) + 3)
        w, h = -(-(caja[2] + 3 - x0) // 4) * 4, -(-(y1 - caja[1] + 3) // 4) * 4
        c = c.crop((x0, y1 - h, x0 + w, y1))
        pivotes.append(f"{(px - x0) / w:.6f} {(y1 - py) / h:.6f}")
        area += w * h
        c.save(dst / f"{NOMBRE}_{k:02d}.png", optimize=True)
        shutil.copy(dst / f"{NOMBRE}_{k:02d}.png", uni)
    (dst / "pivotes.txt").write_text("\n".join(pivotes) + "\n")
    prev[0].save(dst / f"{NOMBRE}_preview.gif", save_all=True, append_images=prev[1:], duration=83, loop=0)
    golpe = 1 + cambio + CUADROS.index(GOLPE)
    info = {"frames": len(out), "fps": base.FPS, "ppu": PPU, "video": VIDEO, "cuadros": [CUADROS[0], CUADROS[-1]],
            "cuadro_golpe": golpe, "MB_en_memoria": round(area / 1e6, 1)}
    (dst / "info.json").write_text(json.dumps(info, indent=1))
    print(info)


if __name__ == "__main__":
    main()

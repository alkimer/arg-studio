#!/usr/bin/env python3
"""idle_axl: a Cristian lo envuelve un humo, aparece vestido como Axl Rose, grita «yeaaah» y vuelve (autor, 2026-12-15).

  · Axl: video MiniMax H3 Lite (AIMLAPI, 5 s, 768P) que empieza y termina en npc_tocho/axl/axl_v1.jpg:
        ~/Documents/BlenderProjects/cris_walk_media/cris_v2_axl_D_minimax.mp4
  · Humo: por código (no IA). Tapa el cambio de ropa, así que el primer y el último cuadro son exactamente el
    cuadro 00 del idle de frente y empalman con él.

    python3 scripts/sprites_idle_axl.py      (necesita opencv: usar un venv con cv2)
"""
import json
import shutil

import cv2
import numpy as np
from PIL import Image

from limpiar_bordes import recortar_limpio as recortar
from sprites_v2 import SALIDA, UNITY, leer

VIDEO = "cris_v2_axl_D_minimax.mp4"
NOMBRE = "cris2_idle_axl_D"
CUADROS = list(range(0, 112, 2))   # 12 fps; la boca se abre en el 18 y se cierra en el 88
ALTO_AXL = 1180                    # px de suela a pelo en el primer cuadro (bota y pelo le suman al 1148 del idle)
W, H = 760, 1320                   # lienzo, múltiplos de 4
PX, PY = W // 2, H - 60            # pivote: centro entre los pies, línea de la suela
CRECE, TAPA, ABRE = 9, 2, 13       # cuadros de humo: sube, tapa del todo, se disipa
FPS = 12
LUZ_AXL, LUZ_HUMO = .92, .85       # mucha superficie blanca: sin esto brilla de más en las escenas de noche


RNG = np.random.default_rng(1987)


def voluta(rng) -> np.ndarray:
    """Textura de una voluta (premultiplicada, 256×256): bola esponjosa con bordes deshilachados y luz desde arriba."""
    n = 256
    yy, xx = (np.mgrid[0:n, 0:n].astype(np.float32) - n / 2) / (n / 2)
    fbm = sum(cv2.resize(rng.random((c, c)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC) * p
              for c, p in ((4, .45), (8, .28), (16, .17), (32, .10)))
    r = np.sqrt(xx ** 2 + yy ** 2) + (fbm - .5) * .95
    a = np.clip((.80 - r) / .42, 0, 1)
    a = a * a * (3 - 2 * a) * np.clip((1 - np.sqrt(xx ** 2 + yy ** 2)) / .12, 0, 1)
    alt = cv2.GaussianBlur((np.sqrt(np.clip(1 - r ** 2, 0, 1)) + fbm * .9).astype(np.float32), (0, 0), 5)
    gy, gx = np.gradient(alt)
    luz = np.clip(.58 - yy * .22 - xx * .10 + (gy + gx * .5) * 13, 0, 1)[..., None]
    osc, cla = np.array([112, 113, 122], np.float32), np.array([216, 213, 208], np.float32)
    return np.dstack([(osc + (cla - osc) * luz) / 255 * a[..., None], a]).astype(np.float32)


TEX = [voluta(RNG) for _ in range(10)]
# (x −1..1, altura 0..1, tamaño, textura, giro inicial, sentido, retraso al irse), de atrás para adelante
VOLUTAS = [(RNG.uniform(-1, 1), (i * .618) % 1, RNG.uniform(.8, 1.25), i % len(TEX), RNG.uniform(0, 360),
            RNG.choice([-1, 1]), RNG.uniform(0, .45)) for i in range(84)]
# el codo levantado de Axl sobresale a la derecha: volutas propias
VOLUTAS += [(1.25, .80, 1., 2, 40., 1, .2), (1.45, .74, .95, 5, 200., -1, .3), (1.2, .70, 1., 7, 120., 1, .1), (1.5, .80, .8, 3, 300., 1, .35),
             (-.28, .02, .8, 1, 80., 1, .2), (.22, .02, .8, 4, 10., -1, .25)]   # y los zapatos


def humo(k: int) -> np.ndarray:
    """RGBA del cuadro k del humo (0 … CRECE+TAPA+ABRE-1): nace en los pies, sube, tapa, y cada voluta se va sola."""
    sube = (k + 1) / CRECE
    baja = max(0., (k - CRECE - TAPA + 1) / ABRE)
    lienzo = np.zeros((H, W, 4), np.float32)
    for x, y, r, tx, ang, sen, ret in VOLUTAS:
        vida = np.clip((sube - y * .62) / .38, 0, 1)
        ida = np.clip((baja - ret * .7) / .6, 0, 1)     # a cada una le toca irse en un momento distinto
        if vida <= 0 or ida >= 1:
            continue
        vida = 1 - (1 - vida) ** 2
        cx = PX + x * (175 - 45 * y) * (.55 + .45 * vida) + x * 60 * ida + sen * 10 * np.sin(k * .35 + ang)
        cy = PY - 36 - y * 1060 + 70 * (1 - vida) - 90 * ida
        lado = 330 * r * min(1, .72 + y) * (.30 + .70 * vida) * (1 + .35 * ida)
        esc = lado / 256
        M = cv2.getRotationMatrix2D((128, 128), ang + sen * k * 2.2, esc)
        M[0, 2] += cx - 128
        M[1, 2] += cy - 128
        t = cv2.warpAffine(TEX[tx], M, (W, H), flags=cv2.INTER_LINEAR) * float(vida * .93 * (1 - ida) ** 1.4)
        lienzo = t + lienzo * (1 - t[..., 3:])
    borde = np.minimum.reduce([*np.broadcast_arrays(np.arange(W)[None], W - 1 - np.arange(W)[None],
                                                    np.arange(H)[:, None], H - 1 - np.arange(H)[:, None])])
    a = lienzo[..., 3:]
    rgb = np.where(a > 1e-3, lienzo[..., :3] / np.maximum(a, 1e-3), 0)
    a = a * np.clip(borde / 70, 0, 1)[..., None]         # nunca se corta recto contra el borde del lienzo
    return (np.dstack([rgb * LUZ_HUMO, a]) * 255).clip(0, 255).astype(np.uint8)


def colocar(im: Image.Image, px: float, py: float) -> Image.Image:
    c = Image.new("RGBA", (W, H))
    c.paste(im, (round(PX - px), round(PY - py)))
    return c


def axl() -> list[Image.Image]:
    F = leer(VIDEO)
    a0 = recortar(F[0])
    ys, _ = np.where(a0[..., 3] > 128)
    top, bot = ys.min(), ys.max()
    pies = np.where((a0[bot - (bot - top) // 12:bot, :, 3] > 128).any(0))[0]
    cx, s = (pies.min() + pies.max()) / 2, ALTO_AXL / (bot - top)
    out = []
    for k in CUADROS:
        rec = recortar(F[min(k, len(F) - 1)])
        rec[..., :3] = (rec[..., :3] * LUZ_AXL).astype(np.uint8)
        im = Image.fromarray(rec).convert("RGBa")
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).convert("RGBA")
        out.append(colocar(im, cx * s, bot * s))
    return out


def main() -> None:
    ref = SALIDA / "cris2_idle_D_cab115"
    idle = Image.open(ref / "cris2_idle_D_cab115_00.png").convert("RGBA")
    piv = json.loads((ref / "info.json").read_text())["pivote"]
    cris = colocar(idle, piv[0] * idle.width, (1 - piv[1]) * idle.height)
    A = axl()
    total = CRECE + TAPA + ABRE
    cambio = CRECE + 1                       # cuadro del humo en el que se cambia la figura
    ini2 = cambio + len(A) - cambio          # el segundo humo crece sobre el final de Axl
    figuras = [cris] * cambio + A + [cris] * (total - cambio)
    out = [cris]
    for k, f in enumerate(figuras):
        c = f.copy()
        for ini in (0, ini2):
            if 0 <= k - ini < total:
                c.alpha_composite(Image.fromarray(humo(k - ini)))
        out.append(c)
    out.append(cris)

    dst, uni = SALIDA / NOMBRE, UNITY / NOMBRE
    for d in (dst, uni):
        d.mkdir(parents=True, exist_ok=True)
        for v in d.glob("*.png"):
            v.unlink()
    prev = []
    for k, c in enumerate(out):
        c.save(dst / f"{NOMBRE}_{k:02d}.png", optimize=True)
        shutil.copy(dst / f"{NOMBRE}_{k:02d}.png", uni)
        prev.append(Image.alpha_composite(Image.new("RGBA", (W, H), (70, 84, 80, 255)), c).convert("RGB").resize((W // 2, H // 2)))
    prev[0].save(dst / f"{NOMBRE}_preview.gif", save_all=True, append_images=prev[1:], duration=83, loop=0)
    info = {"frames": len(out), "fps": FPS, "tam": [W, H], "pivote": [PX / W, round((H - PY) / H, 5)], "video": VIDEO,
            "cuadros": [CUADROS[0], CUADROS[-1]], "axl_desde": cambio + 1}
    (dst / "info.json").write_text(json.dumps(info, indent=1))
    print(info)


if __name__ == "__main__":
    main()

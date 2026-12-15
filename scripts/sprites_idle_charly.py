#!/usr/bin/env python3
"""idle_charly: humo, Cristian aparece vestido como Charly García, escribe SAY NO MORE en el aire con un aerosol, las
letras quedan un momento, se deshacen, y vuelve a su traje (autor, 2026-12-15). Humo de sprites_idle_axl.py.

  · Video MiniMax H3 Lite (AIMLAPI, 7 s, 768P), de npc_tocho/charly/charly_inicio.png a la misma imagen:
        ~/Documents/BlenderProjects/cris_walk_media/cris_v2_charly_D_minimax.mp4
    El modelo le agregó tres garabatos negros al lado de la mano: sin_garabatos() los borra.
  · Las letras son código (aerosol.py), al ritmo de las tres pasadas de la mano, y van por detrás del brazo.
  · Cada cuadro va recortado a su medida con su pivote (pivotes.txt), a 75 px por unidad, como idle_kurt.

    python3 scripts/sprites_idle_charly.py      (necesita opencv: usar un venv con cv2)
"""
import json
import shutil

import cv2
import numpy as np
from PIL import Image

import sprites_idle_axl as base
from aerosol import Texto
from limpiar_bordes import recortar_limpio
from sprites_v2 import SALIDA, UNITY, leer

VIDEO = "cris_v2_charly_D_minimax.mp4"
NOMBRE = "cris2_idle_charly_D"
CUADROS = [0] * 5 + list(range(4, 144, 2)) + [142] * 9 + list(range(144, 174, 2))   # 12 fps; arranca quieto para que se lo vea posar; el 142 se repite para que se lea
PASADAS = [(41, 59), (68, 87), (96, 116)]      # cuadros del video en que la mano escribe cada palabra
SE_VA = (144, 172)                             # cuadros en que las letras se deshacen
AGITA = 24                                     # sacude la lata: arranca el sonido
ALTO = 1235                                    # px de planta a pelo: más alto que Cristian (1148)
PPU = 75
LUZ = .93
base.W, base.H = 1400, 1560
base.PX, base.PY = 560, 1450
EXTRA = [(x, y, r, i % 10, 47. * i, 1 - 2 * (i % 2), .08 * (i % 5)) for i, (x, y, r) in enumerate(
    [(-1.3, .74, 1.), (-1.7, .78, 1.), (-2.0, .72, .9), (-1.5, .64, 1.), (-1.2, .58, .9), (-1.9, .84, .8), (-1.3, .86, .9),
     (1.2, .44, 1.), (1.6, .40, 1.), (1.9, .37, .8), (1.3, .33, .9), (1.2, .56, .9), (1.5, .50, .8),
     (0., 1.04, .9), (.35, 1.08, .8), (-.35, 1.07, .8), (.1, 1.12, .7), (-.7, .02, .9), (.6, .0, .9), (-.2, .0, .9)])]


def sin_garabatos(F):
    """Tapa con verde los trazos negros: su forma sale de un cuadro en que el brazo ya bajó (144)."""
    f = F[144].astype(int)
    zona = np.zeros(f.shape[:2], bool)
    zona[380:640, 432:670] = True
    m = (zona & (f[..., 1] < 200)).astype(np.uint8)
    n, et, st, _ = cv2.connectedComponentsWithStats(m)
    trazo = np.isin(et, [i for i in range(1, n) if st[i, 0] > 433 and st[i, 4] > 60]).astype(np.uint8)
    trazo = cv2.dilate(trazo, np.ones((13, 13), np.uint8)) > 0
    out = []
    for k, q in enumerate(F):
        q = q.copy()
        if k >= 38:
            r, g, b = (q[..., i].astype(int) for i in range(3))
            cuerpo = ((r > g + 25) & (r > 90)) | ((np.minimum(np.minimum(r, g), b) > 110))     # piel, lata, pico
            cuerpo = cv2.morphologyEx(cuerpo.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
            cerca = cv2.dilate(cuerpo, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0
            q[trazo & ~cerca] = (0, 255, 0)
        out.append(q)
    return out


def main() -> None:
    ref = SALIDA / "cris2_idle_D_cab115"
    idle = Image.open(ref / "cris2_idle_D_cab115_00.png").convert("RGBA")
    piv = json.loads((ref / "info.json").read_text())["pivote"]
    cris = base.colocar(idle, piv[0] * idle.width, (1 - piv[1]) * idle.height)
    base.VOLUTAS = base.VOLUTAS + EXTRA

    F = sin_garabatos(leer(VIDEO))
    a0 = recortar_limpio(F[0])
    ys, _ = np.where(a0[..., 3] > 128)
    top, bot = ys.min(), ys.max()
    pies = np.where((a0[bot - (bot - top) // 14:bot, :, 3] > 128).any(0))[0]
    cx, s = (pies.min() + pies.max()) / 2, ALTO / (bot - top)
    X, Y = (lambda x: base.PX + (x - cx) * s), (lambda y: base.PY + (y - bot) * s)
    texto = Texto(base.W, base.H, [("SAY", X(458), Y(388), 270, 116, -4), ("NO", X(464), Y(478), 200, 116, -3),
                                   ("MORE", X(458), Y(570), 390, 116, -4)], grosor=19)
    A, vistos = [], {}
    for k in CUADROS:
        if k not in vistos:
            rec = recortar_limpio(F[k])
            if k < 24:                              # el brazo sube borroneado y se tiñe de verde
                rec[..., 1] = np.minimum(rec[..., 1], np.maximum(rec[..., 0] * .86, rec[..., 2])).astype(np.uint8)
            rec[..., :3] = (rec[..., :3] * LUZ).astype(np.uint8)
            im = Image.fromarray(rec).convert("RGBa")
            im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS).convert("RGBA")
            fig = base.colocar(im, cx * s, bot * s)
            av = [float(np.clip((k - a) / (b - a), 0, 1)) for a, b in PASADAS]
            ido = float(np.clip((k - SE_VA[0]) / (SE_VA[1] - SE_VA[0]), 0, 1))
            c = Image.new("RGBA", fig.size)
            if av[0] > 0 and ido < 1:
                c = Image.fromarray(texto.cuadro(av, ido, (k - PASADAS[0][0]) / 24))
            c.alpha_composite(fig)
            vistos[k] = c
        A.append(vistos[k])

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
    info = {"frames": len(out), "fps": base.FPS, "ppu": PPU, "video": VIDEO, "cuadros": [CUADROS[0], CUADROS[-1]],
            "cuadro_sonido": 1 + cambio + CUADROS.index(AGITA), "MB_en_memoria": round(area / 1e6, 1)}
    (dst / "info.json").write_text(json.dumps(info, indent=1))
    print(info)


if __name__ == "__main__":
    main()

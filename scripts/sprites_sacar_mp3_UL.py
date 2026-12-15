#!/usr/bin/env python3
"""Cristian saca el MP3 de espaldas, en diagonal arriba a la izquierda (2026-12-15, pasillo de la casa de Jim).

Origen: video MiniMax H3 Lite (5 s, 768P) que empieza en el idle UL de Unity sobre verde (mp3_UL/cris_UL_base_verde.png)
y termina en la pose con el MP3 (mp3_UL/cris_UL_apunta_mp3_verde.png, Nano Banana Pro Edit):
    ~/Documents/BlenderProjects/cris_walk_media/cris_v2_sacar_mp3_UL_minimax.mp4

Como el primer cuadro se armó con el sprite del idle, la correspondencia video → sprite es conocida y no se mide.
Cuadro 0 = el idle real; las piernas y la cabeza son siempre las del idle (el video no las mueve).

    python3 scripts/sprites_sacar_mp3_UL.py      (necesita opencv: usar un venv con cv2)
"""
import json
import shutil

import cv2
import numpy as np
from PIL import Image

import cabeza_grande as cg
from espejar_sacar_mp3 import despremul, premul, suave
from sprites_sacar_mp3 import recortar
from sprites_v2 import SALIDA, UNITY, igualar_color, leer

VIDEO = "cris_v2_sacar_mp3_UL_minimax.mp4"
NOMBRE = "cris2_sacar_mp3_UL_cab115"
CUADROS = [0, *range(6, 24, 2), 26, 30, 34, 37, 41, 45, *range(48, 68, 2)]   # 24–47: busca en el saco, casi quieto
# cómo se armó la base (1024×1536): idle escalado ESC y corrido (X0, Y0)
CAJA = (8, 10, 336, 1134)                       # getbbox de cris2_idle_UL_00
ESC = 1276 / (CAJA[3] - CAJA[1])
X0, Y0 = 650 - (CAJA[0] + CAJA[2]) * ESC / 2, 1330 - CAJA[3] * ESC
IZQ, DER, ARR = 360, 40, 0                      # lienzo extra alrededor del idle
COSTURA = (800, 880)                            # por debajo de las manos, en el lienzo del idle cab115


def main() -> None:
    d = SALIDA / "cris2_idle_UL_cab115"
    info = json.loads((d / "info.json").read_text())
    idle0 = Image.open(d / "cris2_idle_UL_cab115_00.png").convert("RGBA")
    chico = np.asarray(Image.open(SALIDA / "cris2_idle_UL/cris2_idle_UL_00.png").convert("RGBA"))
    W, H = IZQ + idle0.width + DER, ARR + idle0.height
    W += -W % 4
    pad = info["pad_arriba"]
    idle = Image.new("RGBA", (W, H))
    idle.alpha_composite(idle0, (IZQ, ARR))
    idle = np.asarray(idle)

    F = leer(VIDEO)
    v = F.shape[2] / 1024                        # px de video por px de la base
    M = np.float32([[1 / (v * ESC), 0, IZQ - X0 / ESC], [0, 1 / (v * ESC), -Y0 / ESC]])
    imgs = [despremul(cv2.warpAffine(premul(recortar(F[k])), M, (W, H - pad), flags=cv2.INTER_CUBIC)) for k in CUADROS]
    imgs = igualar_color(imgs, idle, base=imgs[:1])

    top, _, _ = cg.cuello(chico[..., 3])
    off = info["cuello_desde_arriba"]
    # La cabeza no se mueve: va la del idle (ya agrandada) en todos los cuadros. El agrandado de cabeza_grande.py no se
    # usa acá porque también deformaría el MP3, que termina a esa altura.
    cuello = top + off + pad
    cabeza = np.where(idle[:cuello - 40, :, 3].max(0) > 60)[0]
    borde = int(cabeza.min()) - 4
    out = []
    for i in imgs:
        c = np.zeros((H, W, 4), np.uint8)
        c[pad:] = i
        c[:cuello, borde:] = idle[:cuello, borde:]
        out.append(c)

    yy = np.mgrid[0:H, 0:W][0].astype(np.float32)
    mezcla = suave(yy, *COSTURA)[..., None]

    def oscuro(a):
        z = a[690:860].astype(np.float32)
        return z[..., :3][(z[..., 3] > 240) & (z[..., :3].max(-1) < 85)].mean(0)

    ref, piernas, cuadros = oscuro(idle), premul(idle), [idle]
    for c in out[1:]:
        f = c.astype(np.float32)
        f[..., :3] = (f[..., :3] + (ref - oscuro(c)) * (1 - suave(f[..., :3].max(-1, keepdims=True), 70, 110))).clip(0, 255)
        cuadros.append(despremul(premul(f) * (1 - mezcla) + piernas * mezcla))

    # recorte parejo a lo ancho, múltiplo de 4
    cajas = [Image.fromarray(c).getbbox() for c in cuadros]
    x0 = max(0, min(c[0] for c in cajas) - 8)
    x1 = min(W, max(c[2] for c in cajas) + 8)
    x1 -= (x1 - x0) % 4
    cuadros = [c[:, x0:x1] for c in cuadros]
    W = x1 - x0

    dst, uni = SALIDA / NOMBRE, UNITY / NOMBRE
    gif = []
    for q in (dst, uni):
        q.mkdir(parents=True, exist_ok=True)
    for k, c in enumerate(cuadros):
        im = Image.fromarray(c)
        im.save(dst / f"{NOMBRE}_{k:02d}.png", optimize=True)
        shutil.copy(dst / f"{NOMBRE}_{k:02d}.png", uni / f"{NOMBRE}_{k:02d}.png")
        gif.append(Image.alpha_composite(Image.new("RGBA", (W, H), (90, 90, 100, 255)), im).convert("RGB").resize((W // 2, H // 2)))
    a = cuadros[-1][..., 3] > 128
    xi = int(np.where(a.any(0))[0].min())
    filas = np.where(a[:, xi + 30])[0]
    sal = {"frames": len(cuadros), "fps": 12, "tam": [W, H],
           "pivote": [round((IZQ - x0 + info["pivote"][0] * idle0.width) / W, 5), info["pivote"][1]],
           "punta_mp3": [round((xi + 10) / W, 4), round(1 - float(filas.min() + 45) / H, 4)], "video": VIDEO, "cuadros": CUADROS}
    (dst / "info.json").write_text(json.dumps(sal, indent=1))
    gif = gif + [gif[-1]] * 14 + gif[::-1] + [gif[0]] * 8
    gif[0].save(dst / f"{NOMBRE}_preview.gif", save_all=True, append_images=gif[1:], duration=83, loop=0)
    print(sal)


if __name__ == "__main__":
    main()

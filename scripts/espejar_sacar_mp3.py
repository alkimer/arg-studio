#!/usr/bin/env python3
"""SacarMP3 hacia la derecha, sin generar nada nuevo: sale de espejar la animación izquierda (2026-12-15).

Un espejo solo no alcanza: el traje tiene la rodilla derecha rota, que hacia la izquierda no se ve. Por eso de la
cadera para arriba va el espejo y de los muslos para abajo las piernas del idle R real (el video no las mueve).
  · cuadro 0 = el idle R tal cual: arranca y termina sin salto.
  · el torso espejado se lleva a las medidas del idle R (el saco termina unos px más abajo).
  · el tono del traje se iguala al del idle R, cuadro por cuadro.

    python3 scripts/espejar_sacar_mp3.py      (necesita opencv: usar un venv con cv2)
"""
import json
import shutil

import cv2
import numpy as np
from PIL import Image

from sprites_v2 import SALIDA, UNITY

ORIGEN, NOMBRE = "cris2_sacar_mp3_L_cab115", "cris2_sacar_mp3_R_cab115"
W, H = 640, 1172          # múltiplos de 4; mismo alto que el idle R
PX = 190                  # columna del pivote
# filas (lienzo del idle R): hombros, borde del saco y tramo donde se pasa del espejo a las piernas reales
HOMBRO, SACO_ORIGEN, SACO_R = 232, 592, 566
COSTURA = (668, 745)      # debajo de las manos del idle R y arriba de la rodilla rota


def suave(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def premul(a):
    f = a.astype(np.float32)
    f[..., :3] *= f[..., 3:] / 255
    return f


def despremul(f):
    out = f.copy()
    out[..., :3] = f[..., :3] * 255 / np.maximum(f[..., 3:], 1e-3)
    return out.clip(0, 255).round().astype(np.uint8)


def bordes(a, y):
    xs = np.where(a[y - 3:y + 4, :, 3].mean(0) > 128)[0]
    return float(xs.min()), float(xs.max())


def main() -> None:
    d_idle = SALIDA / "cris2_idle_R_cab115"
    piv_r = json.loads((d_idle / "info.json").read_text())["pivote"]
    idle0 = Image.open(d_idle / "cris2_idle_R_cab115_00.png").convert("RGBA")
    info = json.loads((SALIDA / ORIGEN / "info.json").read_text())
    n, (w0, h0) = info["frames"], info["tam"]

    idle = Image.new("RGBA", (W, H))
    idle.alpha_composite(idle0, (round(PX - piv_r[0] * idle0.width), H - idle0.height))
    idle = np.asarray(idle)
    px_l = (1 - info["pivote"][0]) * w0
    dx, dy = PX - px_l, (H - piv_r[1] * idle0.height) - (h0 - info["pivote"][1] * h0)

    def cargar(k):
        im = cv2.flip(np.asarray(Image.open(SALIDA / ORIGEN / f"{ORIGEN}_{k:02d}.png").convert("RGBA")), 1)
        return cv2.warpAffine(premul(im), np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), flags=cv2.INTER_CUBIC)

    crudos = [cargar(k) for k in range(n)]

    # vertical: hasta el hombro igual, el torso se comprime hasta el borde del saco del idle R, después solo corrido
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    src_y = np.interp(yy[:, 0], [0, HOMBRO, SACO_R, H], [0, HOMBRO, SACO_ORIGEN, H + SACO_ORIGEN - SACO_R]).astype(np.float32)
    # horizontal: en la costura el ancho de las piernas espejadas es el de las reales; hacia arriba se suelta
    ys = COSTURA[0]
    ultimo = despremul(crudos[-1])
    l0, r0 = bordes(ultimo, int(src_y[ys]))
    l1, r1 = bordes(idle, ys)
    esc, cor = (r0 - l0) / (r1 - l1), l0 - l1 * (r0 - l0) / (r1 - l1)
    # el resto del cuerpo, corrido para que la cara caiga donde la del idle R
    cara = bordes(despremul(crudos[0]), 118)[1] - bordes(idle, 118)[1]
    print(f"bordes piernas {l0, r0} → {l1, r1}; corrimiento de la cara {cara:.1f}")
    t = suave(yy, SACO_R - 120, ys)
    map_x = (xx + cara) * (1 - t) + (xx * esc + cor) * t
    map_y = np.repeat(src_y[:, None], W, 1)

    def oscuro(img, y0, y1):
        z = img[y0:y1].astype(np.float32)
        m = (z[..., 3] > 240) & (z[..., :3].max(-1) < 85)
        return z[..., :3][m]

    ref = oscuro(idle, 590, 760).mean(0)
    mezcla = suave(yy, *COSTURA)[..., None]
    piernas = premul(idle)
    cuadros = [idle]
    for k in range(1, n):
        im = despremul(cv2.remap(crudos[k], map_x.astype(np.float32), map_y, cv2.INTER_CUBIC)).astype(np.float32)
        dif = ref - oscuro(im, 690, 760).mean(0)
        luz = im[..., :3].max(-1, keepdims=True)
        im[..., :3] = (im[..., :3] + dif * (1 - suave(luz, 70, 110))).clip(0, 255)
        cuadros.append(despremul(premul(im) * (1 - mezcla) + piernas * mezcla))

    dst, uni = SALIDA / NOMBRE, UNITY / NOMBRE
    for d in (dst, uni):
        d.mkdir(parents=True, exist_ok=True)
    gif = []
    for k, c in enumerate(cuadros):
        im = Image.fromarray(c)
        im.save(dst / f"{NOMBRE}_{k:02d}.png", optimize=True)
        shutil.copy(dst / f"{NOMBRE}_{k:02d}.png", uni / f"{NOMBRE}_{k:02d}.png")
        gif.append(Image.alpha_composite(Image.new("RGBA", (W, H), (110, 90, 70, 255)), im).convert("RGB").resize((W // 2, H // 2)))
    a = cuadros[-1][..., 3] > 128
    xi = int(np.where(a.any(0))[0].max())
    filas = np.where(a[:, xi - 60])[0]
    salida = {"frames": n, "fps": 12, "tam": [W, H], "pivote": [round(PX / W, 5), round(piv_r[1] * idle0.height / H, 5)],
              "punta_mp3": [round(xi / W, 4), round(1 - float(filas.min() + filas.max()) / 2 / H, 4)], "origen": ORIGEN + " espejado"}
    (dst / "info.json").write_text(json.dumps(salida, indent=1))
    gif = gif + [gif[-1]] * 14 + gif[::-1] + [gif[0]] * 8
    gif[0].save(dst / f"{NOMBRE}_preview.gif", save_all=True, append_images=gif[1:], duration=83, loop=0)
    print(salida)


if __name__ == "__main__":
    main()

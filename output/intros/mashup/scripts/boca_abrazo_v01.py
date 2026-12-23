#!/usr/bin/env python3
"""Boca cerrada de Wipi al empezar el abrazo (23/12/2026).

Marco sobre la v06: «luego de "All green bro" Wipi mueve la boca como que dice algo; eso sacarlo». En el clip de Kling
del abrazo (cris2_abrazo_DR) Wipi abre la boca con los dientes a la vista entre los cuadros 3 y 11; en el 2 y desde el 12
la tiene cerrada. Cortar esos cuadros hace saltar las caras (medido), así que se le pinta la boca cerrada: en cada cuadro
3-11 se trae la zona de la boca del cuadro cerrado más cercano (2 o 12), alineada a la cara del cuadro con ECC
(rotación + traslación, la cara se inclina) y pegada dentro de una elipse con borde suave. No se funden cuadros enteros:
solo se reemplaza la boca.

Lee y escribe sprites/_sin_mirada/cris2_abrazo_DR (la copia sin tocar queda en sprites/_sin_boca/cris2_abrazo_DR); después
hay que correr mirada_reencuentro_v02.py, que arma sprites/cris2_abrazo_DR desde _sin_mirada.

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/boca_abrazo_v01.py [--hoja revision.png]
"""
import argparse
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
SP = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"
CLIP = "cris2_abrazo_DR"
DESTINO = SP / "_sin_mirada" / CLIP
ORIGEN = SP / "_sin_boca" / CLIP
CARA = (462, 232, 628, 330)          # x0, y0, x1, y1: cara de Wipi (sin el gorro) en el lienzo del abrazo
BOCA = (482, 268, 590, 318)          # caja donde puede estar la boca en esos cuadros
FUENTE = {t: (2 if t <= 6 else 12) for t in range(3, 12)}


def cargar(k):
    return np.asarray(Image.open(ORIGEN / f"{CLIP}_{k:03d}.png").convert("RGBA")).astype(np.float32)


def gris(im):
    a = im[..., 3:4] / 255
    return cv2.cvtColor((im[..., :3] * a + 128 * (1 - a)).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)


def centro_boca(im):
    """Centro de la boca: píxeles oscuros (labios, interior) o dientes dentro de la caja de la boca."""
    x0, y0, x1, y1 = BOCA
    r = im[y0:y1, x0:x1]
    L = r[..., :3].mean(2)
    m = (r[..., 3] > 200) & ((L < 55) | (L > 190))
    ys, xs = np.nonzero(m)
    return (x0 + xs.mean(), y0 + ys.mean()) if len(xs) > 20 else ((x0 + x1) / 2, (y0 + y1) / 2)


def alinear(t_img, s_img):
    """Euclídea que lleva coordenadas del cuadro destino a las del fuente, con la cara sin la boca."""
    x0, y0, x1, y1 = CARA
    T, S = gris(t_img)[y0:y1, x0:x1], gris(s_img)[y0:y1, x0:x1]
    mask = (t_img[y0:y1, x0:x1, 3] > 200).astype(np.uint8)
    bx0, by0, bx1, by1 = BOCA
    mask[by0 - y0:by1 - y0, bx0 - x0:bx1 - x0] = 0
    w = np.eye(2, 3, dtype=np.float32)
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5)
    cc, w = cv2.findTransformECC(T, S, w, cv2.MOTION_EUCLIDEAN, crit, mask, 5)
    # a coordenadas del lienzo entero
    A = np.vstack([w, [0, 0, 1]])
    D = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], np.float32)
    return (D @ A @ np.linalg.inv(D))[:2], cc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoja", type=Path)
    a = ap.parse_args()
    if not ORIGEN.exists():
        ORIGEN.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(DESTINO, ORIGEN)
    h, w = cargar(0).shape[:2]
    filas = []
    for t, s in FUENTE.items():
        T, S = cargar(t), cargar(s)
        M, cc = alinear(T, S)
        S_al = cv2.warpAffine(S, M, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        cx, cy = centro_boca(T)
        cxs, cys = centro_boca(S_al)
        cx, cy = (cx + cxs) / 2, (cy + cys) / 2
        m = np.zeros((h, w), np.float32)
        cv2.ellipse(m, (int(round(cx)), int(round(cy + 3))), (46, 21), 0, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), 3.0)
        m *= (T[..., 3] > 200) & (S_al[..., 3] > 200)
        out = T.copy()
        out[..., :3] = T[..., :3] * (1 - m[..., None]) + S_al[..., :3] * m[..., None]
        Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(DESTINO / f"{CLIP}_{t:03d}.png")
        print(f"cuadro {t}: boca del {s}, ECC {cc:.3f}, centro ({cx:.0f}, {cy:.0f})")
        filas.append((t, T, out))
    if a.hoja:
        x0, y0, x1, y1 = 460, 230, 630, 330
        def rec(im):
            al = im[..., 3:4] / 255
            return Image.fromarray((im[..., :3] * al + 128 * (1 - al)).astype(np.uint8)).crop((x0, y0, x1, y1)).resize(((x1 - x0) * 2, (y1 - y0) * 2))
        W = Image.new("RGB", ((x1 - x0) * 2 * 2, (y1 - y0) * 2 * len(filas)))
        for i, (t, T, o) in enumerate(filas):
            W.paste(rec(T), (0, i * (y1 - y0) * 2)); W.paste(rec(o), ((x1 - x0) * 2, i * (y1 - y0) * 2))
        W.save(a.hoja)


if __name__ == "__main__":
    main()

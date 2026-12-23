#!/usr/bin/env python3
"""Boca cerrada en el idle girado de Wipi (23/12/2026).

Marco sobre reencuentro-casa-v01: «Wipi abre la boca pero no habla». El bucle wipi_girada_izq_idle (60 cuadros, ida y vuelta)
pela los dientes en los cuadros 10-12 y en sus espejos 48-50. Saltear esos cuadros hace saltar los ojos, así que se les
pinta la boca cerrada del vecino (9 para 10 y 11, 13 para 12), alineada con ECC y pegada en una elipse de borde suave.
Los ojos y el cuerpo quedan como estaban. Los espejos 48-50 son copias exactas de 12-10.

Escribe en sprites/wipi_girada_izq_idle (originales en sprites/_sin_boca/wipi_girada_izq_idle) y en la carpeta de Unity.

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/boca_idle_girada_v01.py [--hoja revision.png]
"""
import argparse
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
SP = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"
UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Wipi/Sprites"
CLIP = "wipi_girada_izq_idle"
CARA = (40, 60, 135, 130)
BOCA = (52, 100, 104, 124)
CENTRO, RADIOS = (78, 113), (28, 12)
FUENTE = {10: 9, 11: 9, 12: 13}
ESPEJO = {48: 12, 49: 11, 50: 10}


def cargar(d, k):
    return np.asarray(Image.open(d / f"{CLIP}_{k:03d}.png").convert("RGBA")).astype(np.float32)


def gris(im):
    a = im[..., 3:4] / 255
    return cv2.cvtColor((im[..., :3] * a + 128 * (1 - a)).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hoja", type=Path)
    a = ap.parse_args()
    dst, org = SP / CLIP, SP / "_sin_boca" / CLIP
    if not org.exists():
        shutil.copytree(dst, org)
    h, w = cargar(org, 0).shape[:2]
    hechos, filas = {}, []
    for t, s in FUENTE.items():
        T, S = cargar(org, t), cargar(org, s)
        x0, y0, x1, y1 = CARA
        mask = (T[y0:y1, x0:x1, 3] > 200).astype(np.uint8)
        mask[BOCA[1] - y0:BOCA[3] - y0, BOCA[0] - x0:BOCA[2] - x0] = 0
        M = np.eye(2, 3, dtype=np.float32)
        cc, M = cv2.findTransformECC(gris(T)[y0:y1, x0:x1], gris(S)[y0:y1, x0:x1], M, cv2.MOTION_EUCLIDEAN,
                                     (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), mask, 5)
        A = np.vstack([M, [0, 0, 1]])
        D = np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], np.float32)
        Mf = (D @ A @ np.linalg.inv(D))[:2]
        S_al = cv2.warpAffine(S, Mf, (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        m = np.zeros((h, w), np.float32)
        cv2.ellipse(m, CENTRO, RADIOS, -4, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), 2.0) * ((T[..., 3] > 200) & (S_al[..., 3] > 200))
        out = T.copy()
        out[..., :3] = T[..., :3] * (1 - m[..., None]) + S_al[..., :3] * m[..., None]
        hechos[t] = np.clip(out, 0, 255).astype(np.uint8)
        print(f"cuadro {t}: boca del {s}, ECC {cc:.3f}")
        filas.append((T, out))
    for t, s in ESPEJO.items():
        hechos[t] = hechos[s]
    for t, im in hechos.items():
        for d in (dst, UNITY / CLIP):
            Image.fromarray(im).save(d / f"{CLIP}_{t:03d}.png")
    if a.hoja:
        def rec(im):
            al = im[..., 3:4] / 255
            return Image.fromarray((im[..., :3] * al + 128 * (1 - al)).astype(np.uint8)).crop((30, 60, 140, 130)).resize((330, 210), Image.NEAREST)
        W = Image.new("RGB", (660, 210 * len(filas)))
        for i, (T, o) in enumerate(filas):
            W.paste(rec(T), (0, i * 210)); W.paste(rec(o), (330, i * 210))
        W.save(a.hoja)


if __name__ == "__main__":
    main()

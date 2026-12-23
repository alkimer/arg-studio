#!/usr/bin/env python3
"""Tono de Cristian en el abrazo del reencuentro v02 (23/12/2026).

En el corte de Cuclillas_DR_000 a Abrazo_DR_000 Cristian se oscurecía y se enfriaba de golpe: el color del abrazo se
había igualado con las estadísticas del cuadro entero, que incluye a Wipi (verde y terracota), contra Cristian solo.
Acá se ajusta solo a Cristian: una curva por canal (lineal, robusta) ajustada píxel a píxel entre Abrazo_DR_000 y
Cuclillas_DR_000, que son la misma pose (el abrazo de Kling arranca de ese cuadro), alineados por sus pivotes. En cada
cuadro del abrazo la curva se aplica según cuánto de cada píxel es Cristian (clasificador de color entrenado en el cuadro 0,
donde Cristian y Wipi no se tocan); Wipi queda como estaba, que ya coincide con la del juego.

Trabaja sobre sprites/_sin_mirada/cris2_abrazo_DR (la base de mirada_reencuentro_v02.py); la primera vez guarda la
versión anterior en sprites/_sin_color/cris2_abrazo_DR y siempre lee de ahí. Después hay que correr la mirada otra vez.

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/color_abrazo_v02.py
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
SP = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"
AB = "cris2_abrazo_DR"
SIN = SP / "_sin_color" / AB
BASE = SP / "_sin_mirada" / AB


def leer(p):
    return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32)


def pivote_px(nombre, im):
    px, py = json.loads((SP / nombre / "info.json").read_text())["pivote"]
    H, W = im.shape[:2]
    return px * W, H - py * H


def lab(rgb):
    return cv2.cvtColor((rgb / 255).astype(np.float32), cv2.COLOR_RGB2LAB)


def main():
    if not SIN.exists():
        SIN.mkdir(parents=True)
        for f in BASE.glob(f"{AB}_[0-9]*.png"):
            shutil.copy2(f, SIN / f.name)
    fs = sorted(SIN.glob(f"{AB}_[0-9]*.png"))
    a0 = leer(fs[0])
    c0 = leer(SP / "_sin_mirada/cris2_cuclillas_DR/cris2_cuclillas_DR_000.png")
    # cuclillas 000 llevado al lienzo del abrazo por los pivotes, y afinado con correlación de fase
    (ax, ay), (cx, cy) = pivote_px(AB, a0), pivote_px("cris2_cuclillas_DR", c0)
    H, W = a0.shape[:2]
    M = np.float32([[1, 0, ax - cx], [0, 1, ay - cy]])
    c0a = cv2.warpAffine(c0, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    g = lambda x: cv2.cvtColor(x[..., :3].astype(np.float32), cv2.COLOR_RGB2GRAY) * (x[..., 3] > 200)
    (dx, dy), _ = cv2.phaseCorrelate(g(c0a), g(a0))
    M[0, 2] += dx
    M[1, 2] += dy
    c0a = cv2.warpAffine(c0, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    cris = (c0a[..., 3] > 250) & (a0[..., 3] > 250)
    # solo zonas lisas: en los bordes medio píxel de diferencia de pose mezcla colores
    gr = cv2.morphologyEx(g(a0), cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
    ok = cris & (gr < 25)
    curvas = []
    for ch in range(3):
        x, y = a0[..., ch][ok], c0a[..., ch][ok]
        A = np.vstack([x, np.ones_like(x)]).T
        w = np.ones_like(x)
        for _ in range(4):                                   # mínimos cuadrados con pesos de Huber
            p = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]
            r = np.abs(A @ p - y)
            w = np.minimum(1, 12 / np.maximum(r, 1e-3))
        curvas.append(p)
    print("ajuste px", round(dx, 2), round(dy, 2), "curvas (ganancia, desplazamiento)", [tuple(np.round(p, 3)) for p in curvas])
    # clasificador Cristian / Wipi en el cuadro 0: Wipi es lo opaco del abrazo que no cubre la silueta de cuclillas
    wipi = (a0[..., 3] > 250) & (cv2.dilate((c0a[..., 3] > 30).astype(np.uint8), np.ones((9, 9), np.uint8)) == 0)
    Lc, Lw = lab(a0[..., :3])[cris], lab(a0[..., :3])[wipi]
    rng = np.random.default_rng(0)
    Lc = Lc[rng.choice(len(Lc), min(6000, len(Lc)), replace=False)]
    Lw = Lw[rng.choice(len(Lw), min(6000, len(Lw)), replace=False)]
    knn = cv2.ml.KNearest_create()
    knn.train(np.vstack([Lc, Lw]).astype(np.float32), cv2.ml.ROW_SAMPLE,
              np.concatenate([np.ones(len(Lc)), np.zeros(len(Lw))]).astype(np.float32))
    print("Cristian", int(cris.sum()), "Wipi", int(wipi.sum()), "px en el cuadro 0")
    for k, f in enumerate(fs):
        im = leer(f)
        op = im[..., 3] > 0
        _, res, _, _ = knn.findNearest(lab(im[..., :3])[op].astype(np.float32), 7)
        p = np.zeros(op.shape, np.float32)
        p[op] = res.ravel()
        p = cv2.GaussianBlur(p, (0, 0), 2.0)
        if k == 0:
            p = np.maximum(p, cris.astype(np.float32))          # en el cuadro 0 se sabe exacto
            p = np.where(wipi, 0, p)
        out = im.copy()
        for ch, (ga, de) in enumerate(curvas):
            out[..., ch] = im[..., ch] * (1 - p) + (im[..., ch] * ga + de) * p
        Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(BASE / f.name, optimize=True)
    # control: diferencia con cuclillas 000 en la zona de Cristian, antes y después
    n0 = leer(BASE / fs[0].name)
    print("diferencia media con cuclillas en Cristian: antes", np.abs(a0[..., :3] - c0a[..., :3])[ok].mean(0).round(1),
          "después", np.abs(n0[..., :3] - c0a[..., :3])[ok].mean(0).round(1))


if __name__ == "__main__":
    main()

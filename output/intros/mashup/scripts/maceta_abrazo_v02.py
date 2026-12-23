#!/usr/bin/env python3
"""Sombra de la maceta de Wipi durante el abrazo del reencuentro v02 (23/12/2026).

El abrazo lo dibuja Cristian (Abrazo_DR trae a Wipi) y el sprite de Wipi se tenía que ocultar; con él se iba su sombra
(SombrasPersonaje la apaga si el sprite está oculto o transparente), y la maceta quedaba flotando sin sombra. Sin tocar
ese script: mientras dura el abrazo Wipi pasa a WipiMacetaAbrazo, que es solo la maceta de cada cuadro del abrazo llevada a
la escala y el lugar del sprite de Wipi. Wipi se dibuja detrás de Cristian (orden −150 contra ~6), así que esa maceta
queda tapada por la del abrazo (se achica 2 px para que no asome el borde) y lo único que se ve es su sombra, que sigue a
la maceta cuando Cristian la acerca (se corre ~38 px del sprite entre los cuadros 40 y 60).

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/maceta_abrazo_v02.py
"""
from __future__ import annotations

import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
SP = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"
AB, IDLE, SAL = "cris2_abrazo_DR", "wipi_girada_izq_idle", "wipi_maceta_abrazo"
ESC = (0.26 * 1.45 / 100) * 191          # px de Wipi por px del abrazo: Cristian 0,377/100 u por px, Wipi 1/191


def leer(p):
    return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32)


def maceta(im):
    R, G, B = im[..., 0], im[..., 1], im[..., 2]
    H, W = im.shape[:2]
    m = (im[..., 3] > 200) & (R > G + 30) & (G > B)
    m &= (np.arange(H)[:, None] > 0.62 * H)
    m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2:
        return np.zeros((H, W), bool)
    k = 1 + int(np.argmax(st[1:, 4]))
    m = (lab == k).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(m, cs, -1, 1, -1)
    return m > 0


def main():
    """La maceta es la del idle 000 de Wipi (la que trae dibujada el primer cuadro del abrazo, en el mismo lugar), sin la
    planta; en cada cuadro se corre lo que se corre la maceta del abrazo (seguida con un template de su parte de abajo)."""
    fs = sorted((SP / AB).glob(f"{AB}_[0-9]*.png"))
    idle = leer(SP / IDLE / f"{IDLE}_000.png")
    Hw, Ww = idle.shape[:2]
    mi = maceta(idle)
    ys, xs = np.where(mi)
    # todo lo de la fila del borde de la maceta para abajo, aunque no sea terracota (sombras del propio barro)
    borde = ys.min()
    base = idle.copy()
    cuerpo = np.zeros(mi.shape, bool)
    cuerpo[borde:] = idle[borde:, :, 3] > 128
    cuerpo &= (np.arange(Ww)[None, :] >= xs.min() - 2) & (np.arange(Ww)[None, :] <= xs.max() + 2)
    al = cv2.erode(cuerpo.astype(np.uint8), np.ones((5, 5), np.uint8))   # 2 px adentro de la del abrazo
    base[..., 3] = al * 255
    # seguimiento de la maceta en el abrazo: parte de abajo del cuadro 0 contra cada cuadro (gris, solo opaco)
    g = lambda a: (cv2.cvtColor(a[..., :3].astype(np.uint8), cv2.COLOR_RGB2GRAY) * (a[..., 3] > 200)).astype(np.float32)
    a0 = leer(fs[0])
    m0 = maceta(a0)
    y0, x0 = np.where(m0)
    caja = (x0.min(), int(y0.min() + 0.45 * (y0.max() - y0.min())), x0.max() + 1, y0.max() + 1)
    tpl = g(a0)[caja[1]:caja[3], caja[0]:caja[2]]
    out = SP / SAL
    out.mkdir(exist_ok=True)
    movs = []
    for k, f in enumerate(fs):
        a = g(leer(f))
        X0, X1 = max(caja[0] - 70, 0), min(caja[2] + 70, a.shape[1])
        Y0, Y1 = max(caja[1] - 12, 0), min(caja[3] + 12, a.shape[0])
        r = cv2.matchTemplate(a[Y0:Y1, X0:X1], tpl, cv2.TM_CCOEFF_NORMED)
        _, sc, _, (lx, ly) = cv2.minMaxLoc(r)
        dx, dy = (X0 + lx - caja[0]) * ESC, (Y0 + ly - caja[1]) * ESC
        movs.append((k, round(dx, 1), round(dy, 1), round(sc, 2)))
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        w = cv2.warpAffine(base, M, (Ww, Hw), flags=cv2.INTER_LINEAR, borderValue=0)
        w[..., 3] = (w[..., 3] > 128) * 255
        Image.fromarray(w.clip(0, 255).astype(np.uint8)).save(out / f"{SAL}_{k:03d}.png", optimize=True)
    for m in movs[::10]:
        print("cuadro %d: corrimiento %.1f, %.1f px de Wipi (calce %.2f)" % m)
    info = json.loads((SP / IDLE / "info.json").read_text())
    (out / "info.json").write_text(json.dumps({"frames": len(fs), "tam": [Ww, Hw], "pivote": info["pivote"], "fps": 24,
                                               "origen": "maceta del idle 000 de Wipi, corrida como la de cris2_abrazo_DR"}, indent=1))
    print(len(fs), "cuadros →", out)


if __name__ == "__main__":
    main()

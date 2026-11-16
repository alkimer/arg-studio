#!/usr/bin/env python3
"""Fuego animado del fogón del living de la casa de los padres de Cristian.

Parte del recorte del autor, output/escenarios/esc_casa_padres_cristian/fogon.png (230×790, calza
en el fondo living-trazo-alkimer.png en (1442, 0), al píxel). Deja:

    fogon_sprite.png          el fogón entero, rellenado a 232×792 (lados múltiplos de 4: arriba y
                              a la derecha, así el contenido no se corre)
    fogon_fuego_sheet.png     las llamas animadas: solo la boca del hogar (CAJA), 48 cuadros, 24 fps,
                              en loop sin costura
    fogon_fuego_preview.gif

El fuego se mueve deformando solo lo que es llama (píxeles claros y amarillos del hogar):

  · **ondulación** horizontal que crece hacia las puntas de las llamas, y un estirón vertical;
  · **parpadeo** de brillo de las llamas;
  · leños, parrilla y ladrillos quedan quietos.

Todas las frecuencias en el tiempo son enteras sobre el largo del loop, así el último cuadro empalma
con el primero.

    python3 scripts/fuego_fogon.py
"""
from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
CARPETA = REPO / "output/escenarios/esc_casa_padres_cristian"
FOGON = CARPETA / "fogon.png"

CAJA = (108, 452, 220, 616)   # x0, y0, x1, y1 en px del fogón: la boca del hogar (112×164)
BASE_LLAMA = 592              # y de la base de las llamas (arriba de los leños)
N = 48                        # cuadros del loop (2 s a 24 fps)
COLUMNAS = 8


def main() -> None:
    fogon = np.asarray(Image.open(FOGON).convert("RGBA"))
    h, w = fogon.shape[:2]
    relleno = np.zeros(((h + 3) // 4 * 4, (w + 3) // 4 * 4, 4), np.uint8)
    relleno[relleno.shape[0] - h:, :w] = fogon
    Image.fromarray(relleno, "RGBA").save(CARPETA / "fogon_sprite.png")

    x0, y0, x1, y1 = CAJA
    caja = fogon[y0:y1, x0:x1].astype(np.float32)
    rgb = caja[..., :3]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    # Llama: clara y amarilla/naranja clara. Los ladrillos del fondo del hogar son naranja oscuro
    llama = ((r > 200) & (g > 135)).astype(np.float32)
    llama = cv2.GaussianBlur(cv2.dilate(llama, np.ones((5, 5), np.uint8)), (0, 0), 3)
    llama = np.clip(llama * 1.6, 0, 1)
    ys, xs = np.mgrid[0:caja.shape[0], 0:caja.shape[1]].astype(np.float32)
    # Cuánto se mueve según la altura: nada en la base, todo en las puntas
    alto = np.clip((BASE_LLAMA - (ys + y0)) / 110.0, 0, 1) ** 0.8
    peso = llama * alto
    quieto = (0.3 * r + 0.59 * g + 0.11 * b < 95)          # leños y parrilla, oscuros
    quieto &= (ys + y0 > 570)

    cuadros = []
    for t in range(N):
        f = 2 * np.pi * t / N
        dx = (2.6 * np.sin(0.11 * ys - 3 * f) + 1.3 * np.sin(0.23 * ys + 0.07 * xs + 5 * f + 1.1)
              + 0.7 * np.sin(0.05 * xs - 7 * f + 2.3))
        dy = 2.2 * np.sin(0.09 * xs + 4 * f) + 1.6 * np.sin(0.17 * ys - 6 * f + 0.6) - 1.5
        mapa_x = xs - dx * peso
        mapa_y = ys - dy * peso
        movido = cv2.remap(caja, mapa_x, mapa_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        brillo = 1 + 0.10 * np.sin(3 * f) + 0.06 * np.sin(8 * f + 0.7) + 0.04 * np.sin(13 * f + 2.0)
        mov = movido.copy()
        mov[..., :3] = np.clip(movido[..., :3] * (1 + (brillo - 1) * llama[..., None]), 0, 255)
        fuera = 1 - np.clip(llama * 1.5, 0, 1)            # fuera de la llama, el original
        out = mov * (1 - fuera[..., None]) + caja * fuera[..., None]
        out[quieto] = caja[quieto]
        out[..., 3] = caja[..., 3]
        cuadros.append(np.clip(out, 0, 255).astype(np.uint8))

    cw, ch = x1 - x0, y1 - y0
    filas = -(-N // COLUMNAS)
    hoja = np.zeros((filas * ch, COLUMNAS * cw, 4), np.uint8)
    for i, c in enumerate(cuadros):
        hoja[(i // COLUMNAS) * ch:(i // COLUMNAS + 1) * ch, (i % COLUMNAS) * cw:(i % COLUMNAS + 1) * cw] = c
    Image.fromarray(hoja, "RGBA").save(CARPETA / "fogon_fuego_sheet.png")
    gif = [Image.fromarray(c, "RGBA").convert("RGB").resize((cw * 2, ch * 2), Image.NEAREST) for c in cuadros]
    gif[0].save(CARPETA / "fogon_fuego_preview.gif", save_all=True, append_images=gif[1:], duration=42, loop=0)
    print(f"fogón {relleno.shape[1]}x{relleno.shape[0]}, fuego {N} cuadros {cw}x{ch}, hoja {hoja.shape[1]}x{hoja.shape[0]}")


if __name__ == "__main__":
    main()

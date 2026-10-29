#!/usr/bin/env python3
"""Sombras de piso para objetos sueltos de un escenario (camillas, muebles) que se separaron del fondo pintado.

Cada objeto apoya en el piso por unos puntos (las ruedas, las patas). La sombra se arma con:

  · **oclusión**: la huella en el piso (el polígono que forman los apoyos), difuminada. Es la sombra que deja la luz
    de techo justo debajo del objeto.
  · **apoyos**: una mancha chica y más oscura bajo cada rueda o pata, para que el objeto no flote.
  · **luces**: la huella corrida en sentido contrario a cada luz cercana (las mismas fuentes que ArrojaSombra usa
    para Cristian), más larga y más tenue cuanto más lejos está la luz.

Sale un PNG negro con alfa, del tamaño del sprite más un margen igual en los cuatro lados: con el pivot al centro,
se pone en la misma posición que el objeto y queda alineado. En Unity va como hijo del objeto, un orden de dibujo
por debajo.

    python3 scripts/sombras_objetos.py                 # todas
    python3 scripts/sombras_objetos.py camilla-izq-1
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Scenes/Visuals/Morgue"
PPU = 100
MARGEN = 80          # px alrededor del sprite: el difuminado y el corrimiento no se cortan

# Fuentes de luz de la morgue: punto del piso bajo la luz, alcance y fuerza (las de los ArrojaSombra de la escena)
LUCES = {
    "Ventana": ((-6.10, -2.30), 6.0, 1.0),
    "Tubo_centro": ((0.77, -2.80), 5.0, 0.85),
    "Cartel_salida": ((6.42, -1.90), 3.0, 0.35),
    "Tubo_derecha": ((7.47, -2.80), 5.0, 0.8),
}

# nombre: (centro del sprite en el mundo, apoyos en px del sprite (x, y desde arriba), en orden alrededor de la huella)
OBJETOS = {
    # ruedas: adelante-izquierda, adelante-derecha, atrás-derecha, atrás-izquierda
    "camilla-izq-1": ((-2.04, -1.54), [(23, 274), (251, 276), (336, 202), (137, 195)]),
    "camilla-der-1": ((2.11, -1.545), [(23, 257), (251, 258), (205, 178), (15, 180)]),
}

OCLUSION = 0.7       # opacidad de la huella
APOYO = 0.85         # opacidad bajo cada rueda
PROYECTADA = 0.35    # opacidad máxima de la sombra de cada luz
LARGO = 45           # px que se corre la sombra de una luz en el límite de su alcance


def poligono(w: int, h: int, pts: list[tuple[float, float]], dx: float = 0, dy: float = 0, crecer: float = 1.0) -> Image.Image:
    cx, cy = np.mean([p[0] for p in pts]), np.mean([p[1] for p in pts])
    im = Image.new("L", (w, h), 0)
    ImageDraw.Draw(im).polygon([(cx + (x - cx) * crecer + MARGEN + dx, cy + (y - cy) * crecer + MARGEN + dy) for x, y in pts], fill=255)
    return im


def generar(nombre: str) -> Path:
    centro, apoyos = OBJETOS[nombre]
    sprite = Image.open(UNITY / f"{nombre}.png")
    w, h = sprite.width + 2 * MARGEN, sprite.height + 2 * MARGEN
    alfa = np.zeros((h, w), np.float32)

    # oclusión: la huella un poco agrandada, muy difuminada
    huella = poligono(w, h, apoyos, crecer=1.06).filter(ImageFilter.GaussianBlur(14))
    alfa = np.maximum(alfa, np.asarray(huella, np.float32) / 255 * OCLUSION)

    # una sombra por luz, corrida en sentido contrario a la luz (en px de pantalla: y hacia abajo)
    piso = np.array([np.mean([p[0] for p in apoyos]) - sprite.width / 2,
                     sprite.height / 2 - np.mean([p[1] for p in apoyos])]) / PPU + np.array(centro)
    for luz, (pos, alcance, fuerza) in LUCES.items():
        d = piso - np.array(pos)
        dist = float(np.hypot(*d))
        if dist >= alcance or dist < 1e-3:
            continue
        peso = fuerza * (1 - dist / alcance)
        largo = LARGO * dist / alcance
        dx, dy = d[0] / dist * largo, -d[1] / dist * largo
        som = poligono(w, h, apoyos, dx, dy, crecer=1.1).filter(ImageFilter.GaussianBlur(10 + largo * 0.4))
        alfa = np.maximum(alfa, np.asarray(som, np.float32) / 255 * PROYECTADA * min(1.0, peso * 2))
        print(f"  {luz}: a {dist:.1f} u, peso {peso:.2f}, corre {dx:+.0f},{dy:+.0f} px")

    # bajo cada rueda: una elipse chica y oscura
    ruedas = Image.new("L", (w, h), 0)
    dib = ImageDraw.Draw(ruedas)
    for x, y in apoyos:
        x, y = x + MARGEN, y + MARGEN
        dib.ellipse((x - 16, y - 5, x + 16, y + 4), fill=255)
    ruedas = ruedas.filter(ImageFilter.GaussianBlur(3))
    alfa = np.maximum(alfa, np.asarray(ruedas, np.float32) / 255 * APOYO)

    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., 3] = (alfa.clip(0, 1) * 255).astype(np.uint8)
    salida = UNITY / f"{nombre}_sombra.png"
    Image.fromarray(rgba).save(salida, optimize=True)
    print(f"{nombre}: {salida.name} {w}x{h}")
    return salida


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("objetos", nargs="*", help=f"por defecto todos: {', '.join(OBJETOS)}")
    for n in ap.parse_args().objetos or OBJETOS:
        generar(n)


if __name__ == "__main__":
    main()

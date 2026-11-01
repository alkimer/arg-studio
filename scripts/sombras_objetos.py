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
    python3 scripts/sombras_objetos.py camilla-empuje  # una por cuadro de la camilla que empuja Cristian

La camilla del video de empuje (`camilla-empuje/`, la saca `sprites_empujar_camilla.py`) gira y avanza, así que
lleva una sombra por cuadro en `camilla-empuje-sombra/`, del mismo tamaño que el cuadro más el margen (y el relleno hasta múltiplos de 4). Las ruedas
de adelante se detectan en cada cuadro; las de atrás quedan tapadas por las patas en la silueta y se interpolan
entre cuadros marcados a mano.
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

# En Unity los PNG van rellenos con transparente arriba y a la derecha hasta lados múltiplos de 4 (si no, no se
# comprimen y llenan la memoria de video). Los apoyos y las ruedas están marcados sobre el tamaño original.
TAMANO_ORIGINAL = {"camilla-der-1": (284, 263), "camilla-empuje": (649, 514)}


def abrir(ruta: Path, original: tuple[int, int]) -> Image.Image:
    """El sprite sin el relleno de arriba y de la derecha."""
    im = Image.open(ruta)
    return im.crop((0, im.height - original[1], original[0], im.height))


def guardar(rgba: np.ndarray, ruta: Path) -> None:
    """Guarda rellenando arriba y a la derecha hasta múltiplos de 4: el pivote en px desde abajo-izquierda no cambia."""
    h, w = rgba.shape[:2]
    H, W = (h + 3) // 4 * 4, (w + 3) // 4 * 4
    Image.fromarray(np.pad(rgba, ((H - h, 0), (0, W - w), (0, 0)))).save(ruta, optimize=True)


def poligono(w: int, h: int, pts: list[tuple[float, float]], dx: float = 0, dy: float = 0, crecer: float = 1.0) -> Image.Image:
    cx, cy = np.mean([p[0] for p in pts]), np.mean([p[1] for p in pts])
    im = Image.new("L", (w, h), 0)
    ImageDraw.Draw(im).polygon([(cx + (x - cx) * crecer + MARGEN + dx, cy + (y - cy) * crecer + MARGEN + dy) for x, y in pts], fill=255)
    return im


def generar(nombre: str) -> Path:
    centro, apoyos = OBJETOS[nombre]
    sprite = abrir(UNITY / f"{nombre}.png", TAMANO_ORIGINAL[nombre])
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
    guardar(rgba, salida)
    print(f"{nombre}: {salida.name} {w}x{h}")
    return salida


# Camilla del video de empuje: sprites a 183,91 px/u (los de arriba van a 100), con el mismo pivote que el cuadro
EMPUJE = UNITY / "camilla-empuje"
EMPUJE_PPU, EMPUJE_ESCALA = 183.91, 0.9            # escala del hijo camilla-der-1_0
EMPUJE_PIVOTE = (0.62228, 0.51115)                # sobre el cuadro original: el cuadro 0 cae sobre la camilla quieta
EMPUJE_INICIO, EMPUJE_FIN = (2.11, -1.62), (8.158, -1.622)   # marcadores "camilla empuje inicio/fin"
EMPUJE_ARRANCA, EMPUJE_LLEGA = 24, 157             # la camilla avanza en línea recta del cuadro 24 al último
# ruedas de atrás (izquierda, derecha), en px del cuadro: tapadas por las patas en la silueta, marcadas a mano
RUEDAS_ATRAS = {0: ((182, 355), (512, 355)), 40: ((150, 356), (480, 358)), 80: ((105, 359), (438, 357)),
                120: ((58, 365), (400, 358)), 157: ((45, 372), (383, 369))}


def ruedas_adelante(alfa: np.ndarray) -> tuple[tuple[int, int], tuple[int, int]]:
    """Las dos ruedas de adelante son los puntos más bajos de la silueta, una en cada mitad."""
    mask = alfa > 40
    h = mask.shape[0]
    base = np.where(mask.any(0), h - 1 - np.argmax(mask[::-1], 0), 0)
    mitad = mask.shape[1] // 2
    izq, der = int(np.argmax(base[:mitad])), mitad + int(np.argmax(base[mitad:]))
    return (izq, int(base[izq])), (der, int(base[der]))


def generar_empuje() -> None:
    k = EMPUJE_PPU / PPU                            # px del video por px de la camilla original (las dos al 0,9)
    cuadros = sorted(EMPUJE.glob("camilla-empuje_*.png"))
    salida = UNITY / "camilla-empuje-sombra"
    salida.mkdir(exist_ok=True)
    adelante = np.array([ruedas_adelante(np.asarray(abrir(c, TAMANO_ORIGINAL["camilla-empuje"]))[..., 3]) for c in cuadros],
                        np.float32)
    # la detección salta un par de px entre cuadros: mediana móvil
    adelante = np.array([np.median(adelante[max(0, i - 3):i + 4], 0) for i in range(len(cuadros))])
    claves = sorted(RUEDAS_ATRAS)
    atras = np.array([[np.interp(i, claves, [RUEDAS_ATRAS[c][r][e] for c in claves]) for r in range(2) for e in range(2)]
                      for i in range(len(cuadros))]).reshape(-1, 2, 2)
    m = int(MARGEN * k)
    for i, c in enumerate(cuadros):
        sprite = abrir(c, TAMANO_ORIGINAL["camilla-empuje"])
        w, h = sprite.width + 2 * m, sprite.height + 2 * m
        (fl, fr), (bl, br) = adelante[i], atras[i]
        apoyos = [tuple(fl), tuple(fr), tuple(br), tuple(bl)]
        cen = np.mean(apoyos, 0)
        def huella(dx: float = 0, dy: float = 0, crecer: float = 1.0) -> Image.Image:
            im = Image.new("L", (w, h), 0)
            ImageDraw.Draw(im).polygon([(cen[0] + (x - cen[0]) * crecer + m + dx, cen[1] + (y - cen[1]) * crecer + m + dy)
                                        for x, y in apoyos], fill=255)
            return im
        alfa = np.asarray(huella(crecer=1.06).filter(ImageFilter.GaussianBlur(14 * k)), np.float32) / 255 * OCLUSION
        # posición del centro de la huella en el mundo: la camilla va del marcador de inicio al de fin
        t = np.clip((i - EMPUJE_ARRANCA) / (EMPUJE_LLEGA - EMPUJE_ARRANCA), 0, 1)
        pivote = np.array(EMPUJE_INICIO) + t * (np.array(EMPUJE_FIN) - np.array(EMPUJE_INICIO))
        piso = pivote + np.array([cen[0] - EMPUJE_PIVOTE[0] * sprite.width,
                                  (1 - EMPUJE_PIVOTE[1]) * sprite.height - cen[1]]) / (EMPUJE_PPU / EMPUJE_ESCALA)
        for pos, alcance, fuerza in LUCES.values():
            d = piso - np.array(pos)
            dist = float(np.hypot(*d))
            if dist >= alcance or dist < 1e-3:
                continue
            peso = fuerza * (1 - dist / alcance)
            largo = LARGO * k * dist / alcance
            som = huella(d[0] / dist * largo, -d[1] / dist * largo, 1.1).filter(ImageFilter.GaussianBlur(10 * k + largo * 0.4))
            alfa = np.maximum(alfa, np.asarray(som, np.float32) / 255 * PROYECTADA * min(1.0, peso * 2))
        ruedas = Image.new("L", (w, h), 0)
        dib = ImageDraw.Draw(ruedas)
        for x, y in apoyos:
            x, y = x + m, y + m
            dib.ellipse((x - 16 * k, y - 5 * k, x + 16 * k, y + 4 * k), fill=255)
        alfa = np.maximum(alfa, np.asarray(ruedas.filter(ImageFilter.GaussianBlur(3 * k)), np.float32) / 255 * APOYO)
        rgba = np.zeros((h, w, 4), np.uint8)
        rgba[..., 3] = (alfa.clip(0, 1) * 255).astype(np.uint8)
        guardar(rgba, salida / c.name.replace("camilla-empuje_", "camilla-empuje-sombra_"))
    px = (EMPUJE_PIVOTE[0] * sprite.width + m, EMPUJE_PIVOTE[1] * sprite.height + m)
    print(f"camilla-empuje: {len(cuadros)} sombras {w}x{h} (más el relleno), pivote en px desde abajo-izquierda "
          f"({px[0]:.2f}, {px[1]:.2f}) a {EMPUJE_PPU} px/u")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("objetos", nargs="*", help=f"por defecto todos: {', '.join(OBJETOS)}")
    for n in ap.parse_args().objetos or [*OBJETOS, "camilla-empuje"]:
        generar_empuje() if n == "camilla-empuje" else generar(n)


if __name__ == "__main__":
    main()

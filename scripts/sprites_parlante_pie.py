#!/usr/bin/env python3
"""Parlante de pie del pasillo de Jim (item_parlante2): recorte, cable y cono que late.

    python3 scripts/sprites_parlante_pie.py <recorte_original.png> <recorte_editado.png> <mascara.png>

(la máscara es la de la edición: transparente donde se pintó; afuera no se toma nada)

El parlante se pintó DENTRO del fondo (GPT Image 2 con máscara, sobre un recorte de 460×460 px del
fondo `PasilloCasaJim/pasillo-casa-jim.png` desde (210, 10), agrandado a 1024×1024), así que la luz,
la pincelada y la perspectiva son las del escenario. De ahí salen tres piezas:

  · **parlante2_pie.png** — caja, caño y base (GrabCut sembrado con la diferencia contra el fondo,
    relleno: es un objeto sólido). Pivote en el centro del pie, sobre el piso.
  · **parlante2_cable.png** — el cable que se pierde al fondo del pasillo (se sigue su eje y el alfa
    sale de cuánto oscurece el piso original). Va pegado al piso: orden bajo, Cristian pasa por encima.
  · **parlante2_sombra.png** — sombra blanda al pie, como la de las sillas, picada por manchas de sol.
  · Luz entre hojas: manchas cálidas horneadas en el parlante y en el cono (`luz_de_hojas`).
  · **parlante2_cono_loop** — solo la elipse del cono, 48 cuadros a 24 fps (2 s, el mismo loop que los
    rayos de Kelin). Pulso prolijo, de plástico: un golpe por tiempo, siempre igual (bandas_tareas
    T-002). El cono se infla desde el centro (deformación radial) y la tapa toma un brillo leve.

Como lo que hay detrás de cada pieza es el mismo fondo, el alfa suave de los bordes no ensucia: mezcla
el píxel pintado con el original, que son casi iguales.

Todo en lados múltiplos de 4 (memoria sprites-multiplo-de-4). Escala: 1024/460 px por px del fondo;
el fondo está a 100 px/u con escala 0,99, así que los sprites van a PPU = 100·(1024/460) con la misma
escala 0,99 del fondo. Las posiciones en mundo quedan en `piezas.json`.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

REPO = Path(__file__).resolve().parent.parent
SALIDA = REPO / "output/items/item_parlante2"
K = 1024 / 460                      # px del recorte editado por px del fondo
ORIGEN_RECORTE = (210, 10)          # px del fondo donde empieza el recorte
FONDO = dict(centro=(0.02, 0.49), px=(1456, 816), ppu=100, escala=0.99)  # sprite del fondo en Unity
PPU = round(100 * K, 3)

# Zonas en px del recorte editado (1024): lo que es parlante sólido. El resto de lo que cambió es cable.
CAJA = (450, 115, 640, 405)
CANO = (524, 395, 558, 840)
BASE = (472, 835, 605, 935)
CABLE_ARRANQUE = (765, 388)         # donde el cable se pierde al fondo del pasillo
CABLE_FIN_Y = 868                   # donde entra en la base
# Cono (parte móvil, sin el anillo de goma): elipse vertical por la perspectiva del frente.
CONO_C = (579.0, 271.0)
CONO_R = (33.0, 75.0)
TAPA_C = (567.0, 275.0)             # la tapa (domo) está corrida a la izquierda por el tres cuartos
LOOP, FPS = 48, 24


def mult4(n: int) -> int:
    return (n + 3) // 4 * 4


def mundo(gx: float, gy: float) -> tuple[float, float]:
    """px del recorte editado → unidades de Unity."""
    bx = ORIGEN_RECORTE[0] + gx / K
    by = ORIGEN_RECORTE[1] + gy / K
    u = 1 / FONDO["ppu"] * FONDO["escala"]
    return (round(FONDO["centro"][0] + (bx - FONDO["px"][0] / 2) * u, 4),
            round(FONDO["centro"][1] - (by - FONDO["px"][1] / 2) * u, 4))


def recortar(rgba: np.ndarray, caja: tuple[int, int, int, int], pivote_px: tuple[float, float], nombre: str):
    """Guarda rgba[caja] rellenado a múltiplo de 4 (arriba/derecha) y devuelve datos para Unity."""
    x0, y0, x1, y1 = max(caja[0], 0), max(caja[1], 0), min(caja[2], rgba.shape[1]), min(caja[3], rgba.shape[0])
    trozo = rgba[y0:y1, x0:x1]
    w, h = mult4(x1 - x0), mult4(y1 - y0)
    lienzo = np.zeros((h, w, 4), np.uint8)
    lienzo[h - (y1 - y0):, : x1 - x0] = trozo           # relleno arriba y a la derecha
    Image.fromarray(lienzo, "RGBA").save(SALIDA / f"{nombre}.png")
    px, py = pivote_px
    piv = ((px - x0) / w, (y1 - py) / h)                  # Unity: 0..1 desde abajo a la izquierda
    w, h = int(w), int(h)
    return dict(png=f"{nombre}.png", tam=[w, h], ppu=PPU, escala=FONDO["escala"],
                pivote=[round(piv[0], 4), round(piv[1], 4)], pos=mundo(px, py))


def manchas(forma, tam, cobertura, semilla):
    """Manchas orgánicas de luz entre hojas: ruido suavizado y cortado con borde blando."""
    rng = np.random.default_rng(semilla)
    ruido = ndimage.gaussian_filter(rng.standard_normal(forma), tam)
    ruido += 0.5 * ndimage.gaussian_filter(rng.standard_normal(forma), tam / 2.5)
    corte = np.quantile(ruido, 1 - cobertura)
    ancho = ruido.std() * 0.12
    return np.clip((ruido - corte) / ancho, 0, 1)


def luz_de_hojas(forma, xx, yy):
    """Multiplicador de luz por píxel (1 = como está pintado)."""
    peso = np.zeros(forma, np.float32)
    peso[(xx >= CAJA[0]) & (xx < 522) & (yy >= CAJA[1]) & (yy < CAJA[3])] = 1.0      # costado izquierdo
    peso[(xx >= 522) & (xx < CAJA[2]) & (yy >= CAJA[1]) & (yy < CAJA[3])] = 0.35     # frente
    peso[(xx >= CANO[0]) & (xx < CANO[2]) & (yy >= CAJA[3]) & (yy < CANO[3])] = 0.45  # caño
    peso[(xx >= BASE[0]) & (xx < BASE[2]) & (yy >= BASE[1]) & (yy < BASE[3])] = 0.9  # base
    peso = ndimage.gaussian_filter(peso, 6)
    sol = manchas(forma, 15.0, 0.16, 7) * peso
    sol = ndimage.gaussian_filter(sol, 2.5)
    return sol


def aplicar_luz(g, sol):
    """La mancha de sol aclara y calienta (luz de tarde, amarillenta), no solo multiplica: si no, sobre
    el verde de la caja sale verde y parece camuflaje."""
    calido = np.array([255, 190, 90], np.float32)
    luz = g * (1 + 0.45 * sol[..., None]) + calido * (0.28 * sol[..., None])
    return np.clip(luz * (1 - 0.06 * (1 - sol[..., None])), 0, 255)


def sombra_al_pie(forma, pie, xx, yy):
    """Sombra blanda en el piso alrededor de la base, corrida hacia adelante y a la izquierda como la de
    las sillas, cortada por las mismas manchas de sol. PNG aparte, va justo encima del piso."""
    px, py = pie
    nx, ny = (xx - (px - 50)) / 140.0, (yy - (py + 2)) / 40.0
    r = np.sqrt(nx * nx + ny * ny)
    alfa = np.clip(1 - r, 0, 1) ** 0.75 * 0.82
    alfa *= 1 - 0.45 * manchas(forma, 9.0, 0.22, 11)
    color = np.zeros(forma + (3,), np.uint8)
    color[...] = (28, 18, 12)
    rgba_ = np.dstack([color, (alfa * 255).astype(np.uint8)])
    ys, xs = np.nonzero(alfa > 0.01)
    caja = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
    return recortar(rgba_, caja, pie, "parlante2_sombra")


def main(original: str, editado: str, mascara: str) -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    o = np.asarray(Image.open(original).convert("RGB")).astype(np.float32)
    g8 = np.asarray(Image.open(editado).convert("RGB"))
    g = g8.astype(np.float32)
    dif = np.abs(o - g).max(axis=2)
    dif = ndimage.uniform_filter(dif, 3)
    zona = np.asarray(Image.open(mascara).convert("RGBA"))[..., 3] < 128
    dif = dif * ndimage.binary_erosion(zona, iterations=3)

    yy, xx = np.mgrid[: dif.shape[0], : dif.shape[1]]

    def en(c):
        return (xx >= c[0]) & (xx < c[2]) & (yy >= c[1]) & (yy < c[3])

    def sin_migas(m, minimo):
        et, n = ndimage.label(m)
        tam = ndimage.sum(m, et, range(1, n + 1))
        return np.isin(et, [i + 1 for i, t in enumerate(tam) if t > minimo])

    # Parlante: GrabCut sembrado con la diferencia. La diferencia sola deja el caño cortado (es oscuro
    # sobre sombra oscura) y la IA retocó un poco las manchas de sol del piso, así que no alcanza.
    semilla = np.full(dif.shape, cv2.GC_PR_BGD, np.uint8)
    semilla[~zona | ((dif < 5) & zona)] = cv2.GC_BGD
    semilla[dif > 18] = cv2.GC_PR_FGD
    semilla[ndimage.binary_erosion(dif > 45, iterations=1)] = cv2.GC_FGD
    lum = g.mean(axis=2)
    for y in range(CANO[1] + 10, CANO[3] - 15):               # el eje del caño: lo más oscuro de cada fila
        x = CANO[0] + int(np.argmin(lum[y, CANO[0]:CANO[2]]))
        semilla[y, x - 1:x + 2] = cv2.GC_FGD
    modelos = (np.zeros((1, 65)), np.zeros((1, 65)))
    cv2.grabCut(cv2.cvtColor(g8, cv2.COLOR_RGB2BGR), semilla, None, *modelos, 6, cv2.GC_INIT_WITH_MASK)
    frente = (semilla == cv2.GC_FGD) | (semilla == cv2.GC_PR_FGD)
    duro = ndimage.binary_opening(frente & (en(CAJA) | en(CANO) | en(BASE)), iterations=1)
    duro = sin_migas(duro, 2000)
    duro = ndimage.binary_fill_holes(ndimage.binary_closing(duro, iterations=2))
    a_par = ndimage.gaussian_filter(duro.astype(np.float32), 0.8)
    a_par = np.clip((a_par - 0.15) / 0.7, 0, 1)

    # Sol filtrado por las hojas, como en la pared y la tapa de la mesa: manchas cálidas sobre el
    # parlante. Más en el costado izquierdo y la tapa (miran al sol, que viene de atrás a la izquierda)
    # que en el frente. Se hornea en el color del parlante y del cono, así no se corre cuando late.
    g_luz = aplicar_luz(g, luz_de_hojas(g.shape[:2], xx, yy))

    # Cable: se sigue su eje fila por fila (lo más oscuro cerca del punto anterior) y el alfa sale de
    # cuánto más oscuro es que el piso ORIGINAL en ese punto, dentro de una banda alrededor del eje.
    lum_s = ndimage.gaussian_filter(lum, 1.0)
    eje, x = [], float(CABLE_ARRANQUE[0])
    for y in range(CABLE_ARRANQUE[1], CABLE_FIN_Y):
        v = 10 if y < CABLE_FIN_Y - 48 else 14
        xs_ = np.arange(int(x) - v, int(x) + v + 1)
        x = float(xs_[np.argmin(lum_s[y, xs_])])
        eje.append((x, y))
    eje = np.array(eje)
    eje[:, 0] = ndimage.gaussian_filter1d(eje[:, 0], 3)
    trazo = np.zeros(dif.shape, bool)
    finos = np.linspace(0, len(eje) - 1, len(eje) * 4)
    ex = np.interp(finos, np.arange(len(eje)), eje[:, 0])
    ey = np.interp(finos, np.arange(len(eje)), eje[:, 1])
    trazo[np.round(ey).astype(int), np.round(ex).astype(int)] = True
    dist = ndimage.distance_transform_edt(~trazo)
    lejania = np.clip((CABLE_FIN_Y - yy) / (CABLE_FIN_Y - CABLE_ARRANQUE[1]), 0, 1)
    banda = dist <= (9 - 5 * lejania)                         # más ancho cerca, más fino al fondo
    lum_o = o.mean(axis=2)
    a_cab = np.clip((lum_o - lum) / np.maximum(lum_o - 40, 25), 0, 1) * banda
    a_cab = np.clip(a_cab * 1.6, 0, 1)
    a_cab *= np.clip((yy - CABLE_ARRANQUE[1]) / 18, 0, 1)    # se pierde al fondo del pasillo
    a_cab[duro] = 0
    a_cab = ndimage.gaussian_filter(a_cab, 0.5)

    def rgba(alfa, color=g8):
        return np.dstack([color.astype(np.uint8), (alfa * 255).astype(np.uint8)])

    ys, xs = np.nonzero(a_par > 0.02)
    caja_par = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
    pie = (float(np.mean(xs[ys > ys.max() - 6])), float(ys.max() - 4))   # centro de la base, en el piso
    piezas = {"parlante2_pie": recortar(rgba(a_par, g_luz), caja_par, pie, "parlante2_pie")}

    ys, xs = np.nonzero(a_cab > 0.05)
    caja_cab = (xs.min() - 2, ys.min() - 2, xs.max() + 3, ys.max() + 3)
    piezas["parlante2_cable"] = recortar(rgba(a_cab), caja_cab, pie, "parlante2_cable")
    piezas["parlante2_sombra"] = sombra_al_pie(dif.shape, pie, xx, yy)

    # ── Cono: 48 cuadros ───────────────────────────────────────────────────────────────────────────
    cx, cy = CONO_C
    rx, ry = CONO_R
    m = 3
    cono_caja = (int(cx - rx - m), int(cy - ry - m), int(math.ceil(cx + rx + m)), int(math.ceil(cy + ry + m)))
    x0, y0, x1, y1 = cono_caja
    g = g_luz
    base = g[y0:y1, x0:x1]
    h, w = base.shape[:2]
    py, px = np.mgrid[0:h, 0:w].astype(np.float32)
    px += x0
    py += y0
    nx, ny = (px - cx) / rx, (py - cy) / ry
    r = np.sqrt(nx * nx + ny * ny)
    dentro = np.clip((1.0 - r) / 0.08, 0, 1)                  # borde del cono fijo, transición suave
    tx, ty = TAPA_C
    rt = np.sqrt(((px - tx) / 20) ** 2 + ((py - ty) / 22) ** 2)

    def golpe(f: int) -> float:
        """Un golpe por tiempo (4 por loop de 2 s): ataque seco, caída exponencial. Siempre igual."""
        fase = (f % (LOOP // 4)) / (LOOP // 4)
        return math.exp(-fase * 6.0) - 0.12 * math.sin(fase * math.pi)

    cuadros = []
    for f in range(LOOP):
        a = golpe(f)
        k = 0.075 * a * np.clip(1 - r, 0, 1)                  # el centro se acerca: se agranda
        sx = cx + (px - cx) * (1 - k)
        sy = cy + (py - cy) * (1 - k)
        img = np.stack([ndimage.map_coordinates(g[..., c], [sy, sx], order=1, mode="nearest")
                        for c in range(3)], axis=2)
        brillo = 1 + 0.10 * a * np.clip(1 - rt, 0, 1)         # la tapa agarra luz al salir
        img = np.clip(img * brillo[..., None], 0, 255)
        img = img * dentro[..., None] + base * (1 - dentro[..., None])
        alfa = (np.clip((1.0 - r) / 0.05 + 1, 0, 1) * 255).astype(np.uint8)
        cuadros.append(np.dstack([img.astype(np.uint8), alfa]))

    cw, ch = mult4(w), mult4(h)
    cols = 8
    filas = math.ceil(LOOP / cols)
    hoja = np.zeros((ch * filas, cw * cols, 4), np.uint8)
    carpeta = SALIDA / "animaciones/parlante2_cono_loop"
    (carpeta / "frames").mkdir(parents=True, exist_ok=True)
    for i, c in enumerate(cuadros):
        lienzo = np.zeros((ch, cw, 4), np.uint8)
        lienzo[ch - h:, :w] = c
        Image.fromarray(lienzo, "RGBA").save(carpeta / f"frames/frame_{i:03d}.png")
        fy, fx = divmod(i, cols)
        hoja[fy * ch:(fy + 1) * ch, fx * cw:(fx + 1) * cw] = lienzo
    Image.fromarray(hoja, "RGBA").save(carpeta / "parlante2_cono_loop_sheet.png")
    gif = [Image.fromarray(np.asarray(Image.fromarray(c, "RGBA").convert("RGB"))).resize((w * 2, h * 2))
           for c in cuadros]
    gif[0].save(carpeta / "parlante2_cono_loop_preview.gif", save_all=True, append_images=gif[1:],
                duration=int(1000 / FPS), loop=0)
    centro_px = (x0 + w / 2, y1 - h / 2)
    piezas["parlante2_cono_loop"] = dict(
        hoja="animaciones/parlante2_cono_loop/parlante2_cono_loop_sheet.png", cuadro=[int(cw), int(ch)], columnas=cols,
        cuadros=LOOP, fps=FPS, ppu=PPU, escala=FONDO["escala"],
        pivote=[round((w / 2) / cw, 4), round((h / 2) / ch, 4)], pos=mundo(*centro_px))
    piezas["boca_del_cono"] = dict(pos=mundo(cx + rx, cy), nota="borde derecho del cono: de acá salen los rayos")
    (SALIDA / "piezas.json").write_text(json.dumps(piezas, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(piezas, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])

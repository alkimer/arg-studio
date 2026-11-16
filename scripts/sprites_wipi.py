#!/usr/bin/env python3
"""Sprites de Wipi (npc_wip).

    wipi_idle     ← cuadros del loop armado en Blender (fondo verde, 132 cuadros, 5,5 s):
                    ~/Documents/BlenderProjects/wipi_idle_loop.blend renderiza el tramo 53–184 del
                    video wipi_media/wipi_idle_v2.mp4, con los 12 cuadros siguientes fundidos sobre
                    el arranque para que el loop no tenga costura. Se renderiza con
                    `blender -b wipi_idle_loop.blend -a` a wipi_media/wipi_idle_loop/.
    wipi_smoking  ← cuadros de ~/Documents/BlenderProjects/wipi_smoking.blend (135 cuadros, 5,6 s): el
                    video wipi_media/wipi_smoking_v2.mp4 (cuadros 0–134) con 12 cuadros de fundido en
                    cada punta: arranca siendo el cuadro 81 del render del idle y termina siendo el 93,
                    así entra y sale del idle sin salto. Los puntos salen de comparar la planta (sin
                    humo) de cada cuadro de smoking contra cada cuadro del idle, promediando la
                    ventana del fundido (2026-11-16).

El idle se guarda **rotado**: su cuadro 0 es el 94 del render (ROTAR_IDLE), el que sigue al final de
smoking, porque Adventure Creator vuelve al idle desde su cuadro 0. En AC, la espera entre fumadas
tiene que caer en el cuadro 119 del idle rotado (= 81 del render): (132 + 119) / 24 = 10,458 s.

(El primer idle, 2026-11-16, era un video sobre papel beige; el método de abajo sirve para los dos.)

Los dos fondos se sacan igual, porque el beige no se puede recortar por dominancia de verde:

  · **modelo de fondo**: mediana de los cuadros, y lo que tapa la planta se rellena con inpaint.
  · **alfa** por distancia de color (Lab) a ese fondo, entre LO y HI.
  · **desmezcla** de los bordes semitransparentes: C = (I − (1 − a)·fondo) / a, así no queda
    halo beige ni verde.
  · **limpieza**: se queda con la planta (la mancha más grande) y con lo que es más claro que el
    fondo (el humo); las manchas de la textura del papel se van. Se borra la sombra bajo la maceta.
  · **escala común**: la maceta no se mueve ni cambia, así que se mide su ancho en cada video y se
    lleva el idle a la escala del smoking. Todos los cuadros se alinean por el centro del fondo
    de la maceta, que es el pivote del sprite.

Salida, como la de Cristian:

    output/personajes/npc_wip/animaciones/<anim>/<anim>_sheet.png      hoja en grilla
    output/personajes/npc_wip/animaciones/<anim>/<anim>_preview.gif    vista previa sobre gris
    output/personajes/npc_wip/animaciones/<anim>/frames.json           celdas y pivote

    python3 scripts/sprites_wipi.py
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
DESCARGAS = Path.home() / "Downloads"
SALIDA = REPO / "output/personajes/npc_wip/animaciones"

VIDEOS = {
    "wipi_idle": Path.home() / "Documents/BlenderProjects/wipi_media/wipi_idle_loop",
    "wipi_smoking": Path.home() / "Documents/BlenderProjects/wipi_media/wipi_smoking",
}
ROTAR_IDLE = 94           # cuadro del render del idle que pasa a ser el 0 (ver docstring)
LO, HI = 12.0, 45.0       # distancia Lab al fondo: <= LO transparente, >= HI opaco (rampa ancha: los
                          # bordes mezclados con el verde quedan semitransparentes y se desmezclan)
ALTO_PLANTA = 360         # px de la punta del gorro al fondo de la maceta, en el sprite final
COLUMNAS = 16


def leer_cuadros(video: Path) -> list[np.ndarray]:
    if video.is_dir():       # cuadros PNG renderizados por Blender
        return [cv2.imread(str(f)) for f in sorted(video.glob("*.png"))]
    w, h = 1920, 1080
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo",
                            "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    n = len(crudo) // (w * h * 3)
    return [np.frombuffer(crudo, np.uint8, w * h * 3, i * w * h * 3).reshape(h, w, 3) for i in range(n)]


def lab(x: np.ndarray) -> np.ndarray:
    return cv2.cvtColor(x, cv2.COLOR_BGR2LAB).astype(np.float32)


def modelo_fondo(cuadros: list[np.ndarray]) -> np.ndarray:
    muestra = np.stack(cuadros[::4])
    med = np.median(muestra, axis=0).astype(np.uint8)
    borde = np.concatenate([med[:40].reshape(-1, 3), med[:, :40].reshape(-1, 3), med[:, -40:].reshape(-1, 3)])
    ref = lab(np.median(borde, axis=0).astype(np.uint8)[None, None])
    tapa = np.zeros(med.shape[:2], np.uint8)
    for c in muestra:
        tapa |= (np.linalg.norm(lab(c) - ref, axis=2) > 12).astype(np.uint8)
    tapa = cv2.dilate(tapa, np.ones((25, 25), np.uint8))
    chico = cv2.inpaint(cv2.resize(med, None, fx=0.25, fy=0.25),
                        cv2.resize(tapa, None, fx=0.25, fy=0.25, interpolation=cv2.INTER_NEAREST), 15,
                        cv2.INPAINT_TELEA)
    relleno = cv2.resize(cv2.GaussianBlur(chico, (0, 0), 3), (med.shape[1], med.shape[0]))
    return np.where(tapa[..., None] > 0, relleno, cv2.GaussianBlur(med, (0, 0), 2))


def medir_maceta(cuadro: np.ndarray) -> dict:
    """Borde de arriba, centro y ancho medio de la maceta de terracota, fila por fila.

    El ancho se promedia en tres alturas fijas debajo del borde: la caja del color naranja no
    sirve, porque en el beige la sombra también da naranja y en el verde el borde se corta."""
    hsv = cv2.cvtColor(cuadro, cv2.COLOR_BGR2HSV)
    # Umbrales flojos: la maceta del idle v2 es más oscura y con s/v > 70 se perdía media maceta
    m = (hsv[..., 0] >= 3) & (hsv[..., 0] <= 22) & (hsv[..., 1] > 40) & (hsv[..., 2] > 50)
    m[: cuadro.shape[0] // 2] = False

    def tramo(y):
        xs = np.where(m[y])[0]
        return (xs.min(), xs.max()) if len(xs) else (0, -1)

    # Fila llena de naranja (no los extremos: la brasa del porro o una hoja sueltan puntos naranjas)
    arriba = next(y for y in range(cuadro.shape[0] // 2, cuadro.shape[0]) if m[y].sum() > 200)
    filas = [tramo(arriba + k) for k in (40, 100, 180)]
    abajo = max(y for y in range(arriba, cuadro.shape[0]) if m[y].sum() > 100)
    # Silueta real de las últimas filas: lo que quede afuera es la sombra
    base = {y: tuple(int(v) for v in tramo(y)) for y in range(abajo - 30, abajo + 1)}
    return {"arriba": arriba, "abajo": abajo, "ancho": float(np.mean([b - a for a, b in filas])),
            "centro": float(np.mean([(a + b) / 2 for a, b in filas])), "base": base}


def recortar(cuadro: np.ndarray, fondo: np.ndarray, maceta: dict) -> np.ndarray:
    """RGBA del cuadro sin fondo."""
    d = np.linalg.norm(lab(cuadro) - lab(fondo), axis=2)
    a = np.clip((d - LO) / (HI - LO), 0, 1)
    # Quedarse con la planta y con el humo
    solido = (a > 0.35).astype(np.uint8)
    n, et, st, _ = cv2.connectedComponentsWithStats(solido)
    claro = cv2.cvtColor(cuadro, cv2.COLOR_BGR2LAB)[..., 0].astype(np.float32) - lab(fondo)[..., 0]
    guardar = np.zeros(n, bool)
    if n > 1:
        guardar[1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))] = True
        for i in range(1, n):
            if st[i, cv2.CC_STAT_AREA] > 150 and claro[et == i].mean() > 12:
                guardar[i] = True
    zona = cv2.dilate(guardar[et].astype(np.uint8), np.ones((7, 7), np.uint8))
    a = a * cv2.GaussianBlur(zona.astype(np.float32), (0, 0), 1.5)
    # Núcleo opaco: con la rampa ancha, los brillos verdosos de adentro de la planta quedarían
    # translúcidos. Se tapan solo los agujeros chicos de la mancha principal (los grandes son fondo
    # encerrado entre tallo y hojas) y se toma su interior, 4 px adentro del borde
    n2, et2, st2, _ = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    if n2 > 1:
        planta = (et2 == 1 + int(np.argmax(st2[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
        nh, eh, sh, _ = cv2.connectedComponentsWithStats(1 - planta, connectivity=4)
        chicos = np.isin(eh, [i for i in range(1, nh) if sh[i, cv2.CC_STAT_AREA] < 400])
        lleno = (planta.astype(bool) | chicos).astype(np.uint8)
        a = np.maximum(a, cv2.erode(lleno, np.ones((9, 9), np.uint8)).astype(np.float32))
    # Sombra de la maceta: debajo del fondo, y a los costados de la silueta en las últimas filas
    abajo = int(round(maceta["abajo"]))
    a[abajo + 2:] = 0
    for y, (x0, x1) in maceta["base"].items():
        if x1 >= x0:
            a[y, : max(x0 - 3, 0)] = 0
            a[y, x1 + 4:] = 0
    # Humo sobre el verde: un blanco translúcido queda lejos del verde en Lab y saldría opaco y
    # verdoso. Ahí el alfa sale de cuánto verde le queda (dominancia g − max(r, b) frente a la del
    # fondo), reforzado ×1.8 para que se vea como el del idle. Solo en lo que es más claro que el fondo y con azul ≥ rojo: el humo es gris, la planta
    # oliva tiene mucho menos azul que rojo, y la franja verde del gorro es más oscura que el fondo
    f = fondo.astype(np.float32)
    humo = np.zeros(a.shape, bool)
    dom_fondo = f[..., 1] - np.maximum(f[..., 0], f[..., 2])
    if dom_fondo.mean() > 40:
        q = cuadro.astype(np.float32)
        dom = q[..., 1] - np.maximum(q[..., 0], q[..., 2])
        # El humo manda su propio alfa (no pasa por la limpieza de manchas: con la rampa ancha los
        # hilos finos no llegan a 0,35). Fuera del núcleo opaco de la planta
        humo = (claro > 3) & (q[..., 0] >= 0.9 * q[..., 2]) & (a < 1)
        a = np.where(humo, np.clip(1.8 * (1 - dom / np.maximum(dom_fondo, 1)), 0, 1), a)
    A = a[..., None]
    c = (cuadro.astype(np.float32) - (1 - A) * fondo.astype(np.float32)) / np.maximum(A, 0.05)
    # Despill: en lo semitransparente (bordes, hilos de humo) el verde del croma se cuela; el verde
    # oliva de la planta no llega a este margen. Lo que queda verde o cian (BGR: azul > rojo) es humo
    # teñido: se pasa a gris con su misma luz
    b, g, r = c[..., 0], c[..., 1], c[..., 2]
    tenido = ((g - np.maximum(r, b) > 20) | (b - r > 10)) & (a < 0.95)
    luz = 0.3 * r + 0.59 * g + 0.11 * b
    # Nube de humo opaca teñida de cian (el núcleo la deja con alfa 1): clara, con azul > rojo y azul
    # cerca del verde. Los brillos de las hojas tienen mucho menos azul que verde y no entran
    cian = (luz > 110) & (b > r + 5) & (b >= 0.8 * g)
    c = np.where((tenido | humo | cian)[..., None], luz[..., None], c)
    c[a < 0.02] = 0            # sin basura de color en lo transparente (sangraba al reescalar)
    c = np.clip(c, 0, 255).astype(np.uint8)
    return np.dstack([c[..., ::-1], (a * 255).astype(np.uint8)])


def main() -> None:
    # Los dos videos son sobre verde y la maceta se mide directo en cada uno
    medidas = {}
    cuadros = {}
    for anim, archivo in VIDEOS.items():
        cuadros[anim] = leer_cuadros(archivo)
        if anim == "wipi_idle":
            cuadros[anim] = cuadros[anim][ROTAR_IDLE:] + cuadros[anim][:ROTAR_IDLE]
        medidas[anim] = medir_maceta(cuadros[anim][0])
    ref = medidas["wipi_smoking"]
    for anim, m in medidas.items():
        print(f"{anim}: maceta arriba {m['arriba']} abajo {m['abajo']} ancho {m['ancho']:.1f} centro {m['centro']:.1f}")

    datos = {}
    for anim, cs in cuadros.items():
        fondo = modelo_fondo(cs)
        datos[anim] = ([recortar(c, fondo, medidas[anim]) for c in cs], medidas[anim])
    del cuadros

    # Escala: maceta del idle al ancho de la del smoking; después todo a ALTO_PLANTA
    rgba0 = datos["wipi_smoking"][0]
    alto_ref = ref["abajo"] - int(np.argmax((rgba0[0][..., 3] > 128).any(axis=1)))
    g = ALTO_PLANTA / alto_ref

    escalados = {}
    for anim, (rgba, m) in datos.items():
        s = g * ref["ancho"] / m["ancho"]
        px, py = m["centro"] * s, m["abajo"] * s          # pivote: centro del fondo de la maceta
        ims = [Image.fromarray(f, "RGBA").convert("RGBa").resize((round(1920 * s), round(1080 * s)),
                                                                 Image.LANCZOS).convert("RGBA") for f in rgba]
        escalados[anim] = (ims, px, py)

    # Una celda común para las dos animaciones: no hay salto al pasar de una a otra
    izq = arr = 10 ** 9
    der = aba = -10 ** 9
    for ims, px, py in escalados.values():
        for im in ims:
            x0, y0, x1, y1 = im.getbbox()
            izq, der = min(izq, x0 - px), max(der, x1 - px)
            arr, aba = min(arr, y0 - py), max(aba, y1 - py)
    izq, arr = int(np.floor(izq)) - 4, int(np.floor(arr)) - 4
    ancho = ((int(np.ceil(der)) + 4 - izq) + 3) // 4 * 4
    alto = ((int(np.ceil(aba)) + 4 - arr) + 3) // 4 * 4
    pivote = (-izq / ancho, 1 - (-arr) / alto)
    print(f"celda {ancho}x{alto}, pivote normalizado {pivote}")

    for anim, (ims, px, py) in escalados.items():
        carpeta = SALIDA / anim
        carpeta.mkdir(parents=True, exist_ok=True)
        celdas = []
        for im in ims:
            c = Image.new("RGBA", (ancho, alto))
            c.paste(im, (round(-px - izq), round(-py - arr)), im)
            celdas.append(c)
        filas = -(-len(celdas) // COLUMNAS)
        hoja = Image.new("RGBA", (((COLUMNAS * ancho) + 3) // 4 * 4, ((filas * alto) + 3) // 4 * 4))
        rects = []
        for i, c in enumerate(celdas):
            x, y = (i % COLUMNAS) * ancho, (i // COLUMNAS) * alto
            hoja.paste(c, (x, y))
            rects.append({"name": f"{anim}_{i:03d}", "x": x, "y": hoja.height - y - alto, "w": ancho, "h": alto})
        hoja.save(carpeta / f"{anim}_sheet.png", optimize=True)
        (carpeta / "frames.json").write_text(json.dumps(
            {"fps": 24, "cell": [ancho, alto], "pivot": pivote, "frames": rects}, indent=1))
        gris = []
        for c in celdas[::2]:
            f = Image.new("RGBA", c.size, (70, 70, 78, 255))
            f.alpha_composite(c)
            gris.append(f.convert("RGB").resize((ancho // 2, alto // 2)))
        gris[0].save(carpeta / f"{anim}_preview.gif", save_all=True, append_images=gris[1:], duration=83, loop=0)
        print(f"{anim}: hoja {hoja.size}")


if __name__ == "__main__":
    main()

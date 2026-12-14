#!/usr/bin/env python3
"""Wipi de espaldas hablando por el teléfono público (npc_wip, animación wipi_telefono).

Cuándo se ve: Cristian deja a Wipi como «Despacho» sosteniendo la llamada con el chofer
(`WipiEnTelefono`), apoyado en la repisa del teléfono de lo de Jim. Wipi le da la espalda a la
cámara, tiene el tubo en la oreja y gesticula con la otra mano. Loop.

Origen (2026-12-14):
    imagen quieta  ~/Documents/BlenderProjects/wipi_media/wipi_telefono_espaldas_quieto.jpg
                   (Nano Banana Pro Edit, AIMLAPI, sobre verde)
    video          ~/Documents/BlenderProjects/wipi_media/wipi_telefono_espaldas_minimax.mp4
                   (MiniMax H3 Lite, AIMLAPI, 6 s 768P, primer y último cuadro = la imagen quieta)

Pasos:
  · Loop sin costura: los últimos FUNDIDO cuadros se funden sobre los primeros (el video vuelve
    casi a la pose inicial, pero no exacta).
  · Recorte con las mismas funciones que `sprites_wipi.py` (modelo de fondo, alfa por distancia Lab,
    desmezcla de bordes, sombra fuera).
  · Escala: el ancho de la maceta igual al de la maceta del idle ya importado en Unity, y el fondo
    de la maceta en el mismo pivote. Así, cambiar de idle a teléfono no salta de tamaño.

Salida en output/personajes/npc_wip/animaciones/wipi_telefono/ (hoja, frames.json, gif).

    python3 scripts/sprites_wipi_telefono.py      (necesita opencv: usar un venv con cv2)
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sprites_wipi import modelo_fondo, medir_maceta, recortar  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
VIDEO = Path.home() / "Documents/BlenderProjects/wipi_media/wipi_telefono_espaldas_minimax.mp4"
IDLE_HOJA = REPO / "output/personajes/npc_wip/animaciones/wipi_idle/wipi_idle_sheet.png"
IDLE_JSON = REPO / "output/personajes/npc_wip/animaciones/wipi_idle/frames.json"
SALIDA = REPO / "output/personajes/npc_wip/animaciones/wipi_telefono"
ANIM = "wipi_telefono"
FUNDIDO = 12
COLUMNAS = 16


def leer_video(video: Path) -> list[np.ndarray]:
    w, h = (int(v) for v in subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
         "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True).stdout.strip().split(","))
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-f", "rawvideo",
                            "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    n = len(crudo) // (w * h * 3)
    return [np.frombuffer(crudo, np.uint8, w * h * 3, i * w * h * 3).reshape(h, w, 3).copy() for i in range(n)]


def loop(cs: list[np.ndarray]) -> list[np.ndarray]:
    n = len(cs)
    out = []
    for i in range(n - FUNDIDO):
        if i < FUNDIDO:
            t = (i + 1) / (FUNDIDO + 1)
            out.append(cv2.addWeighted(cs[n - FUNDIDO + i], 1 - t, cs[i], t, 0))
        else:
            out.append(cs[i])
    return out


def croma(cuadro: np.ndarray, rgba: np.ndarray) -> np.ndarray:
    """El follaje de espaldas es tupido: `recortar` rellena como planta el verde de croma que queda
    encerrado entre hojas. Acá el alfa baja según cuánto verde de croma tiene el pixel original
    (dominancia g − max(r, b)), y lo que queda semitransparente se desmancha de verde."""
    q = cuadro.astype(np.float32)
    dom = q[..., 1] - np.maximum(q[..., 0], q[..., 2])          # BGR
    a_croma = np.clip((150 - dom) / (150 - 70), 0, 1)              # dom ≥ 150 fondo, ≤ 70 planta
    a = np.minimum(rgba[..., 3].astype(np.float32) / 255, a_croma)
    c = rgba[..., :3].astype(np.float32)
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    g = np.where(a < 0.98, np.minimum(g, np.maximum(r, b) + 15), g)
    c = np.dstack([r, g, b])
    c[a < 0.02] = 0
    return np.dstack([np.clip(c, 0, 255).astype(np.uint8), (a * 255).astype(np.uint8)])


def maceta_rgba(rgba: np.ndarray) -> tuple[float, float, int]:
    """Ancho medio, centro y fondo de la maceta en un sprite RGBA (naranja terracota opaco)."""
    bgr = cv2.cvtColor(rgba[..., :3], cv2.COLOR_RGB2BGR)
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    m = (hsv[..., 0] >= 3) & (hsv[..., 0] <= 22) & (hsv[..., 1] > 40) & (hsv[..., 2] > 50) & (rgba[..., 3] > 200)
    m[: rgba.shape[0] // 2] = False
    filas = [y for y in range(rgba.shape[0]) if m[y].sum() > 0.5 * m.sum(1).max()]
    arriba, abajo = filas[0], filas[-1]
    tramos = []
    for y in np.linspace(arriba + 0.2 * (abajo - arriba), arriba + 0.7 * (abajo - arriba), 6).astype(int):
        xs = np.where(m[y])[0]
        tramos.append((xs.min(), xs.max()))
    ancho = float(np.mean([b - a for a, b in tramos]))
    centro = float(np.mean([(a + b) / 2 for a, b in tramos]))
    fondo = int(np.where(rgba[..., 3].max(1) > 128)[0].max())
    return ancho, centro, fondo


def main() -> None:
    idle = json.loads(IDLE_JSON.read_text())
    cw, ch = idle["cell"]
    r0 = idle["frames"][0]
    hoja_idle = np.asarray(Image.open(IDLE_HOJA).convert("RGBA"))
    y0 = hoja_idle.shape[0] - r0["y"] - ch
    celda_idle = hoja_idle[y0:y0 + ch, r0["x"]:r0["x"] + cw]
    ancho_ref, centro_ref, fondo_ref = maceta_rgba(celda_idle)
    print(f"idle: maceta ancho {ancho_ref:.1f} centro {centro_ref:.1f} fondo {fondo_ref}")

    cs = loop(leer_video(VIDEO))
    fondo = modelo_fondo(cs)
    maceta = medir_maceta(cs[0])
    rgbas = [croma(c, recortar(c, fondo, maceta)) for c in cs]
    ancho, centro, abajo = maceta_rgba(rgbas[0])
    s = ancho_ref / ancho
    print(f"video: {len(cs)} cuadros, maceta ancho {ancho:.1f} centro {centro:.1f} fondo {abajo}, escala {s:.4f}")

    # Caja común de todo el loop en coordenadas del video, pasada a la escala final
    alfa = np.max([r[..., 3] for r in rgbas], axis=0)
    ys, xs = np.where(alfa > 8)
    izq = (xs.min() - centro) * s
    der = (xs.max() - centro) * s
    arr = (ys.min() - abajo) * s
    # El pivote queda donde está el del idle; si el loop se sale de la celda del idle, se agranda
    px, py = idle["pivot"][0] * cw, (1 - idle["pivot"][1]) * ch
    ox = max(px, int(np.ceil(-izq)) + 4)
    oy = max(py, int(np.ceil(-arr)) + 4)
    ancho_c = int(np.ceil(max(cw, ox + der + 4)) + 3) // 4 * 4
    alto_c = int(np.ceil(max(ch, oy + (ch - py))) + 3) // 4 * 4
    pivote = (ox / ancho_c, 1 - oy / alto_c)
    print(f"celda {ancho_c}x{alto_c}, pivote {pivote}")

    tam = (round(768 * s), round(768 * s))
    celdas = []
    for r in rgbas:
        im = Image.fromarray(r, "RGBA").resize(tam, Image.LANCZOS)
        c = Image.new("RGBA", (ancho_c, alto_c))
        c.alpha_composite(im, (round(ox - centro * s), round(oy - abajo * s)))
        celdas.append(c)

    filas = (len(celdas) + COLUMNAS - 1) // COLUMNAS
    hoja = Image.new("RGBA", ((COLUMNAS * ancho_c + 3) // 4 * 4, (filas * alto_c + 3) // 4 * 4))
    rects = []
    for i, c in enumerate(celdas):
        x, y = (i % COLUMNAS) * ancho_c, (i // COLUMNAS) * alto_c
        hoja.paste(c, (x, y))
        rects.append({"name": f"{ANIM}_{i:03d}", "x": x, "y": hoja.height - y - alto_c, "w": ancho_c, "h": alto_c})
    SALIDA.mkdir(parents=True, exist_ok=True)
    hoja.save(SALIDA / f"{ANIM}_sheet.png", optimize=True)
    (SALIDA / "frames.json").write_text(json.dumps(
        {"fps": 24, "cell": [ancho_c, alto_c], "pivot": pivote, "frames": rects}, indent=1))
    gris = []
    for c in celdas[::2]:
        g = Image.new("RGBA", c.size, (110, 110, 110, 255))
        g.alpha_composite(c)
        gris.append(g.convert("RGB").resize((ancho_c // 2, alto_c // 2)))
    gris[0].save(SALIDA / f"{ANIM}_preview.gif", save_all=True, append_images=gris[1:], duration=83, loop=0)
    print(f"hoja {hoja.size}, {len(celdas)} cuadros → {SALIDA}")


if __name__ == "__main__":
    main()

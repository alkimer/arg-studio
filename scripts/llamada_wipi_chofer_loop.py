#!/usr/bin/env python3
"""Recuadro animado de la llamada Wipi ↔ chofer (LlamadaWipiUI), en loop (2026-12-14).

Origen: ~/Documents/BlenderProjects/wipi_media/llamada_wipi_chofer_loop_minimax.mp4
(MiniMax H3 Max por ElevenLabs, 6,6 s, primer y último cuadro = llamada_wipi_mini.png).

- Loop: los primeros FUNDIDO cuadros de cada loop se funden desde la cola del loop que se reproduce
  antes. Como se intercalan A → B → A, la cola de B entra en A y la de A entra en B, y el cambio no
  salta. Cada video termina quieto, cerca del cuadro inicial pero no igual.
- 12 fps (uno de cada dos cuadros), por peso. Cada cuadro a 512×292 (múltiplo de 4), en hoja de 8
  columnas.
- Grado «atardecer después de la lluvia» (autor, 2026-12-14), sin regenerar nada. La paleta se acerca a la de
  Cristian al teléfono (cristian_telefono_atardecer_lluvia_nanobanana.png). Las sombras van frías y las luces
  naranjas. El fondo del panel de Wipi, fuera de la cabina (que no se mueve), lleva cielo de tormenta arriba,
  una franja de sol bajo y la vereda oscura. Al chofer le llega un resplandor cálido chico desde atrás.
  Mismo grado para todos los cuadros y para llamada_wipi_mini.png (--fija).

Salida en output/ui/llamada_telefono/llamada_wipi_chofer_loop/: hoja, frames.json y gif.

    python3 scripts/llamada_wipi_chofer_loop.py [--fija] [nombre del loop …]   (sin nombre: todos)
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

REPO = Path(__file__).resolve().parent.parent
MEDIA = Path.home() / "Documents/BlenderProjects/wipi_media"
# Dos loops que se intercalan (Animator LlamadaWipiChofer: A → B → A …), con el mismo cuadro inicial y final:
#   A  llamada_wipi_chofer_loop          habla Wipi, el chofer escucha y contesta
#   B  llamada_wipi_chofer_loop_chofer   habla el chofer (sin levantar las cejas), Wipi escucha
LOOPS = {
    "llamada_wipi_chofer_loop": MEDIA / "llamada_wipi_chofer_loop_minimax.mp4",
    "llamada_wipi_chofer_loop_chofer": MEDIA / "llamada_wipi_chofer_loop_chofer_minimax.mp4",
}
VIDEO = SALIDA = NOMBRE = None
REF_ATARDECER = REPO / "output/ui/llamada_telefono/cristian_telefono_atardecer_lluvia_nanobanana.png"
MINI_ORIGINAL = REPO / "output/ui/llamada_telefono/llamada_wipi_mini_original.png"
MINI_UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/UI/LlamadaSplit/llamada_wipi_mini.png"
FUNDIDO = 12
PASO = 2
CW, CH = 512, 292
COLUMNAS = 8


def _stats(a: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    v = a.reshape(-1, 3).astype(np.float32)
    return v.mean(0), v.std(0)


class Grado:
    """Mismo ajuste para todos los cuadros: las estadísticas salen de la imagen fija original."""

    def __init__(self) -> None:
        self.rm, self.rs = _stats(np.asarray(Image.open(REF_ATARDECER).convert("RGB")))
        self.sm, self.ss = _stats(np.asarray(Image.open(MINI_ORIGINAL).convert("RGB")))
        self._cache: dict = {}

    def _campos(self, h: int, w: int):
        if (h, w) not in self._cache:
            sx = w / 1024
            m = np.zeros((h, w), np.uint8)
            m[:, : int(80 * sx)] = 255
            m[:, int(430 * sx): int(508 * sx)] = 255  # fondo del panel de Wipi, fuera de la cabina
            m = np.asarray(Image.fromarray(m).filter(ImageFilter.GaussianBlur(8 * sx)), np.float32) / 255
            m[:, int(508 * sx):] = 0
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            y = yy / h
            half = w / 2
            px, py = (xx % half) / half * 2 - 1, y * 2 - 1
            vin = 1 - 0.32 * np.clip((px ** 2 + py ** 2) / 2, 0, 1) ** 1.3
            d = np.sqrt(((xx - w) / (w * 0.16)) ** 2 + (yy / (h * 0.5)) ** 2)
            brillo = np.clip(1 - d, 0, 1) ** 2 * 0.5
            self._cache[(h, w)] = (m[..., None], y[..., None], vin[..., None], brillo[..., None])
        return self._cache[(h, w)]

    def __call__(self, img: np.ndarray, k: float = 0.35) -> np.ndarray:
        h, w = img.shape[:2]
        m, y, vin, brillo = self._campos(h, w)
        x = img.astype(np.float32)
        t = (x - self.sm) / self.ss * self.rs + self.rm
        rgb = np.clip(x * (1 - k) + t * k, 0, 255) / 255
        lum = (rgb @ np.array([.299, .587, .114], np.float32))[..., None]
        u = np.clip((lum - 0.2) / 0.6, 0, 1)
        rgb = rgb * (np.array([0.82, 0.91, 1.10], np.float32) * (1 - u) + np.array([1.14, 0.98, 0.80], np.float32) * u)
        cielo = np.array([0.24, 0.29, 0.38], np.float32)
        sol = np.array([1.0, 0.58, 0.22], np.float32)
        a_cielo = np.clip(1 - y / 0.42, 0, 1) * 0.75
        fondo = rgb * (1 - a_cielo) + cielo * (0.6 + 0.4 * lum) * a_cielo * 1.4
        banda = np.exp(-((y - 0.46) / 0.09) ** 2) * 0.55
        fondo = 1 - (1 - fondo) * (1 - banda * sol)
        piso = np.clip((y - 0.62) / 0.38, 0, 1)
        fondo = fondo * (1 - 0.35 * piso) + piso * 0.12 * sol * np.clip((lum - 0.35) * 3, 0, 1)
        rgb = rgb * (1 - m) + fondo * m
        rgb = 1 - (1 - rgb) * (1 - brillo * sol)
        return np.clip(rgb * vin * 255, 0, 255).astype(np.uint8)


def leer() -> list[np.ndarray]:
    w, h = (int(v) for v in subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
         "-of", "csv=p=0", str(VIDEO)], capture_output=True, text=True, check=True).stdout.strip().split(","))
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(VIDEO), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True, check=True).stdout
    n = len(crudo) // (w * h * 3)
    return [np.frombuffer(crudo, np.uint8, w * h * 3, i * w * h * 3).reshape(h, w, 3).astype(np.float32) for i in range(n)]


def main() -> None:
    import sys
    if not MINI_ORIGINAL.exists():
        MINI_ORIGINAL.write_bytes(MINI_UNITY.read_bytes())
    grado = Grado()
    if "--fija" in sys.argv:
        Image.fromarray(grado(np.asarray(Image.open(MINI_ORIGINAL).convert("RGB")))).save(MINI_UNITY)
        print("llamada_wipi_mini.png con el grado →", MINI_UNITY)
    global VIDEO, SALIDA, NOMBRE
    pedidos = [a for a in sys.argv[1:] if not a.startswith("--")] or list(LOOPS)
    for NOMBRE in pedidos:
        VIDEO = LOOPS[NOMBRE]
        SALIDA = REPO / "output/ui/llamada_telefono" / NOMBRE
        nombres = list(LOOPS)
        anterior = nombres[(nombres.index(NOMBRE) - 1) % len(nombres)]
        un_loop(grado, LOOPS[anterior])


def un_loop(grado, video_anterior: Path) -> None:
    global VIDEO
    propio = VIDEO
    VIDEO = video_anterior
    cola = leer()[-FUNDIDO:]
    VIDEO = propio
    cs = leer()
    n = len(cs)
    loop = []
    for i in range(n - FUNDIDO):
        if i < FUNDIDO:
            t = (i + 1) / (FUNDIDO + 1)
            loop.append((1 - t) * cola[i] + t * cs[i])
        else:
            loop.append(cs[i])
    cuadros = [Image.fromarray(grado(np.asarray(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).resize((CW, CH), Image.LANCZOS))))
               for c in loop[::PASO]]
    filas = (len(cuadros) + COLUMNAS - 1) // COLUMNAS
    hoja = Image.new("RGB", (COLUMNAS * CW, filas * CH))
    rects = []
    for i, c in enumerate(cuadros):
        x, y = (i % COLUMNAS) * CW, (i // COLUMNAS) * CH
        hoja.paste(c, (x, y))
        rects.append({"name": f"{NOMBRE}_{i:03d}", "x": x, "y": hoja.height - y - CH, "w": CW, "h": CH})
    SALIDA.mkdir(parents=True, exist_ok=True)
    hoja.save(SALIDA / f"{NOMBRE}_sheet.png", optimize=True)
    (SALIDA / "frames.json").write_text(json.dumps({"fps": 24 // PASO, "cell": [CW, CH], "frames": rects}, indent=1))
    chicos = [c.resize((CW // 2, CH // 2)) for c in cuadros]
    chicos[0].save(SALIDA / f"{NOMBRE}_preview.gif", save_all=True, append_images=chicos[1:], duration=1000 * PASO // 24, loop=0)
    print(f"{n} cuadros → loop {len(loop)} → {len(cuadros)} a {24 // PASO} fps; hoja {hoja.size}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Loop del parlante en tres cuartos (item_parlante1) a partir del video de Luma sobre negro.

    python3 scripts/sprites_parlante_woofer.py <video.mp4> [--ondas]

Deja en output/items/item_parlante1/animaciones/parlante1_woofer_loop/ lo que espera el visor (hoja,
frames sueltos + frames.json, preview) y lo registra en gdd/animaciones.json. Con --ondas deja la
variante parlante1_woofer_ondas_loop/, que conserva las líneas de sonido del video.

  · **Sin marca de agua:** el logo de Luma ocupa y 40–171 y salta de lugar en el cuadro 60; el
    parlante arranca en y≈258. Se analiza y se recorta solo de Y_CUERPO para abajo.
  · **Negro → alfa con silueta fija:** el fondo es negro puro y el contorno no se mueve (solo vibra el
    cono), así que una sola máscara —relleno desde afuera sobre el máximo de todos los cuadros— sirve
    para toda la animación. Las zonas oscuras del cono no se perforan y el borde no titila.
  · **Ondas (--ondas):** trazos blancos a la derecha del cuerpo (x≥X_ONDAS) que aparecen de a tandas,
    así que no pueden usar la silueta fija: su alfa sale del brillo de cada cuadro. El cuerpo no cambia.
  · **Mitad de tamaño** y lados múltiplos de 4 (ver memoria sprites-multiplo-de-4).
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

REPO = Path(__file__).resolve().parent.parent
ONDAS = "--ondas" in sys.argv
NOMBRE = "parlante1_woofer_ondas_loop" if ONDAS else "parlante1_woofer_loop"
SALIDA = REPO / "output/items/item_parlante1/animaciones" / NOMBRE
ANIMACIONES = REPO / "gdd/animaciones.json"
Y_CUERPO = 200      # debajo del logo de Luma (termina en y=171) y arriba del parlante (y≈258)
UMBRAL = 14         # brillo máximo que todavía cuenta como fondo negro
X_ONDAS = 618       # el cuerpo termina en x=611 y las ondas arrancan en x=626
ESCALA = 0.5
MARGEN = 4
COLUMNAS = 11
FPS = 30


def cuadros(video: str) -> np.ndarray:
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h = int(info[0]), int(info[1])
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True, check=True).stdout
    return np.frombuffer(crudo, np.uint8).reshape(-1, h, w, 3)


def silueta(crudos: np.ndarray) -> np.ndarray:
    """Alfa 0–255 única: todo lo que no se conecta con el borde de la imagen es parlante."""
    fondo = crudos.max(axis=(0, 3)) <= UMBRAL
    etiquetas, _ = ndimage.label(fondo)
    ids = np.unique(np.concatenate([etiquetas[0], etiquetas[-1], etiquetas[:, 0], etiquetas[:, -1]]))
    afuera = np.isin(etiquetas, ids[ids > 0])
    cuerpo = ndimage.binary_opening(~afuera, iterations=2)  # saca motas sueltas de compresión
    etiquetas, n = ndimage.label(cuerpo)
    cuerpo = etiquetas == 1 + int(np.argmax(ndimage.sum(cuerpo, etiquetas, range(1, n + 1))))
    cuerpo = ndimage.binary_fill_holes(ndimage.binary_erosion(cuerpo, iterations=1))
    return np.asarray(Image.fromarray(cuerpo.astype(np.uint8) * 255).filter(ImageFilter.GaussianBlur(0.8)))


def componer(f: np.ndarray, alfa: np.ndarray) -> np.ndarray:
    rgba = np.dstack([f, alfa])
    if ONDAS:
        zona = f[:, X_ONDAS:].astype(float)
        brillo = zona.max(axis=2, keepdims=True)
        # alfa por brillo y color sin el negro de fondo: el borde suave de cada trazo no queda sucio
        rgba[:, X_ONDAS:, :3] = np.round(zona * 255 / np.maximum(brillo, 1)).astype(np.uint8)
        rgba[:, X_ONDAS:, 3] = np.round(np.clip((brillo[..., 0] - UMBRAL) / (255 - UMBRAL), 0, 1) * 255).astype(np.uint8)
    return rgba


def main() -> None:
    video = next(a for a in sys.argv[1:] if not a.startswith("--"))
    crudos = cuadros(video)[:, Y_CUERPO:]
    alfa = silueta(crudos)
    ys, xs = np.where(alfa > 0)
    x0, x1 = xs.min() - MARGEN, xs.max() + 1 + MARGEN
    y0, y1 = ys.min() - MARGEN, ys.max() + 1 + MARGEN
    if ONDAS:
        x1 = X_ONDAS + int(np.where((crudos[:, :, X_ONDAS:].max(axis=3) > UMBRAL).any(axis=(0, 1)))[0].max()) + 1 + MARGEN
    W = round((x1 - x0) * ESCALA / 4) * 4
    H = round((y1 - y0) * ESCALA / 4) * 4

    recortes = []
    for f in crudos:
        rgba = componer(f, alfa)
        recortes.append(Image.fromarray(rgba[y0:y1, x0:x1], "RGBA").convert("RGBa")
                        .resize((W, H), Image.LANCZOS).convert("RGBA"))

    cuerpo = crudos[:, y0:y1, x0:x1].astype(np.int16)
    seguidos = np.abs(np.diff(cuerpo, axis=0)).mean(axis=(1, 2, 3))
    empalme = float(np.abs(cuerpo[-1] - cuerpo[0]).mean())
    print(f"empalme último→primero: {empalme:.2f} · entre cuadros seguidos: media {seguidos.mean():.2f}, "
          f"máx {seguidos.max():.2f}")

    carpeta = SALIDA / f"{NOMBRE}_sheet_frames"
    carpeta.mkdir(parents=True, exist_ok=True)
    filas = (len(recortes) + COLUMNAS - 1) // COLUMNAS
    hoja = Image.new("RGBA", (W * COLUMNAS, H * filas), (0, 0, 0, 0))
    frames = []
    for k, im in enumerate(recortes):
        x, y = (k % COLUMNAS) * W, (k // COLUMNAS) * H
        hoja.paste(im, (x, y))
        im.save(carpeta / f"frame_{k:03d}.png", optimize=True)
        frames.append({"archivo": f"frame_{k:03d}.png", "x": x, "y": y, "ancho": W, "alto": H})
    hoja.save(SALIDA / f"{NOMBRE}_sheet.png", optimize=True)
    gris = [Image.alpha_composite(Image.new("RGBA", (W, H), (128, 128, 128, 255)), im).convert("RGB")
            for im in recortes]
    gris[0].save(SALIDA / f"{NOMBRE}_preview.gif", save_all=True, append_images=gris[1:],
                 duration=round(1000 / FPS), loop=0)
    rel = lambda p: str(p.relative_to(REPO))
    (carpeta / "frames.json").write_text(json.dumps(
        {"hoja": rel(SALIDA / f"{NOMBRE}_sheet.png"), "carpeta": rel(carpeta), "modo": "grilla",
         "n_frames": len(recortes), "tam_frame": [W, H], "uniforme": True, "margen": 0,
         "hoja_tam": list(hoja.size), "frames": frames}, indent=2, ensure_ascii=False))

    reg = json.loads(ANIMACIONES.read_text()) if ANIMACIONES.exists() else {}
    base = {"animacion": NOMBRE, "frames": len(recortes), "fps": FPS, "loop": True,
            "fecha": date.today().isoformat(), "origen": Path(video).name,
            "estado": "tres cuartos con ondas" if ONDAS else "tres cuartos", "direccion": "tres cuartos"}
    r = rel(SALIDA / NOMBRE)
    reg[f"{r}_sheet.png"] = {**reg.get(f"{r}_sheet.png", {}), **base, "columnas": COLUMNAS, "filas": filas,
                             "notas": f"Parlante en tres cuartos latiendo, loop infinito: los {len(recortes)} cuadros "
                                      f"del video a {FPS} fps ({len(recortes) / FPS:.1f} s). Fondo negro quitado con "
                                      f"silueta fija{' y ondas de sonido conservadas (alfa por brillo)' if ONDAS else ''}, marca de Luma recortada, a mitad de tamaño ({W}x{H}, múltiplos de 4)."}
    reg[f"{r}_preview.gif"] = {**reg.get(f"{r}_preview.gif", {}), **base, "columnas": "", "filas": "",
                               "notas": "Vista previa del loop sobre gris."}
    ANIMACIONES.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n")
    print(f"{NOMBRE}: {len(recortes)} frames de {W}x{H} · hoja {hoja.size[0]}x{hoja.size[1]} ({COLUMNAS}x{filas})")


if __name__ == "__main__":
    main()

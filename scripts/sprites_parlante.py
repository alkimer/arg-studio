#!/usr/bin/env python3
"""Loop del parlante DE FRENTE (item_parlante1) a partir del video sobre verde.

    python3 scripts/sprites_parlante.py <video.mp4>

Deja en output/items/item_parlante1/animaciones/parlante1_loop/ lo que espera el visor (hoja,
frames sueltos + frames.json, preview) y lo registra en gdd/animaciones.json.

  · **verde → alfa** con el mismo keyer que los sprites de Cristian (sprites_video.quitar_verde).
  · Los primeros 15 cuadros del video están quietos (el parlante todavía no late): se saltean.
  · **Ida y vuelta (ping-pong):** ningún cuadro del final se parece lo suficiente al del principio
    para cortar sin salto (la mejor pareja difiere ~2,5 veces más que dos cuadros seguidos). Un cono
    que vibra se ve igual hacia adelante que hacia atrás, y así el loop empalma perfecto.
  · **Mitad de tamaño** y lados múltiplos de 4: es un objeto chico del escenario.
"""
from __future__ import annotations

import json
import subprocess
import sys
from datetime import date
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sprites_video as sv  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
NOMBRE = "parlante1_frente_loop"
SALIDA = REPO / "output/items/item_parlante1/animaciones" / NOMBRE
ANIMACIONES = REPO / "gdd/animaciones.json"
DESDE = 15          # antes de este cuadro el parlante está quieto
ESCALA = 0.5
MARGEN = 4
COLUMNAS = 13


def cuadros(video: str) -> np.ndarray:
    info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                           "stream=width,height", "-of", "csv=p=0", video],
                          capture_output=True, text=True, check=True).stdout.strip().split(",")
    w, h = int(info[0]), int(info[1])
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True, check=True).stdout
    return np.frombuffer(crudo, np.uint8).reshape(-1, h, w, 3)


def main() -> None:
    video = sys.argv[1]
    crudos = cuadros(video)
    ida = [sv.quitar_verde(f) for f in crudos[DESDE:]]
    ciclo = ida + ida[-2:0:-1]                 # ida y vuelta, sin repetir los extremos
    cajas = [Image.fromarray(i).getbbox() for i in ida]
    x0 = min(c[0] for c in cajas) - MARGEN
    y0 = min(c[1] for c in cajas) - MARGEN
    x1 = max(c[2] for c in cajas) + MARGEN
    y1 = max(c[3] for c in cajas) + MARGEN
    W = round((x1 - x0) * ESCALA / 4) * 4
    H = round((y1 - y0) * ESCALA / 4) * 4
    recortes = [Image.fromarray(i).crop((x0, y0, x1, y1)).convert("RGBa")
                .resize((W, H), Image.LANCZOS).convert("RGBA") for i in ciclo]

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
    gris = [Image.alpha_composite(Image.new("RGBA", (W, H), (128, 128, 128, 255)), im).convert("RGB").resize((W // 2, H // 2))
            for im in recortes]
    gris[0].save(SALIDA / f"{NOMBRE}_preview.gif", save_all=True, append_images=gris[1:],
                 duration=round(1000 / 24), loop=0)
    rel = lambda p: str(p.relative_to(REPO))
    (carpeta / "frames.json").write_text(json.dumps(
        {"hoja": rel(SALIDA / f"{NOMBRE}_sheet.png"), "carpeta": rel(carpeta), "modo": "grilla",
         "n_frames": len(recortes), "tam_frame": [W, H], "uniforme": True, "margen": 0,
         "hoja_tam": list(hoja.size), "frames": frames}, indent=2, ensure_ascii=False))

    reg = json.loads(ANIMACIONES.read_text()) if ANIMACIONES.exists() else {}
    base = {"animacion": NOMBRE, "frames": len(recortes), "fps": 24,
            "loop": True, "fecha": date.today().isoformat(), "origen": Path(video).name}
    r = rel(SALIDA / NOMBRE)
    reg[f"{r}_sheet.png"] = {**reg.get(f"{r}_sheet.png", {}), **base, "columnas": COLUMNAS, "filas": filas,
                             "estado": "de frente", "direccion": "frente", "notas": f"Parlante DE FRENTE (vista frontal, no sirve para la pared de la morgue; guardado para usarlo en otro lado) latiendo, loop infinito de ida y vuelta: cuadros {DESDE + 1}–"
                                      f"{len(crudos)} del video hacia adelante y de vuelta ({len(recortes)} "
                                      f"sprites a 24 fps, {len(recortes) / 24:.1f} s). Fondo verde quitado, "
                                      f"mismo recorte en todos, a mitad de tamaño ({W}x{H}, múltiplos de 4)."}
    reg[f"{r}_preview.gif"] = {**reg.get(f"{r}_preview.gif", {}), **base, "columnas": "", "filas": "",
                               "notas": "Vista previa del loop sobre gris, a mitad de tamaño."}
    ANIMACIONES.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n")
    print(f"{NOMBRE}: {len(recortes)} frames de {W}x{H} · hoja {hoja.size[0]}x{hoja.size[1]} "
          f"({COLUMNAS}x{filas})")


if __name__ == "__main__":
    main()

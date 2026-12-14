#!/usr/bin/env python3
"""Pantalla partida del intercomunicador de la morgue, animada (2026-12-14).

Dos clips de MiniMax H3 Max (ElevenLabs). Los dos empiezan y terminan en la misma pose neutra, con nadie
apretando el botón:
  A  habla Cristian: aprieta SPEAK, habla y suelta. El chofer escucha.
  B  habla el chofer: aprieta SPEAK, contesta y suelta. Cristian escucha.

Se encadenan A + B en un solo video que el VideoPlayer del menú «LlamadaIntercomunicador» reproduce en loop.
Los primeros FUNDIDO cuadros de cada clip se funden desde la cola del clip anterior, para que no salte ni el
cambio A → B ni la vuelta B → A.

Salida: Assets/ARG2026/Scenes/Visuals/Morgue/<nombre>.mp4 (H.264, 1344×756, 24 fps, sin audio) y una copia
en output/ui/intercomunicador/. La versión del chofer enojado se arma igual (ver VIDEOS).

    python3 scripts/intercomunicador_loop.py [nombre …]   (sin nombre: todos)
"""
from __future__ import annotations

import subprocess
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
MEDIA = Path.home() / "Documents/BlenderProjects/morgue_media"
MORGUE = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Scenes/Visuals/Morgue"
# Cada video final: sus clips, en orden. Todos los clips de un video empiezan y terminan en la misma imagen.
#   charla  (menú LlamadaIntercomunicador): A habla Cristian, B habla el chofer (de pose neutra a pose neutra)
#   enojado (menú LlamadaIntercomunicadorEnojado): A reta furioso, B sermón (el chofer no suelta SPEAK)
VIDEOS = {
    "intercomunicador_charla_loop": ["intercomunicador_habla_cristian_minimax.mp4", "intercomunicador_habla_chofer_minimax.mp4"],
    "intercomunicador_enojado_loop": ["intercomunicador_enojado_reta_minimax.mp4", "intercomunicador_enojado_sermon_minimax.mp4"],
}
W, H = 1344, 756
FUNDIDO = 12


def leer(video: Path) -> list[np.ndarray]:
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", f"scale={W}:{H}:flags=lanczos",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    n = len(crudo) // (W * H * 3)
    return [np.frombuffer(crudo, np.uint8, W * H * 3, i * W * H * 3).reshape(H, W, 3).astype(np.float32) for i in range(n)]


def main() -> None:
    import sys
    for nombre in [a for a in sys.argv[1:]] or list(VIDEOS):
        armar(nombre, [MEDIA / c for c in VIDEOS[nombre]])


def armar(nombre: str, rutas: list[Path]) -> None:
    SALIDA = MORGUE / f"{nombre}.mp4"
    COPIA = REPO / "output/ui/intercomunicador" / f"{nombre}.mp4"
    clips = [leer(c) for c in rutas]
    salida: list[np.ndarray] = []
    for k, cs in enumerate(clips):
        cola = clips[k - 1][-FUNDIDO:]
        for i in range(len(cs) - FUNDIDO):
            if i < FUNDIDO:
                t = (i + 1) / (FUNDIDO + 1)
                salida.append((1 - t) * cola[i] + t * cs[i])
            else:
                salida.append(cs[i])
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24",
                          "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "slow",
                          "-movflags", "+faststart", "-an", str(SALIDA)], stdin=subprocess.PIPE)
    for c in salida:
        p.stdin.write(np.clip(c, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    COPIA.parent.mkdir(parents=True, exist_ok=True)
    COPIA.write_bytes(SALIDA.read_bytes())
    print(f"{len(salida)} cuadros ({len(salida) / 24:.2f} s) → {SALIDA} ({SALIDA.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()

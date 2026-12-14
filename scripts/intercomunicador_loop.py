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

    python3 scripts/intercomunicador_loop.py [turnos | nombre …]   (sin nombre: todos)

El menú normal ya no usa el loop encadenado: usa los videos de «turnos» (ver TURNOS). El loop del chofer
enojado sigue igual, porque ahí habla solo él.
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
    # ⚫ intercomunicador_charla_loop: superado el mismo día por los «turnos» (seguía un orden fijo, no a quién habla)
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


# Turnos sincronizados con quién habla (autor, 2026-12-14). Un video por personaje que maneja el componente
# ARG.IntercomunicadorTurnos. Son los cuadros del video fuente TAL CUAL, sin ningún fundido:
#   APRETAR       fuente 0 … HABLA-1            (el índice del video es el mismo que el de la fuente)
#   HABLAR ida    fuente HABLA … SALIDA         (la mano ya quieta en el botón)
#   HABLAR vuelta fuente SALIDA-1 … HABLA+1     (al revés: ida y vuelta sin salto; se repite mientras habla)
#   SOLTAR        fuente SALIDA+1 … REPOSO-1
#   REPOSO ida y vuelta  fuente REPOSO … fin … REPOSO+1
# ⚫ Antes (mismo día): los loops se cerraban fundiendo 8 cuadros del final con 8 del comienzo: doble
#   exposición («mini blureado»). No hay pares de cuadros iguales para un corte limpio (diferencia 5–8 veces un
#   paso normal), por eso ida y vuelta.
TURNOS = {"cristian": "intercomunicador_habla_cristian_minimax.mp4", "chofer": "intercomunicador_habla_chofer_minimax.mp4"}
HABLA, SALIDA = 36, 100     # mano quieta en el botón (se mueve en 16–34 al apretar y desde 104 al soltar)
REPOSO = 128                # pose neutra quieta hasta el final


def escribir(cuadros, salida: Path, claves: list[int], crf: int = 20, gop: int = 250) -> None:
    salida.parent.mkdir(parents=True, exist_ok=True)
    expr = "+".join(f"eq(n,{k})" for k in claves)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24",
                          "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", str(crf), "-preset", "slow",
                          "-g", str(gop), "-force_key_frames", f"expr:{expr}", "-movflags", "+faststart", "-an", str(salida)],
                         stdin=subprocess.PIPE)
    for c in cuadros:
        p.stdin.write(np.clip(c, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    copia = REPO / "output/ui/intercomunicador" / salida.name
    copia.parent.mkdir(parents=True, exist_ok=True)
    copia.write_bytes(salida.read_bytes())
    print(f"{salida.name}: {len(cuadros)} cuadros ({len(cuadros) / 24:.1f} s), {salida.stat().st_size // 1024} KB")


def turnos() -> None:
    for quien, archivo in TURNOS.items():
        cs = leer(MEDIA / archivo)
        fin = len(cs) - 1
        orden = list(range(0, SALIDA + 1)) + list(range(SALIDA - 1, HABLA, -1))      # apretar + hablar ida y vuelta
        marcas = {"habla": HABLA, "salida": SALIDA, "finHabla": len(orden) - 1, "suelta": len(orden)}
        orden += list(range(SALIDA + 1, REPOSO))
        marcas["reposo"] = len(orden)
        orden += list(range(REPOSO, fin + 1)) + list(range(fin - 1, REPOSO, -1))
        marcas["fin"] = len(orden) - 1
        # GOP corto: el componente salta a cualquier cuadro de la ida y el salto tiene que decodificarse rápido
        escribir([cs[i] for i in orden], MORGUE / f"intercomunicador_{quien}.mp4",
                 claves=[0, marcas["habla"], marcas["suelta"], marcas["reposo"]], gop=6)
        print(f"  {quien}: {marcas}")


def main() -> None:
    import sys
    pedidos = [a for a in sys.argv[1:]] or ["turnos", "intercomunicador_enojado_loop"]
    for nombre in pedidos:
        if nombre == "turnos":
            turnos()
        else:
            armar(nombre, [MEDIA / c for c in VIDEOS[nombre]])


def armar(nombre: str, rutas: list[Path]) -> None:
    SALIDA = MORGUE / f"{nombre}.mp4"
    COPIA = REPO / "output/ui/intercomunicador" / f"{nombre}.mp4"
    # Clips pegados uno detrás del otro, SIN fundidos (los fundidos se veían como una doble exposición borrosa).
    # Cada clip empieza y termina en la misma imagen, así que las uniones miden como un paso normal (~1,7).
    salida: list[np.ndarray] = []
    for c in rutas:
        salida += leer(c)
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

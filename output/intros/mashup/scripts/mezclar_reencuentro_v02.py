#!/usr/bin/env python3
"""Arma el video del reencuentro con Wipi grabado en el juego (v02, 23/12/2026).

La grabación (scripts/unity_eval/grabar_reencuentro.cs) deja f0000.jpg… a 3840×2160, un cuadro cada 0,02 s de juego, y
datos.csv. El recorder no ve el AudioSource, así que el arranque de cada voz sale de los sprites: la cutscene abre la
boca en el primer tramo con habla de cada línea, que empieza a `inicio` segundos de arrancada la voz:
  wipi-1 (4 tramos, primero a 0,585) · sorry de Cristian (1 tramo, a 0) · wipi-2 (2 tramos, a 0) · wipi-3 (2 tramos, a 0,69)

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/mezclar_reencuentro_v02.py <carpeta de cuadros> <salida.mp4>
"""
from __future__ import annotations

import csv
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
VOCES = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v01/voces"
LINEAS = [  # (archivo, quién habla, tramos de habla de la línea, segundos hasta el primer tramo)
    ("wipi-1-te-fuiste-v01.wav", "wipi", 4, 0.585),
    ("cristian-sorry-v01.wav", "cris", 1, 0.0),
    ("wipi-2-no-hard-feelings-v01.wav", "wipi", 2, 0.0),
    ("wipi-3-me-voy-con-vos-v01.wav", "wipi", 2, 0.690),
]


def arranques_de_habla(filas: list[dict]) -> list[tuple[str, float]]:
    out, antes = [], {"cris": False, "wipi": False}
    for f in filas:
        ahora = {"cris": "habla" in f["cris_sprite"], "wipi": "habla" in f["wipi_sprite"]}
        for q in ("cris", "wipi"):
            if ahora[q] and not antes[q]:
                out.append((q, float(f["t"])))
        antes = ahora
    return out


def main(cuadros: Path, salida: Path) -> None:
    filas = list(csv.DictReader(open(cuadros / "datos.csv")))
    habla = arranques_de_habla(filas)
    voces, k = [], 0
    for archivo, quien, n, inicio in LINEAS:
        tramos = [t for q, t in habla[k:k + n]]
        if len(tramos) != n or any(q != quien for q, _ in habla[k:k + n]):
            sys.exit(f"no cuadran los tramos de {archivo}: {habla[k:k + n]}")
        voces.append((archivo, tramos[0] - inicio))
        k += n
    for a, t in voces:
        print(f"{a}: arranca a {t:.3f} s")
    dur = float(filas[-1]["t"]) + 0.02
    mudo = salida.with_name(salida.stem + "-mudo.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "50", "-i", str(cuadros / "f%04d.jpg"),
                    "-vf", "fps=24,scale=1920:1080:flags=lanczos", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                    "-pix_fmt", "yuv420p", str(mudo)], check=True)
    ent, filt = ["-i", str(mudo)], []
    for i, (a, t) in enumerate(voces, 1):
        ent += ["-i", str(VOCES / a)]
        ms = max(0, round(t * 1000))
        filt.append(f"[{i}:a]aresample=48000,pan=stereo|c0=c0|c1=c0,adelay={ms}|{ms}[v{i}]")
    filt.append("".join(f"[v{i}]" for i in range(1, len(voces) + 1)) +
                f"amix=inputs={len(voces)}:normalize=0,apad,atrim=0:{dur:.3f}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", str(salida)], check=True)
    print("listo", salida)


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

#!/usr/bin/env python3
"""Video de revisión de la cutscene «Reencuentro en casa: primera vez» (23/12/2026).

Toma los cuadros que graba scripts/unity_eval/grabar_cutscene_v01.cs (cámara del juego, 50 cuadros por segundo reales según
la columna t de datos.csv) y su datos.csv (cuadro en que arranca cada línea de AC) y arma un MP4 a 24 fps con las voces en
su lugar. Sin subtítulos: en el juego los pone AC.

    python3 output/cinematicas/cin_casa_reencuentro/mezclar_v01.py <carpeta_cuadros> <salida.mp4>
"""
import csv
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
VOCES = {"1270": "cristian-hey-dad-v01", "1271": "papa-hey-son-v01", "1272": "wipi-1-te-fuiste-v01",
         "1273": "wipi-2-no-hard-feelings-v01", "1274": "wipi-3-me-voy-con-vos-v01"}
PRIMERO = 2   # el cuadro 0 es el del juego antes de que arranque la cutscene

cuadros, salida = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
filas = list(csv.DictReader(open(cuadros / "datos.csv")))
paso = float(filas[2]["t"]) - float(filas[1]["t"])
t0 = float(filas[PRIMERO]["t"])
# el fundido de AC no sale en la captura: si datos.csv trae la columna fade, se oscurecen esos cuadros en una copia
tmp = None
if "fade" in filas[0]:
    import os
    import tempfile
    from PIL import Image, ImageEnhance
    tmp = tempfile.TemporaryDirectory()
    for f in filas:
        n_ = "f%04d.jpg" % int(f["i"])
        al = float(f["fade"] or 0)
        if al > 0.001:
            ImageEnhance.Brightness(Image.open(cuadros / n_)).enhance(max(0.0, 1 - al)).save(Path(tmp.name) / n_, quality=95)
        else:
            os.symlink(cuadros / n_, Path(tmp.name) / n_)
    cuadros_v = Path(tmp.name)
else:
    cuadros_v = cuadros
entradas, filtros = [], []
for f in filas:
    if f["voz"] in VOCES:
        ms = int(round((float(f["t"]) - t0) * 1000))
        k = len(entradas) // 2 + 1
        entradas += ["-i", str(AQUI / "voces" / (VOCES[f["voz"]] + ".wav"))]
        filtros.append(f"[{k}:a]aresample=48000,adelay={ms}|{ms}[v{k}]")
n = len(entradas) // 2
mezcla = ";".join(filtros) + ";" + "".join(f"[v{k}]" for k in range(1, n + 1)) + f"amix=inputs={n}:normalize=0,apad[a]"
cmd = ["ffmpeg", "-v", "error", "-y", "-start_number", str(PRIMERO), "-framerate", f"{1 / paso:g}", "-i", str(cuadros_v / "f%04d.jpg"),
       *entradas, "-filter_complex", f"[0:v]fps=24,scale=1920:1080,format=yuv420p[v];{mezcla}",
       "-map", "[v]", "-map", "[a]", "-shortest", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
       "-c:a", "aac", "-b:a", "192k", "-ac", "2", str(salida)]
subprocess.run(cmd, check=True)
print(salida, "fps de grabación", round(1 / paso), "voces", n)

#!/usr/bin/env python3
"""Copia los sprites v2 de Cristian a Unity y genera el C# que los importa y arma los clips (ver sprites_v2.py).

    python3 scripts/unity_v2_import.py walk_D idle_D ...   → copia y deja el C# en scripts/unity_eval/importar_v2.cs
"""
import json, shutil, sys
from pathlib import Path
REPO = Path(__file__).resolve().parent.parent
SAL = REPO / "output/personajes/npc_tocho/animaciones_v2"
UNI = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2"
reg = json.loads((SAL / "registro.json").read_text())
pedidas = sys.argv[1:] or list(reg)
lineas = []
for a in pedidas:
    tipo, d = a.split("_")
    nombre = f"cris2_{a}"
    dst = UNI / nombre
    if dst.exists():
        for f in dst.glob("*.png"):
            f.unlink()
            Path(str(f) + ".meta").unlink(missing_ok=True)
    dst.mkdir(parents=True, exist_ok=True)
    pngs = sorted((SAL / nombre).glob(f"{nombre}_*.png"))
    for p in pngs:
        shutil.copy2(p, dst / p.name)
    px, py = reg[a]["pivote"]
    estado = ("Walk_" if tipo == "walk" else "Idle_") + d
    if d.endswith("28"):   # cámara a 28°: estados propios del taller de Jim (WalkJim_D, IdleJim_U…)
        estado = ("WalkJim_" if tipo == "walk" else "IdleJim_") + d[:-2]
    fps = reg[a].get("fps", 24)
    lineas.append(f'Importar("{nombre}", {len(pngs)}, {px}f, {py}f, "{estado}", {fps}f);')
    print(f"{nombre}: {len(pngs)} png → {dst}")
plantilla = (REPO / "scripts/unity_eval/importar_v2_plantilla.cs").read_text()
(REPO / "scripts/unity_eval/importar_v2.cs").write_text(plantilla.replace("//LLAMADAS", "\n".join(lineas)))

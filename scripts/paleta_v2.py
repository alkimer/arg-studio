"""Iguala la paleta de las 16 animaciones v2 de Cristian (8 direcciones × quieto/caminata).

Cada dirección salió de un video distinto y el traje, la camisa y la piel cambian de tono entre una y otra:
al girar mientras camina, el color saltaba. Mide el color medio de tres zonas (traje, camisa, piel) en todos los
cuadros de cada dirección y ajusta por canal una ganancia y un desplazamiento (mínimos cuadrados sobre esas tres
zonas) para llevarlas a la referencia: la paleta de los sprites viejos aprobados en las escenas (tocho_idle).
Una sola corrección por dirección (quieto y caminata juntas), así quieto y caminata no se separan entre sí.

Uso:  python3 scripts/paleta_v2.py            → mide y corrige output/personajes/npc_tocho/animaciones_v2/
      python3 scripts/paleta_v2.py D28 U28    → corrige solo esas direcciones (las recién generadas)
      python3 scripts/paleta_v2.py --medir    → solo mide
Correrlo después de sprites_v2.py y antes de unity_v2_import.py. No es idempotente a ciegas: sprites_v2.py
regenera desde los videos, y sobre esos PNG recién hechos se aplica una vez.
"""
import glob, json, sys
from pathlib import Path
import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent / "output/personajes/npc_tocho/animaciones_v2"
# El traje va al tono de la caminata de frente (autor, 2026-12-09: «ese más oscuro es el color que me gusta»);
# antes era [39, 39, 35], el de tocho_idle_00. Camisa y piel siguen con tocho_idle_00 (aprobado).
REF = {"traje": [30, 35, 33], "camisa": [211, 201, 190], "piel": [187, 132, 101]}
DIRS = ["D", "DR", "R", "UR", "U", "UL", "L", "DL"]


def zonas(p):
    L = p.mean(1)
    return {"traje": p[L < 70], "camisa": p[L > 180],
            "piel": p[(p[:, 0] > 110) & (p[:, 0] > p[:, 1] + 15) & (L <= 180)]}


def medir(fs):
    acc = {k: [] for k in REF}
    for f in fs:
        a = np.asarray(Image.open(f).convert("RGBA")).astype(float)
        p = a[a[..., 3] > 200][:, :3]
        for k, v in zonas(p).items():
            if len(v) > 50: acc[k].append(v.mean(0))
    return {k: np.mean(v, 0) for k, v in acc.items() if v}


def main():
    solo = "--medir" in sys.argv
    global solo_dirs
    solo_dirs = [a for a in sys.argv[1:] if not a.startswith("--")]   # p. ej. D28 U28: corrige solo esas
    reg = {}
    for d in DIRS:
        fs = sorted(glob.glob(str(BASE / f"cris2_walk_{d}/*.png"))) + sorted(glob.glob(str(BASE / f"cris2_idle_{d}/*.png")))
        fs = [f for f in fs if not f.endswith("_preview.gif")]
        if not fs or (solo_dirs and d not in solo_dirs): continue
        m = medir(fs)
        # de espaldas casi no se ve la camisa: lo que pasa el umbral son puños y la piel de la rotura
        usar = ["traje", "piel"] if d.startswith("U") else ["traje", "camisa", "piel"]
        peso = np.array([3.0 if k == "traje" else 1.0 for k in usar])   # el traje es casi toda la figura
        g, o = np.ones(3), np.zeros(3)
        for c in range(3):
            x = np.array([m[k][c] for k in usar]); y = np.array([REF[k][c] for k in usar])
            A = np.vstack([x, np.ones_like(x)]).T * peso[:, None]
            g[c], o[c] = np.linalg.lstsq(A, y * peso, rcond=None)[0]
        print(f"{d:2} traje {np.round(m['traje']).astype(int)} camisa {np.round(m['camisa']).astype(int)} piel {np.round(m['piel']).astype(int)}"
              f"  → ganancia {np.round(g, 3)} desplazamiento {np.round(o, 1)}")
        reg[d] = {"ganancia": g.round(4).tolist(), "desplazamiento": o.round(2).tolist()}
        if solo: continue
        for f in fs:
            im = Image.open(f).convert("RGBA"); a = np.asarray(im).astype(float)
            a[..., :3] = np.clip(a[..., :3] * g + o, 0, 255)
            Image.fromarray(a.round().astype(np.uint8), "RGBA").save(f)
    if not solo and not solo_dirs:
        (BASE / "paleta.json").write_text(json.dumps({"referencia": REF, "por_direccion": reg}, indent=2))


if __name__ == "__main__":
    main()

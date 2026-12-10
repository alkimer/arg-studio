"""Iguala el gris del traje de Cristian quieto (y hablando) al de su caminata, por dirección.

Pedido del autor (2026-12-09): «el color gris del traje de la imagen estática es diferente de la animación,
modificar las imágenes estáticas para que coincidan». Medido: D, UL y UR estaban más claros que la caminata.

Para cada dirección pedida:
  - mide el traje (píxeles oscuros y poco saturados, del 20 % al 85 % de la altura) en la caminata
    cris2_walk_<D>_cab115 y en la imagen quieta cris2_idle_<D>_cab115_00;
  - ajusta por canal ganancia + desplazamiento que lleva los percentiles 10/25/50/75/90 de la quieta a los
    de la caminata;
  - lo aplica con una máscara suave solo sobre los oscuros (L < 70 completo, se desvanece hasta L = 110),
    así la camisa, la piel y el pelo no cambian;
  - a los cuadros quietos y también a los de habla de esa dirección (la habla se igualó en su momento a la
    quieta: si no, al empezar a hablar el traje saltaría de color).

Escribe en output/personajes/npc_tocho/animaciones_v2/ y en la copia de Unity. Antes de pisar, guarda una copia
en --respaldo. No es idempotente: correrlo una sola vez sobre los PNG originales.

Uso: python3 scripts/igualar_traje_quieto.py D UL UR --respaldo /ruta/respaldo [--medir]

Modo --a-tono D (autor, 2026-12-09: «el traje de frente es el color que me gusta, más oscuro»): para cada
dirección pedida, lleva el traje de su caminata al de la caminata de D y aplica esa misma corrección a la
quieta, la caminata y la habla de esa dirección. Así las 8 direcciones quedan con el tono de frente.
  python3 scripts/igualar_traje_quieto.py DL DR L R U UL UR --a-tono D --respaldo /ruta/respaldo
"""
import argparse, glob, shutil
from pathlib import Path
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "output/personajes/npc_tocho/animaciones_v2"
UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2"
Q = [10, 25, 50, 75, 90]


def traje(files):
    px = []
    for f in files:
        a = np.asarray(Image.open(f).convert("RGBA")).astype(float)
        ys, _ = np.where(a[..., 3] > 220)
        y0, y1 = ys.min(), ys.max(); h = y1 - y0
        sub = a[y0 + int(.20 * h): y0 + int(.85 * h)]
        rgb = sub[..., :3]; L = rgb.mean(-1); s = rgb.max(-1) - rgb.min(-1)
        px.append(rgb[(sub[..., 3] > 220) & (L < 110) & (L > 12) & (s < 35)])
    return np.concatenate(px)


def ajuste(src, ref):
    g, o = np.ones(3), np.zeros(3)
    for c in range(3):
        x = np.percentile(src[:, c], Q); y = np.percentile(ref[:, c], Q)
        g[c], o[c] = np.polyfit(x, y, 1)
    return g, o


def aplicar(f, g, o):
    im = Image.open(f).convert("RGBA")
    a = np.asarray(im).astype(float)
    rgb = a[..., :3]; L = rgb.mean(-1)
    w = np.clip((110 - L) / 40, 0, 1)[..., None]
    nuevo = rgb + w * ((rgb * g + o) - rgb)
    a[..., :3] = np.clip(np.round(nuevo), 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--respaldo", required=False)
    ap.add_argument("--medir", action="store_true")
    ap.add_argument("--a-tono", dest="tono", help="dirección cuyo traje de caminata es la referencia (p. ej. D)")
    args = ap.parse_args()
    if args.tono:
        return a_tono(args)
    for d in args.dirs:
        walk = sorted(glob.glob(str(OUT / f"cris2_walk_{d}_cab115/*.png")))
        quieta = sorted(glob.glob(str(OUT / f"cris2_idle_{d}_cab115/*.png")))
        habla = sorted(glob.glob(str(OUT / f"cris2_talk_{d}_cab115/*.png"))) + \
            sorted(glob.glob(str(OUT / f"cris2_talk_{d}_[abc]_cab115/*.png")))
        ref, src = traje(walk), traje(quieta[:1])
        g, o = ajuste(src, ref)
        print(f"{d:3} traje quieta {np.median(src, 0).astype(int)} → caminata {np.median(ref, 0).astype(int)}"
              f"  ganancia {np.round(g, 3)} desplazamiento {np.round(o, 1)}  ({len(quieta)} quietos, {len(habla)} de habla)")
        if args.medir:
            continue
        for f in quieta + habla:
            f = Path(f); rel = f.relative_to(OUT)
            if args.respaldo:
                dst = Path(args.respaldo) / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                if not dst.exists():
                    shutil.copy2(f, dst)
            nuevo = aplicar(f, g, o)
            nuevo.save(f)
            u = UNITY / rel
            if u.exists():
                nuevo.save(u)


def guardar(f, nuevo, respaldo):
    f = Path(f); rel = f.relative_to(OUT)
    if respaldo:
        dst = Path(respaldo) / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if not dst.exists():
            shutil.copy2(f, dst)
    nuevo.save(f)
    u = UNITY / rel
    if u.exists():
        nuevo.save(u)


def a_tono(args):
    ref = traje(sorted(glob.glob(str(OUT / f"cris2_walk_{args.tono}_cab115/*.png"))))
    for d in args.dirs:
        walk = sorted(glob.glob(str(OUT / f"cris2_walk_{d}_cab115/*.png")))
        quieta = sorted(glob.glob(str(OUT / f"cris2_idle_{d}_cab115/*.png")))
        habla = sorted(glob.glob(str(OUT / f"cris2_talk_{d}_cab115/*.png"))) + \
            sorted(glob.glob(str(OUT / f"cris2_talk_{d}_[abc]_cab115/*.png")))
        g, o = ajuste(traje(walk), ref)
        print(f"{d:3} caminata {np.median(traje(walk), 0).astype(int)} → {args.tono} {np.median(ref, 0).astype(int)}"
              f"  ganancia {np.round(g, 3)} desplazamiento {np.round(o, 1)}  ({len(quieta)}+{len(walk)}+{len(habla)} cuadros)")
        if args.medir:
            continue
        for f in quieta + walk + habla:
            guardar(f, aplicar(f, g, o), args.respaldo)


if __name__ == "__main__":
    main()

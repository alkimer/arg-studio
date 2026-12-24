#!/usr/bin/env python3
"""Cristian hablando de perfil (R, L) y en diagonal DR, hecho sobre su sprite quieto del juego (24/12/2026). Sin gasto.

Talk_R, Talk_L y Talk_DR mostraban el Idle: Cristian hablaba con la boca cerrada. Esto baja la mandíbula (gira desde la
oreja), pinta el interior de la boca y mueve apenas la cabeza desde el cuello. La cara, el traje y la escala son los del
Idle, así que no hay salto al empezar ni al terminar de hablar.

    python3 scripts/habla_perfil.py            # escribe los sprites en Unity y scripts/habla_perfil.json (secuencias)
    python3 scripts/habla_perfil.py --prueba CARPETA

Cada sprite es <boca 0-3><cabeza 0-3>; el clip los repite, así pesa poco en el build.
Después: scripts/unity_eval/importar_habla_perfil.cs
"""
import argparse, json, math
from pathlib import Path
import numpy as np
from PIL import Image

BASE = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2"
BOCA = [0, .38, .7, 1.0]
CABEZA = [0, .7, 1.5, -.7]           # grados; positivo = hacia adelante
# labio: comisura -> frente (línea de la boca). bisagra: junto a la oreja. menton: contorno de la mandíbula. cuello: giro.
DIR = {
    "R": dict(f=1, labio=[(148, 147.5), (160, 148.5), (177, 148.8)], bis=(112, 150), abre=10,
              mand=[(109, 148), (148, 147.5), (177, 148.8), (177, 158), (171, 164), (169, 176), (165, 181), (143, 181.5), (130, 176.5), (114, 169.5), (109, 160)], cuello=(118, 195), y=(160, 215)),
    "L": dict(f=-1, labio=[(99, 154), (90, 155.5), (74, 156)], bis=(140, 156), abre=10,
              mand=[(143, 154), (99, 154), (74, 156), (74, 162), (79, 170), (81, 180), (87, 188.5), (102, 188.5), (120, 182.5), (135, 176), (141, 166)], cuello=(133, 200), y=(168, 220)),
    "DR": dict(f=1, labio=[(199, 163.5), (210, 165), (224, 166.3)], bis=(164, 160), abre=9,
               mand=[(161, 158), (199, 163.5), (224, 166.3), (222, 173), (220, 182), (217, 190), (208, 191.5), (199, 190.5), (180, 181), (165, 171), (161, 164)], cuello=(180, 205), y=(175, 225)),
}
SS = 4


def paso(t):
    t = np.clip(t, 0, 1)
    return t * t * (3 - 2 * t)


def poligono(pts, tam):
    from PIL import ImageDraw, ImageFilter
    m = Image.new("L", (tam[0] * SS, tam[1] * SS), 0)
    ImageDraw.Draw(m).polygon([((x + .5) * SS, (y + .5) * SS) for x, y in pts], fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255


def abrir(im, d, k):
    """im: RGBA premultiplicado (float, sobremuestreado SS). k: cuánto abre (0-1)."""
    if k == 0:
        return im
    H, W = im.shape[:2]
    f, (bx, _) = d["f"], d["bis"]
    X = (np.arange(W) + .5) / SS - .5
    lab = sorted(d["labio"])
    yl = np.interp(X, [p[0] for p in lab], [p[1] for p in lab])
    xc, xf = d["labio"][0][0], d["labio"][-1][0]
    largo = abs(xf - bx)
    giro = np.clip((X - bx) * f / largo, 0, 1.05) * d["abre"] * k      # cuánto baja la mandíbula en cada columna
    q = paso((X - xc) * f / (abs(xf - xc) * .55))                      # se separa recién pasada la comisura
    mask = poligono(d["mand"], (W // SS, H // SS))
    capa = im * mask[..., None]
    out = im.copy()
    Y = (np.arange(H) + .5) / SS - .5
    for i in np.nonzero(giro > .05)[0]:
        baja = giro[i] * np.maximum(q[i], paso((Y - yl[i]) / 16))
        baja[Y < yl[i]] = giro[i] * q[i]
        dest = np.maximum.accumulate(Y + baja)
        src = np.interp(Y, dest, np.arange(H), left=-1)
        a = np.clip(src.astype(int), 0, H - 2); fr = np.clip(src - a, 0, 1)[:, None]
        col = capa[a, i] * (1 - fr) + capa[a + 1, i] * fr
        hueco = giro[i] * q[i]
        if (X[i] - xf + 7) * f > 0:                                   # delante de los labios no queda nada del mentón original
            out[(Y >= yl[i]) & (Y <= yl[i] + 15), i] = 0
        if hueco > .15:                                               # interior de la boca
            dentro = (Y >= yl[i]) & (Y <= yl[i] + hueco + .6)
            if (xf - 3 - X[i]) * f > 0:
                op = im[int((yl[i] - 1.5) * SS), i, 3]
                t = np.clip((Y - yl[i]) / max(hueco, 1), 0, 1)[:, None]
                c = np.array([58, 24, 22]) * (1 - t) + np.array([122, 52, 46]) * t
                dientes = (Y > yl[i] + .9) & (Y < yl[i] + .9 + min(2.2, hueco * .3)) & ((X[i] - xc) * f > 8) & (hueco > 3)
                c[dientes] = (226, 214, 196)
                n = dentro.nonzero()[0]
                out[n, i, :3] = c[n] / 255 * op; out[n, i, 3] = op
            else:
                n = dentro.nonzero()[0]
                out[n, i] = 0                                         # entre los labios, por delante: aire
        ma = col[:, 3:4]
        out[:, i] = col + out[:, i] * (1 - ma)
    return out


def girar(im, d, g):
    if g == 0:
        return im
    H, W = im.shape[:2]
    alto = int(d["y"][1] * SS)
    yy, xx = np.mgrid[0:alto, 0:W].astype(np.float32)
    x, y = (xx + .5) / SS - .5, (yy + .5) / SS - .5
    a = math.radians(g) * d["f"] * (1 - paso((y - d["y"][0]) / (d["y"][1] - d["y"][0])))
    cx, cy = d["cuello"]
    sx = cx + np.cos(a) * (x - cx) + np.sin(a) * (y - cy)
    sy = cy - np.sin(a) * (x - cx) + np.cos(a) * (y - cy)
    sx = np.clip((sx + .5) * SS - .5, 0, W - 1.001); sy = np.clip((sy + .5) * SS - .5, 0, H - 1.001)
    i, j = sx.astype(int), sy.astype(int); u, v = (sx - i)[..., None], (sy - j)[..., None]
    out = im.copy()
    out[:alto] = (im[j, i] * (1 - u) + im[j, i + 1] * u) * (1 - v) + (im[j + 1, i] * (1 - u) + im[j + 1, i + 1] * u) * v
    return out


def sprite(orig, d, b, c):
    """orig: PIL RGBA. Solo recalcula de la cabeza al cuello; el resto queda idéntico al Idle."""
    if b == 0 and c == 0:
        return orig.copy()
    alto = 260
    z = np.asarray(orig.crop((0, 0, orig.width, alto)), np.float32) / 255
    z[..., :3] *= z[..., 3:]
    g = np.stack([np.asarray(Image.fromarray(z[..., k]).resize((orig.width * SS, alto * SS), Image.BICUBIC)) for k in range(4)], -1)
    g = np.clip(girar(abrir(g, d, BOCA[b]), d, CABEZA[c]), 0, 1)
    p = g.reshape(alto, SS, orig.width, SS, 4).mean((1, 3))
    p[..., :3] = np.where(p[..., 3:] > .002, p[..., :3] / np.maximum(p[..., 3:], .002), 0)
    n = Image.fromarray((np.clip(p, 0, 1) * 255).round().astype(np.uint8), "RGBA")
    o = orig.copy(); o.paste(n.crop((0, 0, orig.width, d["y"][1])), (0, 0))
    return o


def secuencia():
    """Sílabas a 12 fps: abre, cierra, con pausas. Empieza y termina en 00 (el Idle)."""
    boca = "0123102310132102 0013210231 0232101 3202313210 012302132100".replace(" ", "")
    cab = "0000001111112222 2222111110 0000333 3300000111 112221111000".replace(" ", "")
    assert len(boca) == len(cab)
    return [a + b for a, b in zip(boca, cab)]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--prueba"); a = ap.parse_args()
    seq = secuencia(); reg = {}
    for D, d in DIR.items():
        orig = Image.open(BASE / f"cris2_idle_{D}_cab115/cris2_idle_{D}_cab115_00.png").convert("RGBA")
        nom = f"cris2_talk_{D}_cab115"
        sal = Path(a.prueba) if a.prueba else BASE / nom; sal.mkdir(parents=True, exist_ok=True)
        for s in sorted(set(seq)):
            sprite(orig, d, int(s[0]), int(s[1])).save(sal / f"{nom}_{s}.png")
        reg[D] = {"sprites": len(set(seq)), "tam": orig.size}
    print(reg, len(seq), "cuadros")
    if not a.prueba:
        Path(__file__).with_suffix(".json").write_text(json.dumps({"fps": 12, "secuencia": seq, **reg}, indent=1) + "\n")

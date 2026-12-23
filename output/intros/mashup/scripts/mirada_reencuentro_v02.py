#!/usr/bin/env python3
"""Mirada de Cristian hacia Wipi en los sprites del reencuentro v02 (23/12/2026).

Marco: «mientras Wipi le habla mira hacia arriba, debería mirarla a Wipi». Kling dejó los iris arriba a la derecha,
pegados al párpado: parece mirar por encima de ella. La cara de Wipi está a su derecha y más abajo (a la altura de su
pecho). Sin regenerar el video, se redibuja el iris en cada cuadro: se borra (relleno con el blanco del ojo de alrededor,
sin tocar la línea del párpado) y se vuelve a pintar corrido abajo a la derecha, recortado por el contorno del ojo.

· Los ojos se siguen cuadro a cuadro: template de ojos y cejas del cuadro de referencia (cris2_cuclillas_DR_000) y,
  dentro de cada ojo, el disco más oscuro cerca de donde debería estar el iris.
· Si el ojo se cierra (parpadeo, ojos cerrados del abrazo) la corrección baja con la cantidad de blanco visible.
· Los PNG originales se guardan una vez en sprites/_sin_mirada/<clip>/ y siempre se trabaja desde ahí.

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/mirada_reencuentro_v02.py            # todos los clips
    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/mirada_reencuentro_v02.py --prueba   # solo la hoja de control
"""
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
SAL = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"
ORIG = SAL / "_sin_mirada"
REF = "cris2_cuclillas_DR"
# en el cuadro de referencia: centro del iris, radio, y el corrimiento hacia Wipi (px del sprite)
# x0/x1: el ancho del ojo respecto del iris; D: cuánto baja el párpado de arriba (mirada hacia abajo, como Kling la dibuja
# al empezar el abrazo: ojo más angosto, iris del párpado al borde de abajo y el blanco a la izquierda)
OJOS = [dict(c=(279.5, 122.5), r=5.0, d=(1.8, 1.7), x0=-14, x1=7, D=3.6),    # ojo cercano
        dict(c=(309.5, 121.0), r=4.0, d=(1.0, 1.7), x0=-7, x1=3, D=3.0)]     # ojo lejano, contra el borde de la cara
CEJAS = (252, 100, 322, 140)                              # caja de ojos y cejas para seguir la cabeza
# clip → peso por cuadro (1 = corrección entera)
CLIPS = {
    "cris2_cuclillas_DR": lambda k, n: 1.0,
    "cris2_cuclillas_habla_DR": lambda k, n: 1.0,
    "cris2_cuclillas_mira_DR": lambda k, n: float(np.clip((k - 18) / 16, 0, 1)),   # sube la cabeza hasta el 34
    "cris2_abrazo_DR": lambda k, n: float(np.clip(1 - k / 6, 0, 1)),   # desde el cuadro 6 Kling ya lo hace mirar abajo, a Wipi
}


def leer(p: Path) -> np.ndarray:
    return np.asarray(Image.open(p).convert("RGBA")).astype(np.float32)


def lum(rgb: np.ndarray) -> np.ndarray:
    return rgb.mean(2)


def sat(rgb: np.ndarray) -> np.ndarray:
    mx = rgb.max(2)
    return (mx - rgb.min(2)) / np.maximum(mx, 1)


def blanco_visible(rgb: np.ndarray, c, r) -> int:
    x0, y0 = int(c[0] - r - 8), int(c[1] - r - 3)
    caja = rgb[y0:int(c[1] + r + 6), x0:int(c[0] + r + 6)]
    return int(((lum(caja) > 165) & (sat(caja) < 0.25)).sum())


def iris_cerca(L: np.ndarray, c, r, busca=3) -> tuple[float, float]:
    """El disco de radio r más oscuro a menos de `busca` px de c."""
    best, bc = 1e9, c
    for dy in np.arange(-busca, busca + 0.1, 0.5):
        for dx in np.arange(-busca, busca + 0.1, 0.5):
            cx, cy = c[0] + dx, c[1] + dy
            yy, xx = np.mgrid[int(cy - r):int(cy + r) + 1, int(cx - r):int(cx + r) + 1]
            m = (xx - cx) ** 2 + (yy - cy) ** 2 <= (r * 0.8) ** 2
            v = L[yy[m], xx[m]].mean()
            if v < best:
                best, bc = v, (cx, cy)
    return bc


def mover_iris(im: np.ndarray, c, r, d, peso: float) -> np.ndarray:
    if peso <= 0.01:
        return im
    rgb = im[..., :3].copy()
    H, W = rgb.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dist = np.hypot(xx - c[0], yy - c[1])
    L, S = lum(rgb), sat(rgb)
    # lo que se puede borrar: el disco del iris salvo su borde de arriba (ahí está la línea del párpado)
    borrar = (dist <= r + 0.6) & (yy > c[1] - r + 1.2)
    # apertura del ojo: blanco + iris visible, cerrada y sin agujeros
    escl = (L > 120) & (S < 0.32) & (dist < r + 9) & (np.abs(yy - c[1]) < r + 4)
    apert = (escl | borrar).astype(np.uint8)
    apert = cv2.morphologyEx(apert, cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)).astype(bool)
    # 1) iris borrado: el blanco de alrededor se extiende hacia adentro
    m8 = borrar.astype(np.uint8)
    limpio = cv2.inpaint(rgb.clip(0, 255).astype(np.uint8), m8, 3, cv2.INPAINT_TELEA).astype(np.float32)
    # el relleno no puede ser más oscuro que el blanco del ojo menos su sombra natural bajo el párpado
    if escl.sum() > 4:
        b = np.percentile(rgb[escl], 60, axis=0)
        som = np.clip((yy - (c[1] - r)) / (2 * r), 0, 1)[..., None]       # más sombra arriba, contra el párpado
        base = b * (0.82 + 0.18 * som)
        limpio = np.where(borrar[..., None], np.maximum(limpio, base * 0.9) * 0.5 + base * 0.5, limpio)
    # 2) al mirar abajo el párpado de arriba acompaña al iris: el hueco que deja el iris arriba se cubre con el
    #    párpado, que baja hasta dy sobre el centro del iris y se afina hacia los costados (sin muesca blanca)
    dx, dy = d[0] * peso, d[1] * peso
    tapa = (L < 45) & (dist < r + 3) & (yy < c[1])
    color_tapa = np.median(rgb[tapa], 0) if tapa.sum() > 3 else np.array([15, 15, 14], np.float32)
    borde_tapa = c[1] - r + 1.2                                              # donde empieza lo borrable
    afina = np.clip(1 - np.abs(xx - (c[0] + dx)) / (r + 1.0), 0, 1) ** 0.7
    baja = 0 * afina                                         # el párpado lo baja bajar_parpado(), con una deformación
    w_tapa = np.clip((borde_tapa + baja - yy) + 0.5, 0, 1) * borrar
    # lo que queda entre el párpado y el iris es blanco en sombra (no blanco brillante), con la curva del iris
    if escl.sum() > 4:
        sombra = np.percentile(rgb[escl], 60, axis=0) * 0.72
        hueco = borrar & (L < 150) & (yy < c[1] + dy)
        limpio = np.where(hueco[..., None], sombra, limpio)
    limpio = limpio * (1 - w_tapa[..., None]) + color_tapa * w_tapa[..., None]
    # 3) iris nuevo (con su brillo), corrido d·peso, recortado por la apertura y por el párpado que bajó
    src = cv2.remap(rgb, xx - dx, yy - dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    visible_antes = cv2.remap(borrar.astype(np.float32), xx - dx, yy - dy, cv2.INTER_LINEAR)
    oscuro = np.median(rgb[borrar & (L < 90)], 0) if (borrar & (L < 90)).sum() > 3 else np.array([30, 32, 30], np.float32)
    iris = src * visible_antes[..., None] + oscuro * (1 - visible_antes[..., None])   # lo que estaba bajo el párpado
    dn = np.hypot(xx - (c[0] + dx), yy - (c[1] + dy))
    a = np.clip(r + 0.5 - dn, 0, 1) * apert.astype(np.float32) * (1 - w_tapa)
    out = limpio * (1 - a[..., None]) + iris * a[..., None]
    # mezcla suave con el original en el borde de la zona tocada
    zona = cv2.GaussianBlur((borrar | (a > 0)).astype(np.float32), (3, 3), 0.7)
    zona = np.maximum(zona, (borrar | (a > 0)).astype(np.float32))
    res = im.copy()
    res[..., :3] = rgb * (1 - zona[..., None]) + out * zona[..., None]
    return res


def bajar_parpado(im: np.ndarray, c, r, e, peso: float) -> np.ndarray:
    """Baja la línea del párpado de arriba D px sobre el iris (menos hacia los rabillos). Deformación vertical: la piel
    de arriba se estira, lo que queda entre el párpado y el borde de abajo se comprime; el borde de abajo no se mueve."""
    D = e["D"] * peso
    if D < 0.1:
        return im
    H, W = im.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    xc = c[0] + e["d"][0] * peso
    a0, a1 = c[0] + e["x0"], c[0] + e["x1"]
    u = np.clip((xx - a0) / (a1 - a0), 0, 1)
    # ventana: máxima sobre el iris, cero en los rabillos
    up = np.clip((xc - a0) / (a1 - a0), 0.05, 0.95)
    w = np.where(u < up, np.sin(np.pi / 2 * u / up), np.sin(np.pi / 2 * (1 - u) / (1 - up))) ** 1.2
    ylid, ytop, ybot = c[1] - r - 0.5, c[1] - r - 8, c[1] + r + 3.5
    f = np.where(yy < ylid, np.clip((yy - ytop) / (ylid - ytop), 0, 1), np.clip((ybot - yy) / (ybot - ylid), 0, 1))
    d = D * w * f
    src = cv2.remap(im, xx, yy - d, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    res = im.copy()
    m = (d > 0.01)[..., None]
    res = np.where(m, src, im)
    res[..., 3] = im[..., 3]                    # la silueta no cambia
    return res


def seguir(im: np.ndarray, tpl: np.ndarray, pos_ref) -> tuple[tuple[float, float], float]:
    g = cv2.cvtColor(im[..., :3].clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
    res = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED)
    _, mx, _, loc = cv2.minMaxLoc(res)
    return (loc[0] - pos_ref[0], loc[1] - pos_ref[1]), mx


def corregir_clip(nombre: str, tpl, ref_blanco) -> list[str]:
    o, s = ORIG / nombre, SAL / nombre
    o.mkdir(parents=True, exist_ok=True)
    for f in s.glob(f"{nombre}_[0-9]*.png"):          # respaldo de cada cuadro que todavía no lo tenga
        if not (o / f.name).exists():
            shutil.copy2(f, o / f.name)
    fs = sorted(o.glob(f"{nombre}_[0-9]*.png"))
    log = []
    w, h = CEJAS[2] - CEJAS[0], CEJAS[3] - CEJAS[1]
    previo = None                               # (template del cuadro anterior, su desplazamiento)
    for k, f in enumerate(fs):
        im = leer(f)
        (tx, ty), score = seguir(im, tpl, CEJAS[:2])
        if score < 0.7 and previo is not None:   # la cabeza cambió (se inclina): se encadena con el cuadro anterior
            (px, py), pt = previo
            (qx, qy), s2 = seguir(im, pt, (0, 0))
            if s2 > 0.85:
                tx, ty, score = qx - CEJAS[0], qy - CEJAS[1], s2
        g = cv2.cvtColor(im[..., :3].clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
        x0, y0 = int(round(CEJAS[0] + tx)), int(round(CEJAS[1] + ty))
        if score >= 0.7 and 0 <= x0 and 0 <= y0 and x0 + w <= g.shape[1] and y0 + h <= g.shape[0]:
            previo = ((tx, ty), g[y0:y0 + h, x0:x0 + w].copy())
        peso_clip = CLIPS[nombre](k, len(fs))
        L = lum(im[..., :3])
        for j, e in enumerate(OJOS):
            if score < 0.7 or peso_clip <= 0:
                continue
            c = iris_cerca(L, (e["c"][0] + tx, e["c"][1] + ty), e["r"])
            abierto = blanco_visible(im[..., :3], c, e["r"]) / max(ref_blanco[j], 1)
            peso = peso_clip * float(np.clip((abierto - 0.35) / 0.35, 0, 1))
            im = mover_iris(im, c, e["r"], e["d"], peso)
            im = bajar_parpado(im, c, e["r"], e, peso)
            if k % 8 == 0 or nombre == "cris2_abrazo_DR" and k < 34 and k % 3 == 0:
                log.append(f"{nombre} {k:3d} seguimiento {score:.2f} ojo{j} abierto {abierto:.2f} peso {peso:.2f}")
        Image.fromarray(im.clip(0, 255).astype(np.uint8)).save(s / f.name, optimize=True)
    return log


def hoja(nombres_cuadros, salida: Path) -> None:
    """Antes / después, cabeza ampliada, para mirar."""
    filas = []
    for nombre, k in nombres_cuadros:
        par = []
        for base in (ORIG, SAL):
            im = Image.open(base / nombre / f"{nombre}_{k:03d}.png").convert("RGBA")
            g = Image.new("RGBA", im.size, (128, 128, 128, 255))
            g.alpha_composite(im)
            tpl_pos = seguir(np.asarray(g).astype(np.float32), TPL, CEJAS[:2])[0]
            x0, y0 = CEJAS[0] - 20 + tpl_pos[0], CEJAS[1] - 10 + tpl_pos[1]
            par.append(g.crop((x0, y0, x0 + 110, y0 + 60)).resize((330, 180), Image.LANCZOS))
        filas.append(par)
    W = Image.new("RGB", (660 * 3, 180 * ((len(filas) + 2) // 3)), (40, 40, 40))
    for i, (a, b) in enumerate(filas):
        W.paste(a.convert("RGB"), ((i % 3) * 660, (i // 3) * 180))
        W.paste(b.convert("RGB"), ((i % 3) * 660 + 330, (i // 3) * 180))
    W.save(salida)


ref_im = leer((ORIG if (ORIG / REF).exists() else SAL) / REF / f"{REF}_000.png")
_g = cv2.cvtColor(ref_im[..., :3].clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY)
TPL = _g[CEJAS[1]:CEJAS[3], CEJAS[0]:CEJAS[2]].copy()
REF_BLANCO = [blanco_visible(ref_im[..., :3], iris_cerca(lum(ref_im[..., :3]), e["c"], e["r"]), e["r"]) for e in OJOS]

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--prueba", action="store_true")
    ap.add_argument("--hoja", default="/private/tmp/claude-501/s/868558326690/mirada_hoja.png")
    a = ap.parse_args()
    if a.prueba:
        o = ORIG / REF
        o.mkdir(parents=True, exist_ok=True)
        if not (o / f"{REF}_000.png").exists():
            shutil.copy2(SAL / REF / f"{REF}_000.png", o / f"{REF}_000.png")
        im = leer(o / f"{REF}_000.png")
        g = []
        for p in (0, 0.5, 1.0, 1.3):
            r = im
            for e in OJOS:
                r = mover_iris(r, e["c"], e["r"], e["d"], p)
                r = bajar_parpado(r, e["c"], e["r"], e, p)
            x = Image.fromarray(r.clip(0, 255).astype(np.uint8))
            b = Image.new("RGBA", x.size, (128, 128, 128, 255)); b.alpha_composite(x)
            g.append(b.crop((240, 90, 340, 150)).resize((400, 240), Image.LANCZOS))
        t = Image.new("RGB", (1600, 240))
        for i, x in enumerate(g):
            t.paste(x.convert("RGB"), (i * 400, 0))
        t.save(a.hoja)
        print("blanco de referencia", REF_BLANCO)
    else:
        for n in CLIPS:
            for l in corregir_clip(n, TPL, REF_BLANCO):
                print(l)
        hoja([("cris2_cuclillas_DR", 0), ("cris2_cuclillas_DR", 30), ("cris2_cuclillas_DR", 64),
              ("cris2_cuclillas_habla_DR", 10), ("cris2_cuclillas_habla_DR", 30), ("cris2_cuclillas_mira_DR", 25),
              ("cris2_cuclillas_mira_DR", 40), ("cris2_abrazo_DR", 0), ("cris2_abrazo_DR", 15)], Path(a.hoja))

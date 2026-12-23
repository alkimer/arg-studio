#!/usr/bin/env python3
"""Sprites del reencuentro con Wipi en el juego, v02 (23/12/2026). Rehecho tras el reclamo de Marco sobre la v01
(«la cara de Cristian super deformada, camina a través de la puerta, va como en el aire, Wipi no está al lado del TV»).

Cambios contra la v01:
· Cristian mira a la derecha (DR) y se agacha a la IZQUIERDA de Wipi, que queda en su lugar del juego, junto al TV.
· Los videos son de Kling 3 Pro y arrancan del sprite REAL del juego (cris2_idle_DR_cab115_00, con la cabeza +15 % ya
  puesta), escalado ×1,35 sobre verde 1080×1920: el cuadro 0 es el juego. Cada video empieza en el último cuadro del
  anterior. Ya no se agranda la cabeza después (era parte de la deformación de la v01) ni hay imágenes clave redibujadas.
· Escala de vuelta al juego = 1/1,35, medida y confirmada contra el sprite en el cuadro 0; pivote = el del idle DR.

Videos en arte/reencuentro-wipi-juego-v02/videos/:
  cristian-agacharse-DR-kling-v01.mp4   → cris2_agacharse_DR       (121 cuadros)
  cristian-cuclillas-DR-kling-v01.mp4   → cris2_cuclillas_mira_DR  (0-1 s: levanta la cabeza hacia Wipi, una vez)
                                          cris2_cuclillas_DR       (escucha, en bucle)
                                          cris2_cuclillas_habla_DR (habla)
    (los cortes se fijan con --cortes después de mirar el video cuadro por cuadro)

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/sprites_reencuentro_v02.py agacharse
    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/sprites_reencuentro_v02.py cuclillas --cortes 0,24,96,156,192
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
from sprites_video import escalar, quitar_verde  # noqa: E402
from sprites_v2 import igualar_color  # noqa: E402

BASE = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02"
V, SAL = BASE / "videos", BASE / "sprites"
INICIO = json.loads((BASE / "claves/inicio-cristian-parado-DR-v01.json").read_text())
REF = REPO / "output/personajes/npc_tocho/animaciones_v2/cris2_idle_DR_cab115/cris2_idle_DR_cab115_00.png"
# escala y pivote por correlación del alfa del cuadro 0 contra el sprite del juego (claves/ajuste-cuadro0.json, 0,991):
# Kling reencuadra apenas (0,3 %) respecto de 1/1,35
AJ = json.loads((BASE / "claves/ajuste-cuadro0.json").read_text())
S = AJ["escala"]
PIV = tuple(AJ["pivote"])


def leer(f: Path) -> list[np.ndarray]:
    w, h = (int(x) for x in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                                    "stream=width,height", "-of", "csv=p=0", str(f)]).decode().split(","))
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           capture_output=True, check=True).stdout
    n = len(crudo) // (w * h * 3)
    return [np.frombuffer(crudo, np.uint8, w * h * 3, i * w * h * 3).reshape(h, w, 3) for i in range(n)]


def solo_figura(rgba: np.ndarray) -> np.ndarray:
    """Se queda con la mancha más grande (saca motas sueltas del fondo)."""
    import cv2
    a = rgba[..., 3]
    n, et, st, _ = cv2.connectedComponentsWithStats((a > 20).astype(np.uint8))
    if n <= 2:
        return rgba
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = cv2.dilate((et == k).astype(np.uint8), np.ones((5, 5), np.uint8))
    out = rgba.copy()
    out[..., 3] = (a * m).astype(np.uint8)
    return out


def preparar(video: str) -> list[np.ndarray]:
    return [escalar(solo_figura(quitar_verde(f)), S) for f in leer(V / video)]


def exportar(nombre: str, imgs: list[np.ndarray], piv: tuple[float, float], fps: int = 24) -> dict:
    cajas = [Image.fromarray(i).getbbox() for i in imgs]
    x0 = min(c[0] for c in cajas) - 8
    y0 = min(c[1] for c in cajas) - 8
    x1 = max(c[2] for c in cajas) + 8
    y1 = max(max(c[3] for c in cajas) + 2, int(piv[1]) + 4)
    W, H = -(-(x1 - x0) // 4) * 4, -(-(y1 - y0) // 4) * 4
    y0 = y1 - H
    out = SAL / nombre
    out.mkdir(parents=True, exist_ok=True)
    for v in out.glob("*.png"):
        v.unlink()
    rec = []
    for k, im in enumerate(imgs):
        lz = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        pil = Image.fromarray(im)
        lz.alpha_composite(pil.crop((max(0, x0), max(0, y0), min(pil.width, x0 + W), min(pil.height, y0 + H))),
                           (max(0, -x0), max(0, -y0)))
        lz.save(out / f"{nombre}_{k:03d}.png", optimize=True)
        rec.append(lz)
    pivote = [round((piv[0] - x0) / W, 5), round((y0 + H - piv[1]) / H, 5)]
    gris = [Image.alpha_composite(Image.new("RGBA", (W, H), (128, 128, 128, 255)), r).convert("RGB").resize((W // 2, H // 2))
            for r in rec]
    gris[0].save(out / f"{nombre}_preview.gif", save_all=True, append_images=gris[1:], duration=round(1000 / fps), loop=0)
    info = {"frames": len(imgs), "tam": [W, H], "pivote": pivote, "fps": fps, "escala_video": round(S, 5)}
    (out / "info.json").write_text(json.dumps(info, indent=1))
    print(f"{nombre}: {len(imgs)} cuadros {W}x{H}, pivote {pivote}")
    return info


def chequeo_cuadro0(c0: np.ndarray) -> None:
    """El cuadro 0 tiene que caer sobre el sprite del juego: mismo alto y mismos pies."""
    ref = np.asarray(Image.open(REF).convert("RGBA"))
    ar, ac = ref[..., 3] > 128, c0[..., 3] > 128
    yr, yc = np.where(ar.any(1))[0], np.where(ac.any(1))[0]
    print(f"chequeo cuadro 0: alto juego {yr.max() - yr.min()} px, alto video {yc.max() - yc.min()} px; "
          f"suela video {yc.max()} vs pivote {PIV[1]:.1f}")


def color(imgs: list[np.ndarray]) -> list[np.ndarray]:
    ref = np.asarray(Image.open(REF).convert("RGBA"))
    return igualar_color(imgs, ref, base=imgs[:1])


# ───────────────────────────────── pies en el piso
# Kling sube la figura ~23 px (del sprite) mientras se agacha: con el pivote del idle, en cuclillas los zapatos quedaban
# en el aire sobre la sombra (Marco ya lo había marcado en la v01: «va como en el aire»). Se baja el contenido para que
# la suela más baja pise la fila del pivote.
SUBIDA_CUCLILLAS = 23   # medida en cuclillas, mira y abrazo (22,7 a 24,7)


def hueco_suela(rgba: np.ndarray, fila_pivote: float) -> float:
    filas = np.where((rgba[..., 3] > 128).sum(1) >= 6)[0]
    return fila_pivote - filas.max()


def bajar(imgs: list[np.ndarray], dys: list[int]) -> list[np.ndarray]:
    out = []
    for im, dy in zip(imgs, dys):
        dy = int(dy)
        if dy <= 0:
            out.append(im)
            continue
        z = np.zeros((im.shape[0] + dy, im.shape[1], 4), np.uint8)
        z[dy:] = im
        out.append(z)
    return out


def suavizar(v: list[float], ventana: int = 7) -> list[int]:
    import scipy.ndimage as nd
    m = nd.median_filter(np.asarray(v, float), size=5, mode="nearest")
    m = nd.uniform_filter1d(m, size=ventana, mode="nearest")
    return [max(0, round(x)) for x in m]


def inicio_abrazo(cuadro: int = 40, xC: float = 1.744) -> None:
    """Primer cuadro del abrazo con la geometría del juego, fondo azul 1080x1080. Cristian = cuadro `cuadro` del video
    de cuclillas (mirando a Wipi); Wipi = wipi_girada_izq_idle_000 a su escala del juego. Juego: Cristian en (xC, -1,60),
    escala de sorting 145,3 (hijo 0,3778); Wipi en (3,127, -1,369), 191 px por unidad. Todo ×0,8 para que entre."""
    F = leer(V / "cristian-cuclillas-DR-kling-v01.mp4")
    c = solo_figura(quitar_verde(F[cuadro]))
    pivC = (PIV[0] / S, PIV[1] / S)
    mundo_px_video = 1.453 * 0.26 / 100 * S
    yC, xW, yW = -1.60, 3.127, -1.369
    wi = Image.open(SAL / "wipi_girada_izq_idle/wipi_girada_izq_idle_000.png")
    wp = json.loads((SAL / "wipi_girada_izq_idle/info.json").read_text())["pivote"]
    K = 0.8
    kW = (1 / 191) / mundo_px_video * K
    wv = wi.resize((round(wi.width * kW), round(wi.height * kW)), Image.LANCZOS)
    PC = (430, 1000)
    lz = Image.new("RGBA", (1080, 1080), (0, 0, 255, 255))
    ci = Image.fromarray(c)
    ci = ci.resize((round(ci.width * K), round(ci.height * K)), Image.LANCZOS)
    lz.alpha_composite(ci, (round(PC[0] - pivC[0] * K), round(PC[1] - pivC[1] * K)))
    PW = (PC[0] + (xW - xC) / mundo_px_video * K, PC[1] - (yW - yC) / mundo_px_video * K)
    lz.alpha_composite(wv, (round(PW[0] - wp[0] * wv.width), round(PW[1] - wv.height * (1 - wp[1]))))
    lz.convert("RGB").save(BASE / "claves/inicio-abrazo-DR-v01.png")
    (BASE / "claves/inicio-abrazo-DR-v01.json").write_text(json.dumps({"K": K, "pivote_cristian": PC, "pivote_wipi": PW,
        "mundo_por_px_video": mundo_px_video, "xC": xC, "yC": yC, "xW": xW, "yW": yW, "cuadro_cristian": cuadro}, indent=1))
    print("inicio del abrazo", PC, PW)


def quitar_azul(rgb: np.ndarray) -> np.ndarray:
    """Como quitar_verde pero con azul dominante (Wipi es verde: el abrazo va sobre azul). Kling oscurece el azul
    (14,37,207) y agrega una sombra azul oscura bajo los pies: las dos se van."""
    a = rgb.astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = b - np.maximum(r, g)
    alfa = np.clip(1 - (d - 18) / (48 - 18), 0, 1)
    alfa[alfa < 0.04] = 0
    b2 = np.minimum(b, np.maximum(r, g) + 4)
    return np.dstack([r, g, b2, alfa * 255]).clip(0, 255).astype(np.uint8)


def figuras(rgba: np.ndarray, minimo: float = 0.02) -> np.ndarray:
    """Se queda con las manchas grandes (Cristian y Wipi pueden estar separados), saca motas."""
    import cv2
    a = rgba[..., 3]
    n, et, st, _ = cv2.connectedComponentsWithStats((a > 20).astype(np.uint8))
    if n <= 2:
        return rgba
    areas = st[1:, cv2.CC_STAT_AREA]
    ok = [1 + i for i, v in enumerate(areas) if v >= minimo * areas.max()]
    m = cv2.dilate(np.isin(et, ok).astype(np.uint8), np.ones((5, 5), np.uint8))
    out = rgba.copy()
    out[..., 3] = (a * m).astype(np.uint8)
    return out


def abrazo(video: str = "abrazo-DR-kling-v02.mp4") -> None:
    """El abrazo lo dibuja Cristian: escala y pivote salen de la composición del cuadro inicial (inicio-abrazo-DR-v01.json):
    px del video 1440 → px de la composición 1080 → /K → px del video de cuclillas → ×S → px del sprite."""
    c = json.loads((BASE / "claves/inicio-abrazo-DR-v01.json").read_text())
    fr = leer(V / video)
    k = 1080 / fr[0].shape[1]
    esc = k / c["K"] * S
    piv = (c["pivote_cristian"][0] / k * esc, c["pivote_cristian"][1] / k * esc)
    F = [escalar(figuras(quitar_azul(f)), esc) for f in fr]
    # color: el de Cristian en cuclillas (cuadro 40 del video, ya corregido), medido sobre el primer cuadro
    ref = np.asarray(Image.open(SAL / "cris2_cuclillas_DR/cris2_cuclillas_DR_000.png").convert("RGBA"))
    F = bajar(igualar_color(F, ref, base=F[:1]), [SUBIDA_CUCLILLAS] * len(F))
    exportar("cris2_abrazo_DR", F, piv)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("que", choices=["agacharse", "cuclillas", "inicio-abrazo", "abrazo"])
    ap.add_argument("--cortes", help="cuclillas: fin_mira, ini_escucha, fin_escucha, ini_habla, fin_habla (cuadros)")
    a = ap.parse_args()
    if a.que == "abrazo":
        abrazo()
    elif a.que == "inicio-abrazo":
        inicio_abrazo()
    elif a.que == "agacharse":
        F = preparar("cristian-agacharse-DR-kling-v01.mp4")
        chequeo_cuadro0(F[0])
        dys = suavizar([hueco_suela(f, PIV[1]) for f in F])
        dys[-12:] = [SUBIDA_CUCLILLAS] * 12          # termina igual que arrancan las cuclillas
        print("bajada por cuadro", dys)
        exportar("cris2_agacharse_DR", bajar(color(F), dys), PIV)
    else:
        F = color(preparar("cristian-cuclillas-DR-kling-v01.mp4"))
        F = bajar(F, [SUBIDA_CUCLILLAS] * len(F))
        m, e0, e1, h0, h1 = (int(x) for x in a.cortes.split(","))
        exportar("cris2_cuclillas_mira_DR", F[:m + 1], PIV)
        escucha = F[e0:e1 + 1]
        exportar("cris2_cuclillas_DR", escucha + escucha[-2:0:-1], PIV)
        habla = F[h0:h1 + 1]
        exportar("cris2_cuclillas_habla_DR", habla + habla[-2:0:-1], PIV)   # ida y vuelta: el bucle no salta

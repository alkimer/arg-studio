#!/usr/bin/env python3
"""Sprites del reencuentro con Wipi dentro del juego (intro Mashup, 22/12/2026, pedido de Marco: «hacelo como animaste al
chofer: Cristian agachándose en cuclillas, hablando en cuclillas mirando a Wipi y abrazándola; Wipi hablando mirando a
Cristian y abrazándolo»). Videos MiniMax H3 768p de 5 s por ElevenLabs (flow dXMTbaLYUDcekUvL5lp4), en
arte/reencuentro-wipi-juego-v01/videos/.

Cristian (fondo verde), con el método de scripts/sprites_v2.py: verde → alfa, escala = la del idle DL (ALTO px de suela
a pelo en el primer cuadro del video de agacharse, que es la imagen quieta DL), color igualado al Idle DL de Unity, y la
cabeza +15 % de scripts/cabeza_grande.py con el cuello del idle DL (148 px), así no cambia de tamaño:
  · cris2_agacharse_DL        de parado DL a cuclillas (124 cuadros, 24 fps)
  · cris2_cuclillas_DL        en cuclillas escuchando: cuadros 0-36 del video de hablar, ida y vuelta
  · cris2_cuclillas_habla_DL  en cuclillas hablando: cuadros 36-102, con 3 de fundido al primero
Los tres comparten el mismo sistema de coordenadas (el video de hablar arranca en el último cuadro del de agacharse),
así que el pivote (centro del torso y suela del primer cuadro de agacharse) es el mismo punto del piso.

Wipi (fondo gris), con el método de scripts/sprites_wipi.py: modelo de fondo, alfa por distancia Lab, desmezcla;
escala = ALTO_PLANTA px de gorro a maceta; pivote en el centro del fondo de la maceta:
  · wipi_girada_idle          girada hacia Cristian, quieta: cuadros 0-30, ida y vuelta
  · wipi_girada_habla         girada hacia Cristian, hablando: cuadros 36-108, con 3 de fundido
Abrazo (fondo gris, los dos juntos): mismo recorte que Wipi; escala por la maceta, igual que Wipi, para que la maceta
quede exacta sobre la del juego. Pivote en el centro del fondo de la maceta: en Unity se pone encima de Wipi.
  · abrazo_wipi_cristian      124 cuadros

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/sprites_reencuentro_v01.py
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "scripts"))
import cv2  # noqa: E402
from sprites_video import escalar, quitar_verde  # noqa: E402
from sprites_v2 import ALTO, igualar_color, medidas  # noqa: E402
import sprites_wipi  # noqa: E402
from sprites_wipi import ALTO_PLANTA, modelo_fondo  # noqa: E402

_HSV = cv2.cvtColor


def _hsv_sin_gris(img, code):
    """El gris cálido de estos videos (s≈46) pasa el umbral s>40 de sprites_wipi.medir_maceta y toma todo el
    cuadro por maceta: para la medición, la saturación por debajo de 70 cuenta como 0."""
    h = _HSV(img, code)
    if code == cv2.COLOR_BGR2HSV:
        h = h.copy()
        h[..., 1][h[..., 1] < 70] = 0
    return h


def medir_maceta(cuadro):
    """Como sprites_wipi.medir_maceta, pero con umbral de filas relativo (en el abrazo la maceta mide ~150 px de ancho y
    no llega a las 200 que pide aquella) y sin el gris cálido (s < 70)."""
    h = _hsv_sin_gris(cuadro, cv2.COLOR_BGR2HSV)
    m = (h[..., 0] >= 3) & (h[..., 0] <= 22) & (h[..., 1] > 40) & (h[..., 2] > 50)
    m[: cuadro.shape[0] // 2] = False
    # la piel de Cristian también es naranja: queda la mancha naranja que llega más abajo (la maceta)
    n, et, st, _ = cv2.connectedComponentsWithStats(m.astype(np.uint8))
    grandes = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 2000]
    k = max(grandes, key=lambda i: st[i, cv2.CC_STAT_TOP] + st[i, cv2.CC_STAT_HEIGHT])
    m = et == k
    filas = m.sum(1)
    lim = 0.5 * filas.max()
    ys = np.where(filas > lim)[0]
    arriba, abajo = int(ys.min()), int(np.where(filas > 0.2 * filas.max())[0].max())
    def tramo(y):
        xs = np.where(m[y])[0]
        return (int(xs.min()), int(xs.max())) if len(xs) else (0, -1)
    alto = abajo - arriba
    med = [tramo(arriba + int(alto * f)) for f in (.15, .4, .7)]
    base = {y: tramo(y) for y in range(abajo - 30, abajo + 1)}
    return {"arriba": arriba, "abajo": abajo, "ancho": float(np.mean([b - a for a, b in med])),
            "centro": float(np.mean([(a + b) / 2 for a, b in med])), "base": base}


def recortar(cuadro, fondo, maceta):
    return sprites_wipi.recortar(cuadro, fondo, maceta)
from cabeza_grande import agrandar  # noqa: E402

V = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v01/videos"
SAL = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v01/sprites"
IDLE_DL = REPO / "output/personajes/npc_tocho/animaciones_v2/cris2_idle_DL_cab115/cris2_idle_DL_cab115_00.png"
CUELLO, CAB = 148, 1.15


def leer(f: Path) -> list[np.ndarray]:
    """Cuadros BGR."""
    w, h = (int(x) for x in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                                    "stream=width,height", "-of", "csv=p=0", str(f)]).decode().split(","))
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                           capture_output=True, check=True).stdout
    n = len(crudo) // (w * h * 3)
    return [np.frombuffer(crudo, np.uint8, w * h * 3, i * w * h * 3).reshape(h, w, 3) for i in range(n)]


def ida_vuelta(c: list) -> list:
    return c + c[-2:0:-1]


def fundir(c: list, n: int) -> list:
    u, p = c[-1].astype(np.float32), c[0].astype(np.float32)
    return c + [((1 - t) * u + t * p).round().astype(np.uint8) for t in (np.arange(1, n + 1) / (n + 1))]


def exportar(nombre: str, imgs: list[np.ndarray], piv: tuple[float, float], fps: int = 24) -> dict:
    """Recorte único, lados múltiplos de 4, pivote normalizado (origen abajo-izquierda, como Unity)."""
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
    info = {"frames": len(imgs), "tam": [W, H], "pivote": pivote, "fps": fps}
    (out / "info.json").write_text(json.dumps(info, indent=1))
    print(f"{nombre}: {len(imgs)} cuadros {W}x{H}, pivote {pivote}")
    return info


def cristian() -> dict:
    A = [quitar_verde(f[..., ::-1]) for f in leer(V / "cristian-agacharse-minimax-v01.mp4")]
    B = [quitar_verde(f[..., ::-1]) for f in leer(V / "cristian-habla-cuclillas-minimax-v01.mp4")]
    top, bot, _ = medidas(A[0])
    s = ALTO / (bot - top)
    A = [escalar(x, s) for x in A]
    B = [escalar(x, s) for x in B]
    _, suela, cx = medidas(A[0])
    ref = np.asarray(Image.open(IDLE_DL).convert("RGBA"))
    todo = igualar_color(A + B, ref, base=A[:1])
    A, B = todo[:len(A)], todo[len(A):]
    # cabeza +15 %: lienzo más alto arriba (pad), el piso no se mueve
    pad = int(np.ceil(CUELLO * (CAB - 1))) + 8
    pad += (-(A[0].shape[0] + pad)) % 4
    rampa = 0.03 * A[0].shape[0]

    def cab(x):
        a = x[..., 3] > 128
        t = int(np.where(a.any(1))[0].min())
        xs = np.where(a[t + CUELLO])[0]
        return agrandar(x, t + CUELLO, (xs.min() + xs.max()) / 2, CAB, rampa, pad)
    A, B = [cab(x) for x in A], [cab(x) for x in B]
    piv = (cx, suela + pad)
    r = {"escala": round(s, 4)}
    r["cris2_agacharse_DL"] = exportar("cris2_agacharse_DL", A, piv)
    r["cris2_cuclillas_DL"] = exportar("cris2_cuclillas_DL", ida_vuelta(B[0:37]), piv)
    r["cris2_cuclillas_habla_DL"] = exportar("cris2_cuclillas_habla_DL", fundir(B[36:103], 3), piv)
    return r


def con_maceta(video: str, nombre_cortes: dict[str, list[int] | None]) -> dict:
    F = leer(V / video)
    fondo = modelo_fondo(F)
    m = medir_maceta(F[0])
    alto = m["abajo"] - min(np.where((np.linalg.norm(cv2.cvtColor(F[0], cv2.COLOR_BGR2LAB).astype(np.float32)
                                                      - cv2.cvtColor(fondo, cv2.COLOR_BGR2LAB).astype(np.float32), axis=2) > 25).any(1))[0])
    return {"F": F, "fondo": fondo, "maceta": m, "alto": alto}


def wipi() -> dict:
    d = con_maceta("wipi-habla-minimax-v01.mp4", {})
    s = ALTO_PLANTA / d["alto"]
    m = d["maceta"]
    R = [escalar(recortar(f, d["fondo"], m), s) for f in d["F"]]
    piv = (m["centro"] * s, m["abajo"] * s)
    r = {"escala": round(s, 4), "ancho_maceta_sprite": round(m["ancho"] * s, 1)}
    r["wipi_girada_idle"] = exportar("wipi_girada_idle", ida_vuelta(R[0:31]), piv)
    r["wipi_girada_habla"] = exportar("wipi_girada_habla", fundir(R[36:109], 3), piv)
    return r


def abrazo(ancho_maceta: float) -> dict:
    d = con_maceta("abrazo-minimax-v01.mp4", {})
    m = d["maceta"]
    s = ancho_maceta / m["ancho"]          # la maceta del abrazo, al ancho de la de Wipi
    F, fondo = d["F"], d["fondo"]
    R = []
    for f in F:
        # dos figuras: recortar() se queda con la mancha más grande; acá con todo lo que se aparta del fondo
        dist = np.linalg.norm(cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32)
                              - cv2.cvtColor(fondo, cv2.COLOR_BGR2LAB).astype(np.float32), axis=2)
        a = np.clip((dist - 12) / 33, 0, 1)
        n, et, st, _ = cv2.connectedComponentsWithStats((a > .35).astype(np.uint8))
        keep = np.zeros(n, bool)
        keep[1:] = st[1:, cv2.CC_STAT_AREA] > 4000
        a *= cv2.GaussianBlur(cv2.dilate(keep[et].astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 1.5)
        n2, et2, st2, _ = cv2.connectedComponentsWithStats((a > .5).astype(np.uint8))
        lleno = np.isin(et2, [i for i in range(1, n2) if st2[i, cv2.CC_STAT_AREA] > 4000]).astype(np.uint8)
        nh, eh, sh, _ = cv2.connectedComponentsWithStats(1 - lleno, connectivity=4)
        lleno = (lleno.astype(bool) | np.isin(eh, [i for i in range(1, nh) if sh[i, cv2.CC_STAT_AREA] < 400])).astype(np.uint8)
        a = np.maximum(a, cv2.erode(lleno, np.ones((9, 9), np.uint8)).astype(np.float32))
        # la mandíbula de Cristian en sombra tiene casi el color del gris del fondo y quedaba transparente (se veía como
        # una barba): dentro de la figura cerrada (cierre de 31 px), lo saturado (piel, hojas) va opaco; el gris no
        cerr = cv2.morphologyEx((a > .5).astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31)))
        sat = cv2.cvtColor(f, cv2.COLOR_BGR2HSV)[..., 1].astype(np.float32)
        piel = cerr.astype(np.float32) * np.clip((sat - 60) / 25, 0, 1)
        a = np.maximum(a, cv2.GaussianBlur(piel, (0, 0), 1.0))
        a[int(m["abajo"]) + 2:] = 0
        A = a[..., None]
        c = np.clip((f.astype(np.float32) - (1 - A) * fondo.astype(np.float32)) / np.maximum(A, .05), 0, 255)
        c[a < .02] = 0
        R.append(escalar(np.dstack([c[..., ::-1].astype(np.uint8), (a * 255).astype(np.uint8)]), s))
    piv = (m["centro"] * s, m["abajo"] * s)
    return {"escala": round(s, 4), "abrazo_wipi_cristian": exportar("abrazo_wipi_cristian", R, piv)}


if __name__ == "__main__" and "--cabeza-abrazo" not in sys.argv:
    reg = SAL / "registro.json"
    info = json.loads(reg.read_text()) if reg.exists() and "--sin-cristian" in sys.argv else {"cristian": cristian()}
    info["wipi"] = wipi()
    info["abrazo"] = abrazo(info["wipi"]["ancho_maceta_sprite"])
    (SAL / "registro.json").write_text(json.dumps(info, indent=1, ensure_ascii=False))


def cabeza_abrazo(n_rampa: int = 40) -> None:
    """La cabeza de Cristian del video del abrazo no tiene el +15 % de los sprites del juego: al pasar de las cuclillas al
    abrazo se achicaría de golpe. En los primeros cuadros, cuando todavía están separados, se le agranda solo a él (columnas
    a la derecha del hueco entre los dos) y el +15 % baja a 0 de a poco mientras se inclina hacia Wipi
    (cuadros 0 a n_rampa). Agrega arriba las filas que hagan falta y corrige el pivote."""
    from cabeza_grande import cuello
    d = SAL / "abrazo_wipi_cristian"
    info = json.loads((d / "info.json").read_text())
    fs = sorted(d.glob("abrazo_wipi_cristian_[0-9]*.png"))
    imgs = [np.asarray(Image.open(f).convert("RGBA")) for f in fs]
    k = (json.loads((SAL / "registro.json").read_text())["cristian"]["escala"] / 1.5) / (
        json.loads((SAL / "registro.json").read_text())["abrazo"]["escala"] / (1448 / 1024))
    off = int(round(CUELLO / k))
    H, W = imgs[0].shape[:2]
    pad = int(np.ceil(off * (CAB - 1))) + 8
    pad += (-(H + pad)) % 4
    nuevos = []
    for i, im in enumerate(imgs):
        lz = np.zeros((H + pad, W, 4), np.uint8)
        lz[pad:] = im
        f = CAB - (CAB - 1) * min(i / n_rampa, 1)
        if f > 1.0005:
            a = im[..., 3] > 128
            col = a.any(0)
            # hueco entre Wipi (izquierda) y Cristian: la columna vacía más larga dentro de la figura
            xs = np.where(col)[0]
            vacias = [x for x in range(xs.min(), xs.max()) if not col[x]]
            corte = int(np.median(vacias)) if vacias else W // 2
            der = np.zeros_like(im)
            der[:, corte:] = im[:, corte:]
            top, cy, cx = cuello(der[..., 3])
            cy = top + off
            g = agrandar(der, cy, cx, f, 0.03 * H, pad)
            izq = lz.copy()
            izq[:, corte:] = 0
            al = g[..., 3:4].astype(np.float32) / 255
            mezcla = g.astype(np.float32) * al + izq.astype(np.float32) * (1 - al)
            mezcla[..., 3] = np.maximum(g[..., 3], izq[..., 3])
            lz = mezcla.round().astype(np.uint8)
        nuevos.append(lz)
    for f, n in zip(fs, nuevos):
        Image.fromarray(n).save(f, optimize=True)
    px, py = info["pivote"]
    info["pivote"] = [px, round(py * H / (H + pad), 5)]
    info["tam"] = [W, H + pad]
    info["cabeza_rampa"] = {"cuadros": n_rampa, "cuello_px": off, "pad_arriba": pad}
    (d / "info.json").write_text(json.dumps(info, indent=1))
    print("abrazo: cabeza +15 % → 0 en", n_rampa, "cuadros; pad", pad, "pivote", info["pivote"])


if __name__ == "__main__":
    cabeza_abrazo()   # siempre al final: el abrazo recién cortado (o, con --cabeza-abrazo, el que ya estaba)

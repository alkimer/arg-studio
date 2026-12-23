#!/usr/bin/env python3
"""Lipsync de una frase con los cuadros de habla de un personaje del juego (23/12/2026).

Marco sobre reencuentro-casa-v01: «cuando habla con el padre ni Cristian ni el padre mueven la boca». En la cutscene las
animaciones de hablar genéricas de AC se quedaban en su primer cuadro. Esto arma, como con Wipi, la secuencia exacta de
cuadros para la frase: mide cuánto abre la boca cada cuadro y con Viterbi elige un recorrido que siga el volumen de la voz,
avanzando casi siempre de a un cuadro para no romper el movimiento de la cabeza. No funde cuadros.

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/lipsync_personaje_v01.py cristian <voz.wav> <salida.json> [--previa x.mp4]
    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/lipsync_personaje_v01.py papa <voz.wav> <salida.json> [--previa x.mp4]

Personajes:
  cristian  cris2_talk_DL_a_cab115 (58 cuadros, 12 fps). Boca: píxeles oscuros en (90,140)-(160,195).
  papa      papa_hablar_full_00..60 (hojas papa_hablar_full_a/b, recortadas según el .meta, 12 fps). La cabeza se corre
            entre cuadros: se alinea cada cuadro al 00 con ECC (sin la boca) y se cuentan los píxeles oscuros de la boca.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lipsync_wipi_v02 import viterbi  # noqa: E402

UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026"
SALTO, QUIETO, VUELTA = 0.35, 0.14, 0.2


def cuadros_cristian():
    d = UNITY / "Characters/Tocho/Sprites/Animaciones_v2/cris2_talk_DL_a_cab115"
    fs = sorted(d.glob("cris2_talk_DL_a_cab115_[0-9]*.png"))
    return [f.stem for f in fs], [np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) for f in fs]


def cuadros_papa():
    d = UNITY / "Characters/Papa/Sprites"
    rec = {}
    for hoja in ("papa_hablar_full_a", "papa_hablar_full_b"):
        im = Image.open(d / f"{hoja}.png").convert("RGBA")
        H = im.size[1]
        meta = (d / f"{hoja}.png.meta").read_text()
        for n, x, y, w, h in re.findall(r"name: (papa_hablar_full_\d+)\s*\n\s*rect:\s*\n\s*serializedVersion: 2\s*\n\s*"
                                        r"x: ([\d.]+)\s*\n\s*y: ([\d.]+)\s*\n\s*width: ([\d.]+)\s*\n\s*height: ([\d.]+)", meta):
            x, y, w, h = map(float, (x, y, w, h))
            rec[n] = np.asarray(im.crop((int(x), int(H - y - h), int(x + w), int(H - y)))).astype(np.float32)
    nombres = sorted(rec, key=lambda s: int(s.rsplit("_", 1)[1]))
    return nombres, [rec[n] for n in nombres]


def gris(im):
    a = im[..., 3:4] / 255
    return (im[..., :3] * a + 128 * (1 - a)).mean(2).astype(np.float32)


def apertura_cristian(ims):
    out = []
    for im in ims:
        r = im[140:195, 90:160]
        out.append(float(((r[..., 3] > 128) & (r[..., :3].mean(2) < 55)).sum()))
    return np.array(out)


def apertura_papa(ims):
    FX0, FY0, FX1, FY1 = 190, 20, 300, 140
    ref = gris(ims[0])
    out = []
    for im in ims:
        g, al = gris(im), im[..., 3]
        T, S = ref[FY0:FY1, FX0:FX1], g[FY0:FY1, FX0:FX1]
        mask = np.ones_like(T, np.uint8)
        mask[74 - FY0:100 - FY0, 222 - FX0:262 - FX0] = 0
        w = np.eye(2, 3, dtype=np.float32)
        _, w = cv2.findTransformECC(T, S, w, cv2.MOTION_EUCLIDEAN,
                                    (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-5), mask, 5)
        A = np.vstack([w, [0, 0, 1]])
        D = np.array([[1, 0, FX0], [0, 1, FY0], [0, 0, 1]], np.float32)
        M = (D @ A @ np.linalg.inv(D))[:2]
        sz = (g.shape[1], g.shape[0])
        ga = cv2.warpAffine(g, M, sz, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderValue=128)
        aa = cv2.warpAffine(al, M, sz, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderValue=0)
        r, ra = ga[84:98, 225:258], aa[84:98, 225:258]
        out.append(float(((r < 40) & (ra > 200)).sum()))
    return np.array(out)


PERSONAJES = {"cristian": (cuadros_cristian, apertura_cristian, 12),
              "papa": (cuadros_papa, apertura_papa, 12)}


def voz(wav, n, fps):
    import wave
    with wave.open(str(wav)) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    x = x.reshape(-1, ch).mean(1) / 32768
    hop = sr // fps
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(x) else 0 for i in range(n)])
    v = np.clip((20 * np.log10(rms + 1e-6) + 30) / 18, 0, 1)
    return v   # a 12 fps un cuadro dura 83 ms: no se adelanta la boca


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("personaje", choices=PERSONAJES)
    ap.add_argument("wav", type=Path)
    ap.add_argument("salida", type=Path)
    ap.add_argument("--previa", type=Path)
    a = ap.parse_args()
    f_cuadros, f_apertura, fps = PERSONAJES[a.personaje]
    nombres, ims = f_cuadros()
    ab = f_apertura(ims)
    lo, hi = np.percentile(ab, 10), np.percentile(ab, 95)
    ab_n = np.clip((ab - lo) / (hi - lo), 0, 1)
    P = np.array([cv2.resize(gris(im), (32, 64), interpolation=cv2.INTER_AREA).ravel() for im in ims])
    K = len(P)
    D = np.abs(P[:, None, :] - P[None, :, :]).mean(2)
    D = D / np.percentile([D[k, (k + 1) % K] for k in range(K)], 90)
    D = np.maximum(D - 1, 0) ** 1.5
    Tr = SALTO + D * 3.0
    for k in range(K):
        Tr[k, (k + 1) % K] = 0.0
        Tr[k, k] = QUIETO
        Tr[k, (k - 1) % K] = VUELTA + D[k, (k - 1) % K]
    import wave
    with wave.open(str(a.wav)) as w:
        dur = w.getnframes() / w.getframerate()
    n = int(np.ceil(dur * fps))
    obj = voz(a.wav, n, fps)
    # empezar y terminar en un cuadro de boca cerrada y cerca del cuadro 0 (el que se parece al idle)
    d_ext = D[:, 0] + 2.0 * ab_n
    s = viterbi(obj, ab_n, Tr, d_ext, d_ext)
    corr = np.corrcoef(obj, ab_n[s])[0, 1]
    json.dump({"personaje": a.personaje, "voz": a.wav.name, "fps": fps, "duracion": round(dur, 3), "cuadros": s,
               "sprites": [nombres[k] for k in s], "apertura": [round(float(ab_n[k]), 2) for k in s],
               "objetivo": [round(float(v), 2) for v in obj], "correlacion": round(float(corr), 3)},
              open(a.salida, "w"), indent=1)
    saltos = [(t, s[t - 1], s[t]) for t in range(1, n) if s[t] not in (s[t - 1], (s[t - 1] + 1) % K, (s[t - 1] - 1) % K)]
    print(f"{a.personaje}: {n} cuadros a {fps} fps, correlación boca-voz {corr:.2f}, saltos {saltos}")
    print("secuencia", s)
    print("voz     ", [round(float(v), 1) for v in obj])
    print("apertura", [round(float(ab_n[k]), 1) for k in s])
    if a.previa:
        with tempfile.TemporaryDirectory() as td:
            for t, k in enumerate(s):
                g = ims[k]
                al = g[..., 3:4] / 255
                Image.fromarray((g[..., :3] * al + 128 * (1 - al)).astype(np.uint8)).save(f"{td}/{t:04d}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(fps), "-i", f"{td}/%04d.png", "-i", str(a.wav),
                            "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2,fps=24", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-shortest", str(a.previa)], check=True)


if __name__ == "__main__":
    main()

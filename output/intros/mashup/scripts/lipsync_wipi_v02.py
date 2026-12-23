#!/usr/bin/env python3
"""Lipsync de Wipi para una línea del reencuentro v02 (23/12/2026).

El bucle de habla de Wipi (wipi_girada_izq_habla, 76 cuadros) abre y cierra la boca a su ritmo, no al de la voz. Para una
línea concreta se arma un clip propio: en cada cuadro de 24 fps se elige el cuadro del bucle cuya boca está tan abierta
como fuerte suena la voz en ese momento, sin saltos de pose (cabeza y brazos se mueven mucho en el bucle).

· Apertura de la boca por cuadro: píxeles de dientes o de interior rojo oscuro, en la mancha rodeada de piel oliva más
  grande de la cara (el gorro queda afuera por tamaño; el porro y la mano, porque no los rodea piel).
· Voz: RMS en ventanas de 1/24 s, adelantada 1 cuadro (la boca se abre antes que el sonido), comprimida y llevada a los
  percentiles de apertura de los cuadros.
· Elección: Viterbi. Costo = (apertura − objetivo)² + λ·distancia de pose entre cuadros vecinos; el primer y el último
  cuadro se acercan a la pose del idle (para el empalme con WipiGiradaIzqIdle, que arranca en su cuadro 0).

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/lipsync_wipi_v02.py <voz.wav> <salida.json> [--previa previa.mp4]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[4]
SP = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"
HABLA, IDLE = "wipi_girada_izq_habla", "wipi_girada_izq_idle"
FPS = 24
SALTO, QUIETO, VUELTA = 0.35, 0.14, 0.2   # costos de transición (en unidades de error de boca²)


def cuadros(nombre):
    fs = sorted((SP / nombre).glob(f"{nombre}_[0-9]*.png"))
    return [np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) for f in fs]


def sobre_gris(im):
    a = im[..., 3:4] / 255
    return im[..., :3] * a + 128 * (1 - a)


def boca(im):
    """Píxeles de boca abierta (dientes o interior rojo oscuro) del componente rodeado de piel más grande de la cara."""
    rgb = im[..., :3]
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    al = im[..., 3] > 128
    L = rgb.mean(2)
    sat = (rgb.max(2) - rgb.min(2)) / np.maximum(rgb.max(2), 1)
    piel = al & (R >= G - 3) & (G > B + 25) & (L > 50) & (L < 175)       # Wipi es oliva; las hojas son más verdes
    cand = al & (((L > 165) & (sat < 0.3)) | ((R > 2 * G) & (L < 90) & (R > 20)))
    cand[175:] = False
    c8 = cv2.dilate(cand.astype(np.uint8), np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(c8)
    mejor = 0
    for j in range(1, n):
        if st[j, 4] < 10 or st[j, 4] > 1500:            # el gorro queda afuera por tamaño
            continue
        m = (lab == j).astype(np.uint8)
        anillo = (cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0) & (m == 0)
        if (piel & anillo).sum() / max(anillo.sum(), 1) < 0.6:   # el porro y la mano no están rodeados de piel
            continue
        mejor = max(mejor, int(((lab == j) & cand).sum()))
    return mejor


def apertura(ims):
    return np.array([float(boca(im)) for im in ims]), None


def pose(ims):
    """Vector chico de cada cuadro sin la boca: para medir saltos de pose."""
    vs = []
    for im in ims:
        g = cv2.cvtColor(sobre_gris(im).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        vs.append(cv2.resize(g, (31, 48), interpolation=cv2.INTER_AREA).ravel())
    return np.array(vs)


def voz(wav: Path, n: int) -> np.ndarray:
    with wave.open(str(wav)) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    x = x.reshape(-1, ch).mean(1) / 32768
    hop = sr // FPS
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(x) else 0 for i in range(n)])
    db = 20 * np.log10(rms + 1e-6)
    v = np.clip((db + 30) / 18, 0, 1)                 # −30 dB = cerrada, −12 dB = abierta del todo (marca las sílabas)
    v = np.concatenate([v[1:], [0]])                   # la boca se adelanta un cuadro
    return v


def viterbi(obj, ab_n, D, d_ini, d_fin, lam=1.0):
    T, K = len(obj), len(ab_n)
    un = (ab_n[None, :] - obj[:, None]) ** 2
    un[0] += 0.5 * d_ini
    un[-1] += 0.5 * d_fin
    c = un[0].copy()
    back = np.zeros((T, K), int)
    for t in range(1, T):
        tot = c[:, None] + lam * D
        back[t] = tot.argmin(0)
        c = tot.min(0) + un[t]
    s = [int(c.argmin())]
    for t in range(T - 1, 0, -1):
        s.append(int(back[t][s[-1]]))
    return s[::-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav", type=Path)
    ap.add_argument("salida", type=Path)
    ap.add_argument("--previa", type=Path)
    a = ap.parse_args()
    habla, idle = cuadros(HABLA), cuadros(IDLE)
    ab, pos = apertura(habla)
    ab_i, _ = apertura(idle)
    lo, hi = np.percentile(ab_i, 50), np.percentile(ab, 95)
    ab_n = np.clip((ab - lo) / (hi - lo), 0, 1)
    P, Pi = pose(habla), pose(idle)
    D = np.abs(P[:, None, :] - P[None, :, :]).mean(2)
    D = D / np.percentile([D[k, (k + 1) % len(P)] for k in range(len(P))], 90)   # 1 = un paso normal del bucle
    D = np.maximum(D - 1, 0) ** 1.5
    # transición: avanzar un cuadro no cuesta; quedarse o volver uno, poco; cualquier otro salto paga un fijo más la
    # diferencia de pose (así el bucle se reproduce casi siempre hacia adelante y solo salta cuando la boca lo pide)
    K = len(P)
    Tr = SALTO + D * 3.0
    for k in range(K):
        Tr[k, (k + 1) % K] = 0.0
        Tr[k, k] = QUIETO
        Tr[k, (k - 1) % K] = VUELTA + D[k, (k - 1) % K]
    D = Tr
    d_idle = np.abs(P[:, None, :] - Pi[None, :, :]).mean(2)
    d_idle = d_idle / np.median(d_idle)
    with wave.open(str(a.wav)) as w:
        dur = w.getnframes() / w.getframerate()
    n = int(np.ceil(dur * FPS))
    obj = voz(a.wav, n)
    s = viterbi(obj, ab_n, D, d_idle.min(1), d_idle[:, 0])
    json.dump({"voz": a.wav.name, "fps": FPS, "duracion": round(dur, 3), "cuadros": s,
               "apertura": [round(float(ab_n[k]), 2) for k in s], "objetivo": [round(float(v), 2) for v in obj]},
              open(a.salida, "w"), indent=1)
    corr = np.corrcoef(obj, ab_n[s])[0, 1]
    saltos = [(t, s[t - 1], s[t]) for t in range(1, n) if s[t] not in (s[t - 1], (s[t - 1] + 1) % len(P), (s[t - 1] - 1) % len(P))]
    print(f"{n} cuadros, correlación boca-voz {corr:.2f}, saltos (cuadro, de, a) {saltos}")
    print("secuencia", s)
    if a.previa:
        with tempfile.TemporaryDirectory() as td:
            for t, k in enumerate(s):
                Image.fromarray(sobre_gris(habla[k]).astype(np.uint8)).save(f"{td}/{t:04d}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{td}/%04d.png", "-i", str(a.wav),
                            "-vf", "scale=496:768", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                            str(a.previa)], check=True)


if __name__ == "__main__":
    main()

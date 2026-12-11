"""Assets de la luz roja de la plataforma de la morgue (2026-12-11).

- caja-luz-roja.png: copia de caja-luz-verde.png con el LED y su brillo pasados de verde a rojo.
- detector_error_rojo.wav: el clic del detector (mismo arranque que detector_carga_verde.wav)
  y dos zumbidos graves descendentes, "bzz-bzzz", sincronizados con el titileo de la ActionList
  "Luz roja: error" (encendida 0,00-0,25 s y 0,35-0,65 s).

Uso: python3 scripts/morgue_luz_roja_assets.py [ruta del proyecto Unity]
"""
import colorsys
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image

UNITY = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "UnityProjects/ARG2026")
VIS = UNITY / "Assets/ARG2026/Scenes/Visuals/Morgue"
SFX = UNITY / "Assets/ARG2026/Audio/SFX"


def sprite_rojo():
    im = np.asarray(Image.open(VIS / "caja-luz-verde.png").convert("RGB")).astype(float) / 255
    h, s, v = np.vectorize(colorsys.rgb_to_hsv)(im[..., 0], im[..., 1], im[..., 2])
    # El LED y su halo: tono verde (90°-160°). La caja es oliva (~60°) y no se toca.
    deg = h * 360
    peso = np.clip((deg - 75) / 20, 0, 1) * np.clip((175 - deg) / 20, 0, 1)
    peso *= np.clip((s - 0.25) / 0.25, 0, 1)
    # Solo el LED y su halo: los bordes verdosos de la caja quedan como están.
    hgt, wid = h.shape
    yy, xx = np.mgrid[0:hgt, 0:wid]
    cy, cx = 715, 630  # centro del LED en el PNG (px desde arriba-izquierda)
    dist = np.hypot(yy - cy, xx - cx)
    peso *= np.clip((330 - dist) / 110, 0, 1)
    # Tono fijo en rojo (un corrimiento dejaba rosado el verde amarillento) y mezcla en RGB por
    # el peso, para que el halo no pase por tonos intermedios (azul, violeta).
    r, g, b = np.vectorize(colorsys.hsv_to_rgb)(np.zeros_like(h), s, v)
    rojo = np.stack([r, g, b], -1)
    out = im * (1 - peso[..., None]) + rojo * peso[..., None]
    out = (out * 255).round().clip(0, 255).astype(np.uint8)
    assert hgt % 4 == 0 and wid % 4 == 0, "lados múltiplos de 4"
    Image.fromarray(out).save(VIS / "caja-luz-roja.png")


def leer(p):
    with wave.open(str(p)) as w:
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)


def sonido_error():
    sr, ok = leer(SFX / "detector_carga_verde.wav")
    clic = ok[: int(0.06 * sr)]
    t_total = 0.85
    a = np.zeros(int(t_total * sr))
    a[: len(clic)] += clic

    def zumbido(t0, dur, f0, f1):
        n = int(dur * sr)
        t = np.arange(n) / sr
        f = np.linspace(f0, f1, n)
        fase = 2 * np.pi * np.cumsum(f) / sr
        onda = np.sign(np.sin(fase)) * 0.55 + np.sin(3 * fase) * 0.25 + np.sin(fase) * 0.2
        onda *= 1 + 0.35 * np.sin(2 * np.pi * 32 * t)  # aspereza de zumbador
        env = np.minimum(1, t / 0.008) * np.minimum(1, (dur - t) / 0.03)
        i0 = int(t0 * sr)
        a[i0 : i0 + n] += onda * env * 9000

    zumbido(0.07, 0.18, 210, 200)
    zumbido(0.35, 0.30, 175, 150)
    a = np.clip(a, -32767, 32767).astype(np.int16)
    with wave.open(str(SFX / "detector_error_rojo.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(a.tobytes())


if __name__ == "__main__":
    sprite_rojo()
    sonido_error()
    print("ok")

#!/usr/bin/env python3
"""Sonido del rayo que hackea un parlante: chispazo eléctrico que se apaga en medio segundo.

Es un efecto provisorio sintetizado, hasta que haya uno grabado o de banco.

Sale en Assets/ARG2026/Audio/SFX/rayo_hackeo.wav (44.1 kHz, mono, 16 bits).

    python3 scripts/sfx_rayo_hackeo.py
"""
from __future__ import annotations

import math
import random
import struct
import wave
from pathlib import Path

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/rayo_hackeo.wav"
SR = 44100
DUR = 0.55

random.seed(27)
muestras = []
ruido = 0.0
for i in range(int(SR * DUR)):
    t = i / SR
    env = math.exp(-t * 7.0)
    # chisporroteo: ráfagas de ruido cortadas al azar
    if i % 180 == 0:
        abierto = random.random() < 0.45 + 0.5 * env
    ruido = 0.55 * ruido + 0.45 * random.uniform(-1, 1)
    zumbido = math.sin(2 * math.pi * (120 + 700 * env) * t)
    muestras.append((0.75 * ruido * (1 if abierto else 0.08) + 0.3 * zumbido) * env)

pico = max(abs(m) for m in muestras)
SALIDA.parent.mkdir(parents=True, exist_ok=True)
with wave.open(str(SALIDA), "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(m / pico * 0.8 * 32767)) for m in muestras))
print(SALIDA)

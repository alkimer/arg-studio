#!/usr/bin/env python3
"""Sonido del botón HABLAR del intercomunicador: el clic del botón y el zumbido de línea abierta, con un poco de estática.

Es un efecto provisorio sintetizado, hasta que haya uno grabado o de banco.

Sale en Assets/ARG2026/Audio/SFX/intercomunicador_hablar.wav (44.1 kHz, mono, 16 bits).

    python3 scripts/sfx_intercomunicador.py
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/intercomunicador_hablar.wav"
SR = 44100
rng = np.random.default_rng(27)


def main() -> None:
    dur = 0.9
    t = np.arange(int(SR * dur)) / SR
    clic = rng.normal(0, 1, len(t)) * np.exp(-t * 500) * 0.7
    # zumbido de línea: 100 Hz con armónicos, como un parlante chico de chapa
    zumbido = sum(a * np.sin(2 * np.pi * 100 * m * t) for m, a in ((1, 0.5), (3, 0.35), (5, 0.25), (7, 0.15)))
    estatica = np.convolve(rng.normal(0, 1, len(t)), np.ones(4) / 4, "same") * 0.12
    env = np.clip((t - 0.05) / 0.04, 0, 1) * np.clip((dur - t) / 0.15, 0, 1)
    total = clic + (zumbido + estatica) * env * 0.6
    total *= 0.85 / np.max(np.abs(total))
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(SALIDA), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((total * 32767).astype(np.int16).tobytes())
    print(SALIDA)


if __name__ == "__main__":
    main()

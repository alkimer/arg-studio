#!/usr/bin/env python3
"""Sonido de "pisa la plataforma": la chapa del piso cede un poco bajo el pie y golpea contra su marco.

Un golpe sordo y grave (el peso sobre la chapa), el clonc metálico de la tapa que asienta y un traqueteo chico
del marco. Es un efecto provisorio sintetizado, hasta que haya uno grabado o de banco.

Sale en Assets/ARG2026/Audio/SFX/pisar_plataforma.wav (44.1 kHz, mono, 16 bits).

    python3 scripts/sfx_pisar_plataforma.py
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/pisar_plataforma.wav"
SR = 44100
rng = np.random.default_rng(27)


def golpe_sordo(dur: float = 0.4) -> np.ndarray:
    """El peso sobre la chapa: un bombo grave que baja de tono y un poco de ruido apagado."""
    t = np.arange(int(SR * dur)) / SR
    freq = 70 + 60 * np.exp(-t * 25)
    grave = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t * 14)
    ruido = np.convolve(rng.normal(0, 1, len(t)), np.ones(40) / 40, "same") * np.exp(-t * 60)
    return grave + ruido * 1.5


def clonc(dur: float = 0.6, brillo: float = 1.0) -> np.ndarray:
    """La tapa asentando en el marco: resonancias inarmónicas de chapa gruesa, más graves que una puerta."""
    t = np.arange(int(SR * dur)) / SR
    golpe = rng.normal(0, 1, len(t)) * np.exp(-t * 220)
    chapa = sum(a * np.sin(2 * np.pi * f * brillo * t + rng.random() * 6) * np.exp(-t * d)
                for f, a, d in ((180, 0.6, 9), (465, 0.45, 13), (1020, 0.3, 20), (1890, 0.18, 32), (2950, 0.1, 45)))
    return golpe * 0.4 + chapa


def traqueteo(dur: float = 0.15) -> np.ndarray:
    """El marco flojo: dos clics chiquitos después del golpe."""
    total = np.zeros(int(SR * dur))
    for en in sorted(rng.random(2) * dur * 0.7):
        c = clonc(0.06, 2.2) * 0.2
        i = int(SR * en)
        total[i:i + len(c)] += c[: len(total) - i]
    return total


def main() -> None:
    total = np.zeros(int(SR * 0.9))

    def poner(x: np.ndarray, en: float, vol: float) -> None:
        i = int(SR * en)
        total[i:i + len(x)] += x[: len(total) - i] * vol

    poner(golpe_sordo(), 0.0, 1.0)
    poner(clonc(), 0.02, 0.8)
    poner(traqueteo(), 0.09, 0.9)
    total *= 0.9 / np.max(np.abs(total))
    total[-int(SR * 0.05):] *= np.linspace(1, 0, int(SR * 0.05))
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(SALIDA), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((total * 32767).astype(np.int16).tobytes())
    print(SALIDA)


if __name__ == "__main__":
    main()

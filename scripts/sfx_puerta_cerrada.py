#!/usr/bin/env python3
"""Sonido de "intenta abrir una puerta con llave": tres tirones del picaporte que topan contra el pestillo.

Cada tirón es un clac metálico (golpe corto con resonancias de chapa) seguido de un traqueteo chico del pestillo.
Es un efecto provisorio sintetizado, hasta que haya uno grabado o de banco.

Sale en Assets/ARG2026/Audio/SFX/puerta_cerrada.wav (44.1 kHz, mono, 16 bits).

    python3 scripts/sfx_puerta_cerrada.py
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/puerta_cerrada.wav"
SR = 44100
rng = np.random.default_rng(27)


def clac(dur: float = 0.35, brillo: float = 1.0) -> np.ndarray:
    """Golpe metálico: un chasquido de ruido y unas resonancias inarmónicas de chapa que se apagan rápido."""
    t = np.arange(int(SR * dur)) / SR
    golpe = rng.normal(0, 1, len(t)) * np.exp(-t * 180)
    chapa = sum(a * np.sin(2 * np.pi * f * brillo * t + rng.random() * 6) * np.exp(-t * d)
                for f, a, d in ((410, 0.5, 22), (1130, 0.35, 30), (2380, 0.25, 45), (3710, 0.15, 60)))
    grave = 0.6 * np.sin(2 * np.pi * 95 * t) * np.exp(-t * 30)       # la hoja de la puerta que se mueve
    return golpe * 0.6 + chapa + grave


def traqueteo(dur: float = 0.12) -> np.ndarray:
    """Pestillo flojo: dos o tres clics chiquitos muy seguidos."""
    total = np.zeros(int(SR * dur))
    for en in sorted(rng.random(3) * dur * 0.8):
        c = clac(0.05, 1.8) * 0.25
        i = int(SR * en)
        total[i:i + len(c)] += c[: len(total) - i]
    return total


def main() -> None:
    total = np.zeros(int(SR * 1.3))

    def poner(x: np.ndarray, en: float, vol: float) -> None:
        i = int(SR * en)
        total[i:i + len(x)] += x[: len(total) - i] * vol

    for en, vol in ((0.0, 1.0), (0.38, 0.85), (0.72, 0.95)):
        poner(clac(brillo=1 + rng.normal(0, 0.03)), en, vol)
        poner(traqueteo(), en + 0.05, vol)
    total *= 0.9 / np.max(np.abs(total))
    total[-int(SR * 0.05):] *= np.linspace(1, 0, int(SR * 0.05))
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(SALIDA), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((total * 32767).astype(np.int16).tobytes())
    print(SALIDA)


if __name__ == "__main__":
    main()

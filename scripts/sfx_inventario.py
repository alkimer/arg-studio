#!/usr/bin/env python3
"""Sonido de "fue al inventario": un roce corto de bolsillo y dos notas de campanita que suben.

Es un efecto provisorio sintetizado, para tener algo que suene hasta que haya uno grabado o de banco.

Sale en Assets/ARG2026/Audio/SFX/item_al_inventario.wav (44.1 kHz, mono, 16 bits).

    python3 scripts/sfx_inventario.py
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/item_al_inventario.wav"
SR = 44100
rng = np.random.default_rng(27)


def roce(dur: float) -> np.ndarray:
    """Ruido filtrado con envolvente rápida: tela o cuero rozando."""
    n = int(SR * dur)
    r = rng.normal(0, 1, n)
    k = np.ones(18) / 18                       # pasabajos simple
    r = np.convolve(r, k, "same") - np.convolve(r, np.ones(300) / 300, "same")
    t = np.linspace(0, 1, n)
    return r * np.sin(np.pi * t) ** 2 * 0.5


def campana(freq: float, dur: float) -> np.ndarray:
    t = np.arange(int(SR * dur)) / SR
    tono = sum(a * np.sin(2 * np.pi * freq * m * t) for m, a in ((1, 1.0), (2.01, 0.35), (3.02, 0.12)))
    ataque = np.clip(t / 0.004, 0, 1)
    return tono * ataque * np.exp(-t * 6.5)


def main() -> None:
    total = np.zeros(int(SR * 1.0))
    def poner(x: np.ndarray, en: float, vol: float) -> None:
        i = int(SR * en)
        total[i:i + len(x)] += x[: len(total) - i] * vol
    poner(roce(0.16), 0.0, 0.5)
    poner(campana(659.3, 0.9), 0.10, 0.35)    # mi
    poner(campana(987.8, 0.85), 0.20, 0.35)   # si
    total *= 0.9 / np.max(np.abs(total))
    total[-int(SR * 0.05):] *= np.linspace(1, 0, int(SR * 0.05))
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(SALIDA), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((total * 32767).astype(np.int16).tobytes())
    print(SALIDA)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sonido del detector de carga de la morgue cuando se pone en verde: el clac de un relé y dos pitidos que suben.

Es un efecto provisorio sintetizado, hasta que haya uno grabado o de banco.

Sale en Assets/ARG2026/Audio/SFX/detector_carga_verde.wav (44.1 kHz, mono, 16 bits).

    python3 scripts/sfx_detector_carga.py
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/detector_carga_verde.wav"
SR = 44100
rng = np.random.default_rng(27)


def rele(dur: float = 0.12) -> np.ndarray:
    """Clac seco de un relé: un chasquido de ruido y una resonancia corta de plástico."""
    t = np.arange(int(SR * dur)) / SR
    return rng.normal(0, 1, len(t)) * np.exp(-t * 400) * 0.8 + np.sin(2 * np.pi * 1450 * t) * np.exp(-t * 90) * 0.4


def pitido(freq: float, dur: float) -> np.ndarray:
    """Pitido de zumbador: cuadrada suavizada, con ataque y caída cortos."""
    t = np.arange(int(SR * dur)) / SR
    onda = np.tanh(3 * np.sin(2 * np.pi * freq * t))
    env = np.clip(t / 0.005, 0, 1) * np.clip((dur - t) / 0.02, 0, 1)
    return onda * env


def main() -> None:
    total = np.zeros(int(SR * 0.85))

    def poner(x: np.ndarray, en: float, vol: float) -> None:
        i = int(SR * en)
        total[i:i + len(x)] += x[: len(total) - i] * vol

    poner(rele(), 0.0, 1.0)
    poner(pitido(1320, 0.12), 0.16, 0.30)
    poner(pitido(1760, 0.30), 0.32, 0.30)
    total *= 0.9 / np.max(np.abs(total))
    total[-int(SR * 0.03):] *= np.linspace(1, 0, int(SR * 0.03))
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(SALIDA), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((total * 32767).astype(np.int16).tobytes())
    print(SALIDA)


if __name__ == "__main__":
    main()

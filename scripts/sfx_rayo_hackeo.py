#!/usr/bin/env python3
"""Sonido del rayo que hackea un parlante: guitarra rockera distorsionada que trepa hasta una nota aguda (2026-12-15).

Base: tomas de ElevenLabs (eleven_text_to_sound_v3) en output/sonidos/rayo_hackeo/tomas/; prompts en tomas/prompts.json.
Descartado por el autor: la versión con cuerda sintetizada por fórmula (poca guitarra), y antes el puro ruido eléctrico.

El rayo se ve 1,2 s (ParlanteHackeable.cs). El solo se recorta para que la nota larga caiga cuando el rayo llega al
parlante; después queda una cola corta. El chispazo eléctrico va apenas, de condimento.

    python3 scripts/sfx_rayo_hackeo.py               # arma las mezclas en output/sonidos/rayo_hackeo/
    python3 scripts/sfx_rayo_hackeo.py <mezcla>      # además instala esa en Unity
"""
from __future__ import annotations

import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
CARPETA = REPO / "output/sonidos/rayo_hackeo"
SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/rayo_hackeo.wav"
SR = 44100
RAYO, LLEGADA, DUR = 1.2, 1.05, 1.95
N = int(SR * DUR)
T = np.arange(N) / SR
NIVEL = 0.17                     # RMS mientras se ve el rayo
#            (toma, segundo donde arranca, nivel, semitonos) …                                chispa
# tonos medidos: acorde_1 en mi; solo_2 y solo_4 en mi menor; grito_1 clava un mi5 (los otros acordes no están en mi)
MEZCLAS = {
    "solo_y_acorde": ([("solo_2", 0.90, 1.0, 0), ("acorde_1", 0.0, 0.70, 0)], 0.10),
    "solo": ([("solo_4", 0.85, 1.0, 0)], 0.10),
    "acorde": ([("acorde_1", 0.0, 1.0, 0), ("grito_1", 0.40, 0.55, 0)], 0.10),
}


def leer(toma: str) -> np.ndarray:
    crudo = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(CARPETA / f"tomas/{toma}.mp3"),
                                     "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(crudo, np.float32).astype(float)


def capa(toma: str, desde: float, nivel: float, semitonos: float) -> np.ndarray:
    x = leer(toma)
    pos = desde * SR + np.arange(N) * 2 ** (semitonos / 12)
    y = np.interp(pos, np.arange(len(x)), x, right=0)
    return nivel * y / np.sqrt((y[:int(RAYO * SR)] ** 2).mean())


def chispa() -> np.ndarray:
    """Chasquido al salir y al llegar, y un chisporroteo fino en el medio."""
    rng = np.random.default_rng(27)
    f = np.fft.rfftfreq(N, 1 / SR)
    x = np.fft.irfft(np.fft.rfft(rng.normal(0, 1, N)) * (f / 2500) ** 2 / (1 + (f / 2500) ** 2) / (1 + (f / 9000) ** 4), N)
    tramos = N // 176 + 1
    puerta = np.repeat((rng.random(tramos) < 0.45) * rng.uniform(0.4, 1, tramos), 176)[:N]
    golpe = np.exp(-T * 18) + np.where(T >= LLEGADA, np.exp(-np.maximum(T - LLEGADA, 0) * 14), 0)
    y = x / np.abs(x).max() * (2.2 * golpe + puerta * 0.8 * np.clip((RAYO - T) / 0.1, 0, 1))
    return y / np.sqrt((y[:int(RAYO * SR)] ** 2).mean())


def hacer(capas, g_chispa) -> np.ndarray:
    x = sum(capa(*c) for c in capas) + g_chispa * 1.6 * chispa()
    x = np.tanh(x / 2.2)                                    # pega las capas y suma un poco más de saturación
    x *= np.clip(T / 0.004, 0, 1) * np.cos(np.clip((T - RAYO) / (DUR - RAYO), 0, 1) * np.pi / 2) ** 1.5
    fuerza = np.sqrt((x[:int(RAYO * SR)] ** 2).mean())
    return x * min(NIVEL / fuerza, 0.9 / np.abs(x).max())


def guardar(x: np.ndarray, ruta: Path) -> None:
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
    print(ruta)


if __name__ == "__main__":
    for nombre, m in MEZCLAS.items():
        guardar(hacer(*m), CARPETA / f"rayo_{nombre}.wav")
    if len(sys.argv) > 1:
        guardar(hacer(*MEZCLAS[sys.argv[1]]), SALIDA)

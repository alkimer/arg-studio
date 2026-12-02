#!/usr/bin/env python3
"""Sonidos del teléfono público: tonos de tecla (DTMF) y tono de llamada (dos timbrazos del otro lado).

    python3 scripts/sfx_telefono.py <carpeta_salida>

Escribe `tecla_0.wav` … `tecla_9.wav`, `tecla_asterisco.wav`, `tecla_numeral.wav` (DTMF estándar, 120 ms) y
`telefono_llamando.wav` (tono de llamada argentino, 425 Hz, dos timbrazos de 1 s con 2 s de pausa). Síntesis
propia, sin samples de terceros. El ocupado ya existe (`Audio/SFX/telefono_ocupado.wav`).
"""
from __future__ import annotations

import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100
DTMF = {
    "1": (697, 1209), "2": (697, 1336), "3": (697, 1477),
    "4": (770, 1209), "5": (770, 1336), "6": (770, 1477),
    "7": (852, 1209), "8": (852, 1336), "9": (852, 1477),
    "asterisco": (941, 1209), "0": (941, 1336), "numeral": (941, 1477),
}


def tono(freqs: tuple[float, ...], dur: float, vol: float = 0.35) -> np.ndarray:
    t = np.arange(int(SR * dur)) / SR
    x = sum(np.sin(2 * np.pi * f * t) for f in freqs) / len(freqs)
    rampa = int(SR * 0.006)
    env = np.ones_like(x)
    env[:rampa] = np.linspace(0, 1, rampa)
    env[-rampa:] = np.linspace(1, 0, rampa)
    # Un poco de "línea telefónica": recorte suave y algo de ruido.
    x = np.tanh(x * 1.4) * env * vol + np.random.default_rng(7).normal(0, 0.004, len(x))
    return x


def silencio(dur: float) -> np.ndarray:
    return np.random.default_rng(3).normal(0, 0.003, int(SR * dur))


def guardar(x: np.ndarray, ruta: Path) -> None:
    datos = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(datos.tobytes())
    print(ruta, f"{len(datos) / SR:.2f} s")


def main() -> None:
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for nombre, par in DTMF.items():
        guardar(tono(par, 0.12), out / f"tecla_{nombre}.wav")
    llamando = np.concatenate([silencio(0.4), tono((425,), 1.0, 0.3), silencio(2.0), tono((425,), 1.0, 0.3), silencio(0.4)])
    guardar(llamando, out / "telefono_llamando.wav")


if __name__ == "__main__":
    main()

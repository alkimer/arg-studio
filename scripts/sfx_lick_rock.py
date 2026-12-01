#!/usr/bin/env python3
"""Lick de guitarra rockera corto, para cuando un ítem entra al inventario.

    python3 scripts/sfx_lick_rock.py <salida.wav>

Síntesis Karplus-Strong (cuerda pulsada) con saturación tipo válvula y un poco de sala: cuatro notas rápidas
de pentatónica de mi menor y una última con bend y vibrato. Sin samples de terceros: el sonido es nuestro.
"""
from __future__ import annotations

import sys
import wave

import numpy as np

SR = 44100
rng = np.random.default_rng(27)


def cuerda(f0: float, dur: float, bend: float = 0.0, vibrato: float = 0.0) -> np.ndarray:
    n = int(SR * dur)
    # Frecuencia instantánea: bend de un tono en los primeros 120 ms, después vibrato.
    t = np.arange(n) / SR
    f = f0 * 2 ** ((bend * np.clip(t / 0.12, 0, 1) + vibrato * np.sin(2 * np.pi * 6 * t) * (t > 0.15)) / 12)
    periodo = SR / f0
    buf = rng.uniform(-1, 1, int(periodo * 1.2) + 2)
    out = np.zeros(n)
    pos = 0.0
    fase = 0.0
    for i in range(n):
        L = SR / f[i]
        fase += 1.0
        j = int(pos) % len(buf)
        k = (j + 1) % len(buf)
        out[i] = buf[j]
        buf[j] = 0.996 * 0.5 * (buf[j] + buf[k])
        pos += L / periodo
    env = np.minimum(1, t / 0.004)
    return out * env


def lick() -> np.ndarray:
    notas = [(329.63, 0.09), (392.0, 0.09), (440.0, 0.09), (493.88, 0.09)]   # E4 G4 A4 B4
    partes = [cuerda(f, d + 0.05) for f, d in notas]
    final = cuerda(587.33, 0.75, bend=2.0, vibrato=0.35)                       # D5 → E5 con vibrato
    total = np.zeros(int(SR * 1.25))
    t = 0
    for p, (_, d) in zip(partes, notas):
        total[t:t + len(p)] += p
        t += int(SR * d)
    total[t:t + len(final)] += final[: len(total) - t]
    # Saturación y tono de amplificador.
    x = np.tanh(total * 4.5)
    x = np.convolve(x, np.ones(6) / 6, mode="same")                            # saca el fizz de arriba
    sala = np.zeros_like(x)
    for retardo, g in ((0.031, 0.35), (0.057, 0.22), (0.089, 0.12)):
        r = int(SR * retardo)
        sala[r:] += x[:-r] * g
    x = x + sala
    cola = np.ones_like(x)
    cola[-int(SR * 0.25):] = np.linspace(1, 0, int(SR * 0.25))
    x *= cola
    return x / np.max(np.abs(x)) * 0.85


def main() -> None:
    datos = (lick() * 32767).astype(np.int16)
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(datos.tobytes())
    print(sys.argv[1], f"{len(datos) / SR:.2f} s")


if __name__ == "__main__":
    main()

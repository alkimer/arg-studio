#!/usr/bin/env python3
"""Eco de nave de iglesia, metido en el archivo (sin AudioMixer en Unity).

La respuesta al impulso es sintética (ruido con caída exponencial por bandas y
reflexiones tempranas), así que no tiene licencia de terceros.

Uso:
  python3 scripts/reverb_iglesia.py one-shot ENTRADA SALIDA.wav [--wet 0.55] [--cola 3.5] [--recorte]
  python3 scripts/reverb_iglesia.py ir SALIDA.wav          # solo guarda la IR, para escucharla

--recorte: se queda con el primer golpe del archivo (desde 10 ms antes del ataque, 300 ms).
Bichos de fondo: --lejos --wet 0.9 --pico -24.  Notas del órgano: --estereo --pico-original --wet 0.5 --cola 4.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

import wave

import numpy as np

SR = 48000


# Sin scipy: en esta Mac sus extensiones nativas no cargan (dlopen __thread_bss).

def leer(ruta: str, canales: int = 1) -> np.ndarray:  # noqa: D401
    """Cualquier formato → float32 48 kHz (vía ffmpeg). Mono: (n,), estéreo: (n, 2)."""
    with tempfile.TemporaryDirectory() as tmp:
        wav = Path(tmp) / "in.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ruta, "-ac", str(canales), "-ar", str(SR),
                        "-c:a", "pcm_s16le", str(wav)], check=True)
        with wave.open(str(wav)) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x if canales == 1 else x.reshape(-1, canales)


def escribir(ruta: str, x: np.ndarray) -> None:
    pico = np.max(np.abs(x)) or 1.0
    if pico > 0.98:
        x = x * (0.98 / pico)
    canales = 1 if x.ndim == 1 else x.shape[1]
    with wave.open(ruta, "wb") as w:
        w.setnchannels(canales)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def fftconvolve(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    n = len(a) + len(b) - 1
    m = 1 << (n - 1).bit_length()
    return np.fft.irfft(np.fft.rfft(a, m) * np.fft.rfft(b, m), m)[:n].astype(np.float32)


def filtrar_banda(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    """Pasabanda suave en frecuencia (bordes de media octava)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    lf = np.log2(np.maximum(f, 1))
    def escalon(borde):  # 0 → 1 alrededor del borde
        return 0.5 * (1 + np.tanh((lf - np.log2(borde)) * 4))
    mascara = (escalon(lo) if lo > 0 else 1) * ((1 - escalon(hi)) if hi < SR / 2 else 1)
    return np.fft.irfft(X * mascara, len(x)).astype(np.float32)


def respuesta_iglesia(segundos: float = 4.5, semilla: int = 7) -> np.ndarray:
    """IR estéreo de nave grande de piedra: predelay 30 ms, RT60 ~4 s graves, ~1.5 s agudos."""
    rng = np.random.default_rng(semilla)
    n = int(segundos * SR)
    t = np.arange(n) / SR
    bandas = [  # (desde Hz, hasta Hz, RT60 en s, ganancia)
        (0, 400, 4.2, 1.0),
        (400, 2500, 3.2, 0.8),
        (2500, SR / 2, 1.4, 0.35),
    ]
    ir = np.zeros((n, 2), np.float32)
    predelay = int(0.030 * SR)
    for canal in range(2):
        ruido = rng.standard_normal(n).astype(np.float32)
        cola = np.zeros(n, np.float32)
        for lo, hi, rt60, g in bandas:
            cola += g * filtrar_banda(ruido, lo, hi) * np.exp(-6.91 * t / rt60)
        cola[:predelay] = 0
        # entrada suave de la cola difusa (la nave tarda en "llenarse")
        subida = np.clip((t - 0.03) / 0.12, 0, 1)
        cola *= subida
        # reflexiones tempranas: paredes laterales, piso y bóveda
        for ms, g in [(31, 0.55), (47, 0.42), (66, 0.38), (83, 0.30), (109, 0.26), (137, 0.2)]:
            k = int((ms + rng.uniform(-4, 4)) * SR / 1000)
            cola[k] += g * (1 if rng.random() > 0.5 else -1)
        ir[:, canal] = cola
    ir /= np.sqrt(np.sum(ir ** 2, axis=0)).max()
    return ir


def recortar_golpe(x: np.ndarray, dur: float = 0.30) -> np.ndarray:
    env = np.abs(x)
    umbral = env.max() * 0.08
    i = int(np.argmax(env > umbral))
    ini = max(0, i - int(0.010 * SR))
    y = x[ini:ini + int(dur * SR)].copy()
    fade = int(0.04 * SR)
    y[-fade:] *= np.linspace(1, 0, fade)
    return y


def one_shot(x: np.ndarray, wet: float, cola: float) -> np.ndarray:
    """x mono (n,) o estéreo (n, 2) → estéreo con la cola de la nave."""
    ir = respuesta_iglesia()
    n = len(x) + int(cola * SR)
    estereo = x if x.ndim == 2 else np.repeat(x[:, None], 2, axis=1)
    seco = np.zeros((n, 2), np.float32)
    seco[:len(x)] = estereo
    mojado = np.stack([fftconvolve(estereo[:, c], ir[:, c])[:n] for c in range(2)], axis=1)
    mojado = np.pad(mojado, ((0, max(0, n - len(mojado))), (0, 0)))
    y = seco * (1 - wet * 0.5) + mojado * wet * (np.max(np.abs(x)) / (np.max(np.abs(mojado)) or 1)) * 0.9
    fade = int(0.5 * SR)
    y[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return y


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("one-shot")
    a.add_argument("entrada")
    a.add_argument("salida")
    a.add_argument("--wet", type=float, default=0.55)
    a.add_argument("--cola", type=float, default=3.5)
    a.add_argument("--recorte", action="store_true")
    a.add_argument("--pico", type=float, default=-3.0, help="pico final en dBFS (iguala tomas)")
    a.add_argument("--pico-original", action="store_true", help="conserva el pico del archivo (notas del órgano)")
    a.add_argument("--lejos", action="store_true", help="sin graves ni brillo de micrófono cerca (bichos de fondo)")
    a.add_argument("--estereo", action="store_true", help="lee la entrada en estéreo")
    b = sub.add_parser("ir")
    b.add_argument("salida")
    args = p.parse_args()

    if args.cmd == "ir":
        escribir(args.salida, respuesta_iglesia())
        return 0
    x = leer(args.entrada, 2 if args.estereo else 1)
    pico_in = float(np.max(np.abs(x)))
    if args.recorte:
        x = recortar_golpe(x)
    if args.lejos:
        x = filtrar_banda(x, 300, 5000) if x.ndim == 1 else np.stack(
            [filtrar_banda(x[:, c], 300, 5000) for c in range(x.shape[1])], axis=1)
    y = one_shot(x, args.wet, args.cola)
    objetivo = pico_in if args.pico_original else 10 ** (args.pico / 20)
    y *= objetivo / (np.max(np.abs(y)) or 1)
    escribir(args.salida, y)
    return 0


if __name__ == "__main__":
    sys.exit(main())

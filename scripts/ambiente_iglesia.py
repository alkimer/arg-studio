#!/usr/bin/env python3
"""Arma el loop de ambiente del interior de la iglesia (esc IglesiaLopezLecubeInterior).

Tonos de nave encadenados con fundido + aleteos de murciélago lejanos con eco
(reverb_iglesia.py), y un cierre que empalma con el principio sin clic.

  python3 scripts/ambiente_iglesia.py SALIDA.wav --tonos t1.mp3 t2.mp3 ... --aleteos b1.mp3 b2.mp3 ...
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from reverb_iglesia import SR, escribir, fftconvolve, filtrar_banda, leer, respuesta_iglesia  # noqa: E402


def rms_db(x: np.ndarray) -> float:
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def a_db(x: np.ndarray, objetivo: float) -> np.ndarray:
    return x * 10 ** ((objetivo - rms_db(x)) / 20)


def encadenar(partes: list[np.ndarray], fundido: float) -> np.ndarray:
    f = int(fundido * SR)
    sube = np.sin(np.linspace(0, np.pi / 2, f))[:, None] ** 2
    out = partes[0]
    for p in partes[1:]:
        out = np.concatenate([out[:-f], out[-f:] * (1 - sube) + p[:f] * sube, p[f:]])
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tonos", nargs="+", required=True)
    ap.add_argument("--aleteos", nargs="*", default=[], help="vacío = solo el tono de nave")
    ap.add_argument("--tono-db", type=float, default=-40.0, help="RMS del tono de nave")
    ap.add_argument("--aleteo-db", type=float, default=-14.0, help="pico de cada aleteo (ya con eco)")
    ap.add_argument("--fundido", type=float, default=3.0)
    ap.add_argument("salida")
    a = ap.parse_args()

    tonos = [a_db(leer(t, 2), a.tono_db) for t in a.tonos]
    cama = encadenar(tonos, a.fundido)
    cierre = int(a.fundido * SR)
    largo = len(cama) - cierre  # duración final del loop

    ir = respuesta_iglesia(semilla=11)
    rng = np.random.default_rng(3)
    # aleteos repartidos con huecos desparejos (20–35 s), el último lejos del empalme
    t, momentos = 9.0, []
    while a.aleteos and t < largo / SR - 9:
        momentos.append(t)
        t += rng.uniform(20, 35)
    for i, seg in enumerate(momentos):
        b = leer(a.aleteos[i % len(a.aleteos)])
        b = filtrar_banda(b, 300, 6000)  # lejos: sin graves de micrófono cerca ni brillo
        mojado = np.stack([fftconvolve(b, ir[:, c]) for c in range(2)], axis=1)
        mojado /= np.max(np.abs(mojado)) or 1
        seco = np.zeros_like(mojado)
        seco[:len(b)] = b[:, None] / (np.max(np.abs(b)) or 1)
        pan = rng.uniform(-0.7, 0.7)  # de dónde viene, arriba de la nave
        mezcla = 0.25 * seco + 0.85 * mojado
        mezcla[:, 0] *= np.sqrt((1 - pan) / 2) * 1.414
        mezcla[:, 1] *= np.sqrt((1 + pan) / 2) * 1.414
        mezcla *= 10 ** (a.aleteo_db / 20) / (np.max(np.abs(mezcla)) or 1)
        k = int(seg * SR)
        n = min(len(mezcla), len(cama) - k)
        cama[k:k + n] += mezcla[:n]
        print(f"aleteo {i + 1}: {seg:5.1f} s  pan {pan:+.2f}  ({Path(a.aleteos[i % len(a.aleteos)]).name})")

    # empalme: el final se funde sobre el principio, así el loop no hace clic
    sube = np.sin(np.linspace(0, np.pi / 2, cierre))[:, None] ** 2
    loop = cama[:largo].copy()
    loop[:cierre] = cama[largo:] * (1 - sube) + cama[:cierre] * sube
    escribir(a.salida, loop.astype(np.float32))
    print(f"{a.salida}: {largo / SR:.1f} s, {len(momentos)} aleteos")
    return 0


if __name__ == "__main__":
    sys.exit(main())

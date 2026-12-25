#!/usr/bin/env python3
"""Control de bocas de una grabación de cutscene, ANTES de entregarla (23/12/2026).

Marco: «me estás enviando animaciones con errores, sin verificar: continuidad, que si hablan se mueva la boca sincronizada,
que miren al lugar correcto». Esto cubre la boca. Lee el datos.csv del grabador (sprite de Cristian, Wipi y Papá en cada
cuadro), mide cuánto abre la boca cada sprite y la compara con el volumen de la voz de ese personaje en ese instante:

  · BOCA SIN VOZ  boca abierta (> 0,4) sin voz de ese personaje en ±0,12 s
  · VOZ SIN BOCA  el personaje habla (> 0,5) y su sprite no es de habla, o la boca queda quieta más de 0,35 s
  · correlación boca-voz por frase
Los cuadros con el fundido de AC por encima de 0,6 (columna fade) no se controlan: no se ve la cara.

    /opt/anaconda3/bin/python3 output/cinematicas/cin_casa_reencuentro/verificar_bocas_v01.py <carpeta> \
        --voz cristian:<wav>:<lineID o t> --voz papa:... --voz wipi:...

Con lineID busca el cuadro donde arranca esa línea en la columna voz; con un número con punto, el segundo de la columna t.
Los sprites que no sabe medir (caminata, cuclillas, idle de Papá…) quedan como «sin medir»: esos se miran en la hoja.
"""
import argparse
import json
import csv
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "output/intros/mashup/scripts"))
import lipsync_wipi_v02 as LW  # noqa: E402
import lipsync_personaje_v01 as LP  # noqa: E402

SP = REPO / "output/intros/mashup/arte/reencuentro-wipi-juego-v02/sprites"


def boca_wipi_en_abrazo(im):
    import cv2
    r = im[40:420, 380:760]
    rgb = r[..., :3]
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    al = r[..., 3] > 128
    L = rgb.mean(2)
    sat = (rgb.max(2) - rgb.min(2)) / np.maximum(rgb.max(2), 1)
    piel = al & (R >= G - 3) & (G > B + 25) & (L > 50) & (L < 175)
    cand = al & (((L > 165) & (sat < 0.3)) | ((R > 2 * G) & (L < 90) & (R > 20)))
    c8 = cv2.dilate(cand.astype(np.uint8), np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(c8)
    m0 = 0
    for j in range(1, n):
        if st[j, 4] < 10 or st[j, 4] > 1500:
            continue
        m = (lab == j).astype(np.uint8)
        an = (cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0) & (m == 0)
        if (piel & an).sum() / max(an.sum(), 1) < 0.6:
            continue
        m0 = max(m0, int(((lab == j) & cand).sum()))
    return m0


class Bocas:
    """Apertura normalizada 0-1 por nombre de sprite (None = no se sabe medir)."""

    def __init__(self):
        h, i = LW.cuadros(LW.HABLA), LW.cuadros(LW.IDLE)
        ah = np.array([LW.boca(x) for x in h], float)
        ai = np.array([LW.boca(x) for x in i], float)
        lo, hi = np.percentile(ai, 50), np.percentile(ah, 95)
        self.w = {f"{LW.HABLA}_{k:03d}": v for k, v in enumerate(np.clip((ah - lo) / (hi - lo), 0, 1))}
        self.w.update({f"{LW.IDLE}_{k:03d}": v for k, v in enumerate(np.clip((ai - lo) / (hi - lo), 0, 1))})
        self.w_lo, self.w_hi = lo, hi
        nc, ic = LP.cuadros_cristian()
        ac = LP.apertura_cristian(ic)
        self.c = dict(zip(nc, np.clip((ac - np.percentile(ac, 10)) / (np.percentile(ac, 95) - np.percentile(ac, 10)), 0, 1)))
        npp, ip = LP.cuadros_papa()
        ap_ = LP.apertura_papa(ip)
        self.p = dict(zip(npp, np.clip((ap_ - np.percentile(ap_, 10)) / (np.percentile(ap_, 95) - np.percentile(ap_, 10)), 0, 1)))
        self.cache = {}

    def wipi(self, s):
        if s in self.w:
            return float(self.w[s])
        if s.startswith(("wipi_te_fuiste_v03_", "wipi_no_hard_feelings_v03_", "wipi_me_voy_con_vos_v03_")):
            # 23/12 (4): lipsync v03 (cuerpo en ida y vuelta, boca pegada); se mide la boca del cuadro compuesto
            if s not in self.cache:
                im = np.asarray(Image.open(SP / s.rsplit("_", 1)[0] / f"{s}.png").convert("RGBA")).astype(np.float32)
                self.cache[s] = float(np.clip((LW.boca(im) - self.w_lo) / (self.w_hi - self.w_lo), 0, 1))
            return self.cache[s]
        if s.startswith("cris2_abrazo_DR_"):
            if s not in self.cache:
                im = np.asarray(Image.open(SP / "cris2_abrazo_DR" / f"{s}.png").convert("RGBA")).astype(np.float32)
                self.cache[s] = float(np.clip((boca_wipi_en_abrazo(im) - self.w_lo) / (self.w_hi - self.w_lo), 0, 1))
            return self.cache[s]
        return None

    def cristian(self, s):
        return float(self.c[s]) if s in self.c else None

    def papa(self, s):
        if s.startswith("papa_mira_senala_"):
            # 23/12 (3): sprites del clip de Kling; la apertura es la de la boca pegada en cada cuadro (24 fps -> 12 fps)
            if not hasattr(self, "pms"):
                self.pms = json.load(open(Path(__file__).parent / "lipsync/papa-mira-senala-boca-v01.json"))["apertura_fuente"]
            return float(self.pms[2 * int(s.rsplit("_", 1)[1])])
        return float(self.p[s]) if s in self.p else None


def nivel(wav, t):
    with wave.open(str(wav)) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    x = x.reshape(-1, ch).mean(1) / 32768
    out = np.zeros(len(t))
    hop = int(sr * 0.04)
    for k, tt in enumerate(t):
        i = int(tt * sr)
        if 0 <= i < len(x):
            seg = x[max(0, i - hop // 2):i + hop // 2]
            out[k] = np.clip((20 * np.log10(np.sqrt(np.mean(seg ** 2)) + 1e-6) + 30) / 18, 0, 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("carpeta", type=Path)
    ap.add_argument("--voz", action="append", default=[])
    a = ap.parse_args()
    filas = list(csv.DictReader(open(a.carpeta / "datos.csv")))
    t = np.array([float(f["t"]) for f in filas])
    B = Bocas()
    col = {"cristian": "cris_sprite", "wipi": "wipi_sprite", "papa": "papa_sprite"}
    med = {"cristian": B.cristian, "wipi": B.wipi, "papa": B.papa}
    voz = {q: np.zeros(len(t)) for q in col}
    frases = []
    for v in a.voz:
        q, wav, ini = v.split(":")
        if "." in ini:
            t0 = float(ini)
        else:
            t0 = next(float(f["t"]) for f in filas if f["voz"] == ini)
        lv = nivel(Path(wav), t - t0)
        voz[q] = np.maximum(voz[q], lv)
        with wave.open(wav) as w:
            dur = w.getnframes() / w.getframerate()
        frases.append((q, Path(wav).name, t0, t0 + dur, lv))
    oscuro = np.array([float(f.get("fade") or 0) > 0.6 for f in filas])   # con el fundido casi negro no se ve la boca
    paso = np.median(np.diff(t))
    ven = max(1, int(round(0.12 / paso)))
    problemas = 0
    for q in col:
        if col[q] not in filas[0]:
            continue
        ab = [med[q](f[col[q]]) for f in filas]
        vmax = np.array([voz[q][max(0, k - ven):k + ven + 1].max() for k in range(len(t))])
        malos = [k for k in range(len(t)) if not oscuro[k] and ab[k] is not None and ab[k] > 0.4 and vmax[k] < 0.05]
        tramos = []
        for k in malos:
            if tramos and k - tramos[-1][1] <= 2:
                tramos[-1][1] = k
            else:
                tramos.append([k, k])
        for k0, k1 in tramos:
            problemas += 1
            print(f"BOCA SIN VOZ  {q:8s} {t[k0]:6.2f}-{t[k1]:6.2f} s  {filas[k0][col[q]]} … {filas[k1][col[q]]}")
        # voz sin boca
        quieto, desde = 0, None
        for k in range(len(t)):
            habla = voz[q][k] > 0.5 and not oscuro[k]
            if habla and ab[k] is None:
                problemas += 1
                print(f"VOZ SIN BOCA  {q:8s} {t[k]:6.2f} s  sprite {filas[k][col[q]]} (no es de habla)")
                break
            mismo = k > 0 and filas[k][col[q]] == filas[k - 1][col[q]]
            quieto = quieto + paso if (habla and mismo) else 0
            if quieto > 0.35:
                problemas += 1
                print(f"VOZ SIN BOCA  {q:8s} {t[k]:6.2f} s  el sprite {filas[k][col[q]]} quedó quieto {quieto:.2f} s hablando")
                quieto = -1e9
    for q, nom, t0, t1, lv in frases:
        idx = [k for k in range(len(t)) if t0 <= t[k] <= t1]
        ab = np.array([med[q](filas[k][col[q]]) if med[q](filas[k][col[q]]) is not None else np.nan for k in idx])
        ok = ~np.isnan(ab)
        c = np.corrcoef(ab[ok], lv[idx][ok])[0, 1] if ok.sum() > 3 else float("nan")
        print(f"frase {q:8s} {nom:34s} {t0:6.2f}-{t1:6.2f} s  correlación boca-voz {c:.2f}  sprites medidos {ok.mean():.0%}")
    print("PROBLEMAS:", problemas)


if __name__ == "__main__":
    main()

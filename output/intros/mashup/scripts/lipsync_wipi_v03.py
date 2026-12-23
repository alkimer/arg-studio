#!/usr/bin/env python3
"""Lipsync de Wipi v03: el cuerpo sigue el bucle de habla en orden y solo la boca se sincroniza (23/12/2026).

Marco sobre la cutscene v03: «Wipi al hablar hace como unos movimientos epilépticos con las manos ramas… ¿no podés
sincronizar la boca nomás pero que el cuerpo se mueva natural?». La v02 (lipsync_wipi_v02.py) elegía en cada cuadro el
cuadro ENTERO del bucle con la boca justa, y para seguir la voz iba y volvía (45-46-45-46, 4-5-6-5-4): las ramas y la
cabeza temblaban.

v03, en dos pasos:
1. Cuerpo: recorre wipi_girada_izq_habla en ida y vuelta (0→72→0, como el intercomunicador): los cuadros 73-75 del bucle
   son la costura fundida (gorro doble, transparente) y del 72 al 0 hay un salto de pose; no se usan. Siempre sigue
   en el mismo sentido y solo da la vuelta en las puntas. Solo puede quedarse un cuadro o saltear uno para
   acomodarse al ritmo de la voz, nunca volver. Viterbi; el primer y el último cuadro se acercan a la pose del idle
   girado (empalmes con WipiGiradaIzqIdle).
2. Boca: en cada cuadro se busca, entre los vecinos del bucle (±3, con la cabeza casi igual), el de la apertura que pide la
   voz. Su boca se alinea con ECC sobre la cara (sin la boca) y se pega dentro de una elipse de borde difuminado. Nunca se
   funden cuadros enteros.

    /opt/anaconda3/bin/python3 output/intros/mashup/scripts/lipsync_wipi_v03.py <voz.wav> <dir_salida> <informe.json>
        [--fin-idle 0] [--previa previa.mp4]
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lipsync_wipi_v02 as LW  # noqa: E402

ULTIMO = 72                 # 73-75: costura fundida del bucle, fuera
VENTANA = 6                 # boca de hasta ±6 cuadros del bucle, solo de los que alinean (ECC ≥ 0,8)
QUIETO, SALTEO = 1.5, 1.5    # costos del cuerpo por quedarse o saltear un cuadro (caros: que casi no pase)
RX, RY = 24, 17              # elipse de la boca, px del sprite


def boca_centro(im, mascara=False):
    """Centro de la mancha de boca abierta que usa LW.boca (dientes o interior, rodeada de piel), o None.
    Con mascara=True devuelve la envolvente convexa de esa mancha (uint8) o None."""
    rgb = im[..., :3]
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    al = im[..., 3] > 128
    L = rgb.mean(2)
    sat = (rgb.max(2) - rgb.min(2)) / np.maximum(rgb.max(2), 1)
    piel = al & (R >= G - 3) & (G > B + 25) & (L > 50) & (L < 175)
    cand = al & (((L > 165) & (sat < 0.3)) | ((R > 2 * G) & (L < 90) & (R > 20)))
    cand[175:] = False
    c8 = cv2.dilate(cand.astype(np.uint8), np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(c8)
    mejor, c = 0, None
    for j in range(1, n):
        if st[j, 4] < 10 or st[j, 4] > 1500:
            continue
        m = (lab == j).astype(np.uint8)
        anillo = (cv2.dilate(m, np.ones((7, 7), np.uint8)) > 0) & (m == 0)
        if (piel & anillo).sum() / max(anillo.sum(), 1) < 0.6:
            continue
        v = int(((lab == j) & cand).sum())
        if v > mejor:
            mejor, c, jm = v, (float(cen[j][0]), float(cen[j][1])), j
    if mascara:
        if mejor < 15:
            return None
        pts = cv2.findNonZero((lab == jm).astype(np.uint8))
        out = np.zeros(lab.shape, np.uint8)
        cv2.fillConvexPoly(out, cv2.convexHull(pts), 1)
        return out
    return c if mejor >= 15 else None


def centros(ims):
    """Centro de boca por cuadro; en los de boca cerrada, interpolado en el bucle entre los vecinos con boca medida."""
    K = len(ims)
    c = [boca_centro(im) for im in ims]
    ok = [k for k in range(K) if c[k] is not None]
    out = []
    for k in range(K):
        if c[k] is not None:
            out.append(c[k]); continue
        a = max((j for j in ok if j < k), default=ok[-1] - K)
        b = min((j for j in ok if j > k), default=ok[0] + K)
        w = (k - a) / (b - a)
        ca, cb = c[a % K], c[b % K]
        out.append((ca[0] * (1 - w) + cb[0] * w, ca[1] * (1 - w) + cb[1] * w))
    return np.array(out)


def poses_alineadas(nombre):
    """Cada cuadro sobre un lienzo común, ubicado por su pivote (como en el juego): el idle tiene otro lienzo."""
    info = json.loads((LW.SP / nombre / "info.json").read_text())
    W, H = info["tam"]; px, py = info["pivote"]
    out = []
    for im in LW.cuadros(nombre):
        c = np.zeros((440, 320, 4), np.float32)
        x0, y0 = int(round(160 - px * W)), int(round(430 - (1 - py) * H))
        c[y0:y0 + H, x0:x0 + W] = im
        g = cv2.cvtColor(LW.sobre_gris(c).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        out.append(cv2.resize(g, (80, 110), interpolation=cv2.INTER_AREA).ravel())
    return np.array(out)


def cadena_sentido(obj, ab_n, d_ini, d_fin, vel, peso=0.5, giro=6.0):
    """Cuerpo sobre los cuadros 0..ULTIMO con sentido (+1/-1): sigue de a un cuadro; en las puntas da la vuelta gratis;
    a mitad de camino puede dar la vuelta pagando `giro` + 3 × la velocidad del cuadro: caro, para que pase una o dos
    veces por frase y donde el movimiento ya es lento (nunca ida y vuelta corta, que es el temblor de la v02)."""
    T, K = len(obj), ULTIMO + 1
    un = peso * (ab_n[None, :K] - obj[:, None]) ** 2
    un[0] += d_ini[:K]
    un[-1] += d_fin[:K]
    INF = 1e9
    c = np.stack([un[0], un[0]])          # [sentido +1, sentido -1]
    back = np.zeros((T, 2, K, 2), int)
    for t in range(1, T):
        n = np.full((2, K), INF)
        for d, sd in ((0, 1), (1, -1)):
            for k in range(K):
                ops = []
                prev = k - sd                                   # venía en el mismo sentido
                if 0 <= prev < K:
                    ops.append((c[d, prev], d, prev))
                    # dio la vuelta en prev: venía en el otro sentido y llegó a prev
                    gc = 0.0 if prev in (0, ULTIMO) else giro + 3 * vel[prev]
                    ops.append((c[1 - d, prev] + gc, 1 - d, prev))
                ops.append((c[d, k] + QUIETO, d, k))
                v, dd, kk = min(ops)
                n[d, k] = v + un[t, k]; back[t, d, k] = (dd, kk)
        c = n
    d, k = np.unravel_index(c.argmin(), c.shape)
    s = [int(k)]
    for t in range(T - 1, 0, -1):
        d, k = back[t, d, k]
        s.append(int(k))
    return s[::-1]


def cadena_cuerpo(obj, ab_n, d_ini, d_fin, peso=0.5):
    T, K = len(obj), len(ab_n)
    un = peso * (ab_n[None, :] - obj[:, None]) ** 2
    un[0] += 0.5 * d_ini
    un[-1] += 0.5 * d_fin
    c = un[0].copy()
    back = np.zeros((T, K), int)
    idx = np.arange(K)
    for t in range(1, T):
        opciones = np.stack([c[(idx - 1) % K], c + QUIETO, c[(idx - 2) % K] + SALTEO])   # avanzar, quedarse, saltear
        arg = opciones.argmin(0)
        back[t] = np.where(arg == 0, (idx - 1) % K, np.where(arg == 1, idx, (idx - 2) % K))
        c = opciones.min(0) + un[t]
    s = [int(c.argmin())]
    for t in range(T - 1, 0, -1):
        s.append(int(back[t][s[-1]]))
    return s[::-1]


def cadena_boca(obj, ab_n, cuerpo, apto):
    T, K = len(obj), len(ab_n)
    offs = np.arange(-VENTANA, VENTANA + 1)
    un = np.array([[(ab_n[min(max(cuerpo[t] + o, 0), K - 1)] - obj[t]) ** 2 + 0.01 * abs(o) + (0 if apto[cuerpo[t]][o + VENTANA] else 99)
                    for o in offs] for t in range(T)])
    tr = 0.02 * np.abs(offs[:, None] - offs[None, :])
    c = un[0].copy(); back = np.zeros((T, len(offs)), int)
    for t in range(1, T):
        tot = c[:, None] + tr
        back[t] = tot.argmin(0); c = tot.min(0) + un[t]
    o = [int(c.argmin())]
    for t in range(T - 1, 0, -1):
        o.append(int(back[t][o[-1]]))
    o = o[::-1]
    return [int(offs[k]) for k in o]


def gris(im):
    return cv2.cvtColor(LW.sobre_gris(im).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)


def pegar(dst, src, cd, cs):
    """La boca de src sobre dst. cd, cs: centros de boca. Devuelve (imagen, ecc)."""
    H, W = dst.shape[:2]
    # alineo src a dst por la cara alrededor de la boca, sin la boca
    m = np.zeros((H, W), np.uint8)
    x, y = int(cd[0]), int(cd[1])
    m[max(0, y - 55):y + 28, max(0, x - 50):x + 45] = 255
    m[dst[..., 3] < 200] = 0
    cv2.ellipse(m, (x, y), (RX + 4, RY + 4), 0, 0, 360, 0, -1)
    w = np.array([[1, 0, cs[0] - cd[0]], [0, 1, cs[1] - cd[1]]], np.float32)   # q_dst -> p_src
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)
    try:
        cc, w = cv2.findTransformECC(gris(dst), gris(src), w, cv2.MOTION_EUCLIDEAN, crit, m, 3)
    except cv2.error:
        cc = -1.0
    a = src[..., 3:4] / 255
    pre = np.dstack([src[..., :3] * a, src[..., 3]])
    al = cv2.warpAffine(pre, w, (W, H), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderValue=0)
    mk = np.zeros((H, W), np.uint8)
    cv2.ellipse(mk, (x, y), (RX, RY), 0, 0, 360, 1, -1)
    # que tape siempre la boca entera de los dos: la del cuerpo (si está abierta) y la que se pega, con los labios
    md = boca_centro(dst, mascara=True)
    ms = boca_centro(src, mascara=True)
    if ms is not None:
        ms = cv2.warpAffine(ms, w, (W, H), flags=cv2.INTER_NEAREST + cv2.WARP_INVERSE_MAP)
    for m_ in (md, ms):
        if m_ is not None:
            mk |= cv2.dilate(m_, np.ones((11, 11), np.uint8))
    mk = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 2)[..., None]
    da = dst[..., 3:4] / 255
    dpre = np.dstack([dst[..., :3] * da, dst[..., 3]])
    out = al * mk + dpre * (1 - mk)
    oa = out[..., 3:4] / 255
    rgb = np.where(oa > 0, out[..., :3] / np.maximum(oa, 1e-6), 0)
    return np.dstack([rgb, out[..., 3]]).clip(0, 255), float(cc)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav", type=Path)
    ap.add_argument("salida", type=Path)
    ap.add_argument("informe", type=Path)
    ap.add_argument("--fin-idle", type=int, default=0, help="cuadro del idle girado con el que empalma el final")
    ap.add_argument("--ini-idle", type=int, default=-1, help="cuadro del idle girado que viene antes (-1: cualquiera)")
    ap.add_argument("--previa", type=Path)
    a = ap.parse_args()
    habla, idle = LW.cuadros(LW.HABLA), LW.cuadros(LW.IDLE)
    ab = np.array([float(LW.boca(x)) for x in habla]); ab_i = np.array([float(LW.boca(x)) for x in idle])
    lo, hi = np.percentile(ab_i, 50), np.percentile(ab, 95)
    ab_n = np.clip((ab - lo) / (hi - lo), 0, 1)
    P, Pi = poses_alineadas(LW.HABLA), poses_alineadas(LW.IDLE)
    paso = np.median([np.abs(P[k] - P[k + 1]).mean() for k in range(ULTIMO)])
    d_idle = np.abs(P[:, None, :] - Pi[None, :, :]).mean(2) / paso      # en «pasos» del bucle de habla
    vel = np.array([np.abs(P[min(k + 1, ULTIMO)] - P[max(k - 1, 0)]).mean() / (2 * paso) for k in range(ULTIMO + 1)])
    import wave
    with wave.open(str(a.wav)) as w:
        dur = w.getnframes() / w.getframerate()
    n = int(np.ceil(dur * LW.FPS))
    obj = LW.voz(a.wav, n)
    d_ini = d_idle.min(1) if a.ini_idle < 0 else d_idle[:, a.ini_idle]
    cuerpo = cadena_sentido(obj, ab_n, 3.0 * d_ini, 3.0 * d_idle[:, a.fin_idle], vel)
    K = len(habla)
    C = centros(habla)
    # qué bocas vecinas alinean con cada cuadro del bucle (se calcula una vez: 76 × 13)
    apto = [[o == 0 or (0 <= b + o <= ULTIMO and pegar(habla[b], habla[b + o], C[b], C[b + o])[1] >= 0.8)
             for o in range(-VENTANA, VENTANA + 1)] for b in range(K)]
    off = cadena_boca(obj, ab_n, cuerpo, apto)
    fuente = [cuerpo[t] + off[t] for t in range(n)]
    a.salida.mkdir(parents=True, exist_ok=True)
    for v in a.salida.glob("*.png"):
        v.unlink()
    nombre = a.salida.name
    eccs, outs = [], []
    for t in range(n):
        b, s = cuerpo[t], fuente[t]
        if s == b:
            im = habla[b]
        else:
            im, cc = pegar(habla[b], habla[s], C[b], C[s])
            if cc < 0.8:          # la cara no alinea: queda la boca propia del cuadro
                im, fuente[t] = habla[b], b
            eccs.append((t, b, s, round(cc, 3)))
        outs.append(im)
        Image.fromarray(im.astype(np.uint8)).save(a.salida / f"{nombre}_{t:03d}.png", optimize=True)
    pasos = [abs(cuerpo[t] - cuerpo[t - 1]) for t in range(1, n)]
    giros = [t for t in range(1, n - 1) if (cuerpo[t] - cuerpo[t - 1]) * (cuerpo[t + 1] - cuerpo[t]) < 0
             or (cuerpo[t] == cuerpo[t - 1] and False)]
    print("giros en", [(t, cuerpo[t]) for t in giros], "inicio", cuerpo[0], "fin", cuerpo[-1])
    ab_out = np.array([float(LW.boca(im)) for im in outs])
    ab_out_n = np.clip((ab_out - lo) / (hi - lo), 0, 1)
    corr = float(np.corrcoef(obj, ab_out_n)[0, 1])
    print(f"empalmes: pose inicio {d_ini[cuerpo[0]]:.2f} (mín posible {d_ini[:ULTIMO + 1].min():.2f}), "
          f"fin {d_idle[cuerpo[-1], a.fin_idle]:.2f} (mín {d_idle[:ULTIMO + 1, a.fin_idle].min():.2f}) pasos de habla")
    json.dump({"voz": a.wav.name, "fps": LW.FPS, "duracion": round(dur, 3), "cuerpo": cuerpo, "boca_de": fuente,
               "apertura": [round(float(v), 2) for v in ab_out_n], "objetivo": [round(float(v), 2) for v in obj],
               "pasos_cuerpo": {"avanza": pasos.count(1), "quieto": pasos.count(0), "saltea": pasos.count(2),
                                "otros": len(pasos) - pasos.count(1) - pasos.count(0) - pasos.count(2)},
               "correlacion": round(corr, 3), "ecc_pegado": eccs}, open(a.informe, "w"), indent=1)
    print(f"{n} cuadros; cuerpo: avanza {pasos.count(1)}, quieto {pasos.count(0)}, saltea {pasos.count(2)}, "
          f"otros {len(pasos) - pasos.count(1) - pasos.count(0) - pasos.count(2)}; boca pegada en {len(eccs)}; "
          f"ecc mín {min([e[3] for e in eccs]) if eccs else None}; correlación boca-voz {corr:.2f}")
    if a.previa:
        with tempfile.TemporaryDirectory() as td:
            for t, im in enumerate(outs):
                Image.fromarray(LW.sobre_gris(im).astype(np.uint8)).save(f"{td}/{t:04d}.png")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(LW.FPS), "-i", f"{td}/%04d.png", "-i", str(a.wav),
                            "-vf", "scale=496:768", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest",
                            str(a.previa)], check=True)


if __name__ == "__main__":
    main()

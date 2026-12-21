#!/usr/bin/env python3
"""Sprites v2 de Cristian (npc_tocho): traje roto v2, cámara a 12°, sin espejos (2026-12-07).

Cada dirección sale de un video de MiniMax H3 Lite que **empieza y termina en la imagen quieta**
de esa dirección (`output/personajes/npc_tocho/idle_v2/cris_idle_<D>_verde.png`), con Cristian
caminando en el lugar. De cada video salen dos cosas:

  · **Idle_<D>**: el primer cuadro del video (la imagen quieta, con el mismo recorte y la misma
    escala que la caminata: al detenerse no cambia ni el color ni el tamaño).
  · **Walk_<D>**: un ciclo de dos pasos que empalma, con el color igualado al primer cuadro.

Método, igual en todas:

  · verde → alfa con `quitar_verde` de sprites_video.py.
  · **escala**: el idle de cada dirección mide `ALTO` px de suela a pelo (los sprites v1 medían
    ~1120). Las imágenes quietas ya tienen la misma altura, así que las 8 quedan iguales.
  · **pivote** en px: centro del torso y línea de la suela del primer cuadro. En una caminata en el
    lugar el piso no se mueve, así que el pivote es el mismo para el idle y para el ciclo.
  · **remuestreo** ×k (ffmpeg minterpolate): AC con "Only move when sprite changes" mueve un tramo
    fijo por cambio de sprite. k = (avance del pie apoyado por cuadro) / (tramo de AC), medido en
    Play. Ver `scripts/unity_eval/medir_paso.cs`.
  · lados múltiplos de 4.

    python3 scripts/sprites_v2.py                 # todas
    python3 scripts/sprites_v2.py walk_R idle_D
"""
from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from fractions import Fraction
from pathlib import Path

import numpy as np
from PIL import Image

from sprites_video import MEDIA, REPO, escalar, interpolar, quitar_verde

SALIDA = REPO / "output/personajes/npc_tocho/animaciones_v2"
UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Tocho/Sprites/Animaciones_v2"
ALTO = 1120          # px de suela a pelo en el idle

# dirección: (video, primer cuadro del ciclo 1-based, largo del ciclo en cuadros, remuestreo k)
CICLOS: dict[str, tuple[str, int, int, Fraction]] = {
    # k = pie / paso (2026-12-07). Paso de AC medido en Play (scripts/unity_eval/medir_paso.cs): 18,94 px de sprite
    # por cambio de sprite en horizontal; en otro ángulo φ de pantalla, 18,94·(1 − 0,8·|sen φ|) (factor vertical 0,2,
    # "rotaciones afectadas por el factor" apagado). Pie apoyado = meseta de velocidad del flujo óptico en la banda de
    # los pies (px de video/cuadro × escala): R 10,18 · L 13,15 · D 4,55 · U 2,23 · DR 5,18 a 32° · UL 4,43 a 43°.
    "D": ("cris_v2_walking_down_minimax.mp4", 61, 30, Fraction(4, 3)),
    # diagonales giradas ~20° (no 45°): el pie apoyado se desliza a ~45° en pantalla, como el sector de AC
    "DR": ("cris_v2_walking_drm_a_minimax.mp4", 97, 30, Fraction(32, 30)),   # cabeza al rumbo; pie 11,12 a 29°
    "R": ("cris_v2_walking_right_minimax.mp4", 50, 57, Fraction(34, 57)),
    # 2026-12-08: toma nueva (zancada larga, pies por carriles separados, sin cruzarse). El video viene con cada
    # cuadro repetido (12 fps reales): urLb12 es la versión sin repetidos. Pie 8,6 px/cuadro a 33° → 22 de 24 cuadros.
    # UL sale de espejar esta (scripts/espejar_diagonal.py). En Unity, Walk_UR/UL corren a velocidad 0,62.
    "UR": ("cris_v2_walking_urLb12_minimax.mp4", 48, 24, Fraction(22, 24)),
    "U": ("cris_v2_walking_up_minimax.mp4", 55, 39, Fraction(2, 3)),
    # ~~"UL": up_left20, 47, 36, 7/12~~ — reemplazada el 2026-12-08 por el espejo de UR
    # toma 2 (la primera tenía pasos irregulares y el loop no empalmaba)
    "L": ("cris_v2_walking_left_b1_minimax.mp4", 100, 48, Fraction(13, 16)),
    "DL": ("cris_v2_walking_dlm_a_minimax.mp4", 74, 38, Fraction(40, 38)),   # cabeza al rumbo; pie 9,96 a 32°
    # ~~D28/U28 (taller de Jim, cámara a 28°)~~ — descartadas el 2026-12-08 por el autor («quedaron horribles»)
}
# idle animado de frente: (video, primer cuadro, largo); vacío = idle de un cuadro
IDLE_ANIMADO: dict[str, tuple[str, int, int, int]] = {
    # se acomoda el saco, cruza los brazos, manos en los bolsillos y vuelve: el cuadro 362 es el 1
    "D": ("cris_v2_idle_down_minimax.mp4", 1, 361, 2),   # un cuadro de cada dos (12 fps): pesa la mitad
}

# hablar: clips cortos que empiezan y terminan en la pose quieta; en Unity, el estado Talk_<D> es un Blend Tree con
# todos y HablaAlAzar.cs elige uno al azar cada vez que termina el anterior (2026-12-09).
# nombre: (dirección, video, primer cuadro 1-based, último cuadro, paso)
HABLA: dict[str, tuple[str, str, int, int, int]] = {
    # ~~talk_DL_a (cris_v2_talk_DL_a_minimax.mp4)~~ — descartado: MiniMax puso el fondo negro en la mitad de los cuadros
    "talk_DL_a": ("DL", "cris_v2_talk_DL_a2_minimax.mp4", 6, 120, 2),   # habla tranquilo, asiente, manos quietas
    "talk_DL_b": ("DL", "cris_v2_talk_DL_b_minimax.mp4", 34, 108, 2),   # explica con la mano, palma arriba
    "talk_DL_c": ("DL", "cris_v2_talk_DL_c_minimax.mp4", 6, 106, 2),    # se encoge de hombros, sonríe
    # un solo clip que se repite (2026-12-09): de frente (charla con Wipi), de espaldas y diagonal arriba-derecha.
    # UL sale de espejar talk_UR con scripts/espejar_diagonal.py, igual que la caminata.
    "talk_D": ("D", "cris_v2_talk_D_minimax.mp4", 16, 86, 2),            # habla a cámara, asiente
    # ~~talk_U (cris_v2_talk_U_minimax.mp4)~~ — descartado: fondo negro en casi todos los cuadros
    "talk_U": ("U", "cris_v2_talk_U2_minimax.mp4", 6, 116, 2),          # de espaldas: solo cabeza y hombros
    "talk_UR": ("UR", "cris_v2_talk_UR_minimax.mp4", 6, 126, 2),         # de espaldas: cabeza y un gesto de la mano
    # 2026-12-12: segundo clip de frente, más sutil (labios apenas, hombros con la respiración); se alterna con talk_D.
    # La cara del video no vuelve exacta a la pose del cuadro 1: se cierra con un fundido de 3 cuadros al primero.
    "talk_D_b": ("D", "cris_v2_talk_D2_minimax.mp4", 11, 97, 2, 3),
    # 2026-12-21: clips por expresión (AC [expression:Nombre]; ver HablaAlAzar.grupos). El de una expresión
    # suena solo cuando la línea la pide; sin token, Neutral. talk_D y talk_D_b quedan como «Contento».
    # ~~pensativo (cris_v2_talk_D_pensativo_minimax.mp4) y neutral (…_neutral_…)~~ — descartados: sonreía y se reía
    "talk_D_neutral": ("D", "cris_v2_talk_D_neutral2_minimax.mp4", 4, 156, 2),
    "talk_D_desconcertado": ("D", "cris_v2_talk_D_desconcertado_minimax.mp4", 4, 156, 2),
    "talk_D_fastidiado": ("D", "cris_v2_talk_D_fastidiado_minimax.mp4", 4, 156, 2),
    "talk_D_pensativo": ("D", "cris_v2_talk_D_pensativo2_minimax.mp4", 4, 156, 2),
}


def leer(video: str) -> np.ndarray:
    p = MEDIA / video
    w, h = (int(x) for x in subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
         "-of", "csv=p=0", str(p)], text=True).strip().split(","))
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def leer_interpolado(video: str, ini: int, k: Fraction, n: int) -> np.ndarray:
    with tempfile.TemporaryDirectory() as tmp:
        mkv = interpolar(MEDIA / video, ini, k, Path(tmp))
        w, h = (int(x) for x in subprocess.check_output(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
             "-of", "csv=p=0", str(mkv)], text=True).strip().split(","))
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(mkv), "-frames:v", str(n),
                                       "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)[:n]


def igualar_color(cuadros: list[np.ndarray], ref: np.ndarray, base: list[np.ndarray] | None = None) -> list[np.ndarray]:
    """Ganancia y desplazamiento por canal para que la media y el desvío del ciclo (píxeles opacos) sean los del
    primer cuadro. Una sola corrección para todo el ciclo: no parpadea. `base`: cuadros de los que se mide el clip
    (por defecto todos); en el habla, solo el primero, que es la misma pose que `ref`."""
    def stats(imgs):
        px = np.concatenate([i[..., :3][i[..., 3] > 200].astype(np.float32) for i in imgs])
        return px.mean(0), px.std(0)
    m_c, s_c = stats(base or cuadros)
    m_r, s_r = stats([ref])
    g = s_r / np.maximum(s_c, 1)
    out = []
    for c in cuadros:
        rgb = (c[..., :3].astype(np.float32) - m_c) * g + m_r
        out.append(np.dstack([rgb.clip(0, 255), c[..., 3]]).astype(np.uint8))
    return out


def medidas(rgba: np.ndarray) -> tuple[int, int, float]:
    """(pelo, suela, centro del torso) en px."""
    a = rgba[..., 3] > 128
    ys = np.where(a.any(1))[0]
    top, bot = int(ys.min()), int(ys.max())
    torso = a[top + (bot - top) // 5: top + (bot - top) // 2]
    return top, bot, float(np.where(torso.any(0))[0].mean()) if torso.any() else a.shape[1] / 2


def exportar(nombre: str, imgs: list[np.ndarray], piv_px: tuple[float, float]) -> dict:
    """Recorte único, lados múltiplos de 4, pivote en px; frames sueltos para Unity + hoja y gif de control."""
    cajas = [Image.fromarray(i).getbbox() for i in imgs]
    x0 = min(c[0] for c in cajas) - 8
    y0 = min(c[1] for c in cajas) - 8
    x1 = max(c[2] for c in cajas) + 8
    y1 = max(max(c[3] for c in cajas) + 2, int(piv_px[1]) + 4)
    W, H = x1 - x0, y1 - y0
    W4, H4 = -(-W // 4) * 4, -(-H // 4) * 4
    # relleno arriba y a la derecha: el origen de Unity es abajo-izquierda, el pivote en px no cambia
    x0p, y0p = x0, y0 - (H4 - H)
    out = SALIDA / nombre
    out.mkdir(parents=True, exist_ok=True)
    for viejo in out.glob(f"{nombre}_*.png"):
        viejo.unlink()
    recortes = []
    for k, im in enumerate(imgs):
        lienzo = Image.new("RGBA", (W4, H4), (0, 0, 0, 0))
        pil = Image.fromarray(im)
        lienzo.alpha_composite(pil.crop((max(0, x0p), max(0, y0p), min(pil.width, x0p + W4), min(pil.height, y0p + H4))),
                               (max(0, -x0p), max(0, -y0p)))
        lienzo.save(out / f"{nombre}_{k:02d}.png", optimize=True)
        recortes.append(lienzo)
    px, py = piv_px[0] - x0p, piv_px[1] - y0p
    pivote = [round(px / W4, 5), round((H4 - py) / H4, 5)]
    gris = [Image.alpha_composite(Image.new("RGBA", (W4, H4), (128, 128, 128, 255)), r).convert("RGB")
            .resize((W4 // 2, H4 // 2)) for r in recortes]
    gris[0].save(out / f"{nombre}_preview.gif", save_all=True, append_images=gris[1:], duration=42, loop=0)
    info = {"frames": len(imgs), "tam": [W4, H4], "pivote": pivote}
    (out / "info.json").write_text(json.dumps(info, indent=2))
    print(f"{nombre}: {len(imgs)} frames {W4}x{H4}, pivote {pivote}")
    return info


def generar(d: str, que: set[str]) -> dict:
    video, ini, largo, k = CICLOS[d]
    F = leer(video)
    primero = quitar_verde(F[0])
    top, bot, _ = medidas(primero)
    s = ALTO / (bot - top)
    idle = escalar(primero, s)
    _, suela, cx = medidas(idle)
    res = {}
    if f"idle_{d}" in que:
        if d in IDLE_ANIMADO:
            v, a, n, paso = IDLE_ANIMADO[d]
            G = leer(v)
            t0, b0, _ = medidas(quitar_verde(G[0]))
            s0 = ALTO / (b0 - t0)
            cuadros = [escalar(quitar_verde(f), s0) for f in G[a - 1:a - 1 + n:paso]]
            _, suela0, cx0 = medidas(cuadros[0])
            cuadros = igualar_color(cuadros, idle)
            res[f"idle_{d}"] = {**exportar(f"cris2_idle_{d}", cuadros, (cx0, suela0)), "video": v, "ciclo": [a, a + n - 1], "fps": 24 / paso}
        else:
            res[f"idle_{d}"] = exportar(f"cris2_idle_{d}", [idle], (cx, suela))
    for nombre, (dh, v, a, b, paso, *resto) in HABLA.items():
        fundido = resto[0] if resto else 0   # cuadros extra que funden el último con el primero, para que empalme
        if dh != d or nombre not in que:
            continue
        G = leer(v)
        t0, b0, _ = medidas(quitar_verde(G[0]))
        s0 = ALTO / (b0 - t0)
        cuadros = [escalar(quitar_verde(f), s0) for f in G[a - 1:b:paso]]
        ultimo, primero = cuadros[-1].astype(np.float32), cuadros[0].astype(np.float32)
        for i in range(1, fundido + 1):
            t = i / (fundido + 1)
            cuadros.append(((1 - t) * ultimo + t * primero).round().astype(np.uint8))
        _, suela0, cx0 = medidas(escalar(quitar_verde(G[0]), s0))
        # color: el primer cuadro (la pose quieta) igual al Idle de Unity, que ya pasó por paleta_v2.py
        ref = SALIDA / f"cris2_idle_{d}_cab115/cris2_idle_{d}_cab115_00.png"
        ref_img = np.asarray(Image.open(ref).convert("RGBA")) if ref.exists() else idle
        cuadros = igualar_color(cuadros, ref_img, base=cuadros[:1])
        res[nombre] = {**exportar(f"cris2_{nombre}", cuadros, (cx0, suela0)), "video": v, "ciclo": [a, b], "fps": 24 / paso}
    if f"walk_{d}" in que and largo:
        if k == 1:
            crudos = F[ini - 1:ini - 1 + largo]
        else:
            n = largo * k
            if n.denominator != 1:
                raise ValueError(f"{d}: el ciclo remuestreado ×{k} tiene que dar una cantidad entera de cuadros")
            crudos = leer_interpolado(video, ini, k, int(n))
        cuadros = igualar_color([escalar(quitar_verde(c), s) for c in crudos], idle)
        res[f"walk_{d}"] = {**exportar(f"cris2_walk_{d}", cuadros, (cx, suela)),
                            "video": video, "ciclo": [ini, ini + largo - 1], "k": str(k), "escala": round(s, 4)}
    return res


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("anims", nargs="*", help="walk_D, idle_R… (por defecto todas)")
    args = ap.parse_args()
    todas = {f"{t}_{d}" for d in CICLOS for t in ("idle", "walk")} | set(HABLA)
    que = set(args.anims) or todas
    registro = SALIDA / "registro.json"
    reg = json.loads(registro.read_text()) if registro.exists() else {}
    for d in CICLOS:
        if any(q.endswith(f"_{d}") or HABLA.get(q, ("",))[0] == d for q in que):
            reg.update(generar(d, que))
    registro.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

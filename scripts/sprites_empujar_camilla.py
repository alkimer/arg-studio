#!/usr/bin/env python3
"""Sprites de Cristian empujando la camilla, sacados de un video con fondo verde.

1. Croma: quita el verde (y la sombra verde oscura del piso) y despilla los bordes.
2. Normaliza: en el video la camilla se aleja de cámara y se achica; cada cuadro se escala para que el extremo
   delantero de la camilla mida siempre lo mismo, y se ancla en la rueda delantera derecha. Así la camilla
   queda quieta dentro del sprite y la caminata la hace Adventure Creator.
3. Separa dos capas, porque en el juego no se dibujan igual:
   - Cristian, que va en el jugador (material iluminado, como el resto de sus sprites);
   - la camilla, que va en la camilla de la escena (material sin iluminación) y se escala aparte.
   Es camilla lo que tiene dominante verde; las manos sobre la manija quedan en la capa de Cristian.
4. Ajusta el color de cada capa a su referencia del juego (media y desvío en Lab): la camilla a
   camilla-der-1.png y Cristian a su idle de perfil.
5. Exporta los cuadros 1..122 de las dos capas (en el 123 Cristian desaparece por un error del video) y el
   audio normalizado hasta el error. Imprime los pivotes que usa Unity.

    python3 scripts/sprites_empujar_camilla.py ~/Downloads/podes_dejar_todo_con_fondo_3ab09a25_1080p.mp4
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage
from skimage import color

UNITY = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026"
SALIDA_CRISTIAN = UNITY / "Characters/Tocho/Sprites/Animaciones/tocho_empujar_camilla"
SALIDA_CAMILLA = UNITY / "Scenes/Visuals/Morgue/camilla-empuje"
SALIDA_SFX = UNITY / "Audio/SFX/empujar_camilla.wav"
REF_CAMILLA = UNITY / "Scenes/Visuals/Morgue/camilla-der-1.png"
REF_CRISTIAN = UNITY / "Characters/Tocho/Sprites/Animaciones/tocho_idle_side/tocho_idle_right.png"
ULTIMO = 122                       # último cuadro con Cristian
H_REF = 311.0                      # alto del extremo delantero de la camilla en el cuadro 1 (px)
LIENZO, ANCLA = (1240, 1000), (1120, 960)
PIES = (354, 940)                  # pivote de Cristian en el lienzo: el promedio de sus pies al empujar
MANIJA = (590, 495)                # pivote de la camilla: donde la agarran las manos
AGARRA = 24                        # cuadros 0..23: se acomoda y agarra; desde el 24 empuja
CICLO = (60, 96)                   # 60 y 96 tienen la misma pose (la mejor coincidencia): un ciclo de pasos que se repite una vez


def croma(rgb: np.ndarray) -> np.ndarray:
    r, g, b = (rgb[..., i].astype(float) for i in range(3))
    verdor = g - np.maximum(r, b)
    a = np.clip((60 - verdor) / 30, 0, 1)
    lab, n = ndimage.label(a > 0.5)
    if n:
        tam = ndimage.sum(np.ones_like(a), lab, range(1, n + 1))
        a *= ndimage.binary_dilation(np.isin(lab, 1 + np.where(tam > 400)[0]), iterations=3)
    borde = (a < 0.99) | ndimage.binary_dilation(a < 0.5, iterations=2)
    g = np.where(borde, np.minimum(g, np.maximum(r, b) + 4), g)
    return np.dstack([r, g, b, a * 255]).clip(0, 255).astype("uint8")


def extremo_delantero(rgba: np.ndarray) -> tuple[int, int, int]:
    """Borde derecho de la camilla, y alto y piso de sus últimas 40 columnas."""
    m = rgba[..., 3] > 128
    x = np.where(m.any(0))[0].max()
    filas = np.where(m[:, x - 40:x + 1].any(1))[0]
    return x, filas.max() - filas.min(), filas.max()


def manija(mascara: np.ndarray) -> tuple[int, int]:
    """Punta de arriba de la manija: el extremo izquierdo de la camilla, que es donde la agarran las manos."""
    ys, xs = np.nonzero(mascara)
    x0 = xs.min()
    return x0, np.nonzero(mascara[:, x0:x0 + 25].any(1))[0].min()


def registro(a: np.ndarray, b: np.ndarray, radio: int = 24) -> tuple[int, int]:
    """Corrimiento (dx, dy) en px que hay que aplicarle a la silueta b para que calce con la a (a la mitad de resolución)."""
    a, b = (a[::2, ::2, 3] > 60).astype(np.float32), (b[::2, ::2, 3] > 60).astype(np.float32)
    mejor = (-1.0, 0, 0)
    for dy in range(-radio // 2, radio // 2 + 1):
        bb = np.roll(b, dy, 0)
        for dx in range(-radio // 2, radio // 2 + 1):
            c = np.roll(bb, dx, 1)
            inter = (a * c).sum()
            mejor = max(mejor, (inter / (a.sum() + c.sum() - inter), dx * 2, dy * 2))
    return mejor[1], mejor[2]


def mascara_camilla(rgba: np.ndarray, anterior: np.ndarray | None) -> np.ndarray:
    """Lo verde conectado más grande; si hay cuadro anterior, solo cerca de donde estaba la camilla."""
    a = rgba.astype(int)
    opaco = a[..., 3] > 128
    verde = opaco & (a[..., 0] < a[..., 1] - 4)
    if anterior is not None:          # seguimiento: evita que la camilla se coma el traje de Cristian
        verde &= ndimage.binary_dilation(anterior, iterations=12)
    lab, n = ndimage.label(ndimage.binary_closing(verde, iterations=2))
    mayor = 1 + np.argmax(ndimage.sum(verde, lab, range(1, n + 1)))
    return ndimage.binary_dilation(lab == mayor, iterations=2) & (a[..., 3] > 0)


def estadisticas(rgba: np.ndarray, mascara: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    lab = color.rgb2lab(rgba[..., :3] / 255.0)[mascara & (rgba[..., 3] > 200)]
    return lab.mean(0), lab.std(0)


def transferir(rgba: np.ndarray, origen, destino) -> np.ndarray:
    (mo, so), (md, sd) = origen, destino
    k = np.clip(sd / so, 0.75, 1.35)
    lab = color.rgb2lab(rgba[..., :3] / 255.0)
    lab = (lab - mo) * k + md
    rgb = np.clip(color.lab2rgb(lab) * 255, 0, 255)
    return np.dstack([rgb, rgba[..., 3]]).astype("uint8")


def recortar(capas: list[np.ndarray], pivote: tuple[int, int], margen: int = 6):
    union = np.zeros(capas[0].shape[:2], bool)
    for c in capas:
        union |= c[..., 3] > 0
    ys, xs = np.where(union)
    x0, y0 = max(xs.min() - margen, 0), max(ys.min() - margen, 0)
    x1, y1 = xs.max() + margen, ys.max() + margen
    # lados múltiplos de 4 (se agrega arriba y a la derecha): si no, Unity no comprime y cada cuadro va entero a la GPU
    w, h = (x1 - x0 + 3) // 4 * 4, (y1 - y0 + 3) // 4 * 4
    x1, y0 = x0 + w, y1 - h
    piv = ((pivote[0] - x0) / w, (y1 - pivote[1]) / h)
    # el margen puede pasarse del lienzo (arriba, abajo o a la derecha): se completa con transparente
    rellenar = lambda c: np.pad(c, ((max(-y0, 0), max(y1 - c.shape[0], 0)), (0, max(x1 - c.shape[1], 0)), (0, 0)))
    return [rellenar(c)[max(y0, 0):max(y0, 0) + h, x0:x1] for c in capas], piv, (w, h)


def main(video: str) -> None:
    tmp = Path(tempfile.mkdtemp())
    subprocess.run(["ffmpeg", "-v", "error", "-i", video, str(tmp / "f_%03d.png")], check=True)
    cuadros = {f: croma(np.array(Image.open(tmp / f"f_{f:03d}.png").convert("RGB"))) for f in range(1, ULTIMO + 1)}
    med = {f: extremo_delantero(c) for f, c in cuadros.items()}
    fs = np.array(sorted(med))
    alto = np.polyfit(fs, [med[f][1] for f in fs], 3)      # suavizado: las ruedas giran y hacen saltar el borde
    piso = np.polyfit(fs, [med[f][2] for f in fs], 3)
    cristian, camilla, manijas = [], [], []
    m = None
    for f in sorted(cuadros):
        s = H_REF / np.polyval(alto, f)
        im = Image.fromarray(cuadros[f], "RGBA")
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        lienzo = Image.new("RGBA", LIENZO, (0, 0, 0, 0))
        lienzo.paste(im, (round(ANCLA[0] - med[f][0] * s), round(ANCLA[1] - np.polyval(piso, f) * s)), im)
        a = np.array(lienzo)
        m = mascara_camilla(a, m)
        manijas.append(manija(m))
        cam, cri = a.copy(), a.copy()
        cam[..., 3] = np.where(m, a[..., 3], 0)
        cri[..., 3] = np.where(m, 0, a[..., 3])
        lab, n = ndimage.label(cri[..., 3] > 40)           # sacar motas del piso sueltas: queda el cuerpo
        if n:
            tam = ndimage.sum(np.ones(lab.shape), lab, range(1, n + 1))
            cuerpo = ndimage.binary_dilation(np.isin(lab, 1 + np.where(tam > 3000)[0]), iterations=2)
            cri[..., 3] = np.where(cuerpo, cri[..., 3], 0)
        camilla.append(cam); cristian.append(cri)
    # color: se mide en el primer cuadro y se aplica igual a todos, para que no parpadee
    ref = np.array(Image.open(REF_CAMILLA).convert("RGBA"))
    t_cam = (estadisticas(camilla[0], camilla[0][..., 3] > 0), estadisticas(ref, ref[..., 3] > 0))
    ref = np.array(Image.open(REF_CRISTIAN).convert("RGBA"))
    t_cri = (estadisticas(cristian[0], cristian[0][..., 3] > 0), estadisticas(ref, ref[..., 3] > 0))
    camilla = [transferir(c, *t_cam) for c in camilla]
    cristian = [transferir(c, *t_cri) for c in cristian]
    # En el juego el recorrido es más largo que en el video (la camilla es más grande que en el video respecto de
    # Cristian). Cristian repite un ciclo de pasos; la camilla no, se estira sobre todo el recorrido, porque al
    # avanzar gira y un salto atrás se notaría. Para que las manos sigan sobre la manija, cada cuadro de Cristian
    # se corre lo que se movió la manija entre su cuadro del video y el de la camilla.
    seq_cri = list(range(AGARRA)) + list(range(AGARRA, CICLO[1])) + list(range(CICLO[0], ULTIMO))
    n_emp = len(seq_cri) - AGARRA
    seq_cam = list(range(AGARRA)) + [round(AGARRA + k * (ULTIMO - 1 - AGARRA) / (n_emp - 1)) for k in range(n_emp)]
    # La manija se mide en la máscara de la camilla de cada cuadro y se suaviza. Antes se usaba una recta por el
    # color de piel de las manos, que se mueven con cada paso: en el empalme del ciclo metía un salto de ~70 px.
    fm = np.arange(AGARRA, ULTIMO)
    hx, hy = np.array([manijas[f][0] for f in fm], float), np.array([manijas[f][1] for f in fm], float)
    mx = np.polyfit(fm, hx, 2)
    bien = np.abs(hy - ndimage.median_filter(hy, 9)) < 12    # la punta a veces se pierde contra la sábana
    my = np.polyfit(fm[bien], hy[bien], 1)
    def correr(img, dx, dy):
        out = np.zeros_like(img)
        dx, dy = int(round(dx)), int(round(dy))
        h, w = img.shape[:2]
        out[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = img[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]
        return out
    cristian = [cristian[c] if c == g else correr(cristian[c], np.polyval(mx, g) - np.polyval(mx, c), np.polyval(my, g) - np.polyval(my, c))
                for c, g in zip(seq_cri, seq_cam)]
    camilla = [camilla[g] for g in seq_cam]
    # Las dos poses del empalme no son idénticas: se alinean las siluetas y todo lo que sigue se corre para que
    # el paso del empalme sea como el de los cuadros vecinos (si no, Cristian salta a mitad de camino).
    e = CICLO[1]
    vecinos = np.mean([registro(cristian[i - 1], cristian[i]) for i in (e - 2, e - 1, e + 1, e + 2)], 0)
    dx, dy = np.array(registro(cristian[e - 1], cristian[e])) - vecinos
    cristian = cristian[:e] + [correr(c, dx, dy) for c in cristian[e:]]
    print(f"empalme en el cuadro {e}: corrido {dx:+.0f}, {dy:+.0f} px")
    print("cuadros", len(cristian), "(agarrar", AGARRA, "+ empujar", n_emp, ")")
    cristian, piv_cri, tam_cri = recortar(cristian, PIES)
    camilla, piv_cam, tam_cam = recortar(camilla, MANIJA)
    SALIDA_CRISTIAN.mkdir(parents=True, exist_ok=True); SALIDA_CAMILLA.mkdir(parents=True, exist_ok=True)
    for i, (cri, cam) in enumerate(zip(cristian, camilla)):
        Image.fromarray(cri, "RGBA").save(SALIDA_CRISTIAN / f"tocho_empujar_camilla_{i:03d}.png")
        Image.fromarray(cam, "RGBA").save(SALIDA_CAMILLA / f"camilla-empuje_{i:03d}.png")
    # audio hasta el error, normalizado a -3 dB
    wav = tmp / "a.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-ac", "1", "-ar", "44100", str(wav)], check=True)
    with wave.open(str(wav)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    # el mismo ciclo que repite Cristian, con un fundido corto en la unión
    t = lambda f: int(44100 * f / 24)
    a1, a2 = x[: t(CICLO[1])], x[t(CICLO[0]): t(ULTIMO)]
    fun = t(2)
    a1[-fun:] *= np.linspace(1, 0, fun); a2[:fun] *= np.linspace(0, 1, fun)
    x = np.concatenate([a1[:-fun], a1[-fun:] + a2[:fun], a2[fun:]])
    x *= 0.7 / np.abs(x).max()
    x[-4410:] *= np.linspace(1, 0, 4410)
    with wave.open(str(SALIDA_SFX), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    print("cristian", tam_cri, "pivote", np.round(piv_cri, 4))
    print("camilla ", tam_cam, "pivote", np.round(piv_cam, 4))


if __name__ == "__main__":
    main(sys.argv[1])

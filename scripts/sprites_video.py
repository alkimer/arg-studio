#!/usr/bin/env python3
"""Sprites de Cristian (npc_tocho) a partir de los videos sobre verde.

Lee los cuadros directo de los videos con ffmpeg —solo los que usa cada ciclo— y deja, por
animación, lo mismo que espera el visor:

    <anim>/<anim>_sheet.png            hoja en grilla
    <anim>/<anim>_preview.gif          vista previa sobre gris, a mitad de tamaño
    <anim>/<anim>_sheet_frames/        frames sueltos + frames.json

El método, el mismo para todas:

  · **verde → alfa** por dominancia del verde (g − max(r, b)), con despill.
  · **escala común**: cada video encuadra a Cristian a un tamaño algo distinto. Se reescala
    cada uno para que ojos y cuello queden a la misma altura sobre los pies que en tocho_idle,
    que es la referencia.
    La altura total no sirve de medida: la zancada y el pelo la mueven.
  · **una sola caja de recorte** para todo el ciclo: el personaje no salta dentro de la celda.
  · **24 fps**: todos los cuadros del video, que no tiene más (2026-10-22; antes se usaba uno de cada dos).
  · Las direcciones hacia la izquierda sin video propio son el **espejo** de las de la derecha.

    python3 scripts/sprites_video.py                       # todas
    python3 scripts/sprites_video.py tocho_idle
    python3 scripts/sprites_video.py --registrar           # además actualiza gdd/animaciones.json
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
from datetime import date
from fractions import Fraction
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

REPO = Path(__file__).resolve().parent.parent
MEDIA = Path.home() / "Documents/BlenderProjects/cris_walk_media"
SALIDA = REPO / "output/personajes/npc_tocho/animaciones"
ANIMACIONES = REPO / "gdd/animaciones.json"

PASO = 1                 # todos los cuadros: 24 fps, el máximo que dan los videos
LO, HI = 18, 48          # verde dominante: d <= LO opaco, d >= HI transparente
MARGEN = 8

# nombre: (video, primer cuadro 1-based, largo en cuadros, dirección, escala, columnas[, remuestreo])
# Inicio y largo salen de buscar el par de cuadros más parecido a un ciclo de distancia
# (dos pasos) y de revisar la costura a ojo.
CICLOS = {
    # ×0.646: Cristian mide ~1110 px de pies a pelo, la altura de las hojas anteriores (a ×1 la hoja pesaba 50 MB)
    "tocho_idle": ("cris_idle.mp4", 1, 144, "S", 0.646, 9),
    # Videos del 2026-10-22. Escala = cuello sobre los pies medido contra tocho_idle (1489 px a ×1),
    # alineando por el pie de apoyo del cuadro de paso. down_right y right, un 1,5% menos: ojos y hombros
    # quedaban más altos que en el idle
    # Video nuevo (2026-10-23, reemplaza a cris_walking_down.mp4): 1920x1080, Cristian más chico en cuadro;
    # escala por la altura de pies a pelo contra el down anterior (991 px a ×1 vs ~1120 px ya escalado).
    # El video tiene cortes (Cristian salta de lugar en los cuadros 33, 61 y 117): el loop sale del tramo
    # continuo 61–116
    # ×37/29 y up ×15/14 (2026-10-26): con el factor vertical de AC en 0,15 (antes 0,207) el cuerpo avanza menos en
    # vertical por cambio de sprite; sin remuestrear patinaban un 28% (medido en Play). Con eso arriba y abajo dan
    # casi los mismos pasos por metro que de costado
    "tocho_walk_down": ("cris_walking_down_2.mp4", 70, 29, "S", 1.130, 6, Fraction(37, 29)),
    # Remuestreo (2026-10-23): AC mueve al personaje un tramo fijo por cada cambio de sprite ("Only move when
    # sprite changes"). Si el pie del video avanza por cuadro más o menos que ese tramo, patina sin importar la
    # velocidad de la animación. En down_right y up_right el pie avanza un 50% de más por cuadro y en up un 32%
    # de menos (medido en Play): se interpola el video a 36 o 18 fps y el ciclo queda con más o menos cuadros
    "tocho_walk_down_right": ("cris_walking_down_right.mp4", 87, 32, "SE", 0.675, 6, 1.5),
    # Prueba (2026-10-26): video nuevo de abajo-derecha. Se pidió girado ~12° de frente, pero salió en tres cuartos
    # (el pie apoyado se desliza a ~17° de la horizontal, como en down_right). Misma altura en cuadro que down_right.
    # ×5/4: sin remuestreo el pie avanzaba un 28% de más por cuadro (medido en Play)
    "tocho_walk_down_right_12": ("cris_walking_down_right_12.mp4", 85, 32, "SE", 0.675, 8, Fraction(5, 4)),
    "tocho_walk_right": ("cris_walking_right.mp4", 67, 36, "E", 0.693, 6),
    "tocho_walk_up_right": ("cris_walking_up_right.mp4", 51, 32, "NE", 0.685, 6, 1.5),
    "tocho_walk_up": ("cris_walking_up.mp4", 176, 28, "N", 0.643, 6, Fraction(15, 14)),
    # Video propio (2026-10-22, reemplaza al espejo de down_right): Cristian no es simétrico. Escala por
    # la altura de pies a pelo contra down_right (1676 vs 1687 px)
    "tocho_walk_down_left": ("cris_walking_down_left.mp4", 13, 36, "SW", 0.680, 6),
}
ESPEJOS: dict[str, tuple[str, str]] = {
    "tocho_walk_left": ("tocho_walk_right", "W"),
    "tocho_walk_up_left": ("tocho_walk_up_right", "NW"),
}
NOTA_EXTRA = {
    "tocho_idle": "Parado con los brazos al costado → se acomoda el saco → brazos cruzados → manos en los "
                  "bolsillos → vuelve a parado. El último cuadro casi coincide con el primero (unos pocos px "
                  "de diferencia en manos y pies), así que el loop empalma.",
}


# ───────────────────────────────────────────────────────────── video
def cuadros_video(video: Path, numeros: list[int]) -> list[np.ndarray]:
    """Los cuadros pedidos (1-based) como RGB, decodificando solo esos."""
    if len(numeros) > 24:      # un select con más de ~100 eq() hace fallar a ffmpeg
        return [c for k in range(0, len(numeros), 24) for c in cuadros_video(video, numeros[k:k + 24])]
    w, h = (int(x) for x in subprocess.check_output(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=width,height", "-of", "csv=p=0", str(video)], text=True).strip().split(","))
    filtro = "select='" + "+".join(f"eq(n\\,{n - 1})" for n in numeros) + "'"
    crudo = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(video), "-vf", filtro, "-fps_mode", "passthrough",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
    tam = w * h * 3
    if len(crudo) != tam * len(numeros):
        raise RuntimeError(f"{video.name}: se pidieron {len(numeros)} cuadros y llegaron {len(crudo) // tam}")
    return [np.frombuffer(crudo[i * tam:(i + 1) * tam], np.uint8).reshape(h, w, 3) for i in range(len(numeros))]


# ───────────────────────────────────────────────────────────── imagen
def quitar_verde(rgb: np.ndarray) -> np.ndarray:
    a = rgb.astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    d = g - np.maximum(r, b)
    alfa = np.clip(1 - (d - LO) / (HI - LO), 0, 1)
    alfa[alfa < 0.04] = 0
    g2 = np.minimum(g, np.maximum(r, b) + 4)      # despill: el verde no supera al mayor de rojo/azul
    return np.dstack([r, g2, b, alfa * 255]).clip(0, 255).astype(np.uint8)


def escalar(rgba: np.ndarray, s: float) -> np.ndarray:
    """Con alfa premultiplicado: el borde no arrastra el color del fondo quitado."""
    if s == 1:
        return rgba
    im = Image.fromarray(rgba)
    tam = (round(im.width * s), round(im.height * s))
    return np.asarray(im.convert("RGBa").resize(tam, Image.LANCZOS).convert("RGBA"))


def recortar_ciclo(imgs: list[np.ndarray]) -> tuple[list[Image.Image], list[int]]:
    """Una sola caja para todo el ciclo, con los pies casi en el borde de abajo."""
    cajas = [Image.fromarray(i).getbbox() for i in imgs]
    alto, ancho = imgs[0].shape[:2]
    x0 = max(0, min(c[0] for c in cajas) - MARGEN)
    y0 = max(0, min(c[1] for c in cajas) - MARGEN)
    x1 = min(ancho, max(c[2] for c in cajas) + MARGEN)
    y1 = min(alto, max(c[3] for c in cajas) + 2)
    return [Image.fromarray(i).crop((x0, y0, x1, y1)) for i in imgs], [x0, y0, x1, y1]


# ───────────────────────────────────────────────────────────── salida
def guardar(nombre: str, recortes: list[Image.Image], columnas: int) -> dict:
    out = SALIDA / nombre
    carpeta = out / f"{nombre}_sheet_frames"
    carpeta.mkdir(parents=True, exist_ok=True)
    W, H = recortes[0].size
    filas = (len(recortes) + columnas - 1) // columnas
    hoja = Image.new("RGBA", (W * columnas, H * filas), (0, 0, 0, 0))
    frames = []
    for k, im in enumerate(recortes):
        x, y = (k % columnas) * W, (k // columnas) * H
        hoja.paste(im, (x, y))
        im.save(carpeta / f"frame_{k:02d}.png", optimize=True)
        frames.append({"archivo": f"frame_{k:02d}.png", "x": x, "y": y, "ancho": W, "alto": H})
    for viejo in carpeta.glob("frame_*.png"):     # si antes hubo más frames, que no queden sueltos
        if int(viejo.stem[6:]) >= len(recortes):
            viejo.unlink()
    hoja.save(out / f"{nombre}_sheet.png", optimize=True)
    gris = [Image.alpha_composite(Image.new("RGBA", (W, H), (128, 128, 128, 255)), im)
            .convert("RGB").resize((W // 2, H // 2)) for im in recortes]
    gris[0].save(out / f"{nombre}_preview.gif", save_all=True, append_images=gris[1:],
                 duration=round(1000 * PASO / 24), loop=0)
    rel = lambda p: str(p.relative_to(REPO)) if p.is_relative_to(REPO) else str(p)
    (carpeta / "frames.json").write_text(json.dumps(
        {"hoja": rel(out / f"{nombre}_sheet.png"), "carpeta": rel(carpeta), "modo": "grilla",
         "n_frames": len(recortes), "tam_frame": [W, H], "uniforme": True, "margen": 0,
         "hoja_tam": list(hoja.size), "frames": frames}, indent=2, ensure_ascii=False))
    print(f"{nombre}: {len(recortes)} frames de {W}x{H} · hoja {hoja.size[0]}x{hoja.size[1]} "
          f"({columnas}x{filas})")
    return {"frames": len(recortes), "filas": filas, "columnas": columnas}


def interpolar(video: Path, ini: int, k: Fraction, destino: Path) -> Path:
    """El video desde el cuadro ini (1-based) a 24·k fps, con cuadros intermedios por compensación de movimiento
    (ffmpeg minterpolate). Se recorta antes de interpolar: así el primer cuadro del ciclo cae siempre en un cuadro
    del video interpolado, sea cual sea k."""
    fps = 24 * k
    salida = destino / f"{video.stem}_x{k.numerator}-{k.denominator}.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-vf",
                    f"trim=start_frame={ini - 1},setpts=PTS-STARTPTS,"
                    f"minterpolate=fps={fps.numerator}/{fps.denominator}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1",
                    "-c:v", "ffv1", str(salida)], check=True)
    return salida


def generar_ciclo(nombre: str) -> dict:
    video, ini, largo, direccion, esc, columnas, *resto = CICLOS[nombre]
    k = resto[0] if resto else 1
    if k == 1:
        crudos = cuadros_video(MEDIA / video, list(range(ini, ini + largo, PASO)))
    else:
        k = Fraction(k)
        n = largo * k
        if n != int(n):
            raise ValueError(f"{nombre}: con remuestreo ×{k} el ciclo tiene que dar una cantidad entera de cuadros")
        with tempfile.TemporaryDirectory() as tmp:
            crudos = cuadros_video(interpolar(MEDIA / video, ini, k, Path(tmp)), list(range(1, int(n) + 1, PASO)))
    alto, ancho = crudos[0].shape[:2]
    imgs = [escalar(quitar_verde(c), esc) for c in crudos]
    recortes, caja = recortar_ciclo(imgs)
    return {**guardar(nombre, recortes, columnas), "video": video, "cuadros": [ini, ini + largo - 1],
            "recorte": caja, "dir": direccion, "escala": esc, "res": f"{ancho}x{alto}", "remuestreo": str(k)}


def generar_espejo(nombre: str) -> dict:
    src, direccion = ESPEJOS[nombre]
    carpeta = SALIDA / src / f"{src}_sheet_frames"
    js = json.loads((carpeta / "frames.json").read_text())
    recortes = [ImageOps.mirror(Image.open(carpeta / f["archivo"]).convert("RGBA")) for f in js["frames"]]
    video, _, _, _, esc, columnas, *_ = CICLOS[src]
    return {**guardar(nombre, recortes, columnas), "video": video, "espejo_de": src, "dir": direccion, "escala": esc}


# ───────────────────────────────────────────────────────────── registro
def nota(nombre: str, i: dict) -> str:
    pivot = "Pivot en Unity: abajo al centro (0.5, 0)."
    if "espejo_de" in i:
        return (f"Espejo horizontal de {i['espejo_de']}: mismos {i['frames']} cuadros, volteados "
                f"(ya reescalados ×{i['escala']:.3f}). Ojo: el espejo invierte los detalles asimétricos "
                f"(corbata, roturas del pantalón y del saco). {pivot}")
    a, b = i["cuadros"]
    largo = b - a + 1
    seg = str(round(largo / 24, 2)).replace(".", ",")
    extra = NOTA_EXTRA.get(nombre)
    tramo = (f"Idle completo de {i['video']} (24 fps, {i['res']}): cuadros {a}–{b} ({seg} s)" if extra else
             f"Loop sacado de {i['video']} (24 fps, {i['res']}): cuadros {a}–{b} del video "
             f"({largo} cuadros = {seg} s, el {b + 1} empalma con el {a})")
    paso = "todos" if PASO == 1 else "uno de cada dos"
    return (f"{tramo}, {paso} → {i['frames']} sprites a {24 // PASO} fps. {extra + ' ' if extra else ''}"
            f"Fondo verde quitado. Mismo recorte en todos (no se recentra cada frame, para que no tiemble). "
            + (f"Reescalado ×{i['escala']:.3f} (unos 1110 px de pies a pelo). Es la referencia de escala de las "
             f"animaciones de Cristian. " if nombre == "tocho_idle" else
             f"Reescalado ×{i['escala']:.3f} para quedar a la misma escala que tocho_idle "
             f"(ojos y cuello a la misma altura sobre los pies). ")
            + f"Recorte en el video ya escalado: {i['recorte']}. "
            + (f"Remuestreado ×{i['remuestreo']} con interpolación de movimiento (ffmpeg minterpolate): "
               f"{i['frames']} sprites en el mismo ciclo, para que el pie avance por cuadro lo mismo que AC mueve "
               f"al personaje por cambio de sprite. " if i.get("remuestreo", "1") != "1" else "")
            + pivot)


def registrar(info: dict[str, dict]) -> None:
    reg = json.loads(ANIMACIONES.read_text()) if ANIMACIONES.exists() else {}
    hoy = date.today().isoformat()
    for nombre, i in info.items():
        base = {"animacion": nombre, "estado": "traje roto", "direccion": i["dir"], "frames": i["frames"],
                "fps": 24 // PASO, "loop": True, "fecha": hoy, "origen": i["video"]}
        rel = f"{SALIDA.relative_to(REPO)}/{nombre}/{nombre}"
        # se conservan los campos que no son de este script, como los comentarios del visor
        reg[f"{rel}_sheet.png"] = {**reg.get(f"{rel}_sheet.png", {}), **base,
                                   "columnas": i["columnas"], "filas": i["filas"], "notas": nota(nombre, i)}
        reg[f"{rel}_preview.gif"] = {**reg.get(f"{rel}_preview.gif", {}), **base, "columnas": "", "filas": "",
                                     "notas": "Vista previa del loop sobre gris, a mitad de tamaño."}
    ANIMACIONES.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n")
    print(f"registradas {len(info)} animaciones en {ANIMACIONES.relative_to(REPO)}")


def main() -> None:
    global SALIDA
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("animaciones", nargs="*", help=f"por defecto todas: {', '.join([*CICLOS, *ESPEJOS])}")
    ap.add_argument("--registrar", action="store_true", help="actualiza gdd/animaciones.json")
    ap.add_argument("--salida", type=Path, help="otra carpeta de salida (para probar sin pisar las hojas)")
    args = ap.parse_args()
    if args.salida:
        SALIDA = args.salida.resolve()
    pedidas = args.animaciones or [*CICLOS, *ESPEJOS]
    desconocidas = [n for n in pedidas if n not in CICLOS and n not in ESPEJOS]
    if desconocidas:
        ap.error(f"no conozco {', '.join(desconocidas)}")
    # un espejo necesita su original ya generado: los ciclos van primero
    info = {n: generar_ciclo(n) for n in pedidas if n in CICLOS}
    info |= {n: generar_espejo(n) for n in pedidas if n in ESPEJOS}
    if args.registrar:
        if args.salida:
            ap.error("--registrar con --salida apuntaría el registro a hojas de prueba")
        registrar(info)


if __name__ == "__main__":
    main()

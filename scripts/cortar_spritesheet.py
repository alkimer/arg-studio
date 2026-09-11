#!/usr/bin/env python3
"""Corta una hoja de sprites en frames sueltos.

Dos modos:

  · **grilla** — la hoja está en celdas regulares de columnas × filas. Es lo que
    entrega Midjourney cuando le pedís una tira, y lo que declara la ficha de la
    animación en el visor.
  · **auto** — no hay grilla: los sprites están sueltos sobre fondo transparente
    (o sobre un color plano). Se detectan por componentes conexas del canal alfa,
    igual que haría `cv2.connectedComponentsWithStats`, con `scipy.ndimage.label`.

Los frames salen **todos del mismo tamaño y alineados por los pies**, que es lo
que hace que un ciclo de caminata no tiemble al reproducirse. Un recorte ajustado
a cada sprite se ve bien de a uno y salta cuando lo animás.

    python3 scripts/cortar_spritesheet.py hoja.png --modo grilla --columnas 8 --filas 2
    python3 scripts/cortar_spritesheet.py hoja.png --modo auto
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

REPO = Path(__file__).resolve().parent.parent


# ───────────────────────────────────────────────────────────── máscara
def cargar(p: Path) -> np.ndarray:
    return np.array(Image.open(p).convert("RGBA"))


def mascara_contenido(img: np.ndarray, tol: int = 12) -> np.ndarray:
    """Qué píxeles son sprite y cuáles son fondo.

    Si la hoja tiene transparencia, el alfa lo dice y no hay nada que adivinar.
    Si vino sobre un color plano —el gris de Midjourney, por ejemplo— se toma el
    color de las cuatro esquinas como fondo.
    """
    alfa = img[:, :, 3]
    if alfa.min() < 250:
        return alfa > 20
    esquinas = np.array([img[0, 0, :3], img[0, -1, :3], img[-1, 0, :3], img[-1, -1, :3]])
    fondo = np.median(esquinas, axis=0)
    dist = np.abs(img[:, :, :3].astype(np.int16) - fondo.astype(np.int16)).sum(axis=2)
    return dist > tol * 3


# ───────────────────────────────────────────────────────────── cajas
def cajas_grilla(alto: int, ancho: int, columnas: int, filas: int) -> list[tuple]:
    if columnas < 1 or filas < 1:
        raise ValueError("columnas y filas tienen que ser 1 o más")
    if ancho % columnas or alto % filas:
        # No es fatal —se recorta igual— pero es EL error que después aparece como
        # un sprite corrido en Unity, así que se avisa fuerte.
        print(f"  ⚠ {ancho}×{alto} no se divide exacto en {columnas}×{filas}: "
              f"cada celda queda de {ancho // columnas}×{alto // filas} y sobran "
              f"{ancho % columnas}px a la derecha y {alto % filas}px abajo", file=sys.stderr)
    cw, ch = ancho // columnas, alto // filas
    return [(c * cw, f * ch, cw, ch) for f in range(filas) for c in range(columnas)]


def cajas_auto(mask: np.ndarray, min_area: int, juntar: int) -> list[tuple]:
    """Una caja por sprite. `juntar` dilata antes de etiquetar, para que un brazo
    separado o un píxel suelto por el antialias no cuenten como sprites aparte."""
    m = ndimage.binary_dilation(mask, iterations=juntar) if juntar else mask
    etiquetas, n = ndimage.label(m, structure=np.ones((3, 3)))   # 8-conectividad
    if not n:
        return []
    cajas = []
    for y, x in ndimage.find_objects(etiquetas):
        w, h = x.stop - x.start, y.stop - y.start
        # El área se mide sobre la máscara REAL, no sobre la dilatada: si no, el
        # umbral de ruido cambia según cuánto dilatamos.
        if int(mask[y, x].sum()) < min_area:
            continue
        cajas.append((x.start, y.start, w, h))
    return cajas


def ordenar_por_filas(cajas: list[tuple], tolerancia: float = 0.5) -> list[tuple]:
    """Orden de lectura: fila por fila, y dentro de cada fila de izquierda a derecha.
    Dos sprites son de la misma fila si se solapan verticalmente."""
    if not cajas:
        return []
    restantes = sorted(cajas, key=lambda c: c[1])
    salida = []
    while restantes:
        x, y, w, h = restantes[0]
        limite = y + h * tolerancia
        fila = [c for c in restantes if c[1] <= limite]
        salida.extend(sorted(fila, key=lambda c: c[0]))
        restantes = [c for c in restantes if c not in fila]
    return salida


# ───────────────────────────────────────────────────────────── recorte
def recortar(img: np.ndarray, cajas: list[tuple], uniforme: bool,
             margen: int) -> tuple[list[np.ndarray], tuple[int, int]]:
    """Devuelve los frames y el tamaño común. Uniforme = todos del mismo lienzo,
    centrados en horizontal y **apoyados abajo**: los pies quedan a la misma altura."""
    if not cajas:
        return [], (0, 0)
    if not uniforme:
        return [img[y:y + h, x:x + w] for x, y, w, h in cajas], (0, 0)

    fw = max(w for _x, _y, w, _h in cajas) + margen * 2
    fh = max(h for _x, _y, _w, h in cajas) + margen * 2
    frames = []
    for x, y, w, h in cajas:
        lienzo = np.zeros((fh, fw, 4), dtype=img.dtype)
        dx = (fw - w) // 2
        dy = fh - margen - h
        lienzo[dy:dy + h, dx:dx + w] = img[y:y + h, x:x + w]
        frames.append(lienzo)
    return frames, (fw, fh)


def cortar(hoja: Path, salida: Path | None = None, modo: str = "auto",
           columnas: int = 0, filas: int = 0, margen: int = 2,
           min_area: int = 60, juntar: int = 2, uniforme: bool = True,
           descartar_vacios: bool = True) -> dict:
    img = cargar(hoja)
    alto, ancho = img.shape[:2]
    mask = mascara_contenido(img)

    if modo == "grilla":
        cajas = cajas_grilla(alto, ancho, columnas, filas)
        if descartar_vacios:
            # Una tira de 8×2 con 13 frames deja 3 celdas vacías: no son frames.
            cajas = [c for c in cajas
                     if mask[c[1]:c[1] + c[3], c[0]:c[0] + c[2]].sum() >= min_area]
    elif modo == "auto":
        cajas = ordenar_por_filas(cajas_auto(mask, min_area, juntar))
    else:
        raise ValueError(f"modo desconocido: {modo!r} (auto | grilla)")

    if not cajas:
        raise ValueError("no encontré ningún sprite: probá el modo grilla, "
                         "o bajá --min-area si los sprites son chicos")

    frames, tam = recortar(img, cajas, uniforme, margen)
    salida = salida or hoja.parent / f"{hoja.stem}_frames"
    salida.mkdir(parents=True, exist_ok=True)
    # Borrar un corte anterior: si la hoja cambió, los frames viejos sobrantes
    # quedarían mezclados con los nuevos y nadie se daría cuenta.
    for viejo in salida.glob("frame_*.png"):
        viejo.unlink()

    anchos = len(str(len(frames) - 1)) if len(frames) > 1 else 1
    registro = []
    for i, (f, caja) in enumerate(zip(frames, cajas)):
        nombre = f"frame_{str(i).zfill(max(2, anchos))}.png"
        Image.fromarray(f).save(salida / nombre)
        registro.append({"archivo": nombre, "x": int(caja[0]), "y": int(caja[1]),
                         "ancho": int(caja[2]), "alto": int(caja[3])})

    info = {
        "hoja": str(hoja.relative_to(REPO)) if hoja.is_relative_to(REPO) else str(hoja),
        "carpeta": str(salida.relative_to(REPO)) if salida.is_relative_to(REPO) else str(salida),
        "modo": modo, "n_frames": len(frames),
        "tam_frame": list(tam) if uniforme else None,
        "uniforme": uniforme, "margen": margen,
        "hoja_tam": [int(ancho), int(alto)],
        "frames": registro,
    }
    (salida / "frames.json").write_text(
        json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8")
    return info


def main() -> int:
    ap = argparse.ArgumentParser(description="Corta una hoja de sprites en frames")
    ap.add_argument("hoja", type=Path)
    ap.add_argument("-o", "--salida", type=Path, default=None,
                    help="carpeta destino (por defecto: <hoja>_frames/)")
    ap.add_argument("-m", "--modo", choices=("auto", "grilla"), default="auto")
    ap.add_argument("-c", "--columnas", type=int, default=0)
    ap.add_argument("-f", "--filas", type=int, default=0)
    ap.add_argument("--margen", type=int, default=2, help="píxeles de aire alrededor")
    ap.add_argument("--min-area", type=int, default=60,
                    help="descarta manchas más chicas que esto (píxeles)")
    ap.add_argument("--juntar", type=int, default=2,
                    help="cuánto dilatar antes de etiquetar, para no partir un sprite")
    ap.add_argument("--sin-uniformar", action="store_true",
                    help="cada frame con su propio tamaño (los pies dejan de alinearse)")
    ap.add_argument("--json", action="store_true", help="salida JSON, para la web")
    a = ap.parse_args()

    if a.modo == "grilla" and not (a.columnas and a.filas):
        print("el modo grilla necesita --columnas y --filas", file=sys.stderr)
        return 2
    try:
        info = cortar(a.hoja, a.salida, a.modo, a.columnas, a.filas, a.margen,
                      a.min_area, a.juntar, not a.sin_uniformar)
    except (ValueError, OSError) as e:
        if a.json:
            print(json.dumps({"error": str(e)}, ensure_ascii=False))
        else:
            print(f"✗ {e}", file=sys.stderr)
        return 1
    if a.json:
        print(json.dumps(info, ensure_ascii=False))
    else:
        tam = f"{info['tam_frame'][0]}×{info['tam_frame'][1]}" if info["tam_frame"] else "variable"
        print(f"✓ {info['n_frames']} frames de {tam} en {info['carpeta']}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())

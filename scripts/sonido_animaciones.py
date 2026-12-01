#!/usr/bin/env python3
"""Animaciones del sonido que sale de un parlante: Kelin Duma (rayos de plástico) y música real (notas).

    python3 scripts/sonido_animaciones.py              # todas las variantes
    python3 scripts/sonido_animaciones.py derecha      # solo una

**Dónde viven.** Cada animación es una VARIANTE de uno de los dos ítems de efecto:

    output/items/item_sonido_animacion_kelin/animaciones/kelin_<variante>/
    output/items/item_sonido_animacion_realmusic/animaciones/realmusic_<variante>/

y la lista de variantes, con qué parlante usa cada una, queda escrita en `VARIANTES.md` de cada ítem.
La variante depende de **por dónde sale el sonido**: el parlante de la morgue apunta a la derecha, el de
la casa de Papá suelta sonido a los dos lados. Un parlante nuevo = una línea más en VARIANTES (abajo).

**Las piezas** salen de las hojas de 3×2 de cada ítem (`sonido_animacion_kelin.png`,
`sonido_animacion_realmusic.png`): se cortan por grilla y se recortan al contenido.

**Dos personalidades, a propósito** (bandas_tareas T-002: «Kelin, pulso prolijo, de plástico; música
real, se mueve con ganas»):
  · Kelin: rayos rojos que salen en fila, siempre por los mismos tres carriles, a velocidad constante y
    animados «en dos» (cada dibujo se sostiene dos cuadros): mecánico, de fábrica.
  · Música real: notas de colores que salen cuando quieren, suben y bajan en ondas, se mecen y crecen
    al salir; animadas a 24 cuadros por segundo de verdad.

**Loop perfecto:** cada partícula tiene un momento de salida dentro del ciclo y su edad se cuenta en
módulo del largo del loop, así el último cuadro empalma con el primero sin salto.

Lados múltiplos de 4 (memoria sprites-multiplo-de-4). Fondo transparente. Pivote anotado en
`frames.json` para ubicarlo en Unity sobre la boca del parlante.
"""
from __future__ import annotations

import json
import math
import random
import sys
from dataclasses import dataclass, field, replace
from datetime import date
from pathlib import Path

from PIL import Image

REPO = Path(__file__).resolve().parent.parent
ANIMACIONES = REPO / "gdd/animaciones.json"
FPS = 24
LOOP = 48                     # cuadros: 2 segundos


@dataclass
class Emisor:
    origen: tuple[float, float]   # en unidades de Unity, relativo al pivote del lienzo
    angulo: float                 # grados: 0 = derecha, 180 = izquierda


@dataclass
class Variante:
    nombre: str
    donde: str                    # qué parlante la usa (texto para VARIANTES.md)
    lienzo: tuple[float, float]   # ancho, alto en unidades de Unity
    ppu: int                      # píxeles por unidad del sprite en Unity
    pivote: tuple[float, float]   # 0..1 desde abajo a la izquierda, como en Unity
    emisores: list[Emisor] = field(default_factory=list)
    alcance: float = 0.7          # cuánto viaja el sonido, en unidades
    tam_pieza: float = 0.17       # largo de un rayo / alto de una nota, en unidades


# Los rayos de Kelin se ven el doble de grandes que las notas (autor, 2026-12-01): rayos y recorrido ×2
# desde el mismo punto de salida. El lienzo crece lo necesario y los píxeles por unidad bajan a la mitad
# para que la hoja siga entrando en 4096 px.
ESCALA_KELIN = 2.0


def para_kelin(v: "Variante") -> "Variante":
    k = ESCALA_KELIN
    xs = [e.origen[0] for e in v.emisores]
    tramo = max(xs) - min(xs) if v.pivote[0] == 0.5 else 0.0
    return replace(v, lienzo=(round(v.lienzo[0] * k - (k - 1) * tramo, 2), round(v.lienzo[1] * k, 2)),
                   ppu=round(v.ppu / k), alcance=v.alcance * k, tam_pieza=v.tam_pieza * k)


# ── LAS VARIANTES ─────────────────────────────────────────────────────────────────────────────────────
# Un parlante nuevo que suena hacia otro lado = una línea nueva acá. Medidas tomadas de las escenas.
VARIANTES = [
    Variante("derecha", "Morgue — Parlante1_woofer (parlante en la pared que apunta a la derecha)",
             lienzo=(0.92, 0.96), ppu=400, pivote=(0.0, 0.5),
             emisores=[Emisor((0.03, 0.0), 0)], alcance=0.78, tam_pieza=0.15),
    Variante("ambos_lados", "Casa de los papás — parlante_papa_cristian (apoyado, suena a los dos lados)",
             lienzo=(2.5, 1.0), ppu=320, pivote=(0.5, 0.5),
             emisores=[Emisor((0.36, 0.02), 0), Emisor((-0.36, 0.02), 180)], alcance=0.74, tam_pieza=0.17),
    Variante("tele", "Casa de los papás — Tele (pasa a Kelin hasta que la apagan; sale por los costados)",
             lienzo=(3.4, 1.3), ppu=240, pivote=(0.5, 0.5),
             emisores=[Emisor((0.98, 0.0), 0), Emisor((-0.98, 0.0), 180)], alcance=0.6, tam_pieza=0.13),
]


def piezas(hoja: Path) -> list[Image.Image]:
    im = Image.open(hoja).convert("RGBA")
    W, H = im.size
    out = []
    for fila in range(2):
        for col in range(3):
            celda = im.crop((col * W // 3, fila * H // 2, (col + 1) * W // 3, (fila + 1) * H // 2))
            a = celda.getchannel("A").point(lambda v: 255 if v > 24 else 0)
            out.append(celda.crop(a.getbbox()))
    return out


def escalar(p: Image.Image, largo_px: float, por_ancho: bool) -> Image.Image:
    lado = p.width if por_ancho else p.height
    f = max(largo_px, 4) / lado
    return p.resize((max(1, round(p.width * f)), max(1, round(p.height * f))), Image.LANCZOS)


def pegar(lienzo: Image.Image, p: Image.Image, cx: float, cy: float, alfa: float) -> None:
    if alfa <= 0.01:
        return
    if alfa < 1:
        a = p.getchannel("A").point(lambda v: round(v * alfa))
        p = p.copy()
        p.putalpha(a)
    lienzo.alpha_composite(p, (round(cx - p.width / 2), round(cy - p.height / 2)))


def a_px(v: Variante, x: float, y: float) -> tuple[float, float]:
    W, H = v.lienzo[0] * v.ppu, v.lienzo[1] * v.ppu
    return W * v.pivote[0] + x * v.ppu, H * (1 - v.pivote[1]) - y * v.ppu


def cuadros_kelin(v: Variante, base: list[Image.Image]) -> list[Image.Image]:
    W, H = round(v.lienzo[0] * v.ppu / 4) * 4, round(v.lienzo[1] * v.ppu / 4) * 4
    vida = 30
    salidas = [i * LOOP / 8 for i in range(8)]          # un rayo cada 6 cuadros, siempre igual
    carriles = [-14, 0, 14, 0]                           # el mismo vaivén de fábrica
    out = []
    for f in range(LOOP):
        t = f - (f % 2)                                  # «en dos»: cada dibujo dura dos cuadros
        lienzo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for e_i, e in enumerate(v.emisores):
            for k, s in enumerate(salidas):
                edad = (t - s - e_i * 3) % LOOP
                if edad >= vida:
                    continue
                u = edad / vida
                ang = math.radians(e.angulo + carriles[k % 4] * (1 if e.angulo < 90 else -1))
                d = u * v.alcance
                x, y = e.origen[0] + math.cos(ang) * d, e.origen[1] + math.sin(ang) * d
                p = escalar(base[k % 3], v.tam_pieza * v.ppu * (0.75 + 0.45 * u), por_ancho=True)
                if math.cos(ang) < 0:
                    p = p.transpose(Image.FLIP_LEFT_RIGHT)
                p = p.rotate(math.degrees(ang) if math.cos(ang) >= 0 else math.degrees(ang) - 180,
                             resample=Image.BICUBIC, expand=True)
                titila = 1.0 if (edad // 2) % 4 else 0.55      # parpadeo de tubo fluorescente
                alfa = min(1.0, u * 8) * min(1.0, (1 - u) * 5) * titila
                pegar(lienzo, p, *a_px(v, x, y), alfa)
        out.append(lienzo)
    return out


def cuadros_realmusic(v: Variante, base: list[Image.Image]) -> list[Image.Image]:
    W, H = round(v.lienzo[0] * v.ppu / 4) * 4, round(v.lienzo[1] * v.ppu / 4) * 4
    rnd = random.Random(27)                              # siempre las mismas notas: loop reproducible
    parts = []
    for e_i, e in enumerate(v.emisores):
        for k in range(7):
            parts.append(dict(e=e, salida=(k * LOOP / 7 + rnd.uniform(-3, 3)) % LOOP,
                              vida=rnd.randint(30, 40), pieza=rnd.randrange(len(base)),
                              abre=rnd.uniform(-28, 28), ondas=rnd.uniform(1.2, 2.2),
                              amp=rnd.uniform(0.05, 0.10), fase=rnd.uniform(0, 6.28),
                              giro=rnd.uniform(12, 24), tam=rnd.uniform(0.85, 1.2),
                              alcance=v.alcance * rnd.uniform(0.75, 1.0)))
    out = []
    for f in range(LOOP):
        lienzo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for q in parts:
            edad = (f - q["salida"]) % LOOP
            if edad >= q["vida"]:
                continue
            u = edad / q["vida"]
            e = q["e"]
            ang = math.radians(e.angulo + q["abre"] * (1 if e.angulo < 90 else -1))
            d = (1 - (1 - u) ** 1.6) * q["alcance"]       # sale con empuje y frena
            nx, ny = -math.sin(ang), math.cos(ang)
            ola = math.sin(u * math.pi * 2 * q["ondas"] + q["fase"]) * q["amp"]
            x = e.origen[0] + math.cos(ang) * d + nx * ola
            y = e.origen[1] + math.sin(ang) * d + ny * ola + 0.05 * math.sin(u * math.pi)
            crece = min(1.0, u * 5) ** 0.5 * (1 + 0.15 * math.sin(u * math.pi * 6))   # «pop» y late
            p = escalar(base[q["pieza"]], v.tam_pieza * v.ppu * q["tam"] * max(crece, 0.2), por_ancho=False)
            p = p.rotate(math.sin(u * math.pi * 3 + q["fase"]) * q["giro"], resample=Image.BICUBIC, expand=True)
            alfa = min(1.0, u * 6) * min(1.0, (1 - u) * 3.5)
            pegar(lienzo, p, *a_px(v, x, y), alfa)
        out.append(lienzo)
    return out


def guardar(tipo: str, v: Variante, cuadros: list[Image.Image], reg: dict) -> str:
    item = REPO / f"output/items/item_sonido_animacion_{tipo}"
    nombre = f"{tipo}_{v.nombre}"
    salida = item / "animaciones" / nombre
    carpeta = salida / f"{nombre}_sheet_frames"
    carpeta.mkdir(parents=True, exist_ok=True)
    W, H = cuadros[0].size
    col = max(1, min(12, 4096 // W))          # la hoja no pasa de 4096 px de ancho
    filas = (len(cuadros) + col - 1) // col
    hoja = Image.new("RGBA", (W * col, H * filas), (0, 0, 0, 0))
    frames = []
    for k, im in enumerate(cuadros):
        x, y = (k % col) * W, (k // col) * H
        hoja.paste(im, (x, y))
        im.save(carpeta / f"frame_{k:03d}.png", optimize=True)
        frames.append({"archivo": f"frame_{k:03d}.png", "x": x, "y": y, "ancho": W, "alto": H})
    hoja.save(salida / f"{nombre}_sheet.png", optimize=True)
    fondo = (60, 60, 64, 255)
    gif = [Image.alpha_composite(Image.new("RGBA", (W, H), fondo), im).convert("RGB") for im in cuadros]
    gif[0].save(salida / f"{nombre}_preview.gif", save_all=True, append_images=gif[1:],
                duration=round(1000 / FPS), loop=0)
    rel = lambda p: str(p.relative_to(REPO))
    (carpeta / "frames.json").write_text(json.dumps(
        {"hoja": rel(salida / f"{nombre}_sheet.png"), "carpeta": rel(carpeta), "modo": "grilla",
         "n_frames": len(cuadros), "tam_frame": [W, H], "uniforme": True, "margen": 0,
         "hoja_tam": list(hoja.size), "ppu": v.ppu, "pivote": list(v.pivote), "frames": frames},
        indent=2, ensure_ascii=False))
    desc = ("rayos rojos de Kelin Duma: salen en fila, por tres carriles fijos, animados en dos"
            if tipo == "kelin" else "notas de música real: salen sueltas, en ondas, se mecen y laten")
    base = {"animacion": nombre, "frames": len(cuadros), "fps": FPS, "loop": True,
            "fecha": date.today().isoformat(), "origen": f"scripts/sonido_animaciones.py · {v.nombre}"}
    r = rel(salida / nombre)
    reg[f"{r}_sheet.png"] = {**reg.get(f"{r}_sheet.png", {}), **base, "columnas": col, "filas": filas,
                             "estado": "kelin" if tipo == "kelin" else "música real",
                             "direccion": v.nombre,
                             "notas": f"{desc.capitalize()}. Variante «{v.nombre}»: {v.donde}. "
                                      f"{W}x{H} px a {v.ppu} px/unidad, pivote {v.pivote}, loop de "
                                      f"{len(cuadros)} cuadros a {FPS} fps."}
    reg[f"{r}_preview.gif"] = {**reg.get(f"{r}_preview.gif", {}), **base, "columnas": "", "filas": "",
                               "notas": "Vista previa del loop sobre gris."}
    return f"{nombre}: {len(cuadros)} cuadros de {W}x{H}"


def escribir_variantes(tipo: str) -> None:
    titulo = "Kelin Duma (rayos de plástico)" if tipo == "kelin" else "música real (notas)"
    filas = "\n".join(f"| `{tipo}_{v.nombre}` | {v.donde} | {v.lienzo[0]}×{v.lienzo[1]} u · {v.ppu} px/u · "
                      f"pivote {v.pivote} | {', '.join(f'{e.angulo:g}°' for e in v.emisores)} |"
                      for v in (para_kelin(x) if tipo == "kelin" else x for x in VARIANTES))
    (REPO / f"output/items/item_sonido_animacion_{tipo}/VARIANTES.md").write_text(f"""# Variantes del sonido de {titulo}

> ⚙️ Generado por `scripts/sonido_animaciones.py`. Para un parlante nuevo, agregar una línea en la tabla
> `VARIANTES` del script y volver a correrlo: no editar este archivo a mano.

La animación depende de **por dónde sale el sonido** de cada parlante. Las piezas son las seis de
`sonido_animacion_{tipo}.png`; cada variante las hace salir en otra dirección y a otra escala.

| Variante | Qué parlante la usa | Lienzo | Sale hacia |
|----------|---------------------|--------|------------|
{filas}

Cada variante está en `animaciones/{tipo}_<variante>/`: hoja, cuadros sueltos con `frames.json` y
vista previa `.gif`.
""", encoding="utf-8")


def main() -> None:
    solo = sys.argv[1] if len(sys.argv) > 1 else None
    reg = json.loads(ANIMACIONES.read_text()) if ANIMACIONES.exists() else {}
    for tipo, armar in (("kelin", cuadros_kelin), ("realmusic", cuadros_realmusic)):
        base = piezas(REPO / f"output/items/item_sonido_animacion_{tipo}/sonido_animacion_{tipo}.png")
        for v in VARIANTES:
            if solo and v.nombre != solo:
                continue
            if tipo == "kelin":
                v = para_kelin(v)
            print(guardar(tipo, v, armar(v, base), reg))
        escribir_variantes(tipo)
    ANIMACIONES.write_text(json.dumps(reg, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()

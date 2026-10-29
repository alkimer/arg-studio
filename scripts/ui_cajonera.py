#!/usr/bin/env python3
"""Arte del menú Cajonera de la morgue: la chapa donde Cristian elige el número de cajón (1 a 50).

Imita el metal de los cajones (`cajon-interior-*.png`): pintura verde gastada, rayones, óxido en los bordes y el
reflejo naranja de la ventana arriba a la izquierda. El número se escribe sobre una tarjeta de cartulina dentro de un
portaetiquetas, como las de la cajonera del fondo. Los textos no van pintados: los pone Unity, para poder traducirlos.

Sale en Assets/ARG2026/UI/Cajonera/: chapa.png (el panel), tarjeta.png (el portaetiquetas) y boton.png.

    python3 scripts/ui_cajonera.py
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SALIDA = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/UI/Cajonera"
VERDE = np.array([38, 66, 56], np.float32)        # pintura de los cajones
VERDE_OSCURO = np.array([24, 42, 36], np.float32)
OXIDO = np.array([105, 66, 34], np.float32)
REFLEJO = np.array([214, 150, 80], np.float32)    # luz de la ventana
rng = np.random.default_rng(27)


def ruido(w: int, h: int, escala: float) -> np.ndarray:
    """Ruido suave en [0, 1]: ruido blanco chico agrandado y difuminado."""
    chico = Image.fromarray((rng.random((max(2, int(h / escala)), max(2, int(w / escala)))) * 255).astype(np.uint8))
    grande = chico.resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(escala / 3))
    return np.asarray(grande, np.float32) / 255


def metal(w: int, h: int, borde: int, radio: int) -> Image.Image:
    """Chapa verde gastada con bisel, óxido en los bordes y reflejo cálido arriba a la izquierda."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    manchas = 0.6 * ruido(w, h, 60) + 0.4 * ruido(w, h, 12)
    rgb = VERDE_OSCURO + (VERDE - VERDE_OSCURO) * (0.55 + 0.6 * manchas[..., None])
    rgb *= (0.92 + 0.08 * ruido(w, h, 2))[..., None]                 # grano

    # óxido: más cerca del borde, en manchas
    d_borde = np.minimum.reduce([xx, yy, w - 1 - xx, h - 1 - yy])
    cerca = np.clip(1 - d_borde / (borde * 3.5), 0, 1)
    oxido = np.clip((ruido(w, h, 7) - 0.66) * 3, 0, 1) * cerca
    rgb = rgb * (1 - 0.55 * oxido[..., None]) + OXIDO * 0.55 * oxido[..., None]

    # rayones finos
    ray = Image.new("L", (w, h), 0)
    dib = ImageDraw.Draw(ray)
    for _ in range(int(w * h / 9000)):
        x, y = rng.random() * w, rng.random() * h
        ang, largo = rng.normal(0.35, 0.5), rng.random() * 70 + 10
        dib.line((x, y, x + np.cos(ang) * largo, y + np.sin(ang) * largo), fill=int(rng.random() * 90 + 40), width=1)
    rgb += (np.asarray(ray, np.float32) / 255 * 45)[..., None]

    # bisel: borde de arriba e izquierda claro, abajo y derecha oscuro
    t = np.clip(1 - d_borde / borde, 0, 1)
    luz = np.where(np.minimum(yy, xx * h / w) < np.minimum(h - 1 - yy, (w - 1 - xx) * h / w), 1.0, -1.0)
    rgb *= (1 + 0.35 * t * luz)[..., None]

    # reflejo de la ventana
    refl = np.exp(-(((xx / w) ** 2) * 3 + ((yy / h) ** 2) * 5))
    rgb = rgb + (REFLEJO - rgb) * (0.22 * refl)[..., None]

    alfa = Image.new("L", (w, h), 0)
    ImageDraw.Draw(alfa).rounded_rectangle((0, 0, w - 1, h - 1), radio, fill=255)
    im = Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).convert("RGBA")
    im.putalpha(alfa)
    return im


def remache(im: Image.Image, x: int, y: int, r: int = 11) -> None:
    dib = ImageDraw.Draw(im)
    dib.ellipse((x - r + 2, y - r + 3, x + r + 2, y + r + 3), fill=(10, 18, 15, 200))        # sombra
    for i in range(r, 0, -1):                                                              # cúpula
        c = int(70 + (r - i) / r * 120)
        dib.ellipse((x - i - (r - i) * 0.3, y - i - (r - i) * 0.3, x + i - (r - i) * 0.3, y + i - (r - i) * 0.3),
                    fill=(c, int(c * 0.95), int(c * 0.85), 255))
    dib.line((x - r * 0.6, y, x + r * 0.6, y), fill=(35, 35, 32, 255), width=2)            # ranura del tornillo


def chapa() -> Image.Image:
    w, h = 900, 540
    im = metal(w, h, borde=22, radio=18)
    # surco interior, como el marco de un frente de cajón
    sur = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(sur)
    d.rounded_rectangle((38, 38, w - 39, h - 39), 10, outline=(8, 16, 13, 170), width=4)
    d.rounded_rectangle((41, 41, w - 36, h - 36), 10, outline=(150, 175, 160, 60), width=2)
    im = Image.alpha_composite(im, sur.filter(ImageFilter.GaussianBlur(1)))
    for x, y in ((24, 24), (w - 25, 24), (24, h - 25), (w - 25, h - 25)):
        remache(im, x, y)
    return im


def tarjeta() -> Image.Image:
    """Portaetiquetas de chapa con una cartulina adentro: ahí se escribe el número."""
    w, h = 420, 200
    marco = metal(w, h, borde=14, radio=10)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    papel = np.array([226, 214, 182], np.float32) * (0.9 + 0.1 * ruido(w, h, 30))[..., None]
    papel *= (0.97 + 0.03 * ruido(w, h, 2))[..., None]
    mancha = np.clip((ruido(w, h, 25) - 0.6) * 3, 0, 1) * 0.25                            # amarillento de humedad
    papel = papel * (1 - mancha[..., None]) + np.array([170, 140, 80]) * mancha[..., None]
    papel_im = Image.fromarray(np.clip(papel, 0, 255).astype(np.uint8)).convert("RGBA")
    m = 22
    hueco = Image.new("L", (w, h), 0)
    ImageDraw.Draw(hueco).rectangle((m, m, w - 1 - m, h - 1 - m), fill=255)
    marco.paste(papel_im, (0, 0), hueco)
    # sombra de los labios del portaetiquetas sobre la cartulina
    som = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(som)
    d.rectangle((m, m, w - 1 - m, m + 10), fill=(0, 0, 0, 110))
    d.rectangle((m, m, m + 8, h - 1 - m), fill=(0, 0, 0, 80))
    som = som.filter(ImageFilter.GaussianBlur(4))
    som.putalpha(Image.fromarray(np.minimum(np.asarray(som.getchannel("A")), np.asarray(hueco))))
    marco = Image.alpha_composite(marco, som)
    remache(marco, 11, h // 2, 6)
    remache(marco, w - 12, h // 2, 6)
    return marco


def boton() -> Image.Image:
    return metal(300, 86, borde=10, radio=10)


def main() -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    for nombre, im in (("chapa", chapa()), ("tarjeta", tarjeta()), ("boton", boton())):
        ruta = SALIDA / f"{nombre}.png"
        im.save(ruta, optimize=True)
        print(f"{ruta.name} {im.width}x{im.height}")


if __name__ == "__main__":
    main()

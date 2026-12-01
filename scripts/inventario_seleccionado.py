#!/usr/bin/env python3
"""Textura «seleccionada» de cada ítem del inventario, para el parpadeo al recogerlo.

    python3 scripts/inventario_seleccionado.py <unity_project>   # p. ej. ~/UnityProjects/ARG2026

Por cada textura de ítem que nombra el Inventory Manager de Adventure Creator (`ARG2026_InventoryManager.asset`)
escribe `Assets/ARG2026/Inventario/Seleccionado/<nombre>_sel.png`: el mismo dibujo **recortado a su contenido**
(así llena más el casillero y se ve más grande) y con un **halo cálido** alrededor. AC lo usa como `selectedTex`
con Settings Manager → «Selected item's display: Show selected graphic»: al recoger un ítem, la lista
`Inventario_recogido` lo selecciona y deselecciona varias veces y el casillero alterna entre la textura normal y
esta, así que el ítem late (crece, se achica) y brilla. También se ve al elegir un ítem para usarlo.

Lados múltiplos de 4 y como mucho 512 px (memoria sprites-multiplo-de-4).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from PIL import Image, ImageFilter

HALO = (255, 196, 64)      # el ámbar de los menús del juego
MAX = 512


def seleccionada(src: Path) -> Image.Image:
    im = Image.open(src).convert("RGBA")
    a = im.getchannel("A").point(lambda v: 255 if v > 16 else 0)
    caja = a.getbbox() or (0, 0, im.width, im.height)
    item = im.crop(caja)
    # Lienzo con el mismo aspecto que el original (el casillero lo encaja igual), con lugar para el halo.
    margen = round(max(item.size) * 0.09)
    asp = im.width / im.height
    w, h = item.width + 2 * margen, item.height + 2 * margen
    if w / h < asp:
        w = round(h * asp)
    else:
        h = round(w / asp)
    lienzo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pos = ((w - item.width) // 2, (h - item.height) // 2)
    lienzo.alpha_composite(item, pos)
    sil = lienzo.getchannel("A")
    halo_a = sil.filter(ImageFilter.MaxFilter(_impar(margen * 0.5))).filter(ImageFilter.GaussianBlur(margen * 0.35))
    halo = Image.new("RGBA", (w, h), HALO + (0,))
    halo.putalpha(halo_a.point(lambda v: min(255, int(v * 1.6))))
    out = Image.alpha_composite(halo, lienzo)
    f = min(1.0, MAX / max(w, h))
    W, H = max(4, round(w * f / 4) * 4), max(4, round(h * f / 4) * 4)
    return out.resize((W, H), Image.LANCZOS)


def _impar(v: float) -> int:
    n = max(3, int(v))
    return n if n % 2 else n + 1


def main() -> None:
    proyecto = Path(sys.argv[1]).expanduser()
    manager = next(proyecto.glob("Assets/**/ARG2026_InventoryManager.asset"))
    guids = set(re.findall(r"\btex: \{fileID: \d+, guid: ([0-9a-f]{32})", manager.read_text()))
    destino = proyecto / "Assets/ARG2026/Inventario/Seleccionado"
    destino.mkdir(parents=True, exist_ok=True)
    por_guid = {}
    for meta in proyecto.glob("Assets/ARG2026/**/*.png.meta"):
        m = re.search(r"^guid: ([0-9a-f]{32})", meta.read_text(), re.M)
        if m and m.group(1) in guids:
            por_guid[m.group(1)] = meta.with_suffix("")
    for g, png in sorted(por_guid.items(), key=lambda kv: kv[1].name):
        out = destino / f"{png.stem}_sel.png"
        seleccionada(png).save(out, optimize=True)
        print(f"{png.name} → {out.relative_to(proyecto)}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Arma una dirección de Cristian espejando la opuesta (2026-12-08: UL sale de UR, a pedido del autor).

Lo único asimétrico que se ve de espaldas son los tajos del saco en el omóplato DERECHO: al espejar quedarían en el
izquierdo. En cada cuadro espejado se borran (inpainting con la tela de alrededor) y se pega el parche original del
cuadro sin espejar, a la misma distancia del centro del torso pero del lado derecho de la pantalla (de espaldas, el
lado derecho de Cristian es el derecho de la pantalla).

    python3 scripts/espejar_diagonal.py walk_UR walk_UL
    python3 scripts/espejar_diagonal.py idle_UR idle_UL
Después: python3 scripts/cabeza_grande.py walk_UL (y los mismos pasos de Unity que el resto).
"""
import json, sys
from pathlib import Path
import cv2
import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent.parent / "output/personajes/npc_tocho/animaciones_v2"


def tajos(a: np.ndarray) -> np.ndarray:
    """Máscara de los tajos: la componente rojiza más grande en la franja del omóplato."""
    H = a.shape[0]
    r, g, b, al = (a[..., i].astype(int) for i in range(4))
    m = ((al > 200) & (r > 110) & (r - b > 35)).astype(np.uint8)
    m[:int(H * .17)] = 0
    m[int(H * .42):] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(m)
    if n < 2:
        return np.zeros_like(m, bool)
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    return cv2.dilate((lab == k).astype(np.uint8), np.ones((7, 7), np.uint8)) > 0


def centro_torso(a: np.ndarray, y: int) -> float:
    xs = np.where(a[y, :, 3] > 128)[0]
    return (xs.min() + xs.max()) / 2


def espejar(a: np.ndarray, margen: int = 28) -> np.ndarray:
    """Espeja y vuelve a poner los tajos del lado derecho de la pantalla.

    Se trabaja con un rectángulo alrededor de los tajos (con margen, para llevarse también las líneas oscuras finas),
    con bordes suaves. Con el corrimiento dx entre los centros del torso (original y espejado):
      - donde quedaron los tajos espejados (omóplato izquierdo) va la tela limpia del omóplato izquierdo original;
      - en el omóplato derecho va el rectángulo original con los tajos.
    """
    H, W = a.shape[:2]
    m = tajos(a)
    e = a[:, ::-1].copy()
    if not m.any():
        return e
    ys, xs = np.where(m)
    y0, y1 = max(ys.min() - margen, 0), min(ys.max() + margen + 1, H)
    x0, x1 = max(xs.min() - margen, 0), min(xs.max() + margen + 1, W)
    co = centro_torso(a, int(ys.mean()))
    dx = int(round((W - 1 - co) - co))
    caja = np.zeros((H, W), np.float32)
    caja[y0:y1, x0:x1] = 1
    caja = cv2.GaussianBlur(caja, (0, 0), margen / 3)
    def pegar(dst_x0: int, src_x0: int) -> None:
        for x in range(x0 - margen, x1 + margen):
            xd, xs_ = x - x0 + dst_x0, x - x0 + src_x0
            if not (0 <= x < W and 0 <= xd < W and 0 <= xs_ < W):
                continue
            w = caja[:, x][:, None]
            ok = (e[:, xd, 3] > 200) & (a[:, xs_, 3] > 200)
            mezcla = (w * a[:, xs_, :3] + (1 - w) * e[:, xd, :3]).astype(np.uint8)
            e[ok, xd, :3] = mezcla[ok]
    # 1) tapar los tajos espejados: caja reflejada en e, rellena con la tela del omóplato izquierdo original
    for x in range(x0 - margen, x1 + margen):
        if not 0 <= x < W:
            continue
        xd = W - 1 - x                # columna espejada
        xs_ = xd - dx                 # misma posición respecto del torso, en el original
        if not (0 <= xs_ < W):
            continue
        w = caja[:, x][:, None]
        ok = (e[:, xd, 3] > 200) & (a[:, xs_, 3] > 200)
        mezcla = (w * a[:, xs_, :3] + (1 - w) * e[:, xd, :3]).astype(np.uint8)
        e[ok, xd, :3] = mezcla[ok]
    # 2) poner los tajos en el omóplato derecho: caja original corrida dx
    pegar(x0 + dx, x0)
    return e


def main() -> None:
    origen, destino = sys.argv[1], sys.argv[2]
    reg = json.loads((BASE / "registro.json").read_text())
    no, nd = f"cris2_{origen}", f"cris2_{destino}"
    fs = sorted((BASE / no).glob(f"{no}_[0-9]*.png"))
    dst = BASE / nd
    dst.mkdir(exist_ok=True)
    for f in dst.glob(f"{nd}_*"):
        f.unlink()
    cuadros = []
    for k, f in enumerate(fs):
        e = espejar(np.asarray(Image.open(f).convert("RGBA")))
        Image.fromarray(e).save(dst / f"{nd}_{k:02d}.png", optimize=True)
        cuadros.append(e)
    r = dict(reg[origen])
    r["pivote"] = [round(1 - r["pivote"][0], 5), r["pivote"][1]]
    r["espejo_de"] = origen
    reg[destino] = r
    (BASE / "registro.json").write_text(json.dumps(reg, indent=1, ensure_ascii=False))
    if len(cuadros) > 1:
        gris = []
        for c in cuadros:
            g = Image.new("RGBA", (c.shape[1], c.shape[0]), (128, 128, 128, 255))
            g.alpha_composite(Image.fromarray(c))
            g = g.convert("RGB")
            gris.append(g.resize((g.width * 360 // g.height, 360)))
        gris[0].save(dst / f"{nd}_preview.gif", save_all=True, append_images=gris[1:], duration=42, loop=0)
    print(f"{nd}: {len(cuadros)} cuadros espejados de {no}, pivote {r['pivote']}")


if __name__ == "__main__":
    main()

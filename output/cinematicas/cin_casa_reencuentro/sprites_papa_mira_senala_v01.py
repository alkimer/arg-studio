#!/usr/bin/env python3
"""Sprites de Papá «mira a Cristian y señala la tele» (cutscene Reencuentro en casa), v01 — 23/12/2026.

Video: videos/papa-mira-y-senala-kling-v01.mp4 (Kling 3 Pro por ElevenLabs, 5 s, 1440², cuadro inicial y final = papa_idle_00
sobre verde, ver claves/papa_inicio_verde.json). Boca: lipsync/papa_kling_boca_v01.py (bocas del mismo clip, sin fundir).

Salida: 61 cuadros a 12 fps (los pares del video), 528×584 como papa_hablar_full, en dos hojas 7×7 / 7×2:
  sprites/papa_mira_senala/papa_mira_senala_a.png, _b.png + cuadros.json
Escala = la del idle (papa_idle_00, 796×884, PPU 66,667) × 584/884 → PPU 44,042; pivote abajo al centro (0,5; 0).

  /opt/anaconda3/bin/python3 output/cinematicas/cin_casa_reencuentro/sprites_papa_mira_senala_v01.py <dir_cuadros_sync>
"""
import json, sys
from pathlib import Path
import numpy as np, cv2
from PIL import Image

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "scripts"))
from sprites_video import quitar_verde  # noqa: E402
from sprites_v2 import igualar_color  # noqa: E402

BASE = Path(__file__).resolve().parent
CL = json.loads((BASE / "claves/papa_inicio_verde.json").read_text())
IDLE_SHEET = Path.home() / "UnityProjects/ARG2026/Assets/ARG2026/Characters/Papa/Sprites/papa_sentado_idle_sheet.png"
W, H = 528, 584
F = H / 884                       # idle -> sprite nuevo
PPU = 66.666664 * F
VID = 1440 / 1080                 # cuadro inicial 1080 -> video 1440

def idle00() -> np.ndarray:
    sh = Image.open(IDLE_SHEET).convert("RGBA")
    return np.asarray(sh.crop((0, 0, 796, 884)))   # rect y=1768 desde abajo = fila de arriba

def a_sprite(rgba_v: np.ndarray) -> np.ndarray:
    """Video (1440) -> coords del idle (796×884) -> sprite 528×584. Alfa premultiplicado para el remuestreo."""
    k = CL["escala"]; bx, by = CL["bbox"][:2]
    s = F / (VID * k)                       # px video -> px sprite
    tx = (-CL["x0"] / k + bx) * F + (W - 796 * F) / 2
    ty = (-CL["y0"] / k + by) * F
    M = np.array([[s, 0, tx], [0, s, ty]], np.float32)
    a = rgba_v[..., 3:4].astype(np.float32) / 255
    pre = np.dstack([rgba_v[..., :3].astype(np.float32) * a, a[..., 0] * 255])
    # bajar con INTER_AREA primero (sin aliasing) y después el subpíxel
    pequeño = cv2.resize(pre, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    M2 = np.array([[1, 0, tx], [0, 1, ty]], np.float32)
    out = cv2.warpAffine(pequeño, M2, (W, H), flags=cv2.INTER_LINEAR, borderValue=0)
    al = out[..., 3:4] / 255
    rgb = np.where(al > 0, out[..., :3] / np.maximum(al, 1e-6), 0)
    return np.dstack([rgb.clip(0, 255), out[..., 3]]).astype(np.uint8)

def solo_figura(rgba):
    a = rgba[..., 3]
    n, et, st, _ = cv2.connectedComponentsWithStats((a > 20).astype(np.uint8))
    if n <= 2: return rgba
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = cv2.dilate((et == k).astype(np.uint8), np.ones((3, 3), np.uint8))
    out = rgba.copy(); out[..., 3] = (a * m).astype(np.uint8); return out

def main():
    dc = Path(sys.argv[1]); fs = sorted(dc.glob("*.png"))[::2]       # 24 -> 12 fps
    imgs = [solo_figura(a_sprite(quitar_verde(cv2.cvtColor(cv2.imread(str(p)), cv2.COLOR_BGR2RGB)))) for p in fs]
    ref = np.asarray(Image.fromarray(idle00()).resize((round(796 * F), H), Image.LANCZOS))
    ref_c = np.zeros((H, W, 4), np.uint8); x = (W - ref.shape[1]) // 2; ref_c[:, x:x + ref.shape[1]] = ref
    # chequeo del cuadro 0 contra el idle del juego
    a0, ar = imgs[0][..., 3] > 128, ref_c[..., 3] > 128
    iou = (a0 & ar).sum() / (a0 | ar).sum()
    print(f"cuadro 0 vs idle: IoU alfa {iou:.3f}; filas {np.where(a0.any(1))[0][[0,-1]]} vs {np.where(ar.any(1))[0][[0,-1]]}")
    imgs = igualar_color(imgs, ref_c, base=imgs[:1])
    out = BASE / "sprites/papa_mira_senala"; out.mkdir(parents=True, exist_ok=True)
    hojas = {"a": imgs[:49], "b": imgs[49:]}
    meta = {"fps": 12, "tam": [W, H], "ppu": PPU, "pivote": [0.5, 0], "cuadros": len(imgs), "hojas": {}}
    for h, lst in hojas.items():
        filas = -(-len(lst) // 7)
        hoja = Image.new("RGBA", (7 * W, filas * H), (0, 0, 0, 0))
        for i, im in enumerate(lst):
            hoja.paste(Image.fromarray(im), ((i % 7) * W, (i // 7) * H))
        hoja.save(out / f"papa_mira_senala_{h}.png", optimize=True)
        meta["hojas"][h] = {"n": len(lst), "filas": filas, "alto": filas * H}
    (out / "cuadros.json").write_text(json.dumps(meta, indent=1))
    gris = [Image.alpha_composite(Image.new("RGBA", (W, H), (128, 128, 128, 255)), Image.fromarray(i)).convert("RGB") for i in imgs]
    gris[0].save(out / "papa_mira_senala_preview.gif", save_all=True, append_images=gris[1:], duration=83, loop=0)
    print(meta)

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage


def green_background_mask(arr: np.ndarray) -> np.ndarray:
    rgb = arr[:, :, :3].astype(np.int16)
    r, g, b = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
    return (g > 120) & (g - r > 35) & (g - b > 35)


def soften_alpha(fg: np.ndarray, iterations: int = 1) -> np.ndarray:
    core = fg.copy()
    edge = ndimage.binary_dilation(core, iterations=iterations) & ~core
    alpha = np.zeros(fg.shape, dtype=np.uint8)
    alpha[core] = 255
    alpha[edge] = 96
    return alpha


def component_boxes(mask: np.ndarray, min_area: int, join: int) -> list[tuple[int, int, int, int]]:
    joined = ndimage.binary_dilation(mask, iterations=join)
    labels, count = ndimage.label(joined, structure=np.ones((3, 3)))
    boxes: list[tuple[int, int, int, int]] = []
    for slc in ndimage.find_objects(labels):
        if slc is None:
            continue
        y, x = slc
        area = int(mask[y, x].sum())
        if area < min_area:
            continue
        boxes.append((x.start, y.start, x.stop, y.stop))
    return sorted(boxes, key=lambda box: box[0])


def split_even_boxes(mask: np.ndarray, expected_count: int) -> list[tuple[int, int, int, int]]:
    height, width = mask.shape
    cell_w = width / expected_count
    boxes: list[tuple[int, int, int, int]] = []
    for i in range(expected_count):
        x1 = int(round(i * cell_w))
        x2 = int(round((i + 1) * cell_w))
        cell = mask[:, x1:x2]
        ys, xs = np.where(cell)
        if len(xs) == 0:
            continue
        boxes.append((x1 + int(xs.min()), int(ys.min()), x1 + int(xs.max()) + 1, int(ys.max()) + 1))
    return boxes


def extract(source: Path, out_dir: Path, margin: int, min_area: int, join: int, expected_count: int | None) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("position_*.png"):
        old.unlink()

    src = Image.open(source).convert("RGBA")
    arr = np.array(src)
    fg = ~green_background_mask(arr)

    # Remove tiny speckles while keeping antialiasing attached to the character.
    fg = ndimage.binary_opening(fg, structure=np.ones((2, 2)))
    fg = ndimage.binary_closing(fg, structure=np.ones((2, 2)))

    boxes = component_boxes(fg, min_area=min_area, join=join)
    if expected_count and len(boxes) != expected_count:
        boxes = split_even_boxes(fg, expected_count)
    if not boxes:
        raise SystemExit("No se encontraron personajes. Probá ajustar --min-area, --join o --expected-count.")

    widths = [x2 - x1 for x1, _y1, x2, _y2 in boxes]
    heights = [y2 - y1 for _x1, y1, _x2, y2 in boxes]
    frame_w = max(widths) + margin * 2
    frame_h = max(heights) + margin * 2

    alpha = soften_alpha(fg)
    keyed = arr.copy()
    keyed[:, :, 3] = alpha
    keyed[alpha == 0, :3] = 0

    frames = []
    for i, (x1, y1, x2, y2) in enumerate(boxes, start=1):
        crop = keyed[y1:y2, x1:x2]
        h, w = crop.shape[:2]
        canvas = np.zeros((frame_h, frame_w, 4), dtype=np.uint8)
        dx = (frame_w - w) // 2
        dy = frame_h - margin - h
        canvas[dy:dy + h, dx:dx + w] = crop
        name = f"position_{i:02d}.png"
        Image.fromarray(canvas).save(out_dir / name)
        frames.append(
            {
                "file": name,
                "source_box": [int(x1), int(y1), int(x2 - x1), int(y2 - y1)],
                "canvas_size": [int(frame_w), int(frame_h)],
            }
        )

    manifest = {
        "source": str(source),
        "output_dir": str(out_dir),
        "count": len(frames),
        "canvas_size": [int(frame_w), int(frame_h)],
        "frames": frames,
    }
    (out_dir / "positions.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("out_dir", type=Path)
    parser.add_argument("--margin", type=int, default=18)
    parser.add_argument("--min-area", type=int, default=8000)
    parser.add_argument("--join", type=int, default=12)
    parser.add_argument("--expected-count", type=int, default=None)
    args = parser.parse_args()
    manifest = extract(args.source, args.out_dir, args.margin, args.min_area, args.join, args.expected_count)
    print(json.dumps(manifest, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

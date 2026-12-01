"""Compone los atlas RGBA de Brasa a partir del WebP original del repo."""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates

OUT = Path(__file__).resolve().parent
SOURCE = OUT.parents[1] / "referencias" / "wipi-nube-brasa-loop.webp"
WIDTH, HEIGHT = 512, 208
Y, X = np.mgrid[:HEIGHT, :WIDTH].astype(np.float32)
LOOP_FRAMES = 36
EXIT_FRAMES = 19


def smoothstep(start, end, value):
    fraction = np.clip((value - start) / (end - start), 0, 1)
    return fraction * fraction * (3 - 2 * fraction)


def plume(origin_x, origin_y, age, sway, strength, tint):
    """Voluta que se estira, se curva y pierde densidad al ascender."""
    head = origin_y - 46 * age
    reach = 5 + 24 * age
    along = (Y - head) / reach
    taper = np.exp(-1.8 * (along - 0.32) ** 2)
    center = origin_x + sway * age + (6 + 13 * age) * np.sin(along * 2.8 + age * 2)
    width = (1.8 + 4.8 * age) * (0.65 + 0.35 * taper)
    alpha = np.exp(-0.5 * ((X - center) / width) ** 2) * taper
    alpha *= (0.72 + 0.18 * np.sin(0.28 * Y + 0.19 * X) + 0.10 * np.cos(0.44 * X - 0.18 * Y))
    envelope = smoothstep(0, .18, age) * (1 - smoothstep(.47, 1, age))
    margin = smoothstep(1, 13, Y) * (1 - smoothstep(194, 207, Y))
    rgba = np.empty((HEIGHT, WIDTH, 4), dtype=np.uint8)
    rgba[:, :, :3] = tint
    rgba[:, :, 3] = np.rint(255 * strength * envelope * margin * alpha).astype(np.uint8)
    return Image.fromarray(rgba, "RGBA")


def add_loop_wisps(frame, phase):
    wisps = Image.new("RGBA", frame.size)
    for x, y, offset, sway, strength, tint in (
        (128, 55, .07, -14, .24, (168, 128, 72)),
        (215, 77, .47, 20, .30, (153, 113, 70)),
        (342, 60, .76, 12, .31, (182, 127, 64)),
        (390, 83, .30, -17, .22, (149, 104, 66)),
    ):
        wisps.alpha_composite(plume(x, y, (phase + offset) % 1, sway, strength, tint))
    wisps.alpha_composite(frame)
    return wisps


def disperse(frame, progress, lifetime):
    """Levanta y estira el pigmento original antes de abrir claros entre las volutas."""
    ink = np.asarray(frame, dtype=np.float32) / 255
    ink[:, :, :3] *= ink[:, :, 3, None]
    drift = smoothstep(0, .85, progress)
    source_x = 256 + (X - 256) / (1 + .12 * drift) - drift * (12 * np.sin(Y / 22) + 5 * np.sin(X / 21))
    source_y = Y + drift * (25 + 17 * np.sin(X / 43) + 6 * np.cos((X + Y) / 15))
    sample = np.stack([map_coordinates(channel, (source_y, source_x), order=1) for channel in ink.transpose(2, 0, 1)], axis=-1)
    alpha = sample[:, :, 3]
    rgb = sample[:, :, :3] / np.maximum(alpha[:, :, None], .0001)
    clouds = 1 - smoothstep(lifetime - .14, lifetime + .12, progress)
    alpha *= clouds * (1 - smoothstep(.12, .91, progress))
    alpha *= smoothstep(0, 12, Y) * smoothstep(0, 8, X) * (1 - smoothstep(503, 511, X))
    rgba = np.concatenate((rgb, alpha[:, :, None]), axis=-1)
    result = Image.fromarray(np.rint(np.clip(rgba, 0, 1) * 255).astype(np.uint8), "RGBA")
    for x, y, delay, sway in ((109, 110, 0, -38), (157, 86, .11, -22),
                              (207, 125, .18, 13), (265, 100, .09, 33),
                              (313, 90, .20, -18), (370, 107, .13, 30),
                              (409, 103, .25, 29)):
        age = (progress - delay) / (1 - delay)
        if 0 < age < 1:
            result.alpha_composite(plume(x, y, age, sway, .34, (172, 119, 72)))
    return result


def write_atlas(frames, columns, filename):
    rows = (len(frames) + columns - 1) // columns
    atlas = Image.new("RGBA", (columns * WIDTH, rows * HEIGHT))
    for index, frame in enumerate(frames):
        atlas.paste(frame, ((index % columns) * WIDTH, (index // columns) * HEIGHT))
    atlas.save(OUT / filename, optimize=True)


def main():
    source = Image.open(SOURCE)
    loop = []
    for index in range(LOOP_FRAMES):
        phase = index / LOOP_FRAMES
        source.seek(round(phase * source.n_frames))
        frame = source.convert("RGBA").resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
        loop.append(add_loop_wisps(frame, phase))

    noise = gaussian_filter(np.random.default_rng(18).random((HEIGHT, WIDTH)), (7, 18))
    noise = np.clip((noise - .5) / (.85 * noise.std()), -1, 1)
    lifetime = .51 + .14 * noise + .11 * np.sin(X / 23 + Y / 33) - .15 * (Y / HEIGHT)
    closing = [loop[0]] + [disperse(loop[0], i / (EXIT_FRAMES - 1), lifetime) for i in range(1, EXIT_FRAMES)]
    assert closing[-1].getchannel("A").getbbox() is None
    write_atlas(loop, 6, "BrasaCiclo.png")
    write_atlas(closing, 5, "BrasaDisolucion.png")


if __name__ == "__main__":
    main()

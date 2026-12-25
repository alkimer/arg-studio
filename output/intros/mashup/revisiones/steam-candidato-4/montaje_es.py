"""Versión subtitulada de Steam. Ejecutar después de montaje.py."""
import shutil
import subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageFont, ImageDraw
from montaje import shots, ROOT, DEST, FF, RATE, SOURCE, offer

ES = SOURCE.with_name("trailer-candidato-3-ES.mp4")
OUT = ROOT / "steam-candidato-4-ES.mp4"
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
# Cuadros de Steam, fin exclusivo. La frase de Hendrix continúa en dos planos más.
CUES = [
    (8, 47, "Un día, el mundo", 960, 982, False),
    (47, 98, "olvidó la música real.", 1370, 964, False),
    (464, 500, "Te devolvemos la vida.", 960, 975, True),
    (501, 578, "A cambio, devolvele la música real al mundo.", 960, 975, True),
    (581, 632, "Reuní a tu vieja banda de rock.", 960, 975, True),
]


def subtitle(folder, cue):
    start, stop, text, x, y, boxed = cue
    layer = Image.new("RGBA", (1920, 1080))
    pen = ImageDraw.Draw(layer)
    font = ImageFont.truetype(FONT, 48 if boxed else 49)
    if boxed:
        w = round(font.getlength(text)/2) + 24
        pen.rectangle((x-w,y-47,x+w,y+47), fill=(5,5,6,217))
    pen.text((x,y), text, font=font, fill="#fff8ea", anchor="mm",
             stroke_width=1 if boxed else 4, stroke_fill="#090b0d")
    path = folder / f"sub-{start}.png"
    layer.save(path)
    return start, stop, path


def decode(at, first, count, subs):
    # El original inglés de este plano está limpio, sin subtítulos incrustados.
    src = SOURCE if at == offer else ES
    args = FF + ["-ss",f"{first/RATE:.8f}", "-i",str(src)]
    filters = ["[0:v]setpts=PTS-STARTPTS[b0]"]
    i = 0
    for start, stop, path in subs:
        if start >= at+count or stop <= at:
            continue
        args += ["-i",str(path)]
        a, b = max(0, start-at), min(count, stop-at)-1
        filters.append(f"[b{i}][{i+1}:v]overlay=enable='between(n,{a},{b})'[b{i+1}]")
        i += 1
    if i:
        args += ["-filter_complex",";".join(filters),"-map",f"[b{i}]"]
    return args+["-frames:v",str(count),"-an","-pix_fmt","yuv420p","-f","rawvideo","-"]


def audio_hash(movie):
    return sp.check_output(FF+["-i",str(movie),"-map","0:a","-c","copy","-f","hash","-"])


def render():
    with TemporaryDirectory(dir=ROOT) as temp:
        movie = Path(temp) / OUT.name
        subs = [subtitle(Path(temp), cue) for cue in CUES]
        encode = FF+["-f","rawvideo","-pix_fmt","yuv420p","-s","1920x1080","-r",str(RATE),
            "-i","-","-i",str(DEST),"-map","0:v","-map","1:a","-c:a","copy",
            "-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p",
            "-colorspace","bt709","-color_trc","bt709","-color_primaries","bt709",
            "-color_range","tv","-video_track_timescale","24000","-metadata","title="+OUT.stem,
            "-metadata:s:a:0","language=eng","-movflags","+faststart",str(movie)]
        with sp.Popen(encode, stdin=sp.PIPE) as out:
            for label, at, first, count in shots:
                print(at, label, flush=True)
                with sp.Popen(decode(at, first, count, subs), stdout=sp.PIPE) as inp:
                    shutil.copyfileobj(inp.stdout, out.stdin, 1024*1024)
                    if inp.wait():
                        raise RuntimeError(label)
            out.stdin.close()
            if out.wait():
                raise RuntimeError("Falló el codificador")
        frames = sp.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries",
                                  "stream=nb_frames","-of","csv=p=0",str(movie)])
        if int(frames) != 1800 or audio_hash(movie) != audio_hash(DEST):
            raise RuntimeError("Revisar duración o mezcla")
        movie.replace(OUT)


if __name__ == "__main__":
    render()

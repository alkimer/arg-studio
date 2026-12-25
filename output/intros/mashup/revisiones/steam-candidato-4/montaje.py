"""Render de Steam en inglés. Editar en cuadros de 24 fps, nunca retimar."""
import subprocess as sp
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "trailer-candidato-3/trailer-candidato-3.mp4"
DRIVER = Path.home() / "Documents/BlenderProjects/intros/mashup/media/borrador20/son_B1.wav"
DEST = ROOT / "steam-candidato-4.mp4"
FF = ["ffmpeg", "-v", "error", "-nostdin"]
RATE = 24
SPF = 48000 // RATE
shots = []
def shot(label, first, stop):
    dest = sum(n for _, _, _, n in shots)
    assert stop > first and 0 <= first < stop <= 3424
    shots.append((label, dest, first, stop - first))
    return dest

shot("MP3 y botón del rayo",1205,1252)
shot("Elegir el parlante con el cursor",1252,1279)
shot("Cristian apunta",1313,1331)
shot("Descarga",1331,1353)
shot("Fin del rayo",1381,1408)
shot("Notas en el parlante",1434,1455)
shot("POINT. CLICK. ROCK.",1474,1516)
event = shot("Despertador, TV y piano",102,276)
heaven = shot("Cielo y expediente",348,432)
offer = shot("La oferta de Hendrix",538,598)
beam = shot("La morgue",966,1024)
band = shot("Opciones de diálogo con la banda",2381,2433)
intercom = shot("Interacción en la puerta",1524,1566)
driver = shot("Chofer y doce oyentes",1602,1842)
travel = shot("REAL WORLD LOCATIONS",1842,1896)
shot("Cristian abraza a Wipi",2159,2210)
shot("Marcar el número",2643,2702)
call = shot("Wipi llama al chofer",2702,2774)
church = shot("Iglesia y órgano",2774,2918)
shot("RECORD ONE SONG.",2918,3020)
shot("LIVE.",3020,3040)
shot("Público",3040,3064)
shot("Telón",3064,3160)
shot("Título",3160,3256)
shot("Wipi",3256,3400)
shot("#SAVETHEMUSIC",3400,3424)
assert (event, offer, intercom, driver, travel, church) == (204,462,632,674,914,1150)
assert sum(n for _, _, _, n in shots) == 1800

def read_sound(path):
    raw = sp.check_output(FF+["-i",str(path),"-vn","-ar","48000","-ac","2","-f","f32le","-"])
    return np.frombuffer(raw, dtype="<f4").reshape(-1,2)

def mix(path):
    c3 = read_sound(SOURCE)
    sound = np.zeros((1800*SPF,2),np.float32)
    def add(at, src, length, env, audio=c3):
        a,b = at*SPF,src*SPF
        size = length*SPF
        points,levels = zip(*env)
        gain = np.interp(np.arange(size), np.array(points)*SPF, 10**(np.array(levels)/20))
        sound[a:a+size] += audio[b:b+size]*gain[:,None]
    # La narración deja entrar la guitarra en el primer cuadro del impacto.
    add(0,0,103,[(0,0),(99,0),(103,-100)])
    add(98,932,116,[(0,-95),(.14,0),(99,0),(109,-12),(116,-95)])
    add(event,102,176,[(0,-90),(2,0),(171,0),(176,-90)])
    add(heaven-2,346,86,[(0,-90),(3,0),(84,0),(86,-90)])
    add(offer,538,170,[(0,-95),(1,0),(169,0),(170,-95)])
    # Segundo pasaje instrumental, con espacio para la voz del Bar 27.
    add(beam,1050,driver+104-beam,[(0,-95),(7,-16),(106,-15),(113,-14),
        (121,0),(151,0),(160,-19),(192,-24),(238,-31),(driver+104-beam,-95)])
    add(driver,0,240,[(0,-90),(.2,0),(237,0),(240,-95)],read_sound(DRIVER))
    # Conservar la cola original hasta el último cuadro, incluido el silencio de LIVE.
    at = travel-108
    add(at,at+1624,1800-at,[(0,-95),(23,-29),(77,-23),(97,-18),(110,0)])
    assert np.isfinite(sound).all()
    sound.tofile(path)

def render():
    with TemporaryDirectory(dir=ROOT) as td:
        audio = Path(td)/"stereo.raw"
        movie = Path(td)/DEST.name
        mix(audio)
        encode = FF+["-f","rawvideo","-pix_fmt","yuv420p","-s","1920x1080","-r","24","-i","-",
            "-f","f32le","-ar","48000","-ac","2","-i",str(audio),"-map","0:v","-map","1:a",
            "-c:v","libx264","-crf","15","-preset","veryfast","-pix_fmt","yuv420p","-colorspace","bt709",
            "-color_trc","bt709","-color_primaries","bt709","-color_range","tv","-video_track_timescale","24000",
            "-c:a","aac","-b:a","256k","-af","alimiter=limit=0.87:level=false:latency=true",
            "-metadata","title=steam-candidato-4","-metadata:s:a:0","language=eng","-movflags","+faststart",str(movie)]
        with sp.Popen(encode, stdin=sp.PIPE) as out:
            for label,dest,first,n in shots:
                print(dest,first,n,label,flush=True)
                decode = FF+["-ss",f"{first/RATE:.8f}","-i",str(SOURCE),"-frames:v",str(n),
                    "-an","-pix_fmt","yuv420p","-f","rawvideo","-"]
                with sp.Popen(decode,stdout=sp.PIPE) as inp:
                    shutil.copyfileobj(inp.stdout,out.stdin,1024*1024)
                    if inp.wait():
                        raise RuntimeError(label)
            out.stdin.close()
            if out.wait():
                raise RuntimeError("Falló el codificador")
        frames = sp.check_output(["ffprobe","-v","error","-select_streams","v","-show_entries",
            "stream=nb_frames","-of","csv=p=0",str(movie)])
        assert int(frames) == 1800
        movie.replace(DEST)

if __name__ == "__main__":
    render()

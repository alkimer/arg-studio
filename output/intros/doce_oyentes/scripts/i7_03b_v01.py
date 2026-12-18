#!/usr/bin/env python3
"""Recrear las dos pruebas de montaje I7 con las ilustraciones guardadas y la toma de Jim."""
from pathlib import Path
import subprocess as sp
import os
import numpy as np
from scipy.io.wavfile import write
from scipy.signal import butter, sosfilt

intro = Path(__file__).resolve().parents[1]
media = Path(os.getenv("DOCE_MEDIA", Path.home() / "Documents/BlenderProjects/intros/doce_oyentes/media"))
voice = media / "corte03/jim0.mp3"
out = intro / "revisiones/03B-I7-v01"
out.mkdir(exist_ok=True)
short = intro / "revisiones/03B-I7-Jim-y-microfono-v01.mp4"
long = intro / "revisiones/03B-Pub-telon-y-Jim-v01.mp4"
rate = 48000
cut = 25
def ff(*args):
    sp.run(["ffmpeg", "-y", "-v", "error", *map(str,args)],check=True)

# Último golpe seco de la cuenta y su eco eléctrico al cambiar de lugar.
rng = np.random.default_rng(706)
t = np.arange(rate*4) / rate
fx = np.zeros_like(t)
def pulse(x, begin, peak):
    i = round(begin*rate)
    fx[i:i+len(x)] += x * peak / np.max(np.abs(x))
u = t[:rate//4]
wood = sum(a*np.sin(2*np.pi*f*u)*np.exp(-k*u) for a,f,k in
           [(1,740,60),(.68,1680,87),(.52,2580,114),(.35,4100,190)])
wood += rng.normal(size=len(u))*.6*np.exp(-400*u)
pulse(wood,.024,.37)
pulse(wood,.047,.046)
pulse(wood,.072,.018)
static = rng.normal(size=len(u))
click = sosfilt(butter(2, [420,6900], btype="bandpass", fs=rate, output="sos"),static)
click *= np.exp(-490*u) + .32*np.exp(-430*np.abs(u-.012))
click += .37*np.sin(2*np.pi*(220*u-420*u**2))*np.exp(-56*u)
pulse(click,cut/24,.25)
pulse(click,cut/24+.048,.032)
# Fondo muy bajo, con zumbido de la línea después del corte.
hum = np.maximum(t-cut/24,0)
fx += .0024*np.sin(2*np.pi*100*hum)*np.exp(-1.4*hum)
fx += sosfilt(butter(2,[90,1050],btype='bandpass', fs=rate,output='sos'),rng.normal(size=len(t)))*.004
fx *= np.clip(t*150,0,1)*np.clip((4-t)*8,0,1)
write(out/"Baqueta-y-chasquido.wav",rate,(fx*32767).round().astype('<i2'))
mix = out/"I7-mezcla.wav"
ff("-i",voice,"-i",out/"Baqueta-y-chasquido.wav","-filter_complex",
   "[0:a]aresample=48000,adelay=250:all=1,atrim=duration=4,afade=t=out:st=3.93:d=0.065[voz];"
   "[voz][1:a]amix=inputs=2:duration=longest:normalize=0,atrim=end_sample=192000[a]",
   "-map","[a]","-ar",rate,"-ac",2,"-c:a","pcm_s24le",mix)

def subtitles(offset):
    def ts(ms):
        return f"00:00:{offset + ms//1000:02d},{ms%1000:03d}"
    srt = out / f"ES-{offset}s.srt"
    srt.write_text(f"1\n{ts(1042)} --> {ts(1920)}\n¿Alerta de tsunami?\n\n"
                   f"2\n{ts(2000)} --> {ts(3980)}\n¡Cristian, estamos en La Pampa!\n",encoding='utf-8')
    return srt

# En el corte, centro de la punta (916,203) sobre el centro de la rejilla (958,231).
# Se usan cuadros fijos para probar el montaje, sin interpolar el gesto.
common = ["-map","[v]","-map","[a]","-map","3:s:0","-map_metadata","-1",
          "-c:v","libx264","-pix_fmt","yuv420p","-preset","fast","-crf","15","-r","24",
          "-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",
          "-c:a","aac","-b:a","224k","-ar","48000","-ac","2","-c:s","mov_text",
          "-metadata:s:s:0","language=spa","-metadata:s:a:0","language=eng",
          "-disposition:s:0","0","-movflags","+faststart"]
def still(label,geom,length,name):
    return (f"[{label}:v]{geom},scale=1920:1080:flags=lanczos:out_color_matrix=bt709,"
            f"setsar=1,format=yuv420p,loop=loop={length-1}:size=1:start=0,"
            f"settb=1/24,setpts=N[{name}];")
ff("-framerate",24,"-i",intro/"arte/I7/v01/03B-I7-Jim-v01.png","-framerate",24,"-i",intro/"arte/I7/v01/03B-I7-Microfono-v01.png",
   "-i",mix,"-i",subtitles(0),"-filter_complex",
   still(0,"crop=1672:940:0:0",cut,"j")+still(1,"crop=1536:864:116:44",96-cut,"m")+
   "[j][m]concat=n=2:v=1:a=0[v];[2:a]anull[a]",*common,short)
ff("-i",intro/"revisiones/02B-Pub-y-telon-v07.mp4","-i",short,"-i",mix,"-i",subtitles(5),
   "-filter_complex","[0:v]setsar=1,setpts=PTS-STARTPTS[p];[1:v]setpts=PTS-STARTPTS[j];"
   "[p][j]concat=n=2:v=1:a=0[v];[0:a]aresample=48000,atrim=end_sample=240000,asetpts=PTS-STARTPTS[puba];"
   "[puba][2:a]concat=n=2:v=0:a=1[a]",*common,long)


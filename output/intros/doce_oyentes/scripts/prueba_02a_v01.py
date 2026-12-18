"""02A. Estudio de ritmo sin placas. Python 3, scipy, numpy, ffmpeg, 48 kHz, 24 fps.
No escribe en Blender. Uso: python3 prueba_02a_v01.py salida_nueva.mp4
"""
from pathlib import Path
import subprocess as sp
import sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

intro = Path(__file__).resolve().parents[1]
art = intro / "arte/C-GIRA/01D/v02"
fx = Path.home() / "Documents/BlenderProjects/intro_media/v2_apertura"
S = 48000
rng = np.random.default_rng(12027)
def time(t):
    return np.arange(round(t*S))/S

def filt(x, hz, mode='low', order=2):
    return sosfilt(butter(order,hz,btype=mode,fs=S,output='sos'),x,axis=0)

def level(x,db):
    return x * (10**(db/20) / max(1e-6,np.sqrt(np.mean(x*x))))

def fade(t, a, b):
    return np.clip(t/a,0,1)*np.clip((t[-1]-t)/b,0,1)

def string(t,hz,mute):
    # Cuerda pulsada, ataque, inarmonicidad, vibrato corto y carga de púa
    pos=rng.uniform(.115,.174)
    bend=.009*np.exp(-t*45)+.003*np.sin(t*31)*np.minimum(t*3,1)
    f=2*np.pi*hz*np.cumsum(1+bend)/S
    signal=np.zeros_like(t)
    for h in range(1,24):
        signal+=np.sin(np.pi*pos*h)/h**1.35 * np.sin(h*f*(1+0.000023*h*h))*np.exp(-t*(1.6+h*.52+mute*13))
    return signal+.072*rng.normal(size=len(t))*np.exp(-t*155)

def riff():
    # Dos compases, rejilla de semicorcheas. Acentos y apagados entre acordes.
    seq=[(0,40,3,0),(3,40,1,1),(4,40,1,1),(6,43,2,0),(8,45,3,0),(11,40,1,1),(12,43,2,0),(14,40,1,1),
         (16,40,3,0),(19,40,1,1),(20,40,1,1),(22,43,2,0),(24,50,3,0),(27,48,2,0),(29,47,1,0),(30,40,2,0)]
    g=np.zeros((4*S,2))
    # Solo el ataque de dos rasgueos de los efectos del juego, antes del golpe.
    strikes=[]
    for number in (2,4):
        src=intro.parents[1]/f"sonidos/cristian_kurt/guitarra_{number}.mp3"
        raw=sp.check_output(["ffmpeg","-v","error","-i",str(src),"-ss","0.105","-t","0.4","-ar",str(S),"-ac","1","-f","f32le","-"])
        strikes.append(np.frombuffer(raw,"<f4"))
    bass=np.zeros(4*S)
    for j,n,d,mute in seq:
        start=j*S//8
        length=d/8-.014
        hz=440*2**((n-69)/12)
        t=time(length)
        sub=2*np.pi*hz/2*(t+.00027*(1-np.exp(-t*114)))
        bass[start:start+len(t)]=np.tanh(1.75*np.sin(sub)+.55*np.sin(2*sub))*np.exp(-t*(1+4*mute))*fade(t,.003,.019)
        for c in (0,1):
            origin=start+int(S*(c*.009+rng.uniform(0,.003)))
            chord=np.zeros(len(t))
            for k,h in enumerate([1,1.5,2]):
                if mute and k==2:continue
                offset=round(S*.0032*k)
                freq=hz*h*(1+rng.normal(0,.0018)+(.001 if c else -.001))
                part=string(t,freq,mute)
                chord[offset:]+=part[:len(t)-offset]*(1-.16*k)
            chord*=fade(t,.00065,.016)
            pre=filt(chord,135,'high')+.7*filt(chord,900,'high')
            amp=np.tanh(pre*6.5)
            amp=np.tanh(amp*1.7+filt(amp,1600,'high')*.9)
            cab=filt(filt(amp,100,'high'),4300+250*c,'low',4)
            cab+=.55*filt(cab,[1300,2750],'bandpass')
            pick=np.interp(t*S*hz/82.407,np.arange(len(strikes[c])),strikes[c],right=0)
            pick*=fade(t,.0006,.035)*np.exp(-t*(3+mute*9))
            cab=cab*.42+pick*2.7
            g[origin:origin+len(t),c]=cab*fade(t,.0005,.013)*(.73 if mute else 1)
    kit=np.zeros_like(bass)
    def hit(j,wave):
        st=round(j*S/8)
        n=min(len(wave),len(kit)-st)
        kit[st:st+n]+=wave[:n]
    for j in [0,3,6,8,11,14,16,19,22,24,27,30]:
        t=time(.32)
        kick=np.sin(2*np.pi*(55*t+2.12*(1-np.exp(-64*t))))*np.exp(-t*14)
        hit(j,(np.tanh(1.55*kick)+.35*rng.normal(size=len(t))*np.exp(-t*340))*1.3)
    for j in [4,12,20,28]:
        t=time(.39)
        shell=np.sin(2*np.pi*(186*t+.48*(1-np.exp(-130*t))))+.33*np.sin(2*np.pi*335*t)
        snares=filt(rng.normal(size=len(t)),[1200,9800],'bandpass')
        hit(j+.025,.89*shell*np.exp(-t*22)+.68*snares*np.exp(-t*12))
    for j in range(0,32,2):
        crash=j in [0,8,16,24,30]
        t=time(.88 if crash else .17)
        hat=filt(rng.normal(size=len(t)),[3900 if crash else 7200,15000],'bandpass')
        hit(j,hat*np.exp(-t*(4.3 if crash else 27))*(.24 if crash else .16))
    band=level(.79*g+.21*g[:,::-1],-16.4)+level(bass[:,None],-22)+level(kit[:,None],-19)
    for c in (0,1):
        t=time(.24)
        ir=filt(rng.normal(size=len(t)),4900)*np.exp(-t*20)*(t>.014)
        band[:,c]+=.16*fftconvolve(band[:,c],ir/np.linalg.norm(ir))[:len(band)]
    return np.tanh(band*1.38)*fade(time(4),.002,.009)[:,None]

def sound():
    mix=np.zeros((7*S,2))
    mix[:4*S]=riff()
    # Crowd Cheer de FoolBoyMedia, CC0, según CREDITOS.txt del proyecto.
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(fx/'crowd_cheer_2.mp3'),'-t','3.0','-ar',str(S),'-ac','2','-f','f32le','-'])
    voice=np.frombuffer(raw,'<f4').reshape(-1,2)
    t=np.arange(len(voice))/S
    u=np.clip((t-1.22)/.35,0,1)[:,None]
    crowd=level(filt(voice,5600),-13.8)*(1-u)+level(filt(voice,470,'low',4),-20)*u
    env=np.interp(t,[0,.18,.375,.63,1.16,1.48,1.8,2.18,3],[0,.12,.7,1,.88,.62,.27,0,0])
    start=round(3.625*S)
    mix[start:start+len(t)]+=crowd*env[:,None]
    return mix

def render(dest):
    if dest.exists(): raise FileExistsError(dest)
    with tempfile.TemporaryDirectory() as tmp:
        wave=Path(tmp)/'mix.f32'
        sound().astype('<f4').tofile(wave)
        args=['ffmpeg','-v','error','-n']
        for key,n in [('I5',4),('I6',3)]:
            src,=art.glob('01D-'+key+'-*.png')
            args+=['-loop','1','-framerate','24','-t',str(n),'-i',str(src)]
        args+=['-f','f32le','-ar',str(S),'-ac','2','-i',str(wave)]
        graph='[0:v][1:v]concat=n=2:v=1:a=0,scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p[v];[2:a]alimiter=limit=0.84:level=false:latency=true,volume=-5dB[a]'
        sp.run(args+['-filter_complex',graph,'-map','[v]','-map','[a]','-t','7','-r','24','-c:v','libx264','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-crf','15','-preset','fast','-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],check=True)
if __name__=='__main__':
    render(Path(sys.argv[1]))

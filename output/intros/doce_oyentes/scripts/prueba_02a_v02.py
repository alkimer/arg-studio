"""02A v02. Estudio de sonido de espera. Uso: python3 prueba_02a_v02.py nuevo.mp4
Se copia la pista H264 de la v01 y se recompone la mezcla a 48 kHz.
"""
from pathlib import Path
import subprocess as sp
import sys
import numpy as np
from scipy.signal import stft, istft, fftconvolve
from scipy.ndimage import median_filter, gaussian_filter
from prueba_02a_v01 import S, intro, fx, riff, level, time, fade, filt

def sala():
    # Aislar silbidos sostenidos de Crowd Cheer (FoolBoyMedia, CC0).
    # El audio original de la ovación nunca se mezcla en directo.
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(fx/'crowd_cheer_2.mp3'),
                         '-t','1.42','-ar',str(S),'-ac','1','-f','f32le','-'])
    x=np.frombuffer(raw,'<f4')
    f,t,z=stft(x,S,nperseg=2048,noverlap=1792)
    band=(f>2340)&(f<3270)
    m=abs(z[band])
    tone=median_filter(m,(1,7))
    background=median_filter(m,(23,1))
    mask=gaussian_filter(np.clip((tone/(background+1e-7)-1.9)/3.5,0,1),(.68,1.3))
    iso=np.zeros_like(z)
    iso[band]=z[band]*mask
    wh=istft(iso,S,nperseg=2048,noverlap=1792)[1][int(.32*S):int(1.26*S)]
    wh=wh*fade(np.arange(len(wh))/S,.03,.085)
    rng=np.random.default_rng(2702)
    T=time(3.375)
    def pan(p):
        return np.sqrt([1-p,1+p])
    # Murmullo grave de disconformidad, con voces que se superponen a destiempo.
    low=np.zeros((len(T),2))
    for k in range(62):
        start=rng.uniform(-.65,1.25)
        length=rng.uniform(.74,1.86)
        u=(T-start)/length
        ix=(u>0)&(u<1)
        u=u[ix]
        pitch=rng.uniform(112,235)*(1+.048*np.sin(u*10+rng.uniform(0,6))+.09*np.sin(u*4.4)-.10*u)
        phase=2*np.pi*np.cumsum(pitch)/S+rng.uniform(0,6)
        formant=rng.uniform(315,440)
        v=np.zeros(len(u))
        for h in range(1,8):
            v+=np.sin(h*phase)*(.09/h+np.exp(-((pitch*h-formant)/116)**2)+.25*np.exp(-((pitch*h-855)/180)**2))
        env=np.interp(u,[0,.07,.19,.58,1],[0,.38,1,.85,0])
        low[ix]+=(v*env)[:,None]*pan(rng.uniform(-.92,.92))
    bed=level(filt(rng.normal(size=low.shape),[240,1210],'bandpass'),-33)
    # Rescatar la textura lejana de las voces, suprimiendo los transitorios.
    r=sp.check_output(['ffmpeg','-v','error','-ss','5.55','-i',str(fx/'crowd_cheer_2.mp3'),
                       '-t','3.5','-ar',str(S),'-ac','2','-f','f32le','-'])
    wash=np.frombuffer(r,'<f4').reshape(-1,2)
    diffuse=np.zeros_like(low)
    for ch in (0,1):
        fr,_,spec=stft(wash[:,ch],S,nperseg=2048,noverlap=1792)
        mag=abs(spec)
        avg=median_filter(mag,(1,17))
        damp=np.clip(avg/(mag+1e-7),0,1)
        spec*=damp**1.45
        spec[fr>1830]=0
        diffuse[:,ch]=istft(spec,S,nperseg=2048,noverlap=1792)[1][:len(T)]
    voices=level(low,-23.5)+bed+level(diffuse,-14.8)
    whistles=np.zeros_like(low)
    for offset,rate,p,db in [(.195,.98,-.51,-26),(.41,.79,.63,-32),(.94,.895,.28,-26),(1.26,1.037,-.69,-32)]:
        pos=np.arange(0,len(wh)-1,rate)
        y=np.interp(pos,np.arange(len(wh)),wh)
        i=round(offset*S)
        whistles[i:i+len(y)]+=level(y,db)[:,None]*pan(p)
    room=voices+whistles
    for ch in (0,1):
        s=time(1.12)
        ir=filt(rng.normal(size=len(s)),5100)*np.exp(-s*5.3)*(s>.029)
        room[:,ch]+=0.46*fftconvolve(room[:,ch],ir/np.linalg.norm(ir))[:len(T)]
    # Al bloquearse delante del telón, desaparecen primero los agudos.
    duck=np.clip((T-1.61)/.29,0,1)[:,None]
    room=room*(1-duck)+filt(room,450,'low',4)*duck
    env=np.interp(T,[0,.15,.375,.72,1.39,1.67,1.97,2.18,3.375],[0,.18,.68,1,1,.72,.26,0,0])
    return room*env[:,None]

def render(dest):
    if dest.exists(): raise FileExistsError(dest)
    mix=np.zeros((7*S,2))
    mix[:4*S]=riff()
    mix[round(3.625*S):]+=sala()
    src=intro/'revisiones/02A-Ensayo-y-telon-v01.mp4'
    sp.run(['ffmpeg','-v','error','-n','-i',str(src),'-f','f32le','-ar',str(S),'-ac','2','-i','-',
            '-map','0:v:0','-map','1:a:0','-c:v','copy',
            '-af','alimiter=limit=0.84:level=false:latency=true,volume=-5dB',
            '-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],
           input=mix.astype('<f4').tobytes(),check=True)
if __name__=='__main__':
    render(Path(sys.argv[1]))

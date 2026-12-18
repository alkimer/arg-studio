"""Maqueta de 9 s. Inserta el pub sin cambiar las dos tomas del piloto."""
from pathlib import Path
import subprocess as sp
import sys
import numpy as np
from scipy.signal import fftconvolve, stft, istft, resample_poly
from scipy.ndimage import median_filter, gaussian_filter
from prueba_02a_v02 import sala, fx, riff, level, S, intro

REV=intro/'revisiones'
PUB=REV/'02B-Pub-v02'
def voices():
    # Extraer voces sostenidas de la grabación CC0, filtrando golpes cortos.
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(fx/'crowd_cheer_2.mp3'),'-t','4',
                         '-ar',str(S),'-ac','2','-f','f32le','-'])
    mix=np.frombuffer(raw,'<f4').reshape(-1,2)
    bed=np.zeros_like(mix)
    for i in range(2):
        f,t,z=stft(mix[:,i],S,nperseg=2048,noverlap=1792)
        h=median_filter(abs(z),(1,23))
        p=median_filter(abs(z),(31,1))
        mask=gaussian_filter(h**3/(h**3+(2.5*p)**3+1e-14),(.7,1.5))
        z*=mask*((f>165)&(f<2250))[:,None]
        bed[:,i]=istft(z,S,nperseg=2048,noverlap=1792)[1][:len(mix)]
    return bed

def soundtrack():
    out=np.zeros((9*S,2))
    out[:4*S]=riff()
    # Mismo ambiente que el piloto, con la entrada de público anticipada al corte.
    out[round(5.625*S):]+=sala()
    crowd=voices()
    n=round(3.75*S)
    t=np.arange(n)/S
    gritos=level(resample_poly(crowd,7,6,axis=0)[round(.76*S):round(.76*S)+n],-16)
    gritos+=level(resample_poly(crowd[:,::-1],5,4,axis=0)[S:S+n],-21)
    # Solapar dos grupos de voces a destiempo, conservando el silencio final.
    club=sala()
    people=np.zeros_like(gritos)
    people[:len(club)]+=club
    people[S:]+=club[:n-S,::-1]*.7
    env=np.interp(t,[0,.12,.36,.70,1.2,1.84,2.3,2.72,3.15,3.73],[0,.11,.68,1,.91,.85,1,.84,.50,0])
    out[round(3.74*S):round(3.74*S)+n]+=(gritos+level(people,-20))*env[:,None]
    # Un par de reclamos aislados en los laterales y varias voces a distancia.
    rng=np.random.default_rng(127)
    shouts=np.zeros_like(out)
    for k,start,pan,db,rate in [(2,3.92,-.48,-15,1.02),(4,4.18,.38,-19,.89),
                                 (3,4.59,.66,-18,.98),(2,4.89,.13,-21,.82),
                                 (4,5.22,-.57,-16,1.10),(3,5.63,-.36,-20,.85),
                                 (2,5.99,.42,-21,1.13)]:
        path=PUB/'sonido'/f'pub-{k}.mp3'
        raw=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-ar',str(S),'-ac','1','-f','f32le','-'])
        x=np.frombuffer(raw,'<f4')
        x=np.interp(np.arange(0,len(x)-1,rate),np.arange(len(x)),x)
        x=level(x,db)
        x*=np.clip(np.arange(len(x))/(.045*S),0,1)*np.clip(np.arange(len(x))[::-1]/(.135*S),0,1)
        i=round(start*S)
        shouts[i:i+len(x)]+=x[:,None]*np.sqrt([1-pan,1+pan])
    for c in (0,1):
        t=np.arange(round(.55*S))/S
        ir=rng.normal(size=len(t))*np.exp(-t*8)*(t>.023)
        shouts[:,c]+=.55*fftconvolve(shouts[:,c],ir/np.linalg.norm(ir))[:len(shouts)]
    out+=shouts
    return out.astype('<f4')

def render(moving=None,first=0):
    base=REV/'02B-Ensayo-y-telon-v01.mp4'
    pub=['-i',str(moving)] if moving else ['-loop','1','-framerate','24','-i',str(PUB/'Pub-escenario-v02.png')]
    dest=REV/('02B-Ensayo-pub-telon-v03.mp4' if moving else '02B-Ensayo-pub-telon-v02.mp4')
    filters=('[0:v]split=2[s][c];[s]trim=end_frame=96,setpts=PTS-STARTPTS,setsar=1[a];'
             f'[1:v]fps=24,trim=start_frame={first}:end_frame={first+48},setpts=PTS-STARTPTS,'
             'scale=1920:1080:flags=lanczos,format=yuv420p,setsar=1[b];'
             '[c]trim=start_frame=96:end_frame=168,setpts=PTS-STARTPTS,setsar=1[d];'
             '[a][b][d]concat=n=3:v=1:a=0[v]')
    sp.run(['ffmpeg','-v','error','-n','-i',str(base),*pub,'-f','f32le','-ar',str(S),'-ac','2','-i','-',
            '-filter_complex',filters,'-map','[v]','-map','2:a','-r','24','-c:v','libx264','-preset','fast',
            '-crf','15','-pix_fmt','yuv420p','-af','alimiter=limit=0.84:level=false:latency=true,volume=-5dB',
            '-c:a','aac','-b:a','256k','-movflags','+faststart',str(dest)],input=soundtrack().tobytes(),check=True)
if __name__=='__main__':
    render(*([Path(sys.argv[1]),int(sys.argv[2])] if len(sys.argv)>1 else []))
    suffix='v03' if len(sys.argv)>1 else 'v02'
    sp.run(['ffmpeg','-v','error','-n','-ss','4','-i',str(REV/f'02B-Ensayo-pub-telon-{suffix}.mp4'),
            '-t','5','-c:v','libx264','-preset','fast','-crf','15','-af','afade=t=in:d=0.012',
            '-c:a','aac','-b:a','256k','-movflags','+faststart',str(REV/f'02B-Pub-y-telon-{suffix}.mp4')],check=True)

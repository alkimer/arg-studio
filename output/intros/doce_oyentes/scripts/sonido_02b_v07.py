"""Capa local de chiflidos, abucheos y objetos de 02B v07. Estéreo 48 kHz."""
from pathlib import Path
import subprocess as sp
import numpy as np
from scipy.signal import fftconvolve, stft, istft
from scipy.ndimage import gaussian_filter,median_filter
from scipy.io.wavfile import write
from prueba_02a_v01 import S, intro, fx, filt,level,time,fade
rev=intro/'revisiones'
out=rev/'02B-Pub-v07'
rng=np.random.default_rng(1207)
def read(src,channels=2,end=9):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(src),'-t',str(end),'-ac',str(channels),'-ar',str(S),'-f','f32le','-']),'<f4').reshape(-1,channels).astype(float)

def add(track,mono,at,pan,db):
    a=int(round(S*at))
    j=max(0,-a)
    x=level(mono,db)[j:j+len(track)-max(a,0)]
    track[max(a,0):max(a,0)+len(x)] += x[:,None]*np.sqrt([1-pan,1+pan])

def whistles():
    # Aislar los chiflidos de la toma CC0, sin incorporar los aplausos.
    x=read(fx/'crowd_cheer_2.mp3',1,1.45).ravel()
    f,_,z=stft(x,S,nperseg=2048,noverlap=1792)
    band=(f>2250)&(f<3400)
    m=abs(z[band])
    tone=median_filter(m,(1,7))
    noise=median_filter(m,(23,1))
    w=np.zeros_like(z)
    w[band]=z[band]*gaussian_filter(np.clip((tone/(noise+1e-8)-2.1)/3.2,0,1),(.68,1.3))
    wh=istft(w,S,nperseg=2048,noverlap=1792)[1][int(.32*S):int(1.27*S)]
    tr=np.zeros((3*S,2))
    for i,at in enumerate([-.24,-.16,.01,.087,.25,.42,.61,.76,.86,1.07,1.22,1.42,1.59,1.73,1.89,2.02]):
        speed=rng.uniform(.68,1.08)
        t=time(rng.uniform(.42,.96))
        u=np.cumsum(speed*(1+.016*np.sin(28*t+i)+.021*np.sin(45*t)+rng.uniform(-.1,.07)*t))
        sound=np.interp(u,np.arange(len(wh)),wh,right=0)*fade(t,.035,.1)
        add(tr,sound,at,rng.uniform(-.95,.95),-31 if i%4 else -26)
    # Más voces de los reclamos originales, superpuestas con ataques desfasados.
    for i,at in enumerate([-.12,.03,.24,.34,.45,.72,.86,1.01,1.18,1.38,1.58,1.86]):
        src=rev/'02B-Pub-v02'/'sonido'/('pub-%s.mp3'%([3,4,2][i%3]))
        v=read(src,1,1.2).ravel()
        x=np.interp(np.arange(0,len(v)-1,rng.uniform(.73,1.05)),np.arange(len(v)),v)
        add(tr,x*fade(np.arange(len(x))/S,.03,.12),at,rng.uniform(-.88,.88),rng.uniform(-27,-23))
    return tr

def impact(tr,at,pan,ratio,can=False):
    # Transitorio de madera y resonancias inarmónicas de vidrio o lata.
    t=time(.38)
    pulse=rng.normal(size=len(t))
    thump=(filt(pulse,[140,2000],'bandpass')*np.exp(-85*t)+.24*np.sin(2*np.pi*174*t)*np.exp(-44*t))
    add(tr,thump,at,pan,-32 if can else -27)
    metal=[611,955,1460,1960,2450,3680] if can else [734,1830,2572,3521,4850,6353]
    ring=sum(np.sin(2*np.pi*t*hz*ratio)*np.exp(-t*(24+hz/340))/(1+hz/3400) for hz in metal)
    ring+=1.42*filt(pulse,[1800,9900],'bandpass')*np.exp(-t*90)
    add(tr,ring,at,pan,-37 if can else -35)
    for i,d in enumerate([.074,.137,.176]):
        add(tr,ring*2**(-i),at+d,pan+.04,-42-3*i if not can else -43-2*i)
    if not can:
        for i in range(13):
            freq=rng.uniform(2900,8000)
            add(tr,np.sin(2*np.pi*t*freq)*np.exp(-t*rng.uniform(29,64)),at+rng.uniform(.016,.22),pan+rng.uniform(-.14,.14),rng.uniform(-53,-46))
def mix(events,extra=None):
    a=whistles()
    for at,pan,rate,can in events:
        impact(a,at/24,pan,rate,can)
    if extra is not None:
        a+=extra
    for ch in range(2):
        t=time(.57)
        ir=rng.normal(size=len(t))*np.exp(-t*8.9)*(t>.019)
        a[:,ch]+=.32*fftconvolve(a[:,ch],ir/np.linalg.norm(ir))[:len(a)]
    t=time(3)
    d=np.clip((t-2.)/.37,0,1)[:,None]
    a=(a*(1-d)+filt(a,700,'low',3)*d)*np.interp(t,[0,.02,1.96,2.14,2.53,2.78],[0,1,1,.78,.29,0])[:,None]
    for prefix,start in [('Pub-y-telon',0),('Ensayo-pub-telon',4)]:
        v=read(rev/('02B-'+prefix+'-v06.mp4'))[:(start+5)*S]
        z=v[S*start:S*(start+3)]
        y=z+a
        z[:]=y/(1+(np.abs(y)/.84)**6)**(1/6)
        write(out/(prefix+'.wav'),S,np.round(np.clip(v,-.999,.999)*32767).astype('<i2'))

if __name__=='__main__':
    x=read(out/'Pub-original-v07.mp4')
    # Alinear el audio de la misma toma con los gestos, sin tocar el final de I6.
    crowd=level(x[18*2000:18*2000+3*S],-18.5)
    mix([(23,-.22,1,False),(35,.36,.85,False),(43,.11,1.19,True)],crowd)

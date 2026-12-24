import numpy as np
from scipy import signal
from scipy.io.wavfile import write
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parent)
R=48000
T=np.arange(R*4)/R
out=np.zeros((len(T),2))
rng=np.random.default_rng(82)
rand=rng.uniform
def put(a):
 pan=rand(.1,.9)
 out[:]+=a[:,None]*np.sqrt([pan,1-pan])
def band(a,f,q):
 return signal.lfilter(*signal.iirpeak(f,q,fs=R),a)
def noise():return rng.standard_normal(len(T))
for i in range(104):
 d=rand(.6,2.7)
 u=np.clip((T-rand(-1.6,3.85))/d,0,1)
 env=np.sin(np.pi*u**.61)**.5
 f=rand(123,295)
 pitch=f*(1+.14*np.sin(4*u)-.17*u+.02*np.sin(T*rand(23,38))+.045*np.interp(T,np.linspace(0,4,55),rng.normal(size=55)))
 phase=np.cumsum(pitch/R)
 a=(phase%1-.5)+.11*noise()
 o=rand(.87,1.27)
 form=[410,840,2530] if i%5 else [750,1390,2750]
 put(env*(band(a,form[0]*o,4)+.55*band(a,form[1]*o,5)+.17*band(a,form[2]*o,6))*rand(.23,1))
for t,p,d in [(.29,1720,.63),(1.72,2030,.42),(2.61,1530,.8),(3.22,2120,.5)]:
 u=np.clip((T-t)/d,0,1)
 put(.058*np.sin(np.pi*u)**.4*np.sin(np.cumsum(2*np.pi/R*(p+154*np.sin(5*u)+39*np.sin(73*u)))))
for t in [.59,1.47,2.21,3.14,3.94]:
 for k in range(3):
  u=T-t-k*.074
  a=1/(k+1)*(u>=0)*np.exp(-np.maximum(0,u)*23)
  put(a*(.54*np.sin(710*u)+noise()*.18+.22*np.sin(2*np.pi*u*rand(1250,1360))+.13*np.sin(2*np.pi*u*rand(3120,3310))))
for i in range(2):
 h=noise()[:R]*np.exp(-np.arange(R)/7000)
 out[:,i]+=signal.fftconvolve(out[:,i],h)[:len(T)]*.012
out*=np.clip(np.minimum(T,4-T)*45,0,1)[:,None]
write('abucheos-guia-v01.wav',R,(np.tanh(out*1.27)*30000).astype('int16'))

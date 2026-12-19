"""G3 y G4 v01. Llegada y entrada a la casa de los padres: capturas reales de Unity en 4K, 2 s cada una. Sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/g3g4_05_v01.py"""
from pathlib import Path
import os
import cv2,numpy as np
from scipy.signal import butter,sosfilt
os.chdir(Path(__file__).resolve().parents[1])
import subprocess as sp
import g2_05_v01 as g
W,H,S=g.W,g.H,g.S;CAP,AU,read,write=g.CAP,g.AU,g.read,g.write
OUT=Path('revisiones/05-G3-G4-v01');G2=Path('revisiones/05-G2-v01/05-G2-Hackeo-v01.mp4');B10=Path('revisiones/04C-B10-v01/04C-B10-Living-v01.mp4')
VOZ=Path.home()/'Documents/BlenderProjects/intros/doce_oyentes/media/corte05/Wipi-Andre-teasing-B.mp3'
F3,F4=52,18   # primer cuadro usado de cada toma
def toma(f,a,x0,y0,w0,x1,y1,w1):
 p=sp.Popen(['ffmpeg','-v','error','-i',str(CAP/f),'-vf',f'select=between(n\\,{a}\\,{a+47}),scale=in_color_matrix=bt709,format=bgr24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE);r=[]
 for n in range(48):
  b=p.stdout.read(3840*2160*3);assert len(b)==3840*2160*3;i=np.frombuffer(b,np.uint8).reshape(2160,3840,3);t=n/47
  x,y,w=x0+(x1-x0)*t,y0+(y1-y0)*t,w0+(w1-w0)*t;k=W/w;assert x>=0 and y>=0 and x+w<=3840 and y+w*9/16<=2160
  r.append(cv2.warpAffine(i,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC))
 return r
def cuadros(f):
 c=cv2.VideoCapture(str(f));r=[]
 while 1:
  ok,i=c.read()
  if not ok:return r
  r.append(i)
def sonido():
 L=96*2000;lev=lambda a,db:a*10**(db/20)/np.sqrt(np.mean(a*a));m=np.zeros((L,2),np.float32)
 v=read(VOZ);v=lev(v[:int(12.9*S)],-19)[:L]   # misma ganancia que en B10
 ap=sosfilt(butter(2,900,btype='lowpass',fs=S,output='sos'),v,axis=0)*1.25;q=np.clip((np.arange(L)-46*2000)/(4*2000),0,1)[:,None];m+=(ap*(1-q)+v*q).astype(np.float32)
 gr=lev(read(AU/'Ambiente/iglesia_exterior_grillos_loop.wav')[:48*2000+4800],-37);gr[:4800]*=np.linspace(0,1,4800)[:,None];gr[-9600:]*=np.linspace(1,0,9600)[:,None];m[:len(gr)]+=gr
 fg=lev(read(AU/'Ambiente/Living/fuego_living_crepitar_loop.wav'),-40);fg=np.tile(fg,(2,1))[:48*2000];fg[:4800]*=np.linspace(0,1,4800)[:,None];m[48*2000:]+=fg
 s=read(g.SONG,.1)[:(g.N-g.HIT)*2000+L];z=10**(-17/20)/np.sqrt(np.mean(s[:(g.N-g.HIT)*2000]**2));s=s[(g.N-g.HIT)*2000:]*z   # la cancion de G2 se aleja
 m[:28*2000]+=s[:28*2000]*(.55*np.linspace(1,0,28*2000)**2)[:,None]
 x=abs(m);o=x>.55;m[o]=np.sign(m[o])*(.55+.3*np.tanh((x[o]-.55)/.3));return m
if __name__=='__main__':
 OUT.mkdir(exist_ok=True)
 a=toma('G3-frente-toma1-4K.mp4',F3,120,180,2960,160,200,2800);b=toma('G4-living-toma1-4K.mp4',F4,330,185,2940,470,215,2800)
 m=sonido();print('pico',abs(m).max())
 write(OUT/'05-G3-Frente-v01.mp4',a,m[:96000]);write(OUT/'05-G4-Living-v01.mp4',b,m[96000:]);write(OUT/'05-G3-G4-Casa-v01.mp4',a+b,m)
 p,q=cuadros(G2),cuadros(B10);ap=read(G2)[:192*2000][-72*2000:];aq=read(B10)[:216*2000];aq=np.vstack([aq,np.zeros((216*2000-len(aq),2),np.float32)])
 write(OUT/'05-G3-G4-con-contexto-v01.mp4',p[-72:]+a+b+q,np.vstack([ap,m,aq]))

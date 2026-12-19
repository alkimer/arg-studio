"""G1 v01. Descarga y Cristian incorporandose en la camilla. Usa gameplay/se_levanta_camilla_v2.mp4 porque la partida
nueva de Unity arranca con Cristian de pie. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/g1_05_v01.py"""
from pathlib import Path
import os,subprocess as sp,tempfile
import cv2,numpy as np
from scipy.signal import butter,sosfilt
os.chdir(Path(__file__).resolve().parents[1])
W,H,S,N,A0=1920,1080,48000,72,16   # A0: primer cuadro usado de la toma
IM=Path.home()/'Documents/BlenderProjects/intro_media';SRC=IM/'gameplay/se_levanta_camilla_v2.mp4';I7=Path('revisiones/04A-Jim-v01/Jim-A2.mp4')
OUT=Path('revisiones/05-G1-v01')
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
def read(f):return np.frombuffer(ff('-i',f,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
def frames(f):
 c=cv2.VideoCapture(str(f));r=[]
 while 1:
  ok,i=c.read()
  if not ok:return r
  r.append(i)
src=frames(SRC)[A0:A0+N];assert len(src)==N
Y,X=np.mgrid[:H,:W].astype(np.float32);core=np.exp(-(((X-W*.47)/900)**2+((Y-H*.5)/560)**2))[...,None]
def frame(n):
 t=n/(N-1);t=t*t*(3-2*t);w=1300-150*t;k=W/w;cx,cy=1085-10*t,612-22*t
 d=cv2.warpAffine(src[n],np.float32([[k,0,W/2-k*cx],[0,k,H/2-k*cy]]),(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
 b=cv2.GaussianBlur(d,(0,0),1.2);d=d+.35*(d-b)
 f=float(np.exp(-n/2.6)) if n<14 else 0   # un solo destello que baja, sin parpadeo
 d=d*(1+1.2*f)+np.float32([255,246,225])*f*(.55+.6*core)
 return np.clip(d,0,255).astype(np.uint8)
def sonido():
 T=N*S//24;m=np.zeros((T,2),np.float32);u=np.arange(T)/S;r=np.random.default_rng(12)
 bp=lambda lo,hi,x:sosfilt(butter(2,[lo,hi],btype='bandpass',fs=S,output='sos'),x,axis=0)
 z=bp(900,9000,r.standard_normal((T,2)));z*=((.35+.65*(np.sin(2*np.pi*50*u)>.2))*np.exp(-u/.16))[:,None]   # chispazo a 50 Hz
 g=np.sin(2*np.pi*(48*u+18*(1-np.exp(-u*9))/9))*np.exp(-u/.22)                                            # golpe grave
 m+=(.30*z/abs(z).max()+.34*g[:,None]).astype(np.float32)
 a=read(SRC)[A0*2000:A0*2000+T];a*=10**(-33/20)/np.sqrt(np.mean(a*a));m[:len(a)]+=a
 h=sum(np.sin(2*np.pi*f*u+p)/q for f,p,q in((100,0,1),(200,1,2.2),(300,2,4),(500,.5,7)));h*=10**(-41/20)/np.sqrt(np.mean(h*h));h*=np.clip((u-.15)/.5,0,1);m+=h[:,None].astype(np.float32)   # tubo fluorescente
 m[-480:]*=np.linspace(1,.0,480)[:,None];return m
def write(path,fr,mix):
 with tempfile.TemporaryDirectory() as t:
  raw=Path(t)/'m.raw';mix.astype('<f4').tofile(raw)
  p=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-f','f32le','-ar',str(S),'-ac','2','-i',str(raw),'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-c:a','aac','-b:a','320k','-movflags','+faststart',str(path)],stdin=sp.PIPE)
  for f in fr:p.stdin.write(f.tobytes())
  p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 OUT.mkdir(exist_ok=True);g=[frame(n) for n in range(N)];m=sonido();print('pico',abs(m).max());assert abs(m).max()<.98
 write(OUT/'05-G1-Camilla-v01.mp4',g,m)
 p=frames(I7);a=read(I7);k=len(p);print('I7 cuadros',k,p[-1].shape,'audio',len(a)/2000);a=a[(k-96)*2000:k*2000];a=np.vstack([a,np.zeros((96*2000-len(a),2),np.float32)])
 write(OUT/'05-G1-con-pub-v01.mp4',p[-96:]+g,np.vstack([a,m]))

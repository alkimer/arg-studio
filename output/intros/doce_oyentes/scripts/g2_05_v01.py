"""G2 v01. Hackeo del parlante de la morgue: captura real de Unity en 4K, recortada a 8 s. Sonidos del juego. Sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/g2_05_v01.py"""
from pathlib import Path
import csv,os,subprocess as sp,tempfile
import cv2,numpy as np
from scipy.signal import butter,sosfilt
os.chdir(Path(__file__).resolve().parents[1])
W,H,S,N=1920,1080,48000,192
CAP=Path.home()/'Documents/BlenderProjects/intros/doce_oyentes/media/capturas';A=Path.home()/'UnityProjects/ARG2026/Assets'
SONG=A/"StreamingAssets/Musica/[MGO]/I don't look back.mp3";AU=A/'ARG2026/Audio'
OUT=Path('revisiones/05-G2-v01');G1=Path('revisiones/05-G1-v01/05-G1-Camilla-v01.mp4')
T=list(range(22,48))+list(range(54,79))+list(range(90,105))+[104]*13+list(range(118,141))+list(range(192,207))+list(range(207,241))+list(range(308,349))
assert len(T)==N,len(T)
at=lambda f:T.index(f)
CL=[at(42),at(66),at(102),at(139)];RAY,HIT=at(207),at(308);print('clics',CL,'rayo',RAY,'musica',HIT)
pos={int(r['f']):(float(r['x'])*2,2160-float(r['y'])*2) for r in csv.DictReader(open(CAP/'G2-hackeo-toma2.csv'))}
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
def read(f,t=0):return np.frombuffer(ff('-ss',t,'-i',f,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
def crop(n):   # x, y, ancho en 4K
 f=T[n]
 if f<106:return 440-10*n/80,232,2960-40*n/80
 if n<RAY:return 200,440,2400
 if n<HIT:k=(n-RAY)/(HIT-RAY);return 200+120*k,440+40*k,2400-200*k
 k=(n-HIT)/(N-HIT);return 440+20*k,505+12*k,1700-70*k
def out(n,img):
 x,y,w=crop(n);k=W/w;d=cv2.warpAffine(img,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC)
 if T[n]<=141:   # cursor del juego, agrandado para telefono; aro en cada clic
  u=((pos[T[n]][0]-x)*k,(pos[T[n]][1]-y)*k);s=8;c=tuple(int(v*s) for v in u);o=d.copy();age=min([n-q for q in CL if 0<=n-q<9],default=None)
  r=15 if age is None or age>2 else 11
  cv2.circle(o,c,(r+4)*s,(18,18,18),-1,cv2.LINE_AA,3);cv2.circle(o,c,r*s,(240,250,255),-1,cv2.LINE_AA,3)
  if age is not None:
   q=o.copy();cv2.circle(q,c,int((18+6*age)*s),(60,170,255),5,cv2.LINE_AA,3);o=cv2.addWeighted(q,1-age/9,o,age/9,0)
  d=o
 return d
def video():
 need=sorted(set(T));ini=[f for f in need if f-1 not in need];fi=[f for f in need if f+1 not in need];sel='+'.join(f'between(n\\,{x}\\,{y})' for x,y in zip(ini,fi))
 p=sp.Popen(['ffmpeg','-v','error','-i',str(CAP/'G2-hackeo-toma2-4K.mp4'),'-vf',f'select={sel},scale=in_color_matrix=bt709,format=bgr24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE)
 r={};reloj=None   # grabar cuadro a cuadro adelanta el reloj del tema: se deja quieto
 for f in need:
  b=p.stdout.read(3840*2160*3);assert len(b)==3840*2160*3;i=np.frombuffer(b,np.uint8).reshape(2160,3840,3)
  if f==78:reloj=i[1240:1410,1060:2540].copy()
  if 90<=f<=103:i=i.copy();i[1240:1410,1060:2540]=reloj
  for n in [q for q,v in enumerate(T) if v==f]:r[n]=out(n,i)
 return [r[n] for n in range(N)]
def sonido():
 L=N*S//24;m=np.zeros((L,2),np.float32)
 def put(x,n,db=None,pk=None):
  x=x.copy();x*=pk/abs(x).max() if pk else 10**(db/20)/np.sqrt(np.mean(x*x));i=int(n*2000);x=x[:L-i];m[i:i+len(x)]+=x
 k=read(AU/'Musica/kelin_duma_parlante.mp3',8)[:(HIT-RAY//9)*2000+S];k=k[:(RAY+14)*2000]   # Kelin en el parlante hasta que pega el rayo
 k=sosfilt(butter(2,[350,3600],btype='bandpass',fs=S,output='sos'),k,axis=0);g=np.ones(len(k));g[:4800]=np.linspace(0,1,4800);g[:at(118)*2000]*=.6;g[-14*2000:]*=np.linspace(1,0,28000)**2;put((k*g[:,None]).astype(np.float32),0,-30)
 c=read(AU/'UI/rueda_click_f2_pmute.wav')
 for q in CL:put(c,q,pk=.22)
 ry=read(AU/'SFX/rayo_hackeo.wav');e=ry[:(HIT-RAY)*2000+9600].copy();e[-9600:]*=np.linspace(1,0,9600)[:,None];put(e,RAY,pk=.5)
 s=read(SONG,.1)[:(N-HIT)*2000];s*=10**(-17/20)/np.sqrt(np.mean(s*s));s[:96]*=np.linspace(0,1,96)[:,None];m[HIT*2000:HIT*2000+len(s)]+=s
 x=abs(m);o=x>.7;m[o]=np.sign(m[o])*(.7+.2*np.tanh((x[o]-.7)/.2));m[-240:]*=np.linspace(1,0,240)[:,None];return m
def write(path,fr,mix):
 with tempfile.TemporaryDirectory() as t:
  raw=Path(t)/'m.raw';mix.astype('<f4').tofile(raw)
  p=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-f','f32le','-ar',str(S),'-ac','2','-i',str(raw),'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-c:a','aac','-b:a','320k','-movflags','+faststart',str(path)],stdin=sp.PIPE)
  for f in fr:p.stdin.write(f.tobytes())
  p.stdin.close();assert p.wait()==0
if __name__=='__main__':
 OUT.mkdir(exist_ok=True);v=video();m=sonido();print('pico',abs(m).max());write(OUT/'05-G2-Hackeo-v01.mp4',v,m)
 c=cv2.VideoCapture(str(G1));g=[c.read()[1] for _ in range(72)];a=read(G1)[:144000]
 write(OUT/'05-G1-G2-con-contexto-v01.mp4',g+v,np.vstack([a,m]))

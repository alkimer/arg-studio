"""B1 v02 + I1 v01. Bocas por sonido. Intercomunicador con los videos del juego y las voces registradas. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b1_04b_v02.py"""
from pathlib import Path
import os,re,subprocess as sp,tempfile
import cv2,numpy as np
os.chdir(Path(__file__).resolve().parents[1])
BP=Path.home()/'Documents/BlenderProjects';G=BP/'intro_media/gameplay';UI=Path('../../ui/intercomunicador')
SFX=Path.home()/'UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/intercomunicador_hablar.wav'
OUT=Path('revisiones/04B-B1-v02');I1=Path('revisiones/04B-I1-v01/04B-I1-Despertar-Cafe-v01.mp4')
W,H,S,N=1920,1080,48000,240
VCH,VCR=2,155           # entrada de cada voz, en cuadros
WIDE,REL,CRI=46,138,147 # pantalla partida, suelta el boton, corte a Cristian
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
def read(f,t,d=None):return np.frombuffer(ff('-ss',t,'-i',f,*(['-t',d] if d else []),'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
def grab(f,n):
 c=cv2.VideoCapture(str(f));r=[c.read()[1] for _ in range(n)];assert all(x is not None for x in r);return r
ch,cr=grab(UI/'intercomunicador_chofer.mp4',191),grab(UI/'intercomunicador_cristian.mp4',101)
vch,vcr=read(G/'VOZ_CHOFER_intercom.wav',0),read(G/'VOZ_CRISTIAN_intercom_v2.wav',0)
# Cabeza: movimiento original a velocidad normal, con un solo cambio de sentido. Boca: una pose por sonido.
BCH=[36+abs(i-27) for i in range(REL-WIDE)]                    # termina en 100 y sigue con 164, al soltar
BCR=[36+(i if i<=64 else 128-i) for i in range(N-VCR+1)]       # sigue a 35, al apretar
# (cuadro de la voz, pose). Cada pose es un cuadro del mismo video y dura hasta la siguiente.
SCH=[(0,50),(50,64),(52,62),(54,78),(56,64),(58,82),(60,76),(63,50),(76,64),(77,71),(79,64),(80,82),(81,68),(84,50),
     (86,60),(91,64),(93,78),(96,77),(99,50),(101,70),(105,68),(107,78),(110,76),(113,80),(115,82),(117,66),(120,50),(123,44),(126,77),(134,50)]
SCR=[(-9,68),(0,82),(2,54),(6,80),(13,84),(17,47),(20,84),(22,62),(23,55),(27,51),(30,47),(33,54),(36,53),(38,84),(40,68),
     (42,55),(45,51),(48,83),(51,51),(52,80),(55,84),(58,51),(59,45),(62,51),(65,84),(70,63),(72,68)]
def pose(t,n):return [v for k,v in t if k<=n][-1]
class Boca:
 def __init__(s,fr,ref,track,ell):
  s.fr=fr;x0,y0,x1,y1=track;s.ref=cv2.cvtColor(fr[ref],cv2.COLOR_BGR2GRAY).astype(np.float32);h,w=s.ref.shape
  s.m=np.zeros((h,w),np.uint8);s.m[y0:y1,x0:x1]=255;s.T={}
  e=np.zeros((h,w),np.float32);cv2.ellipse(e,ell[:2],ell[2:],0,0,360,1,-1);s.e=cv2.GaussianBlur(e,(0,0),9)
 bg=None
 def cara(s,f):  # silueta de la cara: la mancha de piel mas grande, cerrada, con su contorno
  f=f.astype(int);h,w=f.shape[:2];m=((f[...,2]>f[...,1]+28)&(f[...,2]>95)).astype(np.uint8);m[:,w//3:]=0
  m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));_,l,q,_=cv2.connectedComponentsWithStats(m);m=(l==1+q[1:,4].argmax()).astype(np.uint8)
  m=cv2.copyMakeBorder(m,60,60,60,60,cv2.BORDER_CONSTANT);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(61,61)))[60:-60,60:-60]
  return cv2.dilate(m,cv2.getStructuringElement(2,(7,7)))
 def fondo_fijo(s):  # puerta quieta: mediana de los cuadros en que cada punto esta destapado
  import warnings;warnings.simplefilter('ignore');R=np.s_[300:640,120:480]
  a=np.stack(s.fr)[(slice(None),)+R].astype(np.float32);v=np.stack([cv2.dilate(s.cara(f),np.ones((5,5),np.uint8))[R]==0 for f in s.fr]);a[~v]=np.nan
  s.bg=np.zeros(s.fr[0].shape,np.float32);s.ok=np.zeros(s.ref.shape,np.uint8);s.bg[R]=np.nan_to_num(np.nanmedian(a,0));s.ok[R]=v.sum(0)>=3
  cv2.fillPoly(s.ok,[np.int32([[120,470],[190,470],[360,640],[120,640]])],0)  # camisa y saco se mueven con el cuerpo
 def t(s,i):  # movimiento de la cara entre la referencia y el cuadro i
  if i not in s.T:
   g=cv2.cvtColor(s.fr[i],cv2.COLOR_BGR2GRAY).astype(np.float32)
   _,M=cv2.findTransformECC(s.ref,g,np.eye(2,3,dtype=np.float32),cv2.MOTION_EUCLIDEAN,(3,200,1e-5),s.m,5);s.T[i]=np.vstack([M,[0,0,1]])
  return s.T[i]
 def __call__(s,b,v):
  if b==v:return s.fr[b]
  h,w=s.ref.shape;A=s.t(b)@np.linalg.inv(s.t(v));k=cv2.warpAffine(s.e,s.t(b)[:2],(w,h))[...,None]
  p=cv2.warpAffine(s.fr[v],A[:2],(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
  if s.bg is not None:
   o=s.ok>0;g=((s.cara(p)==0)&(o|(s.cara(s.fr[b])==0))).astype(np.float32);f=np.where(o[...,None],s.bg,s.fr[b])
   g=cv2.GaussianBlur(g,(0,0),.8)[...,None];p=p*(1-g)+f*g
  return np.clip(s.fr[b]*(1-k)+p*k,0,255).astype(np.uint8)
bch=Boca(ch,50,(1040,200,1330,390),(1165,440,120,80));bcr=Boca(cr,68,(120,180,345,385),(278,462,95,92));bcr.fondo_fijo()
grille=cv2.imread(str(BP/'intros/doce_oyentes/media/intercomunicador-primer-plano.png'));gh,gw=grille.shape[:2]
def view(f,z,cx,cy):  # recorte 16:9 con centro y zoom sobre el original
 h,w=f.shape[:2];b=max(W/w,H/h)*z;M=np.float32([[b,0,W/2-b*cx*w],[0,b,H/2-b*cy*h]])
 M[0,2]=min(0,max(W-b*w,M[0,2]));M[1,2]=min(0,max(H-b*h,M[1,2]))
 a=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC if b>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
 return np.clip(a*1.3-cv2.GaussianBlur(a,(0,0),1.6)*.3,0,255).astype(np.uint8)
press=np.linspace(17,35,VCR-1-CRI).round().astype(int)
def frame(n):
 if n<WIDE:return view(grille,1.12+.10*n/WIDE,.5,.5)
 if n<CRI:
  f=bch(BCH[n-WIDE],pose(SCH,n-VCH)) if n<REL else ch[164+(n-REL)]
  return view(f,1.0+.05*(n-WIDE)/(CRI-WIDE),.62,.45)
 f=cr[press[n-CRI]] if n<VCR-1 else bcr(BCR[n-VCR+1],pose(SCR,n-VCR))
 return view(f,1.36+.05*(n-CRI)/(N-CRI),.30,.42)
lev=lambda a,db:a*10**(db/20)/np.sqrt(np.mean(a*a))
def put(a,n,fi=.004,fo=.02):
 a=a.copy();i=round(n/24*S);x=round(fi*S);y=round(fo*S);a[:x]*=np.linspace(0,1,x)[:,None];a[-y:]*=np.linspace(1,0,y)[:,None]
 a=a[:10*S-i];mix[i:i+len(a)]+=a
mix=np.zeros((45*S,2),np.float32)
hum=read(BP/'intro_media/v2_apertura/amp_hum_1.mp3',0);hum=np.tile(hum,(10*S//len(hum)+1,1))[:10*S];put(lev(hum,-43),0,.05,.08)
put(lev(vch,-19),VCH);put(lev(vcr,-19),VCR)
beep=read(SFX,0);put(lev(beep,-31),0);put(lev(beep,-27),VCR-6)
x=abs(mix);over=x>.55;print('muestras limitadas %',round(float(over.mean()*100),2));mix[over]=np.sign(mix[over])*(.55+.3*np.tanh((x[over]-.55)/.3))  # limitador suave, techo 0,85
tail=read(I1,0,35);assert len(tail)>=35*S;mix[10*S:]+=tail[:35*S];print('pico',abs(mix[:10*S]).max());assert abs(mix).max()<1
OUT.mkdir(exist_ok=True)
tc=lambda n:'00:00:%02d,%03d'%(n//24,round(n%24*1000/24))
subs=[(VCH,VCH+70,'Estabas muerto, loco. Clínicamente.'),(VCH+74,REL+4,'Como los números de tu banda en Spotify.'),(VCR,N-3,'¡Ey! Teníamos doce oyentes mensuales.')]
old=(I1.parent/'ES.srt').read_text();old=re.sub(r'00:00:(\d\d),',lambda m:'00:00:%02d,'%(int(m[1])+10),old);old=re.sub(r'(?m)^(\d+)$',lambda m:str(int(m[1])+3),old)
(OUT/'ES.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(subs,1))+old)
with tempfile.TemporaryDirectory() as t:
 t=Path(t);mix.astype('<f4').tofile(t/'m.raw')
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(t/'b1.mp4')],stdin=sp.PIPE)
 for n in range(N):p.stdin.write(frame(n).tobytes())
 p.stdin.close();assert p.wait()==0
 (t/'l').write_text(f'file b1.mp4\nduration 10.0\nfile {I1.resolve()}\n')
 ff('-f','concat','-safe',0,'-i',t/'l','-f','f32le','-ar',S,'-ac',2,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04B-B1-Intercom-Despertar-v02.mp4')

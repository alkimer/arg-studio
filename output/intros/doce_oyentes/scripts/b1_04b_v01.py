"""B1 + I1 v01. Intercomunicador con los videos del juego y las voces registradas. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b1_04b_v01.py"""
from pathlib import Path
import os,re,subprocess as sp,tempfile
import cv2,numpy as np
os.chdir(Path(__file__).resolve().parents[1])
BP=Path.home()/'Documents/BlenderProjects';G=BP/'intro_media/gameplay';UI=Path('../../ui/intercomunicador')
SFX=Path.home()/'UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/intercomunicador_hablar.wav'
OUT=Path('revisiones/04B-B1-v01');I1=Path('revisiones/04B-I1-v01/04B-I1-Despertar-Cafe-v01.mp4')
W,H,S,N=1920,1080,48000,240
VCH,VCR=2,155           # entrada de cada voz, en cuadros
WIDE,REL,CRI=46,138,147 # pantalla partida, suelta el boton, corte a Cristian
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
def read(f,t,d=None):return np.frombuffer(ff('-ss',t,'-i',f,*(['-t',d] if d else []),'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
def grab(f,n):
 c=cv2.VideoCapture(str(f));r=[c.read()[1] for _ in range(n)];assert all(x is not None for x in r);return r
ch,cr=grab(UI/'intercomunicador_chofer.mp4',191),grab(UI/'intercomunicador_cristian.mp4',101)
vch,vcr=read(G/'VOZ_CHOFER_intercom.wav',0),read(G/'VOZ_CRISTIAN_intercom_v2.wav',0)
def env(v):
 e=np.array([np.sqrt(np.mean(v[i:i+2000]**2)) for i in range(0,len(v)-1999,2000)]);e=np.clip(e/np.percentile(e,88),0,1)
 return np.convolve(np.pad(e,1,'edge'),[.2,.6,.2],'valid')
# Apertura de boca por cuadro: pixeles muy oscuros o dientes que no estan con la boca cerrada.
def mouth(fr,box):
 x0,y0,x1,y1=box;g=[cv2.GaussianBlur(cv2.cvtColor(f[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY),(0,0),1.5).astype(float) for f in fr]
 d=np.array([(x<38).mean()+(x>205).mean() for x in g]);d-=np.percentile(d,10);return np.clip(d/np.percentile(d,92),0,1)
K=range(36,101)
MCH,MCR=mouth([ch[i] for i in K],(1060,350,1290,540)),mouth([cr[i] for i in K],(215,350,335,480))
def path(m,target,start=None):
 """Camino continuo (pasos de 1 o 2 cuadros, ida o vuelta) que mejor sigue la voz."""
 n=len(m);INF=1e9;D=(-2,-1,1,2);C=np.full((n,4),INF);C[:]=((m-target[0])**2)[:,None]
 if start is not None:C+=np.abs(np.arange(n)-start)[:,None]*.5
 back=[]
 for t in target[1:]:
  Z=np.full((n,4),INF);B=np.zeros((n,4,2),int)
  for k,d in enumerate(D):
   for j in range(n):
    i=j-d
    if 0<=i<n:
     q=C[i]+np.array([0 if (e>0)==(d>0) else .10 for e in D])+(.03 if abs(d)==2 else 0);z=int(q.argmin());Z[j,k]=q[z]+(m[j]-t)**2;B[j,k]=(i,z)
  back.append(B);C=Z
 j,k=np.unravel_index(C.argmin(),C.shape);r=[j]
 for B in back[::-1]:j,k=B[j,k];r.append(j)
 return np.array(r[::-1])
ech,ecr=env(vch),env(vcr);at=lambda e,i:float(e[i]) if 0<=i<len(e) else 0.
tch=np.array([at(ech,n-VCH) for n in range(WIDE,REL)]);pch=path(MCH,tch)
tcr=np.array([at(ecr,n-VCR) for n in range(VCR-1,N)]);pcr=path(MCR,tcr,0)
cor=lambda a,b:round(float(np.corrcoef(a,b)[0,1]),2);print('sincronia boca/voz: chofer',cor(MCH[pch],tch),'cristian',cor(MCR[pcr],tcr))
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
  f=ch[36+pch[n-WIDE]] if n<REL else ch[164+(n-REL)]
  return view(f,1.0+.05*(n-WIDE)/(CRI-WIDE),.62,.45)
 f=cr[press[n-CRI]] if n<VCR-1 else cr[36+pcr[n-VCR+1]]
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
 ff('-f','concat','-safe',0,'-i',t/'l','-f','f32le','-ar',S,'-ac',2,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04B-B1-Intercom-Despertar-v01.mp4')

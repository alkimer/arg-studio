"""B12 v01. Confesion de Wipi y sonrisa tardia de Cristian. Reutiliza b10_04c_v01. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b12_04c_v01.py"""
import subprocess as sp,tempfile
from pathlib import Path
import cv2,numpy as np
import b10_04c_v01 as b
W,H,S,N=b.W,b.H,b.S,144
OUT=Path('revisiones/04C-B12-v01');CUT,V0=72,315   # corte a Cristian; cuadro de la voz en que empieza B12
BOCA=[(0,.1),(330,.6),(335,.07),(336,.5),(338,'o'),(342,.1),(357,.9),(361,'o'),(364,.25),(366,'o'),(368,.6),(371,.2),(375,'o'),(377,.6),(381,.25),(384,.15),(387,.1)]
b.pose=lambda v:[k for a,k in BOCA if a<=v-196+V0][-1]   # wipi(n+100) pide pose(n+196)
D=b.U/'Characters/Tocho/Sprites/Animaciones_v2/cris2_talk_DL_c_cab115'
SP={i:cv2.imread(str(D/f'cris2_talk_DL_c_cab115_{i:02d}.png'),-1).astype(np.float32) for i in(8,10,15,16)}
for i in SP:SP[i][...,:3]*=SP[i][...,3:]/255
gr=lambda p:cv2.GaussianBlur(cv2.cvtColor(p[...,:3],cv2.COLOR_BGR2GRAY),(0,0),1);h,w=SP[10].shape[:2];mk=np.zeros((h,w),np.uint8);mk[24:125,150:330]=255
for i in(8,15,16):   # misma cabeza, mismo lugar: solo cambia el gesto
 _,M=cv2.findTransformECC(gr(SP[10]),gr(SP[i]),np.eye(2,3,dtype=np.float32),cv2.MOTION_EUCLIDEAN,(3,200,1e-6),mk,5);SP[i]=cv2.warpAffine(SP[i],M,(w,h),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)
GESTO=[(0,10),(117,8),(123,15),(128,16)]
yy=np.arange(h,dtype=np.float32)[:,None];nk=np.clip((196-yy)/14,0,1)[...,None]
def cristian(n):
 g=[k for a,k in GESTO if a<=n][-1];t=np.clip((n-108)/22,0,1);t=t*t*(3-2*t)
 M=cv2.getRotationMatrix2D((272,192),5*(1-t),1);M[1,2]+=3*(1-t)
 c=cv2.warpAffine(SP[g],M,(w,h),flags=cv2.INTER_CUBIC)*nk+SP[10]*(1-nk);a=np.clip(c[...,3]/255,0,1);return np.clip(c[...,:3]/np.maximum(a,.01)[...,None],0,255),a
def vin(d,n):
 fl=1+.025*np.sin(n*.9)+.02*np.sin(n*2.3+1);v=1-.30*(((b.X-W/2)/(W*.72))**2+((b.Y-H/2)/(H*.8))**2);return np.clip(d*v[...,None]*fl,0,255).astype(np.uint8)
def frame(n):
 if n<CUT:
  x,y,w0=904,500,662;d,k=b.fondo(x,y,w0,5);px=lambda u,v:((u-x)*k,(v-y)*k)
  c,ca=b.cristian(200);b.put.ax,b.put.ay,b.put.foot=176,1155,150;b.put(d,c,ca,1144,590*k,*px(1372,862),b.CT,blur=1.2)
  f,a=b.lean(*b.wipi(n+100),165);b.put.ax,b.put.ay,b.put.foot=962,1012,115;b.put(d,f,a,945,312*k,*px(1150,872),b.WT,rim=.5)
 else:
  s=2.35;u=590/1144/s*W;d,k=b.fondo(1372-1080*u/W,272-130*u/W,u,8);f,a=cristian(n)
  b.put.ax,b.put.ay,b.put.foot=266,1170,150;b.put(d,f,a,1,s,1080,130+s*(1170-29),b.CT,blur=.9,rim=.5,shadow=0)
 return vin(d,n)
if __name__=='__main__':
 def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
 def read(f):return np.frombuffer(ff('-i',f,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
 T=N*S//24;mix=np.zeros((T,2),np.float32);v=read(b.MD.parent/'corte05/Wipi-Andre-teasing-B.mp3')
 for i,j,db in((327,346,-23),(355,390,-21),(399,430,-19)):
  q=v[i*2000:j*2000].copy();q*=10**(db/20)/np.sqrt(np.mean(q*q));q[:480]*=np.linspace(0,1,480)[:,None];q[-1920:]*=np.linspace(1,0,1920)[:,None];mix[(i-V0)*2000:(i-V0)*2000+len(q)]+=q
 x=abs(mix);o=x>.55;mix[o]=np.sign(mix[o])*(.55+.3*np.tanh((x[o]-.55)/.3))
 fg=read(b.U/'Audio/Ambiente/Living/fuego_living_crepitar_loop.wav');fg*=10**(-40/20)/np.sqrt(np.mean(fg*fg));fg=np.tile(fg,(T//len(fg)+2,1))[9*S:9*S+T] if len(fg)*(T//len(fg)+2)>9*S+T else np.tile(fg,(T//len(fg)+1,1))[:T]
 fg[:9600]*=np.linspace(0,1,9600)[:,None];mix+=fg;print('pico',abs(mix).max(),'limitado %',o.mean()*100)
 OUT.mkdir(exist_ok=True);tc=lambda n:'00:00:%02d,%03d'%(n//24,round(n%24*1000/24))
 (OUT/'ES.srt').write_text(''.join(f'{i}\n{tc(p)} --> {tc(q)}\n{t}\n\n' for i,(p,q,t) in enumerate([(14,38,'Che, hermano…'),(41,82,'Yo era uno de los doce.'),(85,118,'Eran muy buenos.')],1)))
 with tempfile.TemporaryDirectory() as t:
  t=Path(t);mix.astype('<f4').tofile(t/'m.raw')
  p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-f','f32le','-ar',str(S),'-ac','2','-i',str(t/'m.raw'),'-i',str(OUT/'ES.srt'),'-map','0:v','-map','1:a','-map','2:s','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',str(OUT/'04C-B12-Confesion-v01.mp4')],stdin=sp.PIPE)
  for n in range(N):p.stdin.write(frame(n).tobytes())
  p.stdin.close();assert p.wait()==0

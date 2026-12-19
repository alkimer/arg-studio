"""B10 v01. Living con Wipi y Cristian, arte y voz ya aprobados. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b10_04c_v01.py"""
from pathlib import Path
import os,subprocess as sp,tempfile
import cv2,numpy as np
os.chdir(Path(__file__).resolve().parents[1])
BP=Path.home()/'Documents/BlenderProjects';MD=BP/'intros/doce_oyentes/media/corte03';U=Path.home()/'UnityProjects/ARG2026/Assets/ARG2026'
OUT=Path('revisiones/04C-B10-v01');W,H,S,N=1920,1080,48000,216
CUT=104;V0=96     # cambio de encuadre; B10 empieza en el cuadro 96 de la voz
def grab(f,n):
 c=cv2.VideoCapture(str(f));r=[c.read()[1] for _ in range(n)];assert r[-1] is not None;return r
idle=grab(BP/'wipi_media/wipi_idle_v2.mp4',200);smk=grab(BP/'wipi_media/wipi_smoking_v2.mp4',77)[76]
living=cv2.imread(str(MD/'living.png'))
cris=cv2.imread(str(U/'Characters/Tocho/Sprites/Animaciones_v2/cris2_idle_DL_cab115/cris2_idle_DL_cab115_00.png'),-1)[24:1168,11:323]
# --- boca de Wipi: apertura gradual sobre su propio dibujo, 'o' redonda de la toma en que fuma
BOCA=[(96,.8),(99,.3),(100,.6),(102,.15),(103,'o'),(105,.15),(107,.9),(110,.25),(114,.85),(118,.25),(120,.6),(123,.2),(125,'o'),(130,.1),
 (140,.6),(142,.2),(144,.5),(146,.1),(160,.7),(164,.25),(166,'o'),(169,.7),(173,.15),(175,.1),(177,.4),(180,.6),(184,.45),(188,.1),
 (209,.9),(217,.45),(220,.2),(222,'o'),(224,.5),(230,.25),(233,.07),(234,.7),(236,'o'),(241,.1),
 (253,.5),(257,.2),(260,.4),(261,.9),(264,.5),(266,.07),(273,.3),(275,.9),(277,.07),(278,.7),(280,.3),(282,'o'),(284,.5),(287,.15),(289,'o'),(295,.1)]
REF=40;gr=lambda f:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32)
TR={REF:np.eye(3,dtype=np.float32)};mk=np.zeros((H,W),np.uint8);mk[235:342,880:1110]=255;g0=gr(idle[REF])
def track(i):
 if i not in TR:
  p=track(i-1 if i>REF else i+1);_,M=cv2.findTransformECC(g0,gr(idle[i]),p[:2].copy(),cv2.MOTION_EUCLIDEAN,(3,120,1e-5),mk,5);TR[i]=np.vstack([M,[0,0,1]]).astype(np.float32)
 return TR[i]
for i in range(REF,200):track(i)
for i in range(REF,-1,-1):track(i)
X,Y=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
R=np.s_[300:450,880:1100]
uy=lambda x:np.interp(x,[928,950,985,1020,1052],[343,354,361,360,353]).astype(np.float32)   # labio de arriba
def piel(q):  # la misma cara sin boca
 b,g,r=[q[...,c].astype(int) for c in range(3)];m=((np.maximum(r,g)<66)|(r-g>14))&(Y>uy(X)-12)&(Y<409-46*((X-985)/62)**2)&(X>922)&(X<1058)
 m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));m=cv2.dilate(m,np.ones((9,9),np.uint8));z=cv2.inpaint(q[300:450,880:1100],m[R],7,cv2.INPAINT_TELEA).astype(np.float32)
 z=cv2.GaussianBlur(z,(0,0),3);p=q.astype(np.float32);k=cv2.GaussianBlur(m[R].astype(np.float32),(0,0),1.5)[...,None];p[R]=p[R]*(1-k)+z*k
 return p,m
def boca(i,k):
 f=idle[i];A=track(i);q=cv2.warpAffine(f,A[:2],(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP)  # cara en la posicion de referencia
 if k!='o' and k>=.8:return f.astype(np.float32)   # su boca original
 p,mb=piel(q)
 if k=='o':
  o=cv2.warpAffine(smk,np.float32([[1,0,934-985],[0,1,382-378]]),(W,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP).astype(np.float32)
  e=np.zeros((H,W),np.float32);cv2.ellipse(e,(985,378),(33,25),0,0,360,1,-1);e=cv2.GaussianBlur(e,(0,0),4)[...,None]
  ring=(e[...,0]>.05)&(e[...,0]<.5);p=p*(1-e)+np.clip(o*(p[ring].mean(0)/o[ring].mean(0)),0,255)*e
 elif k<.18:   # cerrada: una linea de tinta con las comisuras de siempre
  l=np.zeros((H*4//4,W),np.uint8);xs=np.arange(930,1051,4);c=np.stack([xs,uy(xs)+5],1)
  for a,b in zip(c[:-1],c[1:]):
   t=1-abs((a[0]-990)/62)**2;cv2.line(l,tuple(np.int32(a*16)),tuple(np.int32(b*16)),255,max(2,int(round(2+3*t))),cv2.LINE_AA,4)
  l=cv2.GaussianBlur(l.astype(np.float32)/255,(0,0),.7)[...,None]*.92;p=p*(1-l)+np.float32([14,24,26])*l
 else:         # entreabierta: la boca original comprimida hacia el labio de arriba
  x,y=X[R],Y[R];u=uy(x)-4;src=(u+(y-u)/k).astype(np.float32);q2=cv2.GaussianBlur(q,(1,0) if 0 else (0,0),sigmaX=.4,sigmaY=.45/k).astype(np.float32)
  z=cv2.remap(q2,x,src,cv2.INTER_LINEAR);a=cv2.GaussianBlur(cv2.erode(mb,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.2);a=cv2.remap(a,x,src,cv2.INTER_LINEAR)
  a=np.where(y<u,cv2.GaussianBlur(cv2.erode(mb,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),1.2)[R],a)[...,None];z=np.where((y<u)[...,None],q[R],z);p[R]=p[R]*(1-a)+z*a
 m=np.zeros((H,W),np.float32);m[322:418,905:1075]=1;m=cv2.GaussianBlur(m,(0,0),3)
 m=cv2.warpAffine(m,A[:2],(W,H))[...,None];return f*(1-m)+cv2.warpAffine(p.astype(np.float32),A[:2],(W,H),flags=cv2.INTER_CUBIC)*m
def pose(v):return [k for a,k in BOCA if a<=v][-1]
def wipi(n):
 """Wipi recortado del verde. Devuelve color y alfa."""
 f=np.clip(boca(n%200,pose(n+V0)),0,255);b,g,r=f[...,0],f[...,1],f[...,2];d=g-np.maximum(r,b)
 a=np.clip((78-d)/30,0,1);a[:,:560]=0;a[:,1480:]=0
 pot=(X>824+(Y-820)*.217)&(X<1096-(Y-820)*.215)&(Y<1014-((X-960)/100)**2*10);a=np.where(Y>905,cv2.GaussianBlur(pot.astype(np.float32),(0,0),.8),a)
 a=np.minimum(a,cv2.erode(a,np.ones((2,2)))*.6+a*.4);f=f.copy();f[...,1]=np.minimum(g,np.maximum(r,b)+np.where(a<.98,4,26));h=(Y<560)&(((X>1215)&((b>r)|(g>r+3)))|((X>1140)&(b>r-4)&(g>105)));f[h]=(f[h].max(1)*.95)[:,None];a=np.where(h,a*.6,a);return f,a
def lean(f,a,px):  # la planta se dobla desde la tierra, la maceta no se mueve
 t=np.clip((748-Y)/680,0,1.1);mx=X-px*t**1.5;my=Y-abs(px)*.10*t**2*-1*-1
 return cv2.remap(f.astype(np.float32),mx,my,cv2.INTER_CUBIC),cv2.remap(a.astype(np.float32),mx,my,cv2.INTER_LINEAR)
def cristian(n):  # baja la cabeza con «you left me here»
 t=np.clip((n-58)/16,0,1);t=t*t*(3-2*t);c=cv2.copyMakeBorder(cris,20,0,20,20,cv2.BORDER_CONSTANT).astype(np.float32);c[...,:3]*=c[...,3:]/255
 h,w=c.shape[:2];M=cv2.getRotationMatrix2D((158,172),7*t,1);M[1,2]+=5*t;k=cv2.warpAffine(c,M,(w,h),flags=cv2.INTER_CUBIC)
 yy=np.arange(h,dtype=np.float32)[:,None];xx=np.arange(w,dtype=np.float32)[None];m=np.clip((176-yy-.0*xx)/14,0,1)[...,None]
 c=k*m+c*(1-m);a=np.clip(c[...,3]/255,0,1);return np.clip(c[...,:3]/np.maximum(a,.01)[...,None],0,255),a
def put(dst,f,a,h0,h,cx,by,tint,blur=0,rim=.35,shadow=1):
 """Apoya la figura: h0 alto del arte, h alto en pantalla, cx centro, by piso."""
 s=h/h0;hh,ww=a.shape;M=np.float32([[s,0,cx-s*put.ax],[0,s,by-s*put.ay]]);P=cv2.warpAffine(f.astype(np.float32)*a[...,None],M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC);A=cv2.warpAffine(a.astype(np.float32),M,(W,H),flags=cv2.INTER_LINEAR)
 if shadow:
  z=np.zeros((H,W),np.float32);ew=put.foot*s;cv2.ellipse(z,(int(cx-ew*.25),int(by-ew*.05)),(int(ew*1.25),int(ew*.24)),0,0,360,.75,-1);z=cv2.GaussianBlur(z,(0,0),ew*.13)
  L=cv2.warpAffine(A,np.float32([[1,.9,-.9*by],[0,-.16,by*1.16]]),(W,H));z=np.maximum(z,cv2.GaussianBlur(L,(0,0),9)*.4);dst*=(1-z)[...,None]
 e=np.clip(A-cv2.warpAffine(A,np.float32([[1,0,-4*max(s,.6)],[0,1,1]]),(W,H),borderMode=cv2.BORDER_REPLICATE),0,1);e=cv2.GaussianBlur(e,(0,0),1.5)*A
 P=np.clip(P,0,255)*np.float32(tint)+e[...,None]*np.float32([25,95,190])*rim
 if blur:P=cv2.GaussianBlur(P,(0,0),blur);A=cv2.GaussianBlur(A,(0,0),blur)
 dst*=(1-A)[...,None];dst+=P
def fondo(x,y,w,blur):
 k=W/w;b=cv2.warpAffine(living,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32);return (cv2.GaussianBlur(b,(0,0),blur) if blur else b),k
WT,CT=(.60,.80,.96),(.66,.80,.98)
def frame(n):
 f,a=wipi(n);fl=1+.025*np.sin(n*.9)+.02*np.sin(n*2.3+1)
 if n<CUT:
  z=1-.045*n/CUT;w=1130*z;x=542+(1130-w)*.72;y=250+(636-w*9/16)*.75;d,k=fondo(x,y,w,1.2)
  px=lambda u,v:((u-x)*k,(v-y)*k)
  c,ca=cristian(n);put.ax,put.ay,put.foot=176,1155,150;q=px(1425,866);put(d,c,ca,1144,590*k,*q,CT)
  put.ax,put.ay,put.foot=962,1012,115;q=px(1185,872);put(d,f,a,945,312*k,*q,WT)
 else:
  t=n-CUT;z=1-.04*t/(N-CUT);w=690*z;x=890+(690-w)*.45;y=500+(388-w*9/16)*.4;d,k=fondo(x,y,w,5)
  px=lambda u,v:((u-x)*k,(v-y)*k)
  c,ca=cristian(200);put.ax,put.ay,put.foot=176,1155,150;q=px(1372,862);put(d,c,ca,1144,590*k,*q,CT,blur=1.2)
  s=np.clip((t-7)/13,0,1);b=1-(1-s)**3+.10*np.sin(np.pi*np.clip((t-12)/22,0,1));f,a=lean(f,a,195*b)
  put.ax,put.ay,put.foot=962,1012,115;q=px(1150,872);put(d,f,a,945,312*k,*q,WT,rim=.5)
 v=1-.30*(((X-W/2)/(W*.72))**2+((Y-H/2)/(H*.8))**2);return np.clip(d*v[...,None]*fl,0,255).astype(np.uint8)
if __name__=='__main__':
 def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
 def read(f,d=None):return np.frombuffer(ff('-i',f,*(['-t',d] if d else []),'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
 lev=lambda a,db:a*10**(db/20)/np.sqrt(np.mean(a*a))
 P=V0;T=(P+N)*S//24;mix=np.zeros((T,2),np.float32)   # 4 s previos: ahi van G3 y G4
 v=read(MD.parent/'corte05/Wipi-Andre-teasing-B.mp3');v=lev(v[:int(12.9*S)],-19);v[-4800:]*=np.linspace(1,0,4800)[:,None];mix[:len(v)]+=v
 fg=read(U/'Audio/Ambiente/Living/fuego_living_crepitar_loop.wav');fg=np.tile(lev(fg,-40),(T//len(fg)+1,1))[:N*S//24];fg[:4800]*=np.linspace(0,1,4800)[:,None];mix[P*S//24:]+=fg
 x=abs(mix);o=x>.55;mix[o]=np.sign(mix[o])*(.55+.3*np.tanh((x[o]-.55)/.3));print('pico',abs(mix).max(),'limitado %',o.mean()*100)
 OUT.mkdir(exist_ok=True);tc=lambda s:'00:00:%02d,%03d'%(int(s),round(s%1*1000))
 subs=[(0,2.2,'Te mudaste a Bahía Blanca.'),(2.3,3.7,'Te llevaste las guitarras.'),(3.85,6.2,'Hasta el alargue te llevaste.'),(6.5,8.4,'Y a mí me dejaste acá.'),(8.6,10.2,'¡All green, bro!'),(10.45,12.9,'Esta vez me voy con vos.')]
 (OUT/'ES.srt').write_text(''.join(f'{i}\n{tc(a)} --> {tc(b)}\n{t}\n\n' for i,(a,b,t) in enumerate(subs,1)))
 casa=cv2.imread(str(MD/'casa.png'));h,w=casa.shape[:2];k=max(W/w,H/h);casa=cv2.resize(casa,None,fx=k,fy=k)[:H,:W]//3
 for t,y in (('PENDIENTE: CAPTURAS G3 Y G4 DEL JUEGO',520),('La voz de Wipi arranca aca. B10 empieza en 4 s.',590)):
  q=cv2.getTextSize(t,0,1.3 if y<550 else .9,2)[0][0];cv2.putText(casa,t,((W-q)//2,y),0,1.3 if y<550 else .9,(212,240,255),2,cv2.LINE_AA)
 with tempfile.TemporaryDirectory() as t:
  t=Path(t);mix.astype('<f4').tofile(t/'m.raw');enc=['-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288']
  for nm,it in (('p',(casa for _ in range(P))),('b',(frame(n) for n in range(N)))):
   p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-',*enc,str(t/f'{nm}.mp4')],stdin=sp.PIPE)
   for f in it:p.stdin.write(f.tobytes())
   p.stdin.close();assert p.wait()==0
  (t/'l').write_text('file p.mp4\nduration 4.0\nfile b.mp4\n');au=['-f','f32le','-ar',S,'-ac',2]
  ff('-f','concat','-safe',0,'-i',t/'l',*au,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04C-B10-con-voz-previa-v01.mp4')
  ff('-i',t/'b.mp4','-ss',P/24,*au,'-i',t/'m.raw','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT/'04C-B10-Living-v01.mp4')

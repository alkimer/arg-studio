"""B11 v01. Afiche: telon y microfono del pub, letras originales de la banda y pua v05. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b11_04c_v01.py"""
from pathlib import Path
import os,subprocess as sp,tempfile
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parents[1])
IM=Path.home()/'Documents/BlenderProjects/intro_media';W,H,S,N=1920,1080,48000,96
SONG=Path.home()/"UnityProjects/ARG2026/Assets/StreamingAssets/Musica/[MGO]/I don't look back.mp3"
OUT=Path('revisiones/04C-B11-v01');HIT,CS=22,32   # golpe de la pua y entrada de COMING SOON (64 cuadros de lectura)
c=cv2.VideoCapture('revisiones/03B-Pub-tras-el-telon-v04.mp4');c.set(1,215);f=c.read()[1];DX=330
bg=np.hstack([f[:,DX:],f[:,-DX-1:-1][:,::-1]]).astype(np.float32)
# letras: crema sobre negro en el arte original
o=cv2.resize(cv2.imread(str(IM/'la_babosa_cierre.png'))[380:632,250:1010],None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
m=((o[...,1]>120)&(o[...,0]>80)).astype(np.uint8);n,l,q,_=cv2.connectedComponentsWithStats(m);ok=np.zeros(n,bool)
for i in range(1,n):ok[i]=q[i,4]>60 and q[i,1]>3 and not(q[i,1]+q[i,3]<235 and 680<q[i,0]<1330) and q[i,1]<745
big=cv2.dilate((ok&(q[:,4]>4000))[l].astype(np.uint8),np.ones((13,13),np.uint8))
for i in np.where(ok)[0]:ok[i]=q[i,4]>4000 or (big[l==i].any() and q[i,4]>150)   # sin motas sueltas
k=cv2.dilate(ok[l].astype(np.uint8),np.ones((5,5),np.uint8));a=np.clip((np.minimum(o[...,1],o[...,2]).astype(np.float32)-60)/110,0,1)*k
ys,xs=np.where(a>.5);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();WM=np.dstack([o[y0:y1+1,x0:x1+1].astype(np.float32),a[y0:y1+1,x0:x1+1]])
pua=cv2.imread('../../items/item_pua_lababosa/item_pua_lababosa.png',-1).astype(np.float32);pua[...,3]/=255
def place(art,h,cx,cy,rot=0):
 hh,ww=art.shape[:2];s=h/hh;M=cv2.getRotationMatrix2D((ww/2,hh/2),rot,s);M[0,2]+=cx-ww/2;M[1,2]+=cy-hh/2
 P=art.copy();P[...,:3]*=P[...,3:]
 if s<.6:P=cv2.GaussianBlur(P,(0,0),.35/s)
 return cv2.warpAffine(P,M,(W,H),flags=cv2.INTER_CUBIC)
def over(d,p,k=1,sh=0,off=(0,0),dark=.8):
 A=p[...,3]*k
 if sh:z=cv2.GaussianBlur(cv2.warpAffine(cv2.dilate(A,np.ones((sh,sh),np.uint8)),np.float32([[1,0,off[0]],[0,1,off[1]]]),(W,H)),(0,0),sh*.45);d=d*(1-dark*z)[...,None]
 return d*(1-np.clip(A,0,1))[...,None]+np.clip(p[...,:3],0,255)*k
CX=1250;wm=place(WM,1180*WM.shape[0]/WM.shape[1],CX,640)
im=Image.new('RGBA',(W,H));dr=ImageDraw.Draw(im);F=ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',132)
t='COMING SOON';w=[dr.textlength(ch,font=F)+14 for ch in t];x=CX-sum(w)/2
for ch,v in zip(t,w):dr.text((x,905),ch,font=F,fill=(255,143,32,255),anchor='lt');x+=v
T=np.array(im)[...,[2,1,0,3]].astype(np.float32);T[...,3]/=255;T[...,:3]*=T[...,3:]
Y,X=np.mgrid[:H,:W].astype(np.float32);PX,PY,PH=1105,290,430;glow=np.exp(-(((X-PX)/620)**2+((Y-PY)/420)**2))[...,None]
def frame(n):
 d=bg*.80;e=max(0,n-HIT)
 if n>=HIT:d=d+glow*np.float32([20,70,120])*(1.1*np.exp(-e/5)+.18)
 d=over(d,wm,min(1,(n+1)/5),27,(0,6),.85)
 if n>=CS:d=over(d,T,min(1,(n-CS+1)/3),13,(0,4),.7)
 if n>=HIT-9:
  u=min(1,(n-HIT+9)/9);g=u*u;r=0 if n<HIT else 5*np.exp(-e/4)*np.cos(e*1.5)
  d=over(d,place(pua,PH*(1.9-.9*g),PX+(1-g)*260,PY-(1-g)*760,-14+(1-g)*150+r),1,25,(10+60*(1-g),14+80*(1-g)),.65*g)
 z=1+.03*n/N;j=7*np.exp(-e/3)*np.cos(e*2.4) if n>=HIT else 0
 d=cv2.warpAffine(d,np.float32([[z,0,(1-z)*CX],[0,z,(1-z)*560+j]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
 return np.clip(d,0,255).astype(np.uint8)
if __name__=='__main__':
 def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
 def read(f,t=0):return np.frombuffer(ff('-ss',t,'-i',f,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
 s=read(SONG,125);b=480;e=np.array([np.log10(np.mean(s[i:i+b]**2)+1e-7) for i in range(0,len(s)-b,b)]);fl=np.array([e[i:i+6].mean()-e[i-8:i].mean() if i>=8 else 0 for i in range(len(e)-6)])
 i0,i1=500,760;h=i0+int(fl[i0:i1].argmax());print('ultimo golpe',125+h*.01,'s, salto',round(float(fl[h]),2),'otros',sorted([(round(float(v),2),round(125+(i0+i)*.01,2)) for i,v in enumerate(fl[i0:i1])])[::-12][:6])
 mix=np.zeros((N*S//24,2),np.float32);st=h*b-HIT*S//24;v=s[st:st+len(mix)];v=v*10**(-20/20)/np.sqrt(np.mean(v[:HIT*S//24]**2));q=np.ones(len(v));q[:240]=np.linspace(0,1,240);o=int(1.6*S);q[-o:]=np.linspace(1,0,o)**1.5;mix[:len(v)]+=v*q[:,None]
 imp=read(IM/'v2_apertura/impact_3.mp3');imp=imp[:len(mix)-HIT*S//24];imp*=.22/abs(imp).max();imp[-4800:]*=np.linspace(1,0,4800)[:,None];mix[HIT*S//24:HIT*S//24+len(imp)]+=imp;print('pico',abs(mix).max());assert abs(mix).max()<.98
 OUT.mkdir(exist_ok=True);(OUT/'ES.srt').write_text('1\n00:00:01,333 --> 00:00:03,900\nPróximamente.\n')
 with tempfile.TemporaryDirectory() as t:
  t=Path(t);mix.astype('<f4').tofile(t/'m.raw')
  p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-f','f32le','-ar',str(S),'-ac','2','-i',str(t/'m.raw'),'-i',str(OUT/'ES.srt'),'-map','0:v','-map','1:a','-map','2:s','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',str(OUT/'04C-B11-Afiche-v01.mp4')],stdin=sp.PIPE)
  for n in range(N):p.stdin.write(frame(n).tobytes())
  p.stdin.close();assert p.wait()==0

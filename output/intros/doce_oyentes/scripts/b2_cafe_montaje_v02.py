"""B2 v02 + B3 v01. Monta canal 4, placa y sonido sobre la animacion del cafe. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b2_cafe_montaje_v02.py"""
from pathlib import Path
import os,re,subprocess as sp,tempfile
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parents[1])
OUT=Path('revisiones/04B-B2-v02');B3=Path('revisiones/04B-B3-v01/04B-B3-Canales-Piano-v01.mp4')
KEL=Path.home()/'Documents/BlenderProjects/intro_media/v2_apertura/kelin_p3.wav'
W,H,S,N=1920,1080,48000,96
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
def grab(f,n):
 c=cv2.VideoCapture(str(f));r=[c.read()[1] for _ in range(n)];assert all(x is not None for x in r);return r
src=[cv2.resize(x,(W,H),interpolation=cv2.INTER_LANCZOS4) for x in grab(OUT/'B2-cafe-original-v02.mp4',N)]
# Esquinas de la pantalla en cada cuadro; la camara es fija, asi que deben coincidir.
def corners(a):
 m=((a[...,0]>205)&(a[...,1]>175)).astype(np.uint8);m[:,W//2:]=0
 c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
 q=cv2.approxPolyDP(cv2.convexHull(c),18,True).reshape(-1,2);assert len(q)==4,len(q)
 s,d=q.sum(1),q[:,0]-q[:,1];return np.float32([q[s.argmin()],q[d.argmax()],q[s.argmax()],q[d.argmin()]])
Q=np.stack([corners(a) for a in src]);quad=np.median(Q,0)
print('esquinas',quad.tolist(),'deriva maxima px',float(np.abs(Q-quad).max()))
# Canal 4 de B3, mismos dibujos a doses y mismo ciclo, para que el corte caiga en el arranque del ciclo.
k4=[x[34:1046,42:1878] for x in grab(B3,22)];cyc=[k4[j] for j in range(0,22,2)]+[k4[4]]
h,w=k4[0].shape[:2];P=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),quad)
tvs=[cv2.warpPerspective(cv2.GaussianBlur(x,(0,0),1.6),P,(W,H),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*.92+10 for x in cyc]
al=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(al,quad.astype(np.int32),255,cv2.LINE_AA)
al=cv2.GaussianBlur(cv2.dilate(al,np.ones((5,5))),(0,0),1)[...,None].astype(np.float32)/255
glow=[.07*cv2.GaussianBlur(t*al,(0,0),30) for t in tvs]
F=lambda n:ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',n)
def title(n):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 for start,y,t,z,c in [(6,716,'SIX MONTHS AGO,',62,(255,240,212)),(20,776,'THE EVENT',136,(255,143,32)),(30,894,'MADE THE WORLD',74,(255,240,212)),(30,966,'FORGET REAL MUSIC.',74,(255,240,212))]:
  if n>=start:d.text((112,y),t,font=F(z),fill=c+(int(255*min(1,(n-start+1)/3)),),anchor='lt')
 return np.array(im)[...,[2,1,0,3]].astype(np.float32)
titles={n:title(n) for n in range(34)}
def frame(n):
 i=n//2%12;a=src[n].astype(np.float32);a=a*1.25-cv2.GaussianBlur(a,(0,0),1.5)*.25  # recupera filo tras ampliar de 720p
 a=a*(1-al)+tvs[i]*al+glow[i];t=titles[min(n,33)];m=t[...,3:]/255
 return np.clip(a*(1-m)+t[...,:3]*m,0,255).astype(np.uint8)
# Sonido: la cancion viene de la tele, mas lejos, y sigue sin salto hacia B3 (kelin_p3, 11 a 15 s).
def read(f,t,d):return np.frombuffer(ff('-ss',t,'-i',f,'-t',d,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()[:round(d*S)]
c=4*S;song=read(KEL,11,4.5);X=np.fft.rfft(song.mean(1));fq=np.fft.rfftfreq(len(song),1/S)
X*=1/np.sqrt(1+(240/np.maximum(fq,1))**6)/np.sqrt(1+(fq/4200)**6);small=np.repeat(np.fft.irfft(X,len(song))[:,None],2,1).astype(np.float32)
tail=read(B3,0,28);assert len(tail)==28*S
x,y=small[c+2400:c+24000],tail[2400:24000];g=float((x*y).sum()/(x*x).sum());print('correlacion con B3',round(float(np.corrcoef(x[:,0],y[:,0])[0,1]),4),'ganancia',round(g,3));small*=g
head=small[:c]*.62;head[:2400]*=np.linspace(0,1,2400)[:,None]
tail[:480]+=small[c:c+480]*np.linspace(1,0,480)[:,None]  # compensa la entrada de 10 ms de B3
mix=np.concatenate([head,tail]).astype('<f4');assert abs(mix).max()<1
old=(B3.parent/'ES.srt').read_text();old=re.sub(r'00:00:(\d\d),',lambda m:'00:00:%02d,'%(int(m[1])+4),old);old=re.sub(r'(?m)^(\d+)$',lambda m:str(int(m[1])+1),old)
(OUT/'ES.srt').write_text('1\n00:00:00,250 --> 00:00:03,917\nHace seis meses, el Evento hizo que\nel mundo olvidara la música real.\n\n'+old)
with tempfile.TemporaryDirectory() as t:
 t=Path(t);mix.tofile(t/'m.raw')
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(t/'b2.mp4')],stdin=sp.PIPE)
 for n in range(N):p.stdin.write(frame(n).tobytes())
 p.stdin.close();assert p.wait()==0
 (t/'l').write_text(f'file b2.mp4\nduration 4.0\nfile {B3.resolve()}\n')
 ff('-f','concat','-safe',0,'-i',t/'l','-f','f32le','-ar',S,'-ac',2,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04B-B2-Cafe-Canales-v02.mp4')

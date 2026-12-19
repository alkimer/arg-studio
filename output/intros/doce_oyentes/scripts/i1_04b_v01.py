"""I1 + B2 v02. Despertar de las 7:30 con intro-1.mp4, cuadros 24 a 95. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/i1_04b_v01.py"""
from pathlib import Path
import os,re,subprocess as sp,tempfile
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parents[1])
M=Path.home()/'Documents/BlenderProjects/intro_media'
OUT=Path('revisiones/04B-I1-v01');B2=Path('revisiones/04B-B2-v02/04B-B2-Cafe-Canales-v02.mp4')
W,H,S,N=1920,1080,48000,72
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
cap=cv2.VideoCapture(str(M/'intro-1.mp4'));src=[cap.read()[1] for _ in range(96)][24:];assert len(src)==N and src[-1] is not None
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',92)
def title(k):  # mismo margen, tipografia y color que la placa de B2
 im=Image.new('RGBA',(W,H));ImageDraw.Draw(im).text((112,96),'EARLIER THAT MORNING',font=F,fill=(255,240,212,int(255*k)),anchor='lt')
 return np.array(im)[...,[2,1,0,3]].astype(np.float32)
T={k:title(k/3) for k in range(4)};sh=cv2.GaussianBlur(T[3][...,3],(0,0),16)[...,None]/255
def frame(n):
 k=min(3,max(0,n-5));t=T[k];a=src[n].astype(np.float32)*(1-.55*sh*k/3);m=t[...,3:]/255
 return np.clip(a*(1-m)+t[...,:3]*m,0,255).astype(np.uint8)
def read(f,t,d):return np.frombuffer(ff('-ss',t,'-i',f,'-t',d,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()[:round(d*S)]
lev=lambda a,db:a*10**(db/20)/np.sqrt(np.mean(a*a))
c=3*S;mix=np.zeros((35*S,2),np.float32)
# Alarma: dos pares de pitidos secos, como el intercomunicador.
al=lev(read(M/'v2_apertura/phone_alarm_1.mp3',.2,.15),-22);e=np.ones(len(al));e[:240]=np.linspace(0,1,240);e[-480:]=np.linspace(1,0,480)
for t in (0,.25,.70,.95):i=round(t*S);mix[i:i+len(al)]+=al*e[:,None]
# Kelin por el parlante del celular al abrir los ojos. kelin_p3 de 9,25 a 11 s y sigue en B2 desde 11 s.
E0=1.25;song=read(M/'v2_apertura/kelin_p3.wav',8+E0,3-E0+.05)
X=np.fft.rfft(song.mean(1));fq=np.fft.rfftfreq(len(song),1/S);X*=1/np.sqrt(1+(520/np.maximum(fq,1))**6)/np.sqrt(1+(fq/3600)**8)
k=lev(np.repeat(np.fft.irfft(X,len(song))[:,None],2,1).astype(np.float32),-24);k[:480]*=np.linspace(0,1,480)[:,None];k[-2400:]*=np.linspace(1,0,2400)[:,None]
i=round(E0*S);mix[i:i+len(k)]+=k
tail=read(B2,0,32);assert len(tail)==32*S;mix[c:]+=tail;assert abs(mix).max()<1
OUT.mkdir(exist_ok=True)
old=(B2.parent/'ES.srt').read_text();old=re.sub(r'00:00:(\d\d),',lambda m:'00:00:%02d,'%(int(m[1])+3),old);old=re.sub(r'(?m)^(\d+)$',lambda m:str(int(m[1])+1),old)
(OUT/'ES.srt').write_text('1\n00:00:00,208 --> 00:00:02,917\nEsa misma mañana.\n\n'+old)
with tempfile.TemporaryDirectory() as t:
 t=Path(t);mix.astype('<f4').tofile(t/'m.raw')
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(t/'i1.mp4')],stdin=sp.PIPE)
 for n in range(N):p.stdin.write(frame(n).tobytes())
 p.stdin.close();assert p.wait()==0
 (t/'l').write_text(f'file i1.mp4\nduration 3.0\nfile {B2.resolve()}\n')
 ff('-f','concat','-safe',0,'-i',t/'l','-f','f32le','-ar',S,'-ac',2,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04B-I1-Despertar-Cafe-v01.mp4')

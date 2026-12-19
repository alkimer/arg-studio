"""B13 v01. Negro, #SAVETHEMUSIC con las letras originales y un unico clic del intercomunicador. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b13_04c_v01.py"""
from pathlib import Path
import os,subprocess as sp,tempfile
import cv2,numpy as np
os.chdir(Path(__file__).resolve().parents[1])
W,H,S,N,ON=1920,1080,48000,24,2   # ON: clic y letras juntos
OUT=Path('revisiones/04C-B13-v01');B12=Path('revisiones/04C-B12-v01/04C-B12-Confesion-v01.mp4')
ART=Path.home()/'Documents/BlenderProjects/intro_media/la_babosa_cierre.png'
SFX=Path.home()/'UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/intercomunicador_hablar.wav'
o=cv2.resize(cv2.imread(str(ART))[575:715,345:955],None,fx=2.6,fy=2.6,interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
d=o[...,2]-np.maximum(o[...,1],o[...,0]);a=np.clip((d-45)/90,0,1)*np.clip((d/np.maximum(o[...,2],1)-.5)/.2,0,1)
n,l,q,_=cv2.connectedComponentsWithStats((a>.3).astype(np.uint8));ok=(q[:,4]>3000);ok[0]=False
a*=cv2.dilate(ok[l].astype(np.uint8),np.ones((5,5),np.uint8));ys,xs=np.where(a>.4);R=np.s_[ys.min()-4:ys.max()+5,xs.min()-4:xs.max()+5]
t=(np.clip(o,0,255)*a[...,None])[R];h,w=t.shape[:2];y,x=(H-h)//2,(W-w)//2
card=np.zeros((H,W,3),np.uint8);card[y:y+h,x:x+w]=np.clip(t,0,255);black=np.zeros_like(card)
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
c=np.frombuffer(ff('-i',SFX,'-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2)[:1200].copy()   # 25 ms: solo el boton, sin el pitido
c*=.4/abs(c).max();c[-240:]*=np.linspace(1,0,240)[:,None]
mix=np.zeros((N*S//24,2),np.float32);mix[ON*2000:ON*2000+len(c)]=c
OUT.mkdir(exist_ok=True);F=OUT/'04C-B13-Cierre-v01.mp4'
with tempfile.TemporaryDirectory() as t:
 t=Path(t);mix.astype('<f4').tofile(t/'m.raw')
 p=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-f','f32le','-ar',str(S),'-ac','2','-i',str(t/'m.raw'),'-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288','-c:a','aac','-b:a','320k','-movflags','+faststart',str(F)],stdin=sp.PIPE)
 for n in range(N):p.stdin.write((card if n>=ON else black).tobytes())
 p.stdin.close();assert p.wait()==0
 # contexto: confesion aprobada + cierre. Video de B12 copiado sin recomprimir
 (t/'l.txt').write_text(''.join(f"file '{f.resolve()}'\n" for f in(B12,F)))
 ff('-f','concat','-safe','0','-i',t/'l.txt','-map','0:v','-c','copy',t/'v.mp4')
 s=b''.join(ff('-i',f,'-vn','-ar',S,'-ac',2,'-f','f32le','-')[:k*2000*8].ljust(k*2000*8,b'\0') for f,k in((B12,144),(F,N)));(t/'a.raw').write_bytes(s)
 ff('-i',t/'v.mp4','-f','f32le','-ar',S,'-ac',2,'-i',t/'a.raw','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT/'04C-B12-B13-con-contexto-v01.mp4')

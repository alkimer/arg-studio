"""v02 (21/12/2026): la placa EARLIER THAT MORNING con sombra más amplia y oscura (desenfoque 45, oscurece 85 %),
porque sobre la pared clara del despertar no se leía (fondo 164 -> 98 de luminancia, texto 243).
Tomas 5 y 6 nuevas del Mashup (clips de Google Flow de Marco, aprobados el 21/12/2026), listas para el borrador 06. Local, sin costo.
Uso: /opt/anaconda3/bin/python3 scripts/tomas56_v02.py
- Toma 5 (72 cuadros): cuadros 12 a 83 de toma5-flow-despertar-v01.mp4, con la placa EARLIER THAT MORNING de i1_04b_v01.py
  (doce_oyentes): DIN Condensed Bold 92, (112,96), crema, entra en 3 cuadros desde el 5 con sombra suave.
- Toma 6 (100 cuadros): toma6-flow-desayuno-v01.mp4 entero (96 cuadros) un 4 % más lento, para no mover el resto del montaje.
Sin audio: el sonido sale del borrador (alarma, Kelin del celular y de la tele)."""
import subprocess as sp
from pathlib import Path
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
M=Path(__file__).resolve().parents[1];O=M/'revisiones/tomas56-v02';O.mkdir(parents=True,exist_ok=True)
W,H=1920,1080
ENC=['-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
def leer(f):
 c=cv2.VideoCapture(str(f));r=[]
 while True:
  ok,x=c.read()
  if not ok:return r
  r.append(x)
# ---- toma 5
src=leer(M/'arte/despertar-v01/flow/toma5-flow-despertar-v01.mp4')[12:84];assert len(src)==72
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',92)
def title(k):
 im=Image.new('RGBA',(W,H));ImageDraw.Draw(im).text((112,96),'EARLIER THAT MORNING',font=F,fill=(255,240,212,int(255*k)),anchor='lt')
 return np.array(im)[...,[2,1,0,3]].astype(np.float32)
T={k:title(k/3) for k in range(4)};sh=np.clip(cv2.GaussianBlur(T[3][...,3],(0,0),45)[...,None]/255*3,0,1)
def frame(n):
 k=min(3,max(0,n-5));t=T[k];a=src[n].astype(np.float32)*(1-.85*sh*k/3);m=t[...,3:]/255
 return np.clip(a*(1-m)+t[...,:3]*m,0,255).astype(np.uint8)
o5=O/'toma5-despertar-flow-v01.mp4';assert not o5.exists()
p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv',*ENC,str(o5)],stdin=sp.PIPE)
for n in range(72):p.stdin.write(frame(n).tobytes())
p.stdin.close();assert p.wait()==0
# ---- toma 6
o6=O/'toma6-desayuno-flow-v01.mp4';assert not o6.exists()
sp.check_call(['ffmpeg','-v','error','-i',str(M/'arte/desayuno-v01/flow/toma6-flow-desayuno-v01.mp4'),'-an','-vf','setpts=PTS*100/96,fps=24,scale=out_color_matrix=bt709:out_range=tv','-frames:v','100',*ENC,str(o6)])
for f in (o5,o6):print(f.name,sp.check_output(['ffprobe','-v','error','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',str(f)]).decode().strip())

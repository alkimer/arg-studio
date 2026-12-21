"""Tomas 8 y 9 del Mashup, cambios pedidos por Marco el 21/12/2026. Local; los dos sonidos de bolsa salen de Stable Audio.
Uso: /opt/anaconda3/bin/python3 scripts/tomas89_v01.py
- Toma 8 (B5): el portón del cielo dura 2 s más: 64 cuadros (cuadros 36 a 162 de intro-5-cielo.mp4 al doble) en vez de 16
  (36 a 86 al triple). Sigue el expediente igual (cuadros 568-695 del clip 04B). La bolsa dibujada (mancha negra que bajaba,
  680-695) se reemplaza por una capucha de tela más realista: pliegues, desenfoque de lente cercana, borde con luz, tirón de
  cámara y luz que se filtra por la trama.
- Toma 9 (I3): solo cuando le sacan la bolsa (cuadros 696-711); se quitan «Was the bag really necessary?» y «It's policy».
Salida: revisiones/tomas89-v01/ (B5-cielo-bolsa-v01.mp4, I3-saca-bolsa-v01.mp4, son_B4_I3.wav)."""
import subprocess as sp
from pathlib import Path
import cv2,numpy as np
M=Path(__file__).resolve().parents[1];O=M/'revisiones/tomas89-v01';O.mkdir(parents=True,exist_ok=True)
BP=Path.home()/'Documents/BlenderProjects';V2=BP/'intro_media';C6=BP/'intros/doce_oyentes/media/corte06'
SRC=BP/'intros/mashup/media/borrador07/04B-B1-Intercom-Despertar-v02.mp4'
W,H,S,F=1920,1080,48000,2000
ENC=['-c:v','libx264','-crf','12','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv']
EXTRA=48;BOLSA0=677   # cuadro del clip 04B donde empieza a caer la capucha
def leer(f,a,b):
 c=cv2.VideoCapture(str(f));c.set(cv2.CAP_PROP_POS_FRAMES,a);r=[c.read()[1] for _ in range(a,b)];assert r[-1] is not None;return r
def escribir(fr,out):
 assert not out.exists(),out
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv',*ENC,str(out)],stdin=sp.PIPE)
 for x in fr:p.stdin.write(np.clip(x,0,255).astype(np.uint8).tobytes())
 p.stdin.close();assert p.wait()==0
# ---------------- capucha (POV: la tela está a centímetros del ojo, así que su borde llega muy desenfocado)
rng=np.random.default_rng(27)
gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
def ruido(esc,sem):
 r=np.random.default_rng(sem).random((H//esc+3,W//esc+3)).astype(np.float32);return cv2.resize(r,(W+3*esc,H+3*esc),interpolation=cv2.INTER_CUBIC)[:H,:W]
PL=ruido(220,1)*.65+ruido(90,2)*.35                             # pliegues grandes
TRAMA=(np.sin(gx*np.pi/3.2)**2*np.sin(gy*np.pi/3.2)**2).astype(np.float32)   # trama fina de la tela
def tela(dy,dx=0):
 p=np.roll(np.roll(PL,int(dy),0),int(dx),1)
 lum=4+16*np.clip((p-.3)*1.5,0,1)**1.6
 return np.dstack([lum*.92,lum*.92,lum*1.04])
def capucha(fondo,t,i):
 """t: 0 arriba, fuera de cuadro -> 1 tapa todo"""
 boca=-.25*H+t*1.6*H-140*np.cos((gx/W-.5)*np.pi)                # boca de la bolsa: el centro baja primero
 blando=90+60*t                                                 # borde muy desenfocado
 m=np.clip((boca-gy)/blando+.5,0,1)**1.3
 fr=fondo.astype(np.float32)
 fr=fr*(1-.45*np.clip((boca+260-gy)/260,0,1)[...,None])          # la tela tapa la luz antes de tapar la imagen
 fr=cv2.GaussianBlur(fr,(0,0),1+5*t)                            # el golpe desenfoca
 te=cv2.blur(tela(t*300),(1,1+2*int(18*np.sin(np.pi*t))))      # movimiento de caída
 out=fr*(1-m[...,None])+te*m[...,None]
 a=np.sin(np.pi*t);dx,dy,r=rng.normal(0,10*a),abs(rng.normal(0,14*a)),rng.normal(0,.8*a)
 Mx=cv2.getRotationMatrix2D((W/2,H/2),r,1+.04*a);Mx[:,2]+=(dx,dy)
 return cv2.warpAffine(out,Mx,(W,H),borderMode=cv2.BORDER_REFLECT)
def tapada(n,N):   # adentro de la bolsa: negro, y la lámpara se filtra apenas por la trama, con la respiración
 resp=.5+.5*np.sin(n/N*np.pi*1.5)
 base=tela(n*1.5,n*.8)
 foco=np.exp(-(((gx-W*.55)/(W*.35))**2+((gy-H*.35)/(H*.45))**2))
 luz=foco*TRAMA*(22+14*resp)*(1-.5*n/N)
 return base+luz[...,None]*np.array([.8,.9,1.0])
# ---------------- toma 8
cielo=leer(V2/'intro-5-cielo.mp4',36,164)[::2];assert len(cielo)==64
expe=leer(SRC,568,696)
b5=[x.astype(np.float32) for x in cielo];FONDO=expe[BOLSA0-568]
NC=8;NT=696-BOLSA0-NC
for n,x in enumerate(expe):
 c=568+n
 if c<BOLSA0:b5.append(x.astype(np.float32))
 elif c<BOLSA0+NC:t=(c-BOLSA0+1)/NC;b5.append(capucha(FONDO,t**1.6,c))
 else:b5.append(tapada(c-BOLSA0-NC,NT))
assert len(b5)==192;escribir(b5,O/'B5-cielo-bolsa-v01.mp4')
# ---------------- toma 9
i3=leer(SRC,696,712);escribir([x.astype(np.float32) for x in i3],O/'I3-saca-bolsa-v01.mp4')
print('video listo')

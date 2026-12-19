"""B2 + B3 v01. Televisor apagado, placa del Evento y reflejo de Cristian con la corbata. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b2_04b_v01.py [--fijos carpeta]"""
from pathlib import Path
import os,re,sys,subprocess as sp,tempfile
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parents[1])
M=Path.home()/'Documents/BlenderProjects/intro_media/v2_apertura'
OUT=Path('revisiones/04B-B2-v01');B3=Path('revisiones/04B-B3-v01/04B-B3-Canales-Piano-v01.mp4')
W,H,S,N=1920,1080,48000,96
font=lambda n:ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',n)
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
ease=lambda t:(lambda u:u*u*(3-2*u))(min(1,max(0,t)))

# --- Cristian de la hoja aprobada, prolongado por debajo del nudo ---
K=1.12;PW,PH=790,1080
sheet=Image.open('arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png').convert('RGB').crop((0,0,680,806))
sheet=np.array(sheet.resize((int(680*K),int(806*K)),Image.LANCZOS))
body=np.zeros((PH,PW,3),np.uint8);body[:]=(38,52,54)
h,w=sheet.shape[:2];w=min(w,PW);Y=22
body[Y:Y+h,:w]=sheet[:,:w]
body[Y+h:,:w]=cv2.GaussianBlur(sheet[-6:].mean(0,keepdims=True).astype(np.float32),(9,1),0)[:,:w].astype(np.uint8)
KX,KY=int(400*K),Y+int(772*K)  # nudo
SK,SH,RIM,LN=(142,92,60),(104,68,47),(232,160,102),(52,34,26)
Z0=1.42  # tamano de las manos respecto de la cara
def hand(d,x,y,m,grip):
 """Puno que sostiene la corbata. m=-1 izquierda, 1 derecha. Coordenadas a 2x."""
 p=lambda a,b:((x+m*a*Z0)*2,(y+b*Z0)*2)
 d.polygon([p(70,60),p(128,18),p(330,230),p(230,330)],fill=(34,28,28),outline=LN)      # manga
 d.polygon([p(62,52),p(116,8),p(142,32),p(88,80)],fill=(146,130,104),outline=LN)      # puno de camisa
 d.polygon([p(18,-34),p(66,-40),p(112,10),p(66,58),p(16,42)],fill=SK,outline=LN)      # dorso
 d.polygon([p(40,30),p(84,36),p(66,58),p(16,42)],fill=SH)
 def cap(a,b,c,e,r,col):
  (x0,y0),(x1,y1)=p(a,b),p(c,e)
  for rr,cc in ((r+2.5,LN),(r,col)):
   q=rr*2*Z0;d.line([x0,y0,x1,y1],fill=cc,width=int(q*2))
   for X,Z in ((x0,y0),(x1,y1)):d.ellipse([X-q,Z-q,X+q,Z+q],fill=cc)
 for i in range(4):
  b=-22+i*18;cap(34,b,-4-grip+2*i,b+5,8.5,[SK,(134,87,57),(122,79,53),SH][i])
 cap(44,-34,2,-42+grip*.5,9.5,SK)                                                     # pulgar
 # Filo de luz: en la hoja la luz llega desde la izquierda.
 d.line([p(10,-51),p(44,-45),p(68,-41),p(113,9)],fill=RIM if m<0 else (150,100,66),width=9 if m<0 else 5,joint='curve')
 d.line([p(116,8),p(142,32)],fill=(206,170,124) if m<0 else (130,112,88),width=6)
def pose(n):
 # A doses: ajusta, tira de la punta y acomoda el nudo con dos tironcitos.
 t=n//2*2/24
 up=20*ease((t-.5)/1.1)+7*np.sin(np.pi*min(1,max(0,(t-2.2)/.45)))+6*np.sin(np.pi*min(1,max(0,(t-2.9)/.4)))
 sway=3*np.sin(t*5.2);down=26*ease((t-.5)/1.1)+9*np.sin(np.pi*min(1,max(0,(t-2.2)/.45)))
 im=Image.fromarray(body).resize((PW*2,PH*2),Image.BICUBIC);d=ImageDraw.Draw(im)
 ky=KY+16-up
 T=(30,28,33)
 d.polygon([((KX+a)*2,(ky+b)*2) for a,b in [(-19,26),(19,26),(40,260),(-40,260)]],fill=T,outline=(62,52,52))
 d.polygon([((KX+a)*2,(ky+b)*2) for a,b in [(-33,-24),(33,-24),(21,30),(-21,30)]],fill=(44,40,46),outline=(84,68,62))
 hand(d,KX+20+sway*.4,ky+150+down,1,16)    # tira de la punta
 hand(d,KX-24+sway*.4,ky+14,-1,20)          # sostiene el nudo
 a=np.array(im.resize((PW,PH),Image.LANCZOS))[:,::-1]  # espejo
 lift=ease((t-.4)/.9)*1.6-.9*ease((t-2.9)/.5)   # levanta apenas el menton
 return cv2.warpAffine(a,cv2.getRotationMatrix2D((PW/2,PH),lift*.8,1+.004*lift),(PW,PH),borderMode=cv2.BORDER_REPLICATE)

# --- Vidrio apagado, mismo marco que B3 ---
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
glassbg=np.float32([9,17,21])+np.float32([13,24,28])*np.clip(1-np.hypot((xx/W-.8)*1.1,yy/H-.3),0,1)[...,None]
win=Image.new('L',(W,H));wd=ImageDraw.Draw(win)
for x in (1560,1700):wd.polygon([(x,60),(x+118,60),(x+18,610),(x-100,610)],fill=255)
glassbg=glassbg+np.float32([20,27,27])*cv2.GaussianBlur(np.array(win).astype(np.float32)/255,(0,0),16)[...,None]
fr=Image.new('L',(W,H),0);ImageDraw.Draw(fr).rounded_rectangle([34,26,W-35,H-27],38,fill=255)
glass=cv2.GaussianBlur(np.array(fr).astype(np.float32)/255,(0,0),2)[...,None]
vig=(1-.42*np.clip(np.hypot((xx/W-.5)*1.15,yy/H-.5)-.28,0,1))[...,None]
PX=1085
edge=np.clip(np.minimum(np.arange(PW)/130,(PW-np.arange(PW))/60),0,1)[None,:,None].astype(np.float32)
def reflection(n):
 a=pose(n).astype(np.float32);a=cv2.GaussianBlur(a,(0,0),1.3)
 lu=a@np.float32([.3,.59,.11]);k=np.clip((lu-50)/55,0,1);r=a*(k*k*(3-2*k))[...,None]*.86  # solo lo iluminado se refleja
 r=r*np.float32([.80,.86,.88])*.80*edge
 o=np.zeros((H,W,3),np.float32);x1=min(W,PX+PW);o[:,PX:x1]=r[:,:x1-PX]
 return o+.16*np.roll(o,(5,9),(0,1))  # doble reflejo del vidrio
def title(n):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);X=130
 for start,y,t,z,c in [(6,372,'SIX MONTHS AGO,',92,(255,240,212)),(20,470,'THE EVENT',210,(255,143,32)),(30,676,'MADE THE WORLD',112,(255,240,212)),(30,788,'FORGET REAL MUSIC.',112,(255,240,212))]:
  if n>=start:d.text((X,y),t,font=font(z),fill=c+(int(255*min(1,(n-start+1)/3)),),anchor='lt')
 return np.array(im).astype(np.float32)
ON=90  # encendido: linea, apertura y nieve
rng=np.random.default_rng(27)
def frame(n):
 if n<ON:
  a=glassbg+reflection(n);t=title(n);al=t[...,3:]/255
  a=a*(1-al*.96)+t[...,:3]*al;a=a+.10*cv2.GaussianBlur(a,(0,0),22)
 else:
  k=n-ON;hh=[2,4,40,230,H//2,H//2][k]
  a=glassbg*.8;s=cv2.resize(rng.integers(15,235,(270,480),dtype=np.uint8),(W,H),interpolation=cv2.INTER_NEAREST).astype(np.float32)[...,None]*np.float32([.86,.97,1])
  if k<2:s=np.full_like(a,235)
  a[H//2-hh:H//2+hh]=s[H//2-hh:H//2+hh]
  a=a+.35*cv2.GaussianBlur(a,(0,0),20)
 return np.clip(a*vig*glass+np.float32([9,14,17])*(1-glass),0,255).astype(np.uint8)
if '--fijos' in sys.argv:
 d=Path(sys.argv[-1]);Image.fromarray(np.vstack([np.hstack([frame(a)[::2,::2],frame(b)[::2,::2]]) for a,b in [(2,14),(24,60),(91,93)]])).save(d/'b2f.png')
 Image.fromarray(frame(60)).save(d/'b2g.png');sys.exit()

# --- Sonido: cuarto casi mudo, reloj, encendido. La cancion entra recien con el canal 4 ---
def read(f,t,d):return np.frombuffer(ff('-ss',t,'-i',f,'-t',d,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()[:round(d*S)]
def lev(a,db):return a*10**(db/20)/np.sqrt(np.mean(a*a))
c=4*S;head=np.zeros((c,2),np.float32)
for f,db in (('amp_hum_1.mp3',-46),('clock_ticking_2.mp3',-38)):
 a=lev(read(M/f,.3,4),db);head[:len(a)]+=a
a0=round(ON/24*S);L=c-a0;s=lev(read(M/'tv_static_1.mp3',1,L/S+.01)[:L],-24);s*=np.clip(np.arange(L)/(.07*S),0,1)[:,None]
tt=np.arange(int(.12*S))/S;pop=.34*np.sin(2*np.pi*(62*tt+30*np.exp(-tt*40)/40))*np.exp(-tt*34);pop[:48]*=np.linspace(0,1,48)
head[a0:]+=s;head[a0:a0+len(pop)]+=pop[:,None]
head[:960]*=np.linspace(0,1,960)[:,None];head[-240:]*=np.linspace(1,0,240)[:,None]
tail=read(B3,0,28);assert len(tail)==28*S
mix=np.concatenate([head,tail]).astype('<f4');assert abs(mix).max()<1
OUT.mkdir(exist_ok=True)
old=(B3.parent/'ES.srt').read_text()
old=re.sub(r'00:00:(\d\d),',lambda x:'00:00:%02d,'%(int(x[1])+4),old);old=re.sub(r'(?m)^(\d+)$',lambda x:str(int(x[1])+1),old)
(OUT/'ES.srt').write_text('1\n00:00:00,250 --> 00:00:03,750\nHace seis meses, el Evento hizo que\nel mundo olvidara la música real.\n\n'+old)
with tempfile.TemporaryDirectory() as t:
 t=Path(t);mix.tofile(t/'m.raw')
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(t/'b2.mp4')],stdin=sp.PIPE)
 last=None
 for n in range(N):
  q=n if n>=ON or n<36 else n//2*2
  if last is None or last[0]!=q:last=(q,frame(q).tobytes())
  p.stdin.write(last[1])
 p.stdin.close();assert p.wait()==0
 (t/'l').write_text(f'file b2.mp4\nduration 4.0\nfile {B3.resolve()}\n')
 ff('-f','concat','-safe',0,'-i',t/'l','-f','f32le','-ar',S,'-ac',2,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04B-B2-Evento-Canales-v01.mp4')

"""B3 + B4 v01. Tres canales, los mismos nueve dibujos de Kelin. Local, sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/b3_04b_v01.py [--fijos carpeta]"""
from pathlib import Path
import os,re,sys,subprocess as sp,tempfile
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parents[1])
M=Path.home()/'Documents/BlenderProjects/intro_media'
OUT=Path('revisiones/04B-B3-v01');B4=Path('revisiones/04B-B4-v01/04B-B4-Piano-Traslado-v01.mp4')
W,H,S=1920,1080,48000
FN='/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf'
font=lambda n:ImageFont.truetype(FN,n)
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])

# --- Pantalla enderezada y recorte de Kelin, cuadros 60 a 68 ---
cap=cv2.VideoCapture(str(M/'intro-2.5_kelin_tv.mp4'));cap.set(cv2.CAP_PROP_POS_FRAMES,60)
src=[cap.read()[1] for _ in range(9)]
gray=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in src]
quad=np.float32([[80,0],[820,76],[814,466],[72,436]])  # cuadro 64
P=cv2.getPerspectiveTransform(quad,np.float32([[0,0],[W,0],[W,H],[0,H]]))
mask=np.zeros_like(gray[0]);mask[330:475,60:840]=255  # el zócalo original sirve de ancla
def flat(i):
 T=np.eye(2,3,dtype=np.float32)
 _,T=cv2.findTransformECC(gray[4],gray[i],T,cv2.MOTION_TRANSLATION,(3,100,1e-5),mask,5)
 return cv2.warpPerspective(src[i],P@np.linalg.inv(np.vstack([T,[0,0,1]])),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
plates=[flat(i) for i in range(9)]
qy,qx=np.mgrid[0:270,0:480]/np.float32([270,480])[:,None,None]
Q=np.stack([np.ones_like(qx),qx,qy,qx*qx,qy*qy,qx*qy,qx**3,qy**3,qx*qx*qy,qx*qy*qy],2)
def matte(im):
 s=cv2.resize(im,(480,270),interpolation=cv2.INTER_AREA);f=s.astype(np.float32)
 # Ajusta el degradado azul del estudio y separa lo que difiere de el.
 ok=(f[...,0]-f[...,2]>22)&(f.max(2)>88);ok[200:]=False
 for _ in range(5):
  c=np.linalg.lstsq(Q[ok],f[ok],rcond=None)[0];d=np.abs(f-Q@c).max(2);ok=d<14;ok[200:]=False
 g=np.where(d>34,cv2.GC_FGD,np.where(d>17,cv2.GC_PR_FGD,np.where(d>9,cv2.GC_PR_BGD,cv2.GC_BGD))).astype(np.uint8)
 g[:,:20]=g[:,-12:]=cv2.GC_BGD;g[:10]=cv2.GC_BGD
 cv2.grabCut(s,g,None,np.zeros((1,65)),np.zeros((1,65)),3,cv2.GC_INIT_WITH_MASK)
 m=np.isin(g,(1,3)).astype(np.uint8);m[130:,20:112]|=(d[130:,20:112]>12).astype(np.uint8);m[203:]=0
 m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
 n,l,st,_=cv2.connectedComponentsWithStats(m)
 for k in range(1,n):
  if st[k,4]<250:m[l==k]=0
 # Tapa agujeros internos.
 n,l,st,_=cv2.connectedComponentsWithStats(1-m)
 for k in range(1,n):
  if st[k,4]<900:m[l==k]=1
 m[203:]=m[202];m=m.astype(np.float32)
 return np.clip(cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_CUBIC),(0,0),5)*1.5-.45,0,1)[...,None]
mattes=[matte(p) for p in plates]
def sharpen(p):return np.clip(p*1.7-cv2.GaussianBlur(p,(0,0),5)*.7,0,255)
people=[sharpen(p.astype(np.float32)) for p in plates]

# --- Fondos y gráfica de cada canal (RGB) ---
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def grad(a,b,cx=.5,cy=.4):
 d=np.clip(np.hypot((xx/W-cx)*1.3,yy/H-cy),0,1)[...,None]
 return Image.fromarray((np.float32(a)*(1-d)+np.float32(b)*d).astype(np.uint8))
def blur(im,n):return Image.fromarray(cv2.GaussianBlur(np.array(im),(0,0),n))
def news():
 im=grad((120,160,205),(24,48,92));d=ImageDraw.Draw(im)
 for x in range(-200,W,260):d.polygon([(x,0),(x+90,0),(x+390,H),(x+300,H)],fill=(62,98,150))
 return blur(im,9)
def sport():
 im=grad((92,170,84),(14,62,38),.5,.75);d=ImageDraw.Draw(im)
 for k in range(0,8,2):d.rectangle([k*240,430,k*240+240,H],fill=(58,136,60))
 d.rectangle([0,0,W,425],fill=(24,38,50))
 r=np.random.default_rng(27)
 for _ in range(2600):
  x,y=r.integers(0,W),r.integers(110,415);c=tuple(int(v) for v in r.integers(60,190,3));d.ellipse([x,y,x+13,y+15],fill=c)
 d.line([0,430,W,430],fill=(235,240,230),width=10);d.ellipse([560,560,1360,980],outline=(235,240,230),width=10)
 for x in (170,1750):d.ellipse([x-90,20,x+90,110],fill=(255,252,225))
 return blur(im,7)
def weather():
 im=grad((250,190,92),(206,92,46),.8,.2);d=ImageDraw.Draw(im)
 for cx in (300,1620):
  for a in np.arange(0,2*np.pi,np.pi/6):d.line([cx+150*np.cos(a),330+150*np.sin(a),cx+205*np.cos(a),330+205*np.sin(a)],fill=(255,236,150),width=20)
  d.ellipse([cx-120,210,cx+120,450],fill=(255,228,110))
 return blur(im,3)
def fit(d,t,box,n,fill):
 x0,y0,x1,y1=box
 while d.textlength(t,font=font(n))>x1-x0-50:n-=2
 d.text(((x0+x1)/2,(y0+y1)/2+n*.07),t,font=font(n),fill=fill,anchor='mm')
Y0,Y1=812,992  # tapa el zócalo original
def overlay(k):
 im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
 # El recorte termina detrás del zócalo, que llega hasta abajo.
 base=[(12,30,66),(10,40,26),(110,38,18)][k];d.rectangle([0,Y0,W,H],fill=base+(255,))
 if k==0:
  d.rectangle([60,Y0,330,Y1],fill=(24,74,168));fit(d,'LIVE',(60,Y0,330,Y1),130,'white')
  d.rectangle([330,Y0,W-60,Y1],fill=(232,234,236));fit(d,'KELIN DUMA ANNOUNCES NEW SINGLE',(330,Y0,W-60,Y1),138,(18,20,26))
  d.rectangle([60,Y1,W-60,Y1+16],fill=(200,36,32))
 elif k==1:
  for a,b,t,c,f in [(60,740,'KELIN',(238,240,236),(14,30,20)),(740,1180,'3 - 3',(250,206,40),(20,24,20)),(1180,W-60,'KELIN',(238,240,236),(14,30,20))]:
   d.rectangle([a,Y0,b,Y1],fill=c);fit(d,t,(a,Y0,b,Y1),168,f)
 else:
  for a,b,t,c in [(60,W//2-8,'TODAY: KELIN',(255,238,196)),(W//2+8,W-60,'TOMORROW: KELIN',(255,214,120))]:
   d.rectangle([a,Y0,b,Y1],fill=c);fit(d,t,(a,Y0,b,Y1),138,(72,22,10))
 d.text((W-95,70),'CH %d'%(4+k),font=font(96),fill=(150,255,160),anchor='ra',stroke_width=5,stroke_fill=(8,30,14))
 return np.array(im).astype(np.float32)
bgs=[np.array(f()).astype(np.float32) for f in (news,sport,weather)];ovs=[overlay(k) for k in range(3)]
tint=[(1,1,1),(.97,1.03,.95),(1.1,1,.86)]

# --- Vidrio y marco del televisor ---
scan=(1-.09*(np.arange(H)%4<2))[:,None,None].astype(np.float32)
vig=(1-.42*np.clip(np.hypot((xx/W-.5)*1.15,yy/H-.5)-.28,0,1))[...,None]
fr=Image.new('L',(W,H),0);ImageDraw.Draw(fr).rounded_rectangle([34,26,W-35,H-27],38,fill=255)
glass=cv2.GaussianBlur(np.array(fr).astype(np.float32)/255,(0,0),2)[...,None]
def tv(a):
 a=a+.10*cv2.GaussianBlur(a,(0,0),22)
 return np.clip(a*scan*vig*glass+np.float32([9,14,17])*(1-glass),0,255).astype(np.uint8)
def shot(k,i):
 m=mattes[i];a=people[i][...,::-1]*np.float32(tint[k])*m+bgs[k]*(1-m)
 o=ovs[k];al=o[...,3:]/255;return tv(a*(1-al)+o[...,:3]*al)
rng=np.random.default_rng(12)
def snow(k):
 n=cv2.resize(rng.integers(15,235,(270,480),dtype=np.uint8),(W,H),interpolation=cv2.INTER_NEAREST).astype(np.float32)
 a=np.repeat(n[...,None],3,2)*np.float32([.86,.97,1]);y=int(rng.integers(200,700));a[y:y+110]*=.3
 return tv(a)
cards=[[shot(k,i) for i in range(9)] for k in range(3)]
# Canal 4: 0-21, canal 5: 24-45, canal 6: 48-71. Dos cuadros de nieve por cambio.
frames=[]
for n in range(72):
 k,j=divmod(n,24)
 frames.append(snow(k) if j>=22 and k<2 else cards[k][[2,3,4,5,6,7,8,8,7,6,5,4][j//2]])  # a doses, misma pose en los tres
if '--fijos' in sys.argv:
 Image.fromarray(np.vstack([np.hstack([np.vstack([plates[i][::4,::4,::-1],(people[i][::4,::4,::-1]*mattes[i][::4,::4]+np.float32([255,0,255])*(1-mattes[i][::4,::4])).astype(np.uint8)]) for i in r]) for r in (range(5),range(4,9))])).save(Path(sys.argv[-1])/'m.png')
 d=Path(sys.argv[sys.argv.index('--fijos')+1])
 Image.fromarray(np.vstack([np.hstack([frames[a][::2,::2],frames[b][::2,::2]]) for a,b in [(4,18),(28,42),(52,66),(22,71)]])).save(d/'b3.png');sys.exit()

# --- Sonido: la canción corre sin saltos, del parlante de la tele a los auriculares ---
def read(f,t,d):return np.frombuffer(ff('-ss',t,'-i',f,'-t',d,'-vn','-ar',S,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()[:round(d*S)]
song=read(M/'v2_apertura/kelin_p3.wav',15,5.5);c=3*S
g=min(10**(-19/20)/np.sqrt(np.mean(song[c:]**2)),.79/np.max(abs(song[c:])));song*=g
X=np.fft.rfft(song[:c+4800].mean(1));fq=np.fft.rfftfreq(c+4800,1/S)
X*=1/np.sqrt(1+(240/np.maximum(fq,1))**6)/np.sqrt(1+(fq/4200)**6)
small=np.repeat(np.fft.irfft(X,c+4800)[:,None],2,1).astype(np.float32)
small*=np.sqrt(np.mean(song[:c]**2)/np.mean(small[:c]**2))*.89
head=small[:c].copy();head[:480]*=np.linspace(0,1,480)[:,None]
st=read(M/'v2_apertura/tv_static_1.mp3',1,.2)
for n in (22,46):
 a=round(n/24*S);L=round(2.6/24*S);z=st[:L]*np.hanning(L)[:,None]**.4;z*=10**(-23/20)/np.sqrt(np.mean(z**2));head[a:a+L]=head[a:a+L]*.8+z
tail=read(B4,0,25);assert len(tail)==25*S
tail[:1200]+=song[c:c+1200]*np.linspace(1,0,1200)[:,None]  # compensa la entrada de 25 ms de B4
mix=np.concatenate([head,tail]).astype('<f4');print('pico',abs(head).max(),'rms tele',np.sqrt(np.mean(head**2)),'rms B4',np.sqrt(np.mean(tail[:S]**2)))
assert abs(mix).max()<1
OUT.mkdir(exist_ok=True)
old=re.sub(r'00:00:(\d\d),',lambda x:'00:00:%02d,'%(int(x[1])+3),(B4.parent/'ES.srt').read_text())
old=re.sub(r'(?m)^(\d+)$',lambda x:str(int(x[1])+3),old)
new=''.join(f'{i}\n00:00:{a} --> 00:00:{b}\n{t}\n\n' for i,a,b,t in [(1,'00,000','00,917','Kelin Duma anuncia nuevo tema.'),(2,'01,000','01,917','Kelin 3, Kelin 3.'),(3,'02,000','03,000','Hoy: Kelin. Mañana: Kelin.')])
(OUT/'ES.srt').write_text(new+old)
with tempfile.TemporaryDirectory() as t:
 t=Path(t);mix.tofile(t/'m.raw')
 p=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(t/'b3.mp4')],stdin=sp.PIPE)
 for f in frames:p.stdin.write(f.tobytes())
 p.stdin.close();assert p.wait()==0
 (t/'l').write_text(f'file b3.mp4\nduration 3.0\nfile {B4.resolve()}\n')
 ff('-f','concat','-safe',0,'-i',t/'l','-f','f32le','-ar',S,'-ac',2,'-i',t/'m.raw','-i',OUT/'ES.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',OUT/'04B-B3-Canales-Piano-v01.mp4')

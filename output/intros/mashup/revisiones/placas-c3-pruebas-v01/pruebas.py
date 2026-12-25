from pathlib import Path
import os,cv2 as c, numpy as np,subprocess as sp
from PIL import Image,ImageFont,ImageDraw
os.chdir(Path(__file__).resolve().parent)
V='../mashup-candidato-3/idiomas/MASHUP-CANDIDATO-3-ES-v03.mp4'
W,H=1920,1080
c.setNumThreads(3)
rng=np.random.default_rng(274)
Y,X=np.mgrid[-1:1:1080j,-1:1:1920j].astype('f')
def noise(y,x):
 return c.resize(rng.standard_normal((y,x)).astype('f'),(W,H),interpolation=c.INTER_CUBIC)
def lettering(line,font,k,sz,track,angle=0,shear=0):
 ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+font+'.ttc',sz,index=k)
 im=Image.new('L',(2800,650));d=ImageDraw.Draw(im);x=100
 for l in line:
  d.text((x,90),l,255,font=ft)
  x+=ft.getlength(l)+track
 im=im.crop(im.getbbox());a=np.array(im)
 m=c.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),angle,1)
 m[:,2]+=[960-a.shape[1]/2,540-a.shape[0]/2]
 m[0,1]-=shear;m[0,2]+=shear*a.shape[0]/2
 return c.warpAffine(a,m,(W,H)).astype('f')/255
def paint(bg,col,m):
 a=np.clip(m,0,1)[:,:,None]
 return bg*(1-a)+np.array(col,'f')*a
def card(i,live):
 t='EN VIVO.' if live else 'GRABEN UNA CANCIÓN.'
 field=noise(9,16)*.52+noise(36,64)*.21+noise(130,210)*.17+noise(540,960)*.1
 fall=np.exp(-1.55*(X*X+Y*Y))
 if i==0:
  bg=np.array([6,9,10],dtype='f')+np.array([10,20,18],dtype='f')*fall[:,:,None]*np.clip(1+field*.39,0,2)[:,:,None]
  m=lettering(t,'Futura',4,211 if live else 132,2,3.7,.15)
  ink=1-np.clip((noise(385,690)+field*.8+noise(H,W)*.42-1.88)*.95,0,1)
  m=c.remap(m,(X+1)*959.5+noise(230,440)*.87,(Y+1)*539.5+noise(230,440)*.93,c.INTER_LINEAR)
  bg=paint(bg,[255,111,54] if live else [245,216,167],m*ink*(.945+.047*field))
 elif i==1:
  haze=np.exp(-((X-.07)**2*1.8+(Y+.75)**2*2.8))
  bg=np.array([8,6,7],dtype='f')+np.array([63,30,13],dtype='f')*(haze*(1+.09*field))[:,:,None]
  m=lettering(t,'Baskerville',4,128 if live else 91,22 if live else 12)
  bg=paint(bg,[255,213,155],c.GaussianBlur(m,(0,0),8)*.2)
  bg=paint(bg,[255,239,210],m)
 else:
  bg=np.array([11,10,10],dtype='f')+np.array([17,15,14],dtype='f')*(fall*(1+.24*field))[:,:,None]
  length=454 if live else 674
  tape=np.zeros((H,W),'f')
  poly=[]
  for side in [-1,1]:
   for dy in range(-99,100,2):
    z=960+side*length+int(7*np.sin(dy*.05)+rng.normal()*3-dy*.14)
    poly.append([z,540+side*dy])
  c.fillPoly(tape,[np.int32(poly)],1)
  r=c.getRotationMatrix2D((960,540),-1.4 if live else 2,1)
  tape=c.warpAffine(tape,r,(W,H))
  mat=field*6+noise(H,W)*7+noise(560,19)*2
  bg=paint(bg,[0,0,0],np.roll(c.GaussianBlur(tape,(15,15),4),8,axis=0)*.8)
  bg=paint(bg,([217,74,32] if live else [226,208,172])+mat[:,:,None],tape*.97)
  m=lettering(t,'AmericanTypewriter',2,129 if live else 85,5 if live else 2,-1.4 if live else 2)
  bg=paint(bg,[22,18,14],m*(.94+.07*noise(480,900)))
 return np.clip(bg,0,255).astype('uint8')
def render():
 src=c.VideoCapture(V);src.set(1,2870)
 raw=[]
 for j in range(218):
  ok,f=src.read();assert ok
  if j<48 or j>=170:raw.append(f)
 enc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-ss',str(2870/24),'-i',V,'-filter_complex','[1:a]atrim=end_sample=436000,asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st=8.99:d=0.09,aloop=loop=2:size=436000[a]','-map','0:v','-map','[a]','-c:v','libx264','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','Placas-ABC.mp4'],stdin=sp.PIPE)
 for i in range(3):
  for f in raw[:48]:enc.stdin.write(f)
  for live in [False,True]:
   art=card(i,live)[:,:,::-1].copy()
   grain=[np.repeat(rng.normal(0,2.8,(H,W,1)).astype('int16'),3,axis=2) for _ in range(5)]
   for j in range(20 if live else 102):
    t=j/101
    zoom=1 if live or i==2 else 1+t*(.043 if i==0 else .061)
    m=c.getRotationMatrix2D((960,540),0,zoom)
    fr=c.warpAffine(art,m,(W,H),flags=c.INTER_LINEAR)
    if i==1 and not live:fr=c.convertScaleAbs(fr,alpha=min(1,.4+.075*j))
    fr=c.add(fr,grain[j%5],dtype=c.CV_8U)
    enc.stdin.write(fr)
  for f in raw[48:]:enc.stdin.write(f)
 enc.stdin.close();assert enc.wait()==0
if __name__=='__main__':render()

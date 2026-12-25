import cv2 as cv,numpy as np, subprocess as sp,os
from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
cv.setNumThreads(3)
src=Path.home()/'Documents/BlenderProjects/intros/mashup/media/borrador20/toma17-haz-kling-veo-v03.mp4'
v='../mashup-candidato-3/idiomas/MASHUP-CANDIDATO-3-EN-v02.mp4'
F=Path('/System/Library/Fonts/Supplemental')
rng=np.random.default_rng(73)
cream=(249,223,173);white=(255,245,220);red=(240,66,42);black=(16,16,14)
def title(i):
 im=Image.new('RGBA',(1920,1080))
 def text(x,y,t,size,font='Futura.ttc',idx=4,col=cream,angle=0,slant=0,rough=0,center=False,track=0):
  ft=ImageFont.truetype(str(F/font),size,index=idx)
  b=Image.new('L',(2400,420));d=ImageDraw.Draw(b)
  if track:
   z=40
   for ch in t:
    d.text((z,36),ch,font=ft,fill=255);z+=ft.getlength(ch)+track
  else:d.text((40,36),t,font=ft,fill=255)
  b=b.crop(b.getbbox())
  if slant:b=b.transform((b.width+int(b.height*slant)+3,b.height),Image.Transform.AFFINE,(1,slant,-b.height*slant,0,1,0),Image.Resampling.BICUBIC)
  b=b.rotate(angle,expand=True,resample=Image.Resampling.BICUBIC)
  if rough:
   a=np.asarray(b);h,w=a.shape
   r=cv.resize(rng.standard_normal((h//2,w//2)),(w,h))
   b=Image.fromarray(np.uint8(a*(1-np.clip((r-1.03)*rough,0,1))))
  l=Image.new('RGBA',b.size,col);l.putalpha(b)
  im.alpha_composite(l,(x-b.width//2 if center else x,y-b.height//2))
 def strip(x,y,w,h,slope,color,brush=False):
  d=ImageDraw.Draw(im)
  for j in range(h):
   a=int(rng.normal(0,21 if brush else 3)+(.24 if brush else .07)*(h-j))
   b=int(rng.normal(0,29 if brush else 3))
   d.line([(x+a,y+j-slope*a),(x+w+b,y+j-slope*(w+b))],fill=color,width=3)
 if i==0:
  text(116,820,'CRISTIAN, A FORMER ROCKER,',68,angle=3,slant=.15,rough=.84)
  text(116,910,'GETS A SECOND CHANCE.',83,angle=3,slant=.15,rough=.84)
 elif i==1:
  strip(105,362,520,109,.095,(146,26,18),True)
  text(120,370,'Cristian,',200,'SignPainter.ttc',1,white,5,rough=.24)
  text(129,513,'a former rocker,',62,'Futura.ttc',0,white)
  text(129,584,'gets a second chance.',62,'Futura.ttc',0,white)
 elif i==2:
  text(108,829,'Cristian, a former rocker,',58,'Courier New Bold.ttf',0,white,rough=.3)
  d=ImageDraw.Draw(im)
  d.rounded_rectangle((106,875,938,973),5,outline=(213,65,45),width=5)
  text(130,924,'GETS A SECOND CHANCE.',54,'Rockwell.ttc',2,(250,79,53),rough=1)
 elif i==3:
  strip(135,346,803,89,.04,(233,222,197))
  text(160,374,'CRISTIAN, A FORMER ROCKER,',61,'Futura.ttc',4,black,2.3,rough=.6)
  strip(165,433,738,105,.04,(15,14,12))
  text(182,469,'GETS A SECOND CHANCE.',70,'Futura.ttc',4,white,2.3,rough=.86)
 else:
  text(960,891,'Cristian, a former rocker,',68,'Baskerville.ttc',0,white,center=True)
  text(960,980,'gets a second chance.',92,'Baskerville.ttc',5,cream,center=True)
 a=np.array(im);alpha=a[:,:,3]
 x,y,w,h=cv.boundingRect(alpha)
 assert x>65 and x+w<1855
 mask=cv.GaussianBlur(alpha,(0,0),12)
 shade=np.zeros((1080,1920),np.float32)
 if i in [1,3]:cv.ellipse(shade,(312,477),(700,235),0,0,360,.61,-1)
 else:cv.rectangle(shade,(0,746),(1919 if i==4 else 940,1079),.85,-1)
 shade=cv.resize(cv.GaussianBlur(cv.resize(shade,(192,108)),(0,0),11),(1920,1080))
 if i in [0,2,4]:shade=np.maximum(shade,np.linspace(0,.79,1080,dtype='f')[:,None]**5)
 opacity=1-(1-shade)*(1-np.minimum(.9,mask/175))
 return a[:,:,:3][:,:,::-1].copy(),alpha,opacity
def run():
 cap=cv.VideoCapture(str(src));cap.set(1,192)
 frames=[cap.read()[1] for j in range(102)]
 p=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr24','-r','24','-i','-','-ss',str(1046/24),'-i',v,'-filter_complex','[1:a]atrim=end_sample=204000,asetpts=PTS-STARTPTS,afade=t=in:d=0.055,afade=t=out:st=4.16:d=.09,aloop=loop=4:size=204000[s]'.replace('d=.09','d=0.09'),'-map','0:v','-map','[s]','-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart','Cristian-5-estilos.mp4'],stdin=sp.PIPE)
 for i in range(5):
  col,alpha,shade=title(i)
  print(i,cv.boundingRect(alpha),flush=True)
  for n,f in enumerate(frames):
   a=alpha
   if i==1 and n<8:
    a=a.copy();a[:480,108+int((n+1)*75):]=0
   if i==2 and n<8:
    a=a.copy();a[870:]=0
   if i==3 and n<5:
    a=a.copy();a[np.arange(1080)[:,None]>431-.04*(np.arange(1920)[None,:]-135)]=0
   if i==4 and n<10:a=cv.convertScaleAbs(a,alpha=.25+.075*n)
   if n<=10: 
    mul=cv.cvtColor(np.uint8((1-shade)*(255-a)),cv.COLOR_GRAY2BGR)
    add=cv.multiply(col,cv.cvtColor(a,cv.COLOR_GRAY2BGR),scale=1/255)
   out=cv.add(cv.multiply(f,mul,scale=1/255),add)
   p.stdin.write(out)
 p.stdin.close();assert p.wait()==0
if __name__=='__main__':run()

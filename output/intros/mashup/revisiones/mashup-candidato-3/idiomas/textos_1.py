import cv2 as cv,numpy as np, subprocess as sp,os
from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
cv.setNumThreads(3)
src=Path.home()/'Documents/BlenderProjects/intros/mashup/media/borrador20/toma17-haz-kling-veo-v03.mp4'
morgue=src
import tempfile
F=Path('/System/Library/Fonts/Supplemental')
rng=np.random.default_rng(73)
cream=(249,223,173);white=(255,245,220);red=(240,66,42);black=(16,16,14)
def title(lines):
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
 for (line,sz),y in zip(lines,[820,910]):
  while ImageFont.truetype(str(F/'Futura.ttc'),sz,index=4).getlength(line)>894:sz-=1
  text(116,y,line,sz,angle=3,slant=.15,rough=.84)
 i=0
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
def run(*args):
 sp.run(['ffmpeg','-v','error','-n',*args],check=True)
def packets(path,stream):
 return sp.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,data_hash','-of','csv=p=0',path]).splitlines()

lines={
 'EN':[[('CRISTIAN, A FORMER ROCKER,',68),('GETS A SECOND CHANCE.',83)],[('HACK KELIN DUMA’S',68),('SPEAKERS.',83)],[('PLAY TRACKS BY REAL',68),('UNDERGROUND ROCK BANDS.',83)],[('FIRST, HE OWES AN OLD FRIEND',68),('AN APOLOGY.',83)]],
 'ES':[[('CRISTIAN, UN EXROCKERO,',68),('TIENE OTRA OPORTUNIDAD.',83)],[('HACKEÁ LOS PARLANTES',68),('KELINDUMIZADOS.',83)],[('HACÉ SONAR A BANDAS',68),('DE ROCK REALES DEL UNDER.',83)],[('PRIMERO, LE DEBE UNA DISCULPA',68),('A UN VIEJO AMIGO.',83)]]}
def shot(k,path,start):
 with_ui=cv.VideoCapture(str(T/f's{k}.mp4')
 )
 clean=cv.VideoCapture(str(path));clean.set(1,start)
 enc=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','24000',T/f'a{k}.mp4'],stdin=sp.PIPE)
 for n in range(cuts[k],cuts[k+1]):
  if n in (1046,1252,1331,1954):
   col,alpha,shade=title(lines[lang][(1046,1252,1331,1954).index(n)])
   mul=cv.cvtColor(np.uint8((1-shade)*(255-alpha)),cv.COLOR_GRAY2BGR)
   add=cv.multiply(col,cv.cvtColor(alpha,cv.COLOR_GRAY2BGR),scale=1/255)
  ok,f=clean.read();assert ok
  ok,g=with_ui.read();assert ok
  if k!=1:
   assert cv.absdiff(g[480:720],f[480:720]).mean()<10
   f[:440]=g[:440]
  enc.stdin.write(cv.add(cv.multiply(f,mul,scale=1/255),add))
 enc.stdin.close();assert enc.wait()==0
if __name__=='__main__':
 for lang,old,new in [('EN','-v02','-v03'),('ES','-v04','-v05')]:
  src='MASHUP-CANDIDATO-3-'+lang+old+'.mp4';out='MASHUP-CANDIDATO-3-'+lang+new+'.mp4'
  with tempfile.TemporaryDirectory() as temp:
   T=Path(temp)
   cuts=[0,1046,1148,1252,1474,1954,2050,3424]
   run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',','.join(map(str,cuts[1:-1])),'-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',T/'s%d.mp4')
   rng=np.random.default_rng(73)
   shot(1,morgue,192)
   shot(3,'../../trailer-maqueta-v03/capturas/ray-v03.mp4',0)
   shot(5,Path.home()/'UnityProjects/ARG2026/Assets/ARG2026/Cinematicas/cin_llegada_estacion.mp4',30)
   (T/'list').write_text(''.join("file %s%d.mp4\nduration %.9f\n"%('a' if j%2 else 's',j,(b-a)/24) for j,(a,b) in enumerate(zip(cuts,cuts[1:]))))
   run('-f','concat','-safe','0','-i',T/'list','-i',src,'-map','0:v','-map','1:a','-c','copy','-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000','-video_track_timescale','24000','-metadata','title=MASHUP - CANDIDATO 3 · '+lang+' · Estilo 1','-metadata:s:a:0','language=eng','-movflags','+faststart',out)
   assert packets(src,'a')==packets(out,'a')
   a,b=[sorted(packets(x,'v'),key=lambda s:int(s.split(b',')[0])) for x in (src,out)]
   assert len(a)==len(b)==3424
   assert all(int(row.split(b',')[0])==i*1000 for i,row in enumerate(b))
   for j in [0,2,4,6]:assert a[cuts[j]:cuts[j+1]]==b[cuts[j]:cuts[j+1]]
   print('OK',out,flush=True)

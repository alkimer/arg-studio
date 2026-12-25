from pathlib import Path
import os,cv2 as c, numpy as np,subprocess as sp
from PIL import Image,ImageFont,ImageDraw
os.chdir(Path(__file__).resolve().parent)
import tempfile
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
def card(t,live):
 field=noise(9,16)*.52+noise(36,64)*.21+noise(130,210)*.17+noise(540,960)*.1
 fall=np.exp(-1.55*(X*X+Y*Y))
 size=211 if live else 132
 while True:
  ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/Futura.ttc',size,index=4)
  if sum(ft.getlength(x)+2 for x in t)<1470:break
  size-=1
 print(t,size,flush=True)
 if size:
  bg=np.array([6,9,10],dtype='f')+np.array([10,20,18],dtype='f')*fall[:,:,None]*np.clip(1+field*.39,0,2)[:,:,None]
  m=lettering(t,'Futura',4,size,2,3.7,.15)
  ink=1-np.clip((noise(385,690)+field*.8+noise(H,W)*.42-1.88)*.95,0,1)
  m=c.remap(m,(X+1)*959.5+noise(230,440)*.87,(Y+1)*539.5+noise(230,440)*.93,c.INTER_LINEAR)
  bg=paint(bg,[255,111,54] if live else [245,216,167],m*ink*(.945+.047*field))
 return np.clip(bg,0,255).astype('uint8')[:,:,::-1].copy()
def run(*args):
 sp.run(['ffmpeg','-v','error','-n',*args],check=True)
def draw(path,parts):
 enc=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-video_track_timescale','24000',path],stdin=sp.PIPE)
 for t,d in parts:
  live=d==20
  art=card(t,live)
  grain=[np.repeat(rng.normal(0,2.8,(H,W,1)).astype('int16'),3,axis=2) for _ in range(5)]
  for j in range(d):
   z=1 if live else 1+.043*j/(d-1)
   fr=c.warpAffine(art,c.getRotationMatrix2D((960,540),0,z),(W,H))
   enc.stdin.write(c.add(fr,grain[j%5],dtype=c.CV_8U))
 enc.stdin.close();assert enc.wait()==0
def packets(path,stream):
 return sp.check_output(['ffprobe','-v','error','-select_streams',stream,'-show_packets','-show_data_hash','sha256','-show_entries','packet=pts,data_hash','-of','csv=p=0',path]).splitlines()
for lang,old,new,words in [('ES','-v03','-v04',['APUNTÁ. HACÉ CLIC. ROCKEÁ.','VOLVÉ A REUNIR A LA BANDA','GRABEN UNA CANCIÓN.','EN VIVO.']),('EN','','-v02',['POINT. CLICK. ROCK.','GET THE BAND BACK TOGETHER','RECORD ONE SONG.','LIVE.'])]:
 src='MASHUP-CANDIDATO-3-'+lang+old+'.mp4';out='MASHUP-CANDIDATO-3-'+lang+new+'.mp4'
 with tempfile.TemporaryDirectory() as temp:
  T=Path(temp)
  cuts=[0,1474,1516,2210,2276,2918,3040,3424]
  run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',','.join(map(str,cuts[1:-1])),'-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',T/'s%d.mp4')
  rng=np.random.default_rng(274)
  draw(T/'a5.mp4',[(words[2],102),(words[3],20)])
  draw(T/'a1.mp4',[(words[0],42)])
  draw(T/'a3.mp4',[(words[1],66)])
  (T/'list').write_text(''.join("file %s%d.mp4\nduration %.9f\n"%('a' if j%2 else 's',j,(b-a)/24) for j,(a,b) in enumerate(zip(cuts,cuts[1:]))))
  run('-f','concat','-safe','0','-i',T/'list','-i',src,'-map','0:v','-map','1:a','-c','copy','-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000','-video_track_timescale','24000','-metadata','title=MASHUP - CANDIDATO 3 · '+lang+' · A','-metadata:s:a:0','language=eng','-movflags','+faststart',out)
  assert packets(src,'a')==packets(out,'a')
  a,b=[sorted(packets(x,'v'),key=lambda s:int(s.split(b',')[0])) for x in (src,out)]
  assert len(a)==len(b)==3424
  assert all(int(row.split(b',')[0])==i*1000 for i,row in enumerate(b))
  for j in [0,2,4,6]:assert a[cuts[j]:cuts[j+1]]==b[cuts[j]:cuts[j+1]]
  print('OK',out,flush=True)

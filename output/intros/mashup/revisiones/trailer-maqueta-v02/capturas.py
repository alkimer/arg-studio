from pathlib import Path
import cv2,numpy as np, subprocess as sp,shutil
D=Path(__file__).resolve().parent/'capturas';src=Path('/tmp/arg24takes')
# Coordenadas en 1920x1080, origen arriba a la izquierda
def shot(s,a,b,rect=None,motion=[],clicks=[]):
 p=src/s
 log=(p/'log.txt').read_text().splitlines()[a:b]
 assert len(log)==b-a and all(int(t.split()[1])==int(log[0].split()[1])+i for i,t in enumerate(log))
 if s in ('jim3','church2','dial2','call4'):
  w=[int(t.split()[4].split('_')[-1]) for t in log]
  assert all((y-x)%132==1 for x,y in zip(w,w[1:])),s
 (D/(s+'.txt')).write_text('\n'.join(log))
 print(s,len(log),flush=True)
 x,y,w,h=rect or (0,0,1920,1080)
 ff=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r','24','-i','-','-vf','scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1','-pix_fmt','yuv420p','-c:v','libx264','-preset','veryfast','-crf','14',str(D/(s+'.mp4'))],stdin=sp.PIPE)
 for i in range(a,b):
  f=cv2.imread(str(p/f'{i:04}.jpg'))
  if motion and i<=motion[-1][0]:
   t,xx,yy=zip(*motion);pos=tuple(int(np.interp(i,t,z)) for z in (xx,yy))
   r=7 if any(j<=i<j+3 for j in clicks) else 10
   cv2.circle(f,pos,r+3,(20,14,10),-1,cv2.LINE_AA);cv2.circle(f,pos,r,(239,251,255),-1,cv2.LINE_AA)
   for j in clicks:
    if 0<=i-j<6:cv2.circle(f,pos,16+(i-j)*2,(47,160,255),2,cv2.LINE_AA)
  ff.stdin.write(f[y:y+h,x:x+w].tobytes())
 ff.stdin.close();assert ff.wait()==0
shot('hack',20,128,(280,218,1360,765),[(20,1082,449),(39,760,648),(47,760,648),(63,820,412),(72,820,412),(98,1486,742),(107,1486,742)],[42,66,102])
shot('ray',2,198,(96,132,1536,864),[(2,725,514),(22,432,378),(32,432,378)],[26])
shot('wheel',10,92,(848,126,1072,603),[(10,1573,547),(33,1840,439),(43,1840,439),(57,1870,476),(85,1870,476)],[35,82])
shot('map',3,210)
shot('house',9,70)
shot('jim3',11,300,None,[(55,565,774),(77,260,642),(103,260,642)],[100])
shot('dial2',4,80,(80,45,1760,990),[(4,871,607),(17,740,671),(25,740,671),(39,750,785),(48,750,785),(63,893,574),(72,893,574)],[20,42,65])
shot('call4',7,87)
shot('church2',1,59)
shot('organ',3,94,None,[(3,1228,387),(15,1390,322),(23,1390,322),(48,886,855),(60,886,855),(74,1105,741),(89,1105,741)],[16,51,75])

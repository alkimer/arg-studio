import cv2, numpy as np, subprocess as sp,json
from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'La-Babosa-Trailer-Mashup-v02.mp4'
v=cv2.VideoCapture(str(p))
assert abs(v.get(5)-24)<0.001 and v.get(7)==3063 and v.get(3)==1920 and v.get(4)==1080
for name,start,offset,n in [('jim3',1912,0,280),('call4',2263,2,72),('church2',2335,0,56)]:
 log=(D/'capturas'/(name+'.txt')).read_text().splitlines()[offset:offset+n]
 w=[int(l.split()[4].split('_')[-1]) for l in log]
 assert all((y-x)%132==1 for x,y in zip(w,w[1:]))
 c=cv2.VideoCapture(str(D/'capturas'/(name+'.mp4')));c.set(1,offset);v.set(1,start)
 errs=[]
 for i in range(n):
  a=v.read()[1][905:1080,1750:];b=c.read()[1][905:1080,1750:];errs.append(cv2.absdiff(a,b).mean())
 print(name,len(w),'sprites seguidos. Diferencia media máxima del HUD sobre 255',round(max(errs),2))
 assert max(errs)<5
s=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=duration,codec_name,nb_frames','-of','json',p]))['streams']
print(s);assert abs(float(s[0]['duration'])-float(s[1]['duration']))<.02

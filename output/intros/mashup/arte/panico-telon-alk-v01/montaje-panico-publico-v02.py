from pathlib import Path
import os, cv2 as c, numpy as np, subprocess
os.chdir(Path(__file__).resolve().parent)
src=c.VideoCapture('panico-horno-prendido-kling-v02.mp4')
imgs=[src.read()[1] for _ in range(20)]
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i','panico-telon-publico-v01.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','panico-telon-publico-v02.mp4'],stdin=subprocess.PIPE)
from scipy.interpolate import PchipInterpolator
from math import sin
curve=PchipInterpolator([0,19,26,37,43,53,58,67,75,90,107,119],[0,7,10,17,19,19,17.7,11,9,5,2,3])
y,x=np.mgrid[:1080,:1916].astype('float32')
flow=c.DISOpticalFlow_create(c.DISOPTICAL_FLOW_PRESET_FAST)
gray=[c.resize(c.cvtColor(i,c.COLOR_BGR2GRAY), (958,540)) for i in imgs]
cache={}
def field(i,j):
 if (i,j) not in cache:cache[i,j]=flow.calc(gray[i],gray[j],None)
 return c.resize(cache[i,j],(1916,1080))*2
def mix(i,j,t):
 f=field(i,j)
 return c.remap(imgs[i],x-t*f[:,:,0],y-t*f[:,:,1],c.INTER_LINEAR,borderMode=c.BORDER_REFLECT)
w=np.exp(-((x-1130)/148)**2-((y-480)/142)**2)
for n in range(120):
 v=float(curve(n))
 i=min(int(v),18);t=v-i
 a=imgs[i] if t<.015 else imgs[i+1] if t>.985 else c.addWeighted(mix(i,i+1,t),1-t,mix(i+1,i,1-t),t,0)
 if i>=17:
  # keep the curtain hem closed and the floor dim
  a=a.copy()
  a[774:852,1190:1290]=imgs[16][774:852,1190:1290]
 breath=sin(n*.18)*3.0+sin(n*.73)*.6
 a=c.remap(a,x+w*(1.7*sin(n*.21)),y+w*breath,c.INTER_LINEAR,borderMode=c.BORDER_REFLECT)
 z=1.003+.105*(.5-.5*np.cos(n/119*np.pi))
 m=c.getRotationMatrix2D((1120,460),0,z)
 proc.stdin.write(c.warpAffine(a,m,(1920,1080),borderMode=c.BORDER_REFLECT).tobytes())
proc.stdin.close()
assert proc.wait()==0

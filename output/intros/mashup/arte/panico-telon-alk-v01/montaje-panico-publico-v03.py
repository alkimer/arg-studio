from pathlib import Path
import os, cv2 as c, numpy as np, subprocess
os.chdir(Path(__file__).resolve().parent)
src=c.VideoCapture('panico-horno-prendido-kling-v02.mp4')
imgs=[src.read()[1] for _ in range(11)]
proc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i','panico-telon-publico-v01.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','-af','atrim=end=4,lowpass=f=1750,afade=t=out:st=3.85:d=0.15','-c:a','aac','-b:a','192k','-t','4','-movflags','+faststart','panico-telon-publico-v03.mp4'],stdin=subprocess.PIPE)
from scipy.interpolate import PchipInterpolator
from math import sin
curve=PchipInterpolator([0,17,29,37,51,68,77,95],[0,4,5,10,7,3,4,8])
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
for n in range(96):
 v=float(curve(n))
 i=min(int(v),9);t=v-i
 a=imgs[i] if t<.015 else imgs[i+1] if t>.985 else c.addWeighted(mix(i,i+1,t),1-t,mix(i+1,i,1-t),t,0)
 breath=sin(n*.157)*3.6+sin(n*.63)*.48+2.6*np.exp(-((n-36)/4)**2)
 a=c.remap(a,x+w*(2.3*sin(n*.129)+.45*sin(n*1.1)),y+w*breath,c.INTER_LINEAR,borderMode=c.BORDER_REFLECT)
 z=1.003+.105*(.5-.5*np.cos(n/95*np.pi))
 m=c.getRotationMatrix2D((1120,460),0,z)
 proc.stdin.write(c.warpAffine(a,m,(1920,1080),borderMode=c.BORDER_REFLECT).tobytes())
proc.stdin.close()
assert proc.wait()==0

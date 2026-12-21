"""B10 y B12 con el Wipi nuevo (OmniHuman). Local, sin costo. Desde la raiz:
/opt/anaconda3/bin/python3 output/intros/mashup/scripts/wipi_planos_v02.py [prueba.png]
B10: general con Cristian (0-104, Wipi nuevo puesto en su lugar del living) y Wipi de cerca (104-216). B12: confesion (0-72) y Cristian, igual que antes (72-144)."""
import sys,os,json,subprocess as sp
from pathlib import Path
import cv2,numpy as np
RA=Path.cwd();R=RA/'output/intros/mashup/revisiones';sys.path.insert(0,str(RA/'output/intros/mashup/scripts'))
from wipi_base_v02 import b,X0,Y0,W0
os.chdir(RA);BP=Path.home()/'Documents/BlenderProjects';C6=BP/'intros/doce_oyentes/media/corte06';OUT=BP/'intros/mashup/media/wipi'
W,H,CUT=1920,1080,104;POR={p['id']:p for p in json.loads((C6/'planos06.json').read_text())}
def leer(f):
 c=cv2.VideoCapture(str(f));r=[]
 while True:
  k,i=c.read()
  if not k:return r
  r.append(i if i.shape[0]==H else cv2.resize(i,(W,H),interpolation=cv2.INTER_AREA))
largo=leer(R/'wipi-v02/wipi-omnihuman-v02.mp4');conf=leer(R/'wipi-v01/wipi-omnihuman-v01.mp4')
g=lambda v,n,off=0:v[min(len(v)-1,round((n/24+off)*25))]   # de 25 a 24 cuadros por segundo
vin=(1-.25*(((b.X-960)/(1920*.72))**2+((b.Y-540)/(1080*.8))**2))[...,None]
plato=cv2.imread(str(R/'wipi-v02/fondo-vacio-v02.png')).astype(np.float32)
def apagar_radio():   # la toma prende sola la radio desde el cuadro 41: vuelve el dial apagado y se conserva el humo que pasa por delante
 y0,y1,x0,x1=40,150,1215,1455;q=plato[y0:y1,x0:x1];v=np.stack([i[y0:y1,x0:x1] for i in largo[44:]]).astype(np.float32)
 m=((v[...,2]-q[...,2]>35)).mean(0)>.5;m=cv2.GaussianBlur(cv2.dilate(m.astype(np.uint8),np.ones((11,11),np.uint8)).astype(np.float32),(0,0),3)[...,None]
 az=np.percentile(v[...,0],20,axis=0);humo=np.float32([72,92,108])
 for n in range(39,len(largo)):
  r=largo[n][y0:y1,x0:x1].astype(np.float32);a=cv2.GaussianBlur(np.clip((r[...,0]-az-10)/(72-az).clip(25),0,1),(0,0),1)[...,None]
  largo[n]=largo[n].copy();largo[n][y0:y1,x0:x1]=np.clip(r*(1-m)+(q*(1-a)+humo*a)*m,0,255)
apagar_radio()
def zona():   # todo lo que Wipi y el humo tocan durante el plano general, con borde suave
 u=np.zeros((H,W),np.uint8)
 for n in range(0,CUT,4):
  d=cv2.GaussianBlur(abs(g(largo,n).astype(np.float32)-plato).max(2),(0,0),3);m=cv2.morphologyEx((d>16).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
  q,l,s,_=cv2.connectedComponentsWithStats(m);u|=np.isin(l,[i for i in range(1,q) if s[i,4]>2500 and s[i,0]+s[i,2]>700 and s[i,0]<1420]).astype(np.uint8)
 return cv2.GaussianBlur(cv2.dilate(u,np.ones((45,45),np.uint8)).astype(np.float32),(0,0),11)
Z=zona()
def b10(n):
 fl=1+.025*np.sin(n*.9)+.02*np.sin(n*2.3+1);f=g(largo,n).astype(np.float32)
 if n<CUT:
  z=1-.045*n/CUT;w=1130*z;x=542+(1130-w)*.72;y=250+(636-w*9/16)*.75;d,k=b.fondo(x,y,w,1.2);s=k*W0/W
  M=np.float32([[s,0,(X0-x)*k],[0,s,(Y0-y)*k]]);P=cv2.warpAffine(f/vin,M,(W,H),flags=cv2.INTER_AREA);A=cv2.warpAffine(Z,M,(W,H))[...,None];d=d*(1-A)+P*A
  c,ca=b.cristian(n);b.put.ax,b.put.ay,b.put.foot=176,1155,150;b.put(d,c,ca,1144,590*k,(1425-x)*k,(866-y)*k,b.CT)
  v=1-.30*(((b.X-W/2)/(W*.72))**2+((b.Y-H/2)/(H*.8))**2);d=d*v[...,None]
 else:   # de cerca, con las piernas de Cristian donde estaban en el general
  d=f/vin;k=W/W0;c,ca=b.cristian(200);b.put.ax,b.put.ay,b.put.foot=176,1155,150;b.put(d,c,ca,1144,590*k,(1425-X0)*k,(866-Y0)*k,b.CT,blur=1.2);d=d*vin
 return np.clip(d*fl,0,255).astype(np.uint8)
viejo=None
def b12(n):
 global viejo
 if n<72:return g(conf,n,.025)
 if viejo is None:
  p=POR['B12'];c=cv2.VideoCapture(str(C6/p['archivo']));c.set(1,p['src']);viejo=[c.read()[1] for _ in range(144)]
 return viejo[n]
if __name__=='__main__':
 if len(sys.argv)>1:
  o=[b10(n) for n in (0,30,70,103,104,130,170,215)]+[b12(n) for n in (0,40,71,72)];o=[cv2.resize(i,(640,360),interpolation=cv2.INTER_AREA) for i in o]
  cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+4]) for i in (0,4,8)]));sys.exit()
 OUT.mkdir(parents=True,exist_ok=True)
 for nm,f,N in (('B10-wipi-v02.mp4',b10,216),('B12-wipi-v02.mp4',b12,144)):
  w=OUT/nm;assert not w.exists(),w
  q=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(w)],stdin=sp.PIPE)
  for n in range(N):q.stdin.write(f(n).tobytes())
  q.stdin.close();assert q.wait()==0;print(nm,N)

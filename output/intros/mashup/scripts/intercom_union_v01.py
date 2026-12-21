"""Une las mitades animadas del intercomunicador sobre el cuadro aprobado v08. Local, sin costo.
Uso: /opt/anaconda3/bin/python3 scripts/intercom_union_v01.py <salida.mp4> <sonido.wav>
Cada video se alinea cuadro por cuadro con el original (OmniHuman recorta y acerca un poco), la pared sale del
original y el encuadre final recorta solo abajo, donde el video de Cristian no llega. 1920x1080, 24 fps, 240 cuadros."""
import subprocess as sp,sys
from pathlib import Path
import cv2,numpy as np
R=Path(__file__).resolve().parents[1]/'arte/intercom-v02';A=R/'anim';N,FPS=240,24
OUT,SON=sys.argv[1:3];assert not Path(OUT).exists(),'ya existe '+OUT
base=cv2.imread(str(R/'duo-seedream-5-pro-v08.jpg'))[3:1533].astype(np.float32);H,W=base.shape[:2]
X0,X1,Y1=85,2634,1434     # encuadre final 16:9, arriba queda igual
G=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
def leer(f):
 c=cv2.VideoCapture(str(f));fr=[]
 while True:
  ok,x=c.read()
  if not ok:return fr
  fr.append(x)
def alinear(fr,x0,zonas,quieta):
 """matriz de cada cuadro al cuadro grande, con puntos del fondo solamente"""
 s=cv2.SIFT_create(6000);g=G(base.astype(np.uint8));m=np.zeros_like(g)
 for a,b,c,d in zonas:m[b:d,a:c]=255
 k0,d0=s.detectAndCompute(g,m);P=[]
 for i in range(0,len(fr),12 if quieta else 1):
  k,d=s.detectAndCompute(G(fr[i]),None);q=[a for a,b in cv2.BFMatcher().knnMatch(d,d0,k=2) if a.distance<.7*b.distance]
  M,_=cv2.estimateAffinePartial2D(np.float32([k[x.queryIdx].pt for x in q]),np.float32([k0[x.trainIdx].pt for x in q]),ransacReprojThreshold=3)
  P.append([M[0,0],M[1,0],M[0,2],M[1,2]])
 P=np.array(P)
 if quieta:P=np.repeat(np.median(P,0)[None],len(fr),0)
 else:
  q=np.pad(P,((6,6),(0,0)),'edge');P=np.stack([np.median(q[i:i+13],0) for i in range(len(P))])
  q=np.pad(P,((4,4),(0,0)),'edge');P=np.stack([q[i:i+9].mean(0) for i in range(len(P))])
 print('escala',P[0,0].round(4),'->',P[-1,0].round(4));return [np.float32([[a,-b,c],[b,a,d]]) for a,b,c,d in P]
def lado(f,x0,zonas,quieta,r0,r1,sube):
 fr=leer(A/f);Ms=alinear(fr,x0,zonas,quieta);h,w=fr[0].shape[:2]
 e=np.zeros((h,w),np.float32);e[2:-2,2:-2]=1
 q=np.clip((np.arange(W)-r0)/(r1-r0),0,1).astype(np.float32);q=(q if sube else 1-q)[None,:]
 def cuadro(i):
  j=min(len(fr)-1,round(i*25/FPS));M=Ms[j]
  v=cv2.warpAffine(fr[j],M,(W,H),flags=cv2.INTER_AREA if M[0,0]<.7 else cv2.INTER_CUBIC).astype(np.float32)
  d=cv2.warpAffine(e,M,(W,H));d=cv2.copyMakeBorder((d>.99).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT)
  d=np.clip((cv2.distanceTransform(d,cv2.DIST_L2,5)[1:-1,1:-1]-1)/40,0,1);d[Y1-60:Y1]=np.maximum(d[Y1-60:Y1],d[Y1-61]) # abajo no se funde
  return v,(d*q)[...,None]
 return cuadro
if __name__=='__main__':
 L=[lado('cristian-omnihuman-v01.mp4',0,[(0,0,330,1530),(330,0,1250,150),(1060,330,1180,900),(1240,0,1416,1530)],False,1342,1384,False),
    lado('chofer-omnihuman-v01.mp4',1502,[(1540,0,1800,700),(1800,0,2720,330),(2460,330,2720,1530)],True,1542,1574,True)]
 e=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r',str(FPS),'-i','-','-i',SON,'-filter_complex','[0:v]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]',
  '-map','[v]','-map','1:a','-c:v','libx264','-crf','12','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-t','10',OUT],stdin=sp.PIPE)
 for i in range(N):
  f=base.copy()
  for c in L:v,k=c(i);f=f*(1-k)+v*k
  e.stdin.write(cv2.resize(np.clip(f[:Y1,X0:X1],0,255).astype(np.uint8),(1920,1080),interpolation=cv2.INTER_AREA).tobytes())
 e.stdin.close();assert e.wait()==0;print('listo',OUT)

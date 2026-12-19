"""Cuadro de revision de B2 v02: dibujo + canal 4 de B3 v01 + placa del Evento. Local, sin costo."""
from pathlib import Path
import os,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(Path(__file__).resolve().parents[1])
D=Path('arte/B2/v02');W,H=1920,1080
a=cv2.resize(cv2.imread(str(D/'04B-B2-Cristian-cafe-v02.png')),(W,H),interpolation=cv2.INTER_AREA)
# Pantalla lisa: la mancha celeste mas grande de la mitad izquierda.
m=((a[...,0]>215)&(a[...,1]>185)).astype(np.uint8);m[:,W//2:]=0
c=max(cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)
q=cv2.approxPolyDP(cv2.convexHull(c),18,True).reshape(-1,2);assert len(q)==4,q
s,d=q.sum(1),q[:,0]-q[:,1];quad=np.float32([q[s.argmin()],q[d.argmax()],q[s.argmax()],q[d.argmin()]]);print('esquinas',quad.tolist())
cap=cv2.VideoCapture('revisiones/04B-B3-v01/04B-B3-Canales-Piano-v01.mp4');cap.set(1,10);k=cap.read()[1][34:1046,42:1878]
h,w=k.shape[:2];P=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),quad)
tv=cv2.warpPerspective(cv2.GaussianBlur(k,(0,0),1.6),P,(W,H),flags=cv2.INTER_AREA).astype(np.float32)
al=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(al,quad.astype(np.int32),255,cv2.LINE_AA)
al=cv2.GaussianBlur(cv2.dilate(al,np.ones((3,3))),(0,0),1)[...,None]/255.
tv=cv2.warpPerspective(cv2.GaussianBlur(k,(0,0),1.6),P,(W,H),borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
f=a*(1-al)+(tv*.92+10)*al
f=f+.07*cv2.GaussianBlur((tv*al).astype(np.float32),(0,0),30)
im=Image.fromarray(np.clip(f,0,255).astype(np.uint8)[...,::-1]);im.save(D/'04B-B2-Cuadro-con-Kelin-v02.png')
d=ImageDraw.Draw(im);F=lambda n:ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf',n)
for y,t,z,col in [(742,'SIX MONTHS AGO,',62,(255,240,212)),(804,'THE EVENT',136,(255,143,32)),(922,'MADE THE WORLD FORGET REAL MUSIC.',72,(255,240,212))]:d.text((112,y),t,font=F(z),fill=col,anchor='lt')
im.save(D/'04B-B2-Cuadro-con-placa-v02.png')

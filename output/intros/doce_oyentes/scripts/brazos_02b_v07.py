"""Público en capas. Volúmenes con articulación de hombro y codo y proyección en perspectiva."""
from pathlib import Path
import cv2 as cv, numpy as np,sys
from scipy.spatial.transform import Rotation
from numba import njit
from math import pi, sin,cos
rev=Path(__file__).resolve().parents[1]/'revisiones'/'02B-Pub-v07'
folder=Path(sys.argv[1])
folder.mkdir(exist_ok=True,parents=True)
sheet=cv.imread(str(rev/'Brazos-v07.png'),-1)
H,W=1080,1920
def mask(poly):
    m=np.zeros((H,W),np.uint8)
    cv.fillPoly(m,[(np.array(poly)*1.5).astype('int32')],255)
    return cv.GaussianBlur(m,(0,0),3)/255.
# Las cabezas de la fila de adelante tapan la base de los brazos.
actors=[
 (2,468,548,204,-11,1.36,1.2, .78,[(327,571),(364,491),(412,462),(454,472),(474,526),(503,511),(518,538),(524,600),(382,653)]),
 (1,190,498,194,-7,1.74,4.7,.81,[(0,390),(135,370),(175,421),(209,451),(257,441),(344,500),(222,651),(0,650)]),
 (0,878,548,226,13,1.15,3.8,.84,[(740,560),(810,468),(859,474),(890,507),(974,562),(1011,668),(794,687)]),
 (3,331,682,281,-18,1.03,3.1,.9,[(275,720),(287,649),(307,631),(346,619),(360,505),(411,463),(458,475),(541,720)]),
 (1,651,690,264,-14,1.49,5.4,.93,[(580,720),(603,681),(626,648),(669,635),(680,531),(706,511),(770,534),(850,640),(870,720)]),
 (4,921,699,283,14,1.22,.65,.89,[(707,720),(738,546),(780,482),(861,479),(900,522),(860,635),(948,663),(978,702),(982,720)]),
 (0,178,718,288,11,1.39,2.07,.86,[(0,720),(16,534),(105,480),(166,531),(174,660),(224,684),(243,720)])]
# Malla de superficie curvada en el frente de un brazo con piel texturada.
@njit
def paint(dst,xyz,uv,tex,occ,lum):
    for i in range(len(xyz)-1):
        for j in range(len(xyz[0])-1):
            for k in range(2):
                p=xyz[i,j];b=xyz[i+k,j+1-k];c=xyz[i+1,j+1]
                u=uv[i,j];v=uv[i+k,j+1-k];w=uv[i+1,j+1]
                bx=b[0]-p[0]; by=b[1]-p[1];cx=c[0]-p[0];cy=c[1]-p[1]
                det=bx*cy-by*cx
                if abs(det)<1e-7: continue
                for y in range(max(0,int(min(p[1],b[1],c[1]))),min(1080,int(max(p[1],b[1],c[1]))+1)):
                    for x in range(max(0,int(min(p[0],b[0],c[0]))),min(1920,int(max(p[0],b[0],c[0]))+1)):
                        m=((x-p[0])*cy-(y-p[1])*cx)/det
                        n=((y-p[1])*bx-(x-p[0])*by)/det
                        if m<0 or n<0 or m+n>1: continue
                        a=int(u[0]*(1-m-n)+v[0]*m+w[0]*n)
                        h=int(u[1]*(1-m-n)+v[1]*m+w[1]*n)
                        val=tex[h,a]
                        alpha=val[3]/255*(1-occ[y,x])*min(1,(1023-h)/105)
                        if alpha<.015: continue
                        for ch in range(3):
                            dst[y,x,ch]=dst[y,x,ch]*(1-alpha)+val[ch]*alpha*lum
                        dst[y,x,3]=dst[y,x,3]*(1-alpha)+255*alpha
xx,yy=np.meshgrid(np.linspace(-144,144,19),np.linspace(1022,1,65))
def rig(idx,x,y,height,angle,freq,ph,lum,t):
    mid=[143,449,752,1062,1370][idx]
    uv=np.stack((mid+xx,yy),axis=2)
    if idx==1 and x<400: uv[:,:,0]=mid-xx
    a=2*pi*freq*t+ph+.54*sin(6*t+3*ph)
    reach=(.5-.5*cos(a+.32*sin(a)))*.84+.16*(.5-.5*sin(3.4*t+ph))
    shoulder=Rotation.from_euler('xz',[19+49*reach,angle+9*sin(a*.5+ph)],degrees=True)
    fore=Rotation.from_euler('xz',[-24+45*reach,angle*(-.51)+14*cos(a+.3)+6*sin(a*1.5)],degrees=True)
    ht=1023-yy
    depth=-np.sqrt(np.maximum(0,69**2-xx**2))
    v=np.stack((xx-(18 if idx in [0,1,2] else 5),-ht,depth),axis=2).reshape(-1,3)
    p=shoulder.apply(v)
    q=fore.apply(v+[0,395,0])+shoulder.apply([0,-395,0])
    blend=np.clip((ht.reshape(-1,1)-334)/123,0,1)
    p=(p*(1-blend)+q*blend)*height/937
    p[:,2]*=-1
    p[:,:2]+=[x-640,y-360+6*sin(a)]
    pts=1.5*(p[:,:2]*1080/(1080+p[:,2:])+[640,360])
    return pts.reshape(yy.shape+(2,)),uv,lum*(1-.1*reach)
masks=[mask(a[-1]) for a in actors]
sheet=cv.GaussianBlur(sheet,(5,5),1.2)
for k in range(48):
    img=np.zeros((H,W,4),np.float32)
    for a,m in zip(actors,masks):
        xyz,uv,light=rig(*a[:-1],k/24)
        paint(img,xyz,uv,sheet,m,light)
    img=cv.GaussianBlur(img,(5,5),.95)
    img[:,:,:3]*=255/np.maximum(img[:,:,3:],.01)
    cv.imwrite(str(folder/f'arm-{k:04}.png'),np.clip(img,0,255).astype('uint8'))

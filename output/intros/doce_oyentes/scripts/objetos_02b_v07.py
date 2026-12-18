"""Utilería 3D del pub. Mallas de revolución, proyección en perspectiva, búfer Z y desenfoque temporal."""
import math,sys
from math import sin,cos,pi
from pathlib import Path
import numpy as np
from numba import njit
import cv2 as cv
from scipy.spatial.transform import Rotation
folder=Path(sys.argv[1])
folder.mkdir(parents=True,exist_ok=True)
f=1600
def mat(name,c,rough=.3,metal=.0):
    return (*c,rough,metal)
brown=mat('Vidrio ámbar',(.072,.017,.003),.16,.21)
green=mat('Vidrio verde',(.009,.053,.023),.17,.11)
paper=mat('Etiqueta marfil',(.81,.61,.32),.60)
gold=mat('Filete',(.67,.325,.055),.31,.4)
red=mat('Rojo',(.47,.019,.006),.36,.26)
tin=mat('Metal',(.55,.53,.47),.23,.7)
dark=mat('Interior',(.009,.004,.002))
def lathe(name,profile,crush=False):
    verts=[]; faces=[]; ids=[]
    sides=40
    for j,(z,rad,m) in enumerate(profile):
        for k in range(sides):
            a=2*pi*k/sides
            q=rad*(1-(.13+.11*sin(3*a+j*.6))*max(0,1-abs(z)/.05)) if crush else rad
            verts.append((q*cos(a),q*sin(a),z))
            if j:
                i=(j-1)*sides+k
                h=(j-1)*sides+(k+1)%sides
                faces.append((i,h,h+sides,i+sides))
                ids.append(m)
    return np.array(verts),np.array(faces),np.array(ids)

@njit
def raster(zbuf,pic,verts,faces,colors,x0,y0):
    h,w=zbuf.shape
    for n in range(len(faces)):
        for sub in range(2):
            a=verts[faces[n,0]]
            b=verts[faces[n,sub+1]]
            c=verts[faces[n,sub+2]]
            ax=a[0]-x0; ay=a[1]-y0
            bx=b[0]-a[0]; by=b[1]-a[1]
            cx=c[0]-a[0]; cy=c[1]-a[1]
            det=bx*cy-by*cx
            if abs(det)<.000001: continue
            for i in range(max(0,int(ay+min(0.,by,cy))),min(h,int(ay+max(0.,by,cy))+1)):
                for j in range(max(0,int(ax+min(0.,bx,cx))),min(w,int(ax+max(0.,bx,cx))+1)):
                    u=((j-ax)*cy-(i-ay)*cx)/det
                    v=((i-ay)*bx-(j-ax)*by)/det
                    if u<0 or v<0 or u+v>1: continue
                    d=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
                    if d<zbuf[i,j]:
                        zbuf[i,j]=d
                        for k in range(3): pic[i,j,k]=colors[n,k]
                        pic[i,j,3]=255
def unit(v):
    return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def draw(obj,center,angles,scale,frame,weight):
    v,faces,materials=obj
    p=Rotation.from_euler('xyz',angles).apply(v*scale)+center
    q=np.stack((960+f*p[:,0]/p[:,1],540-f*p[:,2]/p[:,1],p[:,1]),axis=1)
    x0,y0=np.maximum(q[:,:2].min(axis=0).astype(int)-3,[0,0])
    x1,y1=np.minimum(q[:,:2].max(axis=0).astype(int)+4,[1920,1080])
    if x0>=x1 or y0>=y1: return
    a,b,c,d=[p[faces[:,i]] for i in range(4)]
    normals=unit(np.cross(b-a,d-a))
    view=unit(-a)
    albedo=materials[:,:3]
    rgb=albedo*[.18,.095,.07]
    for light,col,amp in [((-2,4,4),(1,.61,.23),1.1),((2,10,3),(1,.44,.12),1.6),((4,1,1),(.64,.77,1),.43)]:
        l=unit(np.array(light)-a)
        diffuse=np.clip((normals*l).sum(1),0,1)[:,None]
        half=unit(view+l)
        spec=np.clip((normals*half).sum(1),0,1)**(15+70*(1-materials[:,3]))
        rgb+=amp*(albedo*diffuse+spec[:,None]*(1-materials[:,3:4])**3)*col
    edge=np.clip(1-np.abs((normals*view).sum(1)),0,1)**4
    rgb+=edge[:,None]*np.array([.16,.065,.009])
    colors=255*np.clip(rgb,0,1)**.5
    im=np.zeros((y1-y0,x1-x0,4),np.float32)
    raster(np.full(im.shape[:2],np.inf),im,q,faces,colors,x0,y0)
    frame[y0:y1,x0:x1]+=im*weight
objects=[]
def bottle(name,g,band):
    return lathe(name,[(-.144,0,g),(-.144,.035,g),(-.14,.041,g),(-.125,.042,g),(-.104,.042,g),(-.100,.0423,gold),(-.096,.0424,band),(-.086,.0424,paper),(-.068,.0424,band),(-.032,.0424,paper),(-.028,.0423,gold),(-.023,.042,g),(.007,.041,g),(.024,.038,g),(.049,.023,g),(.064,.0175,g),(.08,.016,g),(.086,.016,gold),(.103,.015,band),(.109,.015,gold),(.129,.015,g),(.131,.018,g),(.14,.018,g),(.144,.016,g),(.144,.011,g),(.131,.010,dark),(.13,0,dark)])
def can():
    return lathe('Lata',[(-.068,0,tin),(-.068,.03,tin),(-.062,.035,tin),(-.055,.036,red),(-.039,.036,red),(-.03,.036,paper),(-.012,.036,red),(.015,.036,paper),(.023,.036,red),(.051,.036,red),(.061,.031,tin),(.063,.032,tin),(.066,.032,tin),(.065,.029,tin),(.064,0,tin)],True)
# Fotogramas desde cero. El eje Y se aleja de la cámara. Balística en metros.
# La caída termina en las tablas y continúa con rebotes amortiguados.
def launch(obj,a,b,px,py,ex,ey,d0,w,ang,rate,scale=1.0):
    g=9.81
    R=.041*scale
    d1=.565*f/(ey-540)
    x0=(px-960)*d0/f
    z0=(540-py)*d0/f
    x1=(ex-960)*d1/f
    T=(b-a)/24
    vz=(-.565-z0+.5*g*T*T)/T
    turn=math.copysign(1.5*pi,rate)
    spin=(turn-ang)/T
    def pose(i):
        t=(i-a)/24
        if t<0: return
        u=min(1,t/T)
        x=x0+(x1-x0)*u
        y=d0+(d1-d0)*u
        z=z0+vz*t-.5*g*t*t
        theta=ang+spin*t
        if t>=T:
            dt=t-T
            drift=1-math.exp(-dt*5)
            x+=math.copysign(.29,x1-x0)*drift
            y+=.62*drift
            v=abs(vz-g*T)*.24
            q=dt
            for _ in range(5):
                if q<=2*v/g: break
                q-=2*v/g
                v*=.43
            z=-.565+max(0,v*q-.5*g*q*q)
            theta=turn+.32*math.sin(dt*25)*math.exp(-dt*8)
        return (x,y,z),(0,theta,w+.25*math.sin(t*4))
    objects.append((obj,scale,pose,a,b))
launch(bottle('Cerveza ámbar',brown,red),0,23,16,618,762,636,3.45,-.19,-.62,1,1.08)
launch(bottle('Cerveza verde',green,green),11,35,1920,581,1160,636,3.6,.36,.41,-1,1.11)
launch(can(),24,43,653,650,1034,642,3.9,-.3,-.57,1,1.28)
for i in range(48):
    rgba=np.zeros((1080,1920,4),np.float32)
    for obj,scale,pose,a,b in objects:
        if i<a: continue
        center,_=pose(i)
        x,y,z=center
        if z<-.19:
            cv.ellipse(rgba,(round(960+f*x/y),round(540+f*.608/y)),(int(255/y),4),0,0,360,(6,3,1,150*np.clip((-z-.19)/.34,0,1)),-1,cv.LINE_AA)
        for dt in np.linspace(-.135,.135,7):
            k=pose(i+dt)
            if k: draw(obj,*k,scale,rgba,1/7)
    rgba=cv.GaussianBlur(rgba,(5,5),.75)
    # Los lanzamientos se originan detrás de las cabezas de los extremos.
    if i<=3: rgba[:,:470]*=np.clip((490-np.arange(1080)[:,None,None])/24,0,1)
    if 11<=i<=15: rgba[:,1490:]*=np.clip((546-np.arange(1080)[:,None,None])/28,0,1)
    if 24<=i<=26: rgba[:,500:840]*=np.clip((640-np.arange(1080)[:,None,None])/16,0,1)
    rgba[:,:,:3]*=255/np.maximum(rgba[:,:,3:],.01)
    cv.imwrite(str(folder/f'obj-{i:04}.png'),np.clip(rgba[:,:,[2,1,0,3]],0,255).astype('uint8'))

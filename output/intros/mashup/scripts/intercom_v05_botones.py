"""Intercambia amarillo y azul en las dos cajas (el dedo queda en el amarillo) y exporta 1920x1080.
Conserva la luz de cada boton y cambia solo el color.
Uso: intercom_v05_botones.py <entrada> <salida.png> <control.jpg> <a|b>"""
import sys, cv2, numpy as np
im=cv2.imread(sys.argv[1]); h,w=im.shape[:2]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); out=lab.copy()
BLU=((85,80,30),(130,255,255))
CAJAS={'a':[((1627,720),(19,23),None,(-4,-34),.60),((1627,781),(21,25),BLU,(8,60),1.45),
                     ((1137,736),(15,20),None,(-4,-30),.58),((1136,795),(13,18),None,(9,52),1.75)],
 'b':[((1443,741),(15,17),None,(-4,-34),.60),((1444,780),(15,17),BLU,(8,60),1.45),((1137,780),(13,17),None,(9,52),1.75)]}
CTRL={'a':(480,1060),'b':(560,1060)}
# centro, radios, recorte por color (solo donde tapa el dedo), color nuevo (a,b), cambio de luz
for c,r,rg,ab,dl in CAJAS[sys.argv[4]]:
    m=np.zeros((h,w),np.uint8); cv2.ellipse(m,c,r,0,0,360,255,-1)
    if rg:
        m=cv2.morphologyEx(cv2.bitwise_and(cv2.inRange(hsv,*rg),m),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    a=cv2.GaussianBlur(m,(3,3),0)[...,None]/255.
    L=np.clip(lab[...,0]*dl,0,88); k=np.clip(L/np.median(L[m>0]),.35,1.15)
    out=out*(1-a)+np.dstack([L,ab[0]*k,ab[1]*k])*a
out=np.clip(cv2.cvtColor(out.astype(np.float32),cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
H=w*9//16; t=(h-H)//2
cv2.imwrite(sys.argv[2],cv2.resize(out[t:t+H],(1920,1080),interpolation=cv2.INTER_AREA))
cv2.imwrite(sys.argv[3],cv2.resize(out[CTRL[sys.argv[4]][0]:CTRL[sys.argv[4]][0]+600,1060:1860],None,fx=1.6,fy=1.6))

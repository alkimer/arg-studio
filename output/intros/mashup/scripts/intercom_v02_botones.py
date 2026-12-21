"""Saca los botones repetidos del duo v04 y exporta el cuadro de partida en 1920x1080."""
import numpy as np, cv2, sys
D='output/intros/mashup/arte/intercom-v02/'
im=cv2.imread(D+'duo-seedream-5-pro-v04.jpg'); h,w=im.shape[:2]; OX,OY=1050,400
def ell(c,a): 
    m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(c[0]+OX,c[1]+OY),a,0,0,360,255,-1); return m
# caja derecha: sobra el amarillo de arriba (el dedo aprieta el otro)
out=cv2.inpaint(im,ell((556,395),(21,25)),9,cv2.INPAINT_TELEA)
# caja izquierda: sobran los segundos de cada fila; se tapan con chapa lisa de mas abajo
for c,a,keep,ka in [((92,390),(13,19),(74,388),(11,16)),((88,435),(13,20),(64,432),(13,20))]:
    m=cv2.subtract(ell(c,a),ell(keep,ka)); m=cv2.GaussianBlur(m,(5,5),0)[...,None]/255.
    src=np.roll(out,-95,axis=0); out=(out*(1-m)+src*m).astype(np.uint8)
rng=np.random.default_rng(1); m=cv2.GaussianBlur(ell((556,395),(21,25)),(5,5),0)[...,None]/255.
out=np.clip(out+rng.normal(0,2.2,(h,w,1))*m,0,255).astype(np.uint8)
H=w*9//16; t=(h-H)//2
cv2.imwrite(D+'intercom-partida-v04.png',cv2.resize(out[t:t+H],(1920,1080),interpolation=cv2.INTER_AREA))
cv2.imwrite(sys.argv[1],cv2.resize(out[560:1000,1060:1720],None,fx=2,fy=2))

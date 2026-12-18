"""Animación local de 48 cuadros de público con vista fija desde atrás.
Proyección de segmentos articulados en perspectiva. El escenario queda inmóvil.
"""
from pathlib import Path
import numpy as np
import cv2 as cv
from scipy.interpolate import PchipInterpolator
from scipy.spatial.transform import Rotation
import sys

src = cv.imread(str(Path(sys.argv[1])))
H, W = src.shape[:2]
assert (W,H)==(1672,941), "Usar la base original de v05"
def key(points,t):
    return float(PchipInterpolator(*zip(*points))(t))
def perspective(pivot, angles, shift=(0,0,0)):
    x,y = pivot
    R = Rotation.from_euler('xyz', angles, degrees=True).as_matrix()
    # Distancia focal compartida. El eje z positivo apunta hacia el escenario.
    f=1900
    K=np.array([[f,0,W/2],[0,f,H/2],[0,0,1.]])
    return K @ np.column_stack((R[:,:2],np.array([x-W/2,y-H/2,f])+shift)) @ np.array([[1.,0,-x],[0,1.,-y],[0,0,1.]])
def polygon(pts):
    mask=np.zeros((H,W),np.uint8)
    cv.fillPoly(mask,[np.array(pts,np.int32)],255,lineType=cv.LINE_AA)
    return mask
def feather(mask,r=1):
    return cv.GaussianBlur(mask.astype(np.float32)/255.,(0,0),r)
def layer(frame, tex, a, mat):
    y,x=np.where(a>.003)
    l=max(x.min()-90,0); r=min(x.max()+90,W)
    u=max(y.min()-70,0); b=min(y.max()+70,H)
    T=np.array([[1,0,-l],[0,1,-u],[0,0,1.]])
    m=T@mat
    wh=(r-l,b-u)
    alfa=cv.warpPerspective(a,m,wh,flags=cv.INTER_LINEAR)[:,:,None]
    val=cv.warpPerspective(tex,m,wh,flags=cv.INTER_CUBIC,borderMode=cv.BORDER_REPLICATE)
    frame[u:b,l:r]=frame[u:b,l:r]*(1-alfa)+val*alfa
def arm(pts):
    return polygon(np.array(pts)/2+[1100,390])
palm=arm([(269,441),(230,357),(203,275),(191,241),(185,229),(170,218),(150,195),(127,186),(111,177),(112,169),(120,167),(145,177),(133,159),(106,138),(107,131),(114,128),(148,150),(117,118),(116,109),(124,108),(168,145),(148,103),(146,94),(154,92),(171,108),(194,137),(211,151),(223,146),(229,122),(240,110),(250,109),(253,117),(245,128),(236,172),(231,203),(237,222),(249,240),(255,262),(284,313),(302,345),(326,418),(322,460),(290,469)])
fist=arm([(725,231),(717,192),(709,151),(691,120),(671,114),(659,100),(644,87),(645,74),(650,70),(651,62),(659,58),(659,50),(666,44),(675,46),(685,41),(713,49),(720,60),(725,101),(736,121),(782,209),(756,225)])
# Fondo detrás de las dos manos, sin cambiar la geometría del resto de la sala.
holes=cv.dilate(palm|fist,np.ones((5,5),np.uint8))
plate=cv.inpaint(src,holes,4,cv.INPAINT_NS)
for m,y0,y1 in [(palm,590,609),(fist,486,500)]:
    alpha=(m.astype(float)/255*np.clip((np.arange(H)[:,None]-y0)/(y1-y0),0,1))[:,:,None]
    plate=(plate*(1-alpha)+src*alpha).astype(np.uint8)
# El brazo y la mano rotan desde el codo, sin modificar la orientación de las cabezas.
palm_a=feather(palm,.74)
fist_a=feather(fist,.76)
# Cabezas y hombros: rotaciones independientes de avance y retroceso.
patrons=[
 ([(0,430),(46,393),(162,393),(233,452),(240,625),(171,633),(109,621),(0,652)],104,676,4.7,0.01),
 ([(221,539),(377,535),(401,672),(393,722),(331,783),(203,756)],312,795,3.1,.18),
 ([(406,648),(457,591),(595,601),(653,878),(425,871)],534,888,2.0,.39),
 ([(643,589),(679,539),(774,540),(810,604),(784,696),(775,753),(772,862),(679,861)],730,823,3.7,.12),
 ([(807,558),(909,552),(917,638),(893,652),(852,709),(806,660)],866,697,2.0,.26),
 ([(922,576),(972,516),(1040,527),(1044,613),(989,654),(970,694),(932,650)],981,672,2.8,.45),
 ([(958,714),(1020,608),(1129,609),(1173,688),(1171,848),(1010,871)],1064,854,3.3,.58),
 ([(1284,621),(1323,541),(1423,565),(1447,692),(1420,778),(1312,826),(1288,736)],1360,814,3.7,.29),
 ([(1511,460),(1640,426),(1672,440),(1672,786),(1542,756),(1517,623)],1590,802,2.0,.64),
]
people=[(feather(polygon(pts),12),x,y,amp,ph) for pts,x,y,amp,ph in patrons]
palm_keys=[(-.20,2),(0,-1),(.29,-10),(.58,1),(.9,-4),(1.18,2),(1.48,-8),(1.9,-1),(2.3,-6)]
fist_keys=[(-.2,-5),(.11,1),(.48,-12),(.81,2),(1.05,-3),(1.35,0),(1.72,-10),(2.2,2)]
for n in range(48):
    t=n/24
    frame=plate.copy()
    for a,x,y,amp,ph in people:
        q=np.sin((t-ph)*(4.7+1.7*ph))+.36*np.sin((t+ph)*(8.6+ph))
        dy=amp*q
        mat=perspective((x,y),(-3+q*3,0,.36*q),(amp*.41*np.sin(t*4+ph*8),dy,-dy*1.25))
        layer(frame,plate,a,mat)
    p=key(palm_keys,t)
    f=key(fist_keys,t)
    layer(frame,src,palm_a,perspective((1249,602),(1.7*p,0,p)))
    layer(frame,src,fist_a,perspective((1476,498),(1.9*f,0,f)))
    sys.stdout.buffer.write(frame.tobytes())

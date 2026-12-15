import numpy as np
from PIL import Image, ImageFilter
import sys,os,math,json
FONDO=os.path.expanduser('~/UnityProjects/ARG2026/Assets/ARG2026/Scenes/Visuals/EstacionFelipeSola/estacion-isaura-sin-surtidor-derecho.png')
OUT=os.path.expanduser('~/UnityProjects/ARG2026/Assets/ARG2026/Efectos/EstacionFelipeSola/')
bg=np.asarray(Image.open(FONDO).convert('RGB')).astype(float)
def blur(a,r): return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
def m4(x0,y0,x1,y1):  # lados múltiplo de 4
    return x0,y0,x0+((x1-x0+3)//4)*4,y0+((y1-y0+3)//4)*4
def save(rgb,a,name):
    out=np.dstack([np.clip(rgb,0,255),np.clip(a,0,1)*255]).astype(np.uint8); Image.fromarray(out,'RGBA').save(OUT+'vida_'+name)
info={}
# --- FAROL ---
x0,y0,x1,y1=m4(976,148,1268,424); c=bg[y0:y1,x0:x1]; R,G,B=c[...,0],c[...,1],c[...,2]
w=R-B; lum=(R+G+B)/3
yy,xx=np.mgrid[y0:y1,x0:x1]; cx,cy=1087,222
rad=np.sqrt(((xx-cx)/150)**2+((yy-cy-60)/175)**2)
m=np.clip((w-np.percentile(w,25))/(np.percentile(w,97)-np.percentile(w,25)),0,1)**0.9*np.clip(1.15-rad,0,1)
core=np.clip((lum-200)/40,0,1)*(np.sqrt((xx-cx)**2+(yy-cy)**2)<22)
m=np.maximum(blur(m,5),blur(core,3)); m=np.clip(m*1.15,0,1)
save(c*np.array([1.32,1.22,1.04])+np.array([10,5,0])[None,None]*m[...,None],m,'farol_brillo.png')
save(c*np.array([0.58,0.64,0.82]),m,'farol_baja.png')
info['farol']=(x0,y0,x1,y1)
# --- TUBO ---
x0,y0,x1,y1=m4(452,336,608,404); c=bg[y0:y1,x0:x1]; lum=c.mean(-1)
core=np.clip((lum-150)/50,0,1); core[:(352-y0)]=0; core[(372-y0):]=0
core=blur(core,1.2)
halo=blur(core,9)*1.6
m=np.clip(np.maximum(core,halo),0,1)
apag=np.where(core[...,None]>0.3, np.array([92,108,102])*0.9+c*0.1, c*np.array([0.55,0.6,0.62]))
save(c*np.array([1.18,1.3,1.28])+12*m[...,None],m,'tubo_brillo.png')
save(apag,np.maximum(m,core),'tubo_baja.png')
info['tubo']=(x0,y0,x1,y1)
# --- PRESENCIA (sombra difusa de una persona) ---
W,H=112,180; a=np.zeros((H,W)); yy,xx=np.mgrid[0:H,0:W]
a[((xx-56)/15)**2+((yy-32)/18)**2<1]=1                       # cabeza
a[(abs(xx-56)<8)&(yy>44)&(yy<58)]=1                          # cuello
sh=(yy>54)&(abs(xx-56)<(30+np.clip((yy-54)*0.5,0,8)))&(yy<H-10)  # hombros y torso
a[sh]=1
a=blur(a,3.5)
col=np.zeros((H,W,3))+np.array([20,10,5])
save(col,a,'presencia.png'); info['presencia']=(W,H)

# ---------------- curvas (30 cuadros por segundo, en bucle) ----------------
FPS=30
def burst(t,t0,seq):
    """seq: lista de (duración, nivel); devuelve el nivel si t cae en el tramo, o None."""
    x=t0
    for d,v in seq:
        if x<=t<x+d: return v
        x+=d
    return None
def farol(t):   # lámpara incandescente vieja: respira y cada tanto titila
    T=23.0
    L=0.10*math.sin(2*math.pi*t/(T/3))+0.06*math.sin(2*math.pi*t/(T/7)+1.3)+0.04*math.sin(2*math.pi*t/(T/11)+0.4)
    for t0,seq in [(6.2,[(.05,-.55),(.04,-.1),(.07,-.7),(.05,-.2),(.06,-.45)]),
                   (15.8,[(.06,-.8),(.05,-.3),(.09,-1),(.04,-.5),(.08,-.85),(.12,-.25),(.05,-.6)]),
                   (19.4,[(.07,-.4)])]:
        v=burst(t,t0,seq)
        if v is not None: return v
    return L
def tubo(t):    # tubo fluorescente: zumbido parejo y cada tanto se corta y vuelve a arrancar
    v=burst(t,9.0,[(.12,-1),(.06,.15),(.2,-1),(.04,.2),(.35,-1),(.05,.5)])
    if v is not None: return v
    if 9.82<=t<10.4: return 0.45*(1-(t-9.82)/0.58)
    for t0,seq in [(2.5,[(.05,-.45)]),(14.6,[(.05,-.85),(.07,0),(.05,-.8)])]:
        v=burst(t,t0,seq)
        if v is not None: return v
    return 0.03*math.sin(2*math.pi*t/(19/13))
def keys(f,T,map_):
    n=int(T*FPS); ts=[i/FPS for i in range(n+1)]; vs=[map_(f(t%T if t<T else 0.0)) for t in ts]
    out=[]
    for i,(t,v) in enumerate(zip(ts,vs)):
        a=vs[i-1] if i>0 else v; b=vs[i+1] if i<n else v
        tg=0.0 if abs(b-a)>0.15 else (b-a)*FPS/2   # en los saltos, sin tangente (corte seco)
        out+= [round(t,4),round(v,4),round(tg,3),round(tg,3)]
    return out
def presencia(T=41.0):
    """(t, x, y, alpha): alguien que se mueve atrás de los estantes."""
    Y=-0.24; P=[(0,2.8,.5),(5,2.8,.5),(10,1.55,.5),(14,1.55,.5),(16,1.2,.5),(19,1.2,.5),(23,-0.05,.5),(31,-0.05,.32),(34.5,2.8,.32),(41,2.8,.5)]
    out={'x':[],'y':[],'a':[]}
    n=int(T*4)
    for i in range(n+1):
        t=i/4
        for (t0,x0,a0),(t1,x1,a1) in zip(P,P[1:]):
            if t0<=t<=t1: break
        u=(t-t0)/(t1-t0) if t1>t0 else 0; s=u*u*(3-2*u)
        x=x0+(x1-x0)*s; a=a0 if t<t1 else a1
        anda=abs(x1-x0)>0.01
        y=Y+(0.012*abs(math.sin(math.pi*t/0.55)) if anda else 0.004*math.sin(2*math.pi*t/3.1))
        if not anda and 10<=t<=19: x+=0.015*math.sin(2*math.pi*t/4.3)
        out['x']+=[t,round(x,4),0,0]; out['y']+=[t,round(y,4),0,0]; out['a']+=[t,a,0,0]
    return out
def cs(arr): return 'new float[]{'+','.join(str(float(x))+'f' for x in arr)+'}'
F=keys(farol,23.0,lambda L:L)
Tb=keys(tubo,19.0,lambda M:M)
Pr=presencia()
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'estacion_vida.cs.tpl')).read()
src=src.replace('/*FAROL*/',cs(F)).replace('/*TUBO*/',cs(Tb)).replace('/*PX*/',cs(Pr['x'])).replace('/*PY*/',cs(Pr['y'])).replace('/*PA*/',cs(Pr['a']))
src=src.replace('/*BOX_FAROL*/',cs(info['farol'])).replace('/*BOX_TUBO*/',cs(info['tubo']))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'estacion_vida.cs'),'w').write(src)
print('ok', len(F)//4, len(Tb)//4, len(Pr['x'])//4)

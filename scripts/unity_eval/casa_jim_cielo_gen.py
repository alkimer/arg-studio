"""Vida en CasaJimExterior (2026-12-15, pedido del autor): nubes que pasan y hojas del árbol que se mecen apenas.
Mismo patrón que casa_padres_cielo_gen.py. Genera los sprites en Assets/ARG2026/Efectos/CasaJimExterior/ y casa_jim_cielo.cs
(desde el .tpl). Con un argumento (carpeta) guarda además una vista previa armada en Python.
Después: unity command script eval --code "$(cat scripts/unity_eval/casa_jim_cielo.cs)"."""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
U=os.path.expanduser('~/UnityProjects/ARG2026/Assets/ARG2026/')
FONDO=U+'Scenes/Visuals/CasaJimExterior/frente-casa-jim-lluvia-pasillo-ventana.png'
OUT=U+'Efectos/CasaJimExterior/'; os.makedirs(OUT,exist_ok=True)
AQUI=os.path.dirname(os.path.abspath(__file__))
im=np.asarray(Image.open(FONDO).convert('RGB')).astype(float); R,G,B=im[...,0],im[...,1],im[...,2]
H,W=R.shape; yy,xx=np.mgrid[0:H,0:W]; lum=(R+G+B)/3
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def pil(m): return Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8))
def arr(i): return np.asarray(i).astype(float)/255
def guardar(a,n): Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA').save(OUT+n)
def blur(a,r):                                  # gaussiana en float, separable
    n=int(r*3)+1; k=np.exp(-np.arange(-n,n+1)**2/(2*r*r)); k/=k.sum()
    for ax in (0,1):
        p=[(0,0)]*a.ndim; p[ax]=(n,n); q=np.pad(a,p,mode='edge')
        a=np.apply_along_axis(lambda v:np.convolve(v,k,'valid'),ax,q)
    return a
# ---- máscaras ----
techo=(xx-797)*(250/537)-1                        # borde de arriba de la casa, en perspectiva
vecina=np.interp(np.arange(W),[0,1327,1425,1517,1560,1566,1602,W-1],[344,344,306,277,264,331,331,355])[None,:]   # techo de la casa vecina: de ahí para abajo, todo quieto
zona=np.where(xx<1333,(yy<techo)&(xx>790),yy<vecina)
azul=(B-R>11)&(B>G-4)&(lum>30)
malva=(yy>225)&(lum>58)&(B>R-38)&(B>G-14)&(xx>1333)
naranja=(yy>280)&(R>105)&(R>G+30)&(xx>1395)
s=(azul|malva|naranja)&zona&~((xx>=1366)&(xx<=1382)&(yy>228))     # el caño queda quieto
tronco=Image.new('L',(W,H),0); d=ImageDraw.Draw(tronco)
for pol in ([(1545,400),(1536,312),(1548,240),(1550,120),(1582,120),(1584,240),(1592,312),(1606,400)],
            [(1548,318),(1495,245),(1462,185),(1474,183),(1508,238),(1552,285)],[(1588,325),(1640,225),(1664,180),(1671,190),(1650,250),(1602,325)]): d.polygon(pol,fill=255)
tronco=arr(tronco)
s&=~((tronco>0.5)&(lum<100))
m=pil(s).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
sky=arr(m.filter(ImageFilter.GaussianBlur(0.7)))
lim=np.interp(np.arange(W),[0,1332,1365,1395,1410,1450,1540,1600,W-1],[235,235,230,238,258,272,285,290,300])[None,:]; lim=np.minimum(lim,vecina-7)   # más abajo, hojas quietas
copa=(1-sky)*(((xx>=985)&((xx>=1333)|(yy<techo-3)))&(yy<lim))
mueve=(copa>0.02)&(tronco<0.5)
# ---- cielo base quieto: el cielo pintado con árbol y casa rellenados por difusión ----
HS=400
limpio=arr(pil(sky[:HS]>0.9).filter(ImageFilter.MinFilter(5)))>0.5
def difundir(img,mm):
    out=img*mm[...,None]; mm=mm.astype(float); lleno=mm>0.5
    for r in (3,6,12,24,48,96):
        num=blur(out*lleno[...,None],r); den=blur(lleno.astype(float),r)
        nuevo=(~lleno)&(den>0.04); out[nuevo]=(num/np.maximum(den,1e-4)[...,None])[nuevo]; lleno=lleno|nuevo
    return out,lleno
base,_l=difundir(im[:HS].copy(),limpio)
bs=im.copy(); bs[:HS]=np.where(_l[...,None],base,im[:HS]); bs[:HS]=np.where((sky[:HS]>0.6)[...,None],im[:HS],bs[:HS])
X0=780; guardar(np.dstack([bs[:HS,X0:],np.full((HS,W-X0),255.)]),'cielo_base.png')
# ---- placa de nubes: se arma con retazos limpios del cielo de este fondo (image quilting) y es periódica en x ----
fila=np.zeros((HS,3)); ok=[]
azl=limpio&(B[:HS]-R[:HS]>8)
for y in range(HS):
    if azl[y].sum()>12: fila[y]=im[y][azl[y]].mean(0); ok.append(y)
for c in range(3): fila[:,c]=np.interp(np.arange(HS),ok,fila[ok,c])
fila=blur(fila[:,None,:],14)[:,0]
Wp,Hp,BL,OV=1200,320,64,28
fuente=im[:HS]-blur(np.where(azl[...,None],im[:HS],fila[:,None,:]),45); rnd=np.random.default_rng(5)
ES=1.6; tam=(int((W-790)*ES),int(HS*ES))              # los retazos se agrandan: hay poco cielo a la vista
fuente=np.dstack([np.asarray(Image.fromarray(fuente[:,790:,c].astype(np.float32)).resize(tam,Image.BICUBIC)) for c in range(3)]).astype(float)
azl=arr(pil(azl[:,790:]).resize(tam,Image.BILINEAR))>0.9
I=np.pad(np.cumsum(np.cumsum(azl,0),1),((1,0),(1,0)))
cand=[(y,x) for y in range(0,tam[1]-BL,3) for x in range(0,tam[0]-BL,3) if I[y+BL,x+BL]-I[y,x+BL]-I[y+BL,x]+I[y,x]>=BL*BL*0.985]
blo=np.stack([fuente[y:y+BL,x:x+BL] for y,x in cand]); blo=np.concatenate([blo,blo[:,:,::-1]]); cand=cand+[(y+9999,x) for y,x in cand]; print('retazos limpios:',len(cand))
paso=BL-OV; lienzo=np.zeros((Hp+BL,Wp+paso+BL,3)); peso=np.zeros(lienzo.shape[:2])
def rampa(ini):
    r=np.ones(BL); r[:OV]=ss(0,1,(np.arange(OV)+.5)/OV) if ini else 1; return r
usos=np.zeros(len(cand))
for j,y in enumerate(range(0,Hp,paso)):
    for i,x in enumerate(range(0,Wp+paso,paso)):
        z=lienzo[y:y+BL,x:x+BL]; p=peso[y:y+BL,x:x+BL]>0
        e=(((blo-z)**2).sum(-1)*p).sum((1,2))/max(1,p.sum()) if p.any() else np.zeros(len(cand))
        e=e*(1+0.5*usos)+usos*4; k=rnd.choice(np.argsort(e)[:4]); usos[np.abs(np.array(cand)-np.array(cand[k])).max(1)<16]+=1
        w=np.where(p,rampa(i>0)[None,:]*rampa(j>0)[:,None],1.0)[...,None]
        lienzo[y:y+BL,x:x+BL]=z*(1-w)+blo[k]*w; peso[y:y+BL,x:x+BL]=1
F=paso; t=np.linspace(0,1,F)[None,:,None]; per=lienzo[:Hp,:Wp].copy(); per[:,:F]=lienzo[:Hp,Wp:Wp+F]*(1-t)+per[:,:F]*t
rng=np.random.default_rng(7)
def ruido(cx,cy,w,h):
    g=rng.random((cy+2,cx)); x=np.linspace(0,cx,w,endpoint=False); y=np.linspace(0,cy,h)
    x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx=x-x0; fy=y-y0; fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy); x1=(x0+1)%cx
    return (g[y0][:,x0]*(1-fx)+g[y0][:,x1]*fx)*(1-fy[:,None])+(g[y0+1][:,x0]*(1-fx)+g[y0+1][:,x1]*fx)*fy[:,None]
def fbm(cx,cy,w,h,o=5):
    t=0;tot=0
    for k in range(o): t=t+0.5**k*ruido(cx*2**k,cy*2**k,w,h); tot+=0.5**k
    return t/tot
grande=(fbm(6,3,Wp,Hp,3)-0.5)[...,None]*38                 # masas claras y oscuras grandes, para que se note que pasan
placa=per*1.0+fila[:Hp,None,:]+grande*np.array([.75,1,1.1])
af=np.repeat(1-ss(225,285,np.arange(Hp))[:,None],Wp,1)      # abajo se funde con el horizonte quieto
ANCHO=W-X0
tile=np.dstack([placa,af*255]); n=int(np.ceil((ANCHO+Wp)/4)*4); tile=np.tile(tile,(1,3,1))[:,:n]; guardar(tile,'cielo_pintado.png')
def capa(nombre,cx,cy,umbral,amax,env,color):
    a=ss(umbral,umbral+0.24,fbm(cx,cy,Wp,HS))*amax*env[:,None]; col=np.repeat(color[:,None,:],Wp,1)
    guardar(np.tile(np.dstack([col,a*255]),(1,3,1))[:,:n],nombre)
Y=np.arange(HS)
capa('nubes_altas.png',4,8,0.5,0.45,1-ss(220,300,Y),fila*0.62)
capa('nubes_bajas.png',5,10,0.52,0.32,ss(120,190,Y)*(1-ss(300,360,Y)),fila*1.25+np.array([16,10,6]))
# ---- árbol: fondo sin cielo ni hojas, hojas de relleno quietas (detrás) y ramilletes que se mecen ----
quita=mueve.astype(float)
frente=np.dstack([im,(1-sky)*(1-quita)*255]); frente[yy>=HS,3]=255; guardar(frente,'frente_sin_cielo.png')
CX0,CY0,CX1,CY1=984,0,1672,304
rell=arr(pil(((1-sky)>0.9)&(copa>0)).filter(ImageFilter.MinFilter(9)))
guardar(np.dstack([im,rell*255])[CY0:CY1,CX0:CX1],'hojas_relleno.png')
centros=[(1050,40),(1170,50),(1290,50),(1410,50),(1530,50),(1640,60),(1140,120),(1215,145),(1290,135),(1270,200),(1345,185),(1385,245),(1420,140),(1440,215),(1500,160),(1500,265),(1535,215),(1615,150),(1655,235),(1615,245)]
cx=np.array(centros,float); ond=(fbm(40,24,W,H,2)-0.5)*40                       # costura irregular, no recta
dist=np.hypot(xx[...,None]+ond[...,None]-cx[:,0],yy[...,None]-ond[...,None]-cx[:,1]); dueno=dist.argmin(-1)
piezas=[]
for i,(a,b) in enumerate(centros):
    reg=arr(pil(dueno==i).filter(ImageFilter.MaxFilter(9)))
    al=(1-sky)*reg*(((xx>=985)&((xx>=1333)|(yy<techo-3)))&(yy<lim+5))
    q=np.argwhere(al>0.02)
    if len(q)<60: continue
    y0,x0=np.maximum(q.min(0)-2,0); y1,x1=q.max(0)+3; w=int(np.ceil((x1-x0)/4)*4); h=int(np.ceil((y1-y0)/4)*4); x0=min(x0,W-w)
    guardar(np.dstack([im,al*255])[y0:y0+h,x0:x0+w],f'ramillete_{len(piezas)+1}.png')
    lejos=min(1,math.hypot(a-1565,b-230)/400); piezas.append(dict(x=x0+w/2,y=y0+h/2,amp=0.7+1.1*lejos,cx=a))
T=60.0
def vaiven(i,p):
    r=random.Random(300+i); f2,f3=r.random()*6.28,r.random()*6.28; p2=r.choice([2.5,3,3.75]); fase=-p['cx']/170; K=[]
    for k in range(int(T*8)+1):
        t=k/8; raf=0.6+0.4*math.sin(2*math.pi*t/30+fase*0.4)           # la ráfaga recorre la copa
        dx=p['amp']*raf*(math.sin(2*math.pi*t/5+fase)+0.35*math.sin(2*math.pi*t/p2+f2))
        dy=0.35*p['amp']*raf*math.sin(2*math.pi*t/p2+f3); g=0.45*raf*math.sin(2*math.pi*t/5+fase+0.6)+0.2*raf*math.sin(2*math.pi*t/p2+f3)
        K.append((t,dx,dy,g))
    return K
for i,p in enumerate(piezas): p['k']=vaiven(i,p)
# ---- .cs (coordenadas en píxeles/100 desde la esquina de arriba a la izquierda del fondo) ----
f=lambda v:str(float(round(v,4)))+'f'
L=[]
for i,p in enumerate(piezas):
    c=lambda g:','.join(f(k[0])+','+f(g(k)) for k in p['k'])
    L.append(f'ram.Add(("Ramillete {i+1}","ramillete_{i+1}",new float[]{{{c(lambda k:(p["x"]+k[1])/100)}}},new float[]{{{c(lambda k:-(p["y"]+k[2])/100)}}},new float[]{{{c(lambda k:k[3])}}}));')
src=open(AQUI+'/casa_jim_cielo.cs.tpl').read() if os.path.exists(AQUI+'/casa_jim_cielo.cs.tpl') else ''
for a,b in {'/*X0*/':f(X0/100),'/*PER*/':f(Wp/100),'/*RELLX*/':f(CX0/100),'/*N*/':str(len(piezas)),'/*RAMILLETES*/':'\n'.join(L)}.items(): src=src.replace(a,b)
if src: open(AQUI+'/casa_jim_cielo.cs','w').write(src)
print('ramilletes',len(piezas))
# ---- vista previa ----
if len(sys.argv)>1:
    op=lambda n:Image.open(OUT+n)
    def cuadro(t):
        c=Image.new('RGBA',(W,H),(255,0,255,255)); c.alpha_composite(op('cielo_base.png'),(X0,0))
        for n,TT,de in (('cielo_pintado.png',150,0),('nubes_altas.png',170,.35),('nubes_bajas.png',110,.6)):
            dx=int(((t/TT+de)%1)*Wp); c.alpha_composite(op(n).crop((dx,0,dx+ANCHO,op(n).height)),(X0,0))
        c.alpha_composite(op('hojas_relleno.png'),(CX0,CY0))
        for i,p in enumerate(piezas):
            k=p['k'][int((t%T)*8)]; q=op(f'ramillete_{i+1}.png'); g=Image.new('RGBA',(W,H)); g.paste(q,(int(p['x']-q.width/2),int(p['y']-q.height/2)))
            c.alpha_composite(g.rotate(k[3],Image.BICUBIC,center=(p['x'],p['y']),translate=(k[1],k[2])))
        c.alpha_composite(op('frente_sin_cielo.png')); return c.convert('RGB').crop((1032,70,1672,390))
    v=Image.new('RGB',(1280,1280))
    v.paste(Image.open(FONDO).convert('RGB').crop((1032,70,1672,390)).resize((1280,640)),(0,0)); v.paste(cuadro(7).resize((1280,640)),(0,640)); v.save(sys.argv[1]+'/prev.png')
    cuadro(40).save(sys.argv[1]+'/prev40.png')
    op('cielo_pintado.png').convert('RGB').crop((0,0,1300,300)).save(sys.argv[1]+'/placa.png')

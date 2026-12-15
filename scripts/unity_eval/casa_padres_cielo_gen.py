"""Cielo vivo de CasaPadresCristianFrente (2026-12-15, pedido del autor): nubes que se mueven un poco y pájaros
lejanos que pasan medio al azar. Genera los sprites en Assets/ARG2026/Efectos/CasaPadresCristianFrente/ y el script
casa_padres_cielo.cs (desde el .tpl). Después: unity command script eval --code "$(cat scripts/unity_eval/casa_padres_cielo.cs)"."""
import os, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
U=os.path.expanduser('~/UnityProjects/ARG2026/Assets/ARG2026/')
FONDO=U+'Scenes/Visuals/CasaPadresCristianFrente/frente-casa-sin-camioneta-con-sombra.png'
OUT=U+'Efectos/CasaPadresCristianFrente/'
AQUI=os.path.dirname(os.path.abspath(__file__))
im=np.asarray(Image.open(FONDO).convert('RGB')).astype(float); R,G,B=im[...,0],im[...,1],im[...,2]
H,W=R.shape; yy,xx=np.mgrid[0:H,0:W]; lum=(R+G+B)/3
# ---- máscara del cielo: azul verdoso o naranja del atardecer, arriba del horizonte y fuera de la casa ----
s=(((B-R>18)&(B>G-10)&(lum>38))|((R>120)&(R-B>50)&(R>G+25)))&(yy<400)
techo=24+(xx-147)*(123/773)                      # borde de arriba de la casa (en perspectiva)
s&=~((xx>=40)&(xx<=935)&(yy>np.where(xx<147,24+(147-xx)*0.8,techo)))
s&=~((xx>=335)&(xx<=440)&(yy<62))                # tanque de agua
m=Image.fromarray((s*255).astype(np.uint8))
m=m.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))
sky=np.asarray(m.filter(ImageFilter.GaussianBlur(0.8))).astype(float)/255
# ---- color del cielo por fila ----
fila=np.zeros((400,3))
for y in range(400):
    w=sky[y]>0.9
    fila[y]=im[y][w].mean(0) if w.sum()>20 else (fila[y-1] if y else np.array([40,85,90]))
k=np.ones(25)/25; fila=np.stack([np.convolve(np.pad(fila[:,c],12,mode='edge'),k,'valid') for c in range(3)],1)

def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def difundir(img,m):
    out=img.copy(); mm=m.astype(float)
    for r in (3,6,12,24,48,96):
        num=np.dstack([np.asarray(Image.fromarray(np.clip(out[...,c]*mm,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(float) for c in range(3)])
        den=np.asarray(Image.fromarray((mm*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
        lleno=num/np.maximum(den[...,None],1e-3)/1.0
        nuevo=(mm<0.5)&(den>0.05)
        out[nuevo]=lleno[nuevo]; mm=np.maximum(mm,nuevo.astype(float))
    return out
# ---- placa del cielo pintado (sin árboles ni casa) para que el cielo mismo corra despacio ----
HS=420
lumHS=im[:HS].mean(-1); base=(sky[:HS]>0.85)
med=np.array([np.median(lumHS[y][base[y]]) if base[y].sum()>20 else 80 for y in range(HS)])
RH,BH=im[:HS,:,0],im[:HS,:,2]
limpio=base&(lumHS>np.minimum(med[:,None]*0.72,med[:,None]-12))&(RH-BH<25)   # fuera hojas, manchas oscuras y el naranja del horizonte
limpio=np.asarray(Image.fromarray((limpio*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(3))).astype(float)>127
src=difundir(im[:HS].copy(), limpio)
# hacerla periódica: fundir los últimos 360 px con los primeros
F=360; t=np.linspace(0,1,F)[None,:,None]
per=src[:, :W-F].copy(); per[:, :F]=src[:, W-F:]*(1-t)+src[:, :F]*t
Wp=per.shape[1]
yy2=np.arange(HS)[:,None]; alfa=np.repeat(1-ss(150,230,yy2),Wp,1)   # abajo (rayas del relleno) se funde con el cielo base
tile=np.dstack([np.tile(per,(1,3,1)),np.tile(alfa,(1,3))*255]).astype(np.uint8)
Image.fromarray(tile,'RGBA').save(OUT+'cielo_pintado.png')
open(OUT+'cielo_pintado.txt','w').write(str(Wp))


# ---- franja del horizonte: parches limpios de nubes naranjas (ramas rellenadas por difusión), en mosaico ----
Y0,Y1=196,396
def parche(x0,x1,flip):
    cl=im[Y0:Y1,x0:x1]; m=(sky[Y0:Y1,x0:x1]>0.85)&(cl.mean(-1)>78)
    m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.MinFilter(3))).astype(float)>127
    t=difundir(cl.copy(), m)
    return t[:,::-1] if flip else t
partes=[parche(1590,1672,False),parche(1395,1455,False),parche(1590,1672,True),parche(1395,1455,True)]
FX=16; banda=partes[0]
for q in partes[1:]+[partes[0]]:
    t=np.linspace(0,1,FX)[None,:,None]; mezcla=banda[:,-FX:]*(1-t)+q[:,:FX]*t
    banda=np.concatenate([banda[:,:-FX],mezcla,q[:,FX:]],1)
banda=banda[:,:-(partes[0].shape[1]-FX)]          # el último parche repetido cierra el bucle
Lh4=(banda.shape[1]//4)*4; banda=banda[:,:Lh4]
yb=np.arange(Y0,Y1)[:,None]; ab=np.repeat(0.6*ss(196,246,yb)*(1-ss(345,368,yb)),Lh4,1)
reps=int(np.ceil((1444+Lh4)/Lh4))+1
Image.fromarray(np.dstack([np.tile(banda,(1,reps,1)),np.tile(ab,(1,reps))*255]).astype(np.uint8),'RGBA').save(OUT+'horizonte.png')

# ---- nubecitas del horizonte (pasan muy lento por detrás de los árboles) ----
def nubecita(nombre,w,h,cuerpo,borde,semilla):
    r=np.random.default_rng(semilla); yy3,xx3=np.mgrid[0:h,0:w]
    env=np.clip(1-(((xx3-w/2)/(w*0.46))**2+((yy3-h*0.58)/(h*0.42))**2),0,1)**0.6
    n=np.zeros((h,w))
    for o,amp in ((6,1),(12,0.5),(24,0.25)):
        g=r.random((h//max(2,h//o)+2, o+2)); gi=np.asarray(Image.fromarray((g*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(float)/255; n+=amp*gi
    n/=1.75; a=ss(0.38,0.62,n*env+env*0.35)
    a=np.asarray(Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))).astype(float)/255
    lit=np.clip((h*0.62-yy3)/(h*0.6),0,1)[...,None]          # arriba más iluminada
    col=np.array(cuerpo)*(1-lit*0.55)+np.array(borde)*lit*0.55
    Image.fromarray(np.dstack([col,a*255]).astype(np.uint8),'RGBA').save(OUT+nombre)
NUBECITAS=[('nubecita_1.png',152,28,(92,82,100),(236,138,88),3, 352,300,0.00),
           ('nubecita_2.png',112,20,(236,142,92),(250,190,140),5, 286,300,0.27),
           ('nubecita_3.png',176,32,(84,78,96),(228,128,82),8, 330,300,0.55),
           ('nubecita_4.png',96,16,(240,150,98),(252,200,150),9, 262,300,0.8)]
for n,w,h,c,b,sd,_,_,_ in NUBECITAS: nubecita(n,w,h,c,b,sd)
# ---- copas de los árboles del fondo, una pieza por árbol ----
CX0,CY0,CX1,CY1=900,0,1672,332
crown=(1-sky)*(xx>=935)*(yy<CY1)
vw=1-ss(236,300,yy)                       # los troncos quedan quietos
centros=[(965,1.0),(1045,1.0),(1125,1.0),(1200,1.0),(1275,1.0),(1420,1.6),(1580,1.6)]
cx=np.array([c for c,_ in centros]); dueno=np.argmin(np.abs(xx[...,None]-cx[None,None,:]),-1)
fuerte=(crown>0.5)&(vw>=0.999)
quitar=np.zeros_like(crown)
copas=[]
for i,(c,amp) in enumerate(centros):
    reg=Image.fromarray(((dueno==i)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7))   # 3 px de solapamiento
    reg=np.asarray(reg).astype(float)/255
    a=crown*vw*reg
    if i<len(centros)-1: pass
    pieza=np.dstack([im,a*255])[CY0:CY1,CX0:CX1].astype(np.uint8)
    Image.fromarray(pieza,'RGBA').save(OUT+f'copa_{i+1}.png'); copas.append(amp)
quitar=fuerte.astype(float)
rgba=np.dstack([im,(1-sky)*(1-quitar)*255]).astype(np.uint8); Image.fromarray(rgba,'RGBA').save(OUT+'frente_sin_cielo.png')
# ---- bichitos ----
B=np.zeros((5,5)); B[2,2]=1; B[1,2]=B[3,2]=B[2,1]=B[2,3]=0.45; B[1,1]=B[1,3]=B[3,1]=B[3,3]=0.12
Image.fromarray(np.dstack([np.full((5,5,3),[255,238,196]),B*255]).astype(np.uint8),'RGBA').save(OUT+'bichito.png')

# ---- ruido periódico en x (período = ancho del fondo) ----
rng=np.random.default_rng(7)
def ruido(cx,cy,w=W,h=400):
    g=rng.random((cy+2,cx)); x=np.linspace(0,cx,w,endpoint=False); y=np.linspace(0,cy,h)
    x0=np.floor(x).astype(int); y0=np.floor(y).astype(int); fx=x-x0; fy=y-y0
    fx=fx*fx*(3-2*fx); fy=fy*fy*(3-2*fy); x1=(x0+1)%cx
    a=g[y0][:,x0]; b=g[y0][:,x1]; c=g[y0+1][:,x0]; d=g[y0+1][:,x1]
    return (a*(1-fx)+b*fx)*(1-fy[:,None])+(c*(1-fx)+d*fx)*fy[:,None]
def fbm(cx,cy,oct=5):
    t=0; amp=1; tot=0
    for o in range(oct): t+=amp*ruido(cx*2**o,cy*2**o); tot+=amp; amp*=0.5
    return t/tot
y=np.arange(400)[:,None]
def capa(nombre,cx,cy,umbral,amax,env,color):
    n=fbm(cx,cy); a=ss(umbral,umbral+0.22,n)*amax*env
    col=np.repeat(color[:,None,:],W,1)
    t=np.dstack([np.tile(col,(1,2,1)),np.tile(a,(1,2))*255]).astype(np.uint8)
    Image.fromarray(t,'RGBA').filter(ImageFilter.GaussianBlur(1.2)).save(OUT+nombre)
capa('nubes_altas.png',5,9,0.5,0.6,1-ss(170,330,y),np.clip(fila*0.68,0,255))
capa('nubes_bajas.png',7,12,0.53,0.5,ss(150,250,y)*(1-ss(345,392,y)),np.clip(fila*1.12+np.array([22,8,0]),0,255))
# ---- pájaro: 3 cuadros (alas arriba, planeo, alas abajo), 16x8 ----
def pajaro(alas):
    S=4; c=Image.new('L',(16*S,8*S),0); d=ImageDraw.Draw(c); cx,cy=8*S,4*S
    pts={'arriba':[(1,0.5),(4,3),(8,4.6),(12,3),(15,0.5)],'medio':[(1,3.2),(4,3.6),(8,4.6),(12,3.6),(15,3.2)],'abajo':[(2,6.5),(5,5.2),(8,4.4),(11,5.2),(14,6.5)]}[alas]
    d.line([(x*S,y*S) for x,y in pts],fill=255,width=int(1.3*S)); d.ellipse([cx-1.4*S,cy-0.6*S,cx+1.4*S,cy+1.2*S],fill=255)
    a=np.asarray(c.resize((16,8),Image.LANCZOS)).astype(float)
    Image.fromarray(np.dstack([np.full((8,16,3),[24,22,26]),a]).astype(np.uint8),'RGBA').save(OUT+'pajaro_'+alas+'.png')
for a in ('arriba','medio','abajo'): pajaro(a)
# ---- recorridos de los pájaros (bucle de 97 s; posiciones en píxeles del fondo) ----
T=97.0; random.seed(11)
pasadas=[ # (inicio, duración, x0, x1, y0, y1, cantidad, escala) — cámara: x 18..1462, y 70..882; cielo abierto sobre todo en y 72..115
 (8,22,1500,-60,100,86,3,0.85),     # bandada que cruza por arriba del techo, de derecha a izquierda
 (37,12,1500,420,108,78,1,0.9),     # uno solo que sube en diagonal sobre los árboles
 (55,7,380,1500,80,96,2,0.8),       # una pareja rápida de izquierda a derecha
 (79,16,-60,1500,90,110,4,0.75)]
FUERA=(-120,-200)
aves=[]
for (t0,d,x0,x1,y0,y1,nb,esc) in pasadas:
    for b in range(nb):
        dx,dy=(b*random.uniform(16,26),random.uniform(-10,10)) if b else (0,0)
        sentido=1 if x1>x0 else -1
        lag=b*random.uniform(0.25,0.45); fase=random.random()
        px=[];py=[];spr=[]
        # fuera de pantalla hasta que arranca
        px+=[(0,FUERA[0])]; py+=[(0,FUERA[1])]
        ta=t0+lag; px+=[(ta-0.01,FUERA[0])]; py+=[(ta-0.01,FUERA[1])]
        n=int(d*6)
        for i in range(n+1):
            u=i/n; t=ta+u*d
            px.append((t,x0+(x1-x0)*u-sentido*dx)); py.append((t,y0+(y1-y0)*u+dy+3*math.sin(2*math.pi*(t/1.7+fase))))
        px+=[(ta+d+0.01,FUERA[0]),(T,FUERA[0])]; py+=[(ta+d+0.01,FUERA[1]),(T,FUERA[1])]
        # aleteo: tandas de aletazos y planeos
        t=ta; ciclo=['arriba','medio','abajo','medio']; i=0
        while t<ta+d:
            if random.random()<0.25:
                spr.append((t,'medio')); t+=random.uniform(0.6,1.4)
            else:
                for _ in range(random.randint(3,7)):
                    spr.append((t,ciclo[i%4])); i+=1; t+=random.uniform(0.07,0.1)
        spr.append((t,'medio'))
        aves.append(dict(px=px,py=py,spr=spr,esc=esc*(1 if sentido<0 else -1)))

def copa_k(i,amp,T=60.0):
    rnd=random.Random(100+i); p1=rnd.choice([4,5,6]); p2=rnd.choice([10,12,15]); f1=rnd.random()*6.28; f2=rnd.random()*6.28
    X=[];Y=[]
    for k in range(int(T*10)+1):
        t=k/10; rafaga=0.65+0.35*math.sin(2*math.pi*t/30+i*0.7)
        dx=amp*rafaga*(1.3*math.sin(2*math.pi*t/p1+f1)+0.5*math.sin(2*math.pi*t/p2+f2))
        dy=0.25*amp*math.sin(2*math.pi*t/p1*2+f1)
        X+=[t,(CX0+(CX1-CX0)/2+dx)]; Y+=[t,(CY0+(CY1-CY0)/2+dy)]
    return X,Y
LAMPX,LAMPY=560,300
def bicho_k(i,T=30.0):
    rnd=random.Random(200+i); r=rnd.uniform(8,30); a1=rnd.choice([2,3,5]); a2=rnd.choice([3,4,6]); f=rnd.random()*6.28
    X=[];Y=[];A=[]; jx=jy=0
    for k in range(int(T*15)+1):
        t=k/15
        jx=0.8*jx+rnd.uniform(-1.2,1.2); jy=0.8*jy+rnd.uniform(-1.2,1.2)
        if k>int(T*15)-20: jx*=0.7; jy*=0.7
        x=LAMPX+r*math.sin(2*math.pi*a1*t/T+f)+jx*2; y=LAMPY-6+0.7*r*math.sin(2*math.pi*a2*t/T+f*1.3)+jy*2
        X+=[t,x]; Y+=[t,y]; A+=[t,0.55+0.4*abs(math.sin(2*math.pi*t*rnd.uniform(0.8,2.2)+f))]
    return X,Y,A

# ---- escribir el .cs ----
def f(v): return str(float(round(v,4)))+'f'
bloques=[]
for i,a in enumerate(aves):
    X=','.join(f(t)+','+f(-7.40+x/100) for t,x in a['px']); Y=','.join(f(t)+','+f(4.56-y/100) for t,y in a['py'])
    S=','.join(f(t) for t,_ in a['spr']); N=','.join(str(['arriba','medio','abajo'].index(n)) for _,n in a['spr'])
    bloques.append(f'aves.Add(("Pajaro {i+1}",{f(a["esc"])},new float[]{{{X}}},new float[]{{{Y}}},new float[]{{{S}}},new int[]{{{N}}}));')
src=open(os.path.join(AQUI,'casa_padres_cielo.cs.tpl')).read().replace('/*ANCHO_PLACA*/',str(Wp)+'f').replace('/*AVES*/','\n'.join(bloques))

cop=[]
for i,amp in enumerate(copas):
    X,Y=copa_k(i,amp)
    Xw=','.join(f(X[j])+','+f(-7.40+X[j+1]/100) for j in range(0,len(X),2)); Yw=','.join(f(Y[j])+','+f(4.555-Y[j+1]/100) for j in range(0,len(Y),2))
    cop.append(f'copas.Add(("Copa {i+1}","copa_{i+1}",new float[]{{{Xw}}},new float[]{{{Yw}}}));')
bic=[]
for i in range(7):
    X,Y,A=bicho_k(i)
    Xw=','.join(f(X[j])+','+f(-7.40+X[j+1]/100) for j in range(0,len(X),2)); Yw=','.join(f(Y[j])+','+f(4.555-Y[j+1]/100) for j in range(0,len(Y),2)); Aw=','.join(f(A[j])+','+f(A[j+1]) for j in range(0,len(A),2))
    bic.append(f'bichos.Add(("Bichito {i+1}",new float[]{{{Xw}}},new float[]{{{Yw}}},new float[]{{{Aw}}}));')
src=src.replace('/*COPAS*/','\n'.join(cop)).replace('/*BICHOS*/','\n'.join(bic)).replace('/*ANCHO_HORIZ*/',str(Lh4)+'f')

nub=[]
for (n,w,h,c,b,sd,ypx,T,fase) in NUBECITAS:
    xa,xb=1560+w/2,860-w/2; te=T*(1-fase)
    xph=xa+(xb-xa)*fase
    keys=[(0,xph),(te-0.01,xb),(te,xa),(T,xph)] if fase>0 else [(0,xa),(T,xb)]
    Xw=','.join(f(t)+','+f(-7.40+x/100) for t,x in keys)
    nub.append(f'nubecitas.Add(("Nubecita {len(nub)+1}","{n[:-4]}",new float[]{{{Xw}}},{f(4.555-ypx/100)}));')
src=src.replace('/*NUBECITAS*/','\n'.join(nub))
open(os.path.join(AQUI,'casa_padres_cielo.cs'),'w').write(src)
print('ok aves',len(aves))

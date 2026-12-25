from PIL import Image,ImageDraw,ImageFilter; import numpy as np,os
P=os.path.expanduser('~/PycharmProjects/arg-studio/output/ui/menu_mixer/'); O=P+'sprites/'; os.makedirs(O,exist_ok=True)
def m4(im):
    w,h=[(x+3)//4*4 for x in im.size]; n=Image.new('RGBA',(w,h)); n.paste(im,((w-im.width)//2,(h-im.height)//2)); return n
def sv(im,n): m4(im).save(O+n+'.png'); print(n,m4(im).size)
c=Image.open('consola.png').convert('RGBA').crop((44,32,2004,1113)); c=c.resize((1580,872),Image.LANCZOS); sv(c,'mixer-consola')
z=Image.open('piezas.png').convert('RGBA'); a=np.array(z); a[a[...,3]<16]=0; z=Image.fromarray(a)
for n,b in dict(cinta=(58,246,647,433),fader=(722,176,968,478),**{'fader-rojo':(1095,176,1340,478),'boton':(1451,231,1663,445),'boton-on':(1756,229,1975,446),'parlante':(45,592,454,1005),'pantalla':(503,642,1061,975),'boton-menu':(1118,725,1417,917),'boton-menu-on':(1470,726,1770,918),'perilla':(1818,725,2014,923)}).items(): sv(z.crop(b),'mixer-'+n)
# amplificador: sin reverb y sin aguja pintada
A=np.array(Image.open(P+'fuente/amp_sin_reverb.png').convert('RGBA')).astype(float)
H0=A[68:248,1480:1840].copy(); H=H0.copy()
lum=H0[...,:3].mean(-1)
for y in range(61,163):
    t=(y-62)/(231-130); cx=103+(162-103)*t; l,r=int(cx-13),int(cx+13)
    r=min(r,154) if 104<y<134 else r
    ok=lambda X:[H0[y,x] for x in X if lum[y,x]>150]
    Ls=ok(range(l-14,l)); Rs=ok(range(r,r+14))
    if not Ls: Ls=Rs
    if not Rs: Rs=Ls
    if not Ls: continue
    L=np.median(Ls,0); R=np.median(Rs,0); rng=np.random.default_rng(y)
    for x in range(l,r):
        k=(x-l)/(r-l); H[y,x]=L*(1-k)+R*k; H[y,x,:3]+=rng.normal(0,2.2)
B=Image.fromarray(H.clip(0,255).astype('uint8')).resize((1440,720),Image.LANCZOS); d=ImageDraw.Draw(B); K=(46,33,22,255); q=4/3
import math
# arco: circunferencia por tres puntos de lo que quedo sano (vista x3)
def circ(a,b,c):
    (ax,ay),(bx,by),(cx,cy)=a,b,c; D=2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux=((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/D
    uy=((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/D
    return ux,uy,math.hypot(ax-ux,ay-uy)
ux,uy,R=circ((190,297),(430,226),(524,220))
pts=[(x*q,(uy-math.sqrt(R*R-(x-ux)**2))*q) for x in range(236,424,4)]
d.line(pts,fill=K,width=11)
yt=uy-math.sqrt(R*R-(312-ux)**2); d.line([(312*q,(yt+3)*q),(297*q,(yt-42)*q)],fill=K,width=15)
d.ellipse(((542-72)*q,452*q,(542+72)*q,560*q),fill=(24,18,14,255))
B=B.resize((360,180),Image.LANCZOS); N=np.array(B).astype(float)
A[68+55:68+164,1480+75:1480+215]=N[55:164,75:215]
A=Image.fromarray(A.clip(0,255).astype('uint8')); A.save(O+'amplificador-hud-menu.png')
v=A.crop((1480,68,1840,248)); sv(v,'mixer-vu')
v.resize((1080,540)).convert('RGB').save('vu_v.png')
Image.open(P+'fuente/amp.png').crop((1480,68,1840,248)).resize((1080,540)).convert('RGB').save('vu_o.png')
S=4
n=Image.new('RGBA',(8*S,112*S)); d=ImageDraw.Draw(n); d.polygon([(2.4*S,112*S),(5.6*S,112*S),(4.6*S,0),(3.4*S,0)],fill=(32,24,20,255)); sv(n.resize((16,224),Image.LANCZOS),'vu-aguja')
g=Image.new('RGBA',(128,128)); ImageDraw.Draw(g).ellipse((36,36,92,92),fill=(255,255,255,255)); h=g.filter(ImageFilter.GaussianBlur(12)); h.putalpha(h.getchannel('A').point(lambda x:x//2)); h.alpha_composite(g); sv(h.resize((32,32),Image.LANCZOS),'mixer-led')
b=Image.new('RGBA',(432,240)); d=ImageDraw.Draw(b); d.line([(8,232),(8,28),(28,8),(404,8),(424,28),(424,232)],fill=(74,190,96,255),width=12,joint='curve'); sv(b.resize((216,120),Image.LANCZOS),'mixer-marca')
s=Image.new('RGBA',(64,256)); ImageDraw.Draw(s).rounded_rectangle((0,0,63,255),32,fill=(70,66,60,255)); ImageDraw.Draw(s).rounded_rectangle((8,8,55,247),24,fill=(4,4,5,255)); sv(s.resize((16,64),Image.LANCZOS),'mixer-ranura')

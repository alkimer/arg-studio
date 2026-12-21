"""Tono de piel natural para la cara de cine aprobada. Solo color, el dibujo no cambia."""
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from skimage.color import rgb2lab, lab2rgb
from scipy.ndimage import gaussian_filter
R=Path(__file__).resolve().parents[2]
SRC=R/'doce_oyentes/arte/C-CINE/01B-Cristian-44-B2-frente-tres-cuartos-perfil-v01.png'
OUT=R/'mashup/arte/cristian-cine'
im=np.asarray(Image.open(SRC).convert('RGB'))/255.
lab=rgb2lab(im); L,a,b=[lab[...,i] for i in range(3)]
C=np.hypot(a,b); h=np.degrees(np.arctan2(b,a))
# peso: naranjas (tono 20 a 90 grados) con croma; deja el fondo verde azulado
w=np.clip((C-6)/10,0,1)*np.clip((h-10)/15,0,1)*np.clip((100-h)/15,0,1)
w=gaussian_filter(w,1.2)
# pelo: zonas a mano, en pixeles de la comparativa v01 (escala 1652/1942, franja de 51)
P=[[(90,40),(440,40),(440,230),(400,200),(290,170),(250,230),(225,300),(225,350),(190,345),(180,410),(90,410)],
   [(600,40),(970,40),(970,200),(860,200),(835,250),(800,310),(790,355),(745,350),(715,370),(710,440),(600,440)],
   [(1150,40),(1520,40),(1520,215),(1450,230),(1420,300),(1400,350),(1340,345),(1320,370),(1310,480),(1150,480)]]
mk=Image.new('L',(im.shape[1],im.shape[0])); dm=ImageDraw.Draw(mk)
for p in P: dm.polygon([(x*1942/1652,(y-51)*1942/1652) for x,y in p],fill=255)
pelo=gaussian_filter(np.asarray(mk)/255.,4)*w
def version(croma,giro,luz):
    k=1-(1-croma)*w; k=k*(1-pelo)+.42*pelo
    h2=np.radians(h+giro*w); c2=C*k
    l2=(L+luz*w*np.clip(L/50,0,1))*(1-pelo)+(L*.62+5)*pelo
    return np.clip(lab2rgb(np.dstack([l2,c2*np.cos(h2),c2*np.sin(h2)])),0,1)
V={'C-natural-calida':version(.70,0,4),'D-natural-suave':version(.58,0,5)}
piel=(w>.8)&(L>40)&(L<72)
m=lambda x:[round(float(v)) for v in (x[piel].mean(0)*255)]
print('piel original',m(im))
H,W=im.shape[:2]; hoja=Image.new('RGB',(W,(H+60)*3),'#111'); d=ImageDraw.Draw(hoja)
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',38)
for i,(n,x) in enumerate([('ORIGINAL',im)]+list(V.items())):
    p=Image.fromarray((x*255).round().astype('uint8'))
    if i: p.save(OUT/f'Cristian-cine-44-tono-{n}-v02.png'); print(n,m(x))
    hoja.paste(p,(0,i*(H+60)+60)); d.text((20,i*(H+60)+8),n.replace('-',' · ').upper(),font=F,fill='#ffd400')
hoja.save(OUT/'comparativa-tono-v02.jpg',quality=92)

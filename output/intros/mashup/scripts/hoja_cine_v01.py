"""Hoja definitiva de Cristian de cine: frente y perfil en tono C, tres cuartos A a la misma escala."""
import numpy as np
from pathlib import Path
from PIL import Image
from skimage.color import rgb2lab, lab2rgb
from scipy.ndimage import gaussian_filter
D=Path(__file__).resolve().parents[1]/'arte/cristian-cine'
s=Image.open(D/'Cristian-cine-44-tono-C-natural-calida-v02.png').convert('RGB')
a=Image.open(D/'tres-cuartos-v01/Cristian-cine-44-tres-cuartos-v01-a.png').convert('RGB')
k=546/813; a=a.resize((round(1024*k),round(1536*k)),Image.LANCZOS)
y=round(865*k)-560; a=a.crop((0,y,a.width,y+809))
# fondo de la A al color del fondo de la hoja
L=rgb2lab(np.asarray(a)/255.); ref=rgb2lab(np.asarray(s.crop((0,0,90,200)))/255.).reshape(-1,3).mean(0)
m=gaussian_filter(((L[...,2]<-1)&(L[...,0]<32)).astype(float),1.5)[...,None]
L=L+m*(ref-L[:200,:90].reshape(-1,3).mean(0)); a=Image.fromarray((np.clip(lab2rgb(L),0,1)*255).round().astype('uint8'))
f=s.crop((0,0,650,809)); p=s.crop((1312,0,1942,809))
o=Image.new('RGB',(f.width+a.width+p.width+40,809),'#808080')
x=0
for q in (f,a,p): o.paste(q,(x,0)); x+=q.width+20
o.save(D/'Cristian-cine-44-hoja-definitiva-v01.png'); print(o.size)

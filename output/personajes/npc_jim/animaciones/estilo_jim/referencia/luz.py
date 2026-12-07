# Corrección de luz de Jim nuevo hacia la luz cálida de la escena: LUT por canal que lleva los cuantiles
# del Jim nuevo a los del Jim viejo (que salió del cuadro de la escena), mezclada al FUERZA.
import sys, numpy as np, json
from PIL import Image
P='/Users/marcoustarroz/PycharmProjects/arg-studio/output/personajes/npc_jim/animaciones/'
FUERZA=float(sys.argv[1]) if len(sys.argv)>1 else 0.8
def px(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(float); return a[a[...,3]>250][:,:3]
o=px(P+'referencia/jim_mira_cristian_00.png'); n=px(P+'estilo_jim/referencia/jim_mira_cristian_00.png')
q=np.linspace(0,100,41); lut=np.zeros((3,256))
for c in range(3):
    qn=np.percentile(n[:,c],q); qo=np.percentile(o[:,c],q)
    qn=np.maximum.accumulate(qn+np.arange(len(qn))*1e-3)
    m=np.interp(np.arange(256),qn,qo); lut[c]=np.clip(np.arange(256)*(1-FUERZA)+m*FUERZA,0,255)
np.save(P+'estilo_jim/referencia/lut_luz_escena.npy',lut)
def aplicar(im):
    a=np.asarray(im.convert('RGBA')).copy()
    for c in range(3): a[...,c]=lut[c][a[...,c]].round().astype('uint8')
    return Image.fromarray(a,'RGBA')
if __name__=='__main__' and len(sys.argv)>2:
    for f in sys.argv[2:]: aplicar(Image.open(f)).save(f.replace('.png','_luz.png'))

import cv2, numpy as np, json
from PIL import Image
D='/Users/marcoustarroz/PycharmProjects/arg-studio/output/ui/rueda-acciones/'
T=json.load(open('transform.json')); T['mirar-inactivo']=T['mirar-activo']
base=Image.open(D+'rueda-punk-sin-texto.png').convert('RGBA'); N=base.size[0]
V=['mirar','examinar','usar','empujar','hablar','agarrar']
def warp(v,s):
    im=cv2.imread(D+f'punk-estados/{v}-{s}.png',cv2.IMREAD_UNCHANGED)
    w=cv2.warpAffine(im,np.array(T[f'{v}-{s}']),(N,N),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    return Image.fromarray(cv2.cvtColor(w,cv2.COLOR_BGRA2RGBA))
W={(v,s):warp(v,s) for v in V for s in ['activo','inactivo']}
import pickle; pickle.dump({k:np.array(x) for k,x in W.items()},open('warped.pkl','wb'))
def comp(activo=None):
    c=base.copy()
    for v in V: c.alpha_composite(W[(v,'activo' if v==activo else 'inactivo')])
    return c
comp().resize((600,600)).save('todos_inactivos.png')
comp('usar').resize((600,600)).save('usar_activo.png')

import pickle, json, os, numpy as np
from PIL import Image, ImageEnhance
D='/Users/marcoustarroz/PycharmProjects/arg-studio/output/ui/rueda-acciones/'
OUT='piezas'; os.makedirs(OUT,exist_ok=True)
W=pickle.load(open('warped.pkl','rb'))
base=np.array(Image.open(D+'rueda-punk-sin-texto.png').convert('RGBA')).astype(float)
N=base.shape[0]; CX,CY=621.5,629.5; HUB=114
V=['mirar','examinar','usar','empujar','hablar','agarrar']
LIM=[-34,34,90,146,214,270,326]          # divisiones de la rueda, grados desde arriba en sentido horario
yy,xx=np.mgrid[0:N,0:N]; r=np.hypot(xx-CX,yy-CY)
ang=(np.degrees(np.arctan2(xx-CX,-(yy-CY)))+34)%360-34
sector={v:(ang>=LIM[i])&(ang<LIM[i+1]) for i,v in enumerate(V)}
cover=np.max([W[(v,'inactivo')][:,:,3] for v in V],axis=0)
dentro=r<560
# rojo de fondo de los activos
act=W[('agarrar','activo')].astype(float); m=(act[:,:,0]>150)&(act[:,:,1]<80)&(act[:,:,3]>250)
ROJO=np.median(act[m][:,:3],axis=0); print('rojo',ROJO)
crema=np.median(base[(base[:,:,0]>200)&(base[:,:,1]>190)&(base[:,:,3]>250)][:,:3],axis=0)
lum=np.clip(base[:,:,:3].mean(2)/crema.mean(),0,1)
base_rojo=base.copy(); base_rojo[:,:,:3]=lum[:,:,None]*ROJO
capas={}
for v in V:
    rel=sector[v]&dentro&(r>=HUB-6)&((cover<200)|((v=='agarrar')&(r<215)))
    for s in ['activo','inactivo']:
        c=W[(v,s)].astype(float).copy()
        src=base_rojo if s=='activo' else base
        c[rel]=src[rel]; c[rel,3]=255
        c[r<HUB-6,3]=0                     # el centro es del botón X
        capas[(v,s)]=c
# hub: disco central de la rueda original
hub=base.copy(); hub[:,:,3]=np.clip((HUB+2-r)/3,0,1)*255*(base[:,:,3]/255)
K=1024/N; meta={'lienzo':1024,'piezas':{}}
def guardar(nombre,arr,bbox):
    x0,y0,x1,y1=bbox
    im=Image.fromarray(arr.clip(0,255).astype(np.uint8)).crop(bbox)
    w=int(round((x1-x0)*K)); h=int(round((y1-y0)*K)); w4=(w+3)//4*4; h4=(h+3)//4*4
    im=im.resize((w4,h4),Image.LANCZOS); im.save(f'{OUT}/{nombre}.png')
    meta['piezas'][nombre]={'x':x0*K,'y':y0*K,'w':w4,'h':h4}
for v in V:
    a=np.maximum(capas[(v,'activo')][:,:,3],capas[(v,'inactivo')][:,:,3])
    ys,xs=np.where(a>8); bbox=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    guardar(f'{v}-activo',capas[(v,'activo')],bbox)
    guardar(f'{v}-inactivo',capas[(v,'inactivo')],bbox)
    ina=Image.fromarray(capas[(v,'inactivo')].clip(0,255).astype(np.uint8))
    rgb=ImageEnhance.Brightness(ImageEnhance.Color(ina.convert('RGB')).enhance(0.15)).enhance(0.45)
    dis=np.array(rgb.convert('RGBA')).astype(float); dis[:,:,3]=capas[(v,'inactivo')][:,:,3]
    guardar(f'{v}-deshabilitado',dis,bbox)
ys,xs=np.where(hub[:,:,3]>8); guardar('centro-cerrar',hub,(xs.min(),ys.min(),xs.max()+1,ys.max()+1))
json.dump(meta,open(f'{OUT}/rueda.json','w'),indent=1)
# vista previa en 1024
def prev(estados,nombre):
    c=Image.new('RGBA',(1024,1024),(70,70,70,255))
    for v in V:
        p=meta['piezas'][f'{v}-{estados.get(v,"inactivo")}']; c.alpha_composite(Image.open(f'{OUT}/{v}-{estados.get(v,"inactivo")}.png'),(int(round(p['x'])),int(round(p['y']))))
    p=meta['piezas']['centro-cerrar']; c.alpha_composite(Image.open(f'{OUT}/centro-cerrar.png'),(int(round(p['x'])),int(round(p['y']))))
    c.resize((600,600)).save(nombre)
prev({},'prev_inactiva.png'); prev({'agarrar':'activo','usar':'deshabilitado','examinar':'deshabilitado'},'prev_mix.png')

import sys,cv2,numpy as np
sys.path.insert(0,'output/intros/doce_oyentes/scripts')
S=sys.argv[1]
import b10_04c_v01 as b
import b12_04c_v01 as c
o=[]
o.append(b.frame(170));o.append(c.frame(20))
x,y,w0=904,470,560;d,k=b.fondo(x,y,w0,5)
f,a=b.lean(*b.wipi(100),0);b.put.ax,b.put.ay,b.put.foot=962,1012,115;b.put(d,f,a,945,312*k,(1184-x)*k,(845-y)*k,b.WT,rim=.5)
v=1-.30*(((b.X-960)/(1920*.72))**2+((b.Y-540)/(1080*.8))**2);i=np.clip(d*v[...,None],0,255).astype(np.uint8)
cv2.imwrite(S+'/wi/wipi_base.png',i);o.append(i)
o=[cv2.resize(np.clip(q,0,255).astype(np.uint8),(960,540),interpolation=cv2.INTER_AREA) for q in o]
cv2.imwrite(S+'/wi/op.png',np.vstack([np.hstack(o[:2]),np.hstack([o[2],o[2]*0])]))

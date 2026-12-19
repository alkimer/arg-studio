"""G5, G6 y G7 v01. Pista de Wipi, taller de Jim e iglesia de noche: capturas reales de Unity en 4K, 2 s cada una. Sin costo.
Desde la intro: /opt/anaconda3/bin/python3 scripts/g5g7_05_v01.py"""
import csv,json,os,subprocess as sp
from pathlib import Path
import cv2,numpy as np
os.chdir(Path(__file__).resolve().parents[1])
import g2_05_v01 as g
import g3g4_05_v01 as h
W,H,S=g.W,g.H,g.S;OUT=Path('revisiones/05-G5-G7-v01');R=Path('revisiones')
VOZ=Path.home()/'Documents/BlenderProjects/intro_media/gameplay/VOZ_CRISTIAN_rocknroll_t5.wav'
B10=h.B10;B11=R/'04C-B11-v01/04C-B11-Afiche-v01.mp4'
NA,CLIC=22,26;FA=8   # G5: 22 cuadros del menu (clic incluido) y 26 de la nube
def toma(f,a,n,c0,c1,cur=None):
 p=sp.Popen(['ffmpeg','-v','error','-i',str(g.CAP/f),'-vf',f'select=between(n\\,{a}\\,{a+n-1}),scale=in_color_matrix=bt709,format=bgr24','-fps_mode','passthrough','-f','rawvideo','-'],stdout=sp.PIPE);r=[]
 for i in range(n):
  b=p.stdout.read(3840*2160*3);assert len(b)==3840*2160*3;m=np.frombuffer(b,np.uint8).reshape(2160,3840,3)
  x,y,w=[u+(v-u)*i/(n-1) for u,v in zip(c0,c1)];k=W/w;assert x>=0 and y>=0 and x+w<=3840.01 and y+w*9/16<=2160.01
  d=cv2.warpAffine(m,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_AREA if k<.7 else cv2.INTER_CUBIC)
  if cur:   # cursor agrandado con aro, igual que en G2
   q=a+i;u=tuple(int(v*8) for v in ((cur[q][0]-x)*k,(cur[q][1]-y)*k));age=q-CLIC;rr=11 if 0<=age<3 else 15
   cv2.circle(d,u,(rr+4)*8,(18,18,18),-1,cv2.LINE_AA,3);cv2.circle(d,u,rr*8,(240,250,255),-1,cv2.LINE_AA,3)
   if 0<=age<9:o=d.copy();cv2.circle(o,u,(18+6*age)*8,(60,170,255),5,cv2.LINE_AA,3);d=cv2.addWeighted(o,1-age/9,d,age/9,0)
  r.append(d)
 return r
def sonido():
 L=144*2000;lev=lambda a,db:a*10**(db/20)/np.sqrt(np.mean(a*a));m=np.zeros((L,2),np.float32)
 def loop(f,db,a,b):
  x=lev(g.read(g.AU/f),db);n=(b-a)*2000;x=np.tile(x,(n//len(x)+1,1))[:n].copy();x[:2400]*=np.linspace(0,1,2400)[:,None];x[-2400:]*=np.linspace(1,0,2400)[:,None];m[a*2000:b*2000]+=x
 loop('Ambiente/Living/fuego_living_crepitar_loop.wav',-40,0,48);loop('Ambiente/iglesia_exterior_grillos_loop.wav',-37,96,144)
 c=g.read(g.AU/'UI/rueda_click_f2_pmute.wav');i=(CLIC-FA)*2000;m[i:i+len(c)]+=c*.22/abs(c).max()
 # la cancion llega a B11 en el punto exacto donde B11 la toma; se mide contra su propio audio
 z=g.read(g.SONG,118);ref=g.read(B11)[:int(.8*S)].mean(1);zm=z.mean(1);n=len(zm)+len(ref);n=1<<int(np.ceil(np.log2(n)))
 cc=np.fft.irfft(np.fft.rfft(zm,n)*np.conj(np.fft.rfft(ref,n)),n)[:len(zm)-len(ref)];p=int(cc.argmax());seg=zm[p:p+len(ref)]
 gan=float(seg@ref/(seg@seg));corr=float(seg@ref/np.sqrt((seg@seg)*(ref@ref)));print('B11 toma la cancion en',118+p/S,'ganancia',gan,'parecido',corr);assert corr>.9
 mu=z[p-L:p]*gan;t=np.arange(L)/S;e=np.interp(t,[0,.25,.9,1.05,5.35,5.95],[0,.8,.8,.42,.42,1]);m+=(mu*e[:,None]).astype(np.float32)
 v=lev(g.read(VOZ),-17);j=24*2000;v=v[:L-j];m[j:j+len(v)]+=v
 x=abs(m);o=x>.7;print('pico',x.max(),'limitado %',o.mean()*100);m[o]=np.sign(m[o])*(.7+.2*np.tanh((x[o]-.7)/.2));return m
if __name__=='__main__':
 OUT.mkdir(exist_ok=True)
 (OUT/'ES.srt').write_text('1\n00:00:01,000 --> 00:00:03,200\nEl rock and roll nunca muere.\n\n2\n00:00:03,300 --> 00:00:05,700\nParece que yo tampoco.\n')
 cur={int(r[0]):(float(r[1]),2160-float(r[2])) for r in list(csv.reader(open(g.CAP/'G5-opciones-toma1.csv')))[1:]}
 m=sonido()
 a=toma('G5-opciones-toma1-4K.mp4',FA,NA,(0,420,2500),(0,440,2440),cur)+toma('G5-pista-toma1-4K.mp4',16,48-NA,(1790,1000,2050),(1830,1030,2005))
 b=toma('G6-jim-toma1-4K.mp4',10,48,(200,175,3000),(300,185,2840));c=toma('G7-iglesia-toma3-4K.mp4',50,48,(0,0,3840),(90,50.6,3750))
 g.write(OUT/'05-G5-Pista-v01.mp4',a,m[:96000]);g.write(OUT/'05-G6-Jim-v01.mp4',b,m[96000:192000]);g.write(OUT/'05-G7-Iglesia-v01.mp4',c,m[192000:]);g.write(OUT/'05-G5-G7-v01.mp4',a+b+c,m)
 def au(f,n):x=g.read(f)[:n*2000];return np.vstack([x,np.zeros((n*2000-len(x),2),np.float32)])
 p,q=h.cuadros(B10),h.cuadros(B11);g.write(OUT/'05-G5-G7-con-contexto-v01.mp4',p[-72:]+a+b+c+q,np.vstack([au(B10,216)[-72*2000:],m,au(B11,96)]))

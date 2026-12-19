"""Mezcla del corte 06: une el sonido de las tomas aprobadas, sin cambiar niveles. Suaviza 3 ms los empalmes donde el sonido salta.
Copia las tomas a media/corte06 para que el .blend use rutas relativas.
Desde la intro: /opt/anaconda3/bin/python3 scripts/mezcla06.py"""
import csv,json,os,shutil,subprocess as sp
from pathlib import Path
import numpy as np
from scipy.io import wavfile
os.chdir(Path(__file__).resolve().parents[1])
M=Path.home()/'Documents/BlenderProjects/intros/doce_oyentes/media/corte06';S=48000;N=2586
P={r['ID']:(int(r['Cuadro IN']),int(r['Cuadro OUT exclusivo']),r['Toma']) for r in csv.DictReader(open('Doce-Oyentes-07-Planos.csv',encoding='utf-8-sig')) if r['Estado']=='Aprobado'}
# las tomas encadenadas ya traen los planos siguientes: (archivo de, cuadro donde empieza ese archivo)
BASE={**{k:('B1',0) for k in 'B1 I1 B2 B3 B4 B5 I3 B6 I4'.split()},**{k:('B8',936) for k in 'B7 I5 B8'.split()},**{k:('B9',1152) for k in 'B9 I5B I6'.split()}}
plan=[];c=0
for k,(a,b,f) in P.items():
 assert a==c,(k,a,c);c=b;q,o=BASE.get(k,(k,a));plan.append(dict(id=k,a=a,b=b,src=a-o,archivo=P[q][2]))
assert c==N
M.mkdir(parents=True,exist_ok=True);mix=np.zeros((N*2000,2),np.float32)
for f in dict.fromkeys(p['archivo'] for p in plan):
 d=M/Path(f).name
 if not d.exists():shutil.copy2(f,d)
 assert d.stat().st_size==Path(f).stat().st_size
 t=[p for p in plan if p['archivo']==f];a,b,s=t[0]['a'],t[-1]['b'],t[0]['src']
 x=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac','2','-ar',str(S),'-f','f32le','-']),'<f4').reshape(-1,2)[s*2000:(s+b-a)*2000].copy()
 mix[a*2000:a*2000+len(x)]+=x
 r=20*np.log10(np.sqrt(np.mean(x*x))+1e-9);print(f"{a:5}-{b:5} {t[0]['id']}..{t[-1]['id']:4} rms {r:.1f} dB pico {abs(x).max():.2f}")
e=144
for i in sorted({p['a'] for p in plan if p['a']}):   # solo donde el sonido salta; si la voz o la musica siguen, no se toca
 i*=2000;j=abs(mix[i]-mix[i-1]).max();tip=np.percentile(abs(np.diff(mix[i-2400:i+2400],axis=0)).max(1),99)
 if j>max(.01,2*tip):mix[i-e:i]*=np.linspace(1,0,e)[:,None];mix[i:i+e]*=np.linspace(0,1,e)[:,None];print('salto suavizado en',i//2000,round(float(j),3))
for p in plan:p['archivo']=Path(p['archivo']).name
w=M/'mezcla06.wav';assert not w.exists(),w
wavfile.write(w,S,(np.clip(mix,-1,1)*8388607).astype(np.int32)*256)
(M/'planos06.json').write_text(json.dumps(plan,indent=1));print(len(plan),'planos',mix.shape[0]/S,'s pico',abs(mix).max())

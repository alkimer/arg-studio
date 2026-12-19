from pathlib import Path
import subprocess as sp,sys,re
import numpy as np
p=Path(sys.argv[1])
out=Path('revisiones/04B-I2-v01')
out.mkdir(exist_ok=True)
b=Path('revisiones/04B-B4-v01/04B-B4-Piano-Traslado-v01.mp4')
music=Path.home()/'Documents/BlenderProjects/intro_media/v2_apertura/kelin_p3.wav'
def ff(*a):return sp.check_output(['ffmpeg','-v','error','-n',*map(str,a)])
def read(f,t,d):
 return np.frombuffer(ff('-ss',t,'-i',f,'-t',d,'-vn','-ar',48000,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()[:int(48000*d)]
k=read(music,14,6.5)
cut=4*48000
k*=min(10**(-19/20)/np.sqrt(np.mean(k[cut:]**2)),.79/np.max(abs(k[cut:])))
k[:960]*=np.linspace(0,1,960)[:,None]
tail=read(b,0,25)
# Compensar los 25 ms de entrada de la prueba aislada del accidente.
tail[:1200]+=k[cut:cut+1200]*np.linspace(1,0,1200)[:,None]
mix=np.concatenate([k[:cut],tail])
assert len(mix)==29*48000 and np.max(abs(mix))<1
mix.tofile(p/'mix.raw')
sub=out/'ES.srt'
sub.write_text(re.sub(r'00:00:(\d\d),',lambda x:'00:00:%02d,'%(int(x[1])+4),(b.parent/'ES.srt').read_text()))
(p/'list').write_text("file i2.mp4\nduration 4.0\nfile "+str(b.resolve())+"\n")
ff('-f','concat','-safe',0,'-i',p/'list','-f','f32le','-ar',48000,'-ac',2,'-i',p/'mix.raw','-i',sub,'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',out/'04B-I2-Cristian-Calle-v01.mp4')

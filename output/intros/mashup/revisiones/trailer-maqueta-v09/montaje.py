from pathlib import Path
import subprocess as sp, numpy as np, tempfile
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[4];O=R/'output'; U=Path.home()/'UnityProjects/ARG2026/Assets'
B=Path.home()/'Documents/BlenderProjects'
M=B/'intros/mashup/media/borrador20'; E=next((B/'exports/mashup').glob('*20_EN_subES_2026-12-23.mp4'))
C=D.parent/'cierre-publico-telon-v02/Cierre-Mashup-Wipi-v02.mp4'
tmp=tempfile.TemporaryDirectory();T=Path(tmp.name)
F=Path('/System/Library/Fonts/Supplemental')
def font(n,b=True):return ImageFont.truetype(str(F/('DIN Condensed Bold.ttf' if b else 'Arial Bold.ttf')),n)
white='#fff5db';orange='#ff932e'
def run(*args):sp.run(list(map(str,['ffmpeg','-loglevel','error','-y',*args])),check=True)
def sound(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','2','-ar','48000','-f','f32le','-']),np.float32).reshape(-1,2)
def put(a,x,db=0,fade=300):
 y=x.copy()*10**(db/20);y[:fade]*=np.linspace(0,1,fade)[:,None];y[-fade:]*=np.linspace(1,0,fade)[:,None];mix[a*2000:a*2000+len(y)]+=y

import shutil,sys
wav=D/'Voz-E-original.wav'
if not wav.exists():
 candidates=sorted((Path.home()/'Downloads').glob('music-14s-1efb40370073*.wav'))
 if len(sys.argv)>1: candidates=[Path(sys.argv[1])]
 if not candidates: raise SystemExit('Falta music-14s-1efb40370073.wav en Downloads')
 source=candidates[0]
 if source.stat().st_size!=2688044 or len(sound(source))!=672000: raise SystemExit('Revisar el WAV original')
 shutil.copyfile(source,wav)
base=D/'Base-sin-narrador-v09.mov'
if not base.exists(): sp.run([sys.executable,str(D/'preparar.py')],check=True)
mix=sound(base).copy()
assert len(mix)==3232*2000
end=2800
# Dejar aire para "The Event" y "an audience", con la voz a velocidad original.
for offset,points in [(0,[(4.38,0),(4.6,-3),(5.78,-6),(6.92,-6),(7.25,0)]),
                      ((end-58)/24,[(2.5,0),(2.78,-3),(4.21,-5),(5.18,-5),(5.47,0)])]:
 lo,hi=[round((offset+x[0])*48000) for x in (points[0],points[-1])]
 gain=np.interp(np.arange(lo,hi)/48000-offset,*zip(*points))
 mix[lo:hi]*=10**(gain[:,None]/20)
run('-i',D/'Voz-E-original.wav','-af','highpass=f=58,loudnorm=I=-17.8:LRA=6:TP=-2.2','-ar',48000,'-c:a','pcm_f32le',T/'narr.wav')
voice=sound(T/'narr.wav')
put(0,voice[:int(7.75*48000)],fade=960)
put(end-58,voice[8*48000:],fade=960)

mix.astype('f4').tofile(T/'mix.raw')
dest=D/'La-Babosa-Trailer-Mashup-v09.mp4'
run('-i',base,'-f','f32le','-ar',48000,'-ac',2,'-i',T/'mix.raw','-map','0:v','-map','1:a','-af','alimiter=limit=0.89:level=false:latency=true','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',dest)
run('-i',dest,'-filter_complex','[0:v]trim=end_frame=276,setpts=PTS-STARTPTS,fade=out:s=268:n=8[a];[0:v]trim=start_frame=2648:end_frame=2952,setpts=PTS-STARTPTS[b];[0:a]atrim=end=11.5,asetpts=PTS-STARTPTS,afade=t=out:st=11.2:d=0.3[c];[0:a]atrim=start=110.333333:end=123,asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st=12.37:d=0.29[d];[a][c][b][d]concat=n=2:v=1:a=1[v][aout]','-map','[v]','-map','[aout]','-preset','veryfast','-crf',16,'-b:a','256k','-movflags','+faststart',D/'Prueba-voz-E-v09.mp4')

from pathlib import Path
import subprocess as sp, tempfile, numpy as np,sys
D=Path(__file__).resolve().parent
full='--narrado' in sys.argv
base=D/'Base-v10.mov' if full else D.parent/'trailer-maqueta-v09/Base-sin-narrador-v09.mov'
g1=D.parent/'casting-narrador-v03/G1-voz.wav'
out=D/('La-Babosa-Mashup-G1-narrado-v10.mp4' if full else 'La-Babosa-Mashup-G1-v10.mp4')
def audio(p,narr=False):
    fx=['-af','highpass=f=58,loudnorm=I=-17.8:LRA=6:TP=-2.2'] if narr else []
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),*fx,'-vn','-ar','48000','-ac','2','-f','f32le','-']),np.float32).reshape(-1,2)
s=lambda x:round(x*48000)
mix=audio(base).copy()
assert len(mix)==3232*2000
def duck(off,pts):
    a,b=[s(off+p[0]) for p in (pts[0],pts[-1])]
    mix[a:b]*=10**(np.interp(np.arange(a,b)/48000-off,*zip(*pts))[:,None]/20)
def voice(x,a,b,start,fade=.10):
    y=x[s(a):s(b)].copy()
    y[:s(fade)]*=np.linspace(0,1,s(fade))[:,None]
    y[-s(2*fade):]*=np.linspace(1,0,s(2*fade))[:,None]
    mix[s(start):s(start)+len(y)]+=y
duck(0,[(4.38,0),(4.6,-3),(5.78,-6),(6.92,-6),(7.25,0)])
duck(114.25,[(2.5,0),(2.78,-3),(4.21,-5),(5.18,-5),(5.47,0)])
g=audio(g1,True)
voice(g,0,7.8,0)
voice(g,8,14,114.25)
if full:
    from centro import centro
    centro(D,audio,duck,voice)
with tempfile.TemporaryDirectory() as t:
    raw=Path(t)/'mix.raw'
    mix.astype('f4').tofile(raw)
    sp.run(['ffmpeg','-v','error','-n','-i',base,'-f','f32le','-ar','48000','-ac','2','-i',raw,'-map','0:v','-map','1:a','-af','alimiter=limit=0.89:level=false:latency=true','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out],check=True)

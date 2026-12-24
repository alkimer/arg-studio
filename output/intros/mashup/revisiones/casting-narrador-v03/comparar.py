"""Comparar las cinco lecturas de G. Revisar cortes de voz antes de publicar."""
from pathlib import Path
import subprocess as sp, sys, shutil, tempfile
import numpy as np
D=Path(__file__).resolve().parent
base=D.parent/'trailer-maqueta-v09/Base-sin-narrador-v09.mov'
wav=D/'Voz-G-cinco-tomas.wav'
def audio(p,*opts):
    raw=sp.check_output(['ffmpeg','-v','error','-i',str(p),*opts,'-vn','-ar','48000','-ac','2','-f','f32le','-'])
    return np.frombuffer(raw,np.float32).reshape(-1,2)
def run(*args):
    sp.run(['ffmpeg','-v','error','-n',*map(str,args)],check=True)
def main():
    if not wav.exists():
        src=Path(sys.argv[1]) if len(sys.argv)>1 else next((Path.home()/'Downloads').glob('music-75s-79cab319bd87*.wav'),None)
        if not src or src.stat().st_size!=14400044 or len(audio(src))!=75*48000:
            raise SystemExit('Se necesita el WAV original music-75s-79cab319bd87.wav en Downloads.')
        shutil.copyfile(src,wav)
    sp.run([sys.executable,str(D/'reparar.py')],check=True)
    bed=audio(base).copy()
    for off,pts in [(0,[(4.38,0),(4.6,-3),(5.78,-6),(6.92,-6),(7.25,0)]),(114.25,[(2.5,0),(2.78,-3),(4.21,-5),(5.18,-5),(5.47,0)])]:
        a,b=[round((off+p[0])*48000) for p in (pts[0],pts[-1])]
        bed[a:b]*=10**(np.interp(np.arange(a,b)/48000-off,*zip(*pts))[:,None]/20)
    with tempfile.TemporaryDirectory() as tmp:
        t=Path(tmp)
        for i in range(5):
            dest=D/f'G{i+1}-prueba.mp4'
            if dest.exists(): continue
            cut=D/f'G{i+1}-voz.wav'
            assert cut.exists()
            vo=audio(cut,'-af','highpass=f=58,loudnorm=I=-17.8:LRA=6:TP=-2.2')
            mix=np.vstack((bed[:276*2000],bed[2648*2000:2952*2000]))
            for offset,part in [(0,vo[:374400]),((276+2742-2648)*2000,vo[384000:672000])]:
                part=part.copy()
                part[:4800]*=np.linspace(0,1,4800)[:,None]
                part[-9600:]*=np.linspace(1,0,9600)[:,None]
                mix[offset:offset+len(part)]+=part
            mix[537600:552000]*=np.linspace(1,0,14400)[:,None]
            mix[552000:557760]*=np.linspace(0,1,5760)[:,None]
            mix[-14400:]*=np.linspace(1,0,14400)[:,None]
            mix.astype('f4').tofile(t/'mix.raw')
            vf='[0:v]trim=end_frame=276,setpts=PTS-STARTPTS,fade=out:s=268:n=8[a];[0:v]trim=start_frame=2648:end_frame=2952,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0[v]'
            if i==0 or not (t/'imagen.mp4').exists():
                run('-i',base,'-filter_complex',vf,'-map','[v]','-an','-c:v','libx264','-preset','veryfast','-crf',16,t/'imagen.mp4')
            run('-i',t/'imagen.mp4','-f','f32le','-ar',48000,'-ac',2,'-i',t/'mix.raw','-map','0:v','-map','1:a','-af','alimiter=limit=0.89:level=false:latency=true','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',t/dest.name)
            shutil.move(t/dest.name,dest)
if __name__=='__main__': main()

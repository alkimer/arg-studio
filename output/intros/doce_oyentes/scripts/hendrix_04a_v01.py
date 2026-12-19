"""B7 · Montaje de la voz sobre la prueba aprobada de Morrison y el ensayo de I5."""
from pathlib import Path
import subprocess as sp, os, tempfile
import numpy as np
from scipy.io.wavfile import write
os.chdir(Path(__file__).resolve().parents[1])
base=Path('revisiones/04A-Morrison-v01')
prev=base/'04A-Oferta-Morrison-v01.mp4'
out=Path('revisiones/04A-Hendrix-v01')
S=48000
def decode(f,c):
    a=sp.check_output(['ffmpeg','-v','error','-i',f,'-vn','-ac',str(c),'-ar',str(S),'-f','f32le','-'])
    return np.frombuffer(a,'<f4').reshape(-1,c).astype(float)
src=decode(out/'fuentes/SeedVC-1.wav',1)[:,0]
stem=np.zeros(S*3)
start=round(.075*S)
src[:240]*=np.linspace(0,1,240)
src[-4800:]*=np.linspace(1,0,4800)
stem[start:start+len(src)]=src*10**(6.3/20)
y=decode(prev,2)[:31*S]
y[11*S:14*S]+=stem[:,None]
assert abs(stem).max()<.98 and abs(y).max()<1
write(out/'Hendrix-B7-v01.wav',S,np.rint(stem*8388607).astype('<i4')*256)
def ms(t):return int(t[6:8])*1000+int(t[9:])
def stamp(n):return f'00:00:{n//1000:02d},{n%1000:03d}'
def captions(target,lo,hi):
    subs=(base/'ES-31s.srt').read_text().strip().split('\n\n')
    items=[]
    for block in subs:
        _,timing,words=block.split('\n',2)
        a,b=[ms(m) for m in timing.split(' --> ')]
        if a>=1000*lo and b<=1000*hi:
            items.append(f'{len(items)+1}\n{stamp(a-lo*1000)} --> {stamp(b-lo*1000)}\n{words}\n')
    target.write_text('\n'.join(items))
with tempfile.TemporaryDirectory(dir=out) as folder:
    tmp=Path(folder)
    for lo,hi,name in [(5,18,'Ensayo'),(0,31,'Oferta')]:
        n=hi-lo
        es=out/f'ES-{n}s.srt'
        captions(es,lo,hi)
        wav=tmp/'audio.wav'
        mix=y[lo*S:hi*S].copy()
        if lo:
            # La selección breve empieza sobre la última sílaba del saludo de Janis.
            mix[:round(.30*S)]=0
            mix[round(.30*S):round(.37*S)]*=np.linspace(0,1,round(.07*S))[:,None]
        write(wav,S,mix.astype('<f4'))
        file=out/f'04A-{name}-Hendrix-v01.mp4'
        video=['-c:v','copy'] if not lo else ['-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']
        sp.run(['ffmpeg','-v','error','-y','-ss',str(lo),'-i',prev,'-i',wav,'-i',es,'-t',str(n),
                '-map','0:v','-map','1:a','-map','2:s',*video,'-c:a','aac','-b:a','320k',
                '-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',tmp/file.name],check=True)
        os.replace(tmp/file.name,file)

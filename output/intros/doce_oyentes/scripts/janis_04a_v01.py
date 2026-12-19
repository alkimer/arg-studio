"""Condición de Janis aislada de la música del ensayo. Desde la intro con Python de Anaconda."""
import os, subprocess as sp, tempfile
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write
os.chdir(Path(__file__).resolve().parents[1])
base=Path('revisiones/04A-Hendrix-v01')
src=base/'04A-Oferta-Hendrix-v01.mp4'
out=Path('revisiones/04A-Janis-v01')
S=48000
def pcm(*args):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error',*map(str,args),'-f','f32le','-']),'<f4').copy()
def make():
    voice=np.zeros(S*2)
    for at,start,end,tempo in [(.012,.093,1.420,1.58),(.867,1.639,2.257,1.62),(1.290,2.463,3.445,1.43)]:
        x=pcm('-i',out/'fuentes/SeedVC-1.wav','-af',f'atrim=start={start}:end={end},asetpts=PTS-STARTPTS,aresample=48000,atempo={tempo}')
        k=round(at*S)
        assert k+len(x)<2*S
        x[:192]*=np.linspace(0,1,192)
        x[-450:]*=np.linspace(1,0,450)
        voice[k:k+len(x)]=x
    voice*=.75/np.max(np.abs(voice))
    write(out/'Janis-B8-v01.wav',S,np.rint(voice*8388607).astype('<i4')*256)
    return voice
def shift(t):
    return f'00:00:{int(t[6:8])-18:02d},'+t[9:]
def render():
    v=make()
    mix=pcm('-i',src,'-vn','-ac',2,'-ar',S).reshape(-1,2)[18*S:31*S].copy()
    mix[:2*S]+=v[:,None]
    assert abs(mix).max()<1
    lines=(base/'ES-31s.srt').read_text().strip().split('\n\n')[6:]
    es=out/'ES-13s.srt'
    cues=[]
    for j,line in enumerate(lines,1):
        _,tm,text=line.split('\n',2)
        cues.append(f'{j}\n'+' --> '.join(shift(x) for x in tm.split(' --> '))+'\n'+text+'\n')
    es.write_text('\n'.join(cues))
    with tempfile.TemporaryDirectory(dir=out) as d:
        wav=Path(d)/'audio.wav'
        write(wav,S,mix.astype('<f4'))
        dest=out/'04A-Condicion-Janis-v01.mp4'
        sp.run(['ffmpeg','-v','error','-y','-ss','18','-i',src,'-i',wav,'-i',es,'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',Path(d)/dest.name],check=True)
        os.replace(Path(d)/dest.name,dest)
if __name__=='__main__':render()

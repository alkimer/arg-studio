"""Integra A2 en 04A v02B. Solo cambia la mezcla y los subtítulos de I7."""
from pathlib import Path
import subprocess as sp
import tempfile,os
os.chdir(Path(__file__).resolve().parents[1])
rev=Path('revisiones')
original=rev/'04A-Oferta-v02B.mp4'
a2=rev/'04A-Jim-v01/Jim-A2.mp4'
out=rev/'04A-Jim-A2'
out.mkdir(exist_ok=True)
def subtitles(path):
    return sp.check_output(['ffmpeg','-v','error','-i',path,'-map','0:s','-f','srt','-'],text=True).strip().split('\n\n')
def time(ms):
    return f'00:00:{ms//1000:02d},{ms%1000:03d}'
def millis(tc):
    return int(tc[6:8])*1000+int(tc[9:])
def shift(cues,offset,count):
    for n,entry in enumerate(cues,count+1):
        _,timing,text=entry.split('\n',2)
        yield f'{n}\n'+ ' --> '.join(time(millis(t)+offset*1000) for t in timing.split(' --> '))+'\n'+text
a2subs=subtitles(a2)
previous=subtitles(original)[:-2]
assert len(a2subs)==2 and len(previous)==7
with tempfile.TemporaryDirectory(dir=out) as tmp:
    for duration,name in [(9,'Pub'),(31,'Oferta')]:
        offset=duration-4
        subs=previous[:] if duration==31 else []
        subs+=list(shift(a2subs,offset,len(subs)))
        path=out/f'ES-{duration}s.srt'
        path.write_text('\n\n'.join(subs)+'\n')
        # La voz de la comparación se ajusta al nivel de I7 anterior (−20,3 LUFS).
        filt=(f'[0:a]aresample=48000,atrim=end_sample={48000*offset},asetpts=PTS-STARTPTS[pre];'
              '[1:a]aresample=48000,atrim=end_sample=192000,asetpts=PTS-STARTPTS,volume=1.1dB[j];'
              '[pre][j]concat=n=2:v=0:a=1[a]')
        target=out/f'04A-{name}-Jim-A2.mp4'
        sp.run(['ffmpeg','-y','-v','error','-ss',str(31-duration),'-i',original,'-i',a2,'-i',path,
                '-filter_complex',filt,'-map','0:v:0','-map','[a]','-map','2:s:0','-c:v','copy','-c:a','aac',
                '-b:a','320k','-ar','48000','-ac','2','-c:s','mov_text','-metadata:s:s:0','language=spa',
                '-disposition:s:0','0','-movflags','+faststart',Path(tmp)/target.name],check=True)
        os.replace(Path(tmp)/target.name,target)

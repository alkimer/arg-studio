"""I4 en contexto. El original del Bar 27 se lee en la Mac. No requiere servicios remotos."""
from pathlib import Path
import os,subprocess as sp,tempfile
import numpy as np
from scipy.io.wavfile import write
os.chdir(Path(__file__).resolve().parents[1])
rev=Path('revisiones')
out=rev/'04A-Morrison-v01'
base=rev/'04A-Jim-A2/04A-Oferta-Jim-A2.mp4'
original=Path.home()/'Documents/BlenderProjects/intro_media/CLIP_3_1080p_20261008174155.mp4'
S=48000
def read(file,channels=1):
    a=sp.check_output(['ffmpeg','-v','error','-i',file,'-vn','-ar',str(S),'-ac',str(channels),'-f','f32le','-'])
    return np.frombuffer(a,'<f4').astype(float).reshape(-1,channels)
def clip(x,a,b):
    return x[round(a*S):round(b*S)].copy()
def faded(x,head,tail):
    x[:round(head*S)]*=np.linspace(0,1,round(head*S))[:,None]
    x[-round(tail*S):]*=np.linspace(1,0,round(tail*S))[:,None]
    return x
def stage(x,at):
    i=round(at*S)
    stem[i:i+len(x)]+=x
stem=np.zeros((6*S,1))
src=read(original)
# Eliminar el chisporroteo justo después de la primera frase. Segundo ataque después de la púa.
stage(faded(clip(src,1.47,2.86),.028,.052)*10**(4.5/20),.39)
take=read(out/'fuentes/SeedVC-2.wav')
stage(faded(clip(take,2.18,4.47),.080,.018)*10**(1.25/20),2.43)
# Ambiente sin palabras al final del clip original para evitar un cambio de sala.
room=faded(clip(src,6.64,7.87),.11,.15)
for start in (1.69,2.77,3.85,4.77):
    stage(room*.58,start)
assert np.max(abs(stem))<.98
write(out/'Morrison-I4-v01.wav',S,np.rint(stem[:,0]*8388607).astype('<i4')*256)
audio=read(base,2)[:31*S]
# El recorte del bar empieza a mitad de la última sílaba de Cristian.
audio[:round(.22*S)]=0
audio[round(.22*S):round(.36*S)]*=np.linspace(0,1,round(.14*S))[:,None]
audio[5*S:11*S]+=stem
assert np.max(abs(audio))<1
subs=(rev/'04A-Jim-A2/ES-31s.srt').read_text().strip().split('\n\n')
assert len(subs)==9 and 'Vos devolvele' in subs[3]
subs[3]='4\n00:00:07,620 --> 00:00:10,320\nVos devolvele la música al mundo.'
with tempfile.TemporaryDirectory(dir=out) as tmp:
    tmp=Path(tmp)
    for length,label,n in [(11,'Bar',4),(31,'Oferta',9)]:
        es=out/f'ES-{length}s.srt'
        es.write_text('\n\n'.join(subs[:n])+'\n')
        wav=tmp/'mix.wav'
        preview=audio[:length*S].copy()
        if length==11:preview[-round(.12*S):]*=np.linspace(1,0,round(.12*S))[:,None]
        write(wav,S,preview.astype('<f4'))
        dest=out/f'04A-{label}-Morrison-v01.mp4'
        video=['-c:v','copy'] if length==31 else ['-c:v','libx264','-crf','14','-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709']
        sp.run(['ffmpeg','-v','error','-y','-i',base,'-i',wav,'-i',es,'-t',str(length),'-map','0:v:0','-map','1:a','-map','2:s',*video,'-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',tmp/dest.name],check=True)
        os.replace(tmp/dest.name,dest)

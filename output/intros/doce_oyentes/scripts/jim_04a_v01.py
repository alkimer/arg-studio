"""Dos rondas de casting. Conservar los 96 cuadros y los efectos de I7 v04."""
from pathlib import Path
import subprocess as sp, tempfile, os
import numpy as np
from scipy.io.wavfile import write
from PIL import Image, ImageDraw, ImageFont
os.chdir(Path(__file__).resolve().parents[1])
base=Path('revisiones')
dest=base/'04A-Jim-v01'
ref=base/'03B-I7-Tras-el-telon-v04.mp4'
old=Path.home()/'Documents/BlenderProjects/intros/doce_oyentes/media/corte03'
R=48000
def ff(*args):
    sp.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)
def mono(path):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ar','48000','-ac','1','-f','f32le','-']),'<f4').astype(float)
fx=mono(base/'03B-I7-v03/B/Baqueta-y-chasquido.wav')
# Entrada de la pregunta, remate, separador y silencios recortados en la fuente.
takes={
'A1':(old/'jim0.mp3',.250,.250,1.55,[]),
'B1':(dest/'fuentes/Will-1.mp3',.236,.194,1.56,[]),
'C1':(dest/'fuentes/Callum-1.mp3',.150,.103,1.64,[(2.570,2.674),(3.357,3.389)]),
'A2':(old/'jim1.mp3',.250,.235,1.53,[]),
'B2':(dest/'fuentes/Will-2.mp3',.235,.211,1.58,[(3.108,3.186)]),
'C2':(dest/'fuentes/Callum-2.mp3',.166,.175,1.61,[(2.568,2.642)])}
names={'A':'J Thomas','B':'Will','C':'Callum'}
def make(key):
    path,first,second,split,edits=takes[key]
    x=mono(path)
    for a,b in reversed(edits):
        l,r=round(R*a),round(R*b)
        assert np.max(abs(x[l:r]))<.012
        x=np.r_[x[:l],x[r:]]
    voice=np.zeros_like(fx)
    for start,stop,delay in [(0,split,first),(split,len(x)/R,second)]:
        at=round((start+delay)*R)
        chunk=x[round(start*R):round(stop*R)][:len(voice)-at].copy()
        ramp=np.linspace(0,1,round(.004*R))
        chunk[:len(ramp)]*=ramp
        chunk[-len(ramp):]*=ramp[::-1]
        voice[at:at+len(chunk)]+=chunk
    # Nivel perceptual comparable. No variar tono o velocidad.
    data=sp.run(['ffmpeg','-nostats','-f','f32le','-ar',str(R),'-ac','1','-i','-','-af','ebur128','-f','null','-'],input=voice.astype('<f4').tobytes(),stderr=sp.PIPE,check=True).stderr.decode()
    loudness=float(data.rsplit('I:',1)[1].split()[0])
    y=voice*10**((-21.4-loudness)/20)+fx
    assert abs(y).max()<.95
    print(key,round(loudness,1),round(np.max(abs(y)),3),round(np.where(abs(voice)>.01)[0][-1]/R,3),flush=True)
    return np.round(y*32767).astype('<i2')
def label(key,tmp):
    im=Image.new('RGBA',(480,112))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,479,111),radius=14,fill=(7,19,22,232))
    font=lambda size:ImageFont.truetype('/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf',size)
    d.text((28,54),key,font=font(54),anchor='lm',fill='#ffb055')
    d.line((123,24,123,88),fill='#6b7166',width=2)
    d.text((152,54),names[key[0]],font=font(50),anchor='lm',fill='#fff1d6')
    im.save(tmp/f'{key}.png')
def srt(path,n):
    lines=[]
    for i in range(n):
        for a,b,txt in [(.250,1.870,'¿Alerta de tsunami?'),(2,3.990,'¡Cristian, estamos en La Pampa!')]:
            ts=lambda t:f'00:00:{t+i*4:06.3f}'.replace('.',',')
            lines.append(f'{len(lines)+1}\n{ts(a)} --> {ts(b)}\n{txt}\n')
    path.write_text('\n'.join(lines))
audio=['-c:a','aac','-b:a','224k','-ar',R,'-ac',2,'-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0',0,'-movflags','+faststart']
with tempfile.TemporaryDirectory(dir=dest) as td:
    tmp=Path(td)
    srt(tmp/'short.srt',1)
    srt(tmp/'round.srt',3)
    for i in '12':
        seq=[k+i for k in 'ABC']
        clips=[]
        for k in seq:
            label(k,tmp)
            y=make(k)
            clips.append(y)
            write(tmp/'vo.wav',R,y)
            ff('-i',ref,'-i',tmp/'vo.wav','-i',tmp/'short.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','copy',*audio,dest/f'Jim-{k}.mp4')
        write(tmp/'take.wav',R,np.concatenate(clips))
        graph='[0:v]split=3[a][b][c];'+''.join(f'[{c}][{j}:v]overlay=1364:908[{c}v];' for j,c in enumerate('abc',1))+'[av][bv][cv]concat=n=3:v=1:a=0[v]'
        ff('-i',ref,'-i',tmp/f'A{i}.png','-i',tmp/f'B{i}.png','-i',tmp/f'C{i}.png','-i',tmp/'take.wav','-i',tmp/'round.srt','-filter_complex',graph,'-map','[v]','-map','4:a','-map','5:s','-r',24,'-c:v','libx264','-crf',15,'-preset','fast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',*audio,dest/f'Jim-ABC-{i}.mp4')

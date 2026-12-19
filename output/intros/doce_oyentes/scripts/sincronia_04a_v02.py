"""Revisión local de I5 y B8 a 24 fps. Mantiene la interpretación de voz completa."""
from pathlib import Path
import os
import subprocess as sp
import tempfile
import json

import cv2
import numpy as np
from scipy.io.wavfile import write
from musica_i5_04a_v01 import BASE, S, REV, decode

OUT = REV / '04A-Sincronia-v02'
SRC = REV / '03B-I5-v01' / 'Ensayo-original-v01.mp4'
VOICE = REV / '04A-Janis-v01' / 'fuentes' / 'SeedVC-1.wav'
TRACK = REV / '04A-Musica-v01' / 'I5-Musica-A.wav'
# (fotograma de destino, fotograma de la interpretación original).
# Los tres ataques de caja están a 0,673 / 1,920 / 3,202 s del fragmento.
KEYS = [(0,0),(8,6),(16,13),(23,19),(31,25),(39,30),(46,36),(54,42),
        (61,49),(69,55),(77,61),(84,68),(92,75),(95,78)]
# Evitar sostener las bajadas de baqueta y los rasgueos rápidos.
HOLD = {2,5,9,12,18,21,26,29,32,35,38,42,48,52,57,64,67,71,74,79,82,86,89}
B8 = 90
SPF = S//24
VENC = ['-an','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p',
        '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-r','24']
def ff(*args):
    sp.run(['ffmpeg','-v','error','-y',*map(str,args)],check=True)

def rehearsal(dst):
    idx = [0]
    for (a,x),(b,y) in zip(KEYS,KEYS[1:]):
        # Cada impacto cae en su cuadro. Las pausas se ubican fuera del contacto.
        count = b-a-(y-x)
        holds = [k for k in sorted(HOLD) if a < k < b][:count]
        assert len(holds)==count, (a,b,count,holds)
        for k in range(a+1,b+1):
            idx.append(idx[-1]+(k not in holds))
        assert idx[-1]==y
    assert len(idx)==96
    cap=cv2.VideoCapture(str(SRC))
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1280x720',
         '-r','24','-i','-','-vf','scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1',
         *VENC,'-force_key_frames','1.291667,2.25,3.208333',str(dst)]
    enc=sp.Popen(cmd,stdin=sp.PIPE)
    last=-1
    for n,j in enumerate(idx):
        if j!=last:
            ok,im=cap.read()
            assert ok and j==last+1
            last=j
        panel=im
        if 31<=n<54:
            panel=im[70:376,486:1030]
        elif 54<=n<77:
            panel=im[86:482,196:900]
        if panel.shape!=im.shape:
            panel=cv2.resize(panel,(1280,720),interpolation=cv2.INTER_LANCZOS4)
        enc.stdin.write(panel.tobytes())
    enc.stdin.close()
    cap.release()
    assert enc.wait()==0
    return idx

def stamp(ms):
    return f'00:00:{ms//1000:02d},{ms%1000:03d}'
def captions(file,start,end):
    blocks=(BASE.parent/'ES-31s.srt').read_text().strip().split('\n\n')
    cues=[]
    for block in blocks:
        num,times,line=block.split('\n',2)
        a,b=[int(t[6:8])*1000+int(t[9:]) for t in times.split(' --> ')]
        if num=='7':
            a,b=18000,21583
        elif a>=20000:
            a+=1750
            b+=1750
        if a>=start and b<=end:
            cues.append(f'{len(cues)+1}\n{stamp(a-start)} --> {stamp(b-start)}\n{line}\n')
    file.write_text('\n'.join(cues))

def make():
    OUT.mkdir(exist_ok=True)
    prev=decode(BASE)[:31*S]
    music=decode(TRACK)
    voice=decode(VOICE,1)
    bed=np.zeros((B8*SPF,2),np.float32)
    # Repetir ambiente bajo del micrófono con un fundido. No repetir los sellos.
    room=prev[18*S:20*S].copy()
    x=np.linspace(0,1,S//4)[:,None]
    bed[:2*S]=room
    bed[-2*S:-2*S+len(x)]*=1-x
    room[:len(x)]*=x
    bed[-2*S:]+=room
    line=np.zeros(B8*SPF,np.float32)
    line[:len(voice)]=voice[:,0]
    line*=.77/np.max(np.abs(line))
    bed+=line[:,None]
    mix=np.vstack([prev[:14*S],music,bed,prev[20*S:]])
    assert len(mix)==786*SPF and np.abs(mix).max()<1
    write(OUT/'Janis-B8-natural-v02.wav',S,np.rint(line*8388607).astype('<i4')*256)
    with tempfile.TemporaryDirectory(dir=OUT) as folder:
        tmp=Path(folder)
        idx=rehearsal(tmp/'banda.mp4')
        ff('-ss',18,'-i',BASE,'-map','0:v','-vf',f'trim=end_frame=1,loop={B8-1}:1:0,setpts=N/(24*TB)',
           '-frames:v',B8,*VENC,tmp/'mic.mp4')
        for name,sec,n in [('antes',0,336),('mapa',20,168),('resto',20,264)]:
            ff('-ss',sec,'-i',BASE,'-map','0:v','-c:v','copy','-frames:v',n,tmp/(name+'.mp4'))
        sizes={'antes':336,'banda':96,'mic':B8,'mapa':168,'resto':264}
        for name,i,parts in [('Ensayo',336,['banda']),('Ensayo-y-telon',336,['banda','mic','mapa']),
                              ('Oferta',0,['antes','banda','mic','resto'])]:
            total=sum(sizes[q] for q in parts)
            playlist=tmp/'lista.txt'
            playlist.write_text(''.join(f"file '{q}.mp4'\nduration {sizes[q]/24:.8f}\n" for q in parts))
            wav=tmp/'audio.wav'
            write(wav,S,mix[i*SPF:(i+total)*SPF])
            sub=OUT/f'ES-{name}.srt'
            extra=[]
            maps=[]
            if total>96:
                captions(sub,i*1000//24,(i+total)*1000//24)
                extra=['-i',sub]
                maps=['-map','2:s','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0',0]
            dest=OUT/f'04A-{name}-v02.mp4'
            ff('-f','concat','-safe',0,'-i',playlist,'-i',wav,*extra,'-map','0:v','-map','1:a',
               *maps,'-c:v','copy','-c:a','aac','-b:a','320k','-movflags','+faststart',tmp/dest.name)
            os.replace(tmp/dest.name,dest)
    meta=dict(estado='En revisión',fuente=str(SRC.relative_to(REV)),musica=str(TRACK.relative_to(REV)),
              cuadros_fuente=idx,acentos=KEYS,cortes=[31,54,77],voz=str(VOICE.relative_to(REV)),
              velocidad_voz=1,cuadros_microfono=B8,fps=24)
    (OUT/'origen.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':
    make()

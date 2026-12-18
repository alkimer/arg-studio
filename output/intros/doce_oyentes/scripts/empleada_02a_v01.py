"""Dos lecturas de B5–I3 para evaluar la voz de la empleada."""
import subprocess as sp
import tempfile
import wave
from pathlib import Path
import numpy as np
import lectura_bar_02a_v01 as bar

OUT = bar.OUT.parent / '02A-Empleada-v01'
OFFICE = OUT / 'Empleada-1.mp3'
def audition(v):
    # Reutilizar las réplicas guía y las marcas de sonido de la prueba de tiempos.
    director = bar.read(OFFICE)
    guide = bar.read(bar.GUIDE)
    parts = ([(director, 0, 2.90, 0), (guide,3.24,4.47,3.04),
              (director,3.26,5.15,4.36),(guide,6.86,8.93,6.48),
              (guide,9.33,10.45,8.86)] if v=='A' else
             [(director,6.05,8.93,0),(guide,14.60,15.85,3.11),
              (director,9.29,10.64,4.68),(guide,17.80,20.32,7.47)])
    joined = np.zeros_like(guide)
    edits = []
    for x,a,b,at in parts:
        l,r=round(a*bar.SR),round(b*bar.SR)
        j=round(at*bar.SR)
        joined[j:j+r-l]=x[l:r]
        edits.append((at,at+b-a,at))
    original = bar.read, bar.EDITS, bar.BAR
    try:
        bar.read=lambda path: joined if path==bar.GUIDE else original[0](path)
        bar.EDITS={v:edits}
        bar.BAR=[]
        return bar.mix(v)[:10*bar.SR]
    finally:
        bar.read,bar.EDITS,bar.BAR=original

def render():
    with tempfile.TemporaryDirectory() as tmp:
        audio=Path(tmp)/'audition.wav'
        with wave.open(str(audio),'wb') as f:
            f.setparams((1,2,bar.SR,0,'NONE',''))
            f.writeframes(np.concatenate([audition(v) for v in 'AB']).tobytes())
        args=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720',
              '-r','24','-i','-','-i',str(audio),'-c:v','libx264','-preset','veryfast','-crf','16',
              '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(OUT/'Empleada-AB-v01.mp4')]
        with sp.Popen(args,stdin=sp.PIPE) as proc:
            for v in 'AB':
                cues=bar.cards(v)
                cues[1]=(1.70, *cues[1][1:])
                for n in range(240):
                    proc.stdin.write(bar.frame(v,n,cues))
        if proc.returncode:
            raise RuntimeError('FFmpeg')
if __name__=='__main__':
    render()

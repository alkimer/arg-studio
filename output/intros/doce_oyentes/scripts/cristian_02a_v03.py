"""Copiar el video de v02, cambiar solo las dos preguntas guía de Cristian."""
from pathlib import Path
import subprocess
import wave
import tempfile
import numpy as np
from lectura_bar_02a_v01 import SR, read

REV=Path(__file__).resolve().parents[1]/'revisiones'
DATA=REV/'02A-Cristian-v03'
SOURCE=REV/'02A-Bar-A-v02.mp4'
DEST=REV/'02A-Bar-A-v03.mp4'

def render():
    original=read(SOURCE)[:25*SR]
    track=original.copy()
    converted=read(DATA/'Cristian-Orus-SeedVC.wav')
    def replace(start,end,at,stop):
        x=converted[round(start*SR):round(end*SR)].copy()
        a,b=round(at*SR),round(stop*SR)
        assert len(x)<=b-a
        x*=min(.097/np.sqrt(np.mean(x*x)),.87/np.max(abs(x)))
        edge=np.linspace(0,1,round(.012*SR))
        x[:len(edge)]*=edge
        x[-len(edge):]*=edge[::-1]
        track[a:b]=0
        track[a:a+len(x)]=x
    replace(.16,1.47,2.99,4.31)
    replace(3.82,5.90,6.52,8.72)
    assert len(track)==25*SR and np.max(abs(track))<1.0
    with tempfile.TemporaryDirectory() as folder:
        wav=Path(folder)/'audio.wav'
        with wave.open(str(wav),'wb') as f:
            f.setparams((1,2,SR,0,'NONE',''))
            f.writeframes(np.round(track*32767).astype('<i2').tobytes())
        subprocess.run(['ffmpeg','-v','error','-y','-i',str(SOURCE),'-i',str(wav),
            '-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','192k',
            '-movflags','+faststart',str(DEST)],check=True)

if __name__=='__main__':
    render()

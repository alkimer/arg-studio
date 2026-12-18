"""Rehacer las placas y sustituir solo la respuesta a Cristian en la mesa del bar."""
from pathlib import Path
import subprocess
import tempfile
import wave
import numpy as np
import lectura_bar_02a_v01 as bar

REV=Path(__file__).resolve().parents[1]/'revisiones'
DATA=REV/'02A-Janis-v04'
DEST=REV/'02A-Bar-A-v04.mp4'

def mix():
    sr=bar.SR
    track=bar.read(REV/'02A-Bar-A-v03.mp4')[:25*sr].copy()
    x=bar.read(DATA/'Janis-policy.wav')[round(.15*sr):round(1.30*sr)].copy()
    a,b=round(8.83*sr),round(9.99*sr)
    assert len(x)<=b-a and len(track)==25*sr
    def rms(segment):
        return np.sqrt(np.mean(segment**2))
    # Nivel de la primera frase del saludo. Conservar la pausa antes de Cristian.
    ref=track[round(11.46*sr):round(13.15*sr)]
    x*=min(.86/np.max(abs(x)), rms(ref)/rms(x[round(.1*sr):round(1.01*sr)]))
    edge=np.linspace(0.,1.,round(.035*sr))
    x[:len(edge)]*=edge
    x[-len(edge):]*=edge[::-1]
    track[a:b]=0
    track[a:a+len(x)]=x
    assert np.max(abs(track))<1
    return np.round(track*32767).astype('<i2')

def render():
    cards=bar.cards('A')
    cards[1]=(1.70,*cards[1][1:])
    cards=[(t,'JANIS' if en=='It’s policy.' else who,en,es) for t,who,en,es in cards]
    assert [name for t,name,en,es in cards if 8.8<t<16.5]==['JANIS','CRISTIAN','JANIS','JANIS','MORRISON']
    bar.cuts=[(t,shot,'LLEGADA AL BAR' if shot=='I3' else name) for t,shot,name in bar.cuts]
    with tempfile.TemporaryDirectory() as tmp:
        wav=Path(tmp)/'audio.wav'
        with wave.open(str(wav),'wb') as f:
            f.setparams((1,2,bar.SR,0,'NONE',''))
            f.writeframes(mix().tobytes())
        args=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720',
              '-r','24','-i','-','-i',str(wav),'-c:v','libx264','-preset','veryfast','-crf','16',
              '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(DEST)]
        with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
            for n in range(600):
                proc.stdin.write(bar.frame('A',n,cards))
        if proc.returncode:
            raise RuntimeError(DEST)

if __name__=='__main__':
    render()

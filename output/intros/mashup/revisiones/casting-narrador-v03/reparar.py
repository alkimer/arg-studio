from pathlib import Path
import wave
import numpy as np
D=Path(__file__).resolve().parent
with wave.open(str(D/'Voz-G-cinco-tomas.wav')) as f:
    assert (f.getframerate(),f.getnchannels(),f.getsampwidth())==(48000,2,2)
    x=np.frombuffer(f.readframes(f.getnframes()),'<i2').reshape(-1,2)
s=lambda t:round(t*48000)
def take(a,b):
    y=x[s(a):s(b)].astype(float)
    y[:480]*=np.linspace(0,1,480)[:,None]
    y[-480:]*=np.linspace(1,0,480)[:,None]
    return y
def save(i,y):
    with wave.open(str(D/f'G{i}-voz.wav'),'wb') as f:
        f.setparams((2,2,48000,0,'NONE','NONE'))
        f.writeframes(np.clip(y,-32768,32767).astype('<i2').tobytes())
for i in range(4):
    y=take(15*i,15*i+15)
    y[:s(.1)]=0
    if i==1:
        y[s(7.25):s(8)]*=np.linspace(1,0,s(.75))[:,None]
        y[s(8):s(8.25)]*=np.linspace(0,1,s(.25))[:,None]
        y[s(13.65):]*=np.linspace(1,0,len(y)-s(13.65))[:,None]
    save(i+1,y)
y=np.zeros((s(15),2))
for pos,a,b in [(.16,60.16,65.104),(6.14,66.275,67.20),(8,68,70.3),(10.55,55.55,58.7)]:
    part=take(a,b)
    if a==55.55:
        rms=lambda z:np.sqrt(np.mean(z.astype(float)**2))
        part*=rms(x[s(68.35):s(69.81)])/rms(x[s(53.38):s(54.78)])
    y[s(pos):s(pos)+len(part)]=part
save(5,y)

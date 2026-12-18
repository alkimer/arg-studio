"""Lecturas A y B de 00:27–00:52. Solo usa audio local y placas tipográficas."""
from pathlib import Path
from functools import lru_cache
import subprocess as sp
import tempfile
import wave
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1]/'revisiones/02A-Lectura-bar-v01'
MEDIA = Path.home()/'Documents/BlenderProjects/intro_media'
GUIDE = OUT/'guia1.mp3'
SR, FPS, W, H = 48000, 24, 1280, 720
DURATION = 25
# Fuente, inicio, fin y posición respecto de 00:27. No alterar el ritmo de voz.
EDITS = {
    'A': [(0, 2.98, 0), (3.24, 4.47, 3.04), (4.86, 6.51, 4.48),
          (6.86, 8.93, 6.48), (9.33, 10.45, 8.86)],
    'B': [(11.49, 17.44, 0), (17.80, 20.32, 7.47)]
}
BAR = [
    ('CRISTIAN_02.wav', 0, 1.22, 10),
    ('CLIP-1.2.mp4', 4.59, 9.60, 11.36),
    ('CLIP_3_1080p_20261008174155.mp4', 1.47, 6.56, 16.39),
    ('CLIP-M1_3C_1080p.mp4', 1.26, 4.22, 22.00)
]

@lru_cache(None)
def read(path):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(path),
        '-vn','-ar',str(SR),'-ac','1','-f','f32le','-']),dtype='<f4').astype(float)

def mix(version):
    rng = np.random.default_rng(1207)
    track = np.zeros(SR*DURATION)

    def add(x, at, peak=None):
        offset = round(at*SR)
        if peak:
            x = x * peak / np.max(abs(x))
        track[offset:offset+len(x)] += x

    def line(path, start, end, pos):
        x = read(path)[round(start*SR):round(end*SR)].copy()
        assert abs(len(x)/SR-(end-start)) < .02
        rms = np.sqrt(np.mean(x*x))
        x *= min(.098/rms, .86/abs(x).max())
        fade = np.linspace(0,1,round(SR*(.005 if path==GUIDE else .028)))
        x[:len(fade)] *= fade
        x[-len(fade):] *= fade[::-1]
        add(x,pos)

    for item in EDITS[version]:
        line(GUIDE,*item)
    for file,*item in BAR:
        line(MEDIA/file,*item)

    def noise(t, lo, hi):
        return signal.sosfilt(signal.butter(2,[lo,hi],fs=SR,btype='bandpass',output='sos'),
                              rng.normal(size=len(t)))

    def knock(at, freq, vol):
        t = np.arange(round(.19*SR))/SR
        x = np.sin(2*np.pi*freq*t)*np.exp(-28*t)
        x += noise(t,130,600)*np.exp(-23*t)*3 + noise(t,700,4300)*np.exp(-95*t)
        add(x,at,vol)

    def cloth(at, length, vol):
        t = np.arange(round(length*SR))/SR
        x = (noise(t,120,680)+.19*noise(t,600,5700))*np.sin(np.pi*t/length)**1.7
        add(x,at,vol)

    knock(1.59 if version=='A' else 1.53, 148, .28)
    # La versión A apenas deja lugar para dos roces de tela y un golpe.
    if version=='A':
        cloth(6.05,.24,.18)
        knock(6.26,95,.14)
        cloth(6.32,.22,.15)
    else:
        cloth(5.85,.36,.21)
        knock(6.18,82,.18)
        knock(6.50,90,.16)
        t=np.arange(round(.36*SR))/SR
        scrape=(noise(t,280,1200)+.15*np.sin(2*np.pi*(345*t-110*t*t)))
        add(scrape*np.sin(np.pi*t/.36)**2,6.67,.115)
        knock(6.96,138,.19)
        cloth(7.03,.45,.24)
    assert np.max(abs(track)) < 1
    return np.round(track*32767).astype('<i2')

def cards(v):
    return [
        (0,'EMPLEADA','Death by piano.','Muerte por piano.'),
        (1.61 if v=='A' else 1.54,'EMPLEADA','Music Department.','Departamento de Música.'),
        (3 if v=='A' else 3.08,'CRISTIAN','How do I get there?','¿Y cómo llego?'),
        *([(4.46,'EMPLEADA','Transportation is included.','El traslado está incluido.'),
           (6.08,'','',''),(6.49,'CRISTIAN','Was the bag really necessary?','¿Era necesaria la bolsa?')] if v=='A' else
          [(4.64,'EMPLEADA','Delivery’s included.','El envío está incluido.'),
           (5.96,'','',''),(7.46,'CRISTIAN','In a bag?','¿En una bolsa?')]),
        (8.87 if v=='A' else 8.91,'MORRISON','It’s policy.','Es el reglamento.'),
        (10,'CRISTIAN','What is this place?','¿Qué es este lugar?'),
        (11.39,'JANIS','Welcome to Bar 27.','Bienvenido al Bar 27.'),
        (13.44,'JANIS','Home of the rockers\nwho died at 27.','Acá vivimos los rockeros que murieron a los 27.'),
        (16.41,'MORRISON','We’ll give you your life back.','Te devolvemos la vida.'),
        (18.23,'MORRISON','In return, give real music\nback to the world.','A cambio, devolvele la música real al mundo.'),
        (22,'HENDRIX','Reunite your old rock band.','Reuní a tu vieja banda.'),
        (23.76,'HENDRIX','Record a rock song.','Grabá un tema de rock.')
    ]

@lru_cache(None)
def font(name, size):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+name+'.ttf',size)

ink,cream,gold,aqua,dim = '#0b2025','#fff0d6','#ffa662','#8ed0c8','#94aeb0'
cuts = [(0,'B5','EXPEDIENTE'),(6,'I3','TRASLADO'),(10,'B6','BIENVENIDA'),
        (16,'I4','OFERTA'),(22,'B7','ENCARGO')]
def frame(v, n, cues):
    s=n/FPS
    _,who,en,es = next(c for c in reversed(cues) if c[0]<=s)
    _,shot,title = next(c for c in reversed(cuts) if c[0]<=s)
    image=Image.new('RGB',(W,H),ink if who else '#020808')
    d=ImageDraw.Draw(image)
    def label(x,y,t,size,color,face='Arial Bold',anchor='mm'):
        f=font(face,size)
        assert max(d.textlength(line,font=f) for line in t.splitlines() or [''])<W-125
        d.multiline_text((x,y),t,font=f,fill=color,anchor=anchor,align='center',spacing=10)
    label(68,61,'DOCE OYENTES    /    02A',22,cream,anchor='lm')
    label(1212,61,('A    /    GUION 07' if v=='A' else 'B    /    ENVÍO INCLUIDO'),22,gold,anchor='rm')
    d.line((68,103,1212,103),'#345057',2)
    if who:
        label(640,202,'  '.join(who),23,aqua)
        label(640,337,en,65,cream,'Georgia')
        d.line((606,448,674,448),gold,3)
        label(640,508,es,35,'#c6ddda','Arial')
    label(68,595,shot+'    /    '+title,19,dim,anchor='lm')
    label(640,595,'VOZ GUÍA' if s<10 else 'TOMAS DE REFERENCIA',16,dim)
    label(1212,595,f'00:{27+n//FPS:02d}:{n%FPS:02d}',23,cream,'Courier New Bold','rm')
    for a,b in zip([x[0] for x in cuts],[6,10,16,22,25]):
        x=68+round(1144*a/25)
        y=68+round(1144*b/25)-5
        d.rectangle((x,632,y,637),'#35575b')
        if s>=a:
            d.rectangle((x,632,min(y,68+round(1144*(s+1/FPS)/25)),637),gold)
    return image.tobytes()

def render(v):
    with tempfile.TemporaryDirectory() as tmp:
        wav=Path(tmp)/'mix.wav'
        with wave.open(str(wav),'wb') as f:
            f.setparams((1,2,SR,0,'NONE',''))
            f.writeframes(mix(v).tobytes())
        dest=OUT/f'02A-Bar-{v}-v01.mp4'
        cmd=['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}',
             '-r',str(FPS),'-i','-','-i',str(wav),'-c:v','libx264','-preset','veryfast',
             '-pix_fmt','yuv420p','-crf','16','-c:a','aac','-b:a','192k','-movflags','+faststart',str(dest)]
        cues=cards(v)
        with sp.Popen(cmd,stdin=sp.PIPE) as p:
            for n in range(FPS*DURATION):
                p.stdin.write(frame(v,n,cues))
        if p.returncode:
            raise RuntimeError(dest)

if __name__=='__main__':
    for v in 'BA':
        render(v)

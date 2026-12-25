"""C3 v02. Corte de camilla a rayo en ambos idiomas. Todos los rangos son semiabiertos."""
import csv
import os
from pathlib import Path
import subprocess as sp
import sys
import tempfile

import cv2 as cv
import numpy as np

D = Path(__file__).resolve().parent
R = D.parent
sys.path.insert(0, str(R / 'mashup-candidato-3/idiomas'))
cwd = Path.cwd()
import textos_1 as sty
os.chdir(cwd)

RAY = R / 'trailer-maqueta-v03/capturas/ray-v03.mp4'
BASE = R / 'mashup-candidato-2/Base-v15.mov'
G1 = R / 'casting-narrador-v03/G1-voz.wav'
SONG = Path.home() / "UnityProjects/ARG2026/Assets/StreamingAssets/Musica/[MGO]/I don't look back.mp3"
CUT, FIRST, CHANGE, END = 1148, 64, 132, 222
POST, TOTAL, DRIVER, START = 1474, 3424, 1602, 932
SKIP = POST - CUT - (END - FIRST)
N = 2000  # 48 kHz / 24 fps


def audio(path, narr=False):
    fx = ['-af', 'highpass=f=58,loudnorm=I=-17.8:LRA=6:TP=-2.2'] if narr else []
    data = sp.check_output(['ffmpeg','-v','error','-i',path,*fx,'-vn','-ar','48000','-ac','2','-f','f32le','-'])
    return np.frombuffer(data, np.float32).reshape(-1, 2)


def soundtrack(tmp):
    orig = audio(BASE).copy()
    assert len(orig) == TOTAL*N
    # Misma apertura G1 y misma curva del montaje original.
    pts = [(4.38,0),(4.6,-3),(5.78,-6),(6.92,-6),(7.25,0)]
    a,b = round(4.38*48000), round(7.25*48000)
    orig[a:b] *= 10**(np.interp(np.arange(a,b)/48000,*zip(*pts))[:,None]/20)
    voice = audio(G1,True)[:round(7.8*48000)].copy()
    voice[:4800] *= np.linspace(0,1,4800)[:,None]
    voice[-9600:] *= np.linspace(1,0,9600)[:,None]
    orig[:len(voice)] += voice

    # La canción sigue de corrido hasta el chofer. Sustituir sólo la primera
    # cola musical debajo de su voz, preservando el segundo pasaje y LIVE.
    song = audio(SONG)
    def phrase(frame, length):
        offset = 4800 + (frame - START)*N
        return song[offset:offset+length]
    stop = DRIVER - SKIP
    x = phrase(START+1, (DRIVER-START-1)*N)
    y = orig[(START+1)*N:DRIVER*N]
    gain = np.sum(x*y,dtype='f8')/np.sum(x*x,dtype='f8')
    error = np.max(np.abs(gain*x-y))
    print('Ganancia y error máximo del tramo musical', gain, error, flush=True)
    assert error < 1e-5
    mix = np.concatenate((orig[:stop*N], orig[DRIVER*N:]))
    size = 100*N
    env = 10**(np.interp(np.arange(size)/N,[0,4,75,99],[0,-23,-32,-75])/20)
    env[-240:] *= np.linspace(1,0,240)
    mix[stop*N:stop*N+size] += (phrase(stop,size)-phrase(DRIVER,size))*(gain*env[:,None])
    assert np.array_equal(mix[(stop+100)*N:], orig[(DRIVER+100)*N:])
    assert len(mix)==(TOTAL-SKIP)*N
    raw = tmp/'audio.raw'
    mix.tofile(raw)
    dest = tmp/'mix.m4a'
    sty.run('-f','f32le','-ar','48000','-ac','2','-i',raw,'-af',
            'alimiter=limit=0.89:level=false:latency=true','-c:a','aac','-b:a','256k',dest)
    return dest


def render_ray(lang, src, dest):
    sty.rng = np.random.default_rng(73)
    sty.title(sty.lines[lang][0])
    cap = cv.VideoCapture(str(RAY))
    cap.set(cv.CAP_PROP_POS_FRAMES,FIRST)
    # Mantener Menú / Parlante localizados cuando retorna la interfaz.
    ui = cv.VideoCapture(str(src))
    ui.set(cv.CAP_PROP_POS_FRAMES, POST-END+182)
    enc = sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24',
                    '-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast',
                    '-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709',
                    '-color_primaries','bt709','-video_track_timescale','24000',dest],stdin=sp.PIPE)
    try:
        for n in range(FIRST,END):
            if n in (FIRST,CHANGE):
                col,alpha,shade = sty.title(sty.lines[lang][1 if n==FIRST else 2])
                mul = cv.cvtColor(np.uint8((1-shade)*(255-alpha)),cv.COLOR_GRAY2BGR)
                add = cv.multiply(col,cv.cvtColor(alpha,cv.COLOR_GRAY2BGR),scale=1/255)
            ok,f = cap.read()
            assert ok
            if n>=182:
                ok,g = ui.read()
                assert ok and cv.absdiff(g[480:720],f[480:720]).mean()<10
                f[:440] = g[:440]
            enc.stdin.write(cv.add(cv.multiply(f,mul,scale=1/255),add).tobytes())
    finally:
        enc.stdin.close()
        cap.release()
        ui.release()
        assert enc.wait()==0


def verify(src,out):
    def frames(path):
        rows = sorted((int(p),h) for p,h in (r.split(b',',1) for r in sty.packets(path,'v')))
        assert all(p==i*1000 for i,(p,h) in enumerate(rows))
        return [h for p,h in rows]
    a,b = frames(src),frames(out)
    assert len(a)==TOTAL and len(b)==TOTAL-SKIP
    assert a[:CUT]==b[:CUT] and a[POST:]==b[POST-SKIP:]
    sty.run('-xerror','-i',out,'-f','null','-')
    print('Verificado',out.name,flush=True)


def build(lang, root, mix):
    tmp = root/lang
    tmp.mkdir()
    src = D/('trailer-candidato-3'+('-ES' if lang=='ES' else '')+'.mp4')
    out = tmp/(src.stem+'-v02.mp4')
    sty.run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',f'{CUT},{POST}',
            '-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',tmp/'s%d.mp4')
    render_ray(lang,src,tmp/'ray.mp4')
    parts = [('s0',CUT),('ray',END-FIRST),('s2',TOTAL-POST)]
    (tmp/'list').write_text(''.join(f"file {p}.mp4\nduration {n/24:.9f}\n" for p,n in parts))
    sty.run('-f','concat','-safe','0','-i',tmp/'list','-i',mix,'-map','0:v','-map','1:a','-c','copy',
            '-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000',
            '-video_track_timescale','24000','-metadata','title=La Babosa · trailer-candidato-3 · '+lang+' · v02',
            '-metadata:s:a:0','language=eng','-movflags','+faststart',out)
    verify(src,out)
    return out


if __name__ == '__main__':
    with tempfile.TemporaryDirectory(dir=D) as temp:
        root = Path(temp)
        mix = soundtrack(root)
        outputs = [build(lang,root,mix) for lang in ['EN','ES']]
        assert sty.packets(outputs[0],'a') == sty.packets(outputs[1],'a')
        for out in outputs:
            out.replace(D/out.name)
        with (D/'planos-v02.csv').open('w',newline='') as f:
            csv.writer(f).writerows([
                ['entrada_24fps','salida_exclusiva','fuente','desde','hasta_exclusivo','plano'],
                [0,CUT,'C3 EN/ES',0,CUT,'Apertura hasta Cristian de pie'],
                [CUT,CUT+CHANGE-FIRST,RAY.name,FIRST,CHANGE,'Apunta y dispara'],
                [CUT+CHANGE-FIRST,POST-SKIP,RAY.name,CHANGE,END,'Rock under'],
                [POST-SKIP,TOTAL-SKIP,'C3 EN/ES',POST,TOTAL,'Desde placa de género hasta Wipi']])

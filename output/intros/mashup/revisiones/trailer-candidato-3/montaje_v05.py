"""Candidato 3, v05. Reclamo mudo en casa antes de la réplica original de Wipi."""
from pathlib import Path
import csv
import subprocess as sp
import tempfile
import cv2 as cv
import numpy as np
import montaje_v03 as v3
from montaje_v04 import MAP, CUT, WIPI, END, frames
from montaje_v02 import D, sty, audio, SONG, DRIVER, START, SKIP as MORGUE, N

HOME = D.parents[3]/'cinematicas/cin_casa_reencuentro/grabacion/reencuentro-casa-v05.mp4'
# TC de la v03. La toma muda sustituye los 96 f de estación y los 24 f de espera
# antes del diálogo. El reclamo termina en el f 625 de la captura larga.
LEAD, SOURCE, LENGTH = 24, 540, 96
DROP = WIPI+LEAD-CUT-LENGTH
BACK = CUT+LENGTH
BAND = WIPI+160
TOTAL = END-DROP
assert DROP==24 and HOME.exists()


def mixdown(tmp):
    v3.soundtrack(tmp)
    old=np.fromfile(tmp/'mix.raw',np.float32).reshape(-1,2)
    song=audio(SONG)
    x=song[4800+N:4800+101*N]
    y=old[(START+1)*N:(START+101)*N]
    gain=np.sum(x*y,dtype='f8')/np.sum(x*x,dtype='f8')
    assert np.max(abs(gain*x-y)) < 1e-5
    # Recalcular sólo la segunda entrada musical debajo del chofer. El tema
    # continúa a -3 dB durante la placa y baja a -15 dB para la réplica.
    first=DRIVER+55-MORGUE
    offset=round(131.4*48000)-(3020-84-DRIVER-55-v3.SKIP)*N
    t=np.arange((BACK+5-first)*N)/N+first
    def bed(shift,duck):
        pts=[(first,-75),(DRIVER+99-MORGUE,-32),(MAP-12,-24),(MAP+5,-3),(duck,-3),(duck+21,-15)]
        env=10**(np.interp(t,*zip(*pts))/20)
        env[:240]*=np.linspace(0,1,240)
        i=offset+shift*N
        return song[i:i+len(t)]*(gain*env[:,None])
    bed0=bed(0,WIPI-3)
    bed1=bed(DROP,BACK-16)
    mix=np.concatenate([old[:CUT*N],old[(CUT+DROP)*N:]])
    a=(CUT-first)*N
    residual=old[first*N:CUT*N]-bed0[:a]
    assert np.max(abs(residual[(MAP-first)*N:]))<1e-5
    mix[first*N:CUT*N]=residual+bed1[:a]
    mix[CUT*N:BACK*N]=bed1[a:a+LENGTH*N]
    # Recuperar suavemente el ambiente del original antes de que empiece la voz.
    tail=mix[BACK*N:(BACK+5)*N]
    fade=np.linspace(0,1,len(tail))[:,None]
    tail[:]=bed1[-len(tail):]*(1-fade)+tail*fade
    assert np.max(abs(mix[CUT*N:BACK*N]-bed1[a:a+LENGTH*N]))<1e-6
    assert np.array_equal(mix[(BACK+5)*N:],old[(WIPI+LEAD+5)*N:])
    assert len(mix)==TOTAL*N
    mix.tofile(tmp/'v05.raw')
    dest=tmp/'v05.m4a'
    sty.run('-f','f32le','-ar','48000','-ac','2','-i',tmp/'v05.raw','-af',
            'alimiter=limit=0.89:level=false:latency=true','-c:a','aac','-b:a','256k',dest)
    return dest


def shot(lang,src,dest):
    sty.rng=np.random.default_rng(73)
    for line in sty.lines[lang]:
        col,alpha,shade=sty.title(line)
    mul=cv.cvtColor(np.uint8((1-shade)*(255-alpha)),cv.COLOR_GRAY2BGR)
    add=cv.multiply(col,cv.cvtColor(alpha,cv.COLOR_GRAY2BGR),scale=1/255)
    long=cv.VideoCapture(str(HOME))
    long.set(1,SOURCE)
    short=cv.VideoCapture(str(src))
    short.set(1,WIPI+LEAD)
    enc=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24',
        '-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast',
        '-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709',
        '-color_primaries','bt709','-video_track_timescale','24000',dest],stdin=sp.PIPE)
    try:
        for i in range(LENGTH):
            ok,f=long.read()
            assert ok and f.shape==(1080,1920,3)
            # Encuadre fijo de los dos personajes. El texto queda sobre el sillón.
            f=cv.resize(f[186:960,484:1860],(1920,1080),interpolation=cv.INTER_LANCZOS4)
            title=cv.add(cv.multiply(f,mul,scale=1/255),add)
            opacity=min(1,(LENGTH-3-i)/6)
            if opacity>0:
                f=cv.addWeighted(f,1-opacity,title,opacity,0)
            enc.stdin.write(f.tobytes())
        for i in range(WIPI+LEAD,BAND):
            ok,f=short.read()
            assert ok
            enc.stdin.write(f.tobytes())
    finally:
        enc.stdin.close()
        long.release()
        short.release()
        assert enc.wait()==0


def render(root,lang,mix):
    tmp=root/lang
    tmp.mkdir()
    stem='trailer-candidato-3'+('-ES' if lang=='ES' else '')
    src=D/(stem+'-v03.mp4')
    out=tmp/(stem+'-v05.mp4')
    sty.run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',f'{CUT},{BAND}',
            '-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',tmp/'s%d.mp4')
    shot(lang,src,tmp/'casa.mp4')
    parts=[('s0',CUT),('casa',BAND-DROP-CUT),('s2',END-BAND)]
    (tmp/'list').write_text(''.join(f'file {p}.mp4\nduration {n/24:.9f}\n' for p,n in parts))
    sty.run('-f','concat','-safe','0','-i',tmp/'list','-i',mix,'-map','0:v','-map','1:a','-c','copy',
            '-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000',
            '-video_track_timescale','24000','-metadata','title=La Babosa · trailer-candidato-3 · '+lang+' · v05',
            '-metadata:s:a:0','language=eng','-movflags','+faststart',out)
    a,b=frames(src),frames(out)
    assert len(a)==END and len(b)==TOTAL
    assert a[:CUT]==b[:CUT] and a[BAND:]==b[BAND-DROP:]
    sty.run('-xerror','-i',out,'-f','null','-')
    print('Verificado',out.name,flush=True)
    return out


if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=D) as tmp:
        root=Path(tmp)
        mix=mixdown(root)
        outputs=[render(root,lang,mix) for lang in ['ES','EN']]
        assert sty.packets(outputs[0],'a')==sty.packets(outputs[1],'a')
        reviews=[]
        for i,out in enumerate(outputs):
            review=root/('prueba-disculpa-wipi-'+('ES' if i==0 else 'EN')+'-v05.mp4')
            start=CUT-36
            n=BAND-DROP+66-start
            sty.run('-ss',str(start/24),'-i',out,'-t',str(n/24),'-map','0:v','-map','0:a',
                    '-c:v','libx264','-crf','16','-preset','veryfast','-c:a','aac','-b:a','256k',
                    '-video_track_timescale','24000','-metadata','title=La Babosa · Disculpa a Wipi · v05',
                    '-movflags','+faststart',review)
            assert len(frames(review))==n
            sty.run('-xerror','-i',review,'-f','null','-')
            reviews.append(review)
        for out in outputs+reviews:
            out.replace(D/out.name)
        with (D/'planos-v05.csv').open('w',newline='') as f:
            csv.writer(f).writerows([
                ['entrada_24fps','salida_exclusiva','fuente','desde','hasta_exclusivo','plano'],
                [0,CUT,'C3 v03 EN/ES',0,CUT,'Apertura hasta el mapa'],
                [CUT,BACK,str(HOME),SOURCE,SOURCE+LENGTH,'Reclamo sin voz con texto de disculpa'],
                [BACK,BAND-DROP,'C3 v03 EN/ES',WIPI+LEAD,BAND,'Voz y abrazo originales'],
                [BAND-DROP,TOTAL,'C3 v03 EN/ES',BAND,END,'Placa de la banda hasta el final']])

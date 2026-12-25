"""C3 v03 · De la placa a la pregunta. Entradas y salidas en cuadros a 24 fps."""
import csv
import subprocess as sp
import tempfile
from pathlib import Path

import cv2 as cv
import numpy as np
from PIL import ImageFont
import montaje_v02 as prev
from montaje_v02 import D, N, sty, audio

# Referencias al video v02. El plano de respuesta termina en el siguiente I-frame.
CUT, QUESTION, JIM, END, TOTAL = 2108, 2265, 2350, 2452, 3256
SKIP = QUESTION - CUT
EN = 'Do you guys remember our band, La Babosa?'
ES = '¿Se acuerdan de nuestra banda, La Babosa?'
PROJECT = Path.home()/'UnityProjects/ARG2026/Assets/ARG2026'
FONT = PROJECT/'UI/Fonts/Chunkfive.otf'


def soundtrack(tmp):
    """Rehacer las dos entradas bajo el chofer desde la mezcla ALAC de origen."""
    orig = audio(prev.BASE).copy()
    pts = [(4.38,0),(4.6,-3),(5.78,-6),(6.92,-6),(7.25,0)]
    a,b = round(4.38*48000), round(7.25*48000)
    orig[a:b] *= 10**(np.interp(np.arange(a,b)/48000,*zip(*pts))[:,None]/20)
    voice = audio(prev.G1,True)[:round(7.8*48000)].copy()
    voice[:4800] *= np.linspace(0,1,4800)[:,None]
    voice[-9600:] *= np.linspace(1,0,9600)[:,None]
    orig[:len(voice)] += voice

    song = audio(prev.SONG)
    driver, start = prev.DRIVER, prev.START
    def phrase(frame, length):
        offset = 4800 + (frame - start)*N
        return song[offset:offset+length]
    x = phrase(start+1, (driver-start-1)*N)
    y = orig[(start+1)*N:driver*N]
    gain = np.sum(x*y,dtype='f8')/np.sum(x*x,dtype='f8')
    assert np.max(np.abs(gain*x-y)) < 1e-5
    size = 100*N
    env = 10**(np.interp(np.arange(size)/N,[0,4,75,99],[0,-23,-32,-75])/20)
    env[-240:] *= np.linspace(1,0,240)
    orig[driver*N:driver*N+size] += (phrase(driver-prev.SKIP,size)-phrase(driver,size))*(gain*env[:,None])

    # Segundo pasaje. La posición del último acorde respecto de LIVE queda fija.
    resume, live = driver+55, 3020
    entry, exit_ = CUT+prev.SKIP, QUESTION+prev.SKIP
    offset = round(131.400*48000)-(live-84-resume)*N
    length = (entry-resume)*N
    pts = [(resume,-75),(driver+99,-32),(1830,-24),(1847,-3),(2047,-3),
           (2068,-15),(2148,-15),(2182,-3),(2264,-3),(2276,0)]
    fade = 10**(np.interp(resume+np.arange(length)/N,*zip(*pts))/20)
    fade[:240] *= np.linspace(0,1,240)
    later = offset+SKIP*N
    assert later+length==offset+(exit_-resume)*N
    # Comprobar que la pista aislada empalma exactamente con la original a plena ganancia.
    err = np.max(np.abs(orig[entry*N:2620*N]-gain*song[offset+length:offset+(2620-resume)*N]))
    print('Error máximo de alineación de la canción',err,flush=True)
    assert err<1e-5
    orig[resume*N:entry*N] += (song[later:later+length]-song[offset:offset+length])*(gain*fade[:,None])
    mix = np.concatenate((orig[:(driver-prev.SKIP)*N],orig[driver*N:entry*N],orig[exit_*N:]))
    assert len(mix)==(TOTAL-SKIP)*N
    assert np.max(np.abs(mix[CUT*N:(CUT+187)*N]-gain*song[later+length:later+length+187*N]))<1e-5
    mix.tofile(tmp/'mix.raw')
    dest = tmp/'mix.m4a'
    sty.run('-f','f32le','-ar','48000','-ac','2','-i',tmp/'mix.raw','-af',
            'alimiter=limit=0.89:level=false:latency=true','-c:a','aac','-b:a','256k',dest)
    return dest


def workshop(src,dest,lang):
    # Usar la caja y el nombre originales. Cambiar solamente la fila de texto.
    import os
    cwd=Path.cwd()
    import localizar as loc
    os.chdir(cwd)
    spanish=lang=='ES'
    line=ES if spanish else EN
    cap=cv.VideoCapture(str(src))
    cap.set(cv.CAP_PROP_POS_FRAMES, QUESTION)
    enc=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-pix_fmt','bgr24',
                  '-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','veryfast',
                  '-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709',
                  '-color_primaries','bt709','-video_track_timescale','24000',dest],stdin=sp.PIPE)
    from PIL import Image,ImageDraw
    ft=ImageFont.truetype(str(FONT),25)
    assert ft.getlength(EN)<920
    try:
        for i in range(END-QUESTION):
            ok,frame=cap.read()
            assert ok
            if i==0:
                blank=frame[879:914,480:1290].copy()
            if not spanish and i==1:
                # En el cuadro 0 la caja aún está entrando. El cuadro 1 ya tiene
                # la opacidad final y sólo lleva la D inicial en los primeros 18 px.
                steady=frame[879:914,480:1290].copy()
                x=blank[:,28:620].reshape(-1,3).astype(float)
                y=steady[:,28:620].reshape(-1,3).astype(float)
                gain=(x*y).sum(0)/(x*x).sum(0)
                steady[:,:22]=np.clip(blank[:,:22]*gain,0,255).astype('uint8')
                blank=steady
            if i<JIM-QUESTION:
                text=line[:1+int(i*(len(line)-1)/33)]
                if spanish:
                    loc.A=frame
                    loc.rect(238,438,722,459,'#131818')
                    loc.text(text,246,449,32,930,'#ffffff',loc.ar,left=True)
                else:
                    patch=Image.fromarray(blank[:,:,::-1])
                    ImageDraw.Draw(patch).text((0,29),text,font=ft,anchor='ls',fill=(255,255,255))
                    frame[879:914,480:1290]=np.asarray(patch)[:,:,::-1]
            enc.stdin.write(frame.tobytes())
    finally:
        cap.release()
        enc.stdin.close()
        assert enc.wait()==0


def render(root,lang,mix):
    tmp=root/lang
    tmp.mkdir()
    stem='trailer-candidato-3'+('-ES' if lang=='ES' else '')
    src=D/(stem+'-v02.mp4')
    out=tmp/(stem+'-v03.mp4')
    sty.run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',f'{CUT},{END}',
            '-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',tmp/'s%d.mp4')
    workshop(src,tmp/'jim.mp4',lang)
    parts=[('s0',CUT),('jim',END-QUESTION),('s2',TOTAL-END)]
    (tmp/'list').write_text(''.join(f'file {p}.mp4\nduration {n/24:.9f}\n' for p,n in parts))
    sty.run('-f','concat','-safe','0','-i',tmp/'list','-i',mix,'-map','0:v','-map','1:a','-c','copy',
            '-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000',
            '-video_track_timescale','24000','-metadata','title=La Babosa · trailer-candidato-3 · '+lang+' · v03',
            '-metadata:s:a:0','language=eng','-movflags','+faststart',out)
    def frames(path):
        rows=sorted((int(p),h) for p,h in (r.split(b',',1) for r in sty.packets(path,'v')))
        assert all(p==i*1000 for i,(p,h) in enumerate(rows))
        return [h for p,h in rows]
    a,b=frames(src),frames(out)
    assert len(a)==TOTAL and len(b)==TOTAL-SKIP
    assert a[:CUT]==b[:CUT] and a[END:]==b[END-SKIP:]
    sty.run('-xerror','-i',out,'-f','null','-')
    print('Verificado',out.name,flush=True)
    return out


if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=D) as tmp:
        root=Path(tmp)
        mix=soundtrack(root)
        outputs=[render(root,lang,mix) for lang in ['EN','ES']]
        assert sty.packets(outputs[0],'a')==sty.packets(outputs[1],'a')
        for out in outputs:
            out.replace(D/out.name)
        with (D/'planos-v03.csv').open('w',newline='') as f:
            csv.writer(f).writerows([
                ['entrada_24fps','salida_exclusiva','fuente','desde','hasta_exclusivo','plano'],
                [0,CUT,'C3 v02 EN/ES',0,CUT,'Hasta placa de la banda inclusive'],
                [CUT,JIM-SKIP,'C3 v02 EN/ES',QUESTION,JIM,'Cristian · diálogo 602'],
                [JIM-SKIP,END-SKIP,'C3 v02 EN/ES',JIM,END,'Jim · diálogo 603'],
                [END-SKIP,TOTAL-SKIP,'C3 v02 EN/ES',END,TOTAL,'Desde el teléfono hasta Wipi']])

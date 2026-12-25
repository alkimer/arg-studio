"""Prueba de montaje. Del mapa a Wipi. Rangos semiabiertos a 24 fps."""
import csv
import tempfile
from pathlib import Path
import numpy as np
import montaje_v03 as v3
from montaje_v02 import D, N, sty, audio, SONG, BASE, DRIVER, START, SKIP as MORGUE

MAP, CUT, WIPI, BAND, END = 1674, 1786, 1882, 2042, 3099
DELTA = WIPI - CUT
FRAMES = END - DELTA
REVIEW = 'prueba-mapa-wipi-ES-v04.mp4'


def mixdown(tmp):
    # Reusar la mezcla sin comprimir que generó la v03, incluidos G1 y las voces.
    v3.soundtrack(tmp)
    old = np.fromfile(tmp/'mix.raw',np.float32).reshape(-1,2)
    assert len(old)==END*N
    song = audio(SONG)
    a = START+1
    x = song[4800+N:4800+101*N]
    y = old[a*N:(a+100)*N]
    gain = np.sum(x*y,dtype='f8')/np.sum(x*x,dtype='f8')
    assert np.max(np.abs(gain*x-y))<1e-5
    # El segundo pasaje arranca bajo la voz del chofer. Adelantar su punto
    # de lectura cuatro segundos y conservar el acorde de LIVE y la voz de Wipi.
    first = DRIVER+55-MORGUE
    offset = round(131.400*48000)-(3020-84-DRIVER-55-v3.SKIP)*N
    length = (CUT-first)*N
    t = np.arange(length)/N+first
    def curve(w):
        points=[(first,-75),(DRIVER+99-MORGUE,-32),(MAP-12,-24),(MAP+5,-3),(w-3,-3),(w+18,-15)]
        fade = 10**(np.interp(t,*zip(*points))/20)
        fade[:240] *= np.linspace(0,1,240)
        return fade[:,None]
    pre = song[offset:offset+length]*gain*curve(WIPI)
    post = song[offset+DELTA*N:offset+DELTA*N+length]*gain*curve(CUT)
    residual = old[first*N:CUT*N]-pre
    assert np.max(abs(residual[(MAP-first)*N:]))<1e-5
    out = np.concatenate([old[:CUT*N],old[WIPI*N:]])
    out[first*N:CUT*N] = residual + post
    assert np.array_equal(out[CUT*N:],old[WIPI*N:])
    assert len(out)==FRAMES*N
    # Verificar la continuidad del tema entre el mapa y la primera frase.
    i = offset + (WIPI-first)*N
    expected = song[i-24*N:i+18*N]*gain
    expected *= 10**(np.interp(np.arange(-24*N,18*N)/N,[-3,18],[-3,-15])[:,None]/20)
    # La captura original aporta voz y ambiente desde el primer cuadro de Wipi.
    # Comprobar por separado que el residuo coincide con el audio de esa toma.
    master = next((Path.home()/'Documents/BlenderProjects/exports/mashup').glob('*20_EN_subES_2026-12-23.mp4'))
    voice = audio(master)[2801*N:(2801+18)*N].copy()
    voice[:300] *= np.linspace(0,1,300)[:,None]
    scale = gain*np.sqrt(np.mean(song**2))/.13
    expected[24*N:] += voice*scale
    err = np.max(np.abs(out[(CUT-24)*N:(CUT+18)*N]-expected))
    print('Error máximo en la transición',err,flush=True)
    assert err<1e-5
    out.tofile(tmp/'v04.raw')
    dest = tmp/'v04.m4a'
    sty.run('-f','f32le','-ar','48000','-ac','2','-i',tmp/'v04.raw','-af',
            'alimiter=limit=0.89:level=false:latency=true','-c:a','aac','-b:a','256k',dest)
    return dest


def frames(path):
    rows=sorted((int(p),h) for p,h in (r.split(b',',1) for r in sty.packets(path,'v')))
    assert all(p==i*1000 for i,(p,h) in enumerate(rows))
    return [h for p,h in rows]


def render(root,lang,mix):
    tmp=root/lang
    tmp.mkdir()
    stem='trailer-candidato-3'+('-ES' if lang=='ES' else '')
    src=D/(stem+'-v03.mp4')
    out=tmp/(stem+'-v04.mp4')
    sty.run('-i',src,'-map','0:v','-c','copy','-f','segment','-segment_frames',f'{CUT},{WIPI}',
            '-reset_timestamps','1','-segment_format_options','video_track_timescale=24000',tmp/'s%d.mp4')
    parts=[('s0',CUT),('s2',END-WIPI)]
    (tmp/'list').write_text(''.join(f'file {p}.mp4\nduration {n/24:.9f}\n' for p,n in parts))
    sty.run('-f','concat','-safe','0','-i',tmp/'list','-i',mix,'-map','0:v','-map','1:a','-c','copy',
            '-bsf:v','setts=pts=round((PTS-STARTPTS)/1000)*1000:dts=round((DTS-STARTDTS)/1000)*1000-2000:duration=1000',
            '-video_track_timescale','24000','-metadata','title=La Babosa · trailer-candidato-3 · '+lang+' · v04',
            '-metadata:s:a:0','language=eng','-movflags','+faststart',out)
    a,b=frames(src),frames(out)
    assert len(a)==END and len(b)==FRAMES
    assert a[:CUT]+a[WIPI:]==b
    sty.run('-xerror','-i',out,'-f','null','-')
    print('Verificado',out.name,flush=True)
    return out


if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=D) as tmp:
        root=Path(tmp)
        mix=mixdown(root)
        outputs=[render(root,lang,mix) for lang in ['EN','ES']]
        assert sty.packets(outputs[0],'a')==sty.packets(outputs[1],'a')
        review=root/REVIEW
        # Del primer cuadro de mapa al último de la placa de la banda.
        n=BAND-DELTA+66-MAP
        sty.run('-ss',str(MAP/24),'-i',outputs[1],'-t',str(n/24),'-map','0:v','-map','0:a',
                '-c:v','libx264','-crf','16','-preset','veryfast','-c:a','aac','-b:a','256k',
                '-video_track_timescale','24000','-metadata','title=La Babosa · Prueba mapa y Wipi · ES v04',
                '-movflags','+faststart',review)
        assert len(frames(review))==n
        sty.run('-xerror','-i',review,'-f','null','-')
        for out in outputs+[review]:
            out.replace(D/out.name)
        with (D/'planos-v04.csv').open('w',newline='') as f:
            csv.writer(f).writerows([
                ['entrada_24fps','salida_exclusiva','fuente','desde','hasta_exclusivo','plano'],
                [0,MAP,'C3 v03 EN/ES',0,MAP,'Apertura hasta el chofer'],
                [MAP,CUT,'C3 v03 EN/ES',MAP,CUT,'Mapa y viaje a Felipe Solá'],
                [CUT,BAND-DELTA,'C3 v03 EN/ES',WIPI,BAND,'Reencuentro y abrazo con Wipi'],
                [BAND-DELTA,FRAMES,'C3 v03 EN/ES',BAND,END,'Placa de la banda hasta el final']])

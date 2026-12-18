"""Pruebas de lectura del plan 07. Ejecutar desde la intro con Python de Anaconda."""
from pathlib import Path
import subprocess as sp, tempfile, math, os
from functools import lru_cache
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io.wavfile import write
from PIL import Image, ImageFont, ImageDraw
os.chdir(Path(__file__).resolve().parents[1])
rev=Path('revisiones')
out=rev/'04A-Oferta-v01'
out.mkdir(exist_ok=True)
media=Path.home()/'Documents/BlenderProjects/intro_media'
bar=rev/'02A-Bar-A-v06.mp4'
band=rev/'03B-I5-Ensayo-v01B.mp4'
end=rev/'03B-Pub-tras-el-telon-v04.mp4'
pick='arte/C-GIRA/instrumentos/01C-Pua-naranja-B-blanca-desgaste-leve-v05.png'
mic='arte/I7/v01/03B-I7-Microfono-v01.png'
road='../../mapas/mapa_general/mapa-general-v2.png'
S=48000
def sound(file,t,duration):
    raw=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(file),'-vn','-t',str(duration),'-ac','2','-ar',str(S),'-f','f32le','-'])
    y=np.frombuffer(raw,'<f4').reshape(-1,2)
    assert len(y)==round(S*duration),(file,len(y))
    return y
def mix(v,dst):
    m=np.zeros((31*S,2))
    # 38–43,36 mantiene el saludo y los seis cuadros que invaden I4.
    b=sound(bar,11,14)
    if v=='A':
        m[:14*S]=b
        line=sound(media/'CLIP-M2_3D_1080p.mp4',.94,2.92).copy()
        ramp=np.linspace(0,1,1440)
        line[:1440]*=ramp[:,None]
        line[-1440:]*=ramp[::-1,None]
        line*=min(.098/np.mean(line**2)**.5,.8/np.abs(line).max())
        k=round(18.57*S)
        m[k:k+len(line)]=line
    else:
        stop=round(5.36*S)
        m[:stop]=b[:stop]
        m[stop-900:stop]*=np.linspace(1,0,900)[:,None]
    # Sonidos de guía locales, sin voces de reemplazo.
    rng=np.random.default_rng(44)
    def fx(start,z,peak):
        k=round((start-38)*S)
        m[k:k+len(z)]+=(z*peak/np.max(abs(z)))[:,None]
    def noise(t,l,h):
        return sosfilt(butter(2,[l,h],fs=S,btype='bandpass',output='sos'),rng.normal(size=len(t)))
    t=np.arange(14*S)/S
    fx(38,(noise(t,110,450)+.15*noise(t,1200,2800))*np.clip(t*3,0,1)*np.clip((14-t)*4,0,1),.018)
    t=np.arange(4*S)/S
    fx(48,(np.sin(2*np.pi*100*t)+.18*np.sin(2*np.pi*150*t)+noise(t,500,1900)*.7)*np.minimum(1,3*t)*np.minimum(1,40*(4-t)),.023)
    fx(56,noise(t,70,240)*np.sin(np.pi*t/4),.023)
    t=np.arange(9600)/S
    for at,f,a in [(45.38,1300,.059),(48.65,380,.14),(51,810,.074),(51.5,820,.117)]:
        fx(at,(np.sin(2*np.pi*f*t)+noise(t,800,5200)*1.5)*np.exp(-68*t),a)
    for at in [58,58.5,59,59.5]:
        fx(at,(noise(t,65,500)+.24*np.sin(2*np.pi*92*t))*np.exp(-27*t)+noise(t,1700,6300)*.4*np.exp(-145*t),.075)
    m[14*S:18*S]=sound(band,0,4)
    m[22*S:]=sound(end,0,9)
    assert np.max(abs(m))<1
    write(dst,S,np.round(m*32767).astype('<i2'))

# Capas tipográficas de video. Las tomas y el arte se componen en FFmpeg.
W,H=1920,1080
ivory='#ffefd2'; orange='#ffa14b'; teal='#98cdc1'
@lru_cache(None)
def font(face,s):
    return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+face+'.ttf',s)
din='DIN Condensed Bold'
def title(v,n):
    t=n/24+38
    im=Image.new('RGBA',(W,H))
    d=ImageDraw.Draw(im)
    def txt(x,y,text,size,c=ivory,f=din,anchor='lm'):
        ft=font(f,size)
        box=d.textbbox((x,y),text,font=ft,anchor=anchor)
        assert box[0]>0 and box[2]<W,(text,box)
        d.text((x+3,y+5),text,font=ft,fill=(0,0,0,160),anchor=anchor)
        d.text((x,y),text,font=ft,fill=c,anchor=anchor)
    if t<52:
        txt(142,96,'LA BABOSA    /    DOCE OYENTES',34,teal)
        txt(1778,96,'A    /    TOMAS ORIGINALES' if v=='A' else 'B    /    LECTURA EN PANTALLA',34,orange,din,'rm')
        d.line((142,147,1778,147),'#406060',2)
        if t<43:
            for r in [247,239,221,200,180,160,140,120,100]:
                d.ellipse((1440-r,530-r,1440+r,530+r),outline='#395051',width=2)
            txt(1440,425,'B A R',60,orange,din,'mm')
            txt(1440,597,'27',296,ivory,din,'mm')
            who='JANIS'
            lines=['Welcome to Bar 27.'] if t<40.45 else ['Home of the rockers','who died at 27.']
        elif t<49:
            who='MORRISON'
            if t<43.42: who=''; lines=[]
            elif t<45.48: lines=['We’ll give you','your life back.']
            elif v=='A': lines=['In return, give real music','back to the world.']
            else: lines=['You give the world','its music back.']
        else:
            who='HENDRIX'
            if v=='A': lines=['Reunite your old','rock band.'] if t<50.75 else ['Record a rock song.']
            else: lines=['We heard your records.'] if t<50.34 else ['Get the band','back together.']
            for i in range(30):
                y=685-i*11
                level=17+6*math.sin(t*13)+4*math.sin(t*21)
                for j in range(2):
                    x=1335+j*108
                    c=('#f76945' if i>24 else orange if i>18 else teal) if i<level+2*math.sin(25*t+j) else '#233f41'
                    d.rectangle((x,y,x+90,y+7),c)
            txt(1435,755,'L A   B A B O S A',39,ivory,din,'mm')
        txt(146,338,'  '.join(who),40,orange)
        for i,line in enumerate(lines): txt(140,487+i*114,line,83,ivory,'Georgia')
        d.line((142,927,1778,927),'#385254',4)
        d.line((142,927,142+int((t-38)/14*1636),927),orange,4)
    if 56<=t<58:
        if v=='A':
            txt(105,455,'RECORD IT LIVE.',117)
            txt(105,591,'IN FRONT OF AN AUDIENCE.',82,orange)
        elif t<57.5:
            txt(105,455,'Record one song.',75,ivory,'Georgia')
            if t>=57: txt(105,594,'Live.',109,orange,'Georgia Italic')
    if 58<=t<60:
        txt(960,450,'FOUR TOURS.',200,ivory,din,'mm')
        for i in range(4):
            if t>=58+.5*i:
                x=768+128*i
                d.ellipse((x-43,564,x+43,650),outline=orange,width=5)
                txt(x,611,str(i+1),55,orange,din,'mm')
        if v=='B': txt(960,772,'With an audience.',78,ivory,'Georgia Italic','mm')
    if 64<=t<65:
        txt(110,486,'ZERO',133)
        txt(110,617,'SHOWS.',133,orange)
    return im

def subtitles(v):
    cues=[(38.45,40.44,'Bienvenido al Bar 27.'),(40.45,43.25,'Acá vivimos los rockeros que murieron a los 27.'),(43.5,45.36,'Te devolvemos la vida.')]
    if v=='A':
        cues += [(45.48,48.7,'A cambio, devolvele la música real al mundo.'),(49,50.73,'Reuní a tu vieja banda.'),(50.75,51.99,'Grabá un tema de rock.'),(56.06,59.86,'Así el mundo entero volverá a recordar la música real.')]
    else:
        cues += [(45.48,48.7,'Vos devolvele la música al mundo.'),(49,50.33,'Escuchamos sus discos.'),(50.34,51.99,'Volvé a juntar a la banda.'),(56,57.5,'Graben un tema. En vivo.'),(58,59.9,'Con público.')]
    cues += [(66.042,66.92,'¿Alerta de tsunami?'),(67,68.98,'¡Cristian, estamos en La Pampa!')]
    def ts(t): return '00:00:%02d,%03d'%divmod(round((t-38)*1000),1000)
    path=out/f'ES-{v}.srt'
    path.write_text(''.join(f'{i}\n{ts(a)} --> {ts(b)}\n{line}\n\n' for i,(a,b,line) in enumerate(cues,1)))
    return path

def render(v,tmp):
    wav=tmp/f'{v}.wav'
    mix(v,wav)
    target=rev/f'04A-Oferta-v01{v}.mp4'
    filt="""color=c=0x0b1d21:s=1920x1080:r=24:d=14,format=yuv420p,vignette=PI/5[board];
    [1:v]scale=448:448:flags=lanczos,format=yuva420p[pick];
    [board][pick]overlay=x=1210:y=309:enable='between(n,120,263)',setsar=1[intro];
    [2:v]trim=end_frame=96,setpts=PTS-STARTPTS,setsar=1[band];
    [3:v]scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1,loop=47:1:0,setpts=N/(24*TB)[mic];
    [4:v]crop=800:450:660:568,scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,eq=brightness=-0.17:contrast=0.68:saturation=0.62,drawbox=color=0x001319@0.42:t=fill,setsar=1,loop=47:1:0,setpts=N/(24*TB)[map];
    [5:v]trim=end_frame=216,setpts=PTS-STARTPTS,setsar=1[pub];
    [intro][band][mic][map][pub]concat=n=5:v=1:a=0[base];
    [0:v]format=yuva420p[letters];[base][letters]overlay=shortest=1[v]"""
    cmd=['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','24','-c:v','png','-i','-']
    for path in [pick,band,mic,road,end,wav,subtitles(v)]:
        if path in [pick,mic,road]:cmd+=['-framerate','24']
        cmd+=['-i',str(path)]
    cmd+=['-filter_complex',filt,'-map','[v]','-map','6:a','-map','7:s','-c:v','libx264','-r','24','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k','-ar','48000','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',str(tmp/target.name)]
    import io
    with sp.Popen(cmd,stdin=sp.PIPE) as proc:
        last=None
        for n in range(744):
            key=((n//6,n>=59,n>=120,n>=131,n>=180) if n<264 else n) if n<336 else ('mic' if n<456 else 'mic2' if n<468 else 'mic3') if 432<=n<480 else n//12 if 480<=n<528 else 'zero' if 624<=n<648 else 'clear'
            if last!=key:
                buf=io.BytesIO()
                title(v,n).save(buf,format='PNG',compress_level=1)
                data=buf.getvalue()
                last=key
            proc.stdin.write(data)
    if proc.returncode: raise RuntimeError(target)
    (tmp/target.name).replace(target)
    print(target,flush=True)

if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=out) as tmp:
        for v in 'AB':render(v,Path(tmp))

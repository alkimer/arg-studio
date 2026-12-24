from pathlib import Path
import subprocess as sp, numpy as np, tempfile
from PIL import Image,ImageDraw,ImageFont
D=Path(__file__).resolve().parent
R=D.parents[4];O=R/'output'; U=Path.home()/'UnityProjects/ARG2026/Assets'
B=Path.home()/'Documents/BlenderProjects'
M=B/'intros/mashup/media/borrador20'; E=next((B/'exports/mashup').glob('*20_EN_subES_2026-12-23.mp4'))
C=D.parent/'cierre-publico-telon-v02/Cierre-Mashup-Wipi-v02.mp4'
tmp=tempfile.TemporaryDirectory();T=Path(tmp.name)
F=Path('/System/Library/Fonts/Supplemental')
def font(n,b=True):return ImageFont.truetype(str(F/('DIN Condensed Bold.ttf' if b else 'Arial Bold.ttf')),n)
white='#fff5db';orange='#ff932e'
def run(*args):sp.run(list(map(str,['ffmpeg','-loglevel','error','-y',*args])),check=True)
def sound(p):
 return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ac','2','-ar','48000','-f','f32le','-']),np.float32).reshape(-1,2)
G=D.parent/"trailer-maqueta-v02/capturas";N=D.parent/"trailer-maqueta-v03/capturas";P=D.parent/"trailer-maqueta-v04/capturas";J=D.parent/"trailer-maqueta-v07/capturas";src=sound(E); mix=np.zeros((4500*2000,2),np.float32);timeline=[];k=0
def put(a,x,db=0,fade=300):
 y=x.copy()*10**(db/20);y[:fade]*=np.linspace(0,1,fade)[:,None];y[-fade:]*=np.linspace(1,0,fade)[:,None];mix[a*2000:a*2000+len(y)]+=y
def shot(name,n,p=E,start=0,audio=False,vo=None,loc='',todo='',card=None,fadein=0,box=None):
 global k
 j=len(timeline);timeline.append((k,n,name,vo,todo));print(k,name,flush=True)
 if audio:put(k,src[start*2000:(start+n)*2000] if p==E else sound(audio)[:n*2000])
 im=Image.new('RGBA',(1920,1080));d=ImageDraw.Draw(im)
 def txt(x,y,s,size,c=white,b=True,anchor='mm'):
  f=font(size,b)
  while d.textlength(s,font=f)>1740:size-=2;f=font(size,b)
  d.text((x,y),s,font=f,fill=c,anchor=anchor,stroke_width=1,stroke_fill='#18140e')
 if loc:
  w=font(45).getlength(loc)+82;d.rectangle((64,60,64+w,138),fill=(6,13,15,225));d.rectangle((64,60,73,138),fill=orange);txt(103,103,loc,45,anchor='lm')
  if name.startswith("Ambulancia"):
   im2=Image.new("RGBA",im.size);im2.alpha_composite(im,(0,838));im=im2;d=ImageDraw.Draw(im)
 windows={'Póster de apertura':(8,47),'Despertar':(0,16),'Kelin en la tele':(0,54),'Miedo':(6,51),'Público':(1,70)}
 enable=''
 if name in windows:
  a,b=windows[name]
  enable=f":enable='between(n,{a},{b})'"
  def sub(line):
   d.text((960,982),line,font=font(49,False),anchor='mm',fill='#fff8ea',stroke_width=4,stroke_fill='#090b0d')
  if name=='Despertar':
   sub('Un día, el mundo olvidó la música real.')
   im.save(T/'first.png')
   im=Image.new('RGBA',im.size);d=ImageDraw.Draw(im)
   enable=":enable='gte(n,60)'"
  sub(vo[1])
 elif vo:
  d.rectangle((0,837,1920,1080),fill=(4,10,12,225));txt(960,909,vo[0],69);txt(960,1000,vo[1],40,orange,False)
 if todo:
  d.rectangle((0,870,1920,1080),fill=(4,10,12,235));txt(960,927,'ACÁ HACER VIDEO   /   UNITY',44,orange);txt(960,1005,todo,46,white,False)
 if box:
  # Mismo recuadro que los subtítulos del export 20
  a,b,line=box;enable=f":enable='between(n,{a},{b})'"
  w=ImageFont.truetype(str(F/'Arial Bold.ttf'),48).getlength(line)
  d.rectangle((960-w/2-20,922,960+w/2+20,1027),fill=(5,5,6,217));d.text((960,974),line,font=ImageFont.truetype(str(F/'Arial Bold.ttf'),48),fill='white',anchor='mm')
 if card:
  d.rectangle((0,0,1920,1080),fill='#091214')
  txt(960,510,card[0],168);d.polygon([(748,618),(1180,610),(1160,626),(735,632)],fill=orange);txt(960,734,card[1],51,white,False)
 im.save(T/'overlay.png')
 still=str(p).endswith('.png')
 args=['-loop','1','-framerate','24'] if still else ['-ss',str(start/24)]
 vf='fps=24,scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x091214,setsar=1,tpad=stop_mode=clone:stop=2'+(f',fade=t=in:s=0:n={fadein}' if fadein else '')
 if name=='Telón, título y Wipi':
  assert k==3142
  # El fotograma 3451 (local 309) es ajeno a la expresión del cierre.
  vf+=",split=2[left][right];[left][right]freezeframes=first=309:last=309:replace=308"
 extra=['-i',T/'first.png'] if name=='Despertar' else []
 prev="[v][2:v]overlay=0:0:enable='lte(n,54)'[p];[p]" if extra else "[v]"
 run(*args,'-i',p,'-i',T/'overlay.png',*extra,'-filter_complex','[0:v]'+vf+'[v];'+prev+'[1:v]overlay=0:0:format=yuv420'+enable+',setsar=1,setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709','-frames:v',n,'-an','-c:v','libx264','-preset','veryfast','-crf',16,'-video_track_timescale',24000,T/f'{j}.mp4')
 k+=n
shot('Póster de apertura',48,P/'poster-v04.mp4',0,vo=('One day, the world forgot real music.','Un día, el mundo olvidó la música real.'))
shot('Despertar',72,start=312,audio=True,vo=('They called it: The Event.','Lo llamaron el Evento.'))
shot('Kelin en la tele',84,start=384,audio=True,vo=('','Lo llamaron el Evento.'))
shot('Piano',72,start=484,audio=True)
# El portón a su velocidad original (en el export 20 corre al doble)
CIELO=B/'intro_media/intro-5-cielo.mp4'
porton=k
shot('Portón del cielo, velocidad original',104,CIELO,60,box=(88,103,'Muerte por piano.'))
shot('Expediente y capucha',128,start=620)
# Ambiente propio del portón y, desde 'Death by piano', el sonido del export 20 sin cortes
put(porton,sound(CIELO)[60*2000:150*2000],1.5,fade=16000)
put(porton+82,np.concatenate([src[598*2000:748*2000]]),fade=8000)
shot('Bar 27',16,start=748,audio=True)
shot('El trato y el encargo completo de Hendrix',340,start=1127,audio=True)
shot('Cristian pregunta si Hendrix era zurdo',68,start=1819,audio=True,fadein=5)
morgue=k
shot('El haz',114,start=1940,loc='BAHÍA BLANCA  /  ARGENTINA')
shot('Cristian vuelve',102,start=2109,vo=('Cristian, a former rocker, gets a second chance.','Cristian, un exrockero, tiene otra oportunidad.'))
shot('Elegir un tema de MGO',104,G/'hack.mp4',3)
shot('Apuntar al parlante',79,N/'ray-v03.mp4',0,vo=("Hack Kelin Duma’s speakers.","Hackeá los parlantes kelindumizados."))
shot('Rayo y cambio de música',143,N/'ray-v03.mp4',79,vo=("Play tracks by real underground rock bands.","Hacé sonar a bandas de rock reales del under."))
shot('Género',42,card=('POINT. CLICK. ROCK.','Apuntá. Hacé clic. Rockeá.'))
shot('Usar el intercomunicador',86,N/'wheel-v03.mp4',0)
driver=k
shot('Doce oyentes',240,start=2465,audio=M/'son_B1.wav')
travel=k
shot('Ambulancia desde Bahía Blanca',54,G/'map.mp4',0,loc='REAL TOWNS IN ARGENTINA  /  PUEBLOS REALES DE ARGENTINA')
shot('Viaje a Felipe Solá',58,G/'map.mp4',149)
shot('Llegada',96,U/'ARG2026/Cinematicas/cin_llegada_estacion.mp4',30,loc='FELIPE SOLÁ  /  ARGENTINA',vo=('First, he owes an old friend an apology.','Primero, le debe una disculpa a un viejo amigo.'))
wipi=k
shot('Reencuentro',160,start=2801,audio=M/'voz_wipi_reencuentro.wav')
band=k
shot('La misión',66,card=('GET THE BAND BACK TOGETHER','Volvé a reunir a la banda.'))
shot('Jim lo ve entrar y lo saluda',105,J/'jim8-v07.mp4',3)
shot('Opciones de diálogo',52,J/'jim8-v07.mp4',114)
shot('Cristian pregunta por La Babosa',85,J/'jim8-v07.mp4',174)
shot('Jim responde',102,J/'jim8-v07.mp4',259)
shot('Marcar en el teléfono',82,N/'dial-v03.mp4',0)
shot('Wipi y el chofer',72,N/'call-v03.mp4',0)
shot('Iglesia',56,N/'church-v03.mp4',0,loc='LÓPEZ LECUBE  /  ARGENTINA')
shot('Libro y dos teclas',88,G/'organ.mp4',1)
shot('Grabación',62,card=('RECORD ONE SONG.','Graben una canción.'))
shot('En vivo',32,card=('LIVE.','En vivo.'))
shot('Miedo',58,vo=("He’s faced death.","Ya se enfrentó a la muerte."),p=CIELO,start=70)
shot('Público',72,C,0,vo=("He’s never faced an audience.","Nunca se enfrentó a un público."))
shot('Telón, título y Wipi',360,C,72)
end=k-432
put(end,sound(C)[:432*2000])
song=sound(U/"StreamingAssets/Musica/[MGO]/I don't look back.mp3")
song=song*(.13/np.sqrt(np.mean(song**2)))
# Dos pasajes originales, empalme oculto bajo el diálogo del chofer.
def cue(a,b,seconds,points):
    offset=round(seconds*48000)
    y=song[offset:offset+(b-a)*2000]
    assert len(y)==(b-a)*2000
    assert all(l[0]<r[0] for l,r in zip(points,points[1:]))
    envelope=np.interp(a+np.arange(len(y))/2000,*zip(*points))
    put(a,y*10**(envelope[:,None]/20),fade=240)
cue(morgue,driver+100,.10,[(morgue,0),(driver,0),(driver+4,-23),(driver+75,-32),(driver+99,-75)])
# La cola del último acorde termina al entrar LIVE.
live=end-90
chord=live-16
resume=driver+55
cue(resume,live,131.400-(chord-resume)/24,[(resume,-75),(driver+99,-32),(travel-12,-24),(travel+5,-3),(wipi-3,-3),(wipi+18,-15),(wipi+98,-15),(wipi+132,-3),(band+54,-3),(band+66,0),(live-3,0),(live-1,-8),(live,-75)])
put(0,sound(M/'son_placa_golpe.wav')[:48*2000],-6)
put(end-58,sound(M/'son_placa_golpe.wav')[:58*2000],-6)
mix=mix[:k*2000]
mix*=min(1,.97/np.abs(mix).max())
# Duck the finished bed, preserving the original music levels elsewhere.
start=(end-58)/24
points=[(0,0),(.18,-4),(.34,-12),(2.5,-12),(3,-16),(7.18,-16),(7.58,0),(start-.08,0),(start+.16,-12),(start+2.29,-12),(start+2.42,-9),(start+2.6,-13),(start+5.18,-13),(start+5.55,0)]
mix*=10**(np.interp(np.arange(len(mix))/48000,*zip(*points))[:,None]/20)
mix.astype('f4').tofile(T/'mix.raw')
(T/'list.txt').write_text(''.join(f"file {i}.mp4\n" for i in range(len(timeline))))
run('-f','concat','-safe',0,'-i',T/'list.txt','-f','f32le','-ar',48000,'-ac',2,'-i',T/'mix.raw','-c:v','copy','-c:a','alac','-movflags','+faststart',D/'Base-v14.mov')
def tc(a):return f'{a//1440:02}:{a//24%60:02}.{a%24:02}'
(D/'Tiempos-v14.md').write_text('# MASHUP - CANDIDATO 1 · v14\n\n🟡 Plan de montaje · 24/12/2026 · 24 fps · '+tc(k)+' (minutos, segundos y cuadros). G1 en apertura y remate. Portón del cielo a velocidad original en las dos apariciones. Encargo completo de Hendrix (banda, canción, radio, antena) y chiste del zurdo. Música a ganancia plena desde la morgue hasta el chofer. Sin plano exterior de los padres. Resto de la guía escrita. Sound VoiceCaster. Costo no informado. Gameplay con Cristian regrabado en Play con la escala del Sorting Map verificada en cada cuadro. Lista del MP3, mapa y órgano vienen de la v02. Se abrevia el viaje con un corte de recorrido. El cursor se reforzó en montaje. Base Mashup 20 y cierre Wipi v02.\n\n| Entrada | Plano | Locución propuesta en inglés |\n|---|---|---|\n'+''.join(f'| {tc(a)} | {name} | {vo[0] if vo else todo} |\n' for a,n,name,vo,todo in timeline))
print(k,k/24)
dest=D/'Base-v14.mov'
run('-i',dest,'-map',0,'-c','copy','-bsf:v','setts=pts=round(PTS/1000)*1000:dts=round(DTS/1000)*1000:duration=1000','-video_track_timescale',24000,'-movflags','+faststart',T/'exact.mov')
import shutil
shutil.move(T/'exact.mov',dest)


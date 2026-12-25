from pathlib import Path
import cv2 as c,numpy as np,subprocess as sp,sys,os
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
D=Path(__file__).resolve().parent
os.chdir(D)
V=D.parent/'MASHUP-CANDIDATO-3.mp4'
R=D.parents[1]
M=Path.home()/'Documents/BlenderProjects/intros/mashup/media/borrador20'
F=Path('/System/Library/Fonts/Supplemental')
c.setNumThreads(2)
def cap(p,i=0):
 v=c.VideoCapture(str(p))
 if i:v.set(1,i)
 return v
def read(v):
 ok,x=v.read();assert ok
 return x
din='DIN Condensed Bold'; ar='Arial Bold';cream='#fff5db';orange='#ff992e';dark='#091214'
@lru_cache(600)
def label(t,size,w,col,f,rot):
 while True:
  ft=ImageFont.truetype(str(F/(f+'.ttf')),size)
  if ft.getlength(t)<=w:break
  size-=1
 a,b,r,h=ft.getbbox(t);im=Image.new('RGBA',(r-a+8,h-b+8))
 ImageDraw.Draw(im).text((4-a,4-b),t,font=ft,fill=col)
 if rot:im=im.rotate(rot,expand=True,resample=Image.Resampling.BICUBIC)
 x=np.array(im);return x[:,:,2::-1],x[:,:,3:].astype('float32')/255
def text(t,x,y,size,w=1860,col=cream,f=din,rot=0,left=False):
 rgb,m=label(t,size,w,col,f,rot);h,b=m.shape[:2];u=int(x*2)-(0 if left else b//2);v=int(y*2)-h//2
 roi=A[v:v+h,u:u+b]
 if roi.shape==rgb.shape:roi[:]=roi*(1-m)+rgb*m
def rect(l,t,r,b,color=dark):
 A[int(t*2):int(b*2),int(l*2):int(r*2)]=list(bytes.fromhex(color[1:]))[::-1]
def tag(t,x,y,w,h,size,bg=dark,col=cream,f=ar):
 rect(x-w/2,y-h/2,x+w/2,y+h/2,bg);text(t,x,y,size,int(w*2-8),col,f)
def banner(t):
 rect(0,418,960,540);rect(456,436,504,439,orange);text(t,480,478,76,1730)
def card(t):
 rect(0,0,960,540);text(t,480,247,161,1740)
 c.fillPoly(A,[np.int32([[748,618],[1180,610],[1160,626],[735,632]])],(46,153,255))
def menu():tag('Menú',35,18,70,36,33,'#10120f')
def sub(t):
 w=ImageFont.truetype(str(F/'Arial Bold.ttf'),48).getlength(t)/2+28
 tag(t,480,487,w,53,48,'#080808','#ffffff')
def dial(t,x,y,w,color='#192e2a',size=38):tag(t,x,y,w,29,size,color,'#e2ddcb','Arial')
def español(n):
 global A
 # Mantener afiche, botones SPEAK y READY y #SAVETHEMUSIC originales.
 if 48<=n<120:
  times=[48,57,65,70,74,80,91,100,108,119]
  cx=np.interp(n,times,[1505,1521,1554,1582,1605,1634,1665,1674,1676,1676])
  cy=np.interp(n,times,[622,626,635,643,650,658,669,674,675,675])
  h=np.interp(n,times,[42,45,50,55,60,66,73,76,77,77])
  pts=c.boxPoints(((float(cx),float(cy)),(float(h*1.88),float(h*.56)),-13))
  c.fillConvexPoly(A,np.int32(pts),(46,51,1))
  text('Suena',cx/2,cy/2,int(h*.51),int(h*1.63),'#bdffdb','Arial',13)
 # El zócalo de Kelin Duma conserva el inglés original.
 elif 380<=n<495:
  raw=A.copy()
  # Expediente: los sellos y la cabecera siguen el papel.
  scale=1+0.00054*(n-380)
  def coord(x,y):return (480+(x-480)*scale,270+(y-270)*scale)
  def paper(t,x,y,w,h,sz,angle=2,fg='#222b25',bg='#dfd1a3',face=din):
   xx,yy=coord(x,y)
   c.fillConvexPoly(A,np.int32(c.boxPoints(((xx*2,yy*2),(w*2*scale,h*2*scale),-angle))),list(bytes.fromhex(bg[1:]))[::-1])
   text(t,xx,yy,sz,int(w*scale*2-6),fg,face,angle)
  paper('MUERTES PREMATURAS',237,101,199,33,52)
  if n<398 or n>=411:paper('INGRESO    /    01',715,79,166,24,27,2,face=ar)
  if n<400 or n>=402:paper('NOMBRE',407,149,64,16,22,2,face=ar)
  if n<401 or n>=402:paper('CAUSA DE MUERTE',451,220,139,18,24,2,face=ar)
  if n<401 or n>=409:paper('DESTINO',442,315,115,22,26,2,face=ar)
  if n>=406:paper('DEPARTAMENTO DE MÚSICA',584,366,350,56,82,6.5,'#892e1b')
  if 397<=n<412 or n>=490:
   # Recuperar el sello en primer plano y la sombra de la capucha.
   lum=c.resize(raw,(480,270),interpolation=c.INTER_AREA)[:,:,1]
   black=c.morphologyEx((lum<96).astype('uint8'),c.MORPH_OPEN,np.ones((6,6),np.uint8))
   mask=c.resize(c.GaussianBlur(black.astype('float32'),(5,5),1),(1920,1080))[:,:,None]
   if n>=490:
    if n>=492:
     # La bolsa entra de arriba hacia abajo. Usar el borde y la luz del papel.
     field=c.morphologyEx(lum,c.MORPH_CLOSE,np.ones((13,26),np.uint8))
     shade=c.resize(c.GaussianBlur(field,(9,9),2),(1920,1080))[:,:,None]
     mask=np.clip((140.-shade.astype('float32'))/116,0,1)
     mod=c.GaussianBlur(A,(13,13),3)
     A[:880]=mod[:880]*(1-mask[:880])+np.minimum(raw[:880],15)*mask[:880]
   else:A[:]=A*(1-mask)+raw*mask
 elif 1148<=n<1227:
  for x,t in [(294,'Artistas'),(441,'Temas'),(589,'Ajustes')]:dial(t,x,89,120,size=41)
  dial('Tema' if n>=1191 else 'Explorar',443,394,77,size=31)
  dial(('◀ Atrás    ' if n>=1167 else '')+('Pausa' if n>=1191 else 'Elegir'),672,394,128,size=31)
  if n>=1191:tag('Reproduciendo',441,143,145,27,32,'#192e2a','#ffc255','Arial')
  if n>=1216:tag('Rayo: deskelindumizar',851,327,218,19,23)
 elif 1227<=n<1252:
  tag('ELEGÍ EL PARLANTE A HACKEAR',447,242,511,55,63,'#1c302d','#ffc35d',din)
  if n<1238:tag('Rayo: deskelindumizar',851,327,218,19,23)
  elif n<1240:tag('Rayo: deskelindumizar',109,71,218,20,23)
 elif 1252<=n<1474:
  if n<1434:tag('ELEGÍ EL PARLANTE A HACKEAR',494,42,337,31,43,dark,'#ffbf59',din)
  else:menu()
  if (A[298:331,390:505].min(2)>174).sum()>34:tag('Parlante',223,159,62,15,20)
 elif 1516<=n<1594:
  menu()
  if n<1561:tag('Usar intercomunicador',783,185,144,16,20)
 elif 2050<=n<2210:
  if 2076<=n<2148:
   rect(283,459,677,516,'#080808');sub('¡Sin rencores! ¡Todo verde, hermano!')
 elif 2319<=n<2620:
  if 2381<=n<2433:
   sel=np.argmax([A[626+i*56,996,1] for i in range(5)])
   rect(0,301,663,452,'#101616')
   for j,t in enumerate(['¿Se acuerdan de La Babosa?','¿Y el teléfono de la vereda?','¿Y esa moto?','¿Por qué tienen las mismas zapatillas?','Me voy yendo.']):
    y=320+28*j
    if j==sel:rect(5,y-14,658,y+14,'#158f48')
    text(t,11,y,29,1280,'#fff9eb',ar,left=True)
  else:
   who,line,start,dur=('Jim','¡Eh, Cristian! ¡Mirá quién apareció!',2319,29) if n<2381 else ('Cristian','¿Se acuerdan de La Babosa? Ensayábamos acá.',2433,45) if n<2518 else ('Jim','¿La Babosa? ¿Es una banda o un bicho de jardín?',2518,35)
   rect(238,405,722,459,'#131818');text(who,480,424,28,930,cream,ar)
   text(line[:1+int((n-start)*len(line)/dur)],246,449,32,930,'#ffdfb1' if who=='Jim' else '#ffffff',ar,left=True)
 elif 2620<=n<2702:tag('MARCAR',611,408,84,31,42,'#f67a0e','#2c180d',din)
 elif 2702<=n<2774:menu()
 elif 3192<=n<3256:
  rect(0,443,960,540,'#160606');text('PRÓXIMAMENTE',613,483,117,1020,orange)
def english(n):
 if 1842<=n<1954:
  tag('Cemetery',167,177,84,15,24,'#c7b691','#241f1a',ar)
  tag('The Shack',544,120,73,19,25,'#c6b38d','#211f16',ar)
  for x,y,w in [(242,22,88),(120,513,80)]:
   tag('REBEL',x,y,w,28,35,'#141212','#b59d50','Chalkduster')
 elif 2620<=n<2702:
  tag('RATES',525,192,54,18,25,'#332d29','#eee1ca',ar)
  tag('INSERT',618,152,83,15,26,'#332d29','#eee1ca',ar)
  tag('COINS',618,168,83,16,26,'#332d29','#eee1ca',ar)
def common(n,es):
 for a,b,en,s in [(1046,1148,'Cristian, a former rocker, gets a second chance.','Cristian, un exrockero, tiene otra oportunidad.'),(1252,1331,'Hack Kelin Duma’s speakers.','Hackeá los parlantes kelindumizados.'),(1331,1474,'Play tracks by real underground rock bands.','Hacé sonar a bandas de rock reales del under.'),(1954,2050,'First, he owes an old friend an apology.','Primero, le debe una disculpa a un viejo amigo.')]:
  if a<=n<b:banner(s if es else en)
 for a,b,en,s in [(1474,1516,'POINT. CLICK. ROCK.','APUNTÁ. HACÉ CLIC. ROCKEÁ.'),(2210,2276,'GET THE BAND BACK TOGETHER','VOLVÉ A REUNIR A LA BANDA'),(2918,3020,'RECORD ONE SONG.','GRABEN UNA CANCIÓN.'),(3020,3040,'LIVE.','EN VIVO.')]:
  if a<=n<b:card(s if es else en)
 if 1842<=n<1954:
  if es:menu()
  if n<1896:
   t='PUEBLOS REALES DE ARGENTINA' if es else 'REAL TOWNS IN ARGENTINA'
   w=fontwidth(t,45)+42
   rect(32,449,32+w,488);rect(32,449,37,488,orange);text(t,48,469,45,1000,left=True)
def fontwidth(t,s):return ImageFont.truetype(str(F/(din+'.ttf')),s).getlength(t)/2
srcs={0:(48,R/'trailer-maqueta-v04/capturas/poster-v04.mp4',0),48:(120,M/'toma5-despertar-flow-v02.mp4',0),120:(204,M/'toma6-desayuno-flow-v01.mp4',0),276:(380,Path.home()/'Documents/BlenderProjects/intro_media/intro-5-cielo.mp4',60),380:(508,M/'B5-cielo-bolsa-v01.mp4',64),533:(658,M/'CLIP_3_1080p_20261008174155.mp4',29),667:(864,M/'CLIP-M1_3C_1080p.mp4',29),864:(932,M/'CLIP-4_1080p_20261008175346.mp4',94),1602:(1842,M/'intercom-toma-1-simple-A-v04.mp4',0),1842:(1896,R/'trailer-maqueta-v02/capturas/map.mp4',0),2050:(2210,M/'reencuentro-juego-corto-v07.mp4',0),3160:(3256,M/'04C-B11-Afiche-v01.mp4',0),3256:(3328,M/'B12-wipi-v02.mp4',0)}
def make(es):
 global A
 name='ES' if es else 'EN'
 out='MASHUP-CANDIDATO-3-'+name+('-v03' if es else '')+'.mp4'
 proc=sp.Popen(['ffmpeg','-v','error','-n','-f','rawvideo','-s','1920x1080','-pix_fmt','bgr24','-r','24','-i','-','-i',V,'-map','0:v','-map','1:a','-shortest','-c:a','copy','-c:v','libx264','-threads','6','-crf','15','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','-metadata','title=MASHUP - CANDIDATO 3 · '+name,'-metadata:s:a:0','language=eng','-video_track_timescale','24000','-movflags','+faststart',out],stdin=sp.PIPE)
 base=cap(V);end=0;alt=None
 clean=read(cap(V,3382))
 for n in range(3424):
  A=read(base)
  if n in srcs and (not es or n in [1842,3160]):
   end,p,start=srcs[n];alt=cap(p,start)
  if n<end:
   f=read(alt)
   if f.shape!=A.shape:f=c.resize(f,(1920,1080),interpolation=c.INTER_LANCZOS4)
   if 864<=n<869:f=c.convertScaleAbs(f,alpha=(n-864)/5)
   if 652<=n<658:
    # Párpados en los últimos cuadros de la propuesta de Hendrix.
    alpha=np.clip((np.mean(A[:,65:165],axis=(1,2)).astype(float)-1)/9,0,1)
    if n>=655:alpha[1740//2:]=0
    if n>=657:alpha[:]=0
    f=(f*alpha[:,None,None]).astype('uint8')
   A=f
  if not es and 3328<=n<3374:
   if n==3328:
    m=np.zeros((1080,1920),np.float32);m[898:1050,597:1323]=1
    m=c.GaussianBlur(m,(65,65),9)[:,:,None]
   A[865:]=A[865:]*(1-m[865:])+clean[865:]*m[865:]
  common(n,es)
  if es:español(n)
  else:english(n)
  if n%240==0:print(name,n,flush=True)
  proc.stdin.write(A)
 proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':
 if sys.argv[1:] not in (['ES'],['EN']):raise SystemExit('localizar.py EN | ES')
 make(sys.argv[1]=='ES')

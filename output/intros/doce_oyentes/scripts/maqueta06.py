"""Maqueta de revisión independiente. Ejecutar con Python, Pillow, numpy, OpenCV y ffmpeg."""
from pathlib import Path
import subprocess as sp, tempfile, sys
from PIL import Image,ImageFont,ImageDraw
import numpy as np, cv2
home=Path.home()/'Documents/BlenderProjects'
m=home/'intro_media'
master=next((home/'exports/doce_oyentes').glob('*05b*mp4'))
dest=Path(sys.argv[1])
assert not dest.exists()
tmp=tempfile.TemporaryDirectory()
wav=Path(tmp.name)/'mix.wav'
def read(p):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(p),'-vn','-ar','48000','-ac','2','-f','f32le','-']),'<f4').reshape(-1,2)
base=read(home/'intros/doce_oyentes/media/corte05/mezcla05.wav')
mix=np.zeros((3144*2000,2),np.float32)
mix[:840*2000]=base[:840*2000]
mix[1344*2000:]=base[840*2000:2640*2000]
def cue(p,a,b,offset,db,fade=2):
    v=read(m/p)[round(offset*48000):][:2000*(b-a)].copy()
    v*=min(30,10**(db/20)/np.sqrt(np.mean(v*v)))
    n=min(len(v)//2,int(fade*2000))
    v[:n]*=np.linspace(0,1,n)[:,None]
    v[-n:]*=np.linspace(1,0,n)[:,None]
    mix[a*2000:a*2000+len(v)]+=v
fx='v2_apertura/'
mix[838*2000:840*2000]*=np.linspace(1,0,4000)[:,None]
cue('VOZ_POLICIA_radio.wav',838,845,123/24,-22,.4)
cue('MUSICA_celestial.mp3',832,1027,7.67,-29,5)
cue(fx+'clock_ticking_2.mp3',855,1024,0,-34)
cue(fx+'impact_2.mp3',900,930,28/24,-24,.5)
cue(fx+'whoosh_1.mp3',1019,1040,0,-23)
cue(fx+'amp_hum_1.mp3',1035,1346,0,-38,6)
cue(fx+'whoosh_1.mp3',1074,1090,0,-33)
cue('CLIP-1.2.mp4',1176,1214,3,-17,1)
cue('CLIP-1.2.mp4',1224,1344,4.65,-17,1)
sp.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','alimiter=limit=0.94:level=false:latency=true','-c:a','pcm_s24le',str(wav)],input=mix.tobytes(),check=True)
out=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-i',str(wav),'-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','224k','-movflags','+faststart',str(dest)],stdin=sp.PIPE)
gold='#ffc462'; cream='#fff2d8'; teal='#8be2ce'
layers=[]
def title(a,b,msg,y,size,col=cream,style='Arial Bold',x=960,box=True):
    font=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+style+'.ttf',size)
    l,t,r,h=font.getbbox(msg,anchor='mm')
    w=r-l+46; height=h-t+26
    left=x-w//2; top=y-height//2
    assert 0<=left<=1920-w and 0<=top<=1080-height,msg
    img=Image.new('RGBA',(w,height))
    dr=ImageDraw.Draw(img)
    if box:dr.rounded_rectangle((0,0,w-1,height-1),8,fill=(4,16,19,225))
    dr.text((23-l,13-t),msg,font=font,anchor='mm',fill=col)
    ar=np.asarray(img)
    layers.append((a,b,top,left,ar[:,:,2::-1].copy(),ar[:,:,3].copy()))
def note(a,b,msg):
    title(a,b,msg,80,37,gold)
def sub(a,b,msg):
    title(a,b,msg,972,48,'white','Arial')
def voice(a,b,who,line,es):
    title(a,b,who+'   /   VOZ PENDIENTE',720,33,teal)
    title(a,b,line,820,57)
    sub(a,b,es)
note(852,1024,'VIDEO PENDIENTE    /    Una empleada sella la ficha de Cristian.')
title(852,1024,'HEAVEN OF PREMATURE DEATHS',265,45,teal,'Courier New Bold')
title(852,1024,'CRISTIAN',367,98,cream,'DIN Condensed Bold')
title(852,1024,'CAUSE OF DEATH     /     PIANO',455,47,cream,'Courier New Bold')
title(900,1024,'MUSIC DEPARTMENT',570,81,'#ff764f','DIN Condensed Bold')
voice(852,924,'ADMINISTRATIVA','Death by piano. Music Department.','Muerte por piano. Departamento de Música.')
voice(924,966,'CRISTIAN','How do I get there?','¿Y cómo llego?')
voice(966,1024,'ADMINISTRATIVA','Transportation is included.','El traslado está incluido.')
note(1024,1076,'SONIDO PENDIENTE    /    Pasos y una silla que se arrastra.')
voice(1091,1145,'CRISTIAN','Was the bag really necessary?','¿Era necesaria la bolsa?')
voice(1145,1174,'MORRISON','It’s policy.','Es el reglamento.')
sub(1176,1223,'¿Qué es este lugar?')
sub(1225,1270,'Bienvenido al Bar 27.')
sub(1270,1342,'Acá vivimos los rockeros que murieron a los 27.')
sub(1349,1385,'Te devolvemos la vida.')
for a,b,msg in [(1072,1152,'ENSAYO    /    Acá veríamos a los cuatro tocando en la sala.'),(1332,1380,'GIRA    /    La banda en la ruta.'),(1380,1440,'TELÓN    /    Cristian ve al público y retrocede.'),(1440,1500,'VIDEO    /    Jim reacciona a la excusa.'),(1500,1536,'PLANO    /    Micrófono vacío.'),(1944,1992,'GAMEPLAY    /    Llegada a casa.'),(1992,2044,'GAMEPLAY    /    Cristian entra al living.'),(2256,2304,'GAMEPLAY    /    Wipi da una pista.'),(2304,2352,'GAMEPLAY    /    El taller de Jim.'),(2352,2400,'GAMEPLAY    /    La iglesia.')]:
    note(a+504,b+504,msg)
def emit(i,f):
    if i%240==0:print(i,flush=True)
    for a,b,y,x,c,alpha in layers:
        if a<=i<b:
            h,w=alpha.shape
            region=f[y:y+h,x:x+w]
            cv2.blendLinear(c,region,alpha.astype('f')/255,1-alpha.astype('f')/255,dst=region)
    out.stdin.write(f.tobytes())
cap=cv2.VideoCapture(str(master))
for i in range(840):
    ok,f=cap.read(); assert ok
    emit(i,f)
for i in range(840,1024):
    still=cv2.convertScaleAbs(f,alpha=max(.19,1-(i-839)/16))
    emit(i,still)
for i in range(1024,1044):emit(i,np.zeros_like(f))
def clip(name,a,b,start):
    vid=cv2.VideoCapture(str(m/name)); vid.set(1,start)
    for i in range(a,b):
        ok,frame=vid.read();assert ok,(name,i)
        emit(i,cv2.resize(frame,(1920,1080)))
    vid.release()
clip('intro-7.6.mp4',1044,1145,41)
clip('intro-8.1.mp4',1145,1176,52)
clip('CLIP_2_bar_20261008165325.mp4',1176,1224,10)
clip('CLIP-1.2.mp4',1224,1344,112)
clip('CLIP_3_1080p_20261008174155.mp4',1344,1385,0)
cap.set(1,881)
for i in range(881,2640):
    ok,f=cap.read();assert ok
    if 2256<=i<2304:
        f=cv2.imread(str(home/'intros/doce_oyentes/media/corte03/living.png'))
        f=cv2.resize(f,(1920,1080))
        if i>=2282 and i==2282:sub(2786,2808,'El rock and roll nunca muere.')
    emit(i+504,f)
out.stdin.close()
assert out.wait()==0

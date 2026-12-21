"""VERSIÓN A, pegado simple (pedido de Marco, 21/12/2026): mitad izquierda = clip de Cristian, mitad derecha = clip
del chofer, sin cambiar de clip ni transiciones. Cristian queda congelado en el cuadro inicial hasta los 4,43 s; el
clip del chofer corre entero desde 0,40 s (sin sacar su pausa) y se congela en su último cuadro al terminar.
Toma 1 del Mashup: pantalla partida del intercomunicador con los dos clips de Flow (21/12/2026). Local, sin costo.
Uso: /opt/anaconda3/bin/python3 scripts/intercom_flow_simple_v01.py <salida.mp4>
- Izquierda: Cristian escuchando (clip del chofer) y despues hablando (clip de Cristian). Derecha: el chofer hablando
  (clip del chofer, sin la pausa muda de 4,9-6,0 s) y despues escuchando (clip de Cristian). Cambios por fundido corto.
- Las voces de Flow tenian errores: se reemplazan por las tomas aprobadas (voces.json), estiradas por tramos hasta
  caer sobre el movimiento de cada boca, medido cuadro por cuadro. Chofer con efecto de intercomunicador."""
import subprocess as sp,sys
from pathlib import Path
import cv2,numpy as np
from scipy.io import wavfile
M=Path(__file__).resolve().parents[1];FL=M/'arte/intercom-v02/flow-v02';OUT=Path(sys.argv[1]);assert not OUT.exists(),OUT
GP=Path.home()/'Documents/BlenderProjects/intro_media/gameplay';CLIC=Path.home()/'UnityProjects/ARG2026/Assets/ARG2026/Audio/SFX/intercomunicador_hablar.wav'
FPS,N,S=24,240,48000;W,H=1280,720
# ---- tiempos (s). D: clip del chofer, C: clip de Cristian
D0=0.40            # el clip del chofer arranca en 0,40 s
CORTE=(4.90,6.00)  # pausa muda del chofer que se saca
C0=4.43            # el clip de Cristian entra en la linea de tiempo en 4,43 s
FUND=0.40          # fundido de cada mitad al cambiar de clip
DER_CAMBIO=5.30    # la derecha pasa al chofer que escucha
def leer(f):
 c=cv2.VideoCapture(str(f));r=[]
 while True:
  ok,x=c.read()
  if not ok:return r
  r.append(x.astype(np.float32))
Dv,Cv=leer(FL/'toma-flow-chofer.mp4'),leer(FL/'toma-flow-cristian.mp4')
def fr(v,t):return v[int(np.clip(round(t*FPS),0,len(v)-1))]
def chofer_der(t):              # tiempo de linea -> cuadro del clip del chofer, salteando la pausa
 a=D0+t;cut=CORTE[0]-D0
 if t<cut-2/FPS:return fr(Dv,a)
 if t>cut+2/FPS:return fr(Dv,CORTE[1]+(t-cut))
 k=(t-(cut-2/FPS))/(4/FPS);return fr(Dv,a)*(1-k)+fr(Dv,CORTE[1]+(t-cut))*k
def mezcla(a,b,t,t0):k=np.clip((t-t0)/FUND,0,1);return a*(1-k)+b*k
rampa=np.clip((np.arange(W)-650)/50,0,1).astype(np.float32)[None,:,None]   # dentro de la pared (identica en los dos clips)
def cuadro(t):
 izq=fr(Cv,max(0.0,t-C0)) # congelado hasta C0
 der=fr(Dv,D0+t)          # entero, sin cortes
 return izq*(1-rampa)+der*rampa
# ---- audio
def rd(f,af=''):return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),*(['-af',af] if af else []),'-ac','1','-ar',str(S),'-f','f32le','-']),'<f4').copy()
def tempo(x,dur):  # estira o comprime sin cambiar el tono hasta durar dur
 r=len(x)/S/dur;p=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-af',f'atempo={r:.5f}','-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True)
 return np.frombuffer(p.stdout,'<f4').copy()
def borde(x,ms=12):n=int(S*ms/1000);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
def poner(pista,x,t):i=int(t*S);pista[i:i+len(x)]+=x[:len(pista)-i]
L=int(10*S);voz_ch=np.zeros(L,np.float32);voz_cr=np.zeros(L,np.float32);amb=np.zeros(L,np.float32)
ch=rd(GP/'VOZ_CHOFER_intercom.wav');s_=lambda a,b:ch[int(a*S):int(b*S)]
for (a,b),t,d in (((0.00,1.70),0.20,1.40),((2.02,2.72),1.75,0.70),((3.12,5.66),3.10,1.85)):  # You were dead, man. / Clinically. / Like your band's...
 poner(voz_ch,borde(tempo(s_(a,b),d)),t)
cr=rd(GP/'VOZ_CRISTIAN_intercom_v2.wav','highpass=f=70')
e=np.sqrt(np.convolve(cr*cr,np.ones(480)/480,'same'));k=int(.55*S)+int(np.argmin(e[int(.55*S):int(.85*S)]))   # corte entre "Hey" y "we"
poner(voz_cr,borde(tempo(cr[:k],0.42)),C0+1.90);poner(voz_cr,borde(tempo(cr[k:],2.26)),C0+2.72)   # 21/12: «Hey» a 1,92 s del clip de Cristian, el resto de 2,72 a 4,96 s
def fx(x,af):p=sp.run(['ffmpeg','-v','error','-f','f32le','-ar',str(S),'-ac','1','-i','-','-af',af,'-f','f32le','-'],input=x.tobytes(),capture_output=True,check=True);return np.frombuffer(p.stdout,'<f4')[:len(x)].copy()
voz_ch=fx(voz_ch,'highpass=f=320,lowpass=f=3200,equalizer=f=1700:t=q:w=1.2:g=6,equalizer=f=900:t=q:w=2:g=-3,volume=2.2,asoftclip=type=tanh,aecho=0.8:0.5:7|13:0.25|0.15,highpass=f=300,lowpass=f=3400')
voz_cr=fx(voz_cr,'aecho=0.85:0.4:38|61:0.12|0.07')   # morgue de azulejos, apenas
lev=lambda x,db:x*10**(db/20)/np.sqrt(np.mean(x[np.abs(x)>1e-4]**2))
voz_ch,voz_cr=lev(voz_ch,-19),lev(voz_cr,-18)
cl=rd(CLIC);poner(voz_ch,lev(cl,-30)*np.linspace(1,0,len(cl))**.5,0.02)
t=np.arange(L)/S;zumb=(np.sin(2*np.pi*100*t)+.4*np.sin(2*np.pi*200*t)+.2*np.sin(2*np.pi*300*t)).astype(np.float32)
env=np.clip(np.minimum((t-0.02)/0.05,(5.45-t)/0.15),0,1).astype(np.float32);voz_ch+=lev(zumb,-50)*env    # zumbido mientras aprieta el boton
# ambiente: tramos sin voz de los clips de Flow, encadenados con fundidos
A=[rd(FL/'toma-flow-cristian.mp4')[int(a*S):int(b*S)] for a,b in ((0.05,0.95),(5.45,6.95))]+[rd(FL/'toma-flow-chofer.mp4')[int(5.05*S):int(5.90*S)]]
n=int(.25*S);w=np.linspace(0,1,n,dtype=np.float32);i=0;j=0
while i<L:
 x=A[j%3].copy();x[:n]*=w;x[-n:]*=w[::-1];poner(amb,x,i/S);i+=len(x)-n;j+=1
amb=lev(amb,-36);amb[:int(.3*S)]*=np.linspace(0,1,int(.3*S))
mix=voz_ch+voz_cr+amb;pk=np.abs(mix).max();mix=mix*min(1,.89/pk)
wav=OUT.with_suffix('.wav');wavfile.write(wav,S,np.repeat(mix[:,None],2,1).astype(np.float32))
for n_,x in (('chofer',voz_ch),('cristian',voz_cr),('ambiente',amb)):wavfile.write(OUT.with_name(OUT.stem+f'_{n_}.wav'),S,x.astype(np.float32))
# ---- video
e=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',str(wav),
 '-filter_complex','[0:v]scale=1920:1080:flags=lanczos:out_color_matrix=bt709:out_range=tv,format=yuv420p[v]','-map','[v]','-map','1:a',
 '-c:v','libx264','-crf','14','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-t','10',str(OUT)],stdin=sp.PIPE)
for i in range(N):e.stdin.write(np.clip(cuadro(i/FPS),0,255).astype(np.uint8).tobytes())
e.stdin.close();assert e.wait()==0;print('listo',OUT,'pico',round(float(pk),2))

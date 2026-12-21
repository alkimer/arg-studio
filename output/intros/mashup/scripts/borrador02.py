"""Mashup, borrador 02: cambios de Marco sobre el 01 (19/12/2026). Sin generar nada, sin costo.
1) /opt/anaconda3/bin/python3 scripts/borrador02.py
2) Blender -b "<doce_oyentes - corte 06.blend>" -S Edit --python-exit-code 1 --python scripts/borrador02.py   (plantilla, no se modifica)"""
import json,sys
from pathlib import Path
BP=Path.home()/'Documents/BlenderProjects';V2=BP/'intro_media';C6=BP/'intros/doce_oyentes/media/corte06'
D=BP/'intros/mashup';M=D/'media/borrador02';DO=Path(__file__).resolve().parents[2]/'doce_oyentes'
P6=json.loads((C6/'planos06.json').read_text());POR={p['id']:p for p in P6}
PL=[];c=0
def pon(n,f,s,d,sub6=None):
 """nombre, archivo, cuadro inicial en el archivo, duracion, cuadro del corte 06 de donde salen los subtitulos"""
 global c
 if f=='DO':p=POR[n];f,s,sub6=p['archivo'],p['src'],p['a'];assert d==p['b']-p['a'],n
 PL.append(dict(id=n,a=c,b=c+d,src=s,archivo=f,sub6=sub6));c+=d
pon('B1','B1-sin-transmisor.mp4',0,240,0)
pon('PLACA 1',None,0,84);pon('PLACA 2',None,0,60)
pon('I1','DO',0,72);pon('A2 desayuno','intro-2.5_kelin_tv.mp4',0,100)
for k,d in (('B4',72),('B5',144),('I3',96)):pon(k,'DO',0,d)
pon('B6','B6-sin-zoom.mp4',0,144,792)
pon('A5 bar fundido','CLIP-2.1_1080p_20261009102640.mp4',0,240)
pon('A5 trato','CLIP_3_1080p_20261008174155.mp4',20,134)
pon('A5 banda','CLIP-M1_3C_1080p.mp4',20,86)
pon('A5 y si digo que no','CLIP_3_1080p_20261008174155.mp4',154,38)
pon('A5 oficinistas y zurdo','CLIP-4_1080p_20261008175346.mp4',0,146)
for p in P6:
 if p['a']>=1602:pon(p['id'],'DO',0,p['b']-p['a'])
N=c;EN={p['id']:p['a'] for p in PL};PARP=[EN['A5 trato'],EN['A5 banda'],EN['A5 y si digo que no']]
def preparar():
 import os,shutil,subprocess as sp,numpy as np,cv2
 from scipy.io import wavfile
 S=48000;F=2000;M.mkdir(parents=True,exist_ok=True)
 for p in PL:
  f=p['archivo']
  if f and not f.startswith(('B1-','B6-')):
   o=(C6 if (C6/f).exists() else V2)/f;d=M/f
   if not d.exists():shutil.copy2(o,d)
   assert d.stat().st_size==o.stat().st_size
 def video(n,fr):
  w=M/n;assert not w.exists(),w
  q=sp.Popen(['ffmpeg','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setparams=range=unknown:colorspace=unknown','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','12288',str(w)],stdin=sp.PIPE)
  for f in fr:q.stdin.write(f.tobytes())
  q.stdin.close();assert q.wait()==0
 # B1 desde la pantalla partida: mismas bocas de la v02 aprobada, mas las de «You were dead, man» que tapaba el transmisor
 f=DO/'scripts/b1_04b_v02.py';g={'__file__':str(f),'__name__':'b1'};cw=os.getcwd();exec(compile(f.read_text().split('lev=lambda')[0],str(f),'exec'),g);os.chdir(cw)
 SCH=[(0,50),(9,64),(11,66),(15,62),(17,68),(19,50),(22,64),(23,82),(26,64),(28,50),(30,50),(32,78),(35,82),(37,64),(39,50)]+g['SCH'][1:]
 def b1(n):
  if n>=g['CRI']:return g['frame'](n)
  return g['view'](g['bch'](36+abs(n-73),g['pose'](SCH,max(0,n-g['VCH']))) if n<g['REL'] else g['ch'][164+n-g['REL']],1.0,.62,.45)
 video('B1-sin-transmisor.mp4',(b1(n) for n in range(240)))
 # B6: dos encuadres fijos del mismo clip, a su tamano original. Cartel legible de la B6 aprobada, polvo y titilar del neon
 cap=cv2.VideoCapture(str(V2/'CLIP_2_bar_20261008165325.mp4'));cl=[cap.read()[1] for _ in range(66)]
 sp.check_call(['swift','-module-cache-path',str(M/'.b6cache'),str(DO/'scripts/b6_neon_v01.swift'),str(M/'neon.png')]);shutil.rmtree(M/'.b6cache',ignore_errors=True)
 ne=cv2.imread(str(M/'neon.png'),-1).astype(np.float32);al=ne[...,3:]/255;r=np.random.default_rng(27);K=70
 px,py,vx,vy,z=r.uniform(0,1920,K),r.uniform(0,1080,K),r.uniform(-.5,.5,K),r.uniform(-.35,.1,K),r.uniform(1,2.4,K)
 A,B=cl[47].astype(np.float32),cl[64].astype(np.float32);B=B*(1-al)+ne[...,:3]*al;halo=cv2.GaussianBlur(al[...,0],(0,0),130)[...,None];halo/=halo.max()
 def b6(n):
  d=(A if n<35 else B).copy()
  if n>=35:
   t=1+.02*np.sin(n*1.7);t*=.62 if n in(37,38,96) else 1
   d*=1-(1-t)*np.clip(halo*1.3,0,1)
  p=np.zeros((1080,1920),np.float32)
  for i in range(K):cv2.circle(p,(int((px[i]+vx[i]*n)%1920*8),int((py[i]+vy[i]*n)%1080*8)),int(z[i]*8),float(.10+.06*np.sin(n*.15+i)),-1,cv2.LINE_AA,3)
  return np.clip(d+cv2.GaussianBlur(p,(0,0),1.1)[...,None]*np.float32([150,175,165]),0,255).astype(np.uint8)
 video('B6-sin-zoom.mp4',(b6(n) for n in range(144)))
 # ---- sonido, una pista por escena
 rd=lambda f,t=0:np.frombuffer(sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-i',str(f),'-vn','-ac','2','-ar',str(S),'-f','f32le','-']),'<f4').reshape(-1,2).copy()
 lev=lambda a,db:a*10**(db/20)/np.sqrt(np.mean(a*a))
 def borde(x,i=144,o=144):
  x=x.copy();x[:i]*=np.linspace(0,1,i)[:,None];x[-o:]*=np.linspace(1,0,o)[:,None];return x
 def banda(x,lo,n1,hi,n2):
  X=np.fft.rfft(x.mean(1));q=np.fft.rfftfreq(len(x),1/S);X*=1/np.sqrt(1+(lo/np.maximum(q,1))**n1)/np.sqrt(1+(q/hi)**n2);return np.repeat(np.fft.irfft(X,len(x))[:,None],2,1).astype(np.float32)
 m6=rd(C6/'mezcla06.wav');q=lambda a,b:m6[a*F:b*F];L=[];tot=np.zeros((N*F,2),np.float32)
 def poner(n,x,a,canal):
  w=M/f'{n}.wav';assert not w.exists(),w
  wavfile.write(w,S,(np.clip(x,-1,1)*8388607).astype(np.int32)*256);L.append(dict(nombre=n,archivo=w.name,a=a,canal=canal));k=a*F;y=x[:len(tot)-k];tot[k:k+len(y)]+=y
  print(f'{n:24}{a:5} {len(x)/S:6.2f}s rms {20*np.log10(np.sqrt(np.mean(x*x))+1e-9):.1f} pico {abs(x).max():.2f}')
 poner('son_B1',borde(q(0,240),1),0,1)
 poner('son_placa_golpe',borde(lev(rd(V2/'v2_apertura/impact_3.mp3')[:6*S],-20),48,S),EN['PLACA 1'],2)
 # Kelin corre sin saltos: placa, celular, tele y auriculares del plano del piano (segundo 18)
 kel=rd(V2/'v2_apertura/kelin_p3.wav');t0=18-232/24;k=lambda a,d:kel[round((t0+a/24)*S):round((t0+a/24)*S)+d*F]
 poner('son_placa_kelin',borde(lev(k(0,60),-19),480,480),EN['PLACA 2'],1)
 x=np.zeros((72*F,2),np.float32);al=borde(lev(rd(V2/'v2_apertura/phone_alarm_1.mp3',.2)[:round(.15*S)],-22),240,480)
 for t in (0,.25,.70,.95):i=round(t*S);x[i:i+len(al)]+=al
 y=lev(banda(k(90,42),520,6,3600,8),-24);x[30*F:]+=borde(y,480,480);poner('son_celular',x,EN['I1'],2)
 y=banda(k(132,100),240,6,4200,6);poner('son_tele',borde(y*np.sqrt(np.mean(q(312,480)**2)/np.mean(y*y))),EN['A2 desayuno'],1)
 poner('son_B4_B6',borde(q(480,945),1,3*F),EN['B4'],2)
 clip=lambda f,s,d,g:rd(V2/f)[s*F:(s+d)*F]*g
 aire=rd(V2/'CLIP_3_1080p_20261008174155.mp4')[4*F:28*F]*1.85;o=4*F   # aire del bar, para tapar las frases que el clip trae repetidas
 def tono(d):
  r=aire.copy()
  while len(r)<d*F:r=np.vstack([r[:-o],r[-o:]*np.linspace(1,0,o)[:,None]+aire[:o]*np.linspace(0,1,o)[:,None],aire[o:]])
  return r[:d*F]
 def solo(x,a,b):  # deja el clip entre los cuadros a y b, y aire en el resto
  v=np.zeros(len(x),np.float32);v[a*F:b*F]=1;h=3*F;v=np.convolve(v,np.ones(h)/h,'same')[:,None];return x*v+tono(len(x)//F)*(1-v)
 a=EN['A5 bar fundido'];poner('son_A5_bar_fundido',borde(solo(clip('CLIP-2.1_1080p_20261009102640.mp4',0,240,1.9),66,240)),a,1);poner('voz_cristian_fundido',borde(rd(V2/'CRISTIAN_03.wav')*1.15),a+10,3)
 poner('son_A5_trato',borde(clip('CLIP_3_1080p_20261008174155.mp4',20,134,1.85)),EN['A5 trato'],2)
 poner('son_A5_banda',borde(clip('CLIP-M1_3C_1080p.mp4',20,86,1.85)),EN['A5 banda'],1)
 a=EN['A5 y si digo que no'];poner('son_A5_no',borde(tono(38)),a,2);poner('voz_cristian_no',borde(rd(V2/'CRISTIAN_04.wav')*1.4),a+2,3)
 a=EN['A5 oficinistas y zurdo'];poner('son_A5_oficinistas',borde(solo(clip('CLIP-4_1080p_20261008175346.mp4',0,146,1.55),0,90)),a,1);poner('voz_cristian_zurdo',borde(lev(rd(V2/'CRISTIAN_05.wav'),-20)),a+97,3)
 # juego: I don't look back arranca con el corte a la morgue
 sys.path.insert(0,str(DO/'scripts'))
 import g1_05_v01 as g1,g2_05_v01 as g2
 poner('son_G1_descarga',g1.sonido()*.8,EN['G1'],2);os.chdir(cw)
 x=np.zeros((192*F,2),np.float32);ck=rd(g2.AU/'UI/rueda_click_f2_pmute.wav');ck*=.26/abs(ck).max()
 for n in g2.CL:y=ck[:len(x)-n*F];x[n*F:n*F+len(y)]+=y
 ry=rd(g2.AU/'SFX/rayo_hackeo.wav')[:(g2.HIT-g2.RAY)*F+9600];ry*=.5/abs(ry).max();x[g2.RAY*F:g2.RAY*F+len(ry)]+=borde(ry,48,9600);poner('son_G2_hackeo',x,EN['G2'],1)
 d=EN['G5']-EN['G1'];s=lev(rd(g2.SONG,.1)[:d*F],-17);r=EN['G2']-EN['G1'];v=EN['G3']-EN['G1']
 cu=[(0,0),(r-4,0),(r+6,-4),(r+g2.HIT-1,-4),(r+g2.HIT,1),(v-8,1),(v+2,-13),(d-30,-14),(d-6,-50),(d,-80)]
 s*=10**(np.interp(np.arange(len(s))/F,*zip(*cu))/20)[:,None];s[:96]*=np.linspace(0,1,96)[:,None];poner('musica_dont_look_back',s.astype(np.float32),EN['G1'],3)
 poner('son_G3_B10',borde(q(1866,2178)),EN['G3'],2);poner('son_G5_cierre',borde(q(2178,2586),144,1),EN['G5'],1)
 print('suma pico',abs(tot).max(),'cuadros',N)
 (M/'plan02.json').write_text(json.dumps(dict(N=N,planos=PL,sonidos=L),ensure_ascii=False,indent=1))
 for p in PL:print(p['a'],round(p['a']/24,2),p['id'])
def montar():
 import bpy
 out=D/'mashup - borrador 02.blend';assert bpy.app.background and not out.exists(),out
 s=bpy.data.scenes['Edit'];viejos=[(t.frame_final_start,t.frame_final_end,t.text,tuple(t.location)) for t in s.sequence_editor.strips_all if t.type=='TEXT']
 s.sequence_editor_clear();s.animation_data_clear();s.timeline_markers.clear();s.frame_start,s.frame_end=0,N-1
 ed=s.sequence_editor_create().strips
 for x in json.loads((M/'plan02.json').read_text())['sonidos']:ed.new_sound(x['nombre'],str(M/x['archivo']),x['canal'],x['a'])
 for i,p in enumerate(PL):
  s.timeline_markers.new(p['id'],frame=p['a']);d=p['b']-p['a']
  if not p['archivo']:t=ed.new_effect(p['id']+' · fondo negro','COLOR',4+i%2,p['a'],length=d);t.color=(0,0,0);continue
  t=ed.new_movie(f"{p['id']} · {Path(p['archivo']).stem}",str(M/p['archivo']),4+i%2,p['a']-p['src']);t.frame_final_start,t.frame_final_end=p['a'],p['b'];assert (t.frame_final_start,t.frame_final_end)==(p['a'],p['b'])
 def fuente(f):
  x=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/'+f,check_existing=True)
  if not x.packed_file:x.pack()
  return x
 AR,TZ=fuente('Arial Bold.ttf'),fuente('Chalkduster.ttf')
 for n,c0 in enumerate(PARP):   # parpadeo de Cristian de la V2, en los cortes de la charla
  a=c0-6
  for nm,y,ch in (('sup',730,9),('inf',-730,10)):
   t=ed.new_image(f'PARP_{n+1}_{nm}',str(V2/('parpado_superior.png' if nm=='sup' else 'parpado_inferior.png')),ch,a);t.frame_final_end=a+15;t.blend_type='ALPHA_OVER'
   for k,v in ((0,y),(5,0),(7,0),(15,y)):t.transform.offset_y=v;t.transform.keyframe_insert('offset_y',frame=a+k)
 def texto(n,a,b,m,z,pos,ch,col=(.9,.88,.78,1),fu=None,caja=False):
  t=ed.new_effect(n,'TEXT',ch,a,length=b-a);t.text=m;t.font_size=z;t.color=col;t.alignment_x=t.anchor_x='CENTER';t.anchor_y='CENTER';t.location=pos;t.font=fu or TZ;t.use_shadow=caja;t.use_box=caja
  if caja:t.box_color=(.003,.008,.01,.82)
 sub=lambda a,b,m,pos=(.5,.098):texto(f'SUB_ES_{a:04d}',a,b,m,48,pos,12,(1,1,1,1),AR,True)
 a,b=EN['PLACA 1'],EN['PLACA 2'];texto('PLACA_EN_1',a+4,b,'A strange Event made\nthe whole world\nforget real music.',92,(.5,.56),13);sub(a+4,b,'Un extraño Evento hizo que el mundo entero\nolvidara la música real.')
 a,b=b,EN['I1'];texto('PLACA_EN_2',a,b,"Now there's only",92,(.5,.68),13)
 for k,(dx,col) in enumerate([(-5/1920,(0,.85,.9,1)),(5/1920,(1,.12,.2,1)),(0,(1,1,1,1))]):texto(f'PLACA_EN_2_KELIN_{k}',a,b,'KELIN DUMA',180,(.5+dx,.5),14+k,col)
 sub(a,b,'Ahora solo existe Kelin Duma.')
 for p in PL:
  if p['sub6'] is not None:
   for x,y,m,l in viejos:
    if p['sub6']<=x<p['sub6']+p['b']-p['a']:sub(x-p['sub6']+p['a'],y-p['sub6']+p['a'],m,l)
 a=EN['A5 bar fundido'];sub(a+12,a+65,'Pero… esto se cae a pedazos.');sub(a+67,a+185,'El bar vive de cada canción de rock que suena allá abajo.\nDesde el Evento, no suena ninguna.');sub(a+191,a+239,'Sin canciones no hay regalías. Estamos fundidos.')
 a=EN['A5 trato'];sub(a+14,a+133,'Te devolvemos la vida. A cambio,\ndevolvele la música real al mundo.')
 a=EN['A5 banda'];sub(a+10,a+85,'Reuní a tu vieja banda de rock.\nGrabá una canción de rock.')
 a=EN['A5 y si digo que no'];sub(a+2,a+37,'¿Y si digo que no?')
 a=EN['A5 oficinistas y zurdo'];sub(a+12,a+92,'Hay un cielo para oficinistas. Te va a encantar.');sub(a+97,a+144,'¿Pero vos no eras zurdo?')
 bpy.data.orphans_purge(do_recursive=True);bpy.ops.wm.save_as_mainfile(filepath=str(out),relative_remap=True);bpy.ops.file.make_paths_relative();bpy.ops.wm.save_mainfile();print('GUARDADO',N,len(ed))
try:import bpy
except ImportError:preparar()
else:montar()

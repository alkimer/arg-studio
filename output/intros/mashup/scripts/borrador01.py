"""Mashup, borrador 01: une tomas del corte 06 de Doce oyentes con tomas de la V2. Sin generar nada, sin costo.
1) /opt/anaconda3/bin/python3 scripts/borrador01.py            copia tomas y prepara el sonido por escena
2) Blender -b "<doce_oyentes - corte 06.blend>" -S Edit --python-exit-code 1 --python scripts/borrador01.py
   lo abre solo como plantilla de escena y guarda en mashup - borrador 01.blend"""
import json
from pathlib import Path
BP=Path.home()/'Documents/BlenderProjects';V2=BP/'intro_media';C6=BP/'intros/doce_oyentes/media/corte06'
D=BP/'intros/mashup';M=D/'media/borrador01'
# nombre, origen, archivo, cuadro inicial en el archivo, duracion, zoom, corrimiento x   (DO = plano de Doce oyentes)
T=[(k,'DO',None,a,b-a,1,0) for k,a,b in [('B1',0,240),('I1',240,312)]]
T+=[('A2 desayuno','V2','intro-2.5_kelin_tv.mp4',0,143,1,0)]
T+=[(k,'DO',None,a,b-a,1,0) for k,a,b in [('B4',480,552),('B5',552,696),('I3',696,792),('B6',792,936)]]
T+=[('A5 bar fundido','V2','CLIP-2.1_1080p_20261009102640.mp4',0,240,1,0),
    ('A5 trato','V2','CLIP_3_1080p_20261008174155.mp4',20,134,1.25,0),
    ('A5 banda','V2','CLIP-M1_3C_1080p.mp4',20,86,1.3,287),
    ('I5','DO',None,1152,96,1,0),
    ('A5 y si digo que no','V2','CLIP_3_1080p_20261008174155.mp4',154,38,1,0),
    ('A5 oficinistas','V2','CLIP-4_1080p_20261008175346.mp4',0,98,1.3,287)]
P6=json.loads((C6/'planos06.json').read_text());POR={p['id']:p for p in P6}
T+=[(p['id'],'DO',None,p['a'],p['b']-p['a'],1,0) for p in P6 if p['a']>=1602]
PL=[];c=0
for n,o,f,s,d,z,x in T:
 p=dict(id=n,de=o,a=c,b=c+d,ini6=s if o=='DO' else None,src=POR[n]['src'] if o=='DO' else s,archivo=POR[n]['archivo'] if o=='DO' else f,zoom=z,x=x)
 if o=='DO':assert (POR[n]['a'],POR[n]['b'])==(s,s+d),n
 PL.append(p);c+=d
N=c;EN={p['id']:p['a'] for p in PL}
def audio():
 import shutil,subprocess as sp,numpy as np
 from scipy.io import wavfile
 S=48000;F=2000
 M.mkdir(parents=True,exist_ok=True)
 def copiar(o):
  d=M/o.name
  if not d.exists():shutil.copy2(o,d)
  assert d.stat().st_size==o.stat().st_size
 for p in PL:copiar((C6 if p['de']=='DO' else V2)/p['archivo'])
 rd=lambda f:np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(f),'-vn','-ac','2','-ar',str(S),'-f','f32le','-']),'<f4').reshape(-1,2).copy()
 def borde(x,i=144,o=144):
  x=x.copy();x[:i]*=np.linspace(0,1,i)[:,None];x[-o:]*=np.linspace(1,0,o)[:,None];return x
 m6=rd(C6/'mezcla06.wav');L=[];total=np.zeros((N*F,2),np.float32)
 def poner(n,x,a,canal):
  w=M/f'{n}.wav';pk=float(abs(x).max())
  assert not w.exists(),w
  wavfile.write(w,S,(np.clip(x,-1,1)*8388607).astype(np.int32)*256)
  L.append(dict(nombre=n,archivo=w.name,a=a,canal=canal));k=a*F;y=x[:len(total)-k];total[k:k+len(y)]+=y
  print(f'{n:22} {a:5} {len(x)/S:6.2f}s rms {20*np.log10(np.sqrt(np.mean(x*x))+1e-9):.1f} pico {pk:.2f}')
 q=lambda a,b:m6[a*F:b*F]
 poner('son_B1_I1',borde(q(0,312),1),0,1)
 # desayuno: solo Kelin, por el parlante de la tele, del 12,04 al 18; empalma con el 18 de B4
 k=rd(V2/'v2_apertura/kelin_p3.wav')[round((18-143/24)*S):18*S+4800];n=143*F
 X=np.fft.rfft(k.mean(1));fq=np.fft.rfftfreq(len(k),1/S);X*=1/np.sqrt(1+(240/np.maximum(fq,1))**6)/np.sqrt(1+(fq/4200)**6)
 t=np.repeat(np.fft.irfft(X,len(k))[:n,None],2,1).astype(np.float32);t*=np.sqrt(np.mean(q(312,480)**2)/np.mean(t*t));poner('son_A2_kelin_tele',borde(t),EN['A2 desayuno'],2)
 # piano a bar; el final de la frase de Janis cae sobre el plano siguiente
 poner('son_B4_B6',borde(q(480,945),1,3*F),EN['B4'],1)
 def voz(n,f,s,d,g,canal=2):poner(n,borde(rd(V2/f)[s*F:(s+d)*F]*g),EN[n[4:].replace('_',' ')],canal)
 voz('son_A5_bar_fundido','CLIP-2.1_1080p_20261009102640.mp4',0,240,1.9)
 poner('voz_cristian_fundido',borde(rd(V2/'CRISTIAN_03.wav')*1.15),EN['A5 bar fundido']+10,3)
 voz('son_A5_trato','CLIP_3_1080p_20261008174155.mp4',20,134,1.85,1)
 voz('son_A5_banda','CLIP-M1_3C_1080p.mp4',20,86,1.85)
 poner('son_I5_ensayo',borde(q(1152,1248)),EN['I5'],1)
 voz('son_A5_y_si_digo_que_no','CLIP_3_1080p_20261008174155.mp4',154,38,1.85)
 poner('voz_cristian_no',borde(rd(V2/'CRISTIAN_04.wav')*1.4),EN['A5 y si digo que no']+2,3)
 voz('son_A5_oficinistas','CLIP-4_1080p_20261008175346.mp4',0,98,1.55,1)
 poner('son_juego_y_cierre',borde(q(1602,2586),144,1),EN['G1'],2)
 print('suma pico',abs(total).max())
 (M/'plan01.json').write_text(json.dumps(dict(N=N,planos=PL,sonidos=L),ensure_ascii=False,indent=1))
 for p in PL:print(p['a'],p['b'],round(p['a']/24,2),p['id'])
def montar():
 import bpy
 out=D/'mashup - borrador 01.blend';assert bpy.app.background and not out.exists(),out
 s=bpy.data.scenes['Edit']
 viejos=[(t.frame_final_start,t.frame_final_end,t.text,tuple(t.location)) for t in s.sequence_editor.strips_all if t.type=='TEXT']
 s.sequence_editor_clear();s.animation_data_clear();s.timeline_markers.clear()
 s.frame_start,s.frame_end=0,N-1;assert s.render.fps==24 and s.render.resolution_x==1920
 ed=s.sequence_editor_create().strips
 for x in json.loads((M/'plan01.json').read_text())['sonidos']:ed.new_sound(x['nombre'],str(M/x['archivo']),x['canal'],x['a'])
 for i,p in enumerate(PL):
  t=ed.new_movie(f"{p['id']} · {p['de']} · {Path(p['archivo']).stem}",str(M/p['archivo']),4+i%2,p['a']-p['src'])
  t.frame_final_start,t.frame_final_end=p['a'],p['b'];assert (t.frame_final_start,t.frame_final_end)==(p['a'],p['b'])
  e=t.elements[0];assert (e.orig_width,e.orig_height)==(1920,1080),p
  t.transform.scale_x=t.transform.scale_y=p['zoom'];t.transform.offset_x=p['x'];s.timeline_markers.new(p['id'],frame=p['a'])
 def fuente(f):
  x=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/'+f,check_existing=True)
  if not x.packed_file:x.pack()
  return x
 AR,DIN=fuente('Arial Bold.ttf'),fuente('DIN Condensed Bold.ttf')
 def sub(a,b,m,pos=(.5,.098)):
  t=ed.new_effect(f'SUB_ES_{a:04d}','TEXT',8,a,length=b-a);t.text=m;t.font_size=48;t.color=(1,1,1,1);t.alignment_x=t.anchor_x='CENTER';t.anchor_y='CENTER'
  t.location=pos;t.font=AR;t.use_shadow=True;t.use_box=True;t.box_color=(.003,.008,.01,.82)
 for p in PL:   # subtitulos de los planos de Doce oyentes, corridos con su plano
  if p['de']=='DO':
   for a,b,m,l in viejos:
    if p['ini6']<=a<p['ini6']+p['b']-p['a']:sub(a-p['ini6']+p['a'],b-p['ini6']+p['a'],m,l)
 d=EN['A2 desayuno'];sub(d+6,d+141,'Hace seis meses, el Evento hizo que\nel mundo olvidara la música real.',(.73,.115))
 a=EN['A5 bar fundido']
 sub(a+12,a+65,'Pero… esto se cae a pedazos.')
 sub(a+67,a+185,'El bar vive de cada canción de rock que suena allá abajo.\nDesde el Evento, no suena ninguna.');sub(a+191,a+239,'Sin canciones no hay regalías. Estamos fundidos.')
 a=EN['A5 trato'];sub(a+14,a+133,'Te devolvemos la vida. A cambio,\ndevolvele la música real al mundo.')
 a=EN['A5 banda'];sub(a+10,a+85,'Reuní a tu vieja banda de rock.\nGrabá una canción de rock.')
 a=EN['A5 y si digo que no'];sub(a+2,a+37,'¿Y si digo que no?')
 a=EN['A5 oficinistas'];sub(a+12,a+92,'Hay un cielo para oficinistas. Te va a encantar.')
 # placa del Evento, texto editable en ingles
 for k,(ini,y,m,z,col) in enumerate([(6,664,'SIX MONTHS AGO,',62,(1,.941,.831,1)),(20,722,'THE EVENT',136,(1,.561,.125,1)),(30,854,'MADE THE WORLD',74,(1,.941,.831,1)),(30,926,'FORGET REAL MUSIC.',74,(1,.941,.831,1))]):
  t=ed.new_effect(f'PLACA_EN_EVENTO_{k+1}','TEXT',9+k,d+ini,length=143-ini);t.text=m;t.font=DIN;t.font_size=z;t.color=col;t.anchor_x=t.alignment_x='LEFT';t.anchor_y='TOP';t.location=(112/1920,1-y/1080);t.use_shadow=True;t.use_box=False
 bpy.data.orphans_purge(do_recursive=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(out),relative_remap=True);bpy.ops.file.make_paths_relative();bpy.ops.wm.save_mainfile()
 print('GUARDADO',N,len(ed))
try:import bpy
except ImportError:audio()
else:montar()

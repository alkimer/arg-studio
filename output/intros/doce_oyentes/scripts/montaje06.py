"""Corte 06: los 27 planos aprobados, cada uno en su tira, con mezcla06.wav y subtitulos ES.
Blender en segundo plano:  Blender -b "doce_oyentes - corte 06.blend" -S Edit --python scripts/montaje06.py"""
import json,sys
from pathlib import Path
import bpy
f=Path(bpy.data.filepath);assert bpy.app.background and f.name=='doce_oyentes - corte 06.blend'
s=bpy.data.scenes['Edit'];M=f.parent/'media/corte06';N=2586
s.sequence_editor_clear();s.animation_data_clear();s.timeline_markers.clear()
s.frame_start,s.frame_end=0,N-1;s.render.fps,s.render.fps_base=24,1
s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=1920,1080,100;s.render.use_sequencer=True;s.audio_volume=1
ed=s.sequence_editor_create().strips
ed.new_sound('MEZCLA EN 06',str(M/'mezcla06.wav'),1,0)
for i,p in enumerate(json.loads((M/'planos06.json').read_text())):
 t=ed.new_movie(f"{p['id']} · {Path(p['archivo']).stem}",str(M/p['archivo']),2+i%2,p['a']-p['src'])
 t.frame_final_start,t.frame_final_end=p['a'],p['b'];assert (t.frame_final_start,t.frame_final_end)==(p['a'],p['b'])
 e=t.elements[0];assert (e.orig_width,e.orig_height)==(1920,1080),p
 s.timeline_markers.new(p['id'],frame=p['a'])
SUB=[  # segundo de entrada, de salida, texto
(.083,3,'Estabas muerto, loco. Clínicamente.'),(3.167,5.917,'Como los números de tu banda en Spotify.'),(6.458,9.875,'¡Ey! Teníamos doce oyentes mensuales.'),
(10.208,12.917,'Esa misma mañana.'),(13.25,16.917,'Hace seis meses, el Evento hizo que\nel mundo olvidara la música real.'),(17,17.917,'Kelin Duma anuncia nuevo tema.'),(18,18.917,'Kelin 3, Kelin 3.'),(19,20,'Hoy: Kelin. Mañana: Kelin.'),
(23,24.5,'Muerte por piano.'),(24.61,25.96,'Departamento de Música.'),(26,27.39,'¿Y cómo llego?'),(27.46,29,'El traslado está incluido.'),(29.49,31.79,'¿Era necesaria la bolsa?'),(31.87,32.94,'Es el reglamento.'),
(33,34.35,'¿Qué es este lugar?'),(34.45,36.44,'Bienvenido al Bar 27.'),(36.45,39.25,'Acá vivimos los rockeros que murieron a los 27.'),(39.5,41.36,'Te devolvemos la vida.'),(41.62,44.32,'Vos devolvele la música al mundo.'),
(45,46.33,'Escuchamos sus discos.'),(46.34,47.99,'Volvé a juntar a la banda.'),(52,55.583,'Graben un tema. En vivo. Con público.'),(55.75,57.75,'Cuatro giras.'),(61.75,62.75,'Cero conciertos.'),
(63,64.62,'¿Alerta de tsunami?'),(64.75,66.74,'¡Cristian, estamos en La Pampa!'),
(77.75,79.95,'Te mudaste a Bahía Blanca.'),(80.05,81.45,'Te llevaste las guitarras.'),(81.6,83.95,'Hasta el alargue te llevaste.'),(84.25,86.15,'Y a mí me dejaste acá.'),(86.35,87.95,'¡All green, bro!'),(88.2,90.65,'Esta vez me voy con vos.'),
(91.75,93.95,'El rock and roll nunca muere.'),(94.05,96.45,'Parece que yo tampoco.'),(98.083,100.65,'Próximamente.'),
(101.333,102.333,'Che, hermano…'),(102.458,104.167,'Yo era uno de los doce.'),(104.292,105.667,'Eran muy buenos.')]
fu=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Arial Bold.ttf');fu.pack()
# corridos para no tapar las placas en ingles
POS={SUB[4][2]:(.73,.115),SUB[5][2]:(.5,.92),SUB[6][2]:(.5,.92),SUB[7][2]:(.5,.92),'Próximamente.':(.24,.098)}
for a,b,m in SUB:
 a,b=round(a*24),round(b*24);t=ed.new_effect(f'SUB_ES_{a:04d}','TEXT',6,a,length=b-a);t.text=m
 t.font_size=48;t.color=(1,1,1,1);t.alignment_x=t.anchor_x='CENTER';t.anchor_y='CENTER';t.location=POS.get(m,(.5,.098));t.font=fu
 t.use_shadow=True;t.use_box=True;t.box_color=(.003,.008,.01,.82)
s.frame_set(0);bpy.ops.file.make_paths_relative();bpy.ops.wm.save_as_mainfile(filepath=str(f));print('GUARDADO',len(ed))

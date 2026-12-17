"""Blender 5.2 en segundo plano, escena Edit de la variante de trabajo."""
import bpy
from pathlib import Path

file = Path(bpy.data.filepath)
assert bpy.app.background and file.parent.name == 'doce_oyentes' and file.stem.endswith("corte 04")
s = bpy.context.scene
assert s.name == 'Edit'
s.sequence_editor_clear()
s.animation_data_clear()
s.timeline_markers.clear()
s.frame_start, s.frame_end = 0, 2639
s.render.fps, s.render.fps_base = 24, 1
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1920,1080,100
s.audio_volume = 1
s.render.use_sequencer = True
ed = s.sequence_editor_create().strips
shared = file.parents[2]/'intro_media'
local = file.parent/'media'
font = bpy.data.fonts.load('/System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf')
font.pack()
amber = (1,.55,.10,1)
cream = (1,.93,.79,1)

def shot(name,a,b,src=0,z=1,end=None,x=0):
    p = next(d/name for d in (local/"corte03",local,shared) if (d/name).exists())
    assert p.exists(), p
    if name.endswith('.png'):
        t = ed.new_image(p.stem,str(p),3,a)
        t.frame_final_duration = b-a
    else:
        t = ed.new_movie(p.stem,str(p),3,a-src)
        t.frame_final_start = a
        t.frame_final_end = b
    im = t.elements[0]
    scale = max(1920/im.orig_width,1080/im.orig_height)
    for frame,zoom in [(a,z),(b-1,end or z)]:
        t.transform.scale_x = t.transform.scale_y = zoom*scale
        t.transform.offset_x = x
        if end:
            for prop in ['scale_x','scale_y']:
                t.transform.keyframe_insert(prop,frame=frame)
    assert (t.frame_final_start,t.frame_final_end)==(a,b),name
    return t

def label(a,b,msg,size,y=.5,ch=8,color=cream,box=False,x=.5):
    sub = ch==15
    t=ed.new_effect(('SUB_ES_' if sub else 'PLACA_EN_')+str(a)+'_'+str(ch),'TEXT',ch,a,length=b-a)
    t.text=msg
    if not sub:
        t.font=font
    t.font_size=size
    t.color=color
    t.alignment_x=t.anchor_x='CENTER'
    t.anchor_y='CENTER'
    t.location=(x,y)
    t.use_shadow=True
    if box:
        t.use_box=True
        t.box_color=(.003,.008,.01,.82)
    return t

def sub(a,b,msg):
    label(a,b,msg,48,.098,15,(1,1,1,1),True)

def layer(name,a,b,h,x,y,ch=5,fade=False):
    path=local/'corte03'/name
    if name.endswith('.mov'):
        t=ed.new_movie(name,str(path),ch,a)
        assert t.frame_duration>=b-a,(name,t.frame_duration,b-a)
        t.frame_final_end=b
    else:
        t=ed.new_image(name,str(path),ch,a)
        t.frame_final_duration=b-a
    t.blend_type='ALPHA_OVER'
    t.transform.scale_x=t.transform.scale_y=h/t.elements[0].orig_height
    t.transform.offset_x=x
    t.transform.offset_y=y
    if fade:
        for f,v in [(a,0),(a+8,1)]:
            t.blend_alpha=v
            t.keyframe_insert('blend_alpha',frame=f)
    return t

for a,msg in [(0,'Intercom'),(240,'07.30'),(384,'Evento'),(600,'Piano'),(708,'Cielo'),
              (840,'Bar 27'),(1168,'Live'),(1332,'Giras'),(1440,'Jim'),(1536,'Regreso'),
              (1680,'MP3'),(1944,'Felipe Solá'),(1992,'Wipi'),(2400,'Afiche'),(2496,'Doce')]:
    s.timeline_markers.new(msg,frame=a)
ed.new_effect('Fondo','COLOR',1,0,length=2640).color=(.009,.026,.029)
ed.new_sound('MEZCLA EN 04',str(local/'corte04'/'mezcla04.wav'),2,0)
call='llamada-intercomunicador-pantalla-dividida.png'
shot('intercomunicador-primer-plano.png',0,47,z=1.15,end=1.28)
shot(call,47,143,z=1,end=1.045)
shot(call,143,240,z=1.65,end=1.74,x=600)
sub(4,68,'Estabas muerto, loco. Clínicamente.')
sub(68,140,'Como los números de tu banda en Spotify.')
sub(145,230,'¡Ey! Teníamos doce oyentes mensuales.')
shot('intro-1.mp4',240,318,8)
label(244,312,'EARLIER THAT MORNING',76,.74,box=True)
sub(244,312,'Esa misma mañana')
shot('intro-2.mp4',318,384,10)
label(384,504,'SIX MONTHS AGO,',70,.69)
label(396,504,'THE EVENT',180,.53,9,amber)
label(410,504,'MADE THE WORLD FORGET REAL MUSIC.',84,.36,10)
sub(384,504,'Hace seis meses, el Evento hizo que el mundo olvidara la música real.')
shot('intro-2.5_kelin_tv.mp4',504,600,16)
label(508,600,'NOW EVERY CHANNEL PLAYS KELIN DUMA.',64,.235,box=True)
sub(508,600,'Ahora, en todos los canales suena Kelin Duma.')
shot('intro-3.mp4',600,654,23)
shot('intro-4.mp4',654,696,38)
label(663,696,'SKIP AD   >',59,.22,box=True,x=.86)
shot('intro-5-cielo.mp4',708,840,32)
shot('intro-8.1.mp4',840,881,16)
shot('CLIP_3_1080p_20261008174155.mp4',881,994,41,z=1.05,end=1.19)
sub(845,906,'Te devolvemos la vida.')
sub(906,994,'A cambio, devolvele la música real al mundo.')
shot('CLIP-M1_3C_1080p.mp4',994,1072,24,z=1.17)
sub(996,1072,'Reuní a tu vieja banda. Grabá un tema de rock.')
shot('CLIP-1.2.mp4',1072,1240,8,z=1.05,end=1.19).blend_alpha=.22
layer('disco.png',1072,1152,810,0,60,fade=True)
label(1072,1152,'LA BABOSA',60,.215,box=True)
label(1152,1240,'RECORD IT',83,.69)
label(1156,1240,'LIVE',229,.51,9,amber)
label(1168,1240,'IN FRONT OF AN AUDIENCE.',74,.33,10)
sub(1152,1240,'Grábenla en vivo. Con público.')
shot('CLIP-M2_3D_1080p.mp4',1240,1332,0,z=1.24,end=1.34,x=-208)
sub(1256,1332,'Así el mundo entero volverá a recordar la música real.')
shot('disco.png',1332,1440,z=1.28,end=1.37).blend_alpha=.23
label(1332,1440,'LA BABOSA    /    ON THE ROAD',56,.75,color=amber)
label(1332,1440,'FOUR TOURS.',160,.57,9)
label(1380,1440,'ZERO SHOWS.',160,.39,10,(1,.24,.08,1))
sub(1332,1380,'Cuatro giras.')
sub(1380,1440,'Cero conciertos.')
shot('doceCasaJimInterior.png',1440,1536,z=1.55,end=1.62).blend_alpha=.2
layer('jim.png',1440,1536,1880,-482,-476)
label(1440,1536,'LA PAMPA    /    TOUR DIARY',55,.71,color=amber,x=.705)
label(1440,1536,'TSUNAMI WARNING',94,.54,9,x=.705)
label(1482,1536,'SHOW CANCELED',82,.4,10,(1,.26,.1,1),x=.705)
sub(1440,1482,'¿Alerta de tsunami?')
sub(1482,1536,'¡Cristian, estamos en La Pampa!')
shot('fiery_notes_morgue.mp4',1536,1618,136)
flash=ed.new_effect('Descarga','COLOR',5,1592,length=5)
flash.color=(1,.94,.81)
flash.blend_type='ALPHA_OVER'
for f,v in [(1592,.78),(1596,0)]:
    flash.blend_alpha=v
    flash.keyframe_insert('blend_alpha',frame=f)
shot('gameplay/se_levanta_camilla_v2.mp4',1618,1680,14)
shot('gameplay/reproductor_mp3_v2.mp4',1680,1944,98)
shot('casa.png',1944,1992,z=1,end=1.105)
label(1944,1992,'FELIPE SOLÁ',80,.74,box=True)
shot('living.png',1992,2124,z=1.1,end=1.14)
layer('cris.png',1992,2124,953,528,-56,6)
layer('wipi_idle.mov',1992,2124,535,-283,-176)
sub(1992,2041,'Te mudaste a Bahía Blanca.')
sub(2041,2076,'Te llevaste las guitarras.')
sub(2076,2124,'Hasta el alargue te llevaste.')
shot('living.png',2124,2256,z=1.66,end=1.75,x=400)
layer('wipi_smoking.mov',2124,2256,1200,150,-165)
sub(2125,2159,'Y a mí me dejaste acá.')
sub(2171,2203,'¡All green, bro!')
sub(2203,2254,'Esta vez me voy con vos.')
shot('gameplay/gameplay_4.mp4',2256,2304,53)
shot('doceCasaJimInterior.png',2304,2352,z=1.09,end=1.17)
shot('doceIglesiaLopezLecubeExterior.png',2352,2400,z=1.1,end=1.025)
sub(2282,2337,'El rock and roll nunca muere.')
sub(2337,2395,'Parece que yo tampoco.')
shot('poster_la_babosa.png',2400,2496)
shot('living.png',2496,2610,z=1.29,end=1.34)
layer('cris.png',2496,2610,1790,495,-440,6)
layer('wipi_idle.mov',2496,2610,1040,-298,-147)
sub(2496,2526,'Che, hermano…')
sub(2526,2576,'Yo era uno de los doce.')
sub(2576,2610,'Eran muy buenos.')
label(2610,2640,'#SAVETHEMUSIC',110,color=amber)
s.frame_set(0)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_as_mainfile(filepath=str(file))

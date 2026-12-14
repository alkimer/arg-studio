"""Blender 5.2 en segundo plano, escena Edit de la variante de trabajo."""
import bpy
from pathlib import Path

file = Path(bpy.data.filepath)
assert bpy.app.background and file.parent.name == 'doce_oyentes' and file.stem.endswith(('corte 01','corte 02'))
second = file.stem.endswith('02')
s = bpy.context.scene
assert s.name == 'Edit'
s.sequence_editor_clear()
s.animation_data_clear()
s.timeline_markers.clear()
s.frame_start, s.frame_end = 0, 2279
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
    p = local/name if (local/name).exists() else shared/name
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

for a,msg in [(0,'Intercom'),(240,'07.30'),(384,'Evento'),(600,'Piano'),(768,'Cielo'),
              (960,'Bar 27'),(1152,'Banda'),(1330,'Oferta'),(1608,'Regreso'),
              (1752,'MP3'),(2016,'Pueblo'),(2160,'Afiche')]:
    s.timeline_markers.new(msg,frame=a)
ed.new_effect('Fondo','COLOR',1,0,length=2280).color=(.009,.026,.029)
ed.new_sound('MEZCLA EN 01',str(local/'doce.wav'),2,0)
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
label(384,464,'SIX MONTHS AGO',71,.61,color=amber)
label(396,464,'THE WORLD FORGOT MUSIC.',134,.46,9)
sub(384,464,'Hace seis meses, el mundo se olvidó de la música.')
shot('intro-2.5_kelin_tv.mp4',464,514,10)
label(514,562,'EXCEPT FOR THIS GUY.',132,color=amber)
sub(514,562,'Salvo por este tipo.')
shot('intro-2.5_kelin_tv.mp4',562,600,98)
shot('intro-3.mp4',600,654,23)
shot('intro-4.mp4',654,696,38)
label(663,696,'SKIP AD   >',59,.22,box=True,x=.86)
shot('intro-5-cielo.mp4',708 if second else 768,840,32 if second else 92)
sub(715,771,'Central, Unidad Doce. Hubo un accidente.')
sub(771,843,'Tenemos un muerto en el lugar.')
shot('intro-7.3_1080p_20261014101426.mp4',840,960,101)
bar='CLIP-2.1_1080p_20261009102640.mp4'
if second:
    shot('intro-8.1.mp4',960,1010,11)
    shot(bar,1010,1100,98,z=1.21,end=1.28)
    shot(bar,1100,1152,188,z=1.64,x=551)
else:
    shot(bar,960,1152,48)
sub(979,1048,'Vivimos del rock que suena allá abajo.')
sub(1048,1100,'Desde el Evento, nada.')
sub(1100,1152,'Sin regalías, estamos fundidos.')
shot('CLIP-M1_3C_1080p.mp4',1152,1230,24,z=1.1 if second else 1)
sub(1154,1230,'Reuní a tu vieja banda. Grabá un tema de rock.')
label(1230,1330,'LA BABOSA    /    12 MONTHLY LISTENERS',58,.68,color=amber)
if second:
    label(1234,1330,'HIS BAND CAN MAKE THE WORLD',95,.52,9)
    label(1243,1330,'REMEMBER WITH ONE SONG.',96,.39,10)
    sub(1230,1330,'Con un tema de su banda, el mundo puede recordar.')
else:
    label(1234,1330,'FOUR MUSICIANS. ONE SONG.',115,.52,9)
    label(1243,1330,'TO MAKE THE WORLD REMEMBER.',82,.39,10)
    sub(1230,1330,'Cuatro músicos. Una canción para que el mundo recuerde.')
shot('CLIP_3_1080p_20261008174155.mp4',1330,1484,z=1.07 if second else 1,end=1.35 if second else None)
sub(1335,1396,'Te devolvemos la vida.')
sub(1396,1484,'A cambio, devolvele la música real al mundo.')
if second:
    shot('CLIP-1.2.mp4',1484,1518,4,z=1.22)
else:
    shot('CLIP_3_1080p_20261008174155.mp4',1484,1518,154,z=1.1)
sub(1484,1518,'¿Y si digo que no?')
shot('CLIP-4_1080p_20261008175346.mp4',1518,1608,z=1.49 if second else 1,x=433 if second else 0)
sub(1528,1608,'Hay un cielo para oficinistas. Te va a encantar.')
shot('fiery_notes_morgue.mp4',1608,1690,136)
if second:
    flash = ed.new_effect('Descarga','COLOR',5,1664,length=5)
    flash.color=(1,.94,.81)
    flash.blend_type='ALPHA_OVER'
    for f,v in [(1664,.78),(1668,0)]:
        flash.blend_alpha=v
        flash.keyframe_insert('blend_alpha',frame=f)
shot('gameplay/se_levanta_camilla_v2.mp4',1690,1752,14)
shot('gameplay/reproductor_mp3_v2.mp4',1752,2016,98)
shot('gameplay/gameplay_4.mp4',2016,2064,53)
shot('doceCasaJimInterior.png',2064,2112,z=1.09,end=1.17)
shot('doceIglesiaLopezLecubeExterior.png',2112,2160,z=1.1,end=1.025)
sub(2044,2100,'El rock and roll nunca muere.')
sub(2100,2157,'Parece que yo tampoco.')
shot('poster_la_babosa.png',2160,2280)
s.frame_set(0)
bpy.ops.file.make_paths_relative()
bpy.ops.wm.save_as_mainfile(filepath=str(file))

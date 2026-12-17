"""Montaje de revisión a partir del máster 03, sin cambiar el registro de Blender."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess as sp,sys,tempfile
home=Path.home()/'Documents/BlenderProjects'
media=home/'intro_media'
master=home/'exports/doce_oyentes/ARG intro doce_oyentes corte 03_EN_subES_2026-12-16.mp4'
tmp=tempfile.TemporaryDirectory()
d=Path(tmp.name)
cream='#ffefd2'
gold='#ffb535'
def titles(file,lines,opaque=False):
    canvas=Image.new('RGBA',(1920,1080),'#03090a' if opaque else (0,0,0,0))
    draw=ImageDraw.Draw(canvas)
    for msg,y,size,col,box in lines:
        font=ImageFont.truetype('/System/Library/Fonts/Supplemental/'+('Arial.ttf' if col=='white' else 'DIN Condensed Bold.ttf'),size)
        x=960
        l,t,r,b=draw.textbbox((x,y),msg,anchor='mm',font=font)
        assert l>60,(l,msg)
        if box:draw.rounded_rectangle((l-22,t-14,r+22,b+14),6,fill=(0,0,0,212))
        draw.text((x,y),msg,anchor='mm',font=font,fill=col)
    canvas.save(d/file)
def sub(msg):
    return (msg,970,44,'white',True)
titles('event.png',[('SIX MONTHS AGO,',329,82,cream,False),('THE EVENT',545,202,gold,False),('MADE THE WORLD FORGET REAL MUSIC.',729,93,cream,False),sub('Hace seis meses, el Evento hizo que el mundo olvidara la música real.')],True)
titles('tv.png',[('NOW EVERY CHANNEL PLAYS KELIN DUMA.',826,72,cream,True),sub('Ahora, en todos los canales suena Kelin Duma.')])
titles('live.png',[('RECORD IT',330,98,cream,False),('LIVE',570,245,gold,False),('IN FRONT OF AN AUDIENCE.',752,86,cream,False),sub('Grábenla en vivo. Con público.')],True)
titles('janis.png',[sub('Así el mundo entero volverá a recordar la música real.')])
cmd=['ffmpeg','-v','error','-n']
for path in [master,media/'intro-2.5_kelin_tv.mp4',media/'CLIP-M2_3D_1080p.mp4',d/'event.png',d/'tv.png',d/'live.png',d/'janis.png',sys.argv[1]]:
    cmd+=['-i',str(path)]
filters="""[1:v]trim=start_frame=16:end_frame=112,setpts=PTS-STARTPTS+504/24/TB[tv];
[2:v]trim=end_frame=92,scale=2380:1338,crop=1920:1080:438:128,setpts=PTS-STARTPTS+1240/24/TB[j];
[0:v][3:v]overlay=enable='between(n,384,503)'[a];
[a][tv]overlay=enable='between(n,504,599)'[b];
[b][4:v]overlay=enable='between(n,508,599)'[c];
[c]drawbox=x=0:y=875:w=iw:h=205:color=black:t=fill:enable='between(n,1072,1151)'[e];
[e][5:v]overlay=enable='between(n,1152,1239)'[f];
[f][j]overlay=enable='between(n,1240,1331)'[g];
[g][6:v]overlay=enable='between(n,1256,1331)'[video]"""
sp.run(cmd+['-filter_complex',filters,'-map','[video]','-map','7:a','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',sys.argv[2]],check=True)

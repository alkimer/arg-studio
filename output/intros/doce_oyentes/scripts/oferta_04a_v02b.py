"""04A v02B. Reemplaza B8 y B9 sin recodificar los demás planos ni el audio."""
from pathlib import Path
import subprocess as sp, tempfile, os
from PIL import Image, ImageDraw
from oferta_04a_v01 import rev, font, ivory, orange, mic
old=rev/'04A-Oferta-v01B.mp4'
new=rev/'04A-Oferta-v02B.mp4'
out=rev/'04A-Oferta-v02B'
out.mkdir(exist_ok=True)
def ff(*args):
    sp.run(['ffmpeg','-y','-v','error',*map(str,args)],check=True)
def captions(start):
    return f'00:00:{start:02d},000 --> 00:00:{start+1:02d},958\nGraben un tema. En vivo. Con público.'
cues=(rev/'04A-Oferta-v01/ES-B.srt').read_text().strip().split('\n\n')
assert len(cues)==10 and 'Con público.' in cues[7]
cues=[s.split('\n',1)[1] for s in cues]
cues[6:8]=[captions(18)]
sub=out/'ES-B.srt'
sub.write_text(''.join(f'{i}\n{x}\n\n' for i,x in enumerate(cues,1)))
short=out/'ES-13s.srt'
short.write_text('1\n'+captions(4)+'\n')
with tempfile.TemporaryDirectory(dir=out) as tmp:
    d=Path(tmp)
    # Solo tipografía de B8. Las tres líneas se leen juntas durante 48 cuadros.
    card=Image.new('RGBA',(1920,1080))
    ink=ImageDraw.Draw(card)
    for y,line,face,size,c in [(399,'Record one song.','Georgia',74,ivory),(520,'Live.','Georgia Italic',101,ivory),(664,'With an audience.','Georgia Italic',74,orange)]:
        f=font(face,size)
        assert ink.textlength(line,font=f)<790
        ink.text((107,y+4),line,font=f,anchor='lm',fill=(0,0,0,180))
        ink.text((104,y),line,font=f,anchor='lm',fill=c)
    card.save(d/'type.png')
    ff('-framerate',24,'-i',mic,'-framerate',24,'-i',d/'type.png','-filter_complex',
       '[0:v]scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1[bg];[1:v]format=yuva420p[fg];[bg][fg]overlay,loop=47:1:0,setpts=N/(24*TB)[v]',
       '-map','[v]','-frames:v',48,'-c:v','libx264','-preset','veryfast','-crf',15,'-r',24,'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',d/'1.mp4')
    # El mapa limpio de A conserva los cuatro sellos y su sincronía con el audio de B.
    for i,src,sec,n in [(0,old,0,432),(2,rev/'04A-Oferta-v01A.mp4',20,48),(3,old,22,216)]:
        ff('-ss',sec,'-i',src,'-map','0:v:0','-frames:v',n,'-c:v','copy',d/f'{i}.mp4')
    (d/'list.txt').write_text(''.join(f"file '{i}.mp4'\nduration {secs}\n" for i,secs in enumerate([18,2,2,9])))
    ff('-f','concat','-safe',0,'-i',d/'list.txt','-i',old,'-i',sub,'-map','0:v','-map','1:a','-map','2:s','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0',0,'-movflags','+faststart',d/new.name)
    os.replace(d/new.name,new)
    ff('-ss',14,'-i',new,'-i',short,'-map','0:v','-map','0:a','-map','1:s','-frames:v',312,'-t',13,'-c:v','copy','-c:a','aac','-b:a','256k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0',0,'-movflags','+faststart',out/'04A-Condicion-v02B.mp4')

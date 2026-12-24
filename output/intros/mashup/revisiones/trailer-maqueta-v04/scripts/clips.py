# Arma los clips v04 desde los PNG de Unity. franja: (x,y,w,h) solo en la morgue, para sacar las barras negras.
import sys,csv,subprocess as sp
from pathlib import Path
from PIL import Image,ImageDraw
S=Path(sys.argv[1]);D=Path(__file__).resolve().parents[1]/'capturas'
def clip(n,a,b,rect=None,cursor=None,clicks=()):
    x,y,w,h=rect or (0,0,1920,1080)
    pos={}
    for l in (S/f't_{n}/datos.csv').read_text().splitlines()[1:]:
        if l[0].isdigit(): c=l.split(',');pos[int(c[0])]=(int(c[7]),1080-int(c[8]))
    ff=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-vf','scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1','-pix_fmt','yuv420p','-c:v','libx264','-crf','14',str(D/f'{n}-v04.mp4')],stdin=sp.PIPE)
    for i in range(a,b):
        im=Image.open(S/f't_{n}/{i:04d}.png').convert('RGB')
        if cursor and cursor[0]<=i<cursor[1]:
            d=ImageDraw.Draw(im);px,py=pos[i];r=7 if any(j<=i<j+3 for j in clicks) else 9
            d.ellipse((px-r-3,py-r-3,px+r+3,py+r+3),fill=(10,14,20));d.ellipse((px-r,py-r,px+r,py+r),fill=(255,251,239))
            for j in clicks:
                if 0<=i-j<6:
                    q=16+(i-j)*2;d.ellipse((px-q,py-q,px+q,py+q),outline=(255,160,47),width=3)
        ff.stdin.write(im.crop((x,y,x+w,y+h)).tobytes())
    ff.stdin.close();assert ff.wait()==0
    (D/f'{n}-v04-datos.csv').write_text((S/f't_{n}/datos.csv').read_text());print(n,b-a)
clip('house',66,126)
clip('jim',0,360)
# Póster final: acercamiento lento sobre el arte existente
from PIL import Image as I
im=I.open(Path.home()/'Documents/BlenderProjects/intro_media/poster_la_babosa.png').convert('RGB');W,H=im.size;n=96
ff=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','24','-i','-','-vf','scale=out_color_matrix=bt709,setsar=1','-pix_fmt','yuv420p','-c:v','libx264','-crf','14',str(D/'poster-v04.mp4')],stdin=sp.PIPE)
for i in range(n):
    z=1+.035*i/(n-1);w,h=W/z,H/z;x,y=(W-w)/2,(H-h)/2
    ff.stdin.write(im.transform((1920,1080),I.Transform.EXTENT,(x,y,x+w,y+h),I.Resampling.BICUBIC).tobytes())
ff.stdin.close();assert ff.wait()==0

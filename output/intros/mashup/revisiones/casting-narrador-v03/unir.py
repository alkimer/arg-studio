from comparar import D,run,tempfile,Path
from PIL import Image,ImageFont,ImageDraw
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    inp=[]; filters=[]
    for i in range(5):
        im=Image.new('RGBA',(210,48))
        d=ImageDraw.Draw(im)
        title=f'G{i+1}'+('  ·  EDITADA' if i==4 else '')
        f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',21)
        d.rounded_rectangle((0,0,int(f.getlength(title))+32,43),6,fill=(7,13,16,224))
        d.text((16,21),title,fill='#ffb654',font=f,anchor='lm')
        im.save(t/f'{i}.png')
        inp+=['-i',D/f'G{i+1}-prueba.mp4','-i',t/f'{i}.png']
        filters+= [f'[{i*2}:v]scale=1280:720,setpts=PTS-STARTPTS[x{i}];[x{i}][{i*2+1}:v]overlay=24:24[v{i}];[{i*2}:a]atrim=end_sample=1160000,asetpts=PTS-STARTPTS[a{i}]']
    filters+=[''.join(f'[v{i}][a{i}]' for i in range(5))+'concat=n=5:v=1:a=1[outv][outa]']
    run(*inp,'-filter_complex',';'.join(filters),'-map','[outv]','-map','[outa]','-r',24,'-c:v','libx264','-crf',18,'-preset','veryfast','-c:a','aac','-b:a','224k','-movflags','+faststart',D/'Comparativa-G1-G5.mp4')

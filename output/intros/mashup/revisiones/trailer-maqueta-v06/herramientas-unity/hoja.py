import sys
from PIL import Image
from toma import S
o=Image.new('RGB',(1920,1440))
for i,n in enumerate(map(int,sys.argv[2:14])): o.paste(Image.open(S+f't_{sys.argv[1]}/{n:04d}.png').convert('RGB').resize((640,360)),((i%3)*640,(i//3)*360))
o.save(S+'cj.png')

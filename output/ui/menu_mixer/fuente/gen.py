import subprocess,os
from PIL import Image,ImageOps
A=Image.open('amp.png').convert('RGBA')
# tapar REVERB con textura limpia del propio frente
src=A.crop((462,42,522,258)); W=66
a=A.copy(); x=1250
while x<1436:
    t=src if ((x-1250)//60)%2==0 else ImageOps.mirror(src)
    w=min(60,1436-x); a.paste(t.crop((0,0,w,216)),(x,42)); x+=60
a.save('amp_sin_reverb.png')
A.crop((1480,68,1838,246)).save('vu.png')
A.crop((2000,120,2095,215)).save('led.png')
t=Image.new('RGB',(240,432))
for i in range(4):
    for j in range(2):
        s=src.convert('RGB'); s=ImageOps.mirror(s) if i%2 else s; s=ImageOps.flip(s) if j%2 else s
        t.paste(s,(i*60,j*216))
t.save('tex.png')
CSS='''*{box-sizing:border-box;margin:0}@font-face{font-family:D;src:url("file:///System/Library/Fonts/Supplemental/DIN Condensed Bold.ttf")}
@font-face{font-family:S;src:url("file:///Users/marcoustarroz/UnityProjects/ARG2026/Assets/ARG2026/UI/Fonts/DSEG7Classic-Bold.ttf")}
body{width:1920px;height:1080px;overflow:hidden;background:#0c0e0f;font-family:D;color:#ead9b0;position:relative;letter-spacing:1px}
.bg{position:absolute;inset:0;background:url(fondo.png) center/cover}.dim{filter:brightness(.38) saturate(.7)}
.amp{position:absolute;background:url(amp_sin_reverb.png) 0 0/100% 100%;aspect-ratio:2172/292}
.btn{position:absolute;left:58%;top:27%;width:7.8%;height:46%;border-radius:8% / 12%;background:linear-gradient(#b8321f,#7d1a10);border:.012em solid #1a0705;box-shadow:0 .1em .12em #000c,inset 0 .05em .04em #ff9b7a88,inset 0 -.07em .06em #3008;display:flex;align-items:center;justify-content:center;font-size:var(--f);line-height:1;padding-top:.12em;color:#fff0cf}
.btn.on{background:linear-gradient(#ff6a3c,#c5301a);box-shadow:0 0 .5em #ff5a2aaa,inset 0 .08em .1em #5008}
.mix{position:absolute;left:50%;transform:translateX(-50%);top:140px;height:870px;border:38px solid;border-image:url(amp.png) 38 fill stretch;display:flex}
.mix .in{position:absolute;inset:0;border-radius:14px;overflow:hidden;background:url(tex.png);display:flex}
.ch{width:200px;border-right:2px solid #000;box-shadow:inset 2px 0 #ffffff12;position:relative;display:flex;flex-direction:column;align-items:center;padding-top:20px}
.tape{background:#e9dcb8;color:#231d14;font-size:33px;line-height:1;padding:12px 0 4px;width:172px;text-align:center;transform:rotate(-.8deg);box-shadow:0 2px 4px #000a}
.ch:nth-child(even) .tape{transform:rotate(.7deg)}
.kn{display:flex;gap:26px;margin:20px 0 14px}.kn img{width:52px;opacity:.85}
.ms{display:flex;gap:10px}.ms b{width:56px;height:36px;border-radius:5px;background:linear-gradient(#3a3d3e,#1d1f20);border:1px solid #000;font-size:22px;line-height:40px;text-align:center;color:#cbbd97}
.ms b.y{background:linear-gradient(#ffd45a,#d08a12);color:#2a1800;box-shadow:0 0 14px #ffb93088}
.f{position:relative;width:180px;flex:1;margin:18px 0 22px}
.slot{position:absolute;left:84px;top:14px;bottom:14px;width:12px;border-radius:6px;background:#020303;box-shadow:inset 0 2px 5px #000,0 0 0 2px #2b2e2f}
.goal{position:absolute;left:36px;right:36px;top:4px;height:78px;border:3px solid #57c96a88;border-radius:8px}
.tk{position:absolute;left:44px;width:26px;height:2px;background:#ead9b077}.tk.r{left:110px}
.led{position:absolute;left:158px;width:12px;height:13px;border-radius:2px;background:#1a2a1c}
.cap{position:absolute;left:52px;width:76px;height:66px;border-radius:6px;background:linear-gradient(#7d8082 0,#e6e6e1 12%,#a5a8a8 44%,#121212 47%,#121212 53%,#d8d8d2 56%,#8f9292 88%,#4b4d4e);box-shadow:0 12px 14px #000c,0 0 0 1px #000}
.cap.red{background:linear-gradient(#7a2015 0,#e2573f 12%,#ae3322 44%,#1a0503 47%,#1a0503 53%,#d24a34 56%,#8c2418 88%,#4a100a)}
.gh{opacity:.25}.mano{transform:rotate(-90deg);position:absolute;width:62px;filter:drop-shadow(0 3px 4px #000)}
.mst{width:290px;padding:24px 20px;display:flex;flex-direction:column;align-items:center;gap:20px}.mst img.v{width:250px}
.scr{width:250px;background:#071208;border:3px solid #000;box-shadow:inset 0 0 20px #000,0 0 0 2px #3a3d3e;color:#6dfb7c;padding:18px 16px 10px;font-size:32px;line-height:1.12;min-height:190px;text-shadow:0 0 9px #3bd84c99}
.scr small{font-size:23px;color:#4bb858;display:block;margin-top:10px}
.pl{font-size:42px;color:#ead9b0;margin-top:auto}
'''
def ch(n,v,cap='',goal=True,ms='',ghost=False,hand=False,val=None,marks=None):
    H=562; top=lambda x:8+(1-x)*(H-82)
    s=f'<div class=ch><div class=tape>{n}</div><div class=kn><img src=perilla.png><img src=perilla.png style="transform:rotate(-50deg)"></div><div class=ms>{ms or "<b>M</b><b>S</b>"}</div><div class=f>'
    if goal: s+='<div class=goal></div>'
    for i in range(11):
        y=top(i/10)+32; s+=f'<div class=tk style="top:{y}px"></div><div class="tk r" style="top:{y}px"></div>'
    s+='<div class=slot></div>'
    for i in range(20):
        on=(i+.5)/20<v; c='#ff4b32' if i>17 else '#ffc83d' if i>13 else '#4fe066'
        s+=f'<div class=led style="top:{top(i/20)+22}px;'+(f'background:{c};box-shadow:0 0 8px {c}' if on else '')+'"></div>'
    if marks:
        for x,t in marks: s+=f'<div style="position:absolute;left:0;top:{top(x)+20}px;font-size:26px">{t}</div>'
    if ghost: s+=f'<div class="cap gh" style="top:{top(0)}px"></div>'
    s+=f'<div class="cap {cap}" style="top:{top(v)}px"></div>'
    if hand: s+=f'<img class=mano src=mano.png style="left:92px;top:{top(v)+26}px">'
    if val: s+=f'<div style="position:absolute;left:0;top:{top(v)+20}px;font-size:28px;color:#ffd45a">{val}</div>'
    return s+'</div></div>'
def mixer(chs,scr,title):
    return f'<div class=mix style="width:{len(chs)*200+290+76}px"><div class=in>{"".join(chs)}<div class=mst><img class=v src=vu.png><div class=scr>{scr}</div><div class=pl>{title}</div></div></div></div>'
def amp(w,l,t,on=False): return f'<div class=amp style="width:{w}px;left:{l}px;top:{t}px"><div class="btn {"on" if on else ""}" style="--f:{w*.0235}px">MENÚ</div></div>'
HUD=lambda on:amp(640,640,4,on)
bg='<div class="bg dim"></div>'
M=[('CONTINUAR',''),('OPCIONES',''),('GUARDAR',''),('CARGAR',''),('SALIR','red')]
main=lambda sel=None,v=0:[ch(n,v if i==sel else 0,c,ghost=i==sel,hand=i==sel) for i,(n,c) in enumerate(M)]
P={
'1_amplificador':'<div class=bg></div>'+HUD(False)+'<div style="position:absolute;left:0;right:0;bottom:0;height:400px;background:#0c0e0fee"></div><div style="position:absolute;left:110px;top:706px;font-size:34px">EL MISMO AMPLIFICADOR, DE CERCA</div>'+amp(1700,110,770),
'2_menu_en_reposo':bg+HUD(True)+mixer(main(),'PAUSA<small>Deslizá un fader hasta arriba para elegir</small>','ARG'),
'3_deslizando_opciones':bg+HUD(True)+mixer(main(1,.62),'OPCIONES<small>Seguí subiendo... si soltás acá, el fader vuelve abajo</small>','ARG'),
'4_opciones':bg+HUD(True)+mixer([
 ch('VOCES',.8,goal=False,val='80'),ch('MÚSICA',.35,goal=False,val='35'),ch('EFECTOS',.65,goal=False,val='65'),
 ch('SUBTÍTULOS',1,goal=False,marks=[(1,'SÍ'),(0,'NO')]),ch('IDIOMA',1,goal=False,marks=[(1,'ES'),(0,'EN')]),ch('VOLVER',0)],'MÚSICA 35<small>Se mueve junto con la perilla VOLUME</small>','OPCIONES'),
'5_guardar':bg+HUD(True)+mixer([ch('PARTIDA 1',0),ch('PARTIDA 2',.45,ghost=True,hand=True),ch('PARTIDA 3',0),ch('NUEVA',0),ch('VOLVER',0)],'PARTIDA 2<small>Estación de servicio<br>24/12 &nbsp;18:40<br>Hasta arriba: se pisa</small>','GUARDAR'),
}
for k,b in P.items():
    open(k+'.html','w').write(f'<meta charset=utf8><style>{CSS}</style><body>{b}')
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--hide-scrollbars','--allow-file-access-from-files','--window-size=1920,1080',f'--screenshot={os.path.abspath("../"+k+".png")}','file://'+os.path.abspath(k+'.html')],stderr=subprocess.DEVNULL,timeout=60)

// Prueba I7. Ejecutar con node scripts/i7_03b_v02.js desde la intro.
// Los dibujos cambian por exposición, sin interpolar las caras.
// Conservar el audio, los subtítulos y el instante del corte de v01.
const fs = require('node:fs')
const path = require('node:path')
const {execFileSync} = require('node:child_process')
const dir = path.resolve(__dirname, '..')
process.chdir(dir)
const base = 'arte/I7/v01/03B-I7-Jim-v01.png'
const sheet = 'arte/I7/v02/03B-I7-Jim-expresiones-v02.png'
const mic = 'arte/I7/v01/03B-I7-Microfono-v01.png'
const pub = 'revisiones/02B-Pub-y-telon-v07.mp4'
const out = 'revisiones/03B-I7-v02'
fs.mkdirSync(out,{recursive:true})
const ff = args => execFileSync('ffmpeg',['-v','error','-y', ...args], {maxBuffer: 16*1024*1024})
const raw = (f,filter) => ff(['-i',f,'-vf',filter,'-map_metadata','-1','-pix_fmt','rgb24','-f','rawvideo','-'])
const w=1672, h=940
const original=raw(base, 'crop=1672:940:0:0')
const cels=Array.from({length:6},(_,i)=>raw(sheet, 'crop=512:512:'+512*(i%3)+':'+512*Math.floor(i/3)+',scale=360:360:flags=lanczos'))
// Cel 0 cierre firme, 1 reposo, 2 S, 3 U, 4 A y 5 dientes. -1 conserva el original.
const mouth=[1,1,1,1,1,1,-1,-1,-1,2,5,5,2,3,3,3,2,2,-1,4,4,-1,0,0,5]
const eyes=[-1,1,0,0,1,-1]
const clamp=(a,l,h)=>Math.min(h,Math.max(l,a))
function ellipse(x,y,cx,cy,rx,ry,angle) {
  const ca=Math.cos(angle), sa=Math.sin(angle)
  const u=(x-cx)*ca+(y-cy)*sa, v=(y-cy)*ca-(x-cx)*sa
  const q=clamp((1-Math.hypot(u/rx,v/ry))*3.4,0,1)
  return q*q*(3-2*q)
}
function compose(img,index,area) {
  if(index<0)return
  const cel=cels[index]
  // Igualar la iluminación en el contorno de la pincelada a la de Jim v01.
  const edge=[0,0,0]
  let n=0
  for(let y=0;y<360;y++)for(let x=0;x<360;x++){
    const a=area(x,y)
    if(a<=0.02||a>=0.32)continue
    const i=((y+58)*w+x+408)*3, j=(y*360+x)*3
    for(let c=0;c<3;c++)edge[c]+=original[i+c]-cel[j+c]
    n++
  }
  for(let y=0;y<360;y++)for(let x=0;x<360;x++){
    const a=area(x,y)
    if(a===0)continue
    const i=((y+58)*w+x+408)*3, j=(y*360+x)*3
    for(let c=0;c<3;c++)img[i+c]=clamp(Math.round((1-a)*original[i+c]+a*(cel[j+c]+edge[c]/n)),0,255)
  }
}
const lips=(x,y)=>ellipse(x,y,259,264,62,47,-.32)
const blink=(x,y)=>Math.max(ellipse(x,y,166,158,49,27,-.35),ellipse(x,y,265,128,39,25,-.4))
const cache=new Map()
const temp=fs.mkdtempSync(path.join(require('node:os').tmpdir(),'Jim-cels-'))
const take=path.join(temp,'Jim.rgb')
const fd=fs.openSync(take,'w')
try{
  for(let i=0;i<25;i++){
    const key=mouth[i]+','+(eyes[i]??-1)
    if(!cache.has(key)){
      const img=Buffer.from(original)
      compose(img,mouth[i],lips)
      compose(img,eyes[i]??-1,blink)
      cache.set(key,img)
    }
    fs.writeSync(fd,cache.get(key))
  }
}finally{fs.closeSync(fd)}
const video=['-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p','-r','24','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-c:s','copy','-movflags','+faststart']
const scale='scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p,settb=1/24,setpts=N'
try{
  for(const context of [false,true]){
    const dst=context?'revisiones/03B-Pub-telon-y-Jim-v02.mp4':'revisiones/03B-I7-Jim-y-microfono-v02.mp4'
    const old=dst.replace('v02.mp4','v01.mp4')
    const graph='[0:v]'+scale+'[j];[1:v]crop=1536:864:116:44,loop=loop=70:size=1:start=0,'+scale+'[m];'+
      (context?'[3:v]setsar=1,settb=1/24,setpts=N[p];[p][j][m]concat=n=3':'[j][m]concat=n=2')+':a=0:v=1[v]'
    ff(['-f','rawvideo','-pixel_format','rgb24','-video_size',w+'x'+h,'-framerate','24','-i',take,
        '-framerate','24','-i',mic,'-i',old,...(context?['-i',pub]:[]),
        '-filter_complex',graph,'-map','[v]','-map','2:a:0','-map','2:s:0',...video,dst])
  }
}finally{fs.rmSync(temp,{recursive:true,force:true})}


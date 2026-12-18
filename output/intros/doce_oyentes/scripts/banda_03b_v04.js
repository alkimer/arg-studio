// Animación por sustitución de dibujos. Desde la carpeta de la intro ejecutar
// node scripts/banda_03b_v04.js && sh scripts/i7_03b_v04.sh
const fs=require("node:fs"), path=require("node:path"), {execFileSync}=require("node:child_process")
process.chdir(path.resolve(__dirname,".."))
const out="revisiones/03B-I7-v04"
fs.mkdirSync(out,{recursive:true})
function read(file,vf) {
 return execFileSync("ffmpeg",["-v","error","-i",file,"-vf",vf,"-map_metadata","-1","-f","rawvideo","-pix_fmt","rgb24","-"],{maxBuffer:9000000})
}
const W=1672,H=940,bg=read("arte/I7/v03/03B-I7-Banda-tras-el-telon-v03.png","crop=1672:940:0:0")
function sheet(file,cols,sw,sh,w,h,x,y){
 let cells=[]
 for(let i=0;i<cols*2;i++){
  const data=read(file,"format=rgb24,crop="+[sw,sh,sw*(i%cols),sh*Math.floor(i/cols)].join(":")+",scale="+w+":"+h+":flags=lanczos")
  if(data.length!==w*h*3)throw Error(file)
  cells.push(data)
 }
 return {cells,x,y,w,h}
}
const jim=sheet("arte/I7/v04/03B-I7-Jim-perfil-v04.png",3,512,512,228,228,194,137)
const cristian=sheet("arte/I7/v04/03B-I7-Cristian-panico-v04.png",2,665,591,414,368,844,16)
const frames=sheet("arte/I7/v04/03B-I7-Frames-espera-v04.png",2,595,661,274,304,1320,18)
const ease=z=>z<=0?0:z>=1?1:z*z*(3-2*z)
function box(x,y,l,r,t,b,f){return ease(Math.min(x-l,r-x,y-t,b-y)/f)}
function paint(buf,s,i,mask) {
 const cell=s.cells[i]
 for(let v=0;v<s.h;v++)for(let u=0;u<s.w;u++){
  const a=mask(u,v)
  if(a<=0)continue
  const p=((s.y+v)*W+u+s.x)*3,q=(v*s.w+u)*3
  for(let k=0;k<3;k++)buf[p+k]=Math.round(buf[p+k]+a*(cell[q+k]-buf[p+k]))
 }
}
// A, tsu, na, mi, war, ning. Audio a 48 kHz, 2.000 muestras por cuadro.
const cues=[[0,0],[6,2],[7,4],[9,2],[12,3],[16,2],[18,4],[21,2],[22,0],[24,5],[26,3],[29,4],[32,2],[33,5],[36,2],[39,0]]
const cue=(list,n)=>list.filter(a=>a[0]<=n).at(-1)[1]
const tmp=fs.mkdtempSync(path.join(require('node:os').tmpdir(),'I7-pub-'))
const raw=path.join(tmp,"banda.rgb")
try {
 const fd=fs.openSync(raw,"w")
 for(let t=0;t<47;t++){
  const im=Buffer.from(bg)
  const mouth=cue(cues,t)
  // El parpadeo de Jim precede a la pregunta. La ceja queda levantada.
  const brow=cue([[0,0],[3,1],[5,2]],t)
  paint(im,jim,mouth,(x,y)=>box(x,y,16,202,82,223,15)*ease((y-92)/20))
  paint(im,jim,brow,(x,y)=>box(x,y,110,207,0,102,12))
  // Cristian conserva el agarre, retrocede y busca a Jim. Al final baja la mirada.
  const c=cue([[0,0],[4,1],[7,2],[35,3]],t)
  paint(im,cristian,c,(x,y)=>box(x,y,47,390,18,360,35))
  // El guitarrista espera un instante antes de reaccionar.
  const f=cue([[0,0],[17,1],[21,2],[27,3],[40,2]],t)
  paint(im,frames,f,(x,y)=>box(x,y,12,246,3,283,21))
  // Motes iluminados entre los pliegues. La dirección del haz coincide con la rendija.
  for(let k=0;k<34;k++){
   const cy=324+(k*93.47)%452-t*(.19+.031*(k%7))
   const cx=939-.06*(cy-324)+28*Math.sin(k*3.711+t*.024)
   const a=.5+.5*Math.cos(k*1.196+t*.063)
   for(let y=Math.floor(cy)-2;y<=cy+2;y++)for(let x=Math.floor(cx)-2;x<=cx+2;x++){
    const p=3*(y*W+x),e=a*Math.exp(-((cx-x)**2+(cy-y)**2)/1.2)
    for(let z=0;z<3;z++) im[p+z]=Math.min(255,Math.round(im[p+z]+e*[82,58,29][z]))
   }
  }
  fs.writeSync(fd,im)
 }
 fs.closeSync(fd)
 execFileSync("ffmpeg",["-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",W+"x"+H,"-r","24","-i",raw,"-vf","scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1","-c:v","libx264","-crf","10","-preset","fast","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",out+"/Banda-47f.mp4"])
}finally{fs.rmSync(tmp,{force:true,recursive:true})}


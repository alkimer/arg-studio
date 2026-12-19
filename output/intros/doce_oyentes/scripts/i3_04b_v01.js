// Ejecutar con node desde la carpeta de la intro. Máscaras de corrección de color en coordenadas 320 x 180.
const {execFileSync:run}=require('node:child_process'),fs=require('node:fs'),os=require('node:os')
const out='revisiones/04B-I3-v01',file=out+'/04B-I3-B6-I4-v01.mp4'
fs.mkdirSync(out,{recursive:true})
const masks=[
[135,49,158,45,176,55,178,83,149,88,132,81],
[135,49,158,45,176,55,178,83,149,88,132,81],
[135,49,158,45,176,55,178,83,149,88,132,81],
[137,46,157,43,176,53,178,80,149,87,134,81],
[138,42,159,39,176,49,178,79,149,85,135,78],
[141,36,159,34,177,46,179,74,150,83,137,75],
[141,31,160,26,178,40,180,73,150,81,137,73],
[141,24,162,19,179,34,181,72,151,79,137,72],
[140,21,161,14,176,24,180,66,149,76,136,65],
[140,23,154,12,178,19,179,51,152,72,136,58],
[143,29,164,14,189,28,180,55,152,79,136,57],
[145,25,180,17,211,33,206,54,161,79,145,54],
[155,28,196,18,228,36,221,62,173,80,151,58],
[169,32,205,22,235,46,223,68,174,78,162,55],
[183,40,221,31,240,49,227,79,193,88,181,69]]
const raw=Buffer.alloc(320*180*masks.length)
masks.forEach((a,n)=>{for(let y=0;y<180;y++){
 let cross=[];for(let i=0;i<a.length;i+=2){const j=(i+2)%a.length
 if((a[i+1]>y)!=(a[j+1]>y))cross.push(a[i]+(y-a[i+1])*(a[j]-a[i])/(a[j+1]-a[i+1]))}
 cross.sort((x,y)=>x-y);for(let k=0;k<cross.length;k+=2)raw.fill(255,(180*n+y)*320+Math.round(cross[k]),(180*n+y)*320+Math.round(cross[k+1]))
}})
const srt=out+'/ES.srt'
let cues=fs.readFileSync('revisiones/04B-B6-v01/ES.srt','utf8').trim().split(/\n\n/).map((x,i)=>x.replace(/^\d+/,i+3).replace(/00:00:(\d+)/g,(_,s)=>'00:00:'+String(+s+4).padStart(2,'0')))
fs.writeFileSync(srt,'1\n00:00:00,490 --> 00:00:02,790\n¿Era necesaria la bolsa?\n\n2\n00:00:02,870 --> 00:00:03,940\nEs el reglamento.\n\n'+cues.join('\n\n')+'\n')
const graph=`
[0:v]trim=start_frame=55:end_frame=70,setpts=PTS-STARTPTS,format=gbrp,split[base][color];
[color]colorchannelmixer=rr=0.18:rg=0.12:gg=0.35:bb=0.35:bg=0.24,format=gbrp[dark];
[1:v]gblur=sigma=2,scale=1920:1080,format=gbrp[m];
[base][dark][m]maskedmerge,crop=1440:810:300:0,scale=1920:1080,format=yuv420p,setsar=1,fade=in:0:3[k];
[2:v]trim=end_frame=50,scale=2048:1152,crop=1920:1080:64:38,format=yuv420p,setsar=1[q];
[3:v]trim=end_frame=31,scale=2048:1152,crop=1920:1080:64:38,format=yuv420p,setsar=1[r];
[4:v]setsar=1[next];
[k][q][r][next]concat=n=4:v=1:a=0[v];
[5:a]atrim=end_sample=192000,asetpts=PTS-STARTPTS[a];[a][4:a]concat=n=2:v=0:a=1[aud]`
run('ffmpeg',['-v','error','-n','-i',os.homedir()+'/Documents/BlenderProjects/intro_media/intro-7.6.mp4','-f','rawvideo','-pix_fmt','gray','-s','320x180','-framerate','24','-i','pipe:0',...['2-Cristian-reconoce','1-Cristian-escucha'].flatMap(s=>['-framerate','24','-loop','1','-i','arte/I4/v01/04B-I4-'+s+'-v01.png']),'-i','revisiones/04B-B6-v01/04B-B6-I4-Bar-27-v01.mp4','-ss','6','-i','revisiones/02A-Bar-A-v06.mp4','-i',srt,'-filter_complex',graph,'-map','[v]','-map','[aud]','-map','6:s','-t','16','-c:v','libx264','-crf','15','-preset','veryfast','-c:a','aac','-b:a','256k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',file],{input:raw})

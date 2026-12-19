"""B4 + traslado. Desde la intro ejecutar con Python de Anaconda."""
from pathlib import Path
import os,subprocess as sp,numpy as np,tempfile,re
os.chdir(Path(__file__).resolve().parents[1])
m=Path.home()/'Documents/BlenderProjects/intro_media'
out=Path('revisiones/04B-B4-v01')
out.mkdir(exist_ok=True)
base=Path('revisiones/04B-B5-v01/04B-B5-Traslado-Bar-27-v01.mp4')
def ff(*args):
 return sp.check_output(['ffmpeg','-v','error','-n',*map(str,args)])
def read(f,start,length):
 return np.frombuffer(ff('-ss',start,'-i',f,'-t',length,'-vn','-ar',48000,'-ac',2,'-f','f32le','-'),'<f4').reshape(-1,2).copy()
S=48000
mix=np.zeros((25*S,2),np.float32)
mix[3*S:]=read(base,0,22)[:22*S]
def cue(file,start,end,offset,db,fadein,fadeout):
 i,j=round(start*S),round(end*S)
 a=read(m/file,offset,end-start)[:j-i]
 assert len(a)==j-i,file
 a*=min(10**(db/20)/np.sqrt(np.mean(a*a)),.79/np.max(abs(a)))
 for v,d in [(a,fadein),(a[::-1],fadeout)]:
  n=round(d*S);v[:n]*=np.linspace(0,1,n)[:,None]
 mix[i:j]+=a
cue('v2_apertura/kelin_p3.wav',0,2.5,18,-19,.025,.004)
cue('intro-3.mp4',0,1.22,1.23,-25,.01,.12)
cue('v2_apertura/riser_2.mp3',.22,2.5,5.6,-26,.35,.01)
cue('SFX_piano_roto_C.mp3',2.5,3.12,0,-10,.001,.3)
cue('v2_apertura/sub_drop_2.mp3',2.5,3.1,0,-21,.002,.27)
cue('SFX_sirena_ambulancia_wail.mp3',1.7,3.32,.68,-28,.42,.38)
cue('VOZ_POLICIA_radio.wav',2.79,3.06,5.125,-26,.01,.04)
print('peak',np.max(abs(mix[:3*S])))
mix[:3*S]/=max(1,np.max(abs(mix[:3*S]))/.91)
srt=out/'ES.srt'
srt.write_text(re.sub(r'00:00:(\d\d),',lambda x:'00:00:%02d,'%(int(x[1])+3),(base.parent/'ES.srt').read_text()))
with tempfile.TemporaryDirectory() as tmp:
 p=Path(tmp)
 mix.tofile(p/'mix.raw')
 graph="""[0:v]split[x][y];
 [x]trim=start_frame=28:end_frame=37,setpts=PTS-STARTPTS,crop=832:468:358:612,scale=1920:1080:flags=lanczos,setsar=1[w];
 [y]trim=start_frame=37:end_frame=56,setpts=PTS-STARTPTS,setsar=1[a];
 [1:v]trim=start_frame=60:end_frame=92,setpts=PTS-STARTPTS,setsar=1[b];
 [w][a][b]concat=n=3:v=1:a=0,tpad=stop_mode=add:stop=12:color=black[v]"""
 ff('-i',m/'intro-3.mp4','-i',m/'intro-4.mp4','-filter_complex',graph,'-map','[v]','-c:v','libx264','-crf',14,'-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale',12288,p/'b4.mp4')
 (p/'list').write_text("file b4.mp4\nduration 3.0\nfile "+str(base.resolve())+"\n")
 ff('-f','concat','-safe',0,'-i',p/'list','-f','f32le','-ar',48000,'-ac',2,'-i',p/'mix.raw','-i',srt,'-map','0:v','-map','1:a','-map','2:s','-c:v','copy','-c:a','aac','-b:a','320k','-c:s','mov_text','-metadata:s:s:0','language=spa','-disposition:s:0','0','-movflags','+faststart',out/'04B-B4-Piano-Traslado-v01.mp4')

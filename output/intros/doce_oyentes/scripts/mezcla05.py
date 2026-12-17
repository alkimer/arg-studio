"""Premix de corte 05. Python con numpy y ffmpeg en PATH."""
from pathlib import Path
import subprocess as sp
import numpy as np

root = Path.home() / 'Documents/BlenderProjects/intro_media'
mix = np.zeros((2640*2000,2), dtype='float32')
gp = 'gameplay/'
fx = 'v2_apertura/'

def cue(name,a,b,db,offset=0,attack=1,release=2):
    out = sp.check_output(['ffmpeg','-v','error','-ss',str(offset/24),'-i',str(root/name),
                           '-t',str((b-a)/24),'-vn','-ar','48000','-ac','2','-f','f32le','-'])
    v = np.frombuffer(out, dtype='<f4').reshape(-1,2).copy()
    level = np.sqrt(np.mean(v*v))
    if not level > .00001:
        raise ValueError(name)
    v *= min(20,10**(db/20)/level)
    for x,t in [(v,attack),(v[::-1],release)]:
        n = min(len(x),int(t*2000))
        x[:n] *= np.linspace(0,1,n)[:,None]
    mix[a*2000:a*2000+len(v)] += v

cue(fx+'amp_hum_1.mp3',0,237,-43)
cue(gp+'VOZ_CHOFER_intercom.wav',4,140,-19)
cue(gp+'VOZ_CRISTIAN_intercom_v2.wav',145,222,-19)
cue(fx+'phone_alarm_1.mp3',234,272,-26,release=9)
cue(fx+'kelin_p3.wav',246,696,-22,42,8)
cue(fx+'impact_3.mp3',384,486,-28,release=16)
cue(fx+'whoosh_1.mp3',507,522,-27)
cue(fx+'riser_2.mp3',580,696,-27,76,16)
cue(fx+'glitch_1.mp3',686,696,-26)
cue('SFX_piano_roto_C.mp3',696,783,-20,release=28)
cue(fx+'sub_drop_2.mp3',696,743,-24,release=12)
cue('SFX_sirena_ambulancia_wail.mp3',710,806,-35,attack=8,release=22)
cue('VOZ_POLICIA_radio.wav',715,845,-19)
cue('MUSICA_celestial.mp3',768,855,-32,120,12,15)
from sys import argv
media=Path(argv[1])
wipi=Path(__file__).resolve().parents[3]/'personajes/npc_wip/voz_pruebas/Wipi-Andre-teasing-B.mp3'
cue('CLIP_3_1080p_20261008174155.mp4',840,994,-19)
cue('CLIP-M1_3C_1080p.mp4',994,1072,-19,24)
cue('CLIP-M2_3D_1080p.mp4',1240,1332,-19,release=1)
cue('del olvido-guasones.mp3',1072,1152,-22,384,3,9)
cue(fx+'impact_3.mp3',1168,1250,-29,release=16)
cue(fx+'crowd_cheer_2.mp3',1170,1250,-29,0,12,8)
cue(fx+'whoosh_1.mp3',1328,1340,-23)
cue(fx+'record_scratch_1.mp3',1380,1414,-24)
cue(media/'jim0.mp3',1440,1533,-19)
cue('fiery_notes_morgue.mp4',1536,1618,-24,136,3,8)
cue(fx+'impact_2.mp3',1592,1676,-24,28,1,20)
cue(gp+'se_levanta_camilla_v2.mp4',1618,1680,-30,14)
cue(gp+'reproductor_mp3_v2.wav',1680,1944,-23,98,3,8)
cue('del olvido-guasones.mp3',1910,1954,-25,0,6,12)
cue(fx+'amp_hum_1.mp3',1980,2256,-43,0,9,10)
cue(wipi,1950,2255,-19,0,1,2)
cue('del olvido-guasones.mp3',2240,2492,-24,82,9,16)
cue(gp+'VOZ_CRISTIAN_rocknroll_t5.wav',2282,2388,-18)
cue(fx+'impact_3.mp3',2400,2490,-24,release=22)
cue(wipi,2496,2608,-19,326,1,1)
cue(fx+'impact_2.mp3',2610,2640,-24,28,1,9)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-',
        '-af','loudnorm=I=-15:TP=-2:LRA=11','-ar','48000','-c:a','pcm_s24le',str(Path(argv[2]))],
       input=mix.tobytes(),check=True)

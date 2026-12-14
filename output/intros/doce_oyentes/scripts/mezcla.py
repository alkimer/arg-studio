"""Premix de corte 01. Python con numpy y ffmpeg en PATH."""
from pathlib import Path
import subprocess as sp
import numpy as np

root = Path.home() / 'Documents/BlenderProjects/intro_media'
mix = np.zeros((2280*2000,2), dtype='float32')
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
cue('intro-7.3_1080p_20261014101426.mp4',840,963,-21,101,6,4)
cue('CLIP-2.1_1080p_20261009102640.mp4',976,1152,-19,64)
cue('CLIP-M1_3C_1080p.mp4',1152,1230,-19,24)
cue(fx+'amp_hum_1.mp3',1226,1330,-37)
cue(fx+'impact_3.mp3',1230,1330,-27,release=26)
cue('CLIP_3_1080p_20261008174155.mp4',1330,1484,-19)
cue('CRISTIAN_04.wav',1485,1520,-19)
cue('CLIP-4_1080p_20261008175346.mp4',1518,1608,-19)
cue('fiery_notes_morgue.mp4',1608,1690,-24,136,3,8)
cue(fx+'impact_2.mp3',1664,1748,-24,28,1,20)
cue(gp+'se_levanta_camilla_v2.mp4',1690,1752,-30,14)
cue(gp+'reproductor_mp3_v2.wav',1752,2016,-23,98,3,8)
cue(gp+'gameplay_4.mp4',2016,2064,-30,53)
cue('del olvido-guasones.mp3',1996,2266,-25,0,16,30)
cue(gp+'VOZ_CRISTIAN_rocknroll_t5.wav',2044,2150,-18)
cue(fx+'impact_3.mp3',2160,2262,-24,release=25)
sp.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','2','-i','-',
        '-af','loudnorm=I=-15:TP=-2:LRA=11','-ar','48000','-c:a','pcm_s24le','/tmp/doce.wav'],
       input=mix.tobytes(),check=True)

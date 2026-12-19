"""Pruebas de música de I5. Ejecutar con /opt/anaconda3/bin/python3 -B."""
import hashlib
import json
import os
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory

import numpy as np
from scipy.io.wavfile import write

ROOT = Path(__file__).resolve().parents[1]
REV = ROOT / 'revisiones'
BASE = REV / '04A-Hendrix-v01' / '04A-Oferta-Hendrix-v01.mp4'
I5 = REV / '03B-I5-Ensayo-v01B.mp4'
JANIS = REV / '04A-Janis-v01' / 'Janis-B8-v01.wav'
SONG = Path.home() / "UnityProjects/ARG2026/Assets/StreamingAssets/Musica/[MGO]/I don't look back.mp3"
OUT = REV / '04A-Musica-v01'
S = 48000


def decode(path, channels=2, *trim):
    data = sp.check_output(['ffmpeg', '-v', 'error', '-i', path, *trim, '-vn',
                            '-ar', str(S), '-ac', str(channels), '-f', 'f32le', '-'])
    return np.frombuffer(data, '<f4').reshape(-1, channels).copy()


def export(tmp, name, src, mix, start=0, captions=None):
    wav = tmp / 'audio.wav'
    assert abs(mix).max() < 1 and len(mix) % S == 0
    write(wav, S, mix)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-i', src, '-i', wav]
    if captions:
        cmd += ['-i', captions]
    cmd += ['-map', '0:v:0', '-map', '1:a:0']
    if captions:
        cmd += ['-map', '2:s', '-c:s', 'mov_text', '-metadata:s:s:0', 'language=spa', '-disposition:s:0', '0']
    cmd += ['-t', str(len(mix)//S), '-frames:v', str(len(mix)//S*24), '-c:v', 'copy',
            '-c:a', 'aac', '-b:a', '320k', '-movflags', '+faststart', tmp/name]
    sp.run(cmd, check=True)
    os.replace(tmp/name, OUT/name)


def main():
    OUT.mkdir(exist_ok=True)
    sha = hashlib.sha256(SONG.read_bytes()).hexdigest()
    assert sha == '6c5e94787cf4e0ea82a300a33e3c261c2cd1777a9218626b1f36d2e73e1cd1a7'
    data = dict(mp3=str(SONG), sha256=sha, video=I5.name, voz_B8=JANIS.name, frecuencia=S,
                duracion_s=4, fundidos_ms=[2, 7], cortes={})
    mix = decode(BASE)[:31*S]
    mix[18*S:20*S] += decode(JANIS, 1)
    sub = OUT/'ES-13s.srt'
    sub.write_text('1\n00:00:04,000 --> 00:00:05,958\nGraben un tema. En vivo. Con público.\n')
    with TemporaryDirectory(dir=OUT) as folder:
        tmp = Path(folder)
        for label, sec, gain in [('A', 0.100, -8.3), ('B', 60.690, -8.4)]:
            music = decode(SONG, 2, '-ss', str(sec), '-t', '4')
            assert music.shape == (4*S, 2)
            music *= 10**(gain/20)
            music[:96] *= np.linspace(0, 1, 96)[:, None]
            music[-336:] *= np.linspace(1, 0, 336)[:, None]
            mix[14*S:18*S] = music
            data['cortes'][label] = dict(desde_s=sec, hasta_s=sec+4, ganancia_dB=gain)
            write(OUT/f'I5-Musica-{label}.wav', S, np.rint(music*8388607).astype('<i4')*256)
            export(tmp, f'04A-Ensayo-{label}.mp4', I5, music)
            export(tmp, f'04A-Ensayo-y-telon-{label}.mp4', BASE, mix[14*S:27*S], 14, sub)
            export(tmp, f'04A-Oferta-{label}.mp4', BASE, mix, 0, BASE.parent/'ES-31s.srt')
    (OUT/'origen.json').write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n')


if __name__ == '__main__':
    main()

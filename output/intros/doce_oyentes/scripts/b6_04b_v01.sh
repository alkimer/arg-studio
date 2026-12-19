#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
d=revisiones/04B-B6-v01
mkdir -p "$d"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
swift -module-cache-path "${TMPDIR:-/tmp}/b6cache" scripts/b6_neon_v01.swift "$tmp/neon.png"
cat > "$d/ES.srt" <<'SRT'
1
00:00:00,000 --> 00:00:01,350
¿Qué es este lugar?

2
00:00:01,450 --> 00:00:03,440
Bienvenido al Bar 27.

3
00:00:03,450 --> 00:00:06,250
Acá vivimos los rockeros que murieron a los 27.

4
00:00:06,500 --> 00:00:08,360
Te devolvemos la vida.

5
00:00:08,620 --> 00:00:11,320
Vos devolvele la música al mundo.
SRT
ffmpeg -v error -n -i "$HOME/Documents/BlenderProjects/intro_media/CLIP_2_bar_20261008165325.mp4" -i "$tmp/neon.png" -i revisiones/04B-I4-Contraplano-v01/04B-I4-Contraplano-Morrison-v01.mp4 -ss 10 -i revisiones/02A-Bar-A-v06.mp4 -i revisiones/04A-Sincronia-v02/04A-Oferta-v02.mp4 -i "$d/ES.srt" -filter_complex "
[0:v]trim=start_frame=64:end_frame=65,setpts=PTS-STARTPTS[a];[a][1:v]overlay,format=yuv444p,scale=5760:3240:flags=lanczos,zoompan=z='2.03-0.66*(1-cos(PI*on/143))/2':x='3*(30+942*(1+cos(PI*min(on/109,1)))/2)':y='3*(72+462*(1+cos(PI*max(0,(on-22)/121)))/2)':d=144:s=1920x1080:fps=24,format=yuv420p,setsar=1[b];[2:v]setsar=1[c];[b][c]concat=n=2:v=1:a=0[v];
[3:a]atrim=end=1.38,asetpts=PTS-STARTPTS[q];[4:a]atrim=start=0.35:end=11,asetpts=PTS-STARTPTS[j];[q][j]acrossfade=d=0.03[aud]" -map '[v]' -map '[aud]' -map 5:s -c:v libx264 -preset veryfast -crf 15 -c:a aac -b:a 256k -c:s mov_text -metadata:s:s:0 language=spa -disposition:s:0 0 -movflags +faststart "$d/04B-B6-I4-Bar-27-v01.mp4"

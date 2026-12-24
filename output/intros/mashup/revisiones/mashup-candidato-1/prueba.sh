#!/bin/sh
set -eu
cd "$(dirname "$0")"
ffmpeg -v error -n -ss 118 -i MASHUP-CANDIDATO-1.mp4 -i ../cierre-publico-telon-v02/Cierre-Mashup-Wipi-v02.mp4 -filter_complex "
[0:v]split=3[a][b][c];
[a]trim=end_frame=168,setpts=PTS-STARTPTS,setsar=1[v0];
[1:v]trim=end_frame=72,setpts=PTS-STARTPTS,scale=1920:1080,setsar=1[v1];
[b]trim=start_frame=310:end_frame=351,setpts=PTS-STARTPTS,setsar=1[v2];
[c]trim=start_frame=351:end_frame=670,setpts=PTS-STARTPTS,split[d][e];
[d]trim=end_frame=55,crop=768:432:768:222,scale=1920:1080:flags=lanczos,setsar=1[v3];
[e]trim=start_frame=55,setpts=PTS-STARTPTS,setsar=1[v4];
[v0][v1][v2][v3][v4]concat=n=5:v=1:a=0[v];
[0:a]atrim=end=7,asetpts=PTS-STARTPTS[a0];
[1:a]atrim=end=7,asetpts=PTS-STARTPTS,afade=t=in:d=0.015[a1];
[0:a]atrim=start_sample=812000:end_sample=1340000,asetpts=PTS-STARTPTS[a2];
[a0][a1][a2]concat=n=3:v=0:a=1,alimiter=limit=0.89:level=false:latency=true[s]" -map '[v]' -map '[s]' -c:v libx264 -crf 16 -preset veryfast -pix_fmt yuv420p -r 24 -c:a aac -b:a 256k -metadata title='Prueba de cierre · El telón' -movflags +faststart Prueba-telon.mp4

#!/bin/sh
# Dos montajes locales de la misma toma. No invoca el generador.
set -eu
cd "$(dirname "$0")/../revisiones"
SRC=02B-I6-v01/I6-original-v01.mp4
AUDIO=02A-Ensayo-y-telon-v02.mp4
ffmpeg -n -v error -i "$SRC" -i "$AUDIO" -filter_complex '[0:v]trim=end_frame=72,setpts=PTS-STARTPTS[v];[1:a]atrim=start_sample=192000:end_sample=336000,asetpts=PTS-STARTPTS[a]' -map '[v]' -map '[a]' -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -c:a aac -b:a 256k -movflags +faststart 02B-I6-Telon-v01.mp4
ffmpeg -n -v error -i "$AUDIO" -i "$SRC" -filter_complex '[0:v]trim=end_frame=96,setpts=PTS-STARTPTS,setsar=1[a];[1:v]trim=end_frame=72,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]' -map '[v]' -map 0:a:0 -r 24 -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -c:a copy -movflags +faststart 02B-Ensayo-y-telon-v01.mp4

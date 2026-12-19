#!/bin/bash
set -eu -o pipefail
cd "$(dirname "$0")/.."
d=revisiones/04B-B5-v01
mkdir -p "$d"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
swift -module-cache-path "${TMPDIR:-/tmp}/b9cache19" scripts/b5_04b_v01.swift | ffmpeg -v error -f rawvideo -pix_fmt rgba -s 1920x1080 -r 24 -i - -i "$HOME/Documents/BlenderProjects/intro_media/intro-5-cielo.mp4" -filter_complex "[0:v]format=yuv420p,noise=alls=4:allf=u,setsar=1[desk];[1:v]trim=start_frame=35:end_frame=88,setpts=(PTS-STARTPTS)/3,fps=24,trim=end_frame=17,setsar=1,fade=t=out:s=11:n=5:color=white,format=yuva420p,fade=t=out:s=12:n=4:alpha=1[gate];[desk][gate]overlay=eof_action=pass:repeatlast=0[v]" -map '[v]' -frames:v 144 -c:v libx264 -preset veryfast -crf 15 -pix_fmt yuv420p -video_track_timescale 12288 "$tmp/start.mp4"
src=revisiones/04B-I3-v02/04B-I3-B6-I4-v02.mp4
ffmpeg -v error -i "$src" -map 0:v -c copy "$tmp/end.mp4"
printf 'file start.mp4\nduration 6.0\nfile end.mp4\n' > "$tmp/list"
cat > "$d/ES.srt" <<'SRT'
1
00:00:00,000 --> 00:00:01,500
Muerte por piano.

2
00:00:01,610 --> 00:00:02,960
Departamento de Música.

3
00:00:03,000 --> 00:00:04,390
¿Y cómo llego?

4
00:00:04,460 --> 00:00:06,000
El traslado está incluido.

SRT
awk -v RS='' -v ORS='\n\n' '{split($0,a,"\n");split(a[2],b," --> ");printf "%d\n00:00:%02d%s --> 00:00:%02d%s\n%s\n\n",NR+4,substr(b[1],7,2)+6,substr(b[1],9),substr(b[2],7,2)+6,substr(b[2],9),a[3]}' revisiones/04B-I3-v01/ES.srt >> "$d/ES.srt"
ffmpeg -n -v error -f concat -safe 0 -i "$tmp/list" -i revisiones/02A-Bar-A-v06.mp4 -i "$src" -i "$d/ES.srt" -filter_complex '[1:a]atrim=end_sample=288000,pan=stereo|c0=c0|c1=c0[a];[a][2:a]concat=n=2:v=0:a=1[all]' -map 0:v -map '[all]' -map 3:s -c:v copy -c:a aac -b:a 320k -c:s mov_text -metadata:s:s:0 language=spa -disposition:s:0 0 -movflags +faststart "$d/04B-B5-Traslado-Bar-27-v01.mp4"

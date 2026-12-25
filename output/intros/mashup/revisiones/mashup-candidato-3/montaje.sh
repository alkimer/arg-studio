#!/bin/bash
set -eu
cd "$(dirname "$0")"
src="../mashup-candidato-2/MASHUP-CANDIDATO-2.mp4"
clip="../../arte/panico-telon-alk-v01/panico-telon-publico-v03.mp4"
out="MASHUP-CANDIDATO-3.mp4"
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
ffmpeg -v error -i "$src" -map 0:v -c copy -f segment -segment_frames 3064,3160 -reset_timestamps 1 -segment_format_options video_track_timescale=24000 "$t/%d.mp4"
ffmpeg -v error -i "$clip" -an -vf "scale=5760:3240:flags=lanczos,zoompan=z='1+0.33333*(0.5-0.5*cos(PI*on/95))':x='(iw-iw/zoom)*0.946':y='(ih-ih/zoom)*0.548':d=1:s=1920x1080:fps=24,setsar=1,unsharp=5:5:0.48:3:3:0,format=yuv420p" -frames:v 96 -c:v libx264 -crf 13 -preset fast -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -video_track_timescale 24000 "$t/b.mp4"
printf 'file 0.mp4\nduration 127.666667\nfile b.mp4\nduration 4.0\nfile 2.mp4\n' > "$t/list"
ffmpeg -v error -n -f concat -safe 0 -i "$t/list" -i "$src" -map 0:v -map 1:a -c copy -metadata title="MASHUP - CANDIDATO 3" -movflags +faststart "$out"
ffmpeg -v error -n -ss 121.583333 -i "$out" -c copy -metadata title="Cierre · Telón continuo" -movflags +faststart Cierre-telon-continuo.mp4

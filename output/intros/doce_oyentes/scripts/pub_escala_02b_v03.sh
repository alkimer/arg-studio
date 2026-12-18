#!/bin/sh
# Conservar los planos de ensayo y telón y ambas mezclas de la v02.
set -eu
cd "$(dirname "$0")/../revisiones"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# El parche solo cubre los pliegues centrales. Gradiente suave a ambos lados.
ffmpeg -v error -framerate 24 -i 02B-Pub-v02/Pub-escenario-v02.png -framerate 24 -i 02B-Pub-v03/Pub-escenario-v03.png \
 -filter_complex "[0:v][1:v]blend=all_expr='A+(B-A)*clip(min((X-665)/60,(900-X)/65),0,1)*clip(min((Y-128)/65,(532-Y)/65),0,1)',scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p,loop=loop=47:size=1:start=0,setpts=N/(24*TB)" \
 -r 24 -frames:v 48 -c:v libx264 -preset fast -crf 15 -colorspace bt709 -color_range tv -video_track_timescale 12288 "$tmp/pub.mp4"
for name in 02B-Pub-y-telon 02B-Ensayo-pub-telon; do
 src="$name-v02.mp4"
 list="$tmp/list.txt"
 : > "$list"
 start=2
 if [ "$name" = 02B-Ensayo-pub-telon ]; then
    ffmpeg -v error -i "$src" -an -frames:v 96 -c:v copy "$tmp/ensayo.mp4"
    printf 'file ensayo.mp4\nduration 4\n' > "$list"
    start=6
 fi
 ffmpeg -v error -ss "$start" -i "$src" -an -c:v copy "$tmp/$name.mp4"
 printf 'file pub.mp4\nduration 2\nfile %s.mp4\n' "$name" >> "$list"
 ffmpeg -n -v error -f concat -safe 0 -i "$list" -i "$src" -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart "$name-v03.mp4"
done

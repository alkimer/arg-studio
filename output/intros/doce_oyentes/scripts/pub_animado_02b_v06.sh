#!/bin/sh
# Reconstrucción local de 02B a partir del video del público y la revisión v03.
set -eu
cd "$(dirname "$0")/../revisiones"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# La zona alta del telón usa la imagen aprobada, sin incluir las manos de los espectadores.
ffmpeg -n -v error -i 02B-Pub-v06/Pub-original-v06.mp4 -i 02B-Pub-y-telon-v03.mp4 \
 -filter_complex "[0:v]trim=start_frame=33:end_frame=81,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p[crowd];[1:v]trim=end_frame=1,loop=loop=47:size=1:start=0,setpts=N/(24*TB)[stage];[crowd][stage]blend=all_expr='A+(B-A)*clip((0.56-0.20*clip((abs(X/W-0.47)-0.12)/0.15,0,1)-Y/H)/0.065,0,1)',format=yuv420p" \
 -r 24 -frames:v 48 -an -c:v libx264 -preset fast -crf 15 -colorspace bt709 -color_range tv -video_track_timescale 12288 "$tmp/pub.mp4"
for name in 02B-Pub-y-telon 02B-Ensayo-pub-telon; do
 src="$name-v03.mp4"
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
 ffmpeg -n -v error -f concat -safe 0 -i "$list" -i "$src" -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart "$name-v06.mp4"
done

#!/bin/sh
# Generar localmente dos cortes de 02B v07. No invoca ningún proveedor externo.
set -eu
cd "$(dirname "$0")/../revisiones"
py="${PYTHON_BIN:-/opt/anaconda3/bin/python3}"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
assets="${CAPAS_02B:-$tmp}"
if [ -z "${CAPAS_02B:-}" ]; then
    "$py" -B ../scripts/objetos_02b_v07.py "$assets/obj"
    "$py" -B ../scripts/brazos_02b_v07.py "$assets/arm"
fi
"$py" -B ../scripts/sonido_02b_v07.py
# Proteger únicamente la abertura y la cara. El resto del telón admite objetos en vuelo.
ffmpeg -n -v error -i 02B-Pub-v07/Pub-original-v07.mp4 -i 02B-Pub-y-telon-v03.mp4 \
 -framerate 24 -i "$assets/obj/obj-%04d.png" -framerate 24 -i "$assets/arm/arm-%04d.png" \
 -filter_complex "[0:v]trim=start_frame=18:end_frame=66,setpts=PTS-STARTPTS,scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p[crowd];[1:v]trim=end_frame=1,loop=loop=47:size=1:start=0,setpts=N/(24*TB)[stage];[crowd][stage]blend=all_expr='A+(B-A)*clip((0.025-abs(X/W-0.46))/0.009,0,1)*clip((0.118-abs(Y/H-0.366))/0.034,0,1)'[clean];[clean][2:v]overlay[flight];[flight][3:v]overlay,format=yuv420p" \
 -r 24 -frames:v 48 -an -c:v libx264 -preset fast -crf 15 -colorspace bt709 -color_range tv -video_track_timescale 12288 "$tmp/pub.mp4"
test "$(ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$tmp/pub.mp4")" = 48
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
 ffmpeg -n -v error -f concat -safe 0 -i "$list" -i "02B-Pub-v07/${name#02B-}.wav" -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -movflags +faststart "$name-v07.mp4"
done

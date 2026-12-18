#!/bin/sh
# Reconstrucción local de 02B a partir del dibujo del público y la revisión v03.
set -eu
cd "$(dirname "$0")/../revisiones"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
# Dos segundos de animación con gestos dirigidos al frente. Requiere OpenCV, NumPy y SciPy.
python_bin="${PYTHON_BIN:-/opt/anaconda3/bin/python3}"
"$python_bin" -B ../scripts/publico_02b_v05.py 02B-Pub-v05/Pub-base-v05.png | \
 ffmpeg -n -v error -f rawvideo -pix_fmt bgr24 -s 1672x941 -r 24 -i - -i 02B-Pub-y-telon-v03.mp4 \
 -filter_complex "[0:v]scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p[crowd];[1:v]trim=end_frame=1,loop=loop=47:size=1:start=0,setpts=N/(24*TB)[stage];[crowd][stage]blend=all_expr='A+(B-A)*clip((0.12-abs(X/W-0.46))/0.05,0,1)*clip((0.21-abs(Y/H-0.35))/0.08,0,1)',format=yuv420p" \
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
 ffmpeg -n -v error -f concat -safe 0 -i "$list" -i "$src" -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart "$name-v05.mp4"
done

#!/bin/sh
# Montaje local de I7. Solo cambia la banda detrás del telón. Recibe un clip 16:9 a 24 fps.
set -eu
cd "$(dirname "$0")/../revisiones"
input=${1:-03B-I7-v04/Banda-47f.mp4}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
long="03B-Pub-tras-el-telon-v03B.mp4"
short="03B-I7-v03/B/03B-I7-Tras-el-telon-v03B.mp4"
dest=${DESTINO:-.}
mkdir -p "$dest"
count() { ffprobe -v error -select_streams v:0 -show_entries stream=nb_frames -of csv=p=0 "$1"; }
test "$(count "$input")" -eq 47
ffmpeg -v error -i "$long" -map 0:v -frames:v 120 -c:v copy "$tmp/pre.mp4"
ffmpeg -v error -i "$input" -map 0:v -an -vf 'scale=1920:1080:flags=lanczos:out_color_matrix=bt709,setsar=1,format=yuv420p' -r 24 -c:v libx264 -preset fast -crf 14 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 12288 "$tmp/banda.mp4"
test "$(count "$tmp/pre.mp4")" -eq 120
for n in 4 9; do
  : > "$tmp/files.txt"
  if test "$n" = 9; then
    printf 'file pre.mp4\nduration 5\n' >> "$tmp/files.txt"
    src="$long"
    name="03B-Pub-tras-el-telon-v04.mp4"
  else
    src="$short"
    name="03B-I7-Tras-el-telon-v04.mp4"
  fi
  if test "$n" = 9; then start=6.958333; else start=1.958333; fi
  ffmpeg -y -v error -ss "$start" -i "$src" -map 0:v -frames:v 49 -c:v copy "$tmp/mic.mp4"
  test "$(count "$tmp/mic.mp4")" -eq 49
  printf 'file banda.mp4\nduration 1.958333\nfile mic.mp4\n' >> "$tmp/files.txt"
  ffmpeg -v error -f concat -safe 0 -i "$tmp/files.txt" -i "$src" -map 0:v -map 1:a -map 1:s -c copy -movflags +faststart "$tmp/$name"
  test "$(count "$tmp/$name")" -eq "$((n*24))"
  for media in a s; do
    for f in "$src" "$tmp/$name"; do
      ffmpeg -v error -i "$f" -map 0:"$media" -c copy -f hash -
    done > "$tmp/hashes"
    test "$(sort -u "$tmp/hashes" | wc -l)" -eq 1
  done
  for f in "$src" "$tmp/$name"; do
    ffmpeg -v error -i "$f" -map 0:v -f framemd5 - | awk -F, -v pre="$((n*24-96))" '!/^#/{if ($3 < pre || $3 >= pre + 47) print $3,$6}' > "$tmp/test"
    if test "$f" = "$src"; then cp "$tmp/test" "$tmp/base"; else cmp "$tmp/test" "$tmp/base"; fi
  done
  cp "$tmp/$name" "$dest/$name"
  echo "$dest/$name"
done

#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
D="$PWD"
R="$(cd ../../../../.. && pwd)"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
swift -module-cache-path "$T/swift-cache" "$D/cards.swift" "$T"
S="$R/output/cinematicas/cin_casa_reencuentro/grabacion/reencuentro-casa-v05.mp4"
CLOSE="$R/output/intros/mashup/revisiones/wipi-v02/wipi-omnihuman-v02.mp4"
# Continuous approved gameplay, no internal time cuts; only caption changes.
# Exact 24fps source ranges, starting at 17.5s.
function segment() {
  local n="$1" start="$2" dur="$3"
  ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/$n.png" -ss "$start" -i "$S" -filter_complex '[1:v]fps=24,crop=630:600:950:300,scale=1080:1028,setsar=1[g];[0:v][g]overlay=0:420:shortest=1,format=yuv420p' -t "$dur" -an -c:v libx264 -preset fast -crf 18 -r 24 "$T/$n.mp4"
}
segment 01 17.5 2.25
segment 02 19.75 2.0
segment 03 21.75 2.75
segment 04 24.5 2.0
segment 05 26.5 3.0
segment 06 29.5 6.0
printf "file '%s'\n" "$T"/0{1,2,3,4,5,6}.mp4 > "$T/concat.txt"
ffmpeg -v error -y -f concat -safe 0 -i "$T/concat.txt" -ss 17.5 -i "$S" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -t 18 -movflags +faststart "$D/la-babosa-wipi-reel-es-v03.mp4"
ffmpeg -v error -y -i "$T/cover.png" -ss 1 -i "$CLOSE" -filter_complex '[1:v]crop=1050:1000:520:55,scale=1080:1028[g];[0:v][g]overlay=0:420' -frames:v 1 -q:v 2 "$D/cover-es-v03.jpg"

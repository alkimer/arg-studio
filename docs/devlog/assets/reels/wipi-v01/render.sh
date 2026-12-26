#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
D="$PWD"
R="$(cd ../../../../.. && pwd)"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
swift -module-cache-path "$T/swift-cache" "$D/cards.swift" "$T"
S="$R/output/intros/mashup/arte/reencuentro-wipi-juego-v02/grabacion/reencuentro-juego-corto-v07.mp4"
ART="$R/docs/devlog/assets/lababosa-main.png"
# 24 fps; original gameplay, deliberately framed on the two characters.
# Same crop throughout reveal, dialogue and hug to avoid jumps.
function segment() {
  local n="$1" card="$2" ss="$3" len="$4" framing="$5"
  ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/$card.png" -ss "$ss" -i "$S" -filter_complex "[1:v]fps=24,$framing,setsar=1[g];[0:v][g]overlay=0:514:shortest=1,format=yuv420p" -t "$len" -an -c:v libx264 -preset fast -crf 18 -r 24 "$T/$n.mp4"
}
segment 01 hook 0 1.5 'crop=420:365:855:402,scale=1080:938'
CROP='crop=630:546:965:320,scale=1080:938'
segment 02 reveal 0.5 0.75 "$CROP"
segment 03 dialogue 1.25 2.75 "$CROP"
segment 04 hug 4 5 "$CROP"
ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/outro.png" -loop 1 -framerate 24 -i "$ART" -filter_complex '[1:v]scale=1080:1080[g];[0:v][g]overlay=0:365,format=yuv420p' -t 2 -an -c:v libx264 -preset fast -crf 18 "$T/05.mp4"
printf "file '%s'\n" "$T/01.mp4" "$T/02.mp4" "$T/03.mp4" "$T/04.mp4" "$T/05.mp4" > "$T/concat.txt"
# Original capture already includes Wipi's approved voice, no new score.
ffmpeg -v error -y -f concat -safe 0 -i "$T/concat.txt" -ss 0.5 -i "$S" -filter_complex '[1:a]atrim=duration=8.5,asetpts=PTS-STARTPTS,adelay=1500:all=1,apad[a]' -map 0:v -map '[a]' -c:v copy -c:a aac -b:a 192k -t 12 -movflags +faststart "$D/la-babosa-wipi-reel-en-v01.mp4"
# Cover uses a close-up of Wipi from the existing game cinematic.
CLOSE="$R/output/intros/mashup/revisiones/wipi-v02/wipi-omnihuman-v02.mp4"
ffmpeg -v error -y -i "$T/cover.png" -ss 1 -i "$CLOSE" -filter_complex "[1:v]crop=1152:1000:475:55,scale=1080:938[g];[0:v][g]overlay=0:514" -frames:v 1 -q:v 2 "$D/cover-en-v01.jpg"

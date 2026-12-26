#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
D="$PWD"
R="$(cd ../../../../.. && pwd)"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
swift -module-cache-path "$T/swift-cache" "$D/cards.swift" "$T"
G="$R/output/intros/mashup/revisiones"
H="$G/trailer-maqueta-v02/capturas/hack.mp4"
V="$G/trailer-maqueta-v03/capturas/ray-v03.mp4"
ART="$R/docs/devlog/assets/lababosa-main.png"
MUSIC="$HOME/UnityProjects/ARG2026/Assets/StreamingAssets/Musica/[MGO]/I don't look back.mp3"
function segment(){
  local n="$1" bg="$2" src="$3" ss="$4" len="$5" vf="$6" ypos="$7"
  ffmpeg -v error -y -loop 1 -framerate 24 -i "$bg" -ss "$ss" -i "$src" -filter_complex "[1:v]fps=24,$vf,setsar=1,tpad=stop_mode=clone:stop_duration=4[g];[0:v][g]overlay=0:$ypos:shortest=1,format=yuv420p" -an -t "$len" -c:v libx264 -preset fast -crf 18 -r 24 "$T/$n.mp4"
}
# Hook: a short hold on the actual scene before the action.
ffmpeg -v error -y -ss 0.5 -i "$V" -frames:v 1 "$T/room.png"
ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/hook.png" -loop 1 -framerate 24 -i "$T/room.png" -filter_complex '[1:v]crop=1080:820:270:100[g];[0:v][g]overlay=0:600,format=yuv420p' -t 1.5 -an -c:v libx264 -preset fast -crf 18 "$T/01.mp4"
segment 02 "$T/pick.png" "$H" 1.2 3 'scale=1080:608' 685
segment 03 "$T/hack.png" "$V" 0.5 5 'crop=1080:820:270:100' 600
segment 04 "$T/back.png" "$V" 5.5 3.5 'crop=1080:820:270:100' 600
ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/outro.png" -loop 1 -framerate 24 -i "$ART" -filter_complex '[1:v]scale=1080:1080[g];[0:v][g]overlay=0:400,format=yuv420p' -t 2 -an -c:v libx264 -preset fast -crf 18 "$T/05.mp4"
printf "file '%s'\n" "$T/01.mp4" "$T/02.mp4" "$T/03.mp4" "$T/04.mp4" "$T/05.mp4" > "$T/concat.txt"
# Use the existing project song, increasing its level when the musical beam fires.
ffmpeg -v error -y -f concat -safe 0 -i "$T/concat.txt" -ss 0.15 -i "$MUSIC" -filter_complex "[1:a]aresample=48000,volume='if(lt(t,7.9),0.10,if(lt(t,8.3),0.10+(t-7.9)*1.45,0.68))':eval=frame,afade=t=in:st=0:d=0.15,afade=t=out:st=14.65:d=0.35,alimiter=limit=0.88[a]" -map 0:v -map '[a]' -c:v copy -c:a aac -b:a 192k -t 15 -movflags +faststart "$D/la-babosa-mp3-hack-reel-en-v01.mp4"
ffmpeg -v error -y -ss 0.3 -i "$D/la-babosa-mp3-hack-reel-en-v01.mp4" -frames:v 1 "$D/cover-en-v01.jpg"

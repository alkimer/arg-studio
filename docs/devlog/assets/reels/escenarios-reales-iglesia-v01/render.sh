#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
D="$PWD"
R="$(cd ../../../../.. && pwd)"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
swift -module-cache-path "$T/swift-cache" "$D/cards.swift" "$T"
GAME="$R/output/intros/doce_oyentes/revisiones/05-G5-G7-v01/05-G7-Iglesia-v01.mp4"
PHOTO="$D/iglesia-real-referencia.webp"
# Preserve the church tower and base; fit the portrait reference with dark side margins.
# The existing two-second in-game capture is held for the remaining six seconds.
ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/card.png" -i "$GAME" -loop 1 -framerate 24 -i "$PHOTO" -filter_complex '[1:v]fps=24,scale=1080:608,setsar=1,tpad=stop_mode=clone:stop_duration=6[g];[2:v]crop=904:570:2:237,scale=886:558,pad=1080:558:97:0:0x100d0c,setsar=1[p];[0:v][g]overlay=0:431:shortest=1[t];[t][p]overlay=0:1123:shortest=1,format=yuv420p' -t 8 -an -c:v libx264 -preset fast -crf 18 -r 24 -movflags +faststart "$D/la-babosa-escenarios-reales-iglesia-v01.mp4"
ffmpeg -v error -y -ss 1.5 -i "$D/la-babosa-escenarios-reales-iglesia-v01.mp4" -frames:v 1 -q:v 2 "$D/cover-es-v01.jpg"

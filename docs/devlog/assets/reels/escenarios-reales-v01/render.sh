#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
D="$PWD"
R="$(cd ../../../../.. && pwd)"
T=$(mktemp -d)
trap 'rm -rf "$T"' EXIT
swift -module-cache-path "$T/swift-cache" "$D/cards.swift" "$T"
GAME="$R/output/escenarios/esc_felipe_sola_estacion_servicio_vida/vista_previa_vida_estacion.mp4"
PHOTO="$D/estacion-real-street-view.webp"
# The screenshot is cropped to show the real station, avoiding browser UI elements.
# Attribution stays visible and is explicitly repeated in the footer.
ffmpeg -v error -y -loop 1 -framerate 24 -i "$T/card.png" -ss 1 -i "$GAME" -loop 1 -framerate 24 -i "$PHOTO" -filter_complex '[1:v]fps=24,scale=1080:608,setsar=1[g];[2:v]crop=1280:662:56:230,scale=1080:558,setsar=1[p];[0:v][g]overlay=0:431:shortest=1[t];[t][p]overlay=0:1123:shortest=1,format=yuv420p' -t 8 -an -c:v libx264 -preset fast -crf 18 -r 24 -movflags +faststart "$D/la-babosa-escenarios-reales-estacion-v01.mp4"
ffmpeg -v error -y -ss 1.5 -i "$D/la-babosa-escenarios-reales-estacion-v01.mp4" -frames:v 1 -q:v 2 "$D/cover-es-v01.jpg"

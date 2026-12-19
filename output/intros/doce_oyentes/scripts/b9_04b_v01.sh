#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
d=revisiones/04B-B9-v01
mkdir -p "$d"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
swift -module-cache-path "${TMPDIR:-/tmp}/b9cache19" scripts/b9_04b_v01.swift "$tmp"
ffmpeg -n -v error -i revisiones/04A-Sincronia-v02/04A-Ensayo-y-telon-v02.mp4 -framerate 24 -loop 1 -i ../../mapas/mapa_general/mapa-general-v2.png -framerate 24 -i "$tmp/%d.png" -i revisiones/04A-Sincronia-v02/ES-Ensayo-y-telon.srt -filter_complex '[1:v]crop=800:450:660:568,scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,eq=brightness=-0.12:contrast=0.72:saturation=0.65,drawbox=color=0x001319@0.38:t=fill,setsar=1[bg];[bg][2:v]overlay=shortest=1,trim=end_frame=48,setpts=PTS-STARTPTS[map];[0:v]split[a][b];[a]trim=end_frame=186,setsar=1[pre];[b]trim=start_frame=234,setpts=PTS-STARTPTS,setsar=1[post];[pre][map][post]concat=n=3:v=1:a=0[v]' -map '[v]' -map 0:a -map 3:s -c:v libx264 -crf 15 -preset veryfast -c:a copy -c:s mov_text -metadata:s:s:0 language=spa -disposition:s:0 0 -movflags +faststart "$d/04B-Ensayo-B9-Pub-v01.mp4"

#!/bin/bash
# Dos montajes de la misma toma de I5. Se usa solamente el audio del riff local.
set -euo pipefail
cd "$(dirname "$0")/../revisiones"
material=03B-I5-v01
plano() {
    local nombre=$1
    shift
    local total=$# i=0 entradas='' segmentos='' orden='' ini fin ancho alto x y parte
    for parte in "$@"; do
        IFS=: read -r ini fin ancho alto x y <<< "$parte"
        entradas+="[s$i]"
        segmentos+="[s$i]trim=start_frame=$ini:end_frame=$fin,setpts=PTS-STARTPTS,crop=$ancho:$alto:$x:$y,scale=1920:1080:flags=lanczos:in_color_matrix=bt601:out_color_matrix=bt709,setsar=1,format=yuv420p[p$i];"
        orden+="[p$i]"
        i=$((i+1))
    done
    ffmpeg -nostdin -v error -y -i "$material/Ensayo-original-v01.mp4" -i "$material/Riff-120.wav" \
        -filter_complex "[0:v]split=$total$entradas;$segmentos${orden}concat=n=$total:v=1:a=0[v]" \
        -map '[v]' -map 1:a:0 -af volume=-6dB -c:a aac -b:a 256k -ar 48000 -ac 2 \
        -r 24 -c:v libx264 -crf 15 -preset fast -pix_fmt yuv420p -colorspace bt709 \
        -color_trc bt709 -color_primaries bt709 -movflags +faststart -map_metadata -1 \
        "03B-I5-Ensayo-v01$nombre.mp4"
}
plano A 0:96:1280:720:0:0
# Anticipar tres cuadros la caja para ver bajar la baqueta.
plano B 0:33:1280:720:0:0 33:48:608:342:458:62 48:72:736:414:186:86 72:96:1280:720:0:0

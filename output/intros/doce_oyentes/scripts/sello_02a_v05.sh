#!/bin/sh
# La pausa de Sharon separa «piano» de «Music Department».
set -eu
cd "$(dirname "$0")/../revisiones"
# +9,5 dB entre 1,59 y 1,78 s con rampas de 10 ms a cada lado.
ffmpeg -v error -n -i 02A-Bar-A-v04.mp4 -map 0:v:0 -map 0:a:0 -c:v copy \
  -af "aeval=exprs='val(0)*(1+(pow(10,9.5/20)-1)*clip(min((t-1.58)*100,(1.79-t)*100),0,1))':c=mono,aformat=channel_layouts=mono,atrim=end_sample=1200000" \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart 02A-Bar-A-v05.mp4

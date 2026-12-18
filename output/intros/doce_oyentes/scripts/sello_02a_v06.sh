#!/bin/sh
# Partir de v04 para evitar otra recodificación de v05. +12 dB en el sello
# con rodilla suave a partir de 0,72 y techo de 0,88. Rampas de 10 ms.
set -eu
cd "$(dirname "$0")/../revisiones"
ffmpeg -v error -n -i 02A-Bar-A-v04.mp4 -map 0:v:0 -map 0:a:0 -c:v copy \
  -af "aeval=exprs='st(0,val(0)*pow(10,12/20));st(1,if(gt(abs(ld(0)),0.72),sgn(ld(0))*(0.72+0.16*tanh((abs(ld(0))-0.72)/0.16)),ld(0)));val(0)+(ld(1)-val(0))*clip(min((t-1.58)*100,(1.79-t)*100),0,1)':c=mono,aformat=channel_layouts=mono,atrim=end_sample=1200000" \
  -c:a aac -b:a 192k -ar 48000 -movflags +faststart 02A-Bar-A-v06.mp4

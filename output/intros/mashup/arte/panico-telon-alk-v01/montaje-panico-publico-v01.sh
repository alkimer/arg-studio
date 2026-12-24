#!/bin/bash
set -eu
cd "$(dirname "$0")"
ffmpeg -v error -y -i panico-horno-prendido-kling-v02.mp4 -i ../pub-telon-alk-v01/pub-abucheos-elevenlabs-v02-montaje.mp4 -i ../pub-telon-alk-v01/pub-abucheos-elevenlabs-v01.mp4 -filter_complex "
[0:v]trim=end_frame=103,split[base][mouth];
[mouth]trim=start_frame=73:end_frame=74,setpts=PTS-STARTPTS,crop=26:20:1216:462,format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*clip(min(min(X,W-X),min(Y,H-Y))/4,0,1)',tpad=stop_mode=clone:stop_duration=1,setpts=PTS+67/24/TB[patch];
[base][patch]overlay=x='1216-clip(n-73,-3,11)*0.53':y='462+clip(n-73,-3,11)*0.32':enable='between(n,71,85)':format=auto,scale=1920:1080,setsar=1,setpts='(N+17*min(1,N/30)+0.01)/24/TB',fps=24,trim=end_frame=120[v];
[0:a]atrim=end=2.14,asetpts=PTS-STARTPTS,asplit[front][rear];
[front]afade=t=out:st=1.75:d=0.38,lowpass=f=1050,volume=0.82[a];
[rear]afade=t=in:st=0:d=0.25,afade=t=out:st=1.78:d=0.35,atempo=0.91,adelay=2740:all=1,volume=0.72[b];
[1:a]highpass=f=120,lowpass=f=1900,volume='0.18+0.25*clip((t-1.1)/0.4,0,1)':eval=frame[c];
[2:a]atrim=start=1.61:end=3.7,asetpts=PTS-STARTPTS,afade=t=in:d=0.18,afade=t=out:st=1.72:d=0.34,lowpass=f=3000,volume=0.51,adelay=1180:all=1[d];
[a][b][c][d]amix=inputs=4:duration=longest:normalize=0,alimiter=limit=0.9:latency=1,afade=t=in:d=0.045,afade=t=out:st=4.86:d=0.14,atrim=end=5[mix]" -map '[v]' -map '[mix]' -t 5 -c:v libx264 -pix_fmt yuv420p -preset fast -crf 15 -c:a aac -b:a 192k -movflags +faststart panico-telon-publico-v01.mp4

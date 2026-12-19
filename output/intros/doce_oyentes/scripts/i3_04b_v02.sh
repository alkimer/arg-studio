#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
d=revisiones/04B-I3-v02
mkdir -p "$d"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
src=revisiones/04B-I3-v01/04B-I3-B6-I4-v01.mp4
ffmpeg -v error -i "$src" -i "$HOME/Documents/BlenderProjects/intro_media/CLIP-1-NEW_1080p_20261008184100.mp4" -filter_complex '[0:v]trim=end_frame=15,setpts=PTS-STARTPTS,setsar=1[k];[1:v]trim=start_frame=8:end_frame=89,setpts=PTS-STARTPTS,crop=832:468:544:612,scale=1920:1080:flags=lanczos,setsar=1,format=yuv420p[m];[k][m]concat=n=2:v=1:a=0[v]' -map '[v]' -c:v libx264 -crf 14 -preset veryfast -video_track_timescale 12288 "$tmp/start.mp4"
ffmpeg -v error -ss 4 -i "$src" -map 0:v -c copy "$tmp/end.mp4"
printf 'file start.mp4\nduration 4.0\nfile end.mp4\n' > "$tmp/list"
ffmpeg -v error -n -f concat -safe 0 -i "$tmp/list" -i "$src" -map 0:v -map 1:a -map 1:s -c copy -movflags +faststart "$d/04B-I3-B6-I4-v02.mp4"

#!/bin/bash
set -eu -o pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
media="$HOME/Documents/BlenderProjects/intro_media"
ffmpeg -v error -i "$media/intro-3.mp4" -vf 'crop=1060:618:860:0,gblur=sigma=3' -frames:v 1 "$tmp/calle.png"
swift -module-cache-path "${TMPDIR:-/tmp}/b9cache19" scripts/i2_04b_v01.swift "$tmp/calle.png" | ffmpeg -v error -f rawvideo -pix_fmt rgba -s 1920x1080 -r 24 -i - -c:v libx264 -crf 14 -pix_fmt yuv420p -preset veryfast -video_track_timescale 12288 "$tmp/i2.mp4"
/opt/anaconda3/bin/python3 scripts/i2_04b_v01.py "$tmp"

#!/usr/bin/env bash
# bash tools/semak.sh <video.mp4>   semak video siap: saiz, fps, panjang, nyahkod penuh, kelantangan, helaian bingkai
set -euo pipefail
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames -of compact "$1"
ffmpeg -v error -i "$1" -f null - && echo "nyahkod penuh: bersih"
ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -vn -f null - 2>&1 | sed -n '/Summary/,$p' | grep -E 'I:|Peak:'
mkdir -p kerja; D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"); ffmpeg -v error -y -i "$1" -vf "fps=24/$D,scale=270:-1,tile=8x3" -frames:v 1 kerja/semak-video.jpg && echo "tengok sendiri: kerja/semak-video.jpg"

#!/usr/bin/env bash
# bash tools/gabung.sh <folder bingkai> <keluar.mp4>   1080x1920, 60 fps, H.264 dua laluan pada 12 Mbps + AAC 320k
set -euo pipefail; T=$(python3 -c "import json;print(json.load(open('data/masa.json'))['TAMAT'])"); X=$(python3 -c "print(round($T*60))"); n=$(ls "$1"/*.jpg | wc -l); [ "$n" -eq "$X" ] || { echo "belum lengkap: $n / $X"; exit 1; }
V=(-framerate 60 -i "$1/%05d.jpg"); F=(-vf "scale=1080:1920:in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset "${PRESET:-medium}" -b:v 12M -maxrate 16M -bufsize 24M -profile:v high -level 4.2 -g 120 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -passlogfile kerja/dua)
ffmpeg -v error -y "${V[@]}" -t "$T" "${F[@]}" -pass 1 -an -f null /dev/null
ffmpeg -v error -y "${V[@]}" -i assets/audio/campuran.wav -t "$T" "${F[@]}" -pass 2 -c:a aac -b:a 320k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,width,height,r_frame_rate,nb_frames,bit_rate -of compact "$2"

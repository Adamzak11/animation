#!/usr/bin/env bash
# bash tools/gabung.sh <folder bingkai> <keluar.mp4>   30 fps, 1080x1920, H.264 + AAC
set -euo pipefail; T=$(python3 -c "import json;print(json.load(open('data/masa.json'))['TAMAT'])"); X=$(python3 -c "print(round($T*30))"); n=$(ls "$1"/*.jpg | wc -l); [ "$n" -eq "$X" ] || { echo "belum lengkap: $n / $X"; exit 1; }
ffmpeg -v error -y -framerate 30 -i "$1/%05d.jpg" -i assets/audio/campuran.wav -vf "scale=1080:1920:in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p" -t "$T" -c:v libx264 -preset medium -crf 16 -maxrate 18M -bufsize 36M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate,nb_frames -of compact "$2"

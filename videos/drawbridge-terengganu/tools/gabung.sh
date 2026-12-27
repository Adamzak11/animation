#!/usr/bin/env bash
# bash tools/gabung.sh <folder bingkai> <keluar.mp4>   gabung bingkai 60 fps + tajuk + bunyi (kira-kira 3 minit untuk 44 s; jalankan di latar)
set -euo pipefail
read -r T A B F <<< "$(python3 -c "import json;m=json.load(open('scene/tapak.json'))['masa'];print(m['tamat'],m['tajukMula'],m['akhir']+.2,m['tamat']-.4)")"
W=$((T*60)); n=$(ls "$1"/*.jpg | wc -l); [ "$n" -eq "$W" ] || { echo "bingkai belum lengkap: $n / $W"; exit 1; }
ffmpeg -v error -stats -y -framerate 60 -i "$1/%05d.jpg" -framerate 60 -itsoffset "$A" -i renders/tajuk/a/%05d.png -framerate 60 -itsoffset "$B" -i renders/tajuk/b/%05d.png -i assets/audio/campuran.wav \
 -filter_complex "[0:v]scale=1080:1920:in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p[v];[v][1:v]overlay=0:1150:eof_action=pass[x];[x][2:v]overlay=0:1150:eof_action=pass,fade=t=out:st=$F:d=0.4,format=yuv420p[o]" \
 -map "[o]" -map 3:a -t "$T" -r 60 -c:v libx264 -preset medium -crf 18 -maxrate 18M -bufsize 36M -profile:v high -level 4.2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart "$2"

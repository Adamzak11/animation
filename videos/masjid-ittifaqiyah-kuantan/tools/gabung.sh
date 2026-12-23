#!/usr/bin/env bash
# bash tools/gabung.sh <folder bingkai> <keluar.mp4>   gabung bingkai 60 fps + tajuk + bunyi
set -euo pipefail
n=$(ls "$1"/*.jpg | wc -l); [ "$n" -eq 2700 ] || { echo "bingkai belum lengkap: $n / 2700"; exit 1; }
ffmpeg -v error -stats -y -framerate 60 -i "$1/%05d.jpg" -framerate 60 -itsoffset 10.8 -i renders/tajuk/a/%05d.png -framerate 60 -itsoffset 39.2 -i renders/tajuk/b/%05d.png -i assets/audio/campuran.wav \
 -filter_complex "[0:v]scale=in_range=pc:in_color_matrix=bt601:out_range=tv:out_color_matrix=bt709,format=yuv420p[v];[v][1:v]overlay=0:1150:eof_action=pass[x];[x][2:v]overlay=0:1150:eof_action=pass,fade=t=out:st=44.6:d=0.4,format=yuv420p[o]" \
 -map "[o]" -map 3:a -t 45 -r 60 -c:v libx264 -preset medium -crf 18 -maxrate 18M -bufsize 36M -profile:v high -level 4.2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart "$2"

#!/usr/bin/env bash
# bash tools/render.sh <keluar.mp4> [lebar 3D=864] [n cahaya=12] [folder=renders/filem]   render semua bingkai (boleh disambung), kemudian gabung. Jalankan di latar.
set -uo pipefail; O=${1:?nama fail keluar}; W=${2:-864}; N=${3:-12}; F=${4:-renders/filem}; mkdir -p "$F" kerja; K=$(nproc); [ "$K" -gt 1 ] && J=$((K-1)) || J=1   # setiap pekerja guna kira-kira satu teras
for k in $(seq 0 $((J-1))); do node tools/filem.mjs "$W" "$F" "$N" "$k" "$J" > "kerja/filem-$k.log" 2>&1 & done; [ "$K" -gt 1 ] && node tools/filem.mjs "$W" "$F" "$N" 0 1 balik > kerja/filem-balik.log 2>&1 & wait
grep -h "ERR\|PAGE" kerja/filem-*.log | head -5; bash tools/gabung.sh "$F" "$O"

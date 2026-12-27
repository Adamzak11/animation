#!/usr/bin/env bash
# bash tools/render.sh <keluar.mp4> [folder=renders/filem]   render semua bingkai (boleh disambung), gabung dengan bunyi, kemudian semak. Jalankan di latar.
# UJI=1 bash tools/render.sh kerja/draf.mp4 kerja/filem-draf   draf laju untuk semak gerakan (3D kabur, teks tetap tajam)
# Babak terang: 3D 864 px, 12 cahaya. Babak bertanda "gelap" dalam naskah.json (papan kekunci malap di belakang tetingkap): 648 px, 8 cahaya, tak nampak beza dan 2x lebih laju
set -uo pipefail; O=${1:?nama fail keluar}; F=${2:-renders/filem}; mkdir -p "$F" kerja; J=3; [ -s assets/audio/campuran.wav ] || { echo "jalankan tools/bunyi.py dahulu"; exit 1; }
R() { python3 -c "import json;print(','.join(f\"{b['t0']}-{b['t1']}\" for b in json.load(open('data/masa.json'))['BABAK'] if b['gelap']==bool($1)))"; }; TR=$(R 0); GL=$(R 1); W1=864 N1=12 W2=648 N2=8; [ -n "${UJI:-}" ] && W1=270 N1=3 W2=270 N2=3
for k in 0 1 2; do ( [ -n "$TR" ] && RENTANG=$TR node tools/filem.mjs $W1 "$F" $N1 $k $J; [ -n "$GL" ] && RENTANG=$GL node tools/filem.mjs $W2 "$F" $N2 $k $J ) > kerja/filem-$k.log 2>&1 & done; wait
grep -h "ERR\|PAGE" kerja/filem-*.log | head -5; bash tools/gabung.sh "$F" "$O" && python3 tools/semak.py "$O"

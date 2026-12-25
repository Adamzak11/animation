#!/usr/bin/env bash
# bash tools/render.sh <keluar.mp4> [folder=renders/filem]   babak terang 864 px / 12 cahaya; babak gelap di belakang tetingkap (25-48.5 s) 648 px / 8 cahaya, tak nampak beza. Boleh disambung
set -uo pipefail; O=${1:?nama fail keluar}; F=${2:-renders/filem}; mkdir -p "$F" kerja; J=3
for k in 0 1 2; do ( RENTANG=0-25,48.5-52.5 node tools/filem.mjs 864 "$F" 12 $k $J; RENTANG=25-48.5 node tools/filem.mjs 648 "$F" 8 $k $J ) > kerja/filem-$k.log 2>&1 & done; wait
grep -h "ERR\|PAGE" kerja/filem-*.log | head -5; ls "$F"/*.jpg | wc -l

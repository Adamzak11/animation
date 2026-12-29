#!/usr/bin/env bash
# bash tools/render.sh [folder=renders/filem]   3 proses, boleh disambung dan dijalankan semula selepas perubahan (hanya bingkai yang berubah). Draf cepat: LEBAR=270 CAHAYA=1 bash tools/render.sh renders/draf
set -uo pipefail; F=${1:-renders/filem}; mkdir -p "$F" kerja; export PW=${PW:-$(node -e "console.log(require.resolve('playwright'))")}; P=()
for k in 0 1 2; do node tools/filem.mjs "${LEBAR:-864}" "$F" "${CAHAYA:-8}" $k 3 > kerja/filem-$k.log 2>&1 & P+=($!); done; G=0; for p in "${P[@]}"; do wait "$p" || G=1; done; tail -qn1 kerja/filem-?.log; ls "$F"/*.jpg | wc -l; [ $G = 0 ] || { echo "ADA PROSES GAGAL, lihat kerja/filem-?.log"; exit 1; }

#!/usr/bin/env bash
# bash tools/render.sh [folder=renders/filem]   semua bingkai, 3 proses, boleh disambung
set -uo pipefail; F=${1:-renders/filem}; mkdir -p "$F" kerja; export PW=${PW:-$(node -e "console.log(require.resolve('playwright'))")}
for k in 0 1 2; do node tools/filem.mjs 864 "$F" 8 $k 3 > kerja/filem-$k.log 2>&1 & done; wait; tail -qn1 kerja/filem-*.log; ls "$F"/*.jpg | wc -l

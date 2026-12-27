#!/bin/bash
# Render model dari kamera enam foto rujukan (scene/semak.json) -> kerja/semak/<id>.png     bash tools/semakfoto.sh [id ...]
mkdir -p kerja/semak; ids=${@:-g14 g19 g15 g18 g17 obs}; set -- $ids
satu() { read w h < <(python3 -c "import json;print(*[s['wh'] for s in json.load(open('scene/semak.json')) if s['id']=='$1'][0])"); node scene/render.mjs $w kerja/semak $1 semak.json $h 2>&1 | grep -v langit | cut -c1-500 | head -20; }
while [ $# -gt 0 ]; do satu $1 & [ -n "$2" ] && satu $2 & wait; shift; shift; done

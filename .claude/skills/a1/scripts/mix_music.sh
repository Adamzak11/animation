#!/usr/bin/env bash
# A1 music bed: trim to film length, lift a quiet intro, dip under emotional scenes, fade, and duck under the voice.
# usage: mix_music.sh <music_raw.mp3> <voiceover.mp3> <out.mp3> <total_s> [intro_boost_until_s] ["dip_from:dip_to:gain ..."] [fade_out_s=2.0]
# example: mix_music.sh raw.mp3 voiceover.mp3 assets/audio/music.mp3 60.4 16 "38.3:44.8:0.6 51.9:56.6:0.5"
# Then mount it at data-volume≈0.55; voice stays at 1.0.
set -euo pipefail
RAW=$1; VO=$2; OUT=$3; TOTAL=$4; BOOST=${5:-0}; DIPS=${6:-}; FADE=${7:-2.0}
G="1"
if [ "$BOOST" != "0" ]; then G="if(lt(t,$BOOST),2.3,if(lt(t,$BOOST+2),2.3-0.65*(t-$BOOST),1))"; fi
D="1"
for d in $DIPS; do IFS=: read a b g <<<"$d"; D="if(between(t,$a,$b),$g,$D)"; done
FO=$(python3 -c "print(max(0,$TOTAL-$FADE))")
ffmpeg -v error -y -i "$RAW" -i "$VO" -filter_complex "\
[0:a]atrim=0:$TOTAL,asetpts=N/SR/TB,aresample=48000,volume='($G)*($D)':eval=frame,afade=t=in:d=1.0,afade=t=out:st=$FO:d=$FADE[m];\
[1:a]aresample=48000,apad=whole_dur=$TOTAL[k];\
[m][k]sidechaincompress=threshold=0.025:ratio=4:attack=30:release=450[out]" -map "[out]" -b:a 192k "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"

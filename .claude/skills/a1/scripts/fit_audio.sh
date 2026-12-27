#!/usr/bin/env bash
# Normalise one SFX/ambience and optionally trim it with fades so it never cuts hard at a scene change.
# usage: fit_audio.sh <in.mp3> <out.mp3> [trim_s] [fade_in_s] [fade_out_s]     (loudness: -18 LUFS)
# Voice-over instead: ffmpeg -i raw.mp3 -af "atempo=<raw_s/target_s>,loudnorm=I=-16:TP=-1.5:LRA=11" voiceover.mp3
set -euo pipefail
IN=$1; OUT=$2; TRIM=${3:-}; FI=${4:-0.02}; FO=${5:-0.5}
AF="loudnorm=I=-18:TP=-2:LRA=11"
if [ -n "$TRIM" ]; then ST=$(python3 -c "print(max(0,$TRIM-$FO))"); AF="atrim=0:$TRIM,asetpts=N/SR/TB,afade=t=in:d=$FI,afade=t=out:st=$ST:d=$FO,$AF"; fi
ffmpeg -v error -y -i "$IN" -af "$AF" -ar 48000 -b:a 160k "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"

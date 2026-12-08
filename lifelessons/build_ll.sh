#!/usr/bin/env bash
# Build a 1080x1920 life-lessons short: render frames (3 parallel ranges), synth SFX, encode to out/<name>.mp4
# Usage: bash lifelessons/build_ll.sh lifelessons/<scene_dir> <out_name> [frames=1350]
set -e
R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
d=$1; o=$2; W=${TMPDIR:-/tmp}/build_ll_$(basename $d); rm -rf $W; mkdir -p $W; cd $R/$d
N=${3:-1350}; q=$(( (N+2)/3 ))
for i in 0 1 2; do a=$((i*q)); b=$(( (i+1)*q-1 )); FRAMES=$a-$b node render.mjs $W/frames 30 > $W/log_$i.txt 2>&1 & done
EVENTS_OUT=$W/events.json FRAMES=0-0 node render.mjs $W/tmpf 30 >/dev/null; wait
echo "frames: $(ls $W/frames | wc -l) / $N"
python3 sound.py $W/events.json $W/mix.wav
ffmpeg -loglevel error -y -framerate 30 -i "$W/frames/f%05d.jpg" -i $W/mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 44100 -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest $R/out/$o.mp4
echo DONE

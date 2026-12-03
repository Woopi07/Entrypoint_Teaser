#!/usr/bin/env bash
# Builds out/school_ep01.mp4 (1080x1920): voices -> frames (3 parallel renders) -> music + SFX mix -> encode.
# Sprites come from the character sheets: python3 cut_sprites.py <dir with the sheets>
set -euo pipefail
cd "$(dirname "$0")"
WORK="${WORK:-$(mktemp -d)}"
mkdir -p ../../out "$WORK"
python3 build_timeline.py "$WORK/vo" "${TTS_MODEL_DIR:-/opt/tts}"
N=$(python3 -c "import re;print(int(round(30*float(re.search(r'\"total\": ([0-9.]+)',open('timeline.js').read()).group(1)))))")
Q=$((N/3+1))
for i in 0 1 2; do FRAMES=$((i*Q))-$((i*Q+Q-1)) EVENTS_OUT="$WORK/events.json" node render.mjs "$WORK/frames" & done; wait
python3 mix.py "$WORK/vo/timeline.json" "$WORK/events.json" "$WORK/mix.wav"
ffmpeg -loglevel error -y -framerate 30 -i "$WORK/frames/f%05d.jpg" -i "$WORK/mix.wav" \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest ../../out/school_ep01.mp4
ls -lh ../../out/school_ep01.*

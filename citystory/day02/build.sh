#!/usr/bin/env bash
# Builds out/citystory_day02_grades.mp4 (1080x1920): narration -> frames -> music + SFX mix -> encode.
set -euo pipefail
cd "$(dirname "$0")"
WORK="${WORK:-$(mktemp -d)}"
mkdir -p ../../out "$WORK"
python3 build_timeline.py "$WORK/vo" "${TTS_MODEL_DIR:-/opt/tts}"
EVENTS_OUT="$WORK/events.json" node render.mjs "$WORK/frames"
python3 mix.py "$WORK/vo/timeline.json" "$WORK/events.json" "$WORK/mix.wav"
ffmpeg -loglevel error -y -framerate 30 -i "$WORK/frames/f%05d.jpg" -i "$WORK/mix.wav" \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest ../../out/citystory_day02_grades.mp4
ls -lh ../../out/citystory_day02_grades.*

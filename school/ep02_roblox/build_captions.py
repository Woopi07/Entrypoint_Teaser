"""Caption-only timeline (no voice): each caption stays up long enough to read.
Writes timeline.js (lines with per-word times, scenes) and ../../out/school_ep02_roblox.srt. Usage: python3 build_captions.py"""
import json
from script import LINES
LEAD, GAP, SCENE_GAP, TAIL = .8, .2, .45, 2.4
t = LEAD; lines = []; prev = None
for scene, text in LINES:
    if prev and scene != prev: t += SCENE_GAP - GAP
    words = text.split(' '); dur = max(1.6, .31 * len(words) + .55); n = sum(len(w) + 1 for w in words); acc = 0; ws = []
    for w in words: ws.append([w, round(t + (dur - .5) * acc / n, 3)]); acc += len(w) + 1
    lines.append({'scene': scene, 'text': text, 'start': round(t, 3), 'end': round(t + dur, 3), 'who': '', 'words': ws}); t += dur + GAP; prev = scene
total = round(lines[-1]['end'] + TAIL, 2); scenes = []
for ln in lines:
    if not scenes or scenes[-1]['id'] != ln['scene']: scenes.append({'id': ln['scene'], 'start': 0 if not scenes else round(ln['start'] - .3, 3)})
for s, nx in zip(scenes, scenes[1:] + [{'start': total}]): s['end'] = nx['start']
open('timeline.js', 'w').write('window.TL=' + json.dumps({'total': total, 'scenes': scenes, 'env': [], 'lines': lines}) + ';\n')
def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000); return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
with open('../../out/school_ep02_roblox.srt', 'w') as f:
    for i, ln in enumerate(lines, 1): f.write(f"{i}\n{ts(ln['start'])} --> {ts(ln['end'])}\n{ln['text']}\n\n")
print('total', total)
for s in scenes: print(s)

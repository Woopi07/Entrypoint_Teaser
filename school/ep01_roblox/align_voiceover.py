"""Times School Stories Ep 1 to the user's own voice-over recording (instead of TTS).
Line spans come from the speech pauses in the recording; word times inside each line come from
pocketsphinx word anchors (anchors.json), interpolated by length between anchors.
Writes timeline.js (lines with per-word times, scenes, loudness env) and ../../out/school_ep01_roblox.srt.
Usage: python3 align_voiceover.py <voice.wav> <anchors.json>"""
import json, sys, re
import numpy as np, soundfile as sf
from script import LINES

# (start, end) of each script line in the recording, read off the pauses + word anchors
SPANS = [(6.22, 10.7), (10.8, 17.9), (18.28, 20.4), (20.88, 23.96), (24.35, 26.48), (26.82, 30.66), (31.26, 34.7),
         (35.11, 37.09), (37.66, 41.62), (42.12, 44.2), (44.3, 48.03), (48.56, 52.18), (52.75, 56.22), (56.65, 59.19),
         (59.54, 61.72), (62.11, 64.47), (64.8, 65.81)]
TAIL = 1.7
x, sr = sf.read(sys.argv[1]); x = x.mean(1) if x.ndim > 1 else x
an = json.load(open(sys.argv[2]))
total = round(SPANS[-1][1] + TAIL, 2)
hop = sr // 30; env = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, min(len(x), int(total * sr)), hop)])
env = np.clip(env / np.percentile(env, 99), 0, 1)

# anchors per script word (same tokenisation as when they were made)
toks, own = an['sw'], an['own']; T = an['T']
lines = []; k = 0
for li, ((scene, text, *_), (a, b)) in enumerate(zip(LINES, SPANS)):
    words = text.split(' '); n = len(words); times = [None] * n
    for wi, w in enumerate(words):
        for p in re.findall(r"[A-Za-z']+", w.lower()):
            if T[k] and a - .2 <= T[k][0] <= b and times[wi] is None: times[wi] = T[k][0]
            k += 1
    # keep anchors monotonic, then fill the gaps by word length
    last = a
    for i in range(n):
        if times[i] is not None and (times[i] < last or (i == 0 and times[i] > a + .3)): times[i] = None
        if times[i] is not None: last = times[i]
    times[0] = a
    pts = [(i, t) for i, t in enumerate(times) if t is not None] + [(n, b)]
    out = []
    for (i0, t0), (i1, t1) in zip(pts, pts[1:]):
        L = [len(words[j]) + 1 for j in range(i0, i1)]; acc = 0
        for j in range(i0, i1): out.append(round(t0 + (t1 - t0) * acc / sum(L), 3)); acc += L[j - i0]
    ws = [[w, t] for w, t in zip(words, out)]
    for i in range(len(ws) - 1):  # she said "didn't" on the recording
        if ws[i][0] == 'did' and ws[i + 1][0] == 'not': ws[i:i + 2] = [["didn't", ws[i][1]]]; break
    ws = [[{'Jun.': 'John.'}.get(w, w), t] for w, t in ws]  # the user calls him John
    text = ' '.join(w for w, _ in ws)
    lines.append({'scene': scene, 'text': text, 'start': a, 'end': b, 'who': '', 'words': ws})
scenes = []
for ln in lines:
    if not scenes or scenes[-1]['id'] != ln['scene']: scenes.append({'id': ln['scene'], 'start': 0 if not scenes else round(ln['start'] - .35, 3)})
for s, nx in zip(scenes, scenes[1:] + [{'start': total}]): s['end'] = nx['start']
tl = {'total': total, 'scenes': scenes, 'env': [round(float(v), 3) for v in env], 'lines': lines}
open('timeline.js', 'w').write('window.TL=' + json.dumps(tl) + ';\n')
def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000); return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
with open('../../out/school_ep01_roblox.srt', 'w') as f:
    for i, ln in enumerate(lines, 1): f.write(f"{i}\n{ts(ln['start'])} --> {ts(ln['end'] + .25)}\n{ln['text']}\n\n")
json.dump({'total': total, 'lines': []}, open(sys.argv[2].replace('anchors.json', 'timeline.json'), 'w'))
print('total', total)
for ln in lines: print(ln['start'], ln['end'], ' '.join(f"{w}@{t}" for w, t in ln['words'][:6]))

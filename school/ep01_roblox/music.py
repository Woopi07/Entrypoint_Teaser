"""Original emotional piano score for School Stories (80 BPM).
Moods change at given times: 'calm' (A minor-ish, soft piano), 'tense' (low pulse + heartbeat drum),
'sad' (sparse piano), 'hope' (rising major chords, strings), 'warm' (resolved, gentle).
Usage: build(seconds, [(t, mood), ...])"""
import numpy as np

SR = 44100
BPM = 80
BEAT = 60 / BPM
rng = np.random.default_rng(11)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def piano(m, dur=2.4, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    x = sum(a * np.sin(2 * np.pi * f * k * t * (1 + .0004 * k * k)) * np.exp(-t * (1.2 + k * .9)) for k, a in [(1, 1), (2, .45), (3, .22), (4, .1), (5, .05)])
    return x * np.minimum(1, t / .004) * vel


def strings(ms, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * hz(m) * t + .4 * np.sin(2 * np.pi * 5 * t) * .01) + .4 * np.sin(2 * np.pi * hz(m) * 1.004 * t) for m in ms) / len(ms)
    return x * np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / .8)


def thump():
    n = int(.4 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(40 + 50 * np.exp(-t / .04)) / SR) * np.minimum(1, t / .002) * np.exp(-t / .12)


def build(seconds, moods):
    N = int(seconds * SR); out = np.zeros(N)

    def add(s, t, g):
        i = int(t * SR)
        if 0 <= i < N:
            s = s[:N - i]; out[i:i + len(s)] += s * g

    def mood_at(t):
        m = 'calm'
        for t0, name in moods:
            if t >= t0: m = name
        return m
    # Am  F  C  G   (calm / sad),  Dm  Bb  F  E (tense),  C  G  Am  F -> F G C (hope / warm)
    prog = {'calm': [(57, [69, 72, 76]), (53, [69, 72, 77]), (48, [67, 72, 76]), (55, [67, 71, 74])],
            'sad': [(57, [69, 72, 76]), (53, [69, 72, 77]), (48, [67, 72, 76]), (52, [68, 71, 76])],
            'tense': [(50, [65, 69, 74]), (46, [65, 70, 74]), (53, [65, 69, 72]), (52, [64, 68, 71])],
            'hope': [(48, [67, 72, 76]), (55, [67, 71, 74]), (57, [69, 72, 76]), (53, [69, 72, 77])],
            'warm': [(53, [69, 72, 77]), (55, [67, 71, 74]), (48, [67, 72, 76]), (48, [67, 72, 76])]}
    t, bar = 0.0, 0
    while t < seconds:
        md = mood_at(t)
        root, ch = prog[md][bar % 4]
        bl = 4 * BEAT
        add(piano(root - 12, 3.5), t, .5)
        add(piano(root, 3.0), t, .25)
        if md in ('calm', 'sad', 'warm'):
            pat = [0, 1, 2, 1, 2, 1, 0, 1] if md != 'sad' else [0, 2, 1, 2]
            step = bl / len(pat)
            for e, k in enumerate(pat):
                add(piano(ch[k] + (12 if md == 'warm' and e == 6 else 0), 2.0, .8), t + e * step, .22 if md == 'sad' else .2)
        if md == 'tense':
            add(strings([m - 12 for m in ch], bl + .3), t, .25)
            for b in range(4):
                add(thump(), t + b * BEAT, .6); add(thump(), t + b * BEAT + .22, .35)  # heartbeat
            for e in range(8): add(piano(ch[0] + 12, .3, .5), t + e * BEAT / 2, .06)
        if md in ('hope', 'warm'):
            add(strings(ch + [ch[0] - 12], bl + .4), t, .3 if md == 'hope' else .22)
            for e, k in enumerate([0, 1, 2, 1, 2, 1, 2, 1]):
                add(piano(ch[k] + 12, 1.6, .7), t + e * bl / 8, .13)
            if md == 'hope':
                for b in range(4): add(thump(), t + b * BEAT, .35)
        t += bl; bar += 1
    out *= np.minimum(1, np.arange(N) / SR / 1.0) * np.minimum(1, (seconds - np.arange(N) / SR) / 2.0)
    return out / np.max(np.abs(out)) * .9

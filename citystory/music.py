"""Original background track for the city-story series: 123 BPM, E major, bouncy and curious,
with a tense minor turn for the cliffhanger. Usage: python3 music.py out.wav seconds [tension_start_s]"""
import sys
import numpy as np
import soundfile as sf

SR = 44100
BPM = 123
BEAT = 60 / BPM
rng = np.random.default_rng(3)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)


def marimba(m, dur=.45):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t / .04)) * env(n, .002, .16)


def pluck_bass(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t)
    return np.tanh(1.6 * x) * env(n, .004, dur * .55)


def pad(ms, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * hz(m) * t + .3 * np.sin(2 * np.pi * .3 * t)) + .5 * np.sin(2 * np.pi * hz(m) * 1.003 * t) for m in ms)
    return x / len(ms) * np.minimum(1, t / .4) * np.minimum(1, (dur - t) / .4)


def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-t / .03)) / SR) * env(n, .001, .14)


def snap():
    n = int(.12 * SR); x = rng.standard_normal(n)
    x = x - np.convolve(x, np.ones(8) / 8, 'same')
    return x * env(n, .0008, .03)


def hat():
    n = int(.05 * SR); x = rng.standard_normal(n); x = x - np.convolve(x, np.ones(3) / 3, 'same')
    return x * env(n, .0005, .012)


def build(seconds, tension=None):
    N = int(seconds * SR); out = np.zeros(N)

    def add(s, t, g):
        i = int(t * SR)
        if 0 <= i < N:
            s = s[:N - i]; out[i:i + len(s)] += s * g
    # E major: E  C#m  A  B ;  tension: Em  C  Am  B
    happy = [(40, [64, 68, 71]), (37, [61, 64, 68]), (33, [57, 61, 64]), (35, [59, 63, 66])]
    tense = [(40, [64, 67, 71]), (36, [60, 64, 67]), (33, [57, 60, 64]), (35, [59, 63, 66])]
    mel_h = [76, 75, 73, 71, 73, 75, 76, 80]
    t, bar = 0.0, 0
    while t < seconds:
        dark = tension is not None and t >= tension
        root, ch = (tense if dark else happy)[bar % 4]
        intro = t < 4 * BEAT * 2
        add(pad(ch, 4 * BEAT), t, .05)
        for b in range(4):
            tb = t + b * BEAT
            if not intro:
                add(kick(), tb, .55 if b % 2 == 0 else .35)
                if b % 2: add(snap(), tb, .28)
                add(hat(), tb + BEAT / 2, .12)
            add(pluck_bass(root - 12 + (7 if b == 3 else 0), BEAT * .9), tb, .32)
        # bouncy marimba line (eighths), follows the chord
        for e in range(8):
            m = ch[[0, 1, 2, 1, 2, 0, 1, 2][e]] + 12
            if not dark and bar % 4 == 3 and e >= 4: m = mel_h[e]
            add(marimba(m), t + e * BEAT / 2, .14 if e % 2 == 0 else .1)
        if dark:  # ticking clock for tension
            for e in range(8): add(hat(), t + e * BEAT / 2, .2)
        t += 4 * BEAT; bar += 1
    out *= np.minimum(1, np.arange(N) / SR / .5)[:N] * np.minimum(1, (seconds - np.arange(N) / SR) / 1.5)
    return out / np.max(np.abs(out)) * .9


if __name__ == '__main__':
    secs = float(sys.argv[2]); ten = float(sys.argv[3]) if len(sys.argv) > 3 else None
    sf.write(sys.argv[1], build(secs, ten), SR)

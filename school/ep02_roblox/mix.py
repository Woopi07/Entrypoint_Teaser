"""Audio for School Stories Ep 1: narration + character voices + original piano score (music.py) + SFX.
Usage: python3 mix.py timeline.json events.json out.wav"""
import json, sys, os
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from music import build, SR
tl = json.load(open(sys.argv[1])); ev = json.load(open(sys.argv[2])); DUR = tl['total']; N = int(DUR * SR)
rng = np.random.default_rng(5)
music = build(DUR, [tuple(m) for m in ev['moods']])
sfx = np.zeros(N)


def add(sig, t, g):
    i = int(t * SR)
    if 0 <= i < N:
        sig = sig[:N - i]; sfx[i:i + len(sig)] += sig * g


def env(n, a, d):
    tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)


def noise(d, dec):
    n = int(d * SR); return rng.standard_normal(n) * env(n, .001, dec)


def lp(x, k):
    return np.convolve(x, np.ones(k) / k, 'same')


def boom():
    n = int(2.0 * SR); tt = np.arange(n) / SR; f = 32 + 60 * np.exp(-tt / .15)
    return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .6)) + .4 * lp(noise(2.0, .4), 30)


def thud():
    n = int(.6 * SR); tt = np.arange(n) / SR; f = 55 + 120 * np.exp(-tt / .03)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .18) + .6 * lp(noise(.6, .06), 6)


def whoosh(d=.45):
    n = int(d * SR); x = lp(rng.standard_normal(n), 14); return x * np.sin(np.pi * np.arange(n) / n) ** 2 * 3


def pop():
    n = int(.14 * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * (500 + 1100 * tt / .14) * tt) * env(n, .002, .05)


def ping():
    n = int(.35 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1568 * tt) + .5 * np.sin(2 * np.pi * 2093 * tt)) * env(n, .002, .09)


def shutter():
    return np.concatenate([noise(.03, .006), np.zeros(int(.05 * SR)), noise(.04, .008)])


def sparkle():
    out = np.zeros(int(1.2 * SR))
    for k in range(8):
        n = int(.4 * SR); tt = np.arange(n) / SR; f = 1800 + 300 * k
        s = np.sin(2 * np.pi * f * tt) * env(n, .002, .08); i = int(k * .1 * SR); out[i:i + n] += s[:len(out) - i]
    return out


def ring():
    n = int(.9 * SR); tt = np.arange(n) / SR; gate = (np.sin(2 * np.pi * 18 * tt) > 0).astype(float)
    return (np.sin(2 * np.pi * 1180 * tt) + .6 * np.sin(2 * np.pi * 1480 * tt)) * gate * np.minimum(1, (.9 - tt) / .05) * .5


def car():
    n = int(2.2 * SR); tt = np.arange(n) / SR
    eng = np.sin(2 * np.pi * np.cumsum(38 + 10 * np.sin(tt * 3)) / SR) + .5 * lp(rng.standard_normal(n), 60)
    return eng * np.minimum(1, tt / .6) * np.minimum(1, (2.2 - tt) / .5)


def laugh(d=1.6, voices=6):
    """small crowd laughing: several 'ha-ha' voices (vowel formants, pulsed)"""
    n = int(d * SR); tt = np.arange(n) / SR; out = np.zeros(n)
    for v in range(voices):
        f0 = rng.uniform(170, 330); rate = rng.uniform(4.5, 6.5); ph = rng.uniform(0, 6)
        src = np.sign(np.sin(2 * np.pi * np.cumsum(f0 * (1 + .04 * np.sin(2 * np.pi * 2 * tt + ph))) / SR))
        src = lp(src, 3) + .3 * rng.standard_normal(n)
        y = np.zeros(n)
        for fm, bw in ((750, 18), (1150, 26)):  # crude band-pass via resonant filter
            r = np.exp(-np.pi * bw * 8 / SR); c = 2 * r * np.cos(2 * np.pi * fm / SR)
            yy = np.zeros(n); a1 = a2 = 0.0
            for i in range(n):
                a0 = src[i] + c * a1 - r * r * a2; yy[i] = a0; a2, a1 = a1, a0
            y += yy / np.max(np.abs(yy))
        gate = np.clip(np.sin(2 * np.pi * rate * tt + ph), 0, 1) ** 1.5
        out += y * gate * np.exp(-tt / (d * .8)) * rng.uniform(.6, 1)
    return out / np.max(np.abs(out))


def rain(d):
    n = int(d * SR); x = lp(rng.standard_normal(n), 4) - lp(rng.standard_normal(n), 40)
    drops = np.zeros(n); idx = rng.integers(0, n, int(d * 30)); drops[idx] = rng.uniform(.3, 1, len(idx))
    x = x * .35 + np.convolve(drops, np.exp(-np.arange(200) / 30), 'same') * .5
    return x * np.minimum(1, np.arange(n) / SR / 1.0) * np.minimum(1, (d - np.arange(n) / SR) / 1.0)


for t in ev['booms']: add(boom(), t, .8)
for t in ev['impacts']: add(thud(), t, 1.0)
for t in ev['whoosh']: add(whoosh(), t - .2, .35)
for t in ev['swaps']: add(whoosh(.5), t - .25, .22)
for t in ev['pops']: add(pop(), t, .35)
for t in ev['pings']: add(ping(), t, .25)
for t in ev['shutters']: add(shutter(), t, .5)
for t in ev['sparkle']: add(sparkle(), t, .3)
for t in ev['ring']:
    for k in range(2): add(ring(), t + k * 1.1, .3)
for t in ev['car']: add(car(), t, .35)
for t in ev['laughs']: add(laugh(), t, .32)
a, b = ev['rain']; add(rain(b - a), a, .22)

vo = np.zeros(N); duck = np.ones(N)
for ln in tl['lines']:
    x, sr = sf.read(ln['file'])
    if x.ndim > 1: x = x.mean(1)
    if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) / SR, np.arange(len(x)) / sr, x)
    x = x / (np.max(np.abs(x)) + 1e-9)          # every voice at the same level
    i = int(ln['start'] * SR); x = x[:N - i]; vo[i:i + len(x)] += x
    a0, b0 = max(0, i - int(.08 * SR)), min(N, i + len(x) + int(.15 * SR)); duck[a0:b0] = .35
duck = np.convolve(duck, np.ones(int(.12 * SR)) / int(.12 * SR), 'same')
mix = music * .5 * duck + vo * .9 + sfx / max(1e-9, np.abs(sfx).max()) * .55
fade = np.minimum(1, (DUR - np.arange(N) / SR) / 1.2); mix *= fade
mix = mix / np.abs(mix).max() * .95
sf.write(sys.argv[3], np.stack([mix, mix], 1), SR)
print('wrote', sys.argv[3], round(DUR, 1), 's')

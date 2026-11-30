"""Audio for City Story Day 1: narration + original music (music.py, tense from the blackout) + SFX.
Usage: python3 mix.py timeline.json events.json out.wav"""
import json, sys, os
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from music import build, SR
tl = json.load(open(sys.argv[1])); ev = json.load(open(sys.argv[2])); DUR = tl['total']; N = int(DUR * SR)
rng = np.random.default_rng(5)
dark = next((s['start'] for s in tl['scenes'] if s['id'] in ('dark', 'drones', 'twist')), tl['scenes'][1]['start'])
music = build(DUR, dark)
sfx = np.zeros(N)
def add(sig, t, g):
    i = int(t * SR)
    if 0 <= i < N: sig = sig[:N - i]; sfx[i:i + len(sig)] += sig * g
def env(n, a, d): tt = np.arange(n) / SR; return np.minimum(1, tt / a) * np.exp(-tt / d)
def noise(d, dec): n = int(d * SR); return rng.standard_normal(n) * env(n, .001, dec)
def boom():
    n = int(2.2 * SR); tt = np.arange(n) / SR; f = 30 + 70 * np.exp(-tt / .15)
    return np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .7)) + .6 * np.convolve(noise(2.2, .5), np.ones(30) / 30, 'same')
def impact():
    n = int(.8 * SR); tt = np.arange(n) / SR; f = 50 + 140 * np.exp(-tt / .04)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .25) + .5 * noise(.8, .08)
def ring():
    n = int(.8 * SR); tt = np.arange(n) / SR; gate = (np.sin(2 * np.pi * 20 * tt) > 0).astype(float)
    return (np.sin(2 * np.pi * 1320 * tt) + .6 * np.sin(2 * np.pi * 1760 * tt)) * gate * np.minimum(1, (.8 - tt) / .05) * .5
def whoosh(d=.5):
    n = int(d * SR); x = np.convolve(rng.standard_normal(n), np.ones(20) / 20, 'same'); return x * np.sin(np.pi * np.arange(n) / n) * 3
def pop():
    n = int(.15 * SR); tt = np.arange(n) / SR; return np.sin(2 * np.pi * (600 + 900 * tt / .15) * tt) * env(n, .002, .05)
def click(): return noise(.04, .004)
for t in ev.get('words', []): add(boom(), t, .9)
for t in ev.get('lands', []): add(impact(), t, .8)
for t0 in ev.get('rings', []):
    for k in range(2): add(ring(), t0 + k * 1.0, .35)
for t in ev.get('swaps', []): add(whoosh(), t - .25, .25)
for t in ev.get('pops', []): add(pop(), t, .4)
for t in ev.get('clicks', []): add(click(), t, .7)
vo = np.zeros(N); duck = np.ones(N)
for ln in tl['lines']:
    x, sr = sf.read(ln['file'])
    if x.ndim > 1: x = x.mean(1)
    if sr != SR: x = np.interp(np.arange(int(len(x) * SR / sr)) / SR, np.arange(len(x)) / sr, x)
    i = int(ln['start'] * SR); x = x[:N - i]; vo[i:i + len(x)] += x
    a, b = max(0, i - int(.08 * SR)), min(N, i + len(x) + int(.15 * SR)); duck[a:b] = .32
duck = np.convolve(duck, np.ones(int(.12 * SR)) / int(.12 * SR), 'same')
mix = music * .55 * duck + vo / max(1e-9, np.abs(vo).max()) * .95 + sfx / max(1e-9, np.abs(sfx).max()) * .5
fade = np.minimum(1, (DUR - np.arange(N) / SR) / 1.2); mix *= fade
mix = mix / np.abs(mix).max() * .95
sf.write(sys.argv[3], np.stack([mix, mix], 1), SR)
print('wrote', sys.argv[3], round(DUR, 1), 's')

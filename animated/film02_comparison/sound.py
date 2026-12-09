"""Soft bed + one subtle sound per on-screen action. Usage: python3 sound.py events.json out.wav"""
import json, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100; ev = json.load(open(sys.argv[1])); TOTAL = ev['total']; N = int(TOTAL * SR)
rng = np.random.default_rng(3); mus = np.zeros((N, 2)); sfx = np.zeros((N, 2))
T = lambda d: np.arange(int(d * SR)) / SR
filt = lambda x, k, f: sosfilt(butter(2, f, k, fs=SR, output='sos'), x)
note = lambda n: 440 * 2 ** ((n - 69) / 12)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def put(buf, t, x, g=1., pan=0.):
    i = int(t * SR); x = x[:max(0, N - i)]
    buf[i:i + len(x), 0] += x * g * (1 - pan) ** .5; buf[i:i + len(x), 1] += x * g * (1 + pan) ** .5
def bell(f, d=1.4):
    t = T(d); return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / dd) for m, a, dd in [(1, 1, .6), (2.0, .35, .35), (3.01, .18, .2), (4.2, .08, .12)]) * env(len(t), .002, 9)
def clink(seed, f0=2600):
    r = np.random.default_rng(seed); f = f0 * r.uniform(.85, 1.15); t = T(.35)
    return sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d) for m, a, d in [(1, 1, .09), (2.76, .5, .05), (5.4, .25, .03)]) * .3
def thud(f=90, d=.18): t = T(d + .1); return np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-t * 30)) / SR) * env(len(t), .002, d * .5)
def tick(f): t = T(.06); return np.sin(2 * np.pi * f * t) * env(len(t), .0005, .012) * .5
def pop(f=500): t = T(.12); return np.sin(2 * np.pi * np.cumsum(f + f * 1.8 * t / .12) / SR) * env(len(t), .001, .03)
# ---- slowed phonk bed (original) ----
BPM = 70; B = 60 / BPM; BAR = 4 * B
def kick(): t = T(.9); f = 45 + 110 * np.exp(-t * 22); return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 2.2) * env(len(t), .001, .35)
def b808(n, d): t = T(d); f = note(n) * (1 + .5 * np.exp(-t * 30)); return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 3) * env(len(t), .003, d * .6) * .7
def snare(): t = T(.4); x = filt(rng.standard_normal(len(t)), 'bandpass', [1500, 7000]) * env(len(t), .001, .09) + np.sin(2 * np.pi * 190 * t) * env(len(t), .001, .05) * .5; return x
def hat(o=False): t = T(.25 if o else .06); return filt(rng.standard_normal(len(t)), 'highpass', 7000) * env(len(t), .0005, .06 if o else .012)
def cowbell(n, d=.5):
    t = T(d); r = note(n) / note(73); x = sum(np.sign(np.sin(2 * np.pi * f * r * t)) for f in (540, 800))
    return filt(x, 'bandpass', [500 * r, 2600 * r]) * env(len(t), .001, .14) * .5
MEL = [73, 76, 73, 71, 73, 76, 78, 76, 73, 71, 69, 71, 73, 69, 68, 66]   # C#-minor phrase, 8ths
BASS = [37, 37, 33, 35]
nb = int(TOTAL / BAR) + 1
for b in range(nb):
    t0 = b * BAR; drop = t0 >= BAR * .99
    for i, n in enumerate(MEL): put(mus, t0 + i * B / 2, cowbell(n), .35 if drop else .22, -.35 if i % 2 else .35)
    if drop:
        put(mus, t0, kick(), .55); put(mus, t0 + 2.5 * B, kick(), .4); put(mus, t0 + 2 * B, snare(), .35); put(mus, t0 + 3.75 * B, kick(), .3)
        put(mus, t0, b808(BASS[b % 4], BAR * .9), .45)
        for i in range(8): put(mus, t0 + i * B / 2, hat(i == 7), .1, .4)
        if b % 2: [put(mus, t0 + 3 * B + j * B / 6, hat(), .07, .4) for j in range(6)]
mus = np.stack([filt(mus[:, c], 'lowpass', 7000) for c in range(2)], 1)
for c in ev['cues']:
    k, t0, n = c['k'], c['t'], c.get('n', 0)
    if k == 'pour':
        d = c['d']; m = int(d * 9)
        for i in range(m): put(sfx, t0 + i * d / m + rng.uniform(0, .04), clink(i + 50 * n, 3000), .13 * (1 - .3 * (i / m)), -.3 if n == 0 else .3)
    elif k == 'chime': put(sfx, t0, bell(note([84, 86, 88, 91, 93][n])) * .35 + bell(note([79, 81, 83, 86, 88][n])) * .2, .9)
    elif k == 'thump': put(sfx, t0, thud(140, .08), .25, .3); put(sfx, t0, clink(200 + n, 1800), .12, .3)
    elif k == 'seed': put(sfx, t0, filt(rng.standard_normal(int(.05 * SR)), 'bandpass', [2000, 6000]) * env(int(.05 * SR), .001, .01), .2, .3)
    elif k == 'grow': put(sfx, t0, pop(380 + n * 60), .18, .3)
    elif k == 'tick': put(sfx, t0, tick(900 + n * 45), .55)
    elif k == 'down': t = T(.5); put(sfx, t0, np.sin(2 * np.pi * np.cumsum(330 * (1 - .4 * t / .5)) / SR) * env(len(t), .01, .18), .22, -.3)
    elif k == 'block': put(sfx, t0, clink(300 + n, 2300), .35, .3); put(sfx, t0, thud(110 + 20 * n, .12), .3, .3)
    elif k == 'pop': put(sfx, t0, pop(600), .3)
    elif k == 'applause':
        d = c['d']; t = T(d); x = np.zeros(len(t))
        for j in range(int(d * 60)): i0 = int(rng.uniform(0, d - .05) * SR); x[i0:i0 + 600] += filt(rng.standard_normal(600), 'bandpass', [900, 5000]) * env(600, .0005, .006)
        put(sfx, t0, x * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .6), .35)
    elif k == 'burst':
        for j in range(14): put(sfx, t0 + j * .025 + rng.uniform(0, .02), clink(900 + j, 3200 + 80 * j), .14, rng.uniform(-.6, .6))
    elif k == 'creak':
        t = T(.7); f = 140 + 60 * np.sin(2 * np.pi * 3 * t); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * env(len(t), .05, .4); put(sfx, t0, filt(x, 'bandpass', [200, 1400]), .08)
    elif k == 'boom': put(sfx, t0, thud(55, .5), .8); put(sfx, t0, filt(rng.standard_normal(int(.6 * SR)), 'lowpass', 600) * env(int(.6 * SR), .005, .15), .3)
    elif k == 'snap': put(sfx, t0, thud(300, .04), .4); put(sfx, t0, tick(2500), .4)
    elif k == 'reel':
        for i in range(10): put(sfx, t0 + i * .05, tick(1800 + i * 40), .15)
    elif k == 'buzz': t = T(.35); put(sfx, t0, filt(np.sign(np.sin(2 * np.pi * 110 * t)), 'lowpass', 900) * env(len(t), .005, .15), .12)
    elif k == 'rise':
        t = T(.9); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [400, 3000]) * (t / .9) ** 2 * .5 + np.sin(2 * np.pi * np.cumsum(200 + 600 * t / .9) / SR) * (t / .9) * .12, .5)
    elif k == 'check': put(sfx, t0, bell(note(88 + 2 * n), .5), .18, .3)
    elif k == 'push':
        for i in range(int(c['d'] / .45)): put(sfx, t0 + i * .45, thud(60, .12), .25)
    elif k == 'yank': t = T(.25); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [300, 1500]) * env(len(t), .005, .07), .3, -.3)
    elif k == 'reveal2': put(sfx, t0, pop(300 + 40 * n), .2, .2)
    elif k == 'thud': put(sfx, t0, thud(70, .25), .45)
    elif k == 'climb':
        for i in range(int(c['d'] / .3)): put(sfx, t0 + i * .3, tick(700 + i * 30), .3, .3)
    elif k == 'knock': put(sfx, t0, thud(180, .05), .5, .3); put(sfx, t0, filt(rng.standard_normal(int(.03 * SR)), 'bandpass', [800, 3000]) * env(int(.03 * SR), .0005, .008), .2, .3)
    elif k == 'twang': t = T(.35); put(sfx, t0, np.sin(2 * np.pi * 180 * t) * env(len(t), .001, .08) * .6 + filt(rng.standard_normal(len(t)), 'bandpass', [1000, 4000]) * env(len(t), .001, .05) * .3, .35)
    elif k == 'thunk': put(sfx, t0, thud(220, .05), .45, .3)
    elif k == 'crack': t = T(.16); put(sfx, t0, filt(rng.standard_normal(len(t)), 'highpass', 1500) * env(len(t), .0005, .03) * .8 + thud(120, .06)[:len(t)] * .5, .3, -.2)
    elif k == 'domino': put(sfx, t0, thud(260 - 35 * n, .05 + .03 * n), .35); put(sfx, t0, tick(1400 - 150 * n), .3)
    elif k == 'typing':
        for i in range(int(c['d'] / .11)): put(sfx, t0 + i * .11 + rng.uniform(0, .03), tick(2200 + rng.uniform(-300, 300)), .12)
    elif k == 'click': put(sfx, t0, tick(1500), .5)
    elif k == 'skid': t = T(.3); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [1500, 5000]) * env(len(t), .005, .1), .15)
    elif k == 'fall': t = T(.6); put(sfx, t0, np.sin(2 * np.pi * np.cumsum(700 - 450 * t / .6) / SR) * env(len(t), .01, .25), .12, .4)
    elif k == 'leak':
        t = T(.5); x = filt(rng.standard_normal(len(t)), 'bandpass', [800, 4000]) * env(len(t), .005, .15); put(sfx, t0, x, .2); put(sfx, t0, pop(300 + 80 * n), .12)
    elif k == 'slide':
        t = T(1.2); f = (500 + 500 * t / 1.2) if c.get('up') else (900 - 500 * t / 1.2)
        put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [400, 2500]) * np.sin(np.pi * t / 1.2) ** 2 * .6 + np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 1.2) ** 2 * .05, .25)
    elif k == 'jump': t = T(.4); put(sfx, t0, np.sin(2 * np.pi * np.cumsum(500 - 300 * t / .4) / SR) * env(len(t), .01, .15), .2, -.3)
    elif k == 'clank': put(sfx, t0, thud(80, .15), .35, -.2); put(sfx, t0, clink(800 + n, 1400), .25, -.2)
    elif k == 'steps':
        for i in range(int(c['d'] / .19)): put(sfx, t0 + i * .19, thud(150, .03), .12, -.3)
    elif k == 'drip': put(sfx, t0, clink(900 + int(t0 * 10), 2800), .18, .3)
    elif k == 'reveal':
        t = T(1.2); put(sfx, t0, filt(rng.standard_normal(len(t)), 'lowpass', 600) * np.sin(np.pi * t / 1.2) ** 2 * .6 + np.sin(2 * np.pi * 55 * t) * np.sin(np.pi * t / 1.2) * .3, .35)
    elif k == 'rain':
        d = c['d']; t = T(d); x = filt(rng.standard_normal(len(t)), 'bandpass', [1200, 7000]) * np.minimum(1, t / .5) * np.minimum(1, (d - t) / .5) * .07
        put(sfx, t0, x, 1.0)
    elif k == 'thunder':
        t = T(2.2); x = filt(rng.standard_normal(len(t)), 'lowpass', 220) * (np.exp(-t / .7) * np.minimum(1, t / .03)) * 2.2
        put(sfx, t0, np.tanh(x), .6)
    elif k == 'toss2': put(sfx, t0 - .05, filt(rng.standard_normal(int(.12 * SR)), 'bandpass', [800, 3000]) * np.sin(np.pi * T(.12) / .12) ** 2, .12, -.3)
    elif k == 'chomp':
        t = T(.14); x = filt(rng.standard_normal(len(t)), 'lowpass', 900) * env(len(t), .002, .04) + np.sin(2 * np.pi * 120 * t) * env(len(t), .002, .05)
        put(sfx, t0, x, .4, .1)
    elif k == 'raise': put(sfx, t0, clink(600 + n, 2600 + 200 * n), .3, .3)
    elif k == 'house': t = T(.3); put(sfx, t0, np.sin(2 * np.pi * (400 - 60 * n) * t) * env(len(t), .005, .1), .18, .3)
    elif k == 'whoosh': t = T(.35); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [500, 2500]) * np.sin(np.pi * t / .35) ** 2, .15)
    elif k == 'roll':
        d = c['d']; t = T(d); n_ = filt(rng.standard_normal(len(t)), 'lowpass', 300) * (t / d) ** 1.5
        put(sfx, t0, n_ * np.minimum(1, (d - t) / .1 + .0) * 1.2, .5); put(sfx, t0 + d, thud(60, .3), .4)
    elif k == 'scoop': x = filt(rng.standard_normal(int(.18 * SR)), 'bandpass', [600, 3500]) * env(int(.18 * SR), .01, .05); put(sfx, t0, x, .25, .3)
    elif k == 'sand': x = filt(rng.standard_normal(int(.3 * SR)), 'bandpass', [1500, 6000]) * np.sin(np.pi * T(.3) / .3) ** 2; put(sfx, t0, x, .08, -.2)
    elif k == 'flow':
        d = c['d']; t = T(d); x = filt(rng.standard_normal(len(t)), 'bandpass', [400, 1800]) * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .4) * .05
        put(sfx, t0, x, 1.0)
    elif k == 'snip': t = T(.06); put(sfx, t0, (filt(rng.standard_normal(len(t)), 'highpass', 3000) * env(len(t), .0005, .01)) + tick(1800), .45)
    elif k == 'grab': put(sfx, t0, clink(77, 2400), .35, -.3)
    elif k == 'double':
        for j in range(2 ** (n + 1) // 2 if n else 1): put(sfx, t0 + j * .03, clink(400 + 10 * n + j, 2400 + 150 * n), .22, .3)
def verb(x, seed):
    r = np.random.default_rng(seed); t = T(1.6); ir = filt(r.standard_normal(len(t)) * np.exp(-t / .35), 'lowpass', 5000); ir /= np.sqrt((ir ** 2).sum())
    return x * .78 + np.stack([fftconvolve(x[:, c], np.roll(ir, 173 * c), 'full')[:len(x)] for c in range(2)], 1) * .3
# No background music: SFX only, over a very soft night-wind ambience.
tt = np.arange(N) / SR; amb = filt(rng.standard_normal(N), 'bandpass', [150, 900]) * (.6 + .4 * np.sin(2 * np.pi * .07 * tt)) * .012
mix = verb(sfx, 2) + np.stack([amb, np.roll(amb, 2000)], 1)
mix /= np.abs(mix).max(); mix *= .9; fo = int(.5 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix[:int(.2 * SR)] *= np.linspace(0, 1, int(.2 * SR))[:, None]
with wave.open(sys.argv[2], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', TOTAL)

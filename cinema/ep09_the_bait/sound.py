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
    elif k == 'pick':
        pan = [-.35, -.12, .12, .35][n]; gg = .22 if n == 3 else .14
        put(sfx, t0, clink(int(t0 * 97) + n, 1500 + 260 * n), gg, pan); put(sfx, t0, thud(170 + 15 * n, .04), gg * 1.2, pan)
        m = int(.16 * SR); put(sfx, t0 + .012, filt(rng.standard_normal(m), 'bandpass', [400, 3000]) * env(m, .002, .045), gg * .6, pan)
    elif k == 'stamp': put(sfx, t0, thud(85, .2), .55); put(sfx, t0, tick(520), .35)
    elif k == 'crowd':
        d = c['d']; t = T(d); lv = np.interp(t, c['tl'], c['lv'])
        base = filt(rng.standard_normal(len(t)), 'bandpass', [220, 2600]) * (1 + .3 * np.sin(2 * np.pi * .5 * t + 1) + .15 * np.sin(2 * np.pi * 1.9 * t))
        x = base * lv * .10
        for j in range(int(d * 40)):
            i0 = int(rng.uniform(0, d - .4) * SR); n_ = int(rng.uniform(.15, .4) * SR); f0 = rng.uniform(450, 1400)
            x[i0:i0 + n_] += filt(rng.standard_normal(n_), 'bandpass', [f0, f0 * 2.4]) * env(n_, .03, .1) * .07 * lv[i0]
        put(sfx, t0, x, 1.0, -.1); put(sfx, t0 + .013, x, .8, .2)
    elif k == 'breath':
        for j, (dt, f) in enumerate([(0, 500), (.42, 380)]):
            m = int(.32 * SR); put(sfx, t0 + dt, filt(rng.standard_normal(m), 'bandpass', [f, f * 3.5]) * np.sin(np.pi * np.arange(m) / m) ** 2, .16)
    elif k == 'heart': put(sfx, t0, thud(52, .16), .75); put(sfx, t0 + .13, thud(46, .14), .5)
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
    elif k == 'bounce': put(sfx, t0, thud(150, .07), .5, .1); put(sfx, t0, filt(rng.standard_normal(int(.04 * SR)), 'bandpass', [300, 1600]) * env(int(.04 * SR), .0005, .012), .25, .1)
    elif k == 'swish': t = T(.32); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [2000, 6500]) * np.sin(np.pi * t / .32) ** 1.5, .3, .2)
    elif k == 'buzzer': t = T(1.3); put(sfx, t0, filt(np.sign(np.sin(2 * np.pi * 220 * t)) + .5 * np.sign(np.sin(2 * np.pi * 331 * t)), 'lowpass', 1800) * np.minimum(1, t / .01) * np.minimum(1, (1.3 - t) / .1), .2)
    elif k == 'deep':
        d = c['d']; t = T(d); x = filt(rng.standard_normal(len(t)), 'lowpass', 220) * (.7 + .3 * np.sin(2 * np.pi * .13 * t)) * .5
        put(sfx, t0, x * np.minimum(1, t / .5), .5)
    elif k == 'dive': t = T(.6); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [200, 1400]) * env(len(t), .01, .2), .25, -.1)
    elif k == 'bubble': t = T(.07); f = 380 + 120 * n; put(sfx, t0, np.sin(2 * np.pi * np.cumsum(f + f * 2.2 * t / .07) / SR) * env(len(t), .001, .02), .12, .3 * ((n % 3) - 1))
    elif k == 'stroke': t = T(.45); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [150, 700 + 250 * n]) * np.sin(np.pi * t / .45) ** 2, .2, -.1)
    elif k == 'splash':
        t = T(.9); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [500, 5000]) * env(len(t), .005, .22), .55, .2); put(sfx, t0, thud(90, .2), .35)
    elif k == 'anvil':
        pan = [-.35, -.12, .12, .35][n]; gg = .2 if n == 3 else .12
        t = T(.6); f = 2100 + 180 * n + 60 * (int(t0 * 37) % 3)
        ring = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / dd) for m, a, dd in [(1, 1, .18), (2.4, .45, .09), (3.9, .2, .05)])
        put(sfx, t0, ring * .5, gg, pan); put(sfx, t0, thud(140, .05), gg, pan)
    elif k == 'hiss': t = T(1.4); put(sfx, t0, filt(rng.standard_normal(len(t)), 'highpass', 3000) * env(len(t), .01, .5), .2, -.3)
    elif k == 'forge':
        d = c['d']; t = T(d); x = filt(rng.standard_normal(len(t)), 'lowpass', 300) * .35
        cr = np.zeros(len(t)); idx = rng.integers(0, len(t) - 400, int(d * 9)); 
        for j in idx: cr[j:j + 300] += rng.standard_normal(300) * np.exp(-np.arange(300) / 40) * .5
        put(sfx, t0, (x + filt(cr, 'bandpass', [800, 4000])) * np.minimum(1, t / .5), .35)
    elif k == 'shing': t = T(1.6); f = 1800 * (1 + .35 * np.minimum(1, t / .25)); put(sfx, t0, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / .5) * .6 + bell(2600, 1.6)[:len(t)] * .5, .3, .2)
    elif k == 'strum':
        pan = [-.3, 0, .3][n]; gg = [.06, .07, .09][n]; out_ = np.zeros(int(.9 * SR))
        for j, f in enumerate([196, 247, 294, 392]):
            L = int(SR / f); buf = rng.uniform(-1, 1, L); y = np.zeros(int(.8 * SR))
            for q in range(len(y)): y[q] = buf[q % L]; buf[q % L] = .5 * (buf[q % L] + buf[(q + 1) % L]) * .996
            o = int(j * .012 * SR); out_[o:o + len(y)] += y
        put(sfx, t0, filt(out_, 'lowpass', 3500), gg, pan)
    elif k == 'bark':
        t = T(.17); f = np.cumsum(330 + 260 * np.sin(np.pi * np.minimum(1, t / .13)) + 20 * n) / SR; y = sum(np.sin(2 * np.pi * f * h) / h for h in (1, 2, 3, 4, 5)) + .5 * rng.standard_normal(len(t)); put(sfx, t0, filt(y, 'bandpass', [350, 2600]) * env(len(t), .008, .06), .28, .1)
    elif k == 'shuffle':  # one small shoe scrape in the line
        d = .16; t = T(d); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [900, 3200]) * np.sin(np.pi * t / d) ** 2, .05, float(rng.uniform(-.7, .7)))
    elif k == 'cloth': t = T(.28); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [1500, 5000]) * np.sin(np.pi * t / .28) ** 2, .1)
    elif k == 'blow': t = T(.5); put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [600, 2600]) * np.minimum(1, t / .06) * np.exp(-t / .16), .3, .2)
    elif k == 'snore':
        t = T(1.1); r = .5 + .5 * np.sign(np.sin(2 * np.pi * 24 * t)); put(sfx, t0, filt(rng.standard_normal(len(t)) * r, 'bandpass', [140, 700]) * np.sin(np.pi * t / 1.1) ** 2, .4, -.3)
    elif k == 'laugh':  # a small group laughing: short voiced 'ha' bursts shaped by vowel formants
        for v in range(4):
            r = np.random.default_rng(int(t0 * 100) + v); f0 = r.uniform(130, 290); st = r.uniform(0, .16); per = r.uniform(.15, .2)
            for h in range(4 + v % 3):
                t = T(.13); f = np.cumsum(f0 * (1.12 - .05 * h) * (1 + .08 * np.exp(-t * 25))) / SR; y = 2 * (f % 1) - 1 + .5 * rng.standard_normal(len(t))
                y = filt(y, 'bandpass', [620, 980]) + .6 * filt(y, 'bandpass', [1150, 1650]) + .2 * filt(y, 'bandpass', [2400, 3000]); put(sfx, t0 + st + h * per, y * env(len(t), .012, .05), .2 * c.get('g', 1) * (1 - .1 * h), (v - 1.5) * .35)
    elif k == 'belt':  # rollers and slats passing: filtered noise with a slow mechanical clack
        d = c['d']; t = T(d); fd = np.minimum(1, t / .15) * np.minimum(1, (d - t) / .15); g = c.get('g', 1)
        put(sfx, t0, filt(rng.standard_normal(len(t)), 'bandpass', [90, 420]) * fd * (.8 + .2 * np.sin(2 * np.pi * 2.6 * t)), .16 * g)
        for j in range(int(d / .385)): put(sfx, t0 + j * .385, filt(rng.standard_normal(int(.05 * SR)), 'bandpass', [500, 1900]) * env(int(.05 * SR), .001, .012), .2 * g, .3 * (-1) ** j)
    elif k == 'gasp':
        for v in range(5): t = T(.45); put(sfx, t0 + .05 * v, filt(rng.standard_normal(len(t)), 'bandpass', [700 + 200 * v, 2600 + 200 * v]) * np.sin(np.pi * t / .45) ** 2, .07, (v - 2) * .3)
    elif k == 'coin': put(sfx, t0, clink(int(t0 * 53), 3400), .3, .2); put(sfx, t0 + .05, clink(int(t0 * 59) + 1, 4100), .2, .2)
    elif k == 'wind':
        d = c['d']; t = T(d); x = filt(rng.standard_normal(len(t)), 'bandpass', [250, 1200]) * (.6 + .4 * np.sin(2 * np.pi * .5 * t)) * np.minimum(1, t / .6) * np.minimum(1, (d - t) / .6)
        put(sfx, t0, x, .12)
    elif k == 'horn':
        t = T(2.4); e = np.minimum(1, t / .15) * np.minimum(1, (2.4 - t) / .5); x = np.sign(np.sin(2 * np.pi * 73 * t)) * .5 + np.sign(np.sin(2 * np.pi * 110 * t)) * .4
        put(sfx, t0, filt(x, 'lowpass', 700) * e * .5, .45)
    elif k == 'engine':
        d = c['d']; t = T(d); b = 1 - np.abs(t / d - .45); f = 46 + 26 * b; ph = 2 * np.pi * np.cumsum(f) / SR; x = np.tanh(2 * (np.sin(ph) + .5 * np.sin(2 * ph + .4) + .3 * np.sin(3.01 * ph))) * (.8 + .2 * rng.standard_normal(len(t))) + .5 * filt(rng.standard_normal(len(t)), 'bandpass', [90, 900])
        put(sfx, t0, filt(x, 'lowpass', 900) * b ** 2 * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .25), .3)
    elif k == 'beep':
        for q, l in ((0, .1), (.17, .2)):
            t = T(l + .03); x = np.sign(np.sin(2 * np.pi * 415 * t)) * .5 + np.sign(np.sin(2 * np.pi * 523 * t)) * .4; put(sfx, t0 + q, filt(x, 'lowpass', 2200) * np.minimum(1, t / .008) * np.minimum(1, (l + .03 - t) / .03), .14)
    elif k == 'hum':
        d = c['d']; t = T(d); x = (np.sin(2 * np.pi * 62 * t) * .6 + np.sin(2 * np.pi * 124 * t) * .25) * (.8 + .2 * np.sin(2 * np.pi * 3 * t)) * np.minimum(1, t / .8) * np.minimum(1, (d - t) / .8)
        put(sfx, t0, x, .05)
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
mix = verb(sfx, 2)  # pure SFX, no bed
mix /= np.abs(mix).max(); mix *= .9; fo = int(.03 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix[:int(.03 * SR)] *= np.linspace(0, 1, int(.03 * SR))[:, None]
with wave.open(sys.argv[2], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', TOTAL)

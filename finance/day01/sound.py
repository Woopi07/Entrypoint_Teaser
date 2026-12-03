"""Sound design + original slow-phonk score for Finance Reels #1, locked to the scene's cue list.
Usage: python3 sound.py events.json out.wav"""
import json, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
ev = json.load(open(sys.argv[1])); TOTAL = ev['total']; S = ev['sections']
END, PAY, ROCK, CRUMB = S['end'], S['pay'], S['rock'], S['crumb']
N = int(TOTAL * SR)
rng = np.random.default_rng(7)
mus = np.zeros((N, 2)); sfx = np.zeros((N, 2))

def T(d): return np.arange(int(d * SR)) / SR
def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output='sos'), x)
def put(buf, t, x, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N or i + len(x) <= 0: return
    if i < 0: x = x[-i:]; i = 0
    x = x[:N - i]
    buf[i:i + len(x), 0] += x * gain * np.sqrt((1 - pan) / 2) * 1.414
    buf[i:i + len(x), 1] += x * gain * np.sqrt((1 + pan) / 2) * 1.414
def env(n, a=0.002, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
def reverb(x, dur=1.6, decay=0.45, wet=0.3, seed=1):
    r = np.random.default_rng(seed); t = T(dur)
    ir = r.standard_normal(len(t)) * np.exp(-t / decay); ir = filt(ir, 'lowpass', 6000)
    ir /= np.sqrt((ir ** 2).sum())
    out = np.stack([fftconvolve(x[:, c], ir if c == 0 else np.roll(ir, 211), 'full')[:len(x)] for c in range(2)], 1)
    return x * (1 - wet) + out * wet
def note(n): return 440 * 2 ** ((n - 69) / 12)

# ---------------- instruments ----------------
def kick(f0=110, f1=42, d=0.32):
    t = T(d + .1); f = f1 + (f0 - f1) * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .001, d * .55) + filt(rng.standard_normal(len(t)), 'highpass', 3000) * env(len(t), .0005, .006) * .3
def clap():
    t = T(.35); n = rng.standard_normal(len(t)); e = np.zeros(len(t))
    for o in (0, .011, .022): e += (t >= o) * np.exp(-np.clip(t - o, 0, None) / .012) * (t >= o)
    e += (t >= .03) * np.exp(-np.clip(t - .03, 0, None) / .11)
    return filt(n * e, 'bandpass', [900, 4200]) * .8
def hat(d=.04):
    t = T(d + .02); return filt(rng.standard_normal(len(t)), 'highpass', 7500) * env(len(t), .0005, d * .4)
def cowbell(f):   # phonk-style cowbell: two detuned squares, band-passed
    t = T(.42); x = np.sign(np.sin(2 * np.pi * f * t)) + np.sign(np.sin(2 * np.pi * f * 1.48 * t))
    return filt(x, 'bandpass', [f * .8, f * 3.2]) * env(len(t), .001, .11) * .5
def bass808(f, d):
    t = T(d); ph = 2 * np.pi * np.cumsum(f * (1 + .5 * np.exp(-t * 40))) / SR
    return np.tanh(1.6 * np.sin(ph)) * env(len(t), .003, d * .6) * .9

# ---------------- sfx ----------------
def coin(n, bright=1.0):
    r = np.random.default_rng(100 + n); f = r.uniform(2300, 3300); t = T(.45); x = 0
    for k, (m, a, d) in enumerate([(1, 1, .12), (2.76, .55, .07), (5.40, .3, .04), (1.5, .25, .09)]):
        x = x + a * np.sin(2 * np.pi * f * m * t + r.uniform(0, 6)) * np.exp(-t / (d * bright))
    tick = filt(r.standard_normal(len(t)), 'highpass', 4000) * env(len(t), .0003, .004)
    return (x * env(len(t), .0005, 1) + tick * .6) * .35
def glass(f):
    t = T(1.3); x = 0
    for m, a, d in [(1, 1, .5), (2.32, .45, .3), (4.25, .25, .18), (6.1, .12, .1)]:
        x = x + a * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d)
    return x * .3
def whoosh(d=.16, lo=600, hi=3500):
    t = T(d); n = rng.standard_normal(len(t)); sw = np.sin(np.pi * t / d) ** 2
    return (filt(n, 'bandpass', [lo, hi]) * sw) * .35
def rustle():
    t = T(.22); n = rng.standard_normal(len(t)); crack = (rng.random(len(t)) < .012) * rng.standard_normal(len(t)) * 6
    x = filt(n * .3 + crack, 'bandpass', [1500, 7000]) * env(len(t), .002, .07)
    th = np.sin(2 * np.pi * 95 * t) * env(len(t), .001, .05)
    return x * .5 + th * .5
def beep(f=1760, d=.07):
    t = T(d + .03); return np.sign(np.sin(2 * np.pi * f * t)) * (t < d) * .12 * env(len(t), .001, 1)
def kaching():
    x = np.zeros(int(1.6 * SR)); dr = filt(rng.standard_normal(int(.18 * SR)), 'bandpass', [400, 3000]) * env(int(.18 * SR), .001, .05)
    x[:len(dr)] += dr * .6
    for i, f in enumerate([2093, 2637]):
        g = glass(f) * 1.2; o = int((.07 + i * .08) * SR); x[o:o + len(g)] += g[:len(x) - o]
    return x
def sad():   # descending muted-trumpet "wah wah"
    out = np.zeros(int(2.0 * SR))
    for i, (n, d) in enumerate([(55, .32), (54, .32), (53, .32), (52, .9)]):
        t = T(d); f = note(n) * (1 + .012 * np.sin(2 * np.pi * 5.5 * t) * (t > .25))
        ph = 2 * np.pi * np.cumsum(f) / SR; saw = 2 * ((ph / (2 * np.pi)) % 1) - 1
        wah = filt(saw, 'lowpass', 900) * env(len(t), .03, d * .8)
        o = int(i * .34 * SR); out[o:o + len(wah)] += wah
    return out * .5
def shimmer():
    out = np.zeros(int(2.2 * SR))
    for i, n in enumerate([84, 88, 91, 96, 100, 103]):
        g = glass(note(n)) * .45; o = int(i * .055 * SR); out[o:o + len(g)] += g[:len(out) - o]
    return out
def riser(d):
    t = T(d); n = filt(rng.standard_normal(len(t)), 'highpass', 1200)
    tone = np.sin(2 * np.pi * np.cumsum(180 * 2 ** (t / d * 2)) / SR) * .25
    return (n * .25 + tone) * (t / d) ** 2
def rev_cymbal(d):
    t = T(d); n = filt(rng.standard_normal(len(t)), 'highpass', 5000); return n * (t / d) ** 3 * .6
def boom():
    t = T(2.0); f = 30 + 70 * np.exp(-t * 9)
    sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .001, .7)
    hit = filt(rng.standard_normal(len(t)), 'lowpass', 2500) * env(len(t), .001, .25)
    return np.tanh(sub * 1.4 + hit * .5)
def tick(m):
    t = T(.05); return np.sin(2 * np.pi * (1200 + m * 40) * t) * env(len(t), .0005, .008) * .25

# ---------------- soft lo-fi bed (quiet, simple) ----------------
BEAT = 60 / 80
def soft_kick(): return kick(90, 45, .25) * .6
chords = [(50, 57, 62, 65), (46, 53, 58, 62), (48, 55, 60, 64), (45, 52, 57, 60)]   # Dm Bb C Am
t_ = 0.0; bar = 0
while t_ < TOTAL:
    ch = chords[bar % 4]; d = 4 * BEAT; t = T(d)
    pad = sum(np.sin(2 * np.pi * note(n) * t) + .3 * np.sin(2 * np.pi * note(n) * 2.003 * t) for n in ch) * .035
    pad *= np.minimum(1, t / .3) * np.minimum(1, (d - t) / .3 + .2)
    put(mus, t_, filt(pad, 'lowpass', 1400))
    put(mus, t_, bass808(note(ch[0] - 12), d * .9), .22)
    if t_ > 2.0:                                  # light drums after the intro
        for q in range(4): put(mus, t_ + q * BEAT, soft_kick() if q in (0, 2) else filt(clap(), 'lowpass', 3000) * .5, .45)
        for e in range(8): put(mus, t_ + e * BEAT / 2, hat(.03), .05, -.3)
    t_ += d; bar += 1
# music gate: drop out at the emergency, dip under the payoff
gate = np.ones(N); tt = np.arange(N) / SR
gate = np.where((tt > ROCK - .5) & (tt < CRUMB + .4), .15, gate)
gate = np.where((tt > END) & (tt < PAY), .6, gate)
gate = np.convolve(gate, np.ones(4000) / 4000, 'same')
mus *= gate[:, None]
t = T(CRUMB + .4 - ROCK + .5); drone = np.sin(2 * np.pi * 55 * t) * .12 * np.sin(np.pi * t / t[-1])
put(mus, ROCK - .5, drone)

# ---------------- sfx: one sound per action, kept subtle ----------------
def pay():
    x = np.zeros(int(.6 * SR))
    for i in range(3):
        c = coin(300 + i * 17 + int(rng.integers(100))) * (.8 - i * .2); o = int(i * .045 * SR); x[o:o + len(c)] += c[:len(x) - o]
    return x
def fall(d=.45):
    t = T(d); return np.sin(2 * np.pi * np.cumsum(1400 * (1 - .55 * t / d)) / SR) * .08 * np.minimum(1, t / .1)
def impact():
    t = T(1.0); f = 38 + 60 * np.exp(-t * 14)
    return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .001, .3) * 1.5 + filt(rng.standard_normal(len(t)), 'lowpass', 1200) * env(len(t), .001, .08))
def clank():
    t = T(.6); x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, a, d in [(520, 1, .15), (1310, .6, .09), (2470, .4, .05)])
    rattle = filt(rng.standard_normal(len(t)), 'bandpass', [2000, 6000]) * (np.sin(2 * np.pi * 18 * t) > .3) * env(len(t), .01, .12) * .4
    return x * .35 + rattle + impact()[:len(t)] * .4
def crumble():
    t = T(.7); n = filt(rng.standard_normal(len(t)), 'bandpass', [150, 2500]); grains = (rng.random(len(t)) < .004) * rng.standard_normal(len(t)) * 4
    return (n * .4 + filt(grains, 'lowpass', 3000)) * env(len(t), .005, .22) * .6
def blip(f=330, d=.12):
    t = T(d); return np.sin(2 * np.pi * f * (1 - .25 * t / d) * t) * env(len(t), .002, .05) * .4
def down():
    t = T(1.1); return filt(np.sign(np.sin(2 * np.pi * np.cumsum(220 * (1 - .4 * t / 1.1)) / SR)), 'lowpass', 700) * env(len(t), .02, .45) * .18
def pop():
    t = T(.12); return np.sin(2 * np.pi * np.cumsum(500 + 900 * t / .12) / SR) * env(len(t), .001, .03) * .5

SP, SV = -.25, .25
for c in ev['cues']:
    k, t0 = c['k'], c['t']
    if k == 'pay': put(sfx, t0, pay(), .32)
    elif k == 'toss': put(sfx, t0 - .05, whoosh(.13, 800, 3000), .22, SP)
    elif k == 'bag': put(sfx, t0, rustle(), .32, SP)
    elif k == 'jar':
        n = c['n']; f = note(79 + [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 12, 14, 16, 19][n])
        put(sfx, t0, glass(f), .38 if n < 12 else .55, SV)
    elif k == 'fall': put(sfx, t0, fall(), 1)
    elif k == 'impact': put(sfx, t0, impact(), .9)
    elif k == 'drain': put(sfx, t0, coin(700 + c['n']), .3, SV)
    elif k == 'chain': put(sfx, t0, clank(), .7, SP)
    elif k == 'crumble': put(sfx, t0, crumble(), .6)
    elif k == 'debt': put(sfx, t0, blip(300 - c['n'] * 25), .5, SP)
    elif k == 'down': put(sfx, t0, down(), .8, SP)
    elif k == 'shimmer': put(sfx, t0, shimmer(), .45, SV)
    elif k == 'boom': put(sfx, t0, impact(), .55)
    elif k == 'pop': put(sfx, t0, pop(), .6)

mus = reverb(mus, 1.4, .3, .2, 2); sfx = reverb(sfx, 1.4, .3, .2, 3)
mix = mus * .55 + sfx
mix = np.tanh(mix / np.abs(mix).max() * 1.2); mix /= np.abs(mix).max(); mix *= .89
fo = int(.4 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix[:int(.3 * SR)] *= np.linspace(0, 1, int(.3 * SR))[:, None]
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[2], TOTAL)

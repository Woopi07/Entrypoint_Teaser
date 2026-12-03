"""Sound design + original slow-phonk score for Finance Reels #1, locked to the scene's cue list.
Usage: python3 sound.py events.json out.wav"""
import json, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
ev = json.load(open(sys.argv[1])); TOTAL = ev['total']; BEAT = ev['beat']
M0, END, PAY = ev['m0'], ev['end'], ev['pay']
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

# ---------------- score: D minor slow phonk, 92.3 BPM ----------------
STEP = BEAT / 4
bell = [62, 0, 65, 0, 69, 0, 67, 65, 62, 0, 60, 0, 62, 0, 0, 57]    # 16 steps = 1 bar
roots = [38, 38, 34, 36]                                           # D D Bb C
def groove(t0, bars, gain=1.0, kick_only=False):
    for b in range(bars):
        bt = t0 + b * 4 * BEAT
        for s in range(16):
            ts = bt + s * STEP + (STEP * .12 if s % 2 else 0)   # light swing
            if s in (0, 7, 10): put(mus, ts, kick(), .95 * gain)
            if kick_only: continue
            if s in (4, 12): put(mus, ts, clap(), .55 * gain, .1)
            put(mus, ts, hat(.03 if s % 2 else .05), (.16 if s % 4 == 2 else .09) * gain, -.35)
            if bell[s]: put(mus, ts, cowbell(note(bell[s] + (5 if b % 4 == 2 else 0))), .5 * gain, .3)
        for q in range(4):
            if q in (0, 2): put(mus, bt + q * BEAT, bass808(note(roots[(b * 2 + q // 2) % 4]), BEAT * 1.9), .55 * gain)

# intro: low pad + riser into the drop
t = T(M0); pad = sum(np.sin(2 * np.pi * note(n) * t) for n in (50, 57, 62)) * .06 * np.minimum(1, t / .4)
put(mus, 0, filt(pad, 'lowpass', 900))
put(mus, 0, riser(M0), .55)
groove(M0, 2); groove(M0 + 8 * BEAT, 1)          # 12 beats = 12 months
# tape-stop at END: slow down the last 0.4s of the groove by resampling
i0 = int(END * SR); seg = mus[i0 - int(.45 * SR):i0].copy()
idx = np.cumsum(np.linspace(1, .05, len(seg))); idx = idx[idx < len(seg) - 1].astype(int)
stop = seg[idx] * np.linspace(1, 0, len(idx))[:, None]
mus[i0 - len(seg):] *= 0; mus[i0 - len(seg):i0 - len(seg) + len(stop)] += stop
# soft pad under the reflection beat
t = T(PAY - END); pad2 = sum(np.sin(2 * np.pi * note(n) * t) for n in (50, 53, 57)) * .05 * np.sin(np.pi * t / (PAY - END))
put(mus, END, filt(pad2, 'lowpass', 1200))
# final drop after PAY
groove(PAY, 1, 1.0)

# ---------------- sfx from cues ----------------
SP, SV = -.25, .25
for c in ev['cues']:
    k, t0 = c['k'], c['t']
    if k == 'coin': put(sfx, t0, coin(c['n']), .55 * c.get('v', .5) / .5 * .6, (SP if c['n'] % 2 else SV) * .6)
    elif k == 'whoosh': put(sfx, t0 - .06, whoosh(), .5, SP)
    elif k == 'bagcoin': put(sfx, t0, rustle(), .55, SP); put(sfx, t0, coin(500 + c['n'], .6), .25, SP)
    elif k == 'register': put(sfx, t0, beep(), .8, SP); put(sfx, t0 + .09, beep(2350, .05), .6, SP)
    elif k == 'jar':
        f = note([79, 81, 84, 86, 88, 91, 93, 96, 98, 100, 103, 105][c['m']])   # pitch climbs as the jar fills
        put(sfx, t0, glass(f), .55, SV); put(sfx, t0, coin(900 + c['m']), .35, SV)
    elif k == 'tick': put(sfx, t0, tick(c['m']), .5)
    elif k == 'sad': put(sfx, t0, sad(), .75, SP)
    elif k == 'shimmer': put(sfx, t0, shimmer(), .7, SV)
    elif k == 'kaching': put(sfx, t0, kaching(), .6, SV)
    elif k == 'riser': pass
    elif k == 'reverse': put(sfx, t0, rev_cymbal(.9), .7)
    elif k == 'boom': put(sfx, t0, boom(), 1.0)

mus = reverb(mus, 1.2, .25, .18, 2); sfx = reverb(sfx, 1.8, .4, .28, 3)
# sidechain-ish duck of music on key sfx moments
duck = np.ones(N)
for c in ev['cues']:
    if c['k'] in ('jar', 'sad', 'shimmer', 'kaching', 'boom'):
        i = int(c['t'] * SR); L = int(.35 * SR); duck[i:i + L] = np.minimum(duck[i:i + L], .6 + .4 * np.linspace(0, 1, len(duck[i:i + L])))
mix = mus * duck[:, None] * .8 + sfx * 1.0
mix = np.tanh(mix / np.abs(mix).max() * 1.3) ; mix /= np.abs(mix).max(); mix *= .89
fo = int(.35 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]; mix[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))[:, None]
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print('wrote', sys.argv[2], TOTAL)

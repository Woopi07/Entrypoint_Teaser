"""Audio for the voice-over cut: the user's background music (looped with crossfades) + SFX, no narration
(the user lays their own voice-over on top). Usage: python3 mix_bgm.py bgm.wav events.json total_seconds out.wav [voice.wav]
With voice.wav, also writes a preview mix with the voice-over under it."""
import json, sys, os
import numpy as np, soundfile as sf
sys.argv += [] ; bgm_p, ev_p, dur, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
SR = 44100
src = open('mix.py').read()
src = src[:src.index("tl = json.load")] + "tl={'total':%r}; ev=json.load(open(%r)); DUR=tl['total']; N=int(DUR*SR)\nrng=np.random.default_rng(5)\nsfx=np.zeros(N)\n" % (dur, ev_p) + src[src.index("def add("):src.index("vo = np.zeros")]
src = src.replace("from music import build, SR", "SR=44100")
g = {'__file__': os.path.abspath('mix.py')}; exec(src, g); sfx = g['sfx']; N = len(sfx)
b, sr = sf.read(bgm_p); b = b.mean(1) if b.ndim > 1 else b
xf = int(.6 * SR); music = np.zeros(N + len(b)); pos = 0; ramp = np.linspace(0, 1, xf)
while pos < N:
    seg = b.copy()
    if pos > 0: seg[:xf] *= ramp; music[pos:pos + xf] *= ramp[::-1]
    music[pos:pos + len(seg)] += seg; pos += len(b) - xf
music = music[:N] / (np.abs(music[:N]).max() + 1e-9)
mix = music * .55 + sfx / max(1e-9, np.abs(sfx).max()) * .5
fade = np.minimum(1, np.arange(N) / SR / .4) * np.minimum(1, (dur - np.arange(N) / SR) / 1.5); mix *= fade
mix = mix / np.abs(mix).max() * .9
sf.write(out, np.stack([mix, mix], 1), SR)
if len(sys.argv) > 5 and os.path.exists(sys.argv[5]):
    v, _ = sf.read(sys.argv[5]); v = v.mean(1) if v.ndim > 1 else v; v = np.pad(v, (0, max(0, N - len(v))))[:N]
    p = mix * .45 + v / np.abs(v).max() * .95; p = p / np.abs(p).max() * .95
    sf.write(out.replace('.wav', '_preview.wav'), np.stack([p, p], 1), SR)
print('wrote', out, dur)

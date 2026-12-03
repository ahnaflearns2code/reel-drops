"""Soft SFX bed for Case Files #006 (no music: music is an ElevenLabs acoustic track mixed in the composition,
per the 2026-12-02 sound rule). Writes bed.wav."""
import json, math
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
D = 45.7
N = int(SR * D)
rng = np.random.default_rng(7)
WORDS = json.load(open('words.json'))


def W_at(word, n=1):
    c = 0
    for w, s, e in WORDS:
        if w == word:
            c += 1
            if c == n:
                return s
    raise KeyError(word)


GUESS_B = W_at('Thirty-five') - 0.02


def env(n, a, d):
    e = np.ones(n)
    na = max(1, int(a * SR))
    e[:na] = np.linspace(0, 1, na)
    e *= np.exp(-np.arange(n) / (d * SR))
    return e


def lp(x, f):
    return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)


def hp(x, f):
    return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)


def bp(x, f1, f2):
    return sosfilt(butter(2, [f1, f2], 'band', fs=SR, output='sos'), x)


L = np.zeros(N)
R = np.zeros(N)


def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR)
    if i >= N:
        return
    sig = sig[: N - i] * gain
    L[i:i + len(sig)] += sig * (1 - max(0, pan))
    R[i:i + len(sig)] += sig * (1 + min(0, pan))


# ---------------------------------------------------------------- SFX
def whoosh(dur=0.45, up=True):
    n = int(dur * SR)
    x = rng.standard_normal(n)
    p = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    lo = bp(x, 250, 1200)
    hi = bp(x, 1500, 7000)
    e = np.sin(np.linspace(0, math.pi, n)) ** 2
    return (lo * (1 - p) + hi * p) * e * 0.9


def boom(dur=1.0, f0=60):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = f0 * (1 + 1.5 * np.exp(-tt * 18))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * env(n, 0.002, 0.35)
    s += lp(rng.standard_normal(n), 1200) * env(n, 0.001, 0.05) * 0.6
    return np.tanh(s * 1.6) * 0.9


def thud(dur=0.35):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * (110 * (1 + np.exp(-tt * 30))) * tt) * env(n, 0.001, 0.08)
    s += lp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.03) * 0.8
    return s * 0.9


def pop(f=900):
    n = int(0.12 * SR)
    tt = np.arange(n) / SR
    return np.sin(2 * np.pi * f * (1 + 0.6 * np.exp(-tt * 40)) * tt) * env(n, 0.001, 0.03) * 0.6


def tick():
    n = int(0.03 * SR)
    return hp(rng.standard_normal(n), 3000) * env(n, 0.0005, 0.006) * 0.5


def bell(freqs=(1318, 1760, 2637), dur=1.2):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt) * (0.6 ** i) for i, f in enumerate(freqs))
    return s * env(n, 0.002, 0.35) * 0.35


def cha_ching():
    s = np.zeros(int(1.3 * SR))
    c = hp(rng.standard_normal(int(0.08 * SR)), 2500) * env(int(0.08 * SR), 0.001, 0.02) * 0.6
    s[:len(c)] += c
    b = bell((2093, 2637, 3136))
    s[int(0.09 * SR):int(0.09 * SR) + len(b)] += b[: len(s) - int(0.09 * SR)]
    return s


def riser(dur=1.2):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = 200 + 900 * (tt / dur) ** 2
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3
    s += bp(rng.standard_normal(n), 1500, 6000) * (tt / dur) ** 2 * 0.5
    return s * (tt / dur) ** 1.5


def scratch():
    n = int(0.5 * SR)
    x = rng.standard_normal(n)
    tt = np.arange(n) / SR
    m = np.sin(2 * np.pi * 7 * tt) * 0.5 + 0.5
    out = bp(x, 600, 3000) * m
    tone = np.sin(2 * np.pi * np.cumsum(400 + 900 * m) / SR) * 0.3
    return (out + tone) * env(n, 0.005, 0.25) * 0.8


def ring_burst():
    n = int(0.9 * SR)
    tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * 440 * tt) + np.sin(2 * np.pi * 480 * tt)) * 0.25
    s *= (np.sin(2 * np.pi * 20 * tt) > 0) * 1.0
    return s * np.minimum(1, (n - np.arange(n)) / (0.02 * SR))


def siren(dur=2.0):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = 700 + 350 * np.sin(2 * np.pi * 1.6 * tt)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.12
    return lp(s, 3000) * np.minimum(1, tt / 0.2) * np.minimum(1, (dur - tt) / 0.4)


def flutter(dur=1.2):
    n = int(dur * SR)
    out = np.zeros(n)
    for k in range(18):
        i = rng.integers(0, n - 2000)
        c = bp(rng.standard_normal(1600), 2000, 7000) * env(1600, 0.001, 0.01)
        out[i:i + 1600] += c * 0.35
    return out


def clank():
    n = int(0.9 * SR)
    tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((523, 0.5), (1187, 0.35), (2417, 0.2), (311, 0.4)))
    s *= env(n, 0.001, 0.18)
    s += hp(rng.standard_normal(n), 2000) * env(n, 0.0005, 0.02) * 0.6
    return s * 0.7


def buzzer():
    n = int(0.45 * SR)
    tt = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * 110 * tt)) * 0.15 + np.sign(np.sin(2 * np.pi * 116 * tt)) * 0.15
    return lp(s, 1800) * np.minimum(1, (n - np.arange(n)) / (0.05 * SR))


_boom, _riser, _buzzer, _siren, _scratch = boom, riser, buzzer, siren, scratch
boom = lambda *a, **k: lp(_boom(*a, **k), 2500) * 0.4
riser = lambda *a, **k: lp(_riser(*a, **k), 4000) * 0.35
buzzer = lambda *a, **k: lp(_buzzer(*a, **k), 1200) * 0.4
siren = lambda *a, **k: lp(_siren(*a, **k), 2000) * 0.35
scratch = lambda *a, **k: _scratch(*a, **k) * 0.5


def horn(dur=1.6):
    """distant ship horn: low soft tone, filtered"""
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * 98 * tt) + 0.5 * np.sin(2 * np.pi * 147 * tt) + 0.25 * np.sin(2 * np.pi * 196 * tt)
    e = np.minimum(1, tt / 0.15) * np.minimum(1, (dur - tt) / 0.5)
    return lp(s * e, 900) * 0.25


def sizzle(dur=1.2):
    n = int(dur * SR)
    return bp(rng.standard_normal(n), 3000, 7000) * env(n, 0.05, 0.6) * 0.18


def paper(dur=0.5):
    n = int(dur * SR)
    return bp(rng.standard_normal(n), 1500, 5000) * np.sin(np.linspace(0, math.pi, n)) * 0.35


def snip():
    n = int(0.12 * SR)
    return hp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.015) * 0.9


def beep(f=1800, dur=0.1):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    return lp(np.sin(2 * np.pi * f * tt), 3000) * np.minimum(1, (n - np.arange(n)) / (0.01 * SR)) * 0.15


def waves(dur):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    return lp(rng.standard_normal(n), 600) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * tt)) * 0.12


cuts = [7.6, 21.75, 28.8, 37.5]  # soft whooshes on the big beat changes only
for c in cuts:
    add(lp(whoosh(0.4), 5000), c - 0.2, 0.3, pan=rng.uniform(-0.3, 0.3))

add(waves(2.8), 0.0, 0.8)
# OPENING 0-5s at full strength (2026-12-03 opening-energy rule): unsoftened impacts, ka-ching, scratch into the 2nd jolt
add(_boom(1.4, 50), 0.0, 0.7)
add(cha_ching(), 0.05, 0.9)
add(horn(1.6), 0.4, 0.7)
add(_boom(1.0, 60), W_at('U.S.'), 0.55)
add(thud(), W_at('U.S.'), 1.0)
add(cha_ching(), W_at('U.S.') + 0.05, 0.6)
add(_scratch(), 2.55, 0.9)
add(whoosh(0.4), 2.62, 0.6)
add(_boom(1.6, 45), W_at('steak'), 0.85)
add(thud(), W_at('steak'), 1.0)
add(sizzle(1.6), W_at('steak') + 0.05, 1.0)
add(flutter(2.0), 2.8, 0.9)
add(cha_ching(), W_at('dinners.'), 0.8)
add(thud(), W_at('dinners.'), 0.9)
add(pop(900), W_at('Leonard'), 0.6)
add(thud(), W_at('Fat'), 0.8)
for k in range(5):
    add(pop(700 + k * 120), 7.8 + k * 0.35, 0.45)
add(pop(1100), W_at('refueled'), 0.4)
add(flutter(1.0), W_at('cash,'), 0.6)
add(pop(900), W_at('hotels,') - 0.05, 0.5)
add(sizzle(1.0), W_at('Kobe'), 0.7)
add(paper(0.9), 14.85, 0.7)
add(thud(), W_at('schedules.') - 0.2, 0.7)
for i, w in enumerate(('Fuel,', 'tugboats,', 'sewage.')):
    for k in range(10):
        add(tick(), W_at(w) + k * 0.06, 0.55)
    add(cha_ching(), W_at(w) + 0.65, 0.35)
add(thud(), W_at('padded'), 0.8)
add(pop(1000), 21.85, 0.6)
add(riser(1.0), GUESS_B - 1.0, 0.5)
for k in range(28):
    add(tick(), GUESS_B + k * 0.04, 0.7)
add(boom(1.6, 42), GUESS_B, 0.8)
add(cha_ching(), GUESS_B + 1.2, 0.8)
add(flutter(1.5), GUESS_B, 0.7)
add(boom(1.4, 45), W_at('Busted'), 0.85)
add(siren(1.9), W_at('Busted'), 0.45)
add(thud(), W_at('deal'), 0.8)
add(clank(), W_at('waited'), 0.3)
add(scratch(), 28.8, 0.8)
for k in range(6):
    add(beep(), 31.1 + k * 0.33, 1.0)
add(snip(), W_at('cut') + 0.1, 1.0)
add(clank(), W_at('cut') + 0.6, 0.5)
add(buzzer(), W_at('cut') + 0.2, 0.5)
add(lp(whoosh(0.6, up=False), 4000), W_at('vanished.'), 0.45)
add(thud(), W_at('Caught'), 0.9)
add(pop(1100), 36.3, 0.5)
add(horn(1.5), 37.6, 0.35)
add(thud(), W_at('prisoner'), 0.8)
add(clank(), W_at('Fifteen'), 0.9)
add(thud(), W_at('Fifteen'), 0.8)
add(thud(), W_at('bargain.'), 0.7)
add(pop(900), 43.98, 0.6)
add(bell((1046, 1318, 1568), 1.5), 44.03, 0.4)
# twist at full strength too
add(_boom(1.2, 50), W_at('prisoner'), 0.5)

L = lp(L, 7500)
R = lp(R, 7500)
mix = np.stack([L, R], axis=1)
fade = int(0.6 * SR)
mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
peak = np.max(np.abs(mix))
mix = np.tanh(mix / max(peak, 1e-9) * 1.2) / np.tanh(1.2) * 0.35  # peak ~ -9 dBFS, soft
wavfile.write('bed.wav', SR, (mix * 32767).astype(np.int16))
print('peak', peak, 'rms', float(np.sqrt(np.mean(mix ** 2))))

"""Synthesised SFX + music bed for Case Files #005 (no samples). Writes bed.wav."""
import json, math
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
D = 48.9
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


GUESS_B = W_at('twenty-one') - 0.02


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


cuts = [4.08, 6.7, 9.6, 14.5, 17.8, 22.2, 24.4, 27.6, 31.3, 35.6, 38.6, 42.45, 47.35]
for c in cuts:
    add(whoosh(0.4), c - 0.2, 0.55, pan=rng.uniform(-0.3, 0.3))

add(boom(1.4, 50), 0.0, 0.85)
add(pop(700), 0.05, 0.6)
add(pop(1200), W_at('finger...') - 0.1, 0.9)
add(thud(), W_at('finger...'), 0.8)
add(scratch(), 1.95, 0.45)
add(thud(), W_at("Wendy's"), 0.7)
add(boom(1.2, 48), W_at('millions.'), 0.8)
add(cha_ching(), W_at('millions.') + 0.1, 0.6)
add(flutter(1.5), 4.1, 0.6)
add(thud(), 7.0, 0.8)
add(pop(900), W_at('2005,'), 0.6)
add(pop(1100), W_at('Anna'), 0.6)
add(whoosh(0.5), W_at('found') - 0.1, 0.4)
for k in range(3):
    add(pop(800 + k * 200), W_at('worldwide.') - 0.1 + k * 0.18, 0.6)
add(buzzer(), W_at('crash.'), 0.55)
add(boom(1.0, 55), W_at('crash.'), 0.6)
add(thud(), W_at('shifts.'), 0.8)
for k in range(3):
    add(tick(), W_at('kitchen,') + k * 0.05, 0.8)
add(clank(), W_at('kitchen,'), 0.35)
add(clank(), W_at('supplier...'), 0.35)
add(clank(), 20.7, 0.35)
add(buzzer(), W_at('nothing.'), 0.6)
add(thud(), W_at('nothing.'), 0.9)
add(scratch(), 22.2, 0.8)
for k in range(12):
    add(pop(500 + k * 35), W_at('dozen') - 0.3 + k * 0.09, 0.35)
add(thud(), W_at('dozen') + 0.8, 0.6)
add(riser(0.9), W_at('Police') - 0.7, 0.5)
add(boom(1.4, 45), W_at('arrest'), 0.85)
add(siren(2.2), W_at('arrest'), 0.5)
add(clank(), W_at('Nine'), 0.9)
add(thud(), W_at('Nine'), 0.8)
for k in range(3):
    add(thud(), 31.5 + k * 0.25, 0.5)
add(riser(1.1), GUESS_B - 1.1, 0.6)
for k in range(28):
    add(tick(), GUESS_B + k * 0.04, 0.7)
add(boom(1.6, 42), GUESS_B, 0.8)
add(cha_ching(), GUESS_B + 1.1, 0.8)
add(flutter(1.5), GUESS_B, 0.7)
add(scratch(), W_at('Honestly?'), 0.5)
add(thud(), W_at('cheap.'), 0.9)
add(pop(600), W_at('cheap.'), 0.5)
add(riser(1.0), W_at('finger?') - 0.4, 0.4)
add(thud(), W_at('finger?') + 0.3, 0.6)
add(pop(1000), W_at('Her'), 0.5)
add(pop(1200), W_at('coworker...'), 0.6)
add(clank(), W_at('accident...'), 0.7)
add(thud(), W_at('accident...'), 0.7)
add(whoosh(0.6, up=False), W_at('handed'), 0.4)
add(riser(0.8), W_at('fifty-dollar') - 0.8, 0.5)
add(boom(2.2, 38), W_at('fifty-dollar'), 1.0)
add(cha_ching(), W_at('fifty-dollar') + 0.2, 0.7)
add(thud(), W_at('debt.') + 0.25, 0.8)
add(pop(900), 47.4, 0.6)
add(bell((1046, 1318, 1568), 1.5), 47.45, 0.4)

# ---------------------------------------------------------------- music
BPM = 92
beat = 60 / BPM
music = np.zeros(N)


def kick():
    n = int(0.35 * SR)
    tt = np.arange(n) / SR
    return np.sin(2 * np.pi * (50 * (1 + 2.5 * np.exp(-tt * 35))) * tt) * env(n, 0.001, 0.12)


def clap():
    n = int(0.25 * SR)
    return bp(rng.standard_normal(n), 900, 4000) * env(n, 0.001, 0.06) * 0.6


def hat():
    n = int(0.06 * SR)
    return hp(rng.standard_normal(n), 7000) * env(n, 0.0005, 0.015) * 0.35


def pluck(f, dur=0.35):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * tt) + 0.4 * np.sin(4 * np.pi * f * tt) + 0.2 * np.sin(6 * np.pi * f * tt))
    return lp(s * env(n, 0.002, 0.12), 3000) * 0.3


def bass(f, dur):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)
    e = np.minimum(1, tt / 0.01) * np.minimum(1, (dur - tt) / 0.05)
    return lp(s * e, 600) * 0.45


def madd(sig, t, g=1.0):
    i = int(t * SR)
    if 0 <= i < N:
        s = sig[: N - i]
        music[i:i + len(s)] += s * g


A2, C3, D3, E2, F2, G2 = 110.0, 130.81, 146.83, 82.41, 87.31, 98.0
minor_bass = [A2, A2, C3, E2]
major_bass = [F2, G2, A2, C3]
mel_min = [440, 523.25, 659.25, 587.33, 523.25, 440, 392, 440]
mel_maj = [523.25, 659.25, 783.99, 659.25, 587.33, 659.25, 783.99, 880]


def section(t0, t1, mode='min', drums=True, hats2=False, melody=True, gain=1.0):
    b = 0
    t = t0
    while t < t1 - 1e-6:
        bar_pos = b % 4
        if drums:
            if bar_pos in (0, 2):
                madd(kick(), t, 0.9 * gain)
            if bar_pos in (1, 3):
                madd(clap(), t, 0.7 * gain)
            for h in range(4 if hats2 else 2):
                madd(hat(), t + h * beat / (4 if hats2 else 2), gain)
        bl = (minor_bass if mode == 'min' else major_bass)[(b // 4) % 4]
        madd(bass(bl, beat * 0.9), t, gain)
        if melody:
            mel = mel_min if mode == 'min' else mel_maj
            madd(pluck(mel[b % 8]), t + beat / 2, 0.8 * gain)
        b += 1
        t += beat


section(0.0, 4.08, 'min', drums=True, gain=0.9)
section(4.08, 22.2, 'min', drums=True, gain=1.0)
section(24.4, 31.3, 'min', drums=True, hats2=True, gain=1.0)
section(31.3, 35.6, 'maj', drums=True, gain=0.9)
section(35.6, 38.6, 'maj', drums=False, gain=0.8)
section(38.6, 47.35, 'min', drums=True, hats2=True, gain=1.0)
section(47.35, D, 'maj', drums=False, gain=0.8)
# low drone under the whisper beat
n = int((24.4 - 22.2) * SR)
tt = np.arange(n) / SR
drone = (np.sin(2 * np.pi * 55 * tt) + 0.5 * np.sin(2 * np.pi * 82.4 * tt)) * np.minimum(1, tt / 0.3) * 0.25
madd(drone, 22.2)
# duck music under speech
ducker = np.ones(N)
for w, s, e in WORDS:
    ducker[int(max(0, s - 0.08) * SR):int((e + 0.12) * SR)] = 0.45
k = int(0.08 * SR)
ducker = np.convolve(ducker, np.ones(k) / k, mode='same')
music *= ducker * 0.32

L += music
R += music
mix = np.stack([L, R], axis=1)
# fade the very end, soft limit
fade = int(0.6 * SR)
mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
peak = np.max(np.abs(mix))
mix = np.tanh(mix / max(peak, 1e-9) * 1.4) / np.tanh(1.4) * 0.5  # peak ~ -6 dBFS
wavfile.write('bed.wav', SR, (mix * 32767).astype(np.int16))
print('peak', peak, 'rms', float(np.sqrt(np.mean(mix ** 2))))

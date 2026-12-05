"""Soft SFX bed for Case Files #007 v2 (2026-12-04 re-cut: hair dryer = two ~1s ducked accents only, whole bed ducked under the voice) (no music: music is an ElevenLabs acoustic track mixed in the composition,
per the 2026-12-02 sound rule). Writes bed.wav."""
import json, math
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
D = 42.6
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


GUESS_B = W_at('Allegedly,') - 0.05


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




def hair_dryer_snd(dur, gain=1.0):
    """motor whine (~170 Hz + harmonics, slight wobble) + broadband airflow"""
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = 172 * (1 + 0.006 * np.sin(2 * np.pi * 5.3 * tt))
    ph = 2 * np.pi * np.cumsum(f) / SR
    motor = sum(np.sin(ph * k) * a for k, a in ((1, 0.35), (2, 0.22), (3, 0.12), (5, 0.06), (7, 0.03)))
    air = bp(rng.standard_normal(n), 400, 6500) * 0.55 + lp(rng.standard_normal(n), 300) * 0.25
    e = np.minimum(1, tt / 0.04) * np.minimum(1, (dur - tt) / 0.15)
    return (motor * 0.6 + air) * e * 0.55 * gain


def click():
    n = int(0.05 * SR)
    return bp(rng.standard_normal(n), 1500, 6000) * env(n, 0.0005, 0.008) * 0.8


def bass_hit(dur=1.6):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = np.sin(2 * np.pi * 42 * (1 + 0.8 * np.exp(-tt * 10)) * tt) * env(n, 0.003, 0.6)
    s += lp(rng.standard_normal(n), 900) * env(n, 0.002, 0.12) * 0.35
    return np.tanh(s * 1.4) * 0.9


def rattle(dur=0.7):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    m = (np.sin(2 * np.pi * 28 * tt) > 0.3) * 1.0
    return bp(rng.standard_normal(n), 800, 4000) * m * np.sin(np.linspace(0, math.pi, n)) * 0.4


def peel(dur=0.6):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    crack = (rng.random(n) > 0.985) * rng.standard_normal(n)
    return hp(crack, 2000) * np.sin(np.linspace(0, math.pi, n)) * 0.7


t0 = 0.0
DRYER_GAIN = 0.32   # SOUND FEEDBACK rule (Ahnaf 2026-12-04): short accent, under the voice, max twice
# OPENING 0-5s: one short dryer whirr (1.0s), flashlight click, impacts, ka-ching
add(hair_dryer_snd(1.0), 0.0, DRYER_GAIN, pan=-0.2)
add(click(), 0.0, 0.7, pan=0.4)
add(_boom(1.4, 50), 0.0, 0.55)
for k in range(26):
    add(tick(), 0.05 + k * 0.1, 0.4)          # counter racing
add(peel(1.0), 1.25, 0.8)
add(whoosh(0.4), 1.05, 0.6)
add(thud(), W_at('billion'), 0.9)
add(cha_ching(), W_at('chips.'), 0.85)
add(_boom(1.0, 55), W_at('chips.'), 0.55)
add(whoosh(0.35), 3.1, 0.55)
add(thud(), W_at('One'), 1.0)
add(_boom(1.4, 48), W_at('One'), 0.65)
# ban: chips slide, wall slams, BANNED stamp
add(lp(whoosh(0.4), 5000), 5.0, 0.35)
for k in range(6):
    add(pop(700 + k * 80), 5.3 + k * 0.28, 0.3)
add(clank(), W_at('China') - 0.1, 0.6)
add(_boom(1.2, 50), W_at('China') - 0.1, 0.6)
add(thud(), W_at('banned.'), 1.0)
# prosecutors: paper slap
add(lp(whoosh(0.4), 5000), 8.85, 0.3)
add(paper(0.4), 9.0, 0.7)
add(pop(900), W_at('Super'), 0.45)
# sneak route
add(lp(whoosh(0.4), 5000), 11.45, 0.3)
for k in range(4):
    add(pop(700 + k * 120), 11.7 + k * 0.4, 0.3)
add(thud(), W_at('anyway,'), 0.8)
add(boom(1.2, 50), W_at('anyway,'), 0.7)
add(pop(1100), W_at('packed'), 0.5)
# audit: door rattles up, guess flash, riser into the reveal
add(rattle(0.8), 14.85, 0.7)
add(pop(1000), GUESS_B - 0.6, 0.55)
add(riser(0.8), GUESS_B - 0.8, 0.45)
add(_boom(1.6, 42), GUESS_B, 0.7)
add(thud(), GUESS_B, 0.9)
add(thud(), W_at('thousands'), 0.7)
add(clank(), W_at('fake'), 0.4)
add(thud(), W_at('servers...'), 0.8)
# the swap: second and last dryer accent (1.0s), sticker peel, REC beeps
add(hair_dryer_snd(1.0), W_at('hair', 2) - 0.1, DRYER_GAIN, pan=-0.3)
add(peel(0.7), W_at('move') - 0.1, 0.8)
add(whoosh(0.5), W_at('move'), 0.45)
for k in range(3):
    add(beep(1500, 0.08), 20.8 + k * 1.0, 0.7)
add(thud(), W_at('fakes.'), 0.9)
# charges
add(paper(0.4), 24.15, 0.7)
add(clank(), W_at('charged.'), 0.55)
add(thud(), W_at('charged.'), 1.0)
add(pop(900), W_at('One', 2), 0.5)
# opinion: paper flutter only (no dryer), scandal hit
add(flutter(3.0), 28.2, 0.5)
add(thud(), W_at('scandal.'), 0.9)
# twist: Jensen walk-in bass hit, mic-drop on "no evidence", timeline pop
add(lp(whoosh(0.9), 3000), W_at('And') - 0.3, 0.45)
add(bass_hit(2.0), W_at('And'), 0.9)
add(thud(), W_at('"no'), 0.9)
add(bass_hit(1.4), W_at('"no'), 0.7)
add(_boom(1.4, 46), W_at('diverted.'), 0.7)
add(pop(1300), W_at('diverted.'), 0.5)
# share line: phone pops, send swoosh
add(pop(1200), W_at('Send') - 0.1, 0.55)
add(pop(1500), W_at('AI.'), 0.45)
add(lp(whoosh(0.4), 6000), 40.1, 0.35)
# tease + cover
add(pop(900), 40.45, 0.55)
add(bell((1046, 1318, 1568), 1.5), 40.5, 0.35)
add(thud(), 42.0, 0.55)

# duck the whole bed under the narration (voice always clearly on top)
duck = np.ones(N)
for w, s_, e_ in WORDS:
    duck[int(max(0, s_ - 0.04) * SR):int((e_ + 0.1) * SR)] = 0.55
k_ = int(0.06 * SR)
duck = np.convolve(duck, np.ones(k_) / k_, mode='same')
L *= duck
R *= duck

L = lp(L, 7500)
R = lp(R, 7500)
mix = np.stack([L, R], axis=1)
fade = int(0.4 * SR)
mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
peak = np.max(np.abs(mix))
mix = np.tanh(mix / max(peak, 1e-9) * 1.2) / np.tanh(1.2) * 0.35  # peak ~ -9 dBFS, soft
wavfile.write('bed.wav', SR, (mix * 32767).astype(np.int16))
print('peak', peak, 'rms', float(np.sqrt(np.mean(mix ** 2))))

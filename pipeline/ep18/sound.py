"""Soft SFX bed for Case Files #018 (no music: music is an ElevenLabs acoustic track mixed in the composition,
per the 2026-12-02 sound rule). Writes bed.wav."""
import json, math
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
import os
_W = json.load(open('words.json'))
D = round(_W[-1][2] + 0.1 + 1.5 + 0.6, 1)
N = int(SR * D)
rng = np.random.default_rng(7)
WORDS = _W


def W_at(word, n=1):
    c = 0
    for w, s, e in WORDS:
        if w == word:
            c += 1
            if c == n:
                return s
    raise KeyError(word)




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



def coins(dur=0.8):
    out = np.zeros(int(dur * SR))
    for k in range(10):
        i = int(rng.uniform(0, dur - 0.15) * SR)
        b = bell((rng.uniform(2500, 4200), rng.uniform(5000, 6500)), 0.15) * 0.5
        out[i:i + len(b)] += b[: len(out) - i]
    return out


def stamp_hit():
    return thud() * 0.9



def printer(dur=0.9):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    chug = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 14 * tt))
    x = bp(rng.standard_normal(n), 300, 2400) * chug * env(n, 0.01, 0.6) * 0.5
    return x


def mail_send():
    w = lp(whoosh(0.35), 4000) * 0.6
    b = bell((1568, 2093), 0.45)
    out = np.zeros(int(0.65 * SR))
    out[:len(w)] += w[:len(out)]
    i = int(0.2 * SR)
    out[i:i + len(b)] += b[:len(out) - i]
    return out



def typing(dur=1.0):
    out = np.zeros(int(dur * SR))
    t_ = 0.0
    while t_ < dur - 0.05:
        c = tick() * rng.uniform(0.6, 1.0)
        i = int(t_ * SR)
        out[i:i + len(c)] += c[:len(out) - i]
        t_ += rng.uniform(0.05, 0.11)
    return bp(out, 800, 6000) * 1.4


def glitch(dur=0.5):
    n = int(dur * SR)
    x = bp(rng.standard_normal(n), 1200, 5000)
    gate = (np.sin(2 * np.pi * 23 * np.arange(n) / SR) > 0.3) * 1.0
    return x * gate * env(n, 0.005, 0.3) * 0.4


def glug(dur=1.2):
    """thick liquid pour: low gurgle bubbles (story accent, short)"""
    out = np.zeros(int(dur * SR))
    t_ = 0.0
    while t_ < dur - 0.12:
        n = int(0.09 * SR)
        tt = np.arange(n) / SR
        f0 = rng.uniform(180, 320)
        b = np.sin(2 * np.pi * f0 * (1 + 2.5 * tt / 0.09) * tt) * env(n, 0.003, 0.03)
        i = int(t_ * SR)
        out[i:i + n] += b[:len(out) - i] * rng.uniform(0.5, 1.0)
        t_ += rng.uniform(0.07, 0.15)
    out += lp(rng.standard_normal(len(out)), 900) * 0.15
    e = np.minimum(1, np.arange(len(out)) / (0.05 * SR)) * np.minimum(1, (len(out) - np.arange(len(out))) / (0.25 * SR))
    return lp(out * e, 2500) * 0.8


def knock():
    """two hollow knocks on an empty steel drum (story accent, ~0.6s)"""
    out = np.zeros(int(0.65 * SR))
    for k, t0 in enumerate((0.0, 0.22)):
        n = int(0.4 * SR)
        tt = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((140, 0.8), (233, 0.5), (377, 0.3), (612, 0.15)))
        s *= env(n, 0.001, 0.12)
        s += lp(rng.standard_normal(n), 1800) * env(n, 0.0005, 0.015) * 0.7
        i = int(t0 * SR)
        out[i:i + n] += s[:len(out) - i]
    return out * 0.8


def splash(dur=0.6):
    n = int(dur * SR)
    return bp(rng.standard_normal(n), 400, 4000) * env(n, 0.01, 0.15) * 0.6


def rain(dur=1.2):
    n = int(dur * SR)
    x = bp(rng.standard_normal(n), 800, 6000) * 0.5
    drops = np.zeros(n)
    for i in rng.integers(0, n - 200, 120):
        drops[i:i + 120] += np.exp(-np.arange(120) / 25) * rng.uniform(0.3, 1.0)
    e = np.ones(n)
    a = int(0.15 * SR)
    e[:a] = np.linspace(0, 1, a)
    e[-a:] = np.linspace(1, 0, a)
    return (x + bp(drops, 1500, 5000)) * e


def crackle(dur=1.2):
    n = int(dur * SR)
    x = lp(rng.standard_normal(n), 900) * 0.6
    pops = np.zeros(n)
    for i in rng.integers(0, n - 400, 60):
        pops[i:i + 400] += np.exp(-np.arange(400) / 60) * rng.uniform(-1, 1)
    e = np.ones(n)
    a = int(0.1 * SR)
    e[:a] = np.linspace(0, 1, a)
    e[-int(0.3 * SR):] = np.linspace(1, 0, int(0.3 * SR))
    return (x + bp(pops, 1000, 6000)) * e


def engine(dur=1.0, f0=32, f1=58):
    """diesel engine rev (story accent, short)"""
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = f0 + (f1 - f0) * (tt / dur) ** 0.7
    ph = 2 * np.pi * np.cumsum(f) / SR
    am = 0.55 + 0.45 * np.sign(np.sin(ph))
    x = lp(rng.standard_normal(n), 700) * am
    x += np.sin(ph * 2) * 0.25
    e = np.minimum(1, tt / 0.06) * np.minimum(1, (dur - tt) / 0.25)
    return x * e * 0.8


def sputter(dur=1.0):
    """diesel clatter + puffs of smoke (story accent, short)"""
    out = np.zeros(int(dur * SR))
    t_ = 0.0
    while t_ < dur - 0.1:
        p = lp(rng.standard_normal(int(0.07 * SR)), 900) * env(int(0.07 * SR), 0.002, 0.03)
        i = int(t_ * SR)
        out[i:i + len(p)] += p[:len(out) - i]
        t_ += rng.uniform(0.06, 0.12)
    hiss = bp(rng.standard_normal(len(out)), 800, 3000) * np.linspace(0.3, 0, len(out)) * 0.3
    return out + hiss


def van_door(dur=0.8):
    """cargo-van door slam: metallic thunk + short rattle (story accent, short)"""
    n = int(dur * SR)
    tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * tt) * a for f, a in ((95, 0.9), (180, 0.5), (410, 0.25), (930, 0.12)))
    s *= env(n, 0.001, 0.12)
    s += lp(rng.standard_normal(n), 2500) * env(n, 0.0005, 0.03) * 0.8
    rat = bp(rng.standard_normal(n), 1500, 5000) * (np.sin(2 * np.pi * 28 * tt) > 0.6) * env(n, 0.05, 0.2) * 0.25
    return (s + rat) * 0.8


def fryer(dur=1.0):
    """deep-fryer sizzle (story accent, short)"""
    n = int(dur * SR)
    x = bp(rng.standard_normal(n), 2500, 7000) * 0.6
    pops = np.zeros(n)
    for i in rng.integers(0, n - 300, 70):
        pops[i:i + 300] += np.exp(-np.arange(300) / 40) * rng.uniform(-1, 1)
    e = np.minimum(1, np.arange(n) / (0.04 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.3 * SR))
    return (x + hp(pops, 1500) * 0.8) * e


def tape_rip(dur=0.6):
    """packing-tape rip off a cardboard box (story accent, short)"""
    n = int(dur * SR)
    x = bp(rng.standard_normal(n), 1200, 6000)
    am = 0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 38 * np.arange(n) / SR))
    e = np.minimum(1, np.arange(n) / (0.01 * SR)) * np.minimum(1, (n - np.arange(n)) / (0.15 * SR))
    return x * am * e * 0.8


B = lambda w, n=1: W_at(w, n)
cuts = [B('Kayricka'), B('So'), B('Then'), B('The')]
for c in cuts:
    add(lp(whoosh(0.4), 5000), c - 0.3, 0.3, pan=rng.uniform(-0.3, 0.3))

# OPENING 0-5s. STRAIGHT opener (Test 3 arm B reel 2): the $9.4M check rips out of a box mountain (story accent 1:
# 0.6s packing-tape rip, 0.3 gain, ducked), PAID stamp on "stole", ka-ching + cash on "million", FAKE stamp on "Amazon."
add(tape_rip(0.6), 0.0, 0.3)                                  # story accent 1 (0.6s)
add(boom(1.2, 55), 0.0, 0.9)                                  # full-strength hit on frame 1
add(stamp_hit(), B('stole'), 0.9)                             # PAID
add(cha_ching(), B('million') + 0.05, 0.7)
add(coins(0.8), B('million') + 0.1, 0.4)
add(stamp_hit(), B('Amazon.') - 0.05, 0.9)                    # FAKE
add(scratch(), B('Using') - 0.35, 0.7)                        # tape-stop into the second jolt
add(riser(0.9), B('exist!') - 0.9, 0.4)
add(boom(1.6, 45), B('exist!'), 1.0)                          # second jolt, full strength
add(stamp_hit(), B('exist!') + 0.05, 0.9)                     # THEY DIDN'T EXIST
add(glitch(0.5), B("didn't"), 0.3)

# story
add(pop(700), B('Kayricka'), 0.5)
add(pop(900), B('managed'), 0.4)
for i in range(3):
    add(beep(1600, 0.08), B('approve') + i * 0.5, 0.25)       # approve button taps
add(pop(1100), B('invented'), 0.5)
add(pop(1300), B('invented') + 0.3, 0.4)
add(paper(0.5), B('Fake'), 0.4)
for i in range(4):
    add(stamp_hit(), B('approved') + i * 0.22, 0.6)           # APPROVED x4
add(coins(0.8), B('paid.'), 0.4)                              # story accent 2: cash pouring (0.8s)
add(cha_ching(), B('million.'), 0.7)
add(pop(900), B('house.'), 0.5)
add(lp(whoosh(0.5), 4000), B('Lamborghini.') - 0.2, 0.5)
add(engine(0.8), B('Lamborghini.'), 0.3)                      # short engine rev accent
add(lp(whoosh(0.5), 4000), B('Porsche.') - 0.2, 0.5)
add(boom(1.2, 48), B('caught.'), 1.0)                         # CAUGHT, full strength
add(stamp_hit(), B('caught.') + 0.05, 1.0)
add(thud(), B('Sixteen'), 1.0)                                # gavel
add(clank(), B('prison.'), 0.5)
add(pop(800), B('Honestly?') + 0.05, 0.6)
add(pop(1000), B("Apple's"), 0.4)
add(riser(1.0), B('The') - 0.9, 0.3)
add(mail_send(), B('dropped.'), 0.5)
add(boom(1.4, 48), B('forged'), 1.0)                          # twist hit, full strength
add(stamp_hit(), B('forged') + 0.05, 1.0)
add(thud(), B('year.'), 0.8)
add(pop(1200), B('Send') + 0.3, 0.5)
tA = _W[-1][2] + 0.1
add(pop(900), tA + 0.03, 0.6)
add(bell((1046, 1318, 1568), 1.2), tA + 0.08, 0.35)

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
print('D', D, 'peak', peak)

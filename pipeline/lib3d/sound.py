"""Soft SFX bed for Case Files #018 (no music: music is an ElevenLabs acoustic track mixed in the composition,
per the 2026-12-02 sound rule). Writes bed.wav."""
import json, math
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
import os
import sys
EP=sys.argv[1]
_W = json.load(open(f'w{EP}.json'))
exec(open(f's{EP}.py').read().split('#---')[0])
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
def shuffle(dur, n):  # card flutter: many short paper flicks
    out_ = np.zeros(int(dur * SR))
    for k in range(n):
        m = int(rng.uniform(.012, .035) * SR); i = int(rng.uniform(0, dur - .05) * SR)
        out_[i:i + m] += bp(rng.standard_normal(m), 1800, 6500) * env(m, .001, .008) * rng.uniform(.3, 1)
    e = np.minimum(1, np.arange(len(out_)) / (.02 * SR)) * np.minimum(1, (len(out_) - np.arange(len(out_))) / (.2 * SR))
    return out_ * e
def wind(dur):
    n = int(dur * SR); tt = np.arange(n) / SR
    return bp(rng.standard_normal(n), 300, 1100) * (.6 + .4 * np.sin(2 * np.pi * 1.3 * tt)) * np.sin(np.linspace(0, math.pi, n)) * .5
def skid():
    n = int(.55 * SR); tt = np.arange(n) / SR
    return bp(rng.standard_normal(n), 900, 2300) * (.7 + .3 * np.sin(2 * np.pi * 31 * tt)) * np.sin(np.linspace(0, math.pi, n)) ** .6 * .6
def fwd(s, n_): return s[:n_]

def phone(d=.9): return ring_burst()*.5
def door(): return van_door(.8)
def gavel_hit():
    n=int(.5*SR);tt=np.arange(n)/SR
    x=sum(np.sin(2*np.pi*f*tt)*a for f,a in((210,.8),(430,.5),(790,.3)))*env(n,.0008,.06)+lp(rng.standard_normal(n),3500)*env(n,.0004,.012)
    return x*.9
def crowd(dur=1.2):
    n=int(dur*SR);tt=np.arange(n)/SR
    return bp(rng.standard_normal(n),350,1800)*(.7+.3*np.sin(2*np.pi*3.1*tt))*np.sin(np.linspace(0,math.pi,n))*.6
def whip(t,g=.3): add(lp(whoosh(.34),5200),t-.2,g,pan=rng.uniform(-.4,.4))
def slam(t,g=1): add(boom(1.3,48),t,g); add(stamp_hit(),t,.8*g)
def cash(t,g=.6): add(cha_ching(),t,g); add(shuffle(.8,40),t,.45*g/.6)
exec(open(f's{EP}.py').read().split('#---')[1])
duck = np.ones(N)
for w_, s_, e_ in WORDS:
    duck[int(max(0, s_ - .04) * SR):int((e_ + .1) * SR)] = .55
k_ = int(.06 * SR); duck = np.convolve(duck, np.ones(k_) / k_, mode='same')
L = lp(L * duck, 8500); R = lp(R * duck, 8500)
ir = np.exp(-np.arange(int(.35 * SR)) / (.07 * SR)) * rng.standard_normal(int(.35 * SR)); ir = lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
from scipy.signal import fftconvolve
L = L + .13 * fftconvolve(L, ir)[:N]; R = R + .13 * fftconvolve(R, ir[::-1])[:N]   # light room so hits sit together
mix = np.stack([L, R], 1); f_ = int(.3 * SR); mix[-f_:] *= np.linspace(1, 0, f_)[:, None]
peak = np.percentile(np.abs(mix), 99.95)
mix = np.tanh(mix / peak * 1.1) / np.tanh(1.1) * .36
wavfile.write(f'bed{EP}.wav', SR, (mix * 32767).astype(np.int16))
rms = [float(np.sqrt((mix[int(i * SR):int((i + 1) * SR)] ** 2).mean())) for i in range(int(D))]
print('peak', np.abs(mix).max(), 'rms/s', [round(20 * math.log10(r + 1e-9)) for r in rms])

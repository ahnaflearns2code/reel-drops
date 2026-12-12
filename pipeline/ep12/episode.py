"""Case Files #012 - The Great Canadian Maple Syrup Heist ($18M of syrup swapped for water). Renders video (no audio)."""
import json, math, random, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cairo
from toon import *

FPS = 30
_wf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')
WORDS = json.load(open(_wf))
VO_END = WORDS[-1][2]
TEASE_A = VO_END + 0.1
D = round(TEASE_A + 1.5 + 0.6, 1)

KEY = {'stole', 'eighteen', 'million', 'dollars...', 'maple', 'syrup.', 'barrels', 'water.', 'Quebec', 'giant',
       'reserve,', 'steady.', 'Richard', "Vallières'", 'drained', 'refilled', 'water,', 'back.', 'empty.',
       'Twenty-six', 'arrests.', 'ringleader', 'eight', 'years.', 'Sweetest', 'Canada', 'twist:', 'one', 'million.',
       "Canada's", 'top', 'court', 'nine.', 'Nine', 'Fair?', 'Comment', 'friend', 'pancakes', 'syrup.'}

SYRUP = '#c8761a'
SYRUP_HI = '#f2a541'
WATER = '#8fd3ff'
VAL = dict(skin='light', hair='short', hair_col='#4a3020', shirt='#b3262d', pants='#2a2f45', seed=4, stache=True,
           stache_col='#5a3a24')


class Shot:
    def __init__(self, a, b, fn, z0=1.0, z1=1.08, pan=(0, 0), punch=True):
        self.a, self.b, self.fn, self.z0, self.z1, self.pan, self.punch = a, b, fn, z0, z1, pan, punch


SHOTS = []


def shot(a, b, **kw):
    def deco(fn):
        SHOTS.append(Shot(a, b, fn, **kw))
        return fn
    return deco


def W_at(word, n=1):
    c = 0
    for w, s, e in WORDS:
        if w == word:
            c += 1
            if c == n:
                return s
    raise KeyError(word)


def pop(lt, d=0.3):
    return back_out(min(1, max(0, lt) / d))


def label_chip(ctx, s, x, y, lt, size=54, fg='#ffd23f', bg='#000000'):
    k = pop(lt, 0.25)
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = text_w(ctx, s, size) + 70
    rrect(ctx, -w / 2, -size * 0.85, w, size * 1.7, 22)
    paint(ctx, bg, lw=0)
    text(ctx, s, 0, 0, size, fg, lw=0)
    ctx.restore()


# ---------------------------------------------------------------- props
def maple_leaf(ctx, x, y, s, col='#e02424', rot=0.0):
    pts = [(0, -100), (14, -62), (44, -72), (34, -30), (80, -46), (66, -14), (96, 0), (50, 18), (58, 46), (16, 30),
           (8, 90), (-8, 90), (-16, 30), (-58, 46), (-50, 18), (-96, 0), (-66, -14), (-80, -46), (-34, -30),
           (-44, -72), (-14, -62)]
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    paint(ctx, col, lw=5)
    ctx.restore()


def barrel(ctx, x, y, s, rot=0.0, fill=None, liquid=SYRUP, label=True, cut=False, col='#2f4f7a'):
    """steel drum centered at x,y (local 220x300). cut=True shows a cross-section with the liquid level."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -110, -150, 220, 300, 26)
    paint(ctx, col, lw=8)
    if cut:
        rrect(ctx, -86, -126, 172, 252, 16)
        paint(ctx, '#0d1420', lw=4)
        lv = max(0, min(1, fill if fill is not None else 1))
        h = 248 * lv
        if h > 2:
            rrect(ctx, -84, 124 - h, 168, h, 14)
            paint(ctx, liquid, lw=0)
            ctx.rectangle(-84, 124 - h, 168, 10)
            ctx.set_source_rgba(1, 1, 1, 0.35)
            ctx.fill()
    for yy in (-80, 80):
        ctx.rectangle(-110, yy - 7, 220, 14)
        ctx.set_source_rgba(0, 0, 0, 0.3)
        ctx.fill()
    ctx.rectangle(-80, -140, 22, 280)
    ctx.set_source_rgba(1, 1, 1, 0.14)
    ctx.fill()
    if label and not cut:
        maple_leaf(ctx, 0, 0, 0.55, col='#e8a33a')
    ctx.restore()


def barrel_stack(ctx, x0, y0, cols, rows, s, seed=1, shade=1.0):
    for r in range(rows):
        for c in range(cols):
            barrel(ctx, x0 + c * 230 * s + (r % 2) * 20 * s, y0 - r * 300 * s, s,
                   col=['#2f4f7a', '#34557f', '#2a4770'][(c + r + seed) % 3])
    if shade < 1:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(0, 0, 0, 1 - shade)
        ctx.fill()


def pancakes(ctx, x, y, s, t, drown=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.save()
    ctx.scale(1, 0.28)
    ctx.arc(0, 240, 330, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, '#f4f1ea', lw=6)
    for i in range(6):
        yy = 40 - i * 55
        ctx.save()
        ctx.translate(0, yy)
        ctx.scale(1, 0.32)
        ctx.arc(0, 0, 230 - i * 6, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#e2a65b', lw=5)
    # syrup flood over the top and drips
    ctx.save()
    ctx.translate(0, -255)
    ctx.scale(1, 0.3)
    ctx.arc(0, 0, 200, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, SYRUP, lw=0)
    for i in range(7):
        xx = -190 + i * 63
        L = (60 + 240 * drown) * (0.6 + 0.4 * math.sin(i * 1.7 + t * 1.5) ** 2)
        rrect(ctx, xx - 13, -255, 26, L, 13)
        paint(ctx, SYRUP, lw=0)
    rrect(ctx, -40, -330, 80, 40, 8)
    paint(ctx, '#ffe9a8', lw=4)
    ctx.restore()


def toque(ctx, x, feet_y, s, col='#b3262d'):
    hr = 120 * s
    hy = feet_y - 340 * s - hr * 0.82
    ctx.move_to(x - hr * 1.02, hy - hr * 0.25)
    ctx.curve_to(x - hr * 0.9, hy - hr * 1.5, x + hr * 0.9, hy - hr * 1.5, x + hr * 1.02, hy - hr * 0.25)
    ctx.close_path()
    paint(ctx, col, lw=6)
    rrect(ctx, x - hr * 1.08, hy - hr * 0.45, hr * 2.16, hr * 0.32, hr * 0.12)
    paint(ctx, '#f4f1ea', lw=5)
    ctx.arc(x, hy - hr * 1.28, hr * 0.24, 0, 2 * math.pi)
    paint(ctx, '#f4f1ea', lw=5)


def plaid(ctx, x, feet_y, s):
    """black check lines over the red shirt"""
    ty = feet_y - 150 * s
    ctx.save()
    rrect(ctx, x - 84 * s, ty - 186 * s, 168 * s, 192 * s, 56 * s)
    ctx.clip()
    for i in range(-4, 5):
        ctx.rectangle(x + i * 40 * s - 6 * s, ty - 200 * s, 12 * s, 220 * s)
        ctx.rectangle(x - 100 * s, ty - 180 * s + (i + 4) * 36 * s, 200 * s, 10 * s)
    ctx.set_source_rgba(0.08, 0.05, 0.08, 0.55)
    ctx.fill()
    ctx.restore()


def villain(ctx, x, y, s, t, **kw):
    o = dict(VAL)
    o.update(kw)
    char(ctx, x, y, s, t, **o)
    plaid(ctx, x, y, s)
    toque(ctx, x, y, s)


def calendar(ctx, x, y, s, num, sub='YEARS', col='#e02424', rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -230, -260, 460, 520, 24)
    paint(ctx, '#ffffff', lw=8)
    rrect(ctx, -230, -260, 460, 120, 24)
    paint(ctx, col, lw=0)
    text(ctx, 'PRISON', 0, -200, 54, '#ffffff', lw=0)
    text(ctx, str(num), 0, 30, 230, '#1d1d2b', lw=0)
    text(ctx, sub, 0, 190, 60, '#55607a', lw=0)
    ctx.restore()


def gavel(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -22, -40, 44, 360, 16)
    paint(ctx, '#8b5a2b', lw=7)
    rrect(ctx, -140, -130, 280, 130, 34)
    paint(ctx, '#a0522d', lw=8)
    ctx.restore()


def phone(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -260, -500, 520, 1000, 70)
    paint(ctx, '#15151c', lw=10)
    rrect(ctx, -230, -440, 460, 880, 40)
    paint(ctx, '#eef2f8', lw=0)
    rrect(ctx, -60, -475, 120, 22, 11)
    paint(ctx, '#2a2a35', lw=0)
    ctx.restore()


def warehouse_bg(ctx, t, dark=0.0):
    vgrad(ctx, 0, 0, W, H, '#1b2433', '#0a0e16')
    for i in range(7):
        ctx.move_to(-100 + i * 200, 0)
        ctx.line_to(540, 520)
        ctx.set_source_rgba(1, 1, 1, 0.05)
        ctx.set_line_width(10)
        ctx.stroke()
    rrect(ctx, 0, 1700, W, 300, 0)
    paint(ctx, '#2b2f38', lw=0)


def pour_stream(ctx, x0, y0, x1, y1, w, t, col=SYRUP, hi=SYRUP_HI):
    ctx.move_to(x0 - w / 2, y0)
    ctx.curve_to(x0 - w / 2, (y0 + y1) / 2, x1 - w * 0.7, y1 - 200, x1 - w * 0.7, y1)
    ctx.line_to(x1 + w * 0.7, y1)
    ctx.curve_to(x1 + w * 0.7, y1 - 200, x0 + w / 2, (y0 + y1) / 2, x0 + w / 2, y0)
    ctx.close_path()
    paint(ctx, col, lw=0)
    for i in range(5):
        ph = (t * 1.6 + i / 5) % 1
        yy = y0 + (y1 - y0) * ph
        ctx.rectangle(x0 + (x1 - x0) * ph * ph - 6, yy, 12, 60)
        ctx.set_source_rgba(*hx(hi, 0.8))
        ctx.fill()


# ---------------------------------------------------------------- shots (real timings, 2026-12-12)
B_JOLT = W_at('million') - 0.08
B_WATER = W_at('And') - 0.06
B_RES = W_at('Quebec') - 0.06
B_CREW = W_at('Richard') - 0.04
B_SWAP = W_at('drained') - 0.04
B_CHECK = W_at('Months') - 0.04
B_ARREST = W_at('Twenty-six') - 0.04
B_RING = W_at('The') - 0.02
B_OPIN = W_at('Honestly?') - 0.08
B_TWIST = W_at('But') - 0.08
B_COURT = W_at("Canada's") - 0.04
B_ASK = W_at('Nine') - 0.04
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_JOLT, z0=1.14, z1=1.0, pan=(0, -14), punch=False)
def s_hook(ctx, t, lt):
    # signature opener: a giant tipped barrel pours a golden syrup waterfall straight at camera, $18M price tag swinging
    vgrad(ctx, 0, 0, W, H, '#2a1405', '#0a0502')
    glow(ctx, 540, 1250, 760, SYRUP_HI, 0.35)
    for i in range(14):
        a = i / 14 * 2 * math.pi + t * 0.6
        ctx.move_to(540, 1250)
        ctx.line_to(540 + math.cos(a) * 1600, 1250 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1250 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.75, 0.3, 0.06)
        ctx.fill()
    # pool of syrup rising
    ctx.save()
    ctx.translate(540, 1700)
    ctx.scale(1, 0.25)
    ctx.arc(0, 0, 560 + 40 * t, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, SYRUP, lw=0)
    pour_stream(ctx, 470, 960, 540, 1690, 120, t)
    barrel(ctx, 400, 860, 1.15, rot=-1.9 + 0.08 * math.sin(t * 3))
    # swinging price tag
    sw = 0.25 * math.sin(t * 4.5)
    ctx.save()
    ctx.translate(800, 680)
    ctx.rotate(sw)
    ctx.move_to(0, 0)
    ctx.line_to(0, 120)
    ctx.set_source_rgba(1, 1, 1, 0.8)
    ctx.set_line_width(5)
    ctx.stroke()
    rrect(ctx, -150, 120, 300, 130, 18)
    paint(ctx, '#ffd23f', lw=6)
    text(ctx, '$18M', 0, 185, 80, '#1d1d2b', lw=0)
    ctx.restore()
    # flying drops
    rr = random.Random(3)
    for i in range(18):
        ph = (t * rr.uniform(0.8, 1.4) + rr.random()) % 1
        ctx.arc(540 + rr.uniform(-400, 400) * ph, 1650 - ph * rr.uniform(200, 600), 14 * (1 - ph) + 4, 0, 2 * math.pi)
        ctx.set_source_rgba(*hx(SYRUP_HI, 0.85))
        ctx.fill()
    rrect(ctx, 50, 280, 980, 320, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'THEY STOLE', 540, 355, 76, '#ffffff', lw=10)
    text(ctx, '$18,000,000', 540, 450, 92, '#7CFC8A', lw=10)
    text(ctx, 'OF MAPLE SYRUP', 540, 545, 70, SYRUP_HI, lw=10)


@shot(B_JOLT, B_WATER, z0=1.3, z1=1.02, pan=(0, -18))
def s_jolt(ctx, t, lt):
    # second jolt: counter races to $18M, barrels blast out of the warehouse door with cash
    vgrad(ctx, 0, 0, W, H, '#10301c', '#050d08')
    st = W_at('dollars...')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.6
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a) * 1600, 1150 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.17) * 1600, 1150 + math.sin(a + 0.17) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.6, 0.08)
        ctx.fill()
    # warehouse door
    rrect(ctx, 190, 900, 700, 560, 10)
    paint(ctx, '#3a3f4a', lw=8)
    rrect(ctx, 260, 1010, 560, 450, 6)
    paint(ctx, '#05070b', lw=0)
    text(ctx, 'WAREHOUSE', 540, 955, 54, '#ffffff', lw=0)
    rr = random.Random(5)
    for i in range(12):
        d0 = rr.uniform(0, 1.4)
        l2 = lt - d0
        if l2 < 0:
            continue
        ang = rr.uniform(-2.6, -0.5) if i % 2 else rr.uniform(0.5, 2.6)
        dd = l2 * rr.uniform(500, 900)
        barrel(ctx, 540 + math.cos(ang) * dd * 0.9, 1240 - abs(math.sin(ang)) * dd * 0.4 + l2 * l2 * 300,
               0.35 + l2 * 0.5, rot=l2 * 4 * (1 if i % 2 else -1))
    if t > st:
        glow(ctx, 540, 900, 600, '#ffffff', 0.75 * max(0, 1 - (t - st) * 3))
        rr = random.Random(8)
        for i in range(20):
            ang = rr.uniform(0, 2 * math.pi)
            dd = (t - st) * rr.uniform(700, 1400)
            cash(ctx, 540 + math.cos(ang) * dd, 1150 + math.sin(ang) * dd, 1.0, rot=ang + t * 4)
    v = int(18_000_000 * ease(min(1, max(0, t - B_JOLT) / (st + 0.3 - B_JOLT))))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 520)
    ctx.scale(k * (1.0 + (0.14 * max(0, 1 - (t - st) * 4) if t > st else 0)), k)
    rrect(ctx, -500, -150, 1000, 300, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'${v:,}', 0, -20, 122, '#7CFC8A', lw=12)
    text(ctx, 'OF SYRUP. GONE.', 0, 90, 56, SYRUP_HI, lw=8)
    ctx.restore()
    ts = W_at('syrup.')
    if t > ts - 0.1:
        label_chip(ctx, '9,500 BARRELS', 540, 1620, t - ts + 0.1, size=72, fg='#ffffff', bg='#b3262d')


@shot(B_WATER, B_RES, z0=1.0, z1=1.18, pan=(0, 10))
def s_water(ctx, t, lt):
    # cross-section: golden syrup drains out of the drum, clear water rises in its place
    vgrad(ctx, 0, 0, W, H, '#07142a', '#02050c')
    tb = W_at('barrels')
    tw = W_at('water.')
    u = ease(min(1, max(0, t - tb) / max(0.3, tw - tb + 0.2)))
    glow(ctx, 540, 1000, 700, SYRUP_HI if u < 0.5 else WATER, 0.3)
    barrel(ctx, 540, 1000, 2.2, cut=True, fill=1.0, liquid=WATER, label=False)
    # syrup on top of the water, shrinking
    ctx.save()
    ctx.translate(540, 1000)
    ctx.scale(2.2, 2.2)
    h = 248 * (1 - u)
    if h > 2:
        rrect(ctx, -84, 124 - h, 168, h, 14)
        paint(ctx, SYRUP, lw=0)
    # bubbles in the water
    rr = random.Random(2)
    for i in range(10):
        ph = (lt * rr.uniform(0.5, 1.0) + rr.random()) % 1
        by = 120 - ph * 240
        if by < 124 - h:
            ctx.arc(rr.uniform(-70, 70), by, 5, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.5)
            ctx.fill()
    ctx.restore()
    label_chip(ctx, 'SYRUP', 540, 420, lt - 0.05, size=70, fg=SYRUP_HI)
    if t > tw:
        stamp(ctx, 'WATER', 540, 1000, t - tw, col='#1c7ed6', size=170, rot=-0.12)
        label_chip(ctx, 'SWAPPED FOR', 540, 420, t - tw, size=70, fg=WATER)


@shot(B_RES, B_CREW, z0=1.25, z1=1.0, pan=(0, -20))
def s_reserve(ctx, t, lt):
    # Quebec's giant syrup reserve: endless rows of barrels, tiny worker, flat price line
    vgrad(ctx, 0, 0, W, H, '#28313f', '#0e1219')
    for r in range(5):
        y = 1720 - r * 190
        s = 0.62 - r * 0.07
        n = int(W / (230 * s)) + 2
        for c in range(n):
            barrel(ctx, -40 + c * 230 * s + (r % 2) * 40, y, s, col=['#2f4f7a', '#34557f', '#2a4770'][(c + r) % 3])
    char(ctx, 860, 1840, 0.42, t, pose='point', mouth='o', brow='neutral', look=(-1, 0), shirt='#f2c94c', hat='cap')
    label_chip(ctx, "QUEBEC'S SYRUP RESERVE", 540, 380, t - W_at('giant') + 0.1, size=58, fg='#ffffff')
    tp = W_at('prices')
    if t > tp - 0.1:
        k = pop(t - tp + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 660)
        ctx.scale(k, k)
        rrect(ctx, -330, -150, 660, 300, 26)
        paint(ctx, '#ffffff', lw=6)
        text(ctx, 'SYRUP PRICE', 0, -100, 40, '#55607a', lw=0)
        ctx.move_to(-280, 60)
        n = 30
        for i in range(n + 1):
            x = -280 + i * 560 / n
            ctx.line_to(x, 60 - 6 * math.sin(i * 0.9 + t * 4))
        ctx.set_source_rgba(0.18, 0.62, 0.27, 1)
        ctx.set_line_width(10)
        ctx.stroke()
        ctx.restore()
        tst = W_at('steady.')
        if t > tst:
            stamp(ctx, 'STEADY', 640, 780, t - tst, col='#1f9d4a', size=80, rot=-0.1)


@shot(B_CREW, B_SWAP, z0=1.18, z1=1.0, pan=(0, 18))
def s_crew(ctx, t, lt):
    # character treatment: the ringleader under one swinging warehouse bulb, plaid + toque, sly grin, barrels behind
    vgrad(ctx, 0, 0, W, H, '#0b0f17', '#03050a')
    sw = 0.12 * math.sin(t * 2.2)
    bx, by = 540 + math.sin(sw) * 700, 200 + math.cos(sw) * 200
    ctx.move_to(540, 0)
    ctx.line_to(bx, by)
    ctx.set_source_rgba(0.6, 0.6, 0.6, 1)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(bx, by)
    ctx.line_to(bx - 520, 1900)
    ctx.line_to(bx + 520, 1900)
    ctx.close_path()
    ctx.set_source_rgba(1, 0.85, 0.5, 0.14)
    ctx.fill()
    barrel_stack(ctx, 120, 1560, 4, 3, 0.55, shade=1.0)
    barrel_stack(ctx, 760, 1560, 2, 3, 0.55, seed=2)
    glow(ctx, bx, by, 90, '#ffe6a0', 0.9)
    glow(ctx, 540, 1300, 500, SYRUP_HI, 0.18)
    villain(ctx, 540, 1830, 1.35, t, pose='cross', mouth='smile', brow='sly', look=(1, 0))
    label_chip(ctx, 'RICHARD VALLIÈRES', 540, 400, t - W_at("Vallières'") + 0.05, size=64)
    if t > W_at('crew') - 0.05:
        label_chip(ctx, '+ HIS CREW', 540, 520, t - W_at('crew') + 0.05, size=46, fg='#ffffff')
    to = W_at('out,')
    if t > W_at('snuck'):
        # a barrel sliding out of frame on a dolly
        u = ease(min(1, (t - W_at('snuck')) / 1.0))
        barrel(ctx, 820 + 400 * u, 1500, 0.6, rot=0.1)


@shot(B_SWAP, B_CHECK, z0=1.0, z1=1.12, pan=(0, -10))
def s_swap(ctx, t, lt):
    # the swap, three beats: drain the syrup -> garden hose of water -> barrel back on the shelf
    vgrad(ctx, 0, 0, W, H, '#151c28', '#070a10')
    tr = W_at('refilled')
    tb = W_at('put')
    if t < tr - 0.05:
        u = ease(min(1, lt / 0.9))
        barrel(ctx, 380, 1100, 1.5, cut=True, fill=1 - u, liquid=SYRUP, label=False)
        # hose to a tanker truck
        ctx.move_to(420, 900)
        ctx.curve_to(600, 700, 750, 900, 820, 1150)
        ctx.set_source_rgba(*hx('#1d1d2b'))
        ctx.set_line_width(26)
        ctx.stroke()
        ctx.move_to(420, 900)
        ctx.curve_to(600, 700, 750, 900, 820, 1150)
        ctx.set_source_rgba(*hx(SYRUP))
        ctx.set_line_width(14)
        ctx.stroke()
        rrect(ctx, 650, 1150, 380, 300, 30)
        paint(ctx, '#d0d4dc', lw=8)
        text(ctx, '$$$', 840, 1300, 90, '#127a32', lw=0)
        label_chip(ctx, 'DRAIN IT', 540, 420, lt - 0.05, size=76, fg=SYRUP_HI)
    elif t < tb - 0.05:
        l2 = t - tr
        u = ease(min(1, l2 / 1.0))
        barrel(ctx, 540, 1150, 1.6, cut=True, fill=u, liquid=WATER, label=False)
        pour_stream(ctx, 620, 640, 560, 1100 - 360 * u, 40, t, col=WATER, hi='#ffffff')
        rrect(ctx, 560, 560, 220, 90, 30)
        paint(ctx, '#2f9e44', lw=6)
        label_chip(ctx, 'FILL WITH WATER', 540, 420, l2, size=70, fg=WATER)
    else:
        l2 = t - tb
        barrel_stack(ctx, 110, 1600, 4, 3, 0.6)
        u = ease(min(1, l2 / 0.5))
        barrel(ctx, 1300 - 760 * u, 1600 - 600, 0.6)
        label_chip(ctx, 'PUT IT BACK', 540, 420, l2, size=76, fg='#ffffff')
        if l2 > 0.55:
            label_chip(ctx, 'NOBODY CHECKS...', 540, 560, l2 - 0.55, size=50, fg='#ffd23f')


@shot(B_CHECK, B_ARREST, z0=1.0, z1=1.22, pan=(0, -20))
def s_check(ctx, t, lt):
    # routine check: an inspector on a ladder knocks a barrel... it rocks, hollow. EMPTY.
    warehouse_bg(ctx, t)
    barrel_stack(ctx, 160, 1560, 4, 4, 0.62)
    te = W_at('empty.')
    tb = W_at('barrel...')
    # ladder
    for xx in (720, 860):
        ctx.move_to(xx, 1720)
        ctx.line_to(xx - 60, 700)
        ctx.set_source_rgba(*hx('#c9a24a'))
        ctx.set_line_width(14)
        ctx.stroke()
    for i in range(8):
        y = 1650 - i * 125
        ctx.move_to(720 - (1720 - y) * 60 / 1020, y)
        ctx.line_to(860 - (1720 - y) * 60 / 1020, y)
        ctx.stroke()
    char(ctx, 790, 1300, 0.7, t, pose='point', mouth='o' if t > te else 'smile', brow='neutral', look=(-1, -1),
         shirt='#f2c94c', hat='cap')
    # flashlight beam on the target barrel
    glow(ctx, 589, 816, 200, '#fff3b0', 0.5)
    rock = math.sin((t - tb) * 18) * 0.12 * max(0, 1 - (t - tb) * 0.8) if t > tb else 0
    barrel(ctx, 589, 816, 0.62, rot=rock, col='#3d5f8f')
    if t > tb:
        k = pop(t - tb, 0.2)
        ctx.save()
        ctx.translate(560, 600)
        ctx.scale(k, k)
        text(ctx, 'KNOCK KNOCK', 0, 0, 52, '#ffffff', lw=8)
        ctx.restore()
    label_chip(ctx, 'ROUTINE CHECK', 540, 380, lt - 0.05, size=62, fg='#ffffff')
    if t > te:
        stamp(ctx, 'EMPTY', 540, 1050, t - te, col='#e02424', size=170, rot=-0.12)


@shot(B_ARREST, B_RING, z0=1.15, z1=1.0, pan=(0, 15))
def s_arrest(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#0b0f1e', '#02030a')
    police_lights(ctx, t, 0.7)
    n = int(26 * ease(min(1, lt / 1.0)))
    for i in range(n):
        c, r = i % 6, i // 6
        x = 140 + c * 160 + (r % 2) * 60
        y = 1000 + r * 170
        ctx.arc(x, y - 70, 34, 0, 2 * math.pi)
        ctx.move_to(x - 55, y + 40)
        ctx.curve_to(x - 55, y - 40, x + 55, y - 40, x + 55, y + 40)
        ctx.close_path()
        ctx.set_source_rgba(0.85, 0.9, 1, 0.85)
        ctx.fill()
        ctx.arc(x - 14, y + 10, 12, 0, 2 * math.pi)
        ctx.arc(x + 14, y + 10, 12, 0, 2 * math.pi)
        ctx.set_source_rgba(0.3, 0.3, 0.35, 1)
        ctx.set_line_width(5)
        ctx.stroke()
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 560)
    ctx.scale(k, k)
    rrect(ctx, -420, -150, 840, 300, 36)
    paint(ctx, '#000000', lw=0)
    text(ctx, str(max(1, n)), 0, -30, 150, '#ffd23f', lw=12)
    text(ctx, 'ARRESTS', 0, 95, 60, '#ffffff', lw=8)
    ctx.restore()


@shot(B_RING, B_OPIN, z0=1.0, z1=1.12, pan=(0, 10))
def s_ring(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a1206', '#0d0806')
    glow(ctx, 540, 900, 600, '#ffcf5c', 0.18)
    ty = W_at('eight')
    if t < ty - 0.1:
        villain(ctx, 540, 1800, 1.2, t, pose='down', mouth='o', brow='sad', look=(0, 0))
        bars(ctx, 120, 960, 500, 1820, n=8)
        label_chip(ctx, 'THE RINGLEADER', 540, 400, lt - 0.05, size=64)
    else:
        k = pop(t - ty + 0.1, 0.3)
        villain(ctx, 540, 1900, 0.9, t, pose='down', mouth='o', brow='sad', look=(0, -1))
        calendar(ctx, 540, 860, 1.35 * k, 8)


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # narrator opinion: a glowing hero stack of pancakes drowning in syrup, SWEETEST CRIME
    vgrad(ctx, 0, 0, W, H, '#3a1c06', '#120802')
    for i in range(16):
        a = i / 16 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a) * 1600, 1150 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1150 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.8, 0.4, 0.07)
        ctx.fill()
    glow(ctx, 540, 1150, 600, SYRUP_HI, 0.35)
    pancakes(ctx, 540, 1250, 1.45, t, drown=ease(min(1, lt / 2.0)))
    for i in range(5):
        maple_leaf(ctx, 120 + i * 210, 1750 + 30 * math.sin(t * 2 + i), 0.5, col='#e02424', rot=math.sin(t + i) * 0.4)
    label_chip(ctx, 'HONESTLY?', 540, 400, lt - 0.05, size=70, fg='#ffffff')
    tsw = W_at('Sweetest')
    if t > tsw:
        stamp(ctx, 'SWEETEST CRIME', 540, 600, t - tsw, col='#c8761a', size=92, rot=-0.08)


@shot(B_TWIST, B_COURT, z0=1.0, z1=1.1, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist part 1: HE SAID: only $1M profit (a tiny coin pile)
    vgrad(ctx, 0, 0, W, H, '#1a1a24', '#09090f')
    label_chip(ctx, 'THE TWIST...', 540, 420, lt - 0.05, size=84, fg='#ffd23f')
    villain(ctx, 330, 1780, 1.05, t, pose='shrug', mouth='smile', brow='sly', look=(1, 0))
    tm = W_at('one')
    if t > tm - 0.1:
        k = pop(t - tm + 0.1, 0.25)
        ctx.save()
        ctx.translate(740, 900)
        ctx.scale(k, k)
        rrect(ctx, -280, -120, 560, 240, 30)
        paint(ctx, '#ffffff', lw=6)
        text(ctx, 'HE SAID HE MADE', 0, -55, 38, '#55607a', lw=0)
        text(ctx, '$1,000,000', 0, 30, 84, '#127a32', lw=0)
        ctx.restore()
        for i in range(6):
            ctx.save()
            ctx.translate(760 + (i % 3) * 50 - 50, 1220 - (i // 3) * 26)
            ctx.scale(1, 0.4)
            ctx.arc(0, 0, 40, 0, 2 * math.pi)
            ctx.restore()
            paint(ctx, '#f2c94c', lw=4)
        label_chip(ctx, '"ONLY"', 760, 1380, t - tm - 0.3, size=56, fg='#ffffff')


@shot(B_COURT, B_ASK, z0=1.25, z1=1.0, pan=(0, -18))
def s_court(ctx, t, lt):
    # twist part 2: Canada's top court, gavel slam, a giant PAY $9,000,000 bill crushes the coin pile
    vgrad(ctx, 0, 0, W, H, '#2a0a0a', '#0b0303')
    # court columns
    ctx.move_to(120, 760)
    ctx.line_to(540, 560)
    ctx.line_to(960, 760)
    ctx.close_path()
    paint(ctx, '#e8e2d4', lw=8)
    for i in range(5):
        rrect(ctx, 160 + i * 175, 780, 70, 560, 8)
        paint(ctx, '#e8e2d4', lw=6)
    rrect(ctx, 100, 1340, 880, 60, 8)
    paint(ctx, '#d6cfbf', lw=6)
    text(ctx, 'SUPREME COURT OF CANADA', 540, 715, 32, '#1d1d2b', lw=0)
    tp = W_at('pay')
    tn = W_at('nine.')
    gavel(ctx, 820, 1560, 1.0, -0.9 + 0.7 * ease(min(1, max(0, t - tn + 0.3) / 0.3)))
    if t > tp - 0.1:
        v = int(9_000_000 * ease(min(1, max(0, t - tp) / (tn + 0.25 - tp))))
        k = pop(t - tp + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 1000)
        ctx.scale(k * (1 + (0.16 * max(0, 1 - (t - tn) * 4) if t > tn else 0)), k)
        rrect(ctx, -480, -160, 960, 320, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, 'PAY', 0, -85, 62, '#ffffff', lw=0)
        text(ctx, f'${v:,}', 0, 30, 120, '#ff5c5c', lw=10)
        text(ctx, 'OR 6 MORE YEARS', 0, 120, 44, '#ffd23f', lw=0)
        ctx.restore()
    if t > tn:
        glow(ctx, 540, 1000, 600, '#ffffff', 0.6 * max(0, 1 - (t - tn) * 3))
        stamp(ctx, 'PAY UP', 540, 1290, t - tn, col='#e02424', size=120, rot=-0.1)


@shot(B_ASK, B_SHARE, z0=1.1, z1=1.0, pan=(0, 15))
def s_ask(ctx, t, lt):
    # Test 2 arm B: the narrator asks out loud, same words on screen + a comment box
    vgrad(ctx, 0, 0, W, H, '#3a1c06', '#120802')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.06)
        ctx.fill()
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 640)
    ctx.scale(k, k)
    rrect(ctx, -430, -140, 860, 280, 36)
    paint(ctx, '#000000', lw=0)
    text(ctx, '$9,000,000', 0, -25, 120, '#ff5c5c', lw=10)
    text(ctx, 'FINE', 0, 85, 56, '#ffffff', lw=0)
    ctx.restore()
    tf = W_at('Fair?')
    if t > tf - 0.05:
        k = pop(t - tf + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 1000)
        ctx.scale(k, k)
        text(ctx, 'FAIR?', 0, 0, 160, '#ffd23f', lw=14)
        ctx.restore()
    tc = W_at('Comment')
    if t > tc - 0.05:
        k = pop(t - tc + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 1260)
        ctx.scale(k, k)
        rrect(ctx, -420, -80, 840, 160, 80)
        paint(ctx, '#ffffff', lw=6)
        text(ctx, 'Comment ONE word', -20, 0, 60, '#1d1d2b', lw=0)
        if int(t * 3) % 2 == 0:
            ctx.rectangle(330, -35, 8, 70)
            ctx.set_source_rgba(0.2, 0.2, 0.3, 1)
            ctx.fill()
        ctx.restore()


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#3a1c06', '#120802')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    pancakes(ctx, 0, -190, 0.42, t, drown=1.0)
    text(ctx, 'SEND TO:', 0, -10, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -210, 40, 420, 170, 26)
    paint(ctx, SYRUP, lw=0)
    text(ctx, 'Friend who drowns', 0, 95, 36, '#ffffff')
    text(ctx, 'pancakes in syrup', 0, 155, 36, '#ffffff')
    if k > 0:
        ctx.save()
        ctx.translate(0, 310)
        ctx.scale(k, k)
        ctx.arc(0, 0, 70, 0, 2 * math.pi)
        paint(ctx, '#2f9e44', lw=0)
        text(ctx, 'SEND', 0, 0, 34, '#ffffff')
        ctx.restore()
    ctx.restore()


@shot(TEASE_A, D, z0=1.0, z1=1.08)
def s_tease(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1a1006', '#3a2208')
    glow(ctx, 540, 900, 600, '#ffb347', 0.2)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    rrect(ctx, -440, -300, 880, 600, 36)
    paint(ctx, '#f2c94c', lw=8)
    rrect(ctx, -440, -360, 320, 90, 20)
    paint(ctx, '#f2c94c', lw=8)
    text(ctx, 'NEXT FILE', 0, -190, 84, '#1d1d2b')
    text(ctx, 'They paid THOUSANDS...', 0, -50, 60, '#1d1d2b')
    text(ctx, 'for a CHEESE SANDWICH', 0, 90, 62, '#b3262d')
    ctx.restore()


def build_chunks():
    chunks, cur = [], []
    for w, s, e in WORDS:
        cur.append((w, s, e))
        if len(cur) >= 3 or w.endswith(('.', ',', '?', '…', ':')) or len(''.join(x[0] for x in cur)) > 14:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    out = []
    for i, c in enumerate(chunks):
        a = c[0][1] - 0.05
        b = chunks[i + 1][0][1] - 0.05 if i + 1 < len(chunks) else VO_END + 0.05
        b = min(b, c[-1][2] + 0.6)
        out.append((a, b, c))
    return out


CHUNKS = build_chunks()
CAP_Y = 1500


def cap_word(w):
    w = w.strip('"').upper()
    if w.endswith('...'):
        w = w[:-3]
    return w


def draw_captions(ctx, t):
    if t >= TEASE_A:
        return
    for a, b, c in CHUNKS:
        if a <= t < b:
            words = [cap_word(w) for w, s, e in c]
            size = 92
            gap = 40
            widths = [text_w(ctx, w, size) for w in words]
            total = sum(widths) + gap * (len(words) - 1)
            while total > 940:
                size -= 6
                widths = [text_w(ctx, w, size) for w in words]
                total = sum(widths) + gap * (len(words) - 1)
            x = 540 - total / 2
            k = back_out(min(1, (t - a) / 0.12))
            for (w, s, e), word, wd in zip(c, words, widths):
                active = s - 0.03 <= t
                col = '#ffd23f' if (w in KEY and active) else '#ffffff'
                sc = 1.0 + (0.07 if s - 0.03 <= t <= e else 0.0)
                ctx.save()
                ctx.translate(x + wd / 2, CAP_Y)
                ctx.scale(sc * k, sc * k)
                text(ctx, word, 0, 0, size, col if active else '#ffffff', lw=16, stroke='#120f1a')
                ctx.restore()
                x += wd + gap
            break


def draw_badge(ctx, t):
    ctx.save()
    rrect(ctx, 40, 120, 300, 64, 18)
    ctx.set_source_rgba(0, 0, 0, 0.55)
    ctx.fill()
    rrect(ctx, 58, 136, 44, 32, 5)
    paint(ctx, '#f2c94c', lw=3)
    text(ctx, 'CASE FILE #012', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#2a1405', '#0a0502')
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 1100)
        ctx.line_to(540 + math.cos(a) * 1600, 1100 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1100 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.75, 0.3, 0.06)
        ctx.fill()
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #012', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $18 MILLION', 540, 540, 104, '#ffd23f', lw=16)
    text(ctx, 'MAPLE SYRUP', 540, 670, 108, '#ffffff', lw=16)
    text(ctx, 'HEIST', 540, 795, 108, '#ffffff', lw=16)
    glow(ctx, 760, 1180, 300, SYRUP_HI, 0.35)
    barrel(ctx, 770, 1130, 1.0, rot=0.12)
    villain(ctx, 330, 1600, 0.95, 0.5, pose='cross', mouth='smile', brow='sly', look=(1, 0), bob=False)
    stamp(ctx, 'STOLEN', 760, 1380, 1.0, size=110, rot=-0.12)
    text(ctx, 'He left them full of water.', 540, 1650, 54, '#ffffff', lw=10)


# ---------------------------------------------------------------- frame
def find_shot(t):
    for s in SHOTS:
        if s.a <= t < s.b:
            return s
    return SHOTS[-1]


def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.set_antialias(cairo.ANTIALIAS_BEST)
    if t >= COVER_T:
        draw_cover(ctx)
        return surf
    s = find_shot(t)
    lt = t - s.a
    p = ease(lt / max(0.01, s.b - s.a))
    z = s.z0 + (s.z1 - s.z0) * p
    if s.punch and lt < 0.25:
        z *= 1 + 0.1 * (1 - ease(lt / 0.25))
    sh = 0
    for hit in HITS:
        if 0 <= t - hit < 0.25:
            sh = 14 * (1 - (t - hit) / 0.25)
    ox = s.pan[0] * p + math.sin(t * 50) * sh
    oy = s.pan[1] * p + math.cos(t * 43) * sh
    ctx.save()
    ctx.translate(W / 2 + ox, H / 2 + oy)
    ctx.scale(z, z)
    ctx.translate(-W / 2, -H / 2)
    s.fn(ctx, t, lt)
    ctx.restore()
    if s.punch and lt < 0.08:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.08))
        ctx.fill()
    g = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    ctx.rectangle(0, 0, W, H)
    ctx.set_source(g)
    ctx.fill()
    draw_badge(ctx, t)
    draw_captions(ctx, t)
    return surf


HITS = [W_at('dollars...'), W_at('water.'), W_at('steady.'), W_at('empty.'), W_at('Twenty-six'), W_at('eight'),
        W_at('Sweetest'), W_at('nine.')]


def render_range(i0, i1, out):
    tmp = out[:-4] + '.part.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p',
           '-g', '60', tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(i0, i1):
        surf = frame(i / FPS)
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0:
        os.rename(tmp, out)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        outd = os.environ.get('STILLS', '/tmp')
        for tt in sys.argv[2:]:
            frame(float(tt)).write_to_png(f'{outd}/st_{float(tt):05.2f}.png')
    elif mode == 'part':
        i0, i1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render_range(i0, i1, out)

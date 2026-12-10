"""Case Files #010 - Google & Facebook paid fake bills. Renders video (no audio)."""
import json, math, random, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cairo
from toon import *

FPS = 30
_wf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')
if not os.path.exists(_wf):
    raise SystemExit('need words.json')
WORDS = json.load(open(_wf))
VO_END = WORDS[-1][2]
TEASE_A = VO_END + 0.1
D = round(TEASE_A + 1.5 + 0.6, 1)   # tease ~1.5s + 0.6s cover; music is trimmed to D in a sandbox node

KEY = {'Google', 'Facebook', 'fake', 'bills.', 'paid', 'hundred', 'twenty', 'million', 'dollars!', 'real',
       'Taiwan.', 'Lithuania', 'exact', 'same', 'name.', 'emailed', 'supplier:', 'new', 'bank', 'account.',
       'twenty-three', 'million.', 'Facebook?', 'ninety-eight.', 'money', 'trail.', 'arrested', 'New', 'York.',
       'thirty', 'years.', 'judge', 'five.', 'light.', 'friend', 'invoice.'}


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




def map_card(ctx, lab, x, y, size=60, bg='#111111', fg='#ffd23f', k=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = text_w(ctx, lab, size) + 70
    rrect(ctx, -w / 2, -size * 0.8, w, size * 1.6, 24)
    paint(ctx, bg, lw=0)
    text(ctx, lab, 0, 0, size, fg)
    ctx.restore()



def phone(ctx, x, y, s, rot=0.0):
    """phone body centered at x,y; returns nothing, screen area is -230..230 x -440..440 in local units"""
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


def notif(ctx, x, y, s, title, sub, col='#2f9e44'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -215, -55, 430, 110, 24)
    paint(ctx, '#ffffff', lw=4)
    rrect(ctx, -195, -35, 70, 70, 16)
    paint(ctx, col, lw=0)
    text(ctx, '$', -160, 0, 44, '#ffffff')
    text(ctx, title, 45, -16, 26, '#1d1d2b', align='center')
    text(ctx, sub, 45, 22, 22, '#666666', align='center')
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


def neon(ctx, s, x, y, size, col, flick):
    glow(ctx, x, y, size * 3.2, col, 0.35 * flick)
    text(ctx, s, x, y, size, col if flick > 0.5 else '#553344', lw=14, stroke='#ffffff' if flick > 0.5 else '#221122')


# ---------------------------------------------------------------- ep09 props (Coca-Cola secrets -> Pepsi)


# ---------------------------------------------------------------- ep10 props (Google & Facebook fake bills)
GOOG = '#3a7bd5'
FB = '#2d4fa8'
QCOL = '#1e9e8a'
VILLAIN = dict(skin='light', hair='short', hair_col='#2a2520', shirt='#1b1f2b', pants='#121219', seed=9)
STAFF = dict(skin='tan', hair='bun', hair_col='#2b1a10', shirt='#e8eef7', pants='#2a2f45', seed=4, blush=True)


def set_dark(ctx, c1='#140d1c', c2='#3a0d1c'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


def scanlines(ctx, t, a=0.12):
    for y in range(0, H, 8):
        ctx.rectangle(0, y, W, 3)
    ctx.set_source_rgba(0, 0, 0, a)
    ctx.fill()


def invoice(ctx, x, y, s, rot=0.0, amount='$120,000,000', who='QUANTA COMPUTER', stamp_paid=None, newacct=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -300, -400, 600, 800, 14)
    paint(ctx, '#fbfaf5', lw=8)
    rrect(ctx, -300, -400, 600, 120, 14)
    paint(ctx, QCOL, lw=0)
    text(ctx, 'INVOICE', 0, -360, 58, '#ffffff', lw=0)
    text(ctx, who, 0, -305, 34, '#e9fff9', lw=0)
    for i in range(5):
        ctx.rectangle(-240, -230 + i * 55, 300 - (i % 2) * 90, 14)
        ctx.set_source_rgba(0.6, 0.62, 0.68, 0.7)
        ctx.fill()
        ctx.rectangle(150, -230 + i * 55, 90, 14)
        ctx.fill()
    ctx.rectangle(-240, 50, 480, 5)
    ctx.set_source_rgba(0.1, 0.1, 0.15, 0.8)
    ctx.fill()
    text(ctx, 'AMOUNT DUE', 0, 105, 34, '#555a66', lw=0)
    text(ctx, amount, 0, 175, 66, '#1d1d2b', lw=0)
    if newacct:
        rrect(ctx, -250, 240, 500, 90, 14)
        paint(ctx, '#ffe9a8', lw=4)
        text(ctx, 'PAY TO: NEW ACCOUNT', 0, 285, 34, '#b3262d', lw=0)
    # fake corporate stamp
    ctx.arc(190, -180, 62, 0, 2 * math.pi)
    paint(ctx, None, stroke='#c0392b', lw=6)
    text(ctx, 'SEAL', 190, -180, 26, '#c0392b', lw=0)
    ctx.restore()
    if stamp_paid is not None:
        stamp(ctx, 'PAID', x + 40, y + 40, stamp_paid, col='#1f9d4a', size=150, rot=-0.22)


def tower(ctx, x, w, top, col, label, t, lit=0.0):
    rrect(ctx, x - w / 2, top, w, H - top + 40, 10)
    paint(ctx, col, lw=8)
    for r in range(int((H - top) / 70)):
        for c in range(int(w / 70)):
            on = ((r * 7 + c * 3 + int(t * 2)) % 5) != 0
            ctx.rectangle(x - w / 2 + 18 + c * 70, top + 30 + r * 70, 44, 40)
            ctx.set_source_rgba(1, 1, 0.85, (0.55 if on else 0.12) + lit * 0.3)
            ctx.fill()
    if label:
        rrect(ctx, x - w / 2 - 20, top - 110, w + 40, 100, 20)
        paint(ctx, '#111111', lw=0)
        text(ctx, label, x, top - 60, 58 if len(label) < 8 else 50, '#ffffff', lw=0)


def laptop(ctx, x, y, s, t, screen='#0f1b2e', glow_col='#6fb3ff'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    glow(ctx, 0, -150, 260, glow_col, 0.35)
    rrect(ctx, -230, -300, 460, 300, 18)
    paint(ctx, '#2a2e38', lw=7)
    rrect(ctx, -205, -278, 410, 255, 8)
    paint(ctx, screen, lw=0)
    for i in range(6):
        wln = 120 + ((i * 53 + int(t * 8)) % 200)
        ctx.rectangle(-180, -255 + i * 36, wln, 12)
        ctx.set_source_rgba(0.45, 0.75, 1, 0.8)
        ctx.fill()
    ctx.move_to(-280, 0)
    ctx.line_to(280, 0)
    ctx.line_to(250, 40)
    ctx.line_to(-250, 40)
    ctx.close_path()
    paint(ctx, '#3a3f4b', lw=7)
    ctx.restore()


def box(ctx, x, y, s, label='PARTS'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -70, -55, 140, 110, 8)
    paint(ctx, '#c8945a', lw=6)
    ctx.rectangle(-70, -10, 140, 16)
    ctx.set_source_rgba(0.55, 0.36, 0.18, 0.8)
    ctx.fill()
    text(ctx, label, 0, 30, 22, '#3b2412', lw=0)
    ctx.restore()


def sign(ctx, x, y, s, label='QUANTA COMPUTER', shabby=False, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -330, -80, 660, 160, 18)
    paint(ctx, '#2b2f3a' if shabby else QCOL, lw=8)
    text(ctx, label, 0, 0, 62, '#ffffff', lw=0)
    if shabby:
        ctx.move_to(-300, -60)
        ctx.line_to(-200, 30)
        ctx.set_source_rgba(1, 1, 1, 0.25)
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.restore()


def email_card(ctx, x, y, s, rot=0.0, hl=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -420, -260, 840, 520, 28)
    paint(ctx, '#ffffff', lw=6)
    rrect(ctx, -420, -260, 840, 90, 28)
    paint(ctx, '#e7ecf5', lw=0)
    text(ctx, 'NEW EMAIL', -230, -215, 34, '#55607a', lw=0)
    text(ctx, 'From: Quanta Computer', 0, -120, 44, '#1d1d2b', lw=0)
    text(ctx, 'Subject: Invoice - URGENT', 0, -55, 40, '#1d1d2b', lw=0)
    if hl > 0:
        rrect(ctx, -390, 10, 780 * min(1, hl), 120, 18)
        paint(ctx, '#ffe066', lw=0)
    text(ctx, 'Please pay our', 0, 45, 48, '#b3262d', lw=0)
    text(ctx, 'NEW bank account', 0, 100, 52, '#b3262d', lw=0)
    rrect(ctx, -150, 165, 300, 70, 35)
    paint(ctx, '#2f9e44', lw=0)
    text(ctx, 'PAY NOW', 0, 200, 36, '#ffffff', lw=0)
    ctx.restore()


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
    for i in (-120, 120):
        rrect(ctx, i - 18, -290, 36, 70, 14)
        paint(ctx, '#6e7380', lw=5)
    ctx.restore()


def plane(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -200, -36, 400, 72, 36)
    paint(ctx, '#eef2f8', lw=6)
    ctx.move_to(-30, 0)
    ctx.line_to(-110, 170)
    ctx.line_to(-50, 170)
    ctx.line_to(60, 0)
    ctx.close_path()
    paint(ctx, '#c9d2e0', lw=6)
    ctx.move_to(-150, -10)
    ctx.line_to(-200, -110)
    ctx.line_to(-160, -110)
    ctx.line_to(-110, -10)
    ctx.close_path()
    paint(ctx, '#c9d2e0', lw=6)
    for i in range(5):
        ctx.arc(-60 + i * 45, -6, 10, 0, 2 * math.pi)
        paint(ctx, '#5c7aa8', lw=0)
    ctx.restore()


def cuffs(ctx, x, y, s, close=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for sx in (-1, 1):
        ctx.arc(sx * 110, 0, 80, 0, 2 * math.pi)
        paint(ctx, None, stroke='#b8bec9', lw=22)
        ctx.arc(sx * 110, 0, 80, 0, 2 * math.pi)
        paint(ctx, None, stroke='#4a4f5a', lw=4)
    ctx.move_to(-30, 0)
    ctx.line_to(30, 0)
    ctx.set_source_rgba(0.7, 0.72, 0.78, 1)
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.restore()


def label_chip(ctx, s, x, y, lt, size=54, fg='#ffd23f'):
    k = pop(lt, 0.25)
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = text_w(ctx, s, size) + 70
    rrect(ctx, -w / 2, -size * 0.85, w, size * 1.7, 22)
    paint(ctx, '#000000', lw=0)
    text(ctx, s, 0, 0, size, fg, lw=0)
    ctx.restore()


# ---------------------------------------------------------------- shots (real timings, 2026-12-10)
B_TOWERS = 1.55
B_MONEY = W_at('And') - 0.08
B_REAL = W_at('Both') - 0.08
B_CLONE = W_at('So') - 0.06
B_TYPE = W_at('Then') - 0.08
B_MAIL = W_at('supplier:') - 0.1
B_BARS = W_at('Google', 2) - 0.06
B_TRAIL = W_at('But') - 0.08
B_ARREST = W_at('He', 2) - 0.04
B_FACED = W_at('He', 3) - 0.06
B_TWIST = W_at('The') - 0.1
B_CARD = W_at('Honestly?') - 0.08
B_SHARE = W_at('Send') - 0.06


@shot(0.0, B_TOWERS, z0=1.12, z1=1.0, pan=(0, -12), punch=False)
def s_hook(ctx, t, lt):
    # signature opener: a giant fake invoice shooting out of a printer slot straight at the camera, PAID slams
    vgrad(ctx, 0, 0, W, H, '#0e1a2e', '#04070f')
    for i in range(12):
        a = i / 12 * 2 * math.pi + t * 0.8
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a) * 1600, 1150 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1150 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(0.4, 0.8, 1, 0.06)
        ctx.fill()
    # printer slot
    rrect(ctx, 160, 1720, 760, 140, 30)
    paint(ctx, '#2a2e38', lw=8)
    u = ease(min(1, (t + 0.35) / 1.0))
    y = 1500 - 420 * u
    sc = 0.9 + 0.3 * u
    invoice(ctx, 540 + math.sin(t * 40) * 3, y, sc, rot=-0.06 + 0.06 * u,
            stamp_paid=(t - W_at('Google') - 0.2))
    rrect(ctx, 60, 230, 960, 300, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'GOOGLE & FACEBOOK', 540, 305, 76, '#7fb2ff', lw=10)
    text(ctx, 'PAID HIS FAKE BILLS', 540, 395, 66, '#ffffff', lw=10)
    text(ctx, '$120,000,000', 540, 478, 60, '#7CFC8A', lw=8)


@shot(B_TOWERS, B_MONEY, z0=1.3, z1=1.05, pan=(0, 25))
def s_towers(ctx, t, lt):
    # low angle: two giant towers, the same fake bill flying into both
    vgrad(ctx, 0, 0, W, H, '#1b2a4a', '#0a0f1c')
    glow(ctx, 540, 300, 500, '#9fd0ff', 0.25)
    tower(ctx, 280, 400, 620, GOOG, 'GOOGLE', t)
    tower(ctx, 800, 400, 700, FB, 'FACEBOOK', t)
    for i, (tx, ty) in enumerate(((280, 900), (800, 980))):
        u = ease(min(1, max(0, lt - i * 0.18) / 0.5))
        invoice(ctx, 540 + (tx - 540) * u, 1700 - (1700 - ty) * u, 0.32, rot=(1 - u) * (0.6 - i * 1.2),
                newacct=False)
    if t > W_at('fake'):
        stamp(ctx, 'FAKE BILLS', 540, 1180, t - W_at('fake'), col='#e02424', size=110, rot=-0.08)


@shot(B_MONEY, B_REAL, z0=1.3, z1=1.0, pan=(0, -18))
def s_money(ctx, t, lt):
    # second jolt, biggest moment of the opening: the counter races, cash cannons out of both towers
    vgrad(ctx, 0, 0, W, H, '#10301c', '#050d08')
    st = W_at('million')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.6
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a) * 1600, 1150 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.17) * 1600, 1150 + math.sin(a + 0.17) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.6, 0.08)
        ctx.fill()
    tower(ctx, 120, 300, 950, GOOG, '', t, lit=0.3)
    tower(ctx, 960, 300, 950, FB, '', t, lit=0.3)
    text(ctx, 'GOOGLE', 150, 900, 52, '#ffffff', lw=10)
    text(ctx, 'FACEBOOK', 930, 900, 52, '#ffffff', lw=10)
    # cash streams from both towers into one tiny laptop
    r = random.Random(4)
    for i in range(40):
        side = -1 if i % 2 == 0 else 1
        ph = (lt * 1.4 + r.random()) % 1
        sx = 540 + side * 380
        xx = sx + (540 - sx) * ph + math.sin(ph * 9 + i) * 30
        yy = 1100 + math.sin(ph * math.pi) * -260 + ph * 300
        cash(ctx, xx, yy, 0.6, rot=ph * 6 + i)
    laptop(ctx, 540, 1560, 0.7, t)
    money_rain(ctx, t, 30, 12, t0=B_MONEY - 0.2, speed=900)
    if t > st:
        glow(ctx, 540, 900, 560, '#ffffff', 0.75 * max(0, 1 - (t - st) * 3))
        rr = random.Random(8)
        for i in range(22):
            ang = rr.uniform(0, 2 * math.pi)
            dd = (t - st) * rr.uniform(700, 1400)
            cash(ctx, 540 + math.cos(ang) * dd, 1200 + math.sin(ang) * dd, 1.0, rot=ang + t * 4)
    a0 = B_MONEY
    v = int(120_000_000 * ease(min(1, max(0, t - a0) / (st + 0.25 - a0))))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 560)
    ctx.scale(k * (1.0 + (0.14 * max(0, 1 - (t - st) * 4) if t > st else 0)), k)
    rrect(ctx, -510, -170, 1020, 340, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'${v:,}', 0, -30, 122, '#7CFC8A', lw=12)
    text(ctx, 'PAID TO HIM', 0, 100, 60, '#ffffff', lw=8)
    ctx.restore()


@shot(B_REAL, B_CLONE, z0=1.0, z1=1.12, pan=(-15, 0))
def s_real(ctx, t, lt):
    # the setup in one line: a REAL supplier in Taiwan shipping parts to both giants
    vgrad(ctx, 0, 0, W, H, '#0b2a33', '#06141a')
    # factory
    rrect(ctx, 130, 1180, 420, 360, 10)
    paint(ctx, '#3a4656', lw=8)
    for i in range(3):
        ctx.move_to(130 + i * 140, 1180)
        ctx.line_to(200 + i * 140, 1100)
        ctx.line_to(270 + i * 140, 1180)
        paint(ctx, '#4a5666', lw=6)
    rrect(ctx, 200, 1300, 90, 240, 6)
    paint(ctx, '#222833', lw=5)
    sign(ctx, 340, 940, 0.62)
    text(ctx, 'TAIWAN', 340, 1050, 54, '#9fe6da', lw=8)
    # destinations
    tower(ctx, 830, 160, 760, GOOG, 'GOOGLE', t)
    tower(ctx, 980, 140, 1150, FB, 'FB', t)
    # conveyor of boxes flying out along an arc
    for i in range(7):
        ph = (lt * 0.7 + i / 7) % 1
        x = 520 + ph * 360
        y = 1250 - math.sin(ph * math.pi) * 420 - ph * 120
        box(ctx, x, y, 0.75, 'PARTS')
    label_chip(ctx, 'THE REAL SUPPLIER', 540, 420, lt - 0.1, size=64)
    if t > W_at('real') - 0.05:
        stamp(ctx, 'REAL', 340, 790, t - W_at('real') + 0.05, col='#1f9d4a', size=90, rot=-0.1)


@shot(B_CLONE, B_TYPE, z0=1.15, z1=1.0, pan=(0, -20))
def s_clone(ctx, t, lt):
    # main character: hangs an identical sign on a bare office door - SAME NAME
    vgrad(ctx, 0, 0, W, H, '#0d1626', '#04060c')
    # top half: the real sign (cut-in)
    rrect(ctx, 60, 520, 960, 330, 30)
    paint(ctx, '#123a40', lw=6)
    text(ctx, 'THE REAL ONE (TAIWAN)', 540, 580, 40, '#9fe6da', lw=0)
    sign(ctx, 540, 720, 0.9)
    # bottom half: his copy, being lifted onto a door
    rrect(ctx, 60, 900, 960, 900, 30)
    paint(ctx, '#151a26', lw=6)
    rrect(ctx, 600, 1060, 300, 700, 10)
    paint(ctx, '#3a3226', lw=7)
    ctx.arc(860, 1420, 14, 0, 2 * math.pi)
    paint(ctx, '#e3b341', lw=3)
    glow(ctx, 300, 1300, 380, '#6fb3ff', 0.3)
    u = ease(min(1, lt / 1.2))
    sign(ctx, 540, 1050 + (1 - u) * 200, 0.9, shabby=True, rot=(1 - u) * 0.15)
    char(ctx, 300, 1780, 1.05, t, pose='up', mouth='smirk', brow='sly', look=(1, -1), **VILLAIN)
    label_chip(ctx, 'EVALDAS RIMASAUSKAS', 540, 1730, t - W_at('man') + 0.05, size=48)
    if t > W_at('Lithuania'):
        label_chip(ctx, 'FROM LITHUANIA', 750, 1250, t - W_at('Lithuania'), size=40, fg='#ffffff')
    if t > W_at('same'):
        stamp(ctx, 'SAME NAME', 540, 900, t - W_at('same'), col='#e02424', size=100, rot=-0.07)


@shot(B_TYPE, B_MAIL, z0=1.25, z1=1.05, pan=(0, 20))
def s_type(ctx, t, lt):
    # villain treatment: low angle, cold screen light from below, typing calmly with a sly smirk
    vgrad(ctx, 0, 0, W, H, '#050810', '#0c1830')
    for i in range(30):
        x = (i * 137) % W
        y = (i * 311) % 900
        ctx.arc(x, y, 2, 0, 2 * math.pi)
        ctx.set_source_rgba(0.6, 0.8, 1, 0.3)
        ctx.fill()
    glow(ctx, 540, 1150, 560, '#6fb3ff', 0.45)
    look = (1, 1) if (lt % 1.4) < 0.7 else (-1, 1)
    char(ctx, 540, 1700, 1.4, t, pose='give', mouth='smirk', brow='sly', look=look, **VILLAIN)
    laptop(ctx, 330, 1700, 0.9, t)
    laptop(ctx, 760, 1720, 0.9, t + 0.4)
    # keys clacking
    if int(t * 12) % 2 == 0:
        glow(ctx, 540, 1660, 80, '#ffffff', 0.25)
    label_chip(ctx, 'POSING AS QUANTA', 540, 420, t - W_at('posing') + 0.05, size=62, fg='#ff8a8a')


@shot(B_MAIL, B_BARS, z0=1.0, z1=1.14, pan=(0, -10))
def s_mail(ctx, t, lt):
    # the email lands in the staff inbox; NEW bank account gets highlighted; PAY NOW is clicked
    vgrad(ctx, 0, 0, W, H, '#e9eef6', '#c9d3e3')
    for i in range(6):
        ctx.rectangle(0, 300 + i * 260, W, 4)
        ctx.set_source_rgba(0.5, 0.55, 0.65, 0.2)
        ctx.fill()
    u = ease(min(1, lt / 0.4))
    email_card(ctx, 540, 1700 - 900 * u, 1.0, rot=(1 - u) * 0.3, hl=max(0, (t - W_at('new')) / 0.4))
    char(ctx, 540, 1950, 1.05, t, pose='point', mouth='smile', brow='neutral', look=(0, -1), **STAFF)
    tc = W_at('account.')
    if t > tc:
        k = pop(t - tc, 0.2)
        ctx.arc(540, 1000, 60 * k, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.6 * max(0, 1 - (t - tc) * 2))
        ctx.fill()
        stamp(ctx, 'PAID', 760, 620, t - tc - 0.1, col='#1f9d4a', size=110, rot=0.12)


@shot(B_BARS, B_TRAIL, z0=1.05, z1=1.0, pan=(0, 10))
def s_bars(ctx, t, lt):
    # screenshot moment: two cash towers; Facebook's smashes out of the frame with the tiny scammer on top
    vgrad(ctx, 0, 0, W, H, '#0b1f12', '#020805')
    glow(ctx, 540, 1700, 700, '#7CFC8A', 0.15)
    text(ctx, 'WHO PAID MORE?', 540, 330, 78, '#ffffff', lw=10)
    tg = W_at('twenty-three')
    tf = W_at('ninety-eight.')
    hg = 380 * ease(min(1, max(0, t - tg + 0.3) / 0.6))
    hf = 1500 * ease(min(1, max(0, t - tf + 0.15) / 0.7))
    if hf > 1200:
        char(ctx, 860, 1800 - hf + 200, 0.55, t, pose='up', mouth='smirk', brow='sly', look=(0, -1), bob=False,
             **VILLAIN)
    for (cx, h, lab, col, amt, ta) in ((300, hg, 'GOOGLE', GOOG, '$23M', tg), (780, hf, 'FACEBOOK', FB, '$98M', tf)):
        base = 1800
        n = int(h / 46)
        for j in range(n):
            cash(ctx, cx + math.sin(j * 1.7) * 10, base - 30 - j * 46, 1.5, rot=math.sin(j) * 0.05)
        rrect(ctx, cx - 190, base, 380, 90, 16)
        paint(ctx, col, lw=6)
        text(ctx, lab, cx, base + 45, 48, '#ffffff', lw=0)
        if h > 30:
            k = pop(t - ta, 0.25)
            ctx.save()
            ctx.translate(cx, max(620, base - h - 90))
            ctx.scale(k, k)
            rrect(ctx, -170, -60, 340, 120, 24)
            paint(ctx, '#000000', lw=0)
            text(ctx, amt, 0, 0, 84, '#7CFC8A', lw=0)
            ctx.restore()
    # guess flash between the reveals
    gq = W_at('Facebook?')
    if gq - 0.05 < t < tf:
        k = pop(t - gq + 0.05, 0.18)
        ctx.save()
        ctx.translate(760, 1150)
        ctx.scale(k, k)
        rrect(ctx, -250, -90, 500, 180, 30)
        paint(ctx, '#ffd23f', lw=8)
        text(ctx, 'GUESS? 👇', 0, 0, 80, '#1d1d2b', lw=0)
        ctx.restore()


@shot(B_TRAIL, B_ARREST, z0=1.0, z1=1.2, pan=(0, 0))
def s_trail(ctx, t, lt):
    # but money leaves a trail: a glowing cash trail hops across a dark map and turns back toward him
    vgrad(ctx, 0, 0, W, H, '#05070d', '#0f1424')
    pts = [(300, 760, 'LATVIA'), (520, 1100, 'CYPRUS'), (360, 1330, 'HUNGARY'), (820, 1000, 'HONG KONG'),
           (640, 1540, '')]
    for i in range(6):
        ctx.arc(200 + i * 140, 1200 + math.sin(i) * 300, 180, 0, 2 * math.pi)
        ctx.set_source_rgba(0.2, 0.3, 0.45, 0.25)
        ctx.fill()
    u = min(1, lt / 1.5) * (len(pts) - 1)
    for i in range(len(pts) - 1):
        if u <= i:
            break
        f = min(1, u - i)
        x0, y0, _ = pts[i]
        x1, y1, _ = pts[i + 1]
        ctx.move_to(x0, y0)
        ctx.line_to(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)
        ctx.set_source_rgba(1, 0.3, 0.3, 0.9)
        ctx.set_line_width(12)
        ctx.set_dash([30, 18])
        ctx.stroke()
        ctx.set_dash([])
    for i, (x, y, lab) in enumerate(pts):
        if u >= i - 0.01 and lab:
            glow(ctx, x, y, 90, '#ff5c5c', 0.5)
            ctx.arc(x, y, 18, 0, 2 * math.pi)
            paint(ctx, '#ff5c5c', lw=4)
            text(ctx, lab, x, y - 55, 40, '#ffffff', lw=8)
    if u >= len(pts) - 1.05:
        glow(ctx, 640, 1540, 160, '#ffd23f', 0.6)
        char(ctx, 640, 1800, 0.6, t, pose='shrug', mouth='o', brow='sad', look=(0, -1), **VILLAIN)
    label_chip(ctx, 'MONEY LEAVES A TRAIL', 540, 420, lt - 0.05, size=60)


@shot(B_ARREST, B_FACED, z0=1.15, z1=1.0, pan=(0, -15))
def s_arrest(ctx, t, lt):
    # arrested + flown to New York: cuffs snap, a plane crosses to the skyline
    vgrad(ctx, 0, 0, W, H, '#0d1428', '#1d2a4a')
    police_lights(ctx, t, 0.9)
    # skyline
    for i in range(12):
        hgt = 260 + (i * 97) % 420
        rrect(ctx, i * 92, 1500 - hgt, 84, hgt + 500, 6)
        paint(ctx, '#18203a', lw=4)
        for j in range(int(hgt / 60)):
            ctx.rectangle(i * 92 + 20, 1530 - hgt + j * 60, 18, 24)
            ctx.set_source_rgba(1, 0.9, 0.6, 0.35)
            ctx.fill()
    ta = W_at('arrested')
    if t < W_at('flown') - 0.1:
        char(ctx, 540, 1850, 1.15, t, pose='down', mouth='o', brow='sad', look=(0, 0), **VILLAIN)
        cuffs(ctx, 540, 1500, 0.9 * pop(t - ta, 0.2))
        if t > ta:
            stamp(ctx, 'ARRESTED', 540, 760, t - ta, col='#e02424', size=110, rot=-0.08)
    else:
        u = ease(min(1, (t - W_at('flown') + 0.1) / 1.0))
        plane(ctx, -200 + 1500 * u, 900 - 200 * u, 1.2, rot=-0.15)
        label_chip(ctx, 'FLOWN TO NEW YORK', 540, 420, t - W_at('New'), size=62)


@shot(B_FACED, B_TWIST, z0=1.0, z1=1.12, pan=(0, -10))
def s_faced(ctx, t, lt):
    # he faced up to 30 years: a giant prison calendar looms over him
    vgrad(ctx, 0, 0, W, H, '#20140e', '#0d0806')
    glow(ctx, 540, 900, 600, '#ffcf5c', 0.18)
    k = pop(t - W_at('thirty') + 0.05, 0.3)
    if k > 0:
        calendar(ctx, 540, 900, 1.35 * k, 30, rot=-0.04)
    char(ctx, 540, 1880, 0.9, t, pose='down', mouth='o', brow='sad', look=(0, -1), **VILLAIN)
    label_chip(ctx, 'HE FACED UP TO', 540, 330, lt - 0.05, size=62, fg='#ffffff')


@shot(B_TWIST, B_CARD, z0=1.15, z1=1.0, pan=(0, 15))
def s_twist(ctx, t, lt):
    # twist staging: the judge's gavel slams, calendar pages rip away 30 -> 5
    vgrad(ctx, 0, 0, W, H, '#2a1206', '#0d0806')
    tf = W_at('five.')
    text(ctx, 'THE JUDGE GAVE HIM...', 540, 330, 70, '#ffffff', lw=10)
    if t < tf - 0.05:
        num = 30 - int(25 * ease(min(1, max(0, t - B_TWIST - 0.2) / (tf - B_TWIST - 0.3))))
        calendar(ctx, 540, 950, 1.35, num, rot=math.sin(t * 30) * 0.01)
        r = random.Random(3)
        for i in range(10):
            ph = ((t - B_TWIST) * 1.8 + r.random()) % 1
            ctx.save()
            ctx.translate(540 + ph * r.uniform(-700, 700), 950 - ph * 900)
            ctx.rotate(ph * 6)
            rrect(ctx, -90, -110, 180, 220, 10)
            paint(ctx, '#ffffff', lw=4)
            ctx.restore()
        gavel(ctx, 880, 1500, 1.0, -0.9 + 0.5 * ease(min(1, max(0, t - tf + 0.4) / 0.35)))
    else:
        lt2 = t - tf + 0.05
        glow(ctx, 540, 950, 600, '#ffffff', 0.8 * max(0, 1 - lt2 * 3))
        calendar(ctx, 540, 950, 1.35 * (1 + 0.15 * max(0, 1 - lt2 * 4)), 5, col='#1f9d4a')
        gavel(ctx, 880, 1500, 1.0, -0.4)
        stamp(ctx, 'ONLY 5', 540, 1730, lt2 - 0.15, col='#e02424', size=120, rot=-0.08)


@shot(B_CARD, B_SHARE, z0=1.12, z1=1.0, pan=(0, 20))
def s_card(ctx, t, lt):
    # Test 2 arm A: pick-a-side card
    vgrad(ctx, 0, 0, W, H, '#1f9d4a', '#b3262d')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.fill()
    text(ctx, 'HE FACED 30. GOT 5.', 540, 330, 66, '#ffffff', lw=10)
    k = pop(lt - 0.1, 0.25)
    if k > 0:
        ctx.save()
        ctx.translate(540, 820)
        ctx.scale(k, k)
        rrect(ctx, -470, -260, 940, 520, 40)
        paint(ctx, '#111111', lw=0)
        text(ctx, '5 YEARS:', 0, -180, 64, '#ffd23f')
        rrect(ctx, -420, -100, 380, 200, 30)
        paint(ctx, '#2f9e44', lw=6)
        text(ctx, 'FAIR', -230, 0, 96, '#ffffff', lw=8)
        text(ctx, 'or', 0, 0, 56, '#ffffff')
        rrect(ctx, 40, -100, 380, 200, 30)
        paint(ctx, '#e02424', lw=6)
        text(ctx, 'TOO', 230, -40, 72, '#ffffff', lw=8)
        text(ctx, 'LIGHT?', 230, 45, 72, '#ffffff', lw=8)
        bob = math.sin(lt * 10) * 12
        ctx.move_to(-40, 170 + bob)
        ctx.line_to(40, 170 + bob)
        ctx.line_to(0, 235 + bob)
        ctx.close_path()
        paint(ctx, '#ffd23f', lw=0)
        ctx.restore()


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    # spoken share line on a phone share sheet
    vgrad(ctx, 0, 0, W, H, '#0e1a2e', '#04070f')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    invoice(ctx, 0, -230, 0.32, newacct=False)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -200, 50, 400, 150, 26)
    paint(ctx, QCOL, lw=0)
    text(ctx, 'Friend who', 0, 100, 40, '#ffffff')
    text(ctx, 'pays every invoice', 0, 155, 34, '#ffffff')
    if k > 0:
        ctx.save()
        ctx.translate(0, 300)
        ctx.scale(k, k)
        ctx.arc(0, 0, 70, 0, 2 * math.pi)
        paint(ctx, '#2f9e44', lw=0)
        text(ctx, 'SEND', 0, 0, 34, '#ffffff')
        ctx.restore()
    ctx.restore()


@shot(TEASE_A, D, z0=1.0, z1=1.08)
def s_tease(ctx, t, lt):
    set_dark(ctx, '#0a1020', '#1d2740')
    glow(ctx, 540, 900, 600, '#ffd23f', 0.18)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    rrect(ctx, -440, -300, 880, 600, 36)
    paint(ctx, '#f2c94c', lw=8)
    rrect(ctx, -440, -360, 320, 90, 20)
    paint(ctx, '#f2c94c', lw=8)
    text(ctx, 'NEXT FILE', 0, -190, 84, '#1d1d2b')
    text(ctx, 'She sold JPMorgan', 0, -60, 58, '#1d1d2b')
    text(ctx, '4 million fake customers...', 0, 20, 48, '#1d1d2b')
    text(ctx, '...for $175 MILLION', 0, 150, 58, '#b3262d')
    ctx.restore()


def build_chunks():
    chunks, cur = [], []
    for w, s, e in WORDS:
        cur.append((w, s, e))
        if len(cur) >= 3 or w.endswith(('.', ',', '?', '…')) or len(''.join(x[0] for x in cur)) > 14:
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
    # small corner chip only: it must not compete with the hook
    ctx.save()
    rrect(ctx, 40, 120, 300, 64, 18)
    ctx.set_source_rgba(0, 0, 0, 0.55)
    ctx.fill()
    rrect(ctx, 58, 136, 44, 32, 5)
    paint(ctx, '#f2c94c', lw=3)
    text(ctx, 'CASE FILE #010', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6   # long cover so the IG/TikTok thumbnail offset can't land on the tease card


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#0e1a2e', '#04070f')
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 1100)
        ctx.line_to(540 + math.cos(a) * 1600, 1100 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1100 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(0.5, 1, 0.6, 0.06)
        ctx.fill()
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #010', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $120 MILLION', 540, 540, 104, '#ffd23f', lw=16)
    text(ctx, 'GOOGLE & FACEBOOK', 540, 670, 96, '#ffffff', lw=16)
    text(ctx, 'FAKE BILL SCAM', 540, 795, 100, '#ffffff', lw=16)
    invoice(ctx, 790, 1300, 0.5, rot=0.08)
    char(ctx, 300, 1600, 0.95, 0.5, pose='hips', mouth='smirk', brow='sly', look=(1, 0), bob=False, **VILLAIN)
    stamp(ctx, 'PAID', 800, 1330, 1.0, col='#1f9d4a', size=110, rot=-0.2)
    stamp(ctx, 'BUSTED', 560, 1010, 1.0, size=120, rot=-0.1)
    text(ctx, 'He faced 30 years. Got 5.', 540, 1640, 60, '#ffffff', lw=10)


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


HITS = [W_at('Facebook'), W_at('fake'), W_at('million'), W_at('real'), W_at('same'), W_at('account.'),
        W_at('twenty-three'), W_at('ninety-eight.'), W_at('arrested'), W_at('thirty'), W_at('five.')]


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

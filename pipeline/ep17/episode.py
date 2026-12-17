"""Case Files #017 - $17M Apple inside job (Dhirendra Prasad, ex-Apple buyer). Renders video (no audio)."""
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


ORANGE = '#ff7a1a'
GOLD = '#ffd23f'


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


def rays(ctx, cx, cy, t, col=(1, 1, 1), a=0.06, n=14, spd=0.5):
    for i in range(n):
        an = i / n * 2 * math.pi + t * spd
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.cos(an) * 1700, cy + math.sin(an) * 1700)
        ctx.line_to(cx + math.cos(an + 0.17) * 1700, cy + math.sin(an + 0.17) * 1700)
        ctx.close_path()
        ctx.set_source_rgba(col[0], col[1], col[2], a)
        ctx.fill()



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



def gavel(ctx, x, y, s, ang):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    rrect(ctx, -18, -20, 36, 300, 14)
    paint(ctx, '#7a4a26', lw=6)
    rrect(ctx, -110, -90, 220, 90, 20)
    paint(ctx, '#8b5a2b', lw=7)
    ctx.restore()


def calendar(ctx, x, y, s, label, sub='', col='#b3262d'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -220, -200, 440, 400, 30)
    paint(ctx, '#ffffff', lw=8)
    rrect(ctx, -220, -200, 440, 110, 30)
    paint(ctx, col, lw=8)
    text(ctx, 'PRISON', 0, -145, 52, '#ffffff', lw=0)
    text(ctx, label, 0, 30, 150, '#1d1d2b', lw=0)
    if sub:
        text(ctx, sub, 0, 140, 48, '#1d1d2b', lw=0)
    ctx.restore()



# ---------------------------------------------------------------- #017 props
RED = '#ff5c5c'
GREEN = '#7CFC8A'
BOARD = '#1f7a4a'
STEEL = '#c9ced8'


def motherboard(ctx, x, y, s, rot=0.0, tag=None):
    """Generic phone logic board (no logo), centre (x, y), 220x120 at s=1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -110, -60, 220, 120, 14)
    paint(ctx, BOARD, lw=5)
    for cx_, cy_, w_, h_ in ((-80, -38, 56, 40), (-10, -40, 40, 40), (40, -36, 52, 30), (-70, 12, 34, 34),
                             (-20, 14, 70, 30), (64, 8, 30, 40)):
        rrect(ctx, cx_, cy_, w_, h_, 4)
        paint(ctx, '#1d1d24', lw=2)
    for i in range(7):
        ctx.move_to(-100 + i * 30, 52)
        ctx.line_to(-100 + i * 30, 60)
    ctx.set_source_rgba(0.95, 0.8, 0.3, 1)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(-96, -4)
    ctx.line_to(96, -4)
    ctx.set_source_rgba(0.95, 0.8, 0.3, 0.6)
    ctx.set_line_width(2)
    ctx.stroke()
    if tag:
        rrect(ctx, 40, -96, 120, 50, 10)
        paint(ctx, '#ffffff', lw=3)
        text(ctx, tag, 100, -71, 26, '#b3262d', lw=0)
    ctx.restore()


def invoice(ctx, x, y, s, rot=0.0, amount='$17,000,000', to='APPLE', item='REPAIR PARTS', head='INVOICE'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -260, -340, 520, 680, 14)
    paint(ctx, '#fbfbf7', lw=7)
    rrect(ctx, -260, -340, 520, 110, 14)
    paint(ctx, '#1d1d2b', lw=7)
    text(ctx, head, 0, -285, 62, '#ffffff', lw=0)
    text(ctx, 'BILL TO:', -130, -180, 34, '#6a6f7c', lw=0)
    text(ctx, to, 90, -180, 44, '#1d1d2b', lw=0)
    text(ctx, 'ITEM:', -150, -110, 34, '#6a6f7c', lw=0)
    text(ctx, item, 60, -110, 34, '#1d1d2b', lw=0)
    for i in range(4):
        ctx.rectangle(-210, -40 + i * 44, 420, 8)
        ctx.set_source_rgba(0.85, 0.86, 0.9, 1)
        ctx.fill()
    ctx.rectangle(-220, 170, 440, 6)
    ctx.set_source_rgba(0.1, 0.1, 0.15, 1)
    ctx.fill()
    text(ctx, 'TOTAL', -140, 240, 38, '#1d1d2b', lw=0)
    text(ctx, amount, 80, 240, 52 if len(amount) > 9 else 60, '#b3262d', lw=0)
    ctx.restore()


def prasad(ctx, x, y, s, t, mouth='smirk', brow='sly', pose='hips', look=(1, 0), talk=False):
    """Ex-Apple buyer: grey polo, lanyard BUYER badge, rectangular glasses, neat short dark hair."""
    char(ctx, x, y, s, t, skin='brown', hair='short', hair_col='#1b1a1c', shirt='#7d8796', pants='#2a2f45',
         mouth=mouth, brow=brow, look=look, pose=pose, seed=4, bob=False, talk=talk, stache=True,
         stache_col='#2a2224')
    r = 120 * s
    hx_, hy = x, y - 150 * s - 190 * s - r * 0.82
    ey = hy - r * 0.05
    for sx in (-1, 1):
        rrect(ctx, hx_ + sx * r * 0.34 - r * 0.25, ey - r * 0.17, r * 0.5, r * 0.32, r * 0.06)
        ctx.set_source_rgba(0.1, 0.1, 0.12, 1)
        ctx.set_line_width(r * 0.05)
        ctx.stroke()
    ctx.move_to(hx_ - r * 0.09, ey - r * 0.03)
    ctx.line_to(hx_ + r * 0.09, ey - r * 0.03)
    ctx.stroke()
    # lanyard + badge
    ty = y - 150 * s
    ctx.move_to(x - 40 * s, ty - 185 * s)
    ctx.line_to(x, ty - 90 * s)
    ctx.line_to(x + 40 * s, ty - 185 * s)
    ctx.set_source_rgba(0.2, 0.45, 0.9, 1)
    ctx.set_line_width(7 * s)
    ctx.stroke()
    rrect(ctx, x - 38 * s, ty - 95 * s, 76 * s, 60 * s, 8 * s)
    paint(ctx, '#ffffff', lw=4)
    text(ctx, 'BUYER', x, ty - 65 * s, 20 * s, '#1d1d2b', lw=0)


def office_bg(ctx, t, night=False):
    if night:
        vgrad(ctx, 0, 0, W, H, '#0b1220', '#03060b')
    else:
        vgrad(ctx, 0, 0, W, H, '#eef2f7', '#c9d2de')
    for i in range(4):  # big glass panes
        ctx.rectangle(40 + i * 260, 260, 220, 900)
        ctx.set_source_rgba(1, 1, 1, 0.05 if night else 0.35)
        ctx.fill()
    ctx.rectangle(0, 1380, W, 540)
    paint(ctx, '#1b2230' if night else '#d9dee6', lw=0)


def warehouse(ctx, x, y, s, label='APPLE WAREHOUSE', col='#f4f6f9'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-220, 0)
    ctx.line_to(-220, -260)
    ctx.line_to(0, -360)
    ctx.line_to(220, -260)
    ctx.line_to(220, 0)
    ctx.close_path()
    paint(ctx, col, lw=8)
    rrect(ctx, -90, -150, 180, 150, 6)
    paint(ctx, '#9aa3b2', lw=6)
    for i in range(4):
        ctx.rectangle(-90, -150 + i * 36, 180, 4)
        ctx.set_source_rgba(0.3, 0.33, 0.4, 1)
        ctx.fill()
    text(ctx, label, 0, -210, 34, '#1d1d2b', lw=0)
    ctx.restore()


def envelope(ctx, x, y, s, rot=0.0, label='BONUS', col='#f6e7b8'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -120, -75, 240, 150, 10)
    paint(ctx, col, lw=5)
    ctx.move_to(-120, -75)
    ctx.line_to(0, 10)
    ctx.line_to(120, -75)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(4)
    ctx.stroke()
    text(ctx, label, 0, 40, 34, '#2f6b2f', lw=0)
    ctx.restore()


def arrow_arc(ctx, cx, cy, r, a0, a1, col=(1, 0.82, 0.25), lw=18):
    ctx.arc(cx, cy, r, a0, a1)
    ctx.set_source_rgba(col[0], col[1], col[2], 0.9)
    ctx.set_line_width(lw)
    ctx.stroke()
    ex, ey = cx + math.cos(a1) * r, cy + math.sin(a1) * r
    tang = a1 + math.pi / 2
    ctx.move_to(ex + math.cos(tang) * 40, ey + math.sin(tang) * 40)
    ctx.line_to(ex + math.cos(tang + 2.4) * 34, ey + math.sin(tang + 2.4) * 34)
    ctx.line_to(ex + math.cos(tang - 2.4) * 34, ey + math.sin(tang - 2.4) * 34)
    ctx.close_path()
    ctx.fill()


# ---------------------------------------------------------------- beats
B_JOLT = W_at('By') - 0.12
B_JOB = W_at('His') - 0.08
B_NAME = W_at('Dhirendra') - 0.1
B_TOOK = W_at('They') - 0.08
B_FAKE = W_at('Fake') - 0.08
B_DODGE = W_at('He', 2) - 0.08
B_YEARS = W_at('For') - 0.08
B_IRS = W_at('Then') - 0.08
B_PRISON = W_at('Three') - 0.08
B_OPIN = W_at('Honestly?') - 0.08
B_TWIST = W_at('The') - 0.06
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_JOLT, z0=1.12, z1=1.0, pan=(0, -14), punch=False)
def s_hook(ctx, t, lt):
    # STRAIGHT OPENER (Test 3 arm B reel 1): a giant $17,000,000 invoice slams across a sleek desk, PAID stamp,
    # cash bursting out of it. No fake-out.
    vgrad(ctx, 0, 0, W, H, '#0f1a2a', '#05080f')
    rays(ctx, 540, 1150, t, col=(0.6, 0.85, 1), a=0.07, spd=0.5)
    glow(ctx, 540, 1150, 620, '#7fc8ff', 0.35)
    # desk edge
    ctx.rectangle(0, 1560, W, 360)
    paint(ctx, '#e9edf3', lw=0)
    k = ease(min(1, t / 0.45))
    ix = 540 + (1 - k) * 140
    rot = -0.06 + (1 - k) * 0.22 + 0.015 * math.sin(t * 3)
    sc = 1.05 + (1 - k) * 0.25 + 0.03 * math.sin(t * 2)
    # cash bursting out from behind the invoice
    tm = W_at('million')
    if t > tm - 0.1:
        rr = random.Random(3)
        l2 = t - tm + 0.1
        for i in range(26):
            ph = min(1.6, l2 * rr.uniform(0.7, 1.3))
            ang = rr.uniform(-math.pi, 0)
            sp = rr.uniform(500, 950)
            cash(ctx, 540 + math.cos(ang) * sp * ph, 1020 + math.sin(ang) * sp * ph * 0.8 + 500 * ph * ph,
                 0.8, rot=rr.uniform(-2, 2) + l2 * 2)
    cnt = int(17_000_000 * (0.35 + 0.65 * ease(min(1, t / (tm + 0.3)))))
    invoice(ctx, ix, 1020, sc, rot=rot, amount=f'${cnt:,}')
    motherboard(ctx, ix - 150 * sc, 1020 - 330 * sc, 0.8 * sc, rot=-0.3)
    ts = W_at('stole')
    if t > ts:
        stamp(ctx, 'PAID', ix + 120, 1110, t - ts, col='#2f9e44', size=120, rot=-0.2)
    ta = W_at('Apple.')
    if t > ta - 0.05:
        stamp(ctx, 'STOLEN', 380, 860, t - ta + 0.05, col='#e02424', size=110, rot=0.12)
    # hook text from frame 1
    rrect(ctx, 50, 270, 980, 340, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'HE STOLE', 540, 345, 66, '#ffffff', lw=10)
    text(ctx, '$17,000,000', 540, 445, 110, GREEN, lw=10)
    text(ctx, 'FROM APPLE', 540, 545, 70, '#ffd23f', lw=10)


@shot(B_JOLT, B_JOB, z0=1.3, z1=1.02, pan=(0, -16))
def s_jolt(ctx, t, lt):
    # second jolt: the loop - Apple's own parts leave its warehouse and get sold right back to Apple, cash cannon
    vgrad(ctx, 0, 0, W, H, '#151c2b', '#06080e')
    glow(ctx, 540, 1100, 650, '#ffd23f', 0.18)
    warehouse(ctx, 260, 1500, 1.0, 'APPLE WAREHOUSE')
    warehouse(ctx, 830, 1500, 0.8, 'SUPPLIER', col='#c8a36a')
    arrow_arc(ctx, 545, 1250, 330, math.pi * 1.15, math.pi * 1.85)
    arrow_arc(ctx, 545, 1350, 330, math.pi * 0.2, math.pi * 0.8, col=(0.5, 1, 0.55))
    for i in range(4):  # boards travelling the loop
        ph = ((t - B_JOLT) * 0.7 + i / 4) % 1.0
        if ph < 0.5:
            a = math.pi * (1.15 + 0.7 * ph * 2)
            motherboard(ctx, 545 + math.cos(a) * 330, 1250 + math.sin(a) * 330, 0.55, rot=a)
        else:
            a = math.pi * (0.2 + 0.6 * (ph - 0.5) * 2)
            motherboard(ctx, 545 + math.cos(a) * 330, 1350 + math.sin(a) * 330, 0.55, rot=a, tag='$$$')
    to = W_at('own')
    if t > to - 0.1:
        label_chip(ctx, 'ITS OWN PARTS', 540, 780, t - to + 0.1, size=72, fg='#1d1d2b', bg='#ffd23f')
    tp = W_at('parts!')
    if t > tp - 0.05:
        money_rain(ctx, t, 30, 7, t0=tp - 0.3, speed=900)
        glow(ctx, 540, 900, 700, '#ffffff', 0.8 * max(0, 1 - (t - tp) * 3))
        stamp(ctx, 'SOLD BACK TO APPLE', 540, 1020, t - tp + 0.05, col='#e02424', size=76, rot=-0.08)
    label_chip(ctx, 'SELLING APPLE...', 540, 640, lt, size=64, fg='#ffffff', bg='#000000')


@shot(B_JOB, B_NAME, z0=1.22, z1=1.0, pan=(0, 16))
def s_job(ctx, t, lt):
    # character treatment: the inside man - low angle at his clean white desk, cool laptop rim light, sly smile
    office_bg(ctx, t)
    rays(ctx, 540, 520, t, col=(0.6, 0.85, 1), a=0.05, spd=0.2)
    # shelves of repair parts behind him
    for row in range(3):
        rrect(ctx, 60, 620 + row * 170, 960, 16, 4)
        paint(ctx, '#aab3c1', lw=3)
        for c in range(6):
            motherboard(ctx, 140 + c * 160, 580 + row * 170, 0.45, rot=0.0)
    prasad(ctx, 540, 1560, 1.1, t, mouth='smirk', brow='sly', pose='hips', look=(0.5, 0))
    # desk + laptop glow
    rrect(ctx, 80, 1430, 920, 60, 10)
    paint(ctx, '#ffffff', lw=6)
    rrect(ctx, 640, 1250, 300, 190, 14)
    paint(ctx, '#2a2f3a', lw=6)
    glow(ctx, 790, 1340, 200, '#7fc8ff', 0.5)
    label_chip(ctx, 'HIS JOB', 540, 330, lt, size=72, fg='#1d1d2b', bg='#ffd23f')
    tb = W_at('Buying')
    if t > tb - 0.1:
        label_chip(ctx, 'BUY REPAIR PARTS FOR APPLE', 540, 450, t - tb + 0.1, size=48, fg='#ffffff', bg='#000000')
        rr = random.Random(5)
        for i in range(5):  # parts flying into his cart
            ph = min(1, max(0, (t - tb) * 1.4 - i * 0.15))
            motherboard(ctx, 1000 - ph * 700 + rr.uniform(-40, 40), 700 + ph * 500, 0.5, rot=ph * 3)


@shot(B_NAME, B_TOOK, z0=1.0, z1=1.12, pan=(-14, 0))
def s_name(ctx, t, lt):
    # name label during an action shot: the handshake with two shadowy suppliers under one desk lamp
    office_bg(ctx, t, night=True)
    glow(ctx, 540, 900, 520, '#ffc45c', 0.35)
    ctx.move_to(540, 380)
    ctx.line_to(260, 1300)
    ctx.line_to(820, 1300)
    ctx.close_path()
    ctx.set_source_rgba(1, 0.85, 0.5, 0.08)
    ctx.fill()
    prasad(ctx, 300, 1600, 0.95, t, mouth='grin', brow='sly', pose='give', look=(1, 0))
    for i, x in enumerate((700, 900)):  # suppliers as dark silhouettes (charged separately; not drawn as faces)
        ctx.save()
        ctx.translate(x, 1600)
        ctx.scale(0.9 - i * 0.1, 0.9 - i * 0.1)
        for sx in (-1, 1):
            rrect(ctx, sx * 30 - 22, -150, 44, 150, 16)
            paint(ctx, '#101219', lw=4)
        rrect(ctx, -90, -360, 180, 220, 60)
        paint(ctx, '#1a1d26', lw=5)
        ctx.arc(0, -440, 95, 0, 2 * math.pi)
        paint(ctx, '#1a1d26', lw=5)
        ctx.restore()
    th = W_at('teamed')
    if t > th:  # handshake spark
        glow(ctx, 560, 1170, 120 + 30 * math.sin(t * 10), '#ffd23f', 0.6)
    label_chip(ctx, 'DHIRENDRA PRASAD', 540, 330, lt, size=70, fg='#1d1d2b', bg='#ffd23f')
    label_chip(ctx, 'APPLE BUYER · 2008–2018', 540, 450, lt - 0.25, size=44, fg='#ffffff', bg='#000000')
    tw = W_at('two')
    if t > tw - 0.1:
        label_chip(ctx, '+ 2 PARTS SUPPLIERS', 760, 760, t - tw + 0.1, size=44, fg='#ffffff', bg='#b3262d')


@shot(B_TOOK, B_FAKE, z0=1.25, z1=1.0, pan=(0, 10))
def s_took(ctx, t, lt):
    ta = W_at('and')
    if t < ta - 0.05:
        # parts slip out the back door of Apple's own warehouse
        vgrad(ctx, 0, 0, W, H, '#dfe5ee', '#9aa6b8')
        for row in range(4):
            rrect(ctx, 0, 560 + row * 220, W, 18, 4)
            paint(ctx, '#7d8796', lw=3)
            for c in range(7):
                rrect(ctx, 30 + c * 150, 440 + row * 220, 120, 120, 6)
                paint(ctx, '#f6f7fa', lw=4)
                text(ctx, 'PARTS', 90 + c * 150, 500 + row * 220, 22, '#6a6f7c', lw=0)
        rrect(ctx, 760, 1280, 260, 420, 8)
        paint(ctx, '#2a2f3a', lw=6)
        text(ctx, 'BACK DOOR', 890, 1250, 34, '#1d1d2b', lw=0)
        for i in range(5):
            ph = ((t - B_TOOK) * 1.2 + i / 5) % 1.0
            motherboard(ctx, 200 + ph * 760, 1500 - math.sin(ph * math.pi) * 160, 0.7, rot=ph * 2)
        label_chip(ctx, "APPLE'S OWN WAREHOUSE", 540, 330, lt, size=58, fg='#ffffff', bg='#000000')
    else:
        # SCREENSHOT MOMENT: the receipt where Apple buys back its own motherboard
        l2 = t - ta + 0.05
        vgrad(ctx, 0, 0, W, H, '#2a0f12', '#0b0406')
        rays(ctx, 540, 1000, t, col=(1, 0.5, 0.5), a=0.07, spd=0.5)
        k = pop(l2, 0.3)
        ctx.save()
        ctx.translate(540, 1050)
        ctx.scale(k, k)
        invoice(ctx, 0, 0, 1.25, rot=-0.03, amount='$$$', item="APPLE'S PARTS", head='BILL TO APPLE')
        motherboard(ctx, 0, 30, 1.2)
        ctx.restore()
        tg = W_at('again.')
        if t > tg - 0.05:
            stamp(ctx, 'PAID TWICE', 540, 1500, t - tg + 0.05, col='#e02424', size=110, rot=-0.1)
        label_chip(ctx, 'SOLD TO APPLE: ITS OWN PARTS', 540, 330, l2, size=48, fg='#1d1d2b', bg='#ffd23f')


@shot(B_FAKE, B_DODGE, z0=1.0, z1=1.1, pan=(0, -12))
def s_fake(ctx, t, lt):
    # three rapid beats: fake invoices, kickbacks, empty boxes
    vgrad(ctx, 0, 0, W, H, '#151a24', '#07090d')
    tk = W_at('Kickbacks.')
    tp = W_at('Parts')
    rr = random.Random(9)
    for i in range(7):  # invoices fluttering
        ph = (t - B_FAKE) * 0.5 + i * 0.13
        invoice(ctx, 180 + (i % 3) * 360 + 30 * math.sin(t * 2 + i), 560 + (i // 3) * 260 + 20 * math.cos(t * 3 + i),
                0.36, rot=rr.uniform(-0.4, 0.4) + 0.2 * math.sin(ph * 3), amount='$$$$')
    stamp(ctx, 'FAKE INVOICES', 540, 760, lt - 0.05, col='#e02424', size=86, rot=-0.08)
    if t > tk - 0.1:
        l2 = t - tk + 0.1
        k = pop(l2, 0.25)
        ctx.save()
        ctx.translate(300, 1080)
        ctx.scale(k, k)
        envelope(ctx, 0, 0, 1.3, rot=-0.15 + 0.05 * math.sin(t * 4), label='$$$', col='#c9a46b')
        for j in range(3):
            cash(ctx, -40 + j * 40, -90 - j * 10, 0.6, rot=-0.3 + j * 0.2)
        ctx.restore()
        label_chip(ctx, 'KICKBACKS', 300, 1270, l2, size=56, fg='#1d1d2b', bg='#ffd23f')
    if t > tp - 0.1:
        l3 = t - tp + 0.1
        k = pop(l3, 0.25)
        ctx.save()
        ctx.translate(790, 1080)
        ctx.scale(k, k)
        rrect(ctx, -170, -110, 340, 220, 8)
        paint(ctx, '#c89a62', lw=6)
        rrect(ctx, -150, -95, 300, 180, 6)
        paint(ctx, '#2b2016', lw=0)
        text(ctx, 'EMPTY', 0, 0, 48, '#c89a62', lw=0)
        ctx.restore()
        label_chip(ctx, 'NEVER ARRIVED', 790, 1270, l3, size=52, fg='#ffffff', bg='#b3262d')


@shot(B_DODGE, B_YEARS, z0=1.25, z1=1.02, pan=(0, 12))
def s_dodge(ctx, t, lt):
    # he knew the alarms: red laser grid "FRAUD CHECKS", he limbos under them with a sly grin
    vgrad(ctx, 0, 0, W, H, '#140608', '#030103')
    for i in range(6):
        y0 = 650 + i * 130 + 30 * math.sin(t * 2 + i)
        ctx.move_to(0, y0)
        ctx.line_to(W, y0 + 120 * math.sin(i))
        ctx.set_source_rgba(1, 0.15, 0.2, 0.75)
        ctx.set_line_width(7)
        ctx.stroke()
        ctx.move_to(0, y0)
        ctx.line_to(W, y0 + 120 * math.sin(i))
        ctx.set_source_rgba(1, 0.2, 0.25, 0.18)
        ctx.set_line_width(28)
        ctx.stroke()
    td = W_at('dodged')
    px = 200 + ease(min(1, max(0, (t - B_DODGE) / (td + 0.4 - B_DODGE)))) * 640
    prasad(ctx, px, 1640, 0.85, t, mouth='grin', brow='sly', pose='hips', look=(1, 0))
    label_chip(ctx, "APPLE'S FRAUD CHECKS", 540, 330, lt, size=56, fg='#ffffff', bg='#b3262d')
    tk = W_at('knew')
    if t > tk - 0.1:
        label_chip(ctx, 'HE KNEW HOW THEY WORK', 540, 450, t - tk + 0.1, size=48, fg='#1d1d2b', bg='#ffd23f')
    if t > td - 0.05:
        stamp(ctx, 'DODGED', 540, 1000, t - td + 0.05, col='#2f9e44', size=130, rot=-0.12)


@shot(B_YEARS, B_IRS, z0=1.0, z1=1.12, pan=(0, -10))
def s_years(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1d2438', '#0a0d16')
    yr = 2011 + int(min(7, (t - B_YEARS) / (W_at('years.') + 0.1 - B_YEARS) * 7))
    k = pop(lt, 0.2)
    ctx.save()
    ctx.translate(540, 960)
    ctx.scale(k, k)
    rrect(ctx, -330, -320, 660, 640, 40)
    paint(ctx, '#ffffff', lw=10)
    rrect(ctx, -330, -320, 660, 150, 40)
    paint(ctx, '#2f6fd6', lw=10)
    text(ctx, 'YEAR', 0, -245, 60, '#ffffff', lw=0)
    text(ctx, str(yr), 0, 40, 200, '#1d1d2b', lw=0)
    ctx.restore()
    for i in range(6):  # flying calendar pages
        ph = ((t - B_YEARS) * 2 + i / 6) % 1
        rrect(ctx, 540 + ph * 600 * (1 if i % 2 else -1) - 60, 960 - ph * 700 - 40, 120, 80, 6)
        ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - ph))
        ctx.fill()
    label_chip(ctx, '8 YEARS', 540, 400, t - W_at('eight') + 0.1, size=90, fg='#1d1d2b', bg='#ffd23f')


@shot(B_IRS, B_PRISON, z0=1.3, z1=1.05, pan=(0, -10))
def s_irs(ctx, t, lt):
    # IRS investigators' flashlights sweep a dark office and land on him
    office_bg(ctx, t, night=True)
    police_lights(ctx, t, 0.5)
    tc = W_at('caught')
    for i, x0 in enumerate((80, 1000)):
        aim = 540 if t > tc else 540 + 380 * math.sin(t * 3 + i * 2)
        ctx.move_to(x0, 1900)
        ctx.line_to(aim - 150, 1000)
        ctx.line_to(aim + 150, 1000)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.85, 0.16)
        ctx.fill()
    if t > tc:
        glow(ctx, 540, 1100, 300, '#fff6c0', 0.4)
    prasad(ctx, 540, 1560, 1.0, t, mouth='o' if t > tc else 'smirk', brow='up' if t > tc else 'sly',
           pose='up' if t > tc else 'hips', look=(0, 0))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 400)
    ctx.scale(k, k)
    rrect(ctx, -380, -90, 760, 180, 26)
    paint(ctx, '#0f2a4f', lw=8)
    text(ctx, 'IRS', 0, -28, 76, '#ffd23f', lw=0)
    text(ctx, 'CRIMINAL INVESTIGATION', 0, 44, 40, '#ffffff', lw=0)
    ctx.restore()
    if t > tc:
        stamp(ctx, 'CAUGHT', 540, 720, t - tc, col='#e02424', size=150, rot=-0.12)


@shot(B_PRISON, B_OPIN, z0=1.25, z1=1.0, pan=(0, 10))
def s_prison(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    tpay = W_at('Pay')
    tn = W_at('nineteen')
    if t < tpay - 0.1:
        ang = math.pi - 0.7 + 0.7 * ease(min(1, max(0, lt / 0.2)))
        rrect(ctx, 80, 1450, 920, 200, 20)
        paint(ctx, '#5a3a22', lw=8)
        gavel(ctx, 800, 1340, 1.2, ang)
        k = pop(lt, 0.25)
        ctx.save()
        ctx.translate(540, 850)
        ctx.scale(k, k)
        calendar(ctx, 0, 0, 1.2, '3', 'YEARS')
        ctx.restore()
        bars(ctx, 60, 1020, 300, 1440, n=8)
    else:
        l2 = t - tpay + 0.1
        money_rain(ctx, t, 26, 4, t0=tn - 0.4, speed=800)
        if t < tn - 0.05:
            label_chip(ctx, 'GUESS HOW MUCH?', 540, 900, l2, size=70, fg='#ffffff', bg='#b3262d')
        else:
            tm = W_at('million.')
            v = int(19_270_683 * ease(min(1, (t - tn + 0.05) / (tm + 0.2 - tn))))
            k = pop(t - tn + 0.05, 0.25)
            ctx.save()
            ctx.translate(540, 900)
            ctx.scale(k, k)
            rrect(ctx, -460, -150, 920, 300, 36)
            paint(ctx, '#000000', lw=0)
            text(ctx, f'${v:,}', 0, -30, 116, RED, lw=12)
            text(ctx, 'TO PAY BACK', 0, 85, 58, '#ffffff', lw=0)
            ctx.restore()
        label_chip(ctx, 'PRISON: 3 YEARS', 540, 400, 1.0, size=58, fg='#1d1d2b', bg='#ffd23f')


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # opinion: a scale - a $17M cash tower easily outweighs a tiny 3-year calendar
    vgrad(ctx, 0, 0, W, H, '#1c2233', '#070910')
    rays(ctx, 540, 1200, t, col=(0.7, 0.8, 1), a=0.05, spd=0.3)
    tilt = 0.24 * ease(min(1, lt / 0.8))
    ctx.move_to(540, 1150)
    ctx.line_to(470, 1450)
    ctx.line_to(610, 1450)
    ctx.close_path()
    paint(ctx, '#8a8f9c', lw=7)
    ctx.save()
    ctx.translate(540, 1150)
    ctx.rotate(tilt)
    rrect(ctx, -440, -18, 880, 36, 14)
    paint(ctx, '#c9a227', lw=6)
    ctx.save()
    ctx.translate(-330, -60)
    ctx.rotate(-tilt)
    for j in range(6):
        cash(ctx, 0, -j * 34, 1.0, rot=0.02 * j)
    text(ctx, '$17M', 0, -250, 60, GREEN, lw=8)
    ctx.restore()
    ctx.save()
    ctx.translate(330, -110)
    ctx.rotate(-tilt)
    calendar(ctx, 0, 0, 0.36, '3', 'YEARS')
    ctx.restore()
    ctx.restore()
    label_chip(ctx, 'HONESTLY?', 540, 380, lt, size=80, fg='#1d1d2b', bg='#ffd23f')
    tb = W_at('bargain.')
    if t > tb - 0.1:
        label_chip(ctx, '3 YEARS FOR $17M = A BARGAIN', 540, 540, t - tb + 0.1, size=46, fg='#ffffff',
                   bg='#b3262d')


@shot(B_TWIST, B_SHARE, z0=1.0, z1=1.14, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist: paychecks and BONUS envelopes from APPLE PAYROLL rain on him the whole time
    vgrad(ctx, 0, 0, W, H, '#0f2416', '#040b06')
    rays(ctx, 540, 700, t, col=(0.6, 1, 0.6), a=0.06, spd=0.4)
    tw = W_at('whole')
    tbn = W_at('bonuses.')
    # timeline 2011 -> 2018 with a paycheck each year
    rrect(ctx, 90, 1730, 900, 14, 7)
    paint(ctx, '#ffffff', lw=0)
    for i in range(8):
        x = 110 + i * 123
        if t > tw + i * 0.15:
            envelope(ctx, x, 1690, 0.35, label='PAY')
        text(ctx, str(2011 + i), x, 1780, 24, '#ffffff', lw=0)
    if t > W_at('Apple', 3) - 0.1:
        rr = random.Random(12)
        l2 = t - W_at('Apple', 3) + 0.1
        for i in range(14):
            y = -150 + (l2 * rr.uniform(500, 800) + rr.uniform(0, 600)) % 1400
            envelope(ctx, rr.uniform(80, 1000), y + 200, 0.55, rot=rr.uniform(-0.6, 0.6) + l2,
                     label='BONUS' if i % 2 else 'PAY')
    prasad(ctx, 540, 1600, 1.0, t, mouth='grin', brow='sly', pose='up' if t > W_at('paying') else 'hips',
           look=(0, -0.6))
    if t < tw:
        label_chip(ctx, 'THE TWIST', 540, 420, lt, size=80, fg='#ffffff', bg='#b3262d')
    else:
        label_chip(ctx, 'APPLE PAYROLL', 540, 380, t - tw, size=64, fg='#1d1d2b', bg='#ffd23f')
    if t > tbn - 0.05:
        label_chip(ctx, 'PAID BONUSES BY THE COMPANY HE ROBBED', 540, 520, t - tbn + 0.05, size=36,
                   fg='#ffffff', bg='#b3262d')


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#0f1a2a', '#05080f')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    phone(ctx, 0, -250, 0.22, rot=-0.1)
    motherboard(ctx, 90, -230, 0.5, rot=0.2)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -215, 40, 430, 170, 26)
    paint(ctx, '#3d6bd6', lw=0)
    text(ctx, "Friend who'd never", 0, 95, 36, '#ffffff')
    text(ctx, 'leave Apple', 0, 155, 40, '#ffffff')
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
    vgrad(ctx, 0, 0, W, H, '#101318', '#2a2f3a')
    glow(ctx, 540, 900, 600, '#cfd8ff', 0.2)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    rrect(ctx, -440, -300, 880, 600, 36)
    paint(ctx, '#f2c94c', lw=8)
    rrect(ctx, -440, -360, 320, 90, 20)
    paint(ctx, '#f2c94c', lw=8)
    text(ctx, 'NEXT FILE', 0, -190, 84, '#1d1d2b')
    text(ctx, 'She stole nearly $10 MILLION...', 0, -50, 46, '#1d1d2b')
    text(ctx, 'from AMAZON', 0, 90, 72, '#b3262d')
    ctx.restore()


KEY = {'seventeen', 'million', 'dollars...', 'Apple.', 'Apple...', 'own', 'parts!', 'job?', 'repair', 'Dhirendra',
       'Prasad', 'two', 'suppliers.', "Apple's", 'warehouse...', 'again.', 'Fake', 'invoices.', 'Kickbacks.',
       'never', 'fraud...', 'dodged', 'eight', 'years.', 'IRS', 'caught', 'Three', 'prison.', 'nineteen',
       'million.', 'bargain.', 'twist?', 'whole', 'bonuses.', 'friend', 'leave'}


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
    text(ctx, 'CASE FILE #017', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#0f1a2a', '#05080f')
    rays(ctx, 540, 1250, 0.3, col=(0.6, 0.85, 1), a=0.08)
    glow(ctx, 540, 1250, 600, '#7fc8ff', 0.35)
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #017', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $17 MILLION', 540, 530, 104, '#ffd23f', lw=16)
    text(ctx, 'APPLE INSIDE-JOB', 540, 660, 92, '#ffffff', lw=16)
    text(ctx, 'SCAM', 540, 780, 96, '#ffffff', lw=14)
    invoice(ctx, 300, 1260, 0.62, rot=-0.12, amount='$17,000,000')
    motherboard(ctx, 820, 1420, 0.9, rot=0.15, tag='$$$')
    prasad(ctx, 640, 1500, 0.62, 0.3, mouth='smirk', brow='sly', pose='hips', look=(-0.6, 0))
    stamp(ctx, 'INSIDE JOB', 760, 1010, 1.0, size=96, rot=-0.12)
    rrect(ctx, 90, 1560, 900, 110, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'Apple paid him bonuses the whole time.', 540, 1615, 42, '#ffffff', lw=0)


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


HITS = [W_at('stole'), W_at('million'), W_at('Apple.'), W_at('parts!'), W_at('again.'), W_at('Kickbacks.'),
        W_at('dodged'), W_at('caught'), W_at('Three'), W_at('million.'), W_at('bargain.'), W_at('bonuses.')]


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

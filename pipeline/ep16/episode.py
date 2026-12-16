"""Case Files #016 - $1.5M of chicken wings (Vera Liddell, Harvey School District 152). Renders video (no audio)."""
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



# ---------------------------------------------------------------- #016 props
WING = '#c9792b'
WING_D = '#8f4a17'
RED = '#ff5c5c'
GREEN = '#7CFC8A'
BOX = '#c89a62'


def wing(ctx, x, y, s, rot=0.0, seed=1):
    """A crispy chicken wing (flat) with a little bone tip."""
    rr = random.Random(seed)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    # bone tip
    rrect(ctx, 48, -12, 34, 24, 10)
    paint(ctx, '#f3e6c8', lw=4)
    ctx.move_to(-70, 0)
    ctx.curve_to(-70, -48, -10, -52, 30, -34)
    ctx.curve_to(62, -20, 66, 22, 30, 34)
    ctx.curve_to(-10, 52, -70, 44, -70, 0)
    ctx.close_path()
    paint(ctx, WING, lw=5)
    for i in range(6):
        ctx.arc(rr.uniform(-55, 35), rr.uniform(-28, 28), rr.uniform(4, 9), 0, 2 * math.pi)
        ctx.set_source_rgba(0.56, 0.29, 0.09, 0.7)
        ctx.fill()
    ctx.move_to(-50, -24)
    ctx.curve_to(-30, -36, 0, -36, 18, -28)
    ctx.set_source_rgba(1, 0.85, 0.55, 0.7)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.restore()


def case_box(ctx, x, y, s, rot=0.0, label=True, open_amt=0.0):
    """Cardboard case of wings, centre (x, y), 200x140 at s=1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -100, -70, 200, 140, 8)
    paint(ctx, BOX, lw=5)
    ctx.rectangle(-100, -70, 200, 18)
    ctx.set_source_rgba(0.55, 0.38, 0.2, 0.6)
    ctx.fill()
    ctx.rectangle(-14, -70, 28, 140)
    ctx.set_source_rgba(0.85, 0.72, 0.45, 0.9)
    ctx.fill()
    if label:
        rrect(ctx, -82, -10, 120, 60, 6)
        paint(ctx, '#ffffff', lw=3)
        text(ctx, 'WINGS', -22, 8, 26, '#b3262d', lw=0)
        text(ctx, '40 LB', -22, 36, 18, '#1d1d2b', lw=0)
    if open_amt > 0:
        for sx in (-1, 1):
            ctx.save()
            ctx.translate(sx * 100, -70)
            ctx.rotate(-sx * 1.9 * open_amt)
            rrect(ctx, -100 if sx > 0 else 0, -10, 100, 20, 4)
            paint(ctx, BOX, lw=4)
            ctx.restore()
    ctx.restore()


def van(ctx, x, y, s, t, doors=0.0, label='DISTRICT 152', moving=0.0):
    """White cargo van, side view facing right, bottom of wheels at (x, y)."""
    ctx.save()
    ctx.translate(x, y + 2 * math.sin(t * 20) * moving)
    ctx.scale(s, s)
    ctx.move_to(-420, -70)
    ctx.line_to(-420, -420)
    ctx.curve_to(-420, -440, -400, -450, -380, -450)
    ctx.line_to(170, -450)
    ctx.curve_to(260, -450, 300, -380, 330, -260)
    ctx.curve_to(400, -250, 430, -220, 430, -160)
    ctx.line_to(430, -70)
    ctx.close_path()
    paint(ctx, '#eef1f5', lw=9)
    ctx.move_to(190, -420)
    ctx.curve_to(250, -420, 280, -350, 300, -270)
    ctx.line_to(190, -270)
    ctx.close_path()
    paint(ctx, '#9fc4e8', lw=6)
    ctx.move_to(170, -440)
    ctx.line_to(170, -90)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(5)
    ctx.stroke()
    if label:
        text(ctx, label, -120, -280, 58, '#1f4fa3', lw=0)
        ctx.rectangle(-390, -220, 540, 16)
        ctx.set_source_rgba(0.12, 0.3, 0.64, 1)
        ctx.fill()
    if doors > 0:  # rear doors swinging open (left side = back)
        rrect(ctx, -420 - 130 * doors, -430, 130 * doors, 350, 6)
        paint(ctx, '#dfe3ea', lw=6)
    ctx.arc(415, -170, 22, 0, 2 * math.pi)
    paint(ctx, '#fff4b0', lw=5)
    for wx in (-260, 260):
        ctx.arc(wx, -70, 76, 0, 2 * math.pi)
        paint(ctx, '#1b1d24', lw=6)
        ctx.arc(wx, -70, 38, 0, 2 * math.pi)
        paint(ctx, '#b9bec9', lw=5)
    ctx.restore()


def vera(ctx, x, y, s, t, mouth='smirk', brow='sly', pose='hips', look=(1, 0), talk=False):
    """Food-service director: hairnet over a bun, cat-eye glasses, apron, clipboard."""
    char(ctx, x, y, s, t, skin='brown', hair='bun', hair_col='#1c120c', shirt='#e9eef5', pants='#2a2f45',
         mouth=mouth, brow=brow, look=look, pose=pose, seed=3, bob=False, talk=talk)
    r = 120 * s
    hx_, hy = x, y - 150 * s - 190 * s - r * 0.82
    # hairnet
    ctx.save()
    ctx.arc(hx_, hy - r * 0.35, r * 1.02, math.pi * 1.02, math.pi * 1.98)
    ctx.arc(hx_, hy - r * 1.02, r * 0.38, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ctx.set_line_width(3)
    ctx.stroke()
    for i in range(9):
        a = math.pi * (1.1 + i * 0.09)
        ctx.move_to(hx_ + math.cos(a) * r * 0.6, hy - r * 0.35 + math.sin(a) * r * 0.6)
        ctx.line_to(hx_ + math.cos(a) * r * 1.05, hy - r * 0.35 + math.sin(a) * r * 1.05)
    ctx.set_source_rgba(1, 1, 1, 0.4)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()
    # cat-eye glasses
    ey = hy - r * 0.05
    for sx in (-1, 1):
        ctx.save()
        ctx.translate(hx_ + sx * r * 0.34, ey)
        ctx.move_to(-r * 0.25, -r * 0.08)
        ctx.line_to(r * 0.25 * (1 if sx > 0 else 1), -r * 0.2 if sx > 0 else -r * 0.08)
        ctx.restore()
        rrect(ctx, hx_ + sx * r * 0.34 - r * 0.26, ey - r * 0.2, r * 0.52, r * 0.38, r * 0.14)
        ctx.set_source_rgba(0.55, 0.1, 0.25, 1)
        ctx.set_line_width(r * 0.06)
        ctx.stroke()
        ctx.move_to(hx_ + sx * r * 0.6, ey - r * 0.18)
        ctx.line_to(hx_ + sx * r * 0.74, ey - r * 0.3)
        ctx.stroke()
    # apron
    ty = y - 150 * s
    rrect(ctx, x - 62 * s, ty - 150 * s, 124 * s, 150 * s, 20 * s)
    paint(ctx, '#b3262d', lw=5)
    text(ctx, 'FOOD', x, ty - 75 * s, 28 * s, '#ffffff', lw=0)


def night_lot(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#05070d', '#141a26')
    ctx.rectangle(0, 1380, W, 540)
    paint(ctx, '#1a1d24', lw=0)
    for i in range(5):
        ctx.rectangle(i * 260 - 40, 1600, 160, 14)
        ctx.set_source_rgba(0.9, 0.9, 0.6, 0.25)
        ctx.fill()
    glow(ctx, 900, 700, 260, '#ffb347', 0.35)  # sodium lamp
    ctx.rectangle(895, 700, 10, 700)
    paint(ctx, '#333844', lw=0)


def flashlight(ctx, t, x0=980, y0=520):
    a = -2.3 + 0.35 * math.sin(t * 5)
    ctx.move_to(x0, y0)
    ctx.line_to(x0 + math.cos(a - 0.18) * 1500, y0 - math.sin(a - 0.18) * -1500)
    ctx.line_to(x0 + math.cos(a + 0.18) * 1500, y0 - math.sin(a + 0.18) * -1500)
    ctx.close_path()
    ctx.set_source_rgba(1, 1, 0.85, 0.12)
    ctx.fill()


def hooded(ctx, x, y, s, t):
    """Figure seen from behind in a dark hoodie, lifting a box."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for sx in (-1, 1):
        rrect(ctx, sx * 30 - 22, -150, 44, 150, 16)
        paint(ctx, '#15161c', lw=5)
    rrect(ctx, -90, -360, 180, 220, 60)
    paint(ctx, '#23252e', lw=6)
    ctx.arc(0, -420, 80, 0, 2 * math.pi)
    paint(ctx, '#23252e', lw=6)
    ctx.restore()


def kitchen_laptop(ctx, x, y, s, t, seed=1):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -170, -120, 340, 220, 16)
    paint(ctx, '#2a2f3a', lw=6)
    rrect(ctx, -150, -100, 300, 180, 8)
    paint(ctx, '#9fd3ff', lw=0)
    for i in range(6):
        ctx.arc(-110 + (i % 3) * 110, -55 + (i // 3) * 85, 26, 0, 2 * math.pi)
        paint(ctx, ['#f6c9a0', '#9c6644', '#d9a274'][(i + seed) % 3], lw=3)
    rrect(ctx, -200, 100, 400, 26, 8)
    paint(ctx, '#3a3f4a', lw=5)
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


def wing_pile(ctx, cx, cy, n, spread, t, seed=5, scale=1.0):
    rr = random.Random(seed)
    for i in range(n):
        a = rr.uniform(0, 2 * math.pi)
        d = spread * math.sqrt(rr.random())
        wing(ctx, cx + math.cos(a) * d * 1.4, cy + math.sin(a) * d * 0.5, rr.uniform(0.7, 1.1) * scale,
             rr.uniform(-1, 1), seed=i)


# ---------------------------------------------------------------- beats
T_REVEAL = 1.1
B_JOLT = W_at('Eleven') - 0.12
B_CHAR = W_at('She', 2) - 0.08
B_COVID = W_at('During') - 0.08
B_ORDER = W_at('So') - 0.06
B_VAN = W_at('and') - 0.06
B_SUPP = W_at('The') - 0.06
B_AUDIT = W_at('Then') - 0.06
B_BUST = W_at('Busted.') - 0.06
B_OPIN = W_at('Honestly?') - 0.08
B_TWIST = W_at('The', 2) - 0.06
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_JOLT, z0=1.14, z1=1.0, pan=(0, -14), punch=False)
def s_hook(ctx, t, lt):
    # MISDIRECTION (Test 3 arm A reel 3): a getaway van loading heavy boxes at night... snap: they're CHICKEN WINGS
    if t < T_REVEAL:
        night_lot(ctx, t)
        flashlight(ctx, t)
        van(ctx, 640, 1420, 1.0, t, doors=1.0, label='')
        for i in range(3):
            case_box(ctx, 300 + i * 40, 1180 - i * 120, 0.9, rot=0.05 * i, label=False)
        hooded(ctx, 170, 1440, 1.0, t)
        # box being lifted
        case_box(ctx, 170, 1000 - 30 * math.sin(t * 4), 0.95, label=False)
    else:
        l2 = t - T_REVEAL
        vgrad(ctx, 0, 0, W, H, '#2a1206', '#120804')
        rays(ctx, 540, 1150, t, col=(1, 0.75, 0.3), a=0.09, spd=0.6)
        glow(ctx, 540, 1150, 650, '#ffb347', 0.45)
        # box bursts open, wings erupt and pile up
        case_box(ctx, 540, 1420, 1.7, label=True, open_amt=min(1, l2 / 0.25))
        rr = random.Random(4)
        for i in range(34):
            ph = min(1.0, l2 * rr.uniform(0.8, 1.5))
            ang = rr.uniform(-2.6, -0.5)
            sp = rr.uniform(500, 1050)
            gx = 540 + math.cos(ang) * sp * ph
            gy = 1300 + math.sin(ang) * sp * ph + 900 * ph * ph * 0.6
            wing(ctx, gx, gy, rr.uniform(0.9, 1.4), rr.uniform(-3, 3) + l2 * 3, seed=i)
        # swinging price tag
        sw = 0.25 * math.sin(t * 5) * max(0.2, 1 - l2 / 2)
        ctx.save()
        ctx.translate(820, 840)
        ctx.rotate(sw)
        rrect(ctx, -160, 0, 320, 120, 18)
        paint(ctx, '#ffffff', lw=6)
        text(ctx, '$1,500,000', 0, 60, 54, '#b3262d', lw=0)
        ctx.restore()
        if t > W_at('chicken') - 0.05:
            stamp(ctx, 'WINGS?!', 380, 900, t - W_at('chicken') + 0.05, col='#e02424', size=120, rot=-0.14)
    # hook text from frame 1
    rrect(ctx, 50, 270, 980, 340, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'SHE STOLE', 540, 345, 66, '#ffffff', lw=10)
    text(ctx, '$1,500,000', 540, 445, 110, GREEN, lw=10)
    text(ctx, 'IN CHICKEN WINGS', 540, 545, 64, '#ffd23f', lw=10)


@shot(B_JOLT, B_CHAR, z0=1.3, z1=1.02, pan=(0, -18))
def s_jolt(ctx, t, lt):
    # SCREENSHOT MOMENT: a warehouse mountain of 11,000 wing cases slamming down, tiny van at the bottom
    vgrad(ctx, 0, 0, W, H, '#1c2230', '#090b10')
    st = W_at('cases,')
    rows = 9
    shown = int(rows * ease(min(1, max(0, (t - B_JOLT) / (st + 0.2 - B_JOLT)))))
    for row in range(rows):
        if row >= max(1, shown):
            break
        y = 1500 - row * 100
        n = 9 - row // 1
        n = max(1, 9 - row)
        for c in range(n):
            x = 540 + (c - (n - 1) / 2) * 112
            case_box(ctx, x, y, 0.55, label=(row + c) % 3 == 0)
    van(ctx, 900, 1700, 0.28, t, label='')
    if t > st:
        glow(ctx, 540, 900, 700, '#ffffff', 0.8 * max(0, 1 - (t - st) * 3))
    v = int(11_000 * ease(min(1, max(0, t - B_JOLT) / (st + 0.15 - B_JOLT))))
    k = pop(lt - 0.05, 0.25)
    ctx.save()
    ctx.translate(540, 430)
    bump = 0.14 * max(0, 1 - (t - st) * 4) if t > st else 0
    ctx.scale(k * (1 + bump), k)
    rrect(ctx, -440, -130, 880, 260, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'{v:,}', 0, -25, 130, RED, lw=12)
    text(ctx, 'CASES OF WINGS', 0, 80, 56, '#ffffff', lw=0)
    ctx.restore()
    td = W_at('school')
    if t > td - 0.1:
        label_chip(ctx, 'BILL TO: SCHOOL DISTRICT', 540, 680, t - td + 0.1, size=50, fg='#1d1d2b', bg='#ffd23f')
    if t > W_at('district!'):
        stamp(ctx, 'PAID', 820, 820, t - W_at('district!'), col='#2f9e44', size=110, rot=-0.12)


@shot(B_CHAR, B_COVID, z0=1.22, z1=1.0, pan=(0, 16))
def s_char(ctx, t, lt):
    # character treatment: the food boss on her throne of wing boxes, low angle, gold rim light
    vgrad(ctx, 0, 0, W, H, '#2b1a0c', '#0b0604')
    rays(ctx, 540, 500, t, col=(1, 0.8, 0.4), a=0.05, spd=0.2)
    glow(ctx, 540, 900, 520, '#ffc45c', 0.35)
    for row in range(3):
        for c in range(5 - row):
            case_box(ctx, 540 + (c - (4 - row) / 2) * 200, 1620 - row * 140, 1.0, label=(c + row) % 2 == 0)
    vera(ctx, 540, 1200, 1.15, t, mouth='smirk', brow='sly', pose='hips', look=(0.6, 0))
    # clipboard
    rrect(ctx, 700, 760, 120, 160, 10)
    paint(ctx, '#c79a5b', lw=5)
    rrect(ctx, 712, 780, 96, 126, 4)
    paint(ctx, '#ffffff', lw=0)
    text(ctx, 'WINGS', 760, 820, 22, '#b3262d', lw=0)
    text(ctx, 'WINGS', 760, 860, 22, '#b3262d', lw=0)
    label_chip(ctx, 'VERA LIDDELL', 540, 330, lt, size=72, fg='#1d1d2b', bg='#ffd23f')
    label_chip(ctx, 'SCHOOL FOOD DIRECTOR', 540, 450, lt - 0.25, size=46, fg='#ffffff', bg='#000000')
    tc = W_at('Chicago.')
    if t > tc - 0.1:
        label_chip(ctx, 'HARVEY, ILLINOIS · NEAR CHICAGO', 540, 570, t - tc + 0.1, size=36, fg='#ffffff',
                   bg='#b3262d')


@shot(B_COVID, B_ORDER, z0=1.0, z1=1.12, pan=(-16, 0))
def s_covid(ctx, t, lt):
    # empty cafeteria, chairs up, CLOSED sign swinging; kids at home on laptops
    vgrad(ctx, 0, 0, W, H, '#cfd8e3', '#8f9cad')
    ctx.rectangle(0, 1250, W, 670)
    paint(ctx, '#b8c2cf', lw=0)
    for i in range(3):  # tables with chairs flipped up
        x = 200 + i * 340
        rrect(ctx, x - 130, 1180, 260, 30, 8)
        paint(ctx, '#7e8796', lw=5)
        for sx in (-1, 1):
            ctx.rectangle(x + sx * 110 - 6, 1210, 12, 120)
            paint(ctx, '#5c6472', lw=0)
            rrect(ctx, x + sx * 60 - 35, 1080, 70, 100, 6)
            paint(ctx, '#e07b39', lw=4)
    sw = 0.3 * math.sin(t * 4)
    ctx.save()
    ctx.translate(540, 640)
    ctx.rotate(sw)
    ctx.move_to(-80, -120)
    ctx.line_to(0, -200)
    ctx.line_to(80, -120)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(5)
    ctx.stroke()
    rrect(ctx, -230, -120, 460, 170, 16)
    paint(ctx, '#b3262d', lw=6)
    text(ctx, 'CLOSED', 0, -60, 80, '#ffffff', lw=0)
    text(ctx, 'COVID', 0, 15, 40, '#ffd23f', lw=0)
    ctx.restore()
    tk = W_at('kids')
    if t > tk - 0.1:
        k = pop(t - tk + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 1000)
        ctx.scale(k, k)
        rrect(ctx, -420, -230, 840, 460, 36)
        paint(ctx, '#fff6e6', lw=8)
        kitchen_laptop(ctx, -180, 0, 0.9, t, 1)
        kitchen_laptop(ctx, 200, 20, 0.9, t, 2)
        ctx.restore()
        label_chip(ctx, 'KIDS LEARNING FROM HOME', 540, 1500, t - tk, size=52, fg='#ffffff', bg='#1f4fa3')


@shot(B_ORDER, B_VAN, z0=1.25, z1=1.0, pan=(0, 10))
def s_order(ctx, t, lt):
    # the order screen: case counts climbing, ORDER button mashed
    vgrad(ctx, 0, 0, W, H, '#0e1624', '#04070d')
    rrect(ctx, 110, 560, 860, 860, 40)
    paint(ctx, '#e9eef5', lw=10)
    text(ctx, 'FOOD ORDER', 540, 650, 60, '#1d1d2b', lw=0)
    rows = int(1 + (t - B_ORDER) * 5)
    for i in range(min(6, rows)):
        y = 760 + i * 90
        rrect(ctx, 160, y - 35, 760, 70, 12)
        paint(ctx, '#ffffff', lw=3)
        wing(ctx, 230, y, 0.35, 0.2, seed=i)
        text(ctx, 'CHICKEN WINGS', 470, y, 36, '#1d1d2b', lw=0)
        text(ctx, f'x {40 + i * 15}', 800, y, 36, '#b3262d', lw=0)
    press = (math.sin(t * 14) > 0.3)
    rrect(ctx, 330, 1310 + (6 if press else 0), 420, 90, 30)
    paint(ctx, '#2f9e44', lw=6)
    text(ctx, 'ORDER', 540, 1355 + (6 if press else 0), 50, '#ffffff', lw=0)
    label_chip(ctx, 'ON THE DISTRICT\'S ACCOUNT', 540, 400, lt, size=50, fg='#1d1d2b', bg='#ffd23f')


@shot(B_VAN, B_SUPP, z0=1.0, z1=1.12, pan=(20, 0))
def s_van(ctx, t, lt):
    # dawn loading dock: the district's van swallows case after case
    vgrad(ctx, 0, 0, W, 1300, '#3a4f7a', '#f2a65a')
    ctx.rectangle(0, 1300, W, 620)
    paint(ctx, '#4a4d55', lw=0)
    rrect(ctx, -40, 900, 380, 420, 6)
    paint(ctx, '#6c727e', lw=6)
    text(ctx, 'LOADING DOCK', 150, 960, 34, '#ffffff', lw=0)
    van(ctx, 690, 1500, 0.95, t, doors=1.0, label='DISTRICT 152')
    rr = random.Random(8)
    for i in range(6):
        ph = ((t - B_VAN) * 1.6 + i / 6) % 1.0
        x = 250 + ph * 230
        y = 1240 - math.sin(ph * math.pi) * 120
        case_box(ctx, x, y, 0.6, rot=0.2 * math.sin(i + t), label=False)
    label_chip(ctx, 'THE DISTRICT\'S VAN', 540, 400, lt, size=60, fg='#ffffff', bg='#1f4fa3')


@shot(B_SUPP, B_AUDIT, z0=1.2, z1=1.0, pan=(0, 12))
def s_supp(ctx, t, lt):
    # the supplier's counter: staff know her by the wings
    vgrad(ctx, 0, 0, W, H, '#f4efe6', '#cfc6b6')
    for i in range(4):  # shelves of wing cases
        for c in range(5):
            case_box(ctx, 140 + c * 200, 640 + i * 150, 0.8, label=(c + i) % 2 == 0)
    rrect(ctx, 0, 1300, W, 620, 0)
    paint(ctx, '#7a5a3a', lw=6)
    char(ctx, 760, 1320, 0.75, t, skin='light', hair='short', shirt='#2f9e44', pants='#2a2f45', mouth='grin',
         brow='up', look=(-1, 0), pose='point', seed=7)
    tw = W_at('knew')
    if t > tw - 0.1:
        k = pop(t - tw + 0.1, 0.25)
        ctx.save()
        ctx.translate(560, 560)
        ctx.scale(k, k)
        rrect(ctx, -300, -90, 600, 180, 40)
        paint(ctx, '#ffffff', lw=8)
        text(ctx, 'WINGS AGAIN?', 0, 0, 72, '#1d1d2b', lw=0)
        ctx.restore()
    wing_pile(ctx, 300, 1360, 14, 120, t, seed=3, scale=0.8)
    label_chip(ctx, 'THE SUPPLIER', 540, 330, lt, size=64, fg='#ffffff', bg='#000000')


@shot(B_AUDIT, B_BUST, z0=1.0, z1=1.12, pan=(0, -10))
def s_audit(ctx, t, lt):
    # audit: budget bar overflows; GUESS flash, then $300,000 OVER; half-shaded year
    vgrad(ctx, 0, 0, W, H, '#14202e', '#060a10')
    rr = random.Random(2)
    for i in range(16):  # invoice pile
        rrect(ctx, 120 + rr.uniform(-40, 40), 1300 + i * 22 - 200, 320, 200, 6)
        paint(ctx, '#ffffff', lw=3)
        text(ctx, 'WINGS', 280 + rr.uniform(-40, 40), 1300 + i * 22 - 150, 30, '#b3262d', lw=0)
    char(ctx, 790, 1560, 0.7, t, skin='tan', hair='short', shirt='#3d6bd6', pants='#2a2f45', mouth='o',
         brow='up', look=(-1, -0.5), pose='down', detail='tie', seed=9)
    label_chip(ctx, 'THE AUDIT', 540, 320, lt, size=72, fg='#1d1d2b', bg='#ffd23f')
    tg = W_at('three')
    tt_ = W_at('thousand', 2)
    if W_at('audit:') < t < tg:
        label_chip(ctx, 'GUESS HOW FAR OVER?', 540, 620, t - W_at('audit:'), size=56, fg='#ffffff', bg='#b3262d')
    if t > tg - 0.05:
        v = int(300_000 * ease(min(1, (t - tg + 0.05) / (tt_ + 0.15 - tg))))
        k = pop(t - tg + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 600)
        ctx.scale(k, k)
        rrect(ctx, -440, -130, 880, 260, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, -25, 118, RED, lw=12)
        text(ctx, 'OVER BUDGET', 0, 80, 56, '#ffffff', lw=0)
        ctx.restore()
    th = W_at('halfway')
    if t > th - 0.1:
        k = pop(t - th + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 950)
        ctx.scale(k, k)
        rrect(ctx, -420, -100, 840, 200, 24)
        paint(ctx, '#ffffff', lw=6)
        for m in range(12):
            ctx.rectangle(-400 + m * 67, -80, 60, 80)
            ctx.set_source_rgba(*((0.85, 0.2, 0.2) if m < 6 else (0.85, 0.87, 0.9)), 1)
            ctx.fill()
        text(ctx, 'ONLY HALFWAY THROUGH THE YEAR', 0, 50, 40, '#1d1d2b', lw=0)
        ctx.restore()


@shot(B_BUST, B_OPIN, z0=1.3, z1=1.05, pan=(0, -10))
def s_bust(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    police_lights(ctx, t, 0.7)
    tn = W_at('Nine')
    if t < tn:
        vera(ctx, 540, 1600, 1.1, t, mouth='o', brow='up', pose='up', look=(0, 0))
        stamp(ctx, 'BUSTED', 540, 600, lt - 0.05, col='#e02424', size=170, rot=-0.12)
    else:
        ang = math.pi - 0.7 + 0.7 * ease(min(1, max(0, (t - tn + 0.2) / 0.2)))
        rrect(ctx, 80, 1450, 920, 200, 20)
        paint(ctx, '#5a3a22', lw=8)
        gavel(ctx, 800, 1340, 1.2, ang)
        k = pop(t - tn, 0.25)
        ctx.save()
        ctx.translate(540, 850)
        ctx.scale(k, k)
        calendar(ctx, 0, 0, 1.2, '9', 'YEARS')
        ctx.restore()


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # opinion: a scale, one chicken wing vs a 9-year prison calendar
    vgrad(ctx, 0, 0, W, H, '#1c2233', '#070910')
    rays(ctx, 540, 1200, t, col=(0.7, 0.8, 1), a=0.05, spd=0.3)
    tilt = 0.22 * ease(min(1, lt / 0.8))
    ctx.move_to(540, 1150)
    ctx.line_to(470, 1450)
    ctx.line_to(610, 1450)
    ctx.close_path()
    paint(ctx, '#8a8f9c', lw=7)
    ctx.save()
    ctx.translate(540, 1150)
    ctx.rotate(-tilt)
    rrect(ctx, -440, -18, 880, 36, 14)
    paint(ctx, '#c9a227', lw=6)
    ctx.save()
    ctx.translate(-330, -110)
    ctx.rotate(tilt)
    calendar(ctx, 0, 0, 0.42, '9', 'YEARS')
    ctx.restore()
    ctx.save()
    ctx.translate(330, -60)
    ctx.rotate(tilt)
    wing(ctx, 0, 0, 1.4, 0.2)
    ctx.restore()
    ctx.restore()
    label_chip(ctx, 'HONESTLY?', 540, 380, lt, size=80, fg='#1d1d2b', bg='#ffd23f')
    th = W_at('harsh.')
    if t > th - 0.1:
        label_chip(ctx, '9 YEARS FOR WINGS = HARSH', 540, 540, t - th + 0.1, size=50, fg='#ffffff', bg='#b3262d')


@shot(B_TWIST, B_SHARE, z0=1.0, z1=1.14, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist: the school lunch menu never had wings — an X-ray reveals the bones
    vgrad(ctx, 0, 0, W, H, '#10161f', '#05070b')
    ts = W_at('served')
    tb = W_at('bones.')
    # menu board
    rrect(ctx, 110, 560, 860, 640, 30)
    paint(ctx, '#20402e', lw=12)
    text(ctx, 'SCHOOL LUNCH MENU', 540, 640, 50, '#ffffff', lw=0)
    items = ['PIZZA', 'TACOS', 'NUGGETS', 'WINGS']
    for i, it in enumerate(items):
        y = 740 + i * 105
        text(ctx, it, 540, y, 64, '#f4f1e6' if it != 'WINGS' else '#ffd23f', lw=0)
        if it == 'WINGS' and t > ts:
            k = min(1, (t - ts) / 0.25)
            ctx.move_to(370, y - 30)
            ctx.line_to(370 + 340 * k, y + 30)
            ctx.move_to(370, y + 30)
            ctx.line_to(370 + 340 * k, y - 30)
            ctx.set_source_rgba(0.9, 0.15, 0.15, 1)
            ctx.set_line_width(16)
            ctx.stroke()
    if t > ts:
        stamp(ctx, 'NEVER SERVED', 540, 1260, t - ts, col='#e02424', size=96, rot=-0.08)
    if t > W_at('because') - 0.1:
        # X-ray of a wing: blue glow, white bones
        k = pop(t - W_at('because') + 0.1, 0.3)
        ctx.save()
        ctx.translate(540, 1000)
        ctx.scale(k, k)
        rrect(ctx, -330, -170, 660, 340, 26)
        paint(ctx, '#0a1a2e', lw=8)
        glow(ctx, 0, 0, 260, '#4aa3ff', 0.5)
        ctx.move_to(-200, 0)
        ctx.curve_to(-200, -110, 120, -120, 170, -40)
        ctx.curve_to(200, 40, 100, 110, -200, 0)
        ctx.set_source_rgba(0.5, 0.75, 1, 0.35)
        ctx.fill()
        for dy in (-22, 22):
            rrect(ctx, -170, dy - 10, 300, 20, 10)
            paint(ctx, '#ffffff', lw=0)
            for ex in (-175, 135):
                ctx.arc(ex, dy, 18, 0, 2 * math.pi)
                paint(ctx, '#ffffff', lw=0)
        text(ctx, 'X-RAY', -250, -130, 30, '#9fd3ff', lw=0)
        ctx.restore()
    if t > tb:
        label_chip(ctx, 'BONES = BANNED AT LUNCH', 540, 420, t - tb, size=52, fg='#1d1d2b', bg='#ffd23f')
    elif t < ts:
        label_chip(ctx, 'THE TWIST', 540, 420, lt, size=80, fg='#ffffff', bg='#b3262d')


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a1206', '#0d0603')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    wing(ctx, -40, -260, 1.3, 0.3, seed=2)
    wing(ctx, 60, -200, 1.1, -0.4, seed=5)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -215, 40, 430, 170, 26)
    paint(ctx, '#c9792b', lw=0)
    text(ctx, 'Friend who orders', 0, 95, 36, '#ffffff')
    text(ctx, 'wings every Friday', 0, 155, 36, '#ffffff')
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
    text(ctx, 'He stole $17 MILLION...', 0, -50, 54, '#1d1d2b')
    text(ctx, 'from APPLE', 0, 90, 72, '#b3262d')
    ctx.restore()


KEY = {'one-point-five', 'million...', 'chicken', 'wings.', 'Eleven', 'thousand', 'cases,', 'school', 'district!',
       "district's", 'Chicago.', 'COVID,', 'home.', 'wings...', 'van.', 'staff', 'audit:', 'three', 'hundred',
       'over', 'budget...', 'halfway', 'Busted.', 'Nine', 'years', 'prison.', 'harsh.', 'twist:', 'never',
       'served', 'bones.', 'friend', 'Friday.'}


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
    text(ctx, 'CASE FILE #016', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#2a1206', '#0d0603')
    rays(ctx, 540, 1250, 0.3, col=(1, 0.75, 0.3), a=0.08)
    glow(ctx, 540, 1250, 600, '#ffb347', 0.35)
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #016', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $1.5 MILLION', 540, 530, 104, '#ffd23f', lw=16)
    text(ctx, 'CHICKEN WING', 540, 660, 100, '#ffffff', lw=16)
    text(ctx, 'SCAM', 540, 780, 96, '#ffffff', lw=14)
    for row in range(3):
        for c in range(5 - row):
            case_box(ctx, 540 + (c - (4 - row) / 2) * 200, 1500 - row * 140, 1.0, label=(c + row) % 2 == 0)
    wing_pile(ctx, 540, 1560, 18, 300, 0.0, seed=11, scale=0.9)
    vera(ctx, 540, 1235, 0.62, 0.3, mouth='smirk', brow='sly', pose='hips', look=(0.6, 0))
    stamp(ctx, 'STOLEN', 810, 1110, 1.0, size=110, rot=-0.12)
    rrect(ctx, 90, 1560, 900, 110, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'The schools never even served wings.', 540, 1615, 44, '#ffffff', lw=0)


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


HITS = [T_REVEAL, W_at('cases,'), W_at('district!'), W_at('home.'), W_at('van.'), W_at('thousand', 2),
        W_at('Busted.'), W_at('Nine'), W_at('harsh.'), W_at('served'), W_at('bones.')]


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

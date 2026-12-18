"""Case Files #018 - ~$10M Amazon fake-vendor fraud (Kayricka Wortham, ex-Amazon operations manager). Renders video (no audio)."""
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



# ---------------------------------------------------------------- #018 props
RED = '#ff5c5c'
GREEN = '#7CFC8A'
BOX = '#c8955c'
VEST = '#ff8a1f'


def box(ctx, x, y, s, rot=0.0, label=None, lcol='#b3262d'):
    """Generic brown shipping box (no logo), centre (x, y), 200x150 at s=1."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -100, -75, 200, 150, 8)
    paint(ctx, BOX, lw=5)
    ctx.rectangle(-16, -75, 32, 150)
    ctx.set_source_rgba(0.85, 0.72, 0.5, 1)
    ctx.fill()
    ctx.move_to(-100, -40)
    ctx.line_to(100, -40)
    ctx.set_source_rgba(0.55, 0.38, 0.2, 0.6)
    ctx.set_line_width(3)
    ctx.stroke()
    if label:
        rrect(ctx, -88, 0, 176, 52, 6)
        paint(ctx, '#ffffff', lw=3)
        text(ctx, label, 0, 26, 26 if len(label) > 9 else 32, lcol, lw=0)
    ctx.restore()


def check(ctx, x, y, s, rot=0.0, amount='$9,400,000', pay='FAKE VENDOR LLC', head='PAY TO THE ORDER OF'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -420, -190, 840, 380, 18)
    paint(ctx, '#e9f6e6', lw=7)
    for i in range(12):
        ctx.move_to(-420, -190 + i * 34)
        ctx.line_to(420, -190 + i * 34 + 40)
        ctx.set_source_rgba(0.6, 0.8, 0.6, 0.25)
        ctx.set_line_width(2)
        ctx.stroke()
    text(ctx, head, -150, -120, 30, '#4a6a4a', lw=0)
    text(ctx, pay, -60, -50, 52, '#1d1d2b', lw=0)
    ctx.rectangle(-380, -10, 560, 5)
    ctx.set_source_rgba(0.2, 0.3, 0.2, 1)
    ctx.fill()
    rrect(ctx, 200, -40, 200, 70, 10)
    paint(ctx, '#ffffff', lw=4)
    text(ctx, '$$$', 300, -5, 40, '#2f6b2f', lw=0)
    text(ctx, amount, 0, 95, 92, '#1f6b2f', lw=0)
    ctx.restore()


def wortham(ctx, x, y, s, t, mouth='smirk', brow='sly', pose='hips', look=(1, 0), talk=False, vest=True):
    """Warehouse operations manager: orange safety vest, headset, long dark hair, hoop earrings, tablet."""
    char(ctx, x, y, s, t, skin='brown', hair='side', hair_col='#140c0a', shirt='#2b2f3d', pants='#22263a',
         mouth=mouth, brow=brow, look=look, pose=pose, seed=6, bob=False, talk=talk)
    r = 120 * s
    hx_, hy = x, y - 150 * s - 190 * s - r * 0.82
    # headset band + mic
    ctx.arc(hx_, hy - r * 0.05, r * 1.02, math.pi * 1.05, math.pi * 1.95)
    ctx.set_source_rgba(0.12, 0.12, 0.15, 1)
    ctx.set_line_width(r * 0.09)
    ctx.stroke()
    rrect(ctx, hx_ - r * 1.1, hy - r * 0.2, r * 0.22, r * 0.4, r * 0.08)
    paint(ctx, '#1d1d24', lw=3)
    ctx.move_to(hx_ - r * 1.0, hy + r * 0.15)
    ctx.curve_to(hx_ - r * 0.9, hy + r * 0.6, hx_ - r * 0.5, hy + r * 0.7, hx_ - r * 0.25, hy + r * 0.62)
    ctx.set_line_width(r * 0.05)
    ctx.stroke()
    # hoop earring
    ctx.arc(hx_ + r * 0.98, hy + r * 0.3, r * 0.14, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 0.82, 0.25, 1)
    ctx.set_line_width(r * 0.04)
    ctx.stroke()
    if vest:
        ty = y - 150 * s
        for sx in (-1, 1):
            ctx.move_to(x + sx * 18 * s, ty - 185 * s)
            ctx.line_to(x + sx * 95 * s, ty - 170 * s)
            ctx.line_to(x + sx * 92 * s, ty - 10 * s)
            ctx.line_to(x + sx * 18 * s, ty - 10 * s)
            ctx.close_path()
            paint(ctx, VEST, lw=5)
            ctx.rectangle(x + sx * 55 * s - 9 * s, ty - 170 * s, 18 * s, 160 * s)
            ctx.set_source_rgba(0.85, 0.9, 0.95, 0.95)
            ctx.fill()


def tablet(ctx, x, y, s, rot=0.0, title='NEW SUPPLIER', btn='APPROVE', pressed=0.0, rows=('NAME: ???', 'ADDRESS: ???')):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -330, -440, 660, 880, 46)
    paint(ctx, '#15151c', lw=8)
    rrect(ctx, -295, -400, 590, 800, 26)
    paint(ctx, '#f3f6fb', lw=0)
    rrect(ctx, -295, -400, 590, 120, 26)
    paint(ctx, '#232f3e', lw=0)
    text(ctx, title, 0, -340, 50, '#ffffff', lw=0)
    for i, rw in enumerate(rows):
        rrect(ctx, -250, -230 + i * 110, 500, 80, 12)
        paint(ctx, '#ffffff', lw=3)
        text(ctx, rw, 0, -190 + i * 110, 36, '#1d1d2b', lw=0)
    k = 1 - 0.12 * pressed
    ctx.save()
    ctx.translate(0, 220)
    ctx.scale(k, k)
    rrect(ctx, -230, -80, 460, 160, 40)
    paint(ctx, '#2f9e44', lw=6)
    text(ctx, btn, 0, 0, 64, '#ffffff', lw=0)
    ctx.restore()
    ctx.restore()


def storefront(ctx, x, y, s, name, ghost=0.0, t=0.0):
    """A little supplier building; ghost 0..1 -> dashed outline, flickering, see-through."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    a = 1 - 0.75 * ghost * (0.7 + 0.3 * math.sin(t * 23 + x))
    ctx.push_group()
    rrect(ctx, -150, -300, 300, 300, 8)
    paint(ctx, '#e9e3d6', lw=6)
    rrect(ctx, -165, -350, 330, 70, 8)
    paint(ctx, '#3d6bd6', lw=6)
    text(ctx, name, 0, -315, 30, '#ffffff', lw=0)
    rrect(ctx, -50, -150, 100, 150, 6)
    paint(ctx, '#6b4a2b', lw=5)
    for xx in (-120, 60):
        rrect(ctx, xx, -250, 60, 60, 6)
        paint(ctx, '#bfe3ff', lw=4)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    if ghost > 0:
        ctx.set_dash([18, 14])
        rrect(ctx, -165, -350, 330, 350, 10)
        ctx.set_source_rgba(1, 1, 1, 0.8 * ghost)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.set_dash([])
    ctx.restore()


def mansion(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-330, -240)
    ctx.line_to(0, -430)
    ctx.line_to(330, -240)
    ctx.close_path()
    paint(ctx, '#4a4f5e', lw=8)
    rrect(ctx, -300, -250, 600, 250, 8)
    paint(ctx, '#f4efe4', lw=8)
    for xx in (-250, -130, 70, 190):
        rrect(ctx, xx, -210, 60, 80, 5)
        paint(ctx, '#ffd86b', lw=4)
    rrect(ctx, -45, -120, 90, 120, 6)
    paint(ctx, '#6b4a2b', lw=5)
    for xx in (-280, 260):  # columns
        rrect(ctx, xx, -250, 20, 250, 4)
        paint(ctx, '#ffffff', lw=3)
    ctx.restore()


def supercar(ctx, x, y, s, col='#ffcc00', label=None, low=True):
    """Generic low supercar, side view facing right, wheels on y (no badge)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    h = 0 if low else -40
    ctx.move_to(-330, -50)
    ctx.line_to(-320, -120 + h)
    ctx.curve_to(-250, -150 + h, -160, -175 + h, -90, -215 + h)
    ctx.curve_to(-20, -250 + h, 90, -245 + h, 150, -190 + h)
    ctx.curve_to(230, -160, 320, -140, 340, -100)
    ctx.line_to(345, -50)
    ctx.close_path()
    paint(ctx, col, lw=8)
    ctx.move_to(-110, -195 + h)
    ctx.curve_to(-50, -232 + h, 60, -232 + h, 110, -190 + h)
    ctx.close_path()
    paint(ctx, '#1d2a3a', lw=5)
    ctx.move_to(-300, -100)
    ctx.line_to(320, -110)
    ctx.set_source_rgba(0, 0, 0, 0.25)
    ctx.set_line_width(5)
    ctx.stroke()
    for wx in (-200, 210):
        ctx.arc(wx, -40, 62, 0, 2 * math.pi)
        paint(ctx, '#15151c', lw=6)
        ctx.arc(wx, -40, 30, 0, 2 * math.pi)
        paint(ctx, '#c9ced8', lw=4)
    if label:
        text(ctx, label, 0, -125, 40, '#1d1d2b', lw=0)
    ctx.restore()


def email_card(ctx, x, y, s, rot=0.0, lt=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -430, -250, 860, 500, 26)
    paint(ctx, '#ffffff', lw=7)
    rrect(ctx, -430, -250, 860, 90, 26)
    paint(ctx, '#3d6bd6', lw=7)
    text(ctx, 'NEW EMAIL', -230, -205, 40, '#ffffff', lw=0)
    text(ctx, 'Subject: My case was DROPPED :)', 0, -100, 40, '#1d1d2b', lw=0)
    text(ctx, 'See attached court papers.', 0, -30, 36, '#6a6f7c', lw=0)
    rrect(ctx, -330, 40, 660, 150, 16)
    paint(ctx, '#eef2f8', lw=4)
    text(ctx, 'CASE_DISMISSED.pdf', 0, 115, 44, '#b3262d', lw=0)
    ctx.restore()


def court_paper(ctx, x, y, s, rot=0.0, sig=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -330, -440, 660, 880, 12)
    paint(ctx, '#fbfaf4', lw=7)
    text(ctx, 'U.S. DISTRICT COURT', 0, -370, 40, '#1d1d2b', lw=0)
    ctx.arc(0, -250, 60, 0, 2 * math.pi)
    paint(ctx, '#d9c27a', lw=5)
    text(ctx, 'ORDER', 0, -150, 60, '#1d1d2b', lw=0)
    text(ctx, 'CASE DISMISSED', 0, -70, 56, '#2f6b2f', lw=0)
    for i in range(5):
        ctx.rectangle(-260, 10 + i * 44, 520, 8)
        ctx.set_source_rgba(0.82, 0.83, 0.88, 1)
        ctx.fill()
    ctx.rectangle(-60, 330, 300, 4)
    ctx.set_source_rgba(0.1, 0.1, 0.15, 1)
    ctx.fill()
    text(ctx, 'FEDERAL JUDGE', 90, 370, 26, '#6a6f7c', lw=0)
    if sig > 0:  # scribbled signature drawn progressively
        n = int(40 * min(1, sig))
        ctx.move_to(-40, 310)
        for i in range(n):
            xx = -40 + i * 7
            yy = 310 - 30 * math.sin(i * 0.9) - (12 if i % 7 == 0 else 0)
            ctx.line_to(xx, yy)
        ctx.set_source_rgba(0.1, 0.2, 0.6, 1)
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.restore()


def warehouse_bg(ctx, t, dark=False):
    vgrad(ctx, 0, 0, W, H, '#2a3142' if not dark else '#121722', '#0e1118' if not dark else '#05070b')
    for i in range(5):  # hanging lamps
        x = 110 + i * 215
        ctx.move_to(x, 0)
        ctx.line_to(x, 210)
        ctx.set_source_rgba(0.3, 0.3, 0.35, 1)
        ctx.set_line_width(4)
        ctx.stroke()
        glow(ctx, x, 230, 160, '#ffe6a8', 0.25)
    for row in range(3):  # racks of boxes
        y0 = 560 + row * 230
        rrect(ctx, 0, y0 + 80, W, 16, 4)
        paint(ctx, '#3a4257', lw=0)
        for c in range(7):
            box(ctx, 80 + c * 155, y0 + 25, 0.62)
    # conveyor
    rrect(ctx, 0, 1380, W, 60, 10)
    paint(ctx, '#2b2f3a', lw=5)
    for i in range(8):
        xx = (i * 170 + t * 260) % (W + 200) - 100
        box(ctx, xx, 1335, 0.5)


# ---------------------------------------------------------------- beats
B_JOLT = W_at('Using') - 0.12
B_NAME = W_at('Kayricka') - 0.1
B_POWER = W_at('She', 2) - 0.08
B_INVENT = W_at('So') - 0.08
B_FAKE = W_at('Fake') - 0.08
B_PAID = W_at('Amazon', 2) - 0.08
B_SPREE = W_at('A') - 0.08
B_CAUGHT = W_at('Then') - 0.08
B_PRISON = W_at('Sixteen') - 0.08
B_OPIN = W_at('Honestly?') - 0.08
B_TWIST = W_at('The') - 0.06
B_JUDGE = W_at('With') - 0.06
B_YEAR = W_at('One') - 0.06
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_JOLT, z0=1.12, z1=1.0, pan=(0, -14), punch=False)
def s_hook(ctx, t, lt):
    # STRAIGHT OPENER (Test 3 arm B reel 2): a giant $9.4M check rips out of a mountain of shipping boxes
    # stamped FAKE VENDOR, PAID stamp, cash bursting out. No fake-out.
    vgrad(ctx, 0, 0, W, H, '#1d1408', '#070402')
    rays(ctx, 540, 1150, t, col=(1, 0.8, 0.4), a=0.07, spd=0.5)
    glow(ctx, 540, 1150, 640, '#ffb347', 0.32)
    rr = random.Random(2)
    for row in range(5):  # box mountain
        for c in range(6 - row):
            bx = 540 + (c - (5 - row) / 2) * 190
            by = 1830 - row * 150
            box(ctx, bx + rr.uniform(-8, 8), by, 0.95, rot=rr.uniform(-0.05, 0.05),
                label='FAKE VENDOR' if (row + c) % 2 == 0 else None)
    k = ease(min(1, t / 0.45))
    cy = 1040 + (1 - k) * 420
    rot = -0.08 + (1 - k) * 0.25 + 0.015 * math.sin(t * 3)
    sc = 0.95 + (1 - k) * 0.2 + 0.03 * math.sin(t * 2)
    tm = W_at('million')
    if t > tm - 0.1:
        rr2 = random.Random(3)
        l2 = t - tm + 0.1
        for i in range(26):
            ph = min(1.6, l2 * rr2.uniform(0.7, 1.3))
            ang = rr2.uniform(-math.pi, 0)
            sp = rr2.uniform(500, 950)
            cash(ctx, 540 + math.cos(ang) * sp * ph, 1040 + math.sin(ang) * sp * ph * 0.8 + 500 * ph * ph,
                 0.8, rot=rr2.uniform(-2, 2) + l2 * 2)
    cnt = int(9_400_000 * (0.3 + 0.7 * ease(min(1, t / (tm + 0.3)))))
    check(ctx, 540, cy, sc, rot=rot, amount=f'${cnt:,}')
    ts = W_at('stole')
    if t > ts:
        stamp(ctx, 'PAID', 790, 1170, t - ts, col='#2f9e44', size=120, rot=-0.2)
    ta = W_at('Amazon.')
    if t > ta - 0.05:
        stamp(ctx, 'FAKE', 300, 880, t - ta + 0.05, col='#e02424', size=130, rot=0.12)
    rrect(ctx, 50, 270, 980, 340, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'SHE STOLE NEARLY', 540, 345, 62, '#ffffff', lw=10)
    text(ctx, '$10,000,000', 540, 445, 110, GREEN, lw=10)
    text(ctx, 'FROM AMAZON', 540, 545, 70, '#ffd23f', lw=10)


@shot(B_JOLT, B_NAME, z0=1.3, z1=1.02, pan=(0, -16))
def s_jolt(ctx, t, lt):
    # second jolt: a street of supplier storefronts - money pours in, then they flicker into dashed ghosts
    vgrad(ctx, 0, 0, W, H, '#151c2b', '#06080e')
    glow(ctx, 540, 1000, 700, '#7fc8ff', 0.15)
    ctx.rectangle(0, 1460, W, 460)
    paint(ctx, '#1b2030', lw=0)
    te = W_at('exist!')
    g = min(1, max(0, (t - W_at('didn\'t') + 0.1) / 0.5))
    names = ('VENDOR A LLC', 'SUPPLY CO.', 'FAST PARTS INC')
    for i, nm in enumerate(names):
        storefront(ctx, 200 + i * 340, 1460, 0.95, nm, ghost=g, t=t)
    # cash streaming from the top into the doors
    rr = random.Random(8)
    for i in range(18):
        ph = ((t - B_JOLT) * 1.1 + i / 18) % 1
        tx = 200 + (i % 3) * 340
        cash(ctx, 540 + (tx - 540) * ph + rr.uniform(-30, 30), 500 + ph * 850, 0.55, rot=ph * 4 + i)
    label_chip(ctx, 'AMAZON PAID THESE COMPANIES', 540, 400, lt, size=50, fg='#1d1d2b', bg='#ffd23f')
    if t > te - 0.05:
        glow(ctx, 540, 1000, 700, '#ffffff', 0.8 * max(0, 1 - (t - te) * 3))
        stamp(ctx, "THEY DIDN'T EXIST", 540, 820, t - te + 0.05, col='#e02424', size=86, rot=-0.08)


@shot(B_NAME, B_POWER, z0=1.22, z1=1.0, pan=(0, 16))
def s_name(ctx, t, lt):
    # character treatment: the warehouse boss - orange vest, headset, low angle under the lamps, conveyor rolling
    warehouse_bg(ctx, t)
    rays(ctx, 540, 380, t, col=(1, 0.85, 0.5), a=0.05, spd=0.2)
    glow(ctx, 540, 900, 420, '#ffb347', 0.25)
    wortham(ctx, 540, 1640, 1.15, t, mouth='smirk', brow='sly', pose='hips', look=(0.4, 0))
    label_chip(ctx, 'KAYRICKA WORTHAM', 540, 330, lt, size=70, fg='#1d1d2b', bg='#ffd23f')
    tm = W_at('managed')
    if t > tm - 0.1:
        label_chip(ctx, 'AMAZON OPERATIONS MANAGER', 540, 450, t - tm + 0.1, size=44, fg='#ffffff', bg='#000000')
    tw = W_at('warehouse.')
    if t > tw - 0.1:
        label_chip(ctx, 'WAREHOUSE NEAR ATLANTA', 540, 560, t - tw + 0.1, size=40, fg='#ffffff', bg='#232f3e')


@shot(B_POWER, B_INVENT, z0=1.0, z1=1.12, pan=(-12, 0))
def s_power(ctx, t, lt):
    # her superpower: the APPROVE button
    warehouse_bg(ctx, t, dark=True)
    glow(ctx, 540, 1000, 520, '#7CFC8A', 0.25)
    tp = W_at('approve')
    pressed = 1.0 if (t > tp and (t - tp) % 0.5 < 0.18) else 0.0
    tablet(ctx, 540, 1000, 1.05, rot=-0.03, pressed=pressed)
    if t > tp:
        # finger tap
        ctx.arc(560, 1250 - 30 * pressed, 46, 0, 2 * math.pi)
        paint(ctx, SKIN.get('brown', '#8d5a3b'), lw=5)
        glow(ctx, 540, 1230, 260, '#7CFC8A', 0.45 * pressed + 0.1)
    label_chip(ctx, 'HER POWER', 540, 330, lt, size=72, fg='#1d1d2b', bg='#ffd23f')
    ts = W_at('suppliers.')
    if t > ts - 0.1:
        label_chip(ctx, 'APPROVE NEW SUPPLIERS', 540, 450, t - ts + 0.1, size=48, fg='#ffffff', bg='#2f9e44')


@shot(B_INVENT, B_FAKE, z0=1.25, z1=1.0, pan=(0, 10))
def s_invent(ctx, t, lt):
    # she conjures suppliers out of thin air: vendor cards pop out of her tablet like magic
    vgrad(ctx, 0, 0, W, H, '#241434', '#0b0612')
    rays(ctx, 540, 1100, t, col=(0.8, 0.6, 1), a=0.06, spd=0.4)
    wortham(ctx, 300, 1680, 0.9, t, mouth='grin', brow='sly', pose='give', look=(1, -0.3))
    ti = W_at('invented')
    rr = random.Random(4)
    for i in range(5):
        ph = min(1, max(0, (t - ti) * 1.6 - i * 0.18))
        if ph <= 0:
            continue
        x = 480 + ph * (150 + i * 90) + rr.uniform(-20, 20)
        y = 1100 - ph * (280 + i * 120)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rr.uniform(-0.25, 0.25))
        ctx.scale(0.6 + 0.4 * ph, 0.6 + 0.4 * ph)
        rrect(ctx, -170, -95, 340, 190, 16)
        paint(ctx, '#ffffff', lw=5)
        text(ctx, 'NEW SUPPLIER', 0, -45, 32, '#3d6bd6', lw=0)
        text(ctx, f'VENDOR #{i + 1}', 0, 15, 40, '#1d1d2b', lw=0)
        text(ctx, 'ADDRESS: ???', 0, 62, 26, '#b3262d', lw=0)
        ctx.restore()
        for j in range(6):  # sparkles
            an = j / 6 * 2 * math.pi + t * 3
            star(ctx, x + math.cos(an) * 200, y + math.sin(an) * 120, 14, 6, 4)
            ctx.set_source_rgba(1, 0.9, 0.4, 0.8 * (1 - ph * 0.5))
            ctx.fill()
    label_chip(ctx, 'SO SHE MADE SOME UP', 540, 330, lt, size=60, fg='#1d1d2b', bg='#ffd23f')


@shot(B_FAKE, B_PAID, z0=1.0, z1=1.1, pan=(0, -12))
def s_fake(ctx, t, lt):
    # fake bills pile up; she stamps APPROVED on every one of them herself
    vgrad(ctx, 0, 0, W, H, '#151a24', '#07090d')
    rr = random.Random(9)
    tb = W_at('bills.')
    n = min(9, int(max(0, t - B_FAKE) * 6) + 1)
    for i in range(n):
        x = 300 + (i % 3) * 240 + rr.uniform(-20, 20)
        y = 1250 - (i // 3) * 40 - i * 18
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rr.uniform(-0.3, 0.3))
        rrect(ctx, -150, -200, 300, 400, 10)
        paint(ctx, '#fbfbf7', lw=5)
        text(ctx, 'INVOICE', 0, -150, 38, '#1d1d2b', lw=0)
        text(ctx, 'BILL TO: AMAZON', 0, -90, 24, '#6a6f7c', lw=0)
        text(ctx, '$$$$', 0, 60, 60, '#b3262d', lw=0)
        ctx.restore()
    if t > tb - 0.05:
        stamp(ctx, 'FAKE BILLS', 540, 650, t - tb + 0.05, col='#e02424', size=96, rot=-0.08)
    ta = W_at('approved')
    if t > ta - 0.1:
        l2 = t - ta + 0.1
        wortham(ctx, 860, 1800, 0.75, t, mouth='grin', brow='sly', pose='up', look=(-1, 0))
        for i in range(4):
            if l2 > i * 0.22:
                stamp(ctx, 'APPROVED', 330 + (i % 2) * 300, 1050 + (i // 2) * 200, l2 - i * 0.22,
                      col='#2f9e44', size=64, rot=-0.15 + i * 0.08)
        th = W_at('herself.')
        if t > th - 0.05:
            label_chip(ctx, 'APPROVED BY: HERSELF', 540, 400, t - th + 0.05, size=56, fg='#1d1d2b', bg='#ffd23f')


@shot(B_PAID, B_SPREE, z0=1.3, z1=1.0, pan=(0, -10))
def s_paid(ctx, t, lt):
    # SCREENSHOT MOMENT: a money pipe gushing out of the warehouse, $9,400,000 counter
    vgrad(ctx, 0, 0, W, H, '#0d2414', '#030a05')
    rays(ctx, 540, 900, t, col=(0.5, 1, 0.55), a=0.08, spd=0.6)
    tn = W_at('Nine')
    tmm = W_at('million.')
    money_rain(ctx, t, 34, 11, t0=B_PAID, speed=850)
    k = pop(lt, 0.3)
    ctx.save()
    ctx.translate(540, 1500)
    ctx.scale(k, k)
    rrect(ctx, -300, -220, 600, 220, 10)
    paint(ctx, '#e9e3d6', lw=8)
    rrect(ctx, -330, -280, 660, 80, 10)
    paint(ctx, '#232f3e', lw=8)
    text(ctx, 'AMAZON ACCOUNTS PAYABLE', 0, -240, 34, '#ffffff', lw=0)
    for i in range(6):
        cash(ctx, -200 + i * 80, -60 - (i % 2) * 40, 0.8, rot=0.2 * i)
    ctx.restore()
    if t < tn - 0.05:
        label_chip(ctx, 'AMAZON PAID', 540, 800, lt, size=90, fg='#1d1d2b', bg='#ffd23f')
    else:
        v = int(9_400_000 * ease(min(1, (t - tn + 0.05) / (tmm + 0.2 - tn))))
        kk = pop(t - tn + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 860)
        ctx.scale(kk, kk)
        rrect(ctx, -470, -150, 940, 300, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, -30, 120, GREEN, lw=12)
        text(ctx, 'TO HER FAKE SUPPLIERS', 0, 85, 50, '#ffffff', lw=0)
        ctx.restore()
        if t > tmm:
            glow(ctx, 540, 860, 700, '#ffffff', 0.7 * max(0, 1 - (t - tmm) * 3))


@shot(B_SPREE, B_CAUGHT, z0=1.0, z1=1.12, pan=(-12, 0))
def s_spree(ctx, t, lt):
    # shopping spree: a big house, then a yellow supercar SUV and a silver sports car slam into the driveway
    vgrad(ctx, 0, 0, W, H, '#ffb36b', '#6a3d8a')
    glow(ctx, 540, 700, 500, '#fff2c0', 0.5)
    ctx.rectangle(0, 1380, W, 540)
    paint(ctx, '#3f6b3a', lw=0)
    ctx.rectangle(0, 1560, W, 360)
    paint(ctx, '#55585f', lw=0)
    th = W_at('house.')
    tl = W_at('Lamborghini.')
    tp = W_at('Porsche.')
    k = pop(t - W_at('huge') + 0.1, 0.3)
    if k > 0:
        ctx.save()
        ctx.translate(540, 1380)
        ctx.scale(k, k)
        mansion(ctx, 0, 0, 1.3)
        ctx.restore()
    if t > th - 0.05:
        label_chip(ctx, 'NEARLY $1M HOUSE', 540, 560, t - th + 0.05, size=50, fg='#1d1d2b', bg='#ffd23f')
    if t > tl - 0.1:
        dx = (1 - ease(min(1, (t - tl + 0.1) / 0.35))) * -900
        supercar(ctx, 300 + dx, 1760, 0.85, col='#ffcc00', low=False)
        label_chip(ctx, 'LAMBORGHINI', 290, 800, t - tl + 0.1, size=44, fg='#ffffff', bg='#000000')
    if t > tp - 0.1:
        dx = (1 - ease(min(1, (t - tp + 0.1) / 0.35))) * 900
        supercar(ctx, 800 + dx, 1800, 0.75, col='#c9ced8')
        label_chip(ctx, 'PORSCHE', 800, 800, t - tp + 0.1, size=44, fg='#ffffff', bg='#000000')
    if t > tp + 0.4:
        label_chip(ctx, '+ A TESLA + A MOTORCYCLE', 540, 680, t - tp - 0.4, size=40, fg='#ffffff', bg='#b3262d')
    label_chip(ctx, 'BOUGHT WITH AMAZON\'S MONEY', 540, 400, lt, size=48, fg='#ffffff', bg='#b3262d')


@shot(B_CAUGHT, B_PRISON, z0=1.3, z1=1.05, pan=(0, -10))
def s_caught(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#0b1220', '#03060b')
    police_lights(ctx, t, 0.7)
    tc = W_at('caught.')
    wortham(ctx, 540, 1560, 1.0, t, mouth='o' if t > tc else 'smirk', brow='up' if t > tc else 'sly',
            pose='up' if t > tc else 'hips', look=(0, 0))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 400)
    ctx.scale(k, k)
    rrect(ctx, -360, -90, 720, 180, 26)
    paint(ctx, '#111111', lw=8)
    text(ctx, 'U.S. SECRET SERVICE', 0, -20, 52, '#ffd23f', lw=0)
    text(ctx, 'INVESTIGATION', 0, 48, 36, '#ffffff', lw=0)
    ctx.restore()
    if t > tc - 0.05:
        stamp(ctx, 'CAUGHT', 540, 760, t - tc + 0.05, col='#e02424', size=150, rot=-0.12)


@shot(B_PRISON, B_OPIN, z0=1.25, z1=1.0, pan=(0, 10))
def s_prison(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    ang = math.pi - 0.7 + 0.7 * ease(min(1, max(0, lt / 0.2)))
    rrect(ctx, 80, 1450, 920, 200, 20)
    paint(ctx, '#5a3a22', lw=8)
    gavel(ctx, 800, 1340, 1.2, ang)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 850)
    ctx.scale(k, k)
    calendar(ctx, 0, 0, 1.2, '16', 'YEARS')
    ctx.restore()
    bars(ctx, 60, 1020, 300, 1440, n=8)


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # opinion: Apple's bigger thief got 3 years - two calendars side by side
    vgrad(ctx, 0, 0, W, H, '#1c2233', '#070910')
    rays(ctx, 540, 1200, t, col=(0.7, 0.8, 1), a=0.05, spd=0.3)
    ta = W_at("Apple's")
    k1 = pop(lt, 0.25)
    ctx.save()
    ctx.translate(300, 1050)
    ctx.scale(k1, k1)
    calendar(ctx, 0, 0, 0.8, '16', 'YEARS')
    ctx.restore()
    label_chip(ctx, 'AMAZON: $9.4M', 300, 1320, lt, size=40, fg='#ffffff', bg='#232f3e')
    if t > ta - 0.1:
        k2 = pop(t - ta + 0.1, 0.25)
        ctx.save()
        ctx.translate(780, 1050)
        ctx.scale(k2 * 0.6, k2 * 0.6)
        calendar(ctx, 0, 0, 0.8, '3', 'YEARS', col='#3d6bd6')
        ctx.restore()
        label_chip(ctx, 'APPLE: $17M', 780, 1320, t - ta + 0.1, size=40, fg='#ffffff', bg='#3d6bd6')
    label_chip(ctx, 'HONESTLY?', 540, 380, lt, size=80, fg='#1d1d2b', bg='#ffd23f')
    tt3 = W_at('three.')
    if t > tt3 - 0.1:
        label_chip(ctx, 'BIGGER THIEF. 3 YEARS.', 540, 540, t - tt3 + 0.1, size=50, fg='#ffffff', bg='#b3262d')


@shot(B_TWIST, B_JUDGE, z0=1.0, z1=1.12, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist: before sentencing she emails "my case was dropped" with fake court papers attached
    vgrad(ctx, 0, 0, W, H, '#14213a', '#050912')
    rays(ctx, 540, 900, t, col=(0.6, 0.75, 1), a=0.06, spd=0.4)
    te = W_at('emailed')
    if t < te - 0.1:
        label_chip(ctx, 'THE TWIST', 540, 820, lt, size=96, fg='#ffffff', bg='#b3262d')
        label_chip(ctx, 'BEFORE SENTENCING...', 540, 980, lt - 0.6, size=56, fg='#1d1d2b', bg='#ffd23f')
    else:
        l2 = t - te + 0.1
        wortham(ctx, 830, 1820, 0.7, t, mouth='grin', brow='sly', pose='hips', look=(-1, 0), vest=False)
        k = pop(l2, 0.3)
        ctx.save()
        ctx.translate(500, 950)
        ctx.scale(k, k)
        email_card(ctx, 0, 0, 1.05, rot=-0.03)
        ctx.restore()
        tdr = W_at('dropped.')
        if t > tdr - 0.05:
            # paper plane-style send
            label_chip(ctx, 'SENT', 500, 1330, t - tdr + 0.05, size=60, fg='#ffffff', bg='#2f9e44')
        label_chip(ctx, '"MY CASE WAS DROPPED"', 540, 400, l2, size=54, fg='#1d1d2b', bg='#ffd23f')


@shot(B_JUDGE, B_YEAR, z0=1.25, z1=1.02, pan=(0, -12))
def s_judge(ctx, t, lt):
    # the fake court order and a judge's signature scribbling itself - FORGED stamp
    vgrad(ctx, 0, 0, W, H, '#1d1407', '#070502')
    glow(ctx, 540, 1000, 600, '#ffd27a', 0.3)
    sig = min(1, max(0, (t - W_at('judge\'s')) / 0.8))
    court_paper(ctx, 540, 1050, 1.15, rot=0.03, sig=sig)
    tf = W_at('forged')
    if t > tf - 0.05:
        stamp(ctx, 'FORGED', 560, 1350, t - tf + 0.05, col='#e02424', size=140, rot=-0.15)
    label_chip(ctx, "A FEDERAL JUDGE'S SIGNATURE", 540, 330, lt, size=48, fg='#ffffff', bg='#000000')


@shot(B_YEAR, B_SHARE, z0=1.0, z1=1.1, pan=(0, 10))
def s_year(ctx, t, lt):
    # the calendar flips 16 -> 17
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    police_lights(ctx, t, 0.3)
    ty = W_at('year.')
    lab = '17' if t > ty - 0.05 else '16'
    k = pop(lt, 0.2)
    ctx.save()
    ctx.translate(540, 950)
    ctx.scale(k, k)
    calendar(ctx, 0, 0, 1.3, lab, 'YEARS')
    ctx.restore()
    bars(ctx, 60, 1020, 420, 1500, n=8)
    if t > ty - 0.05:
        stamp(ctx, '+1 YEAR', 540, 1500, t - ty + 0.05, col='#e02424', size=110, rot=-0.1)
    label_chip(ctx, 'ONE MORE YEAR', 540, 380, lt, size=70, fg='#1d1d2b', bg='#ffd23f')


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1d1408', '#070402')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    box(ctx, 0, -250, 0.9, label='FAKE VENDOR')
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -215, 40, 430, 170, 26)
    paint(ctx, '#3d6bd6', lw=0)
    text(ctx, 'Friend who', 0, 95, 38, '#ffffff')
    text(ctx, 'works at Amazon', 0, 155, 40, '#ffffff')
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
    text(ctx, 'He stole $10 MILLION...', 0, -50, 52, '#1d1d2b')
    text(ctx, 'in GIFT CARDS', 0, 60, 66, '#b3262d')
    text(ctx, 'from MICROSOFT', 0, 160, 60, '#b3262d')
    ctx.restore()


KEY = {'nearly', 'ten', 'million', 'dollars...', 'Amazon.', 'Amazon', "didn't", 'exist!', 'Kayricka', 'Wortham',
       'warehouse.', 'approve', 'suppliers.', 'invented', 'Fake', 'bills.', 'herself.', 'paid.', 'Nine', 'four',
       'million.', 'house.', 'Lamborghini.', 'Porsche.', 'caught.', 'Sixteen', 'prison.', 'bigger', 'three.',
       'twist?', 'fake', 'dropped.', 'federal', "judge's", 'forged', 'signature.', 'One', 'year.', 'friend', 'works'}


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
    text(ctx, 'CASE FILE #018', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#1d1408', '#070402')
    rays(ctx, 540, 1250, 0.3, col=(1, 0.8, 0.4), a=0.08)
    glow(ctx, 540, 1250, 600, '#ffb347', 0.35)
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #018', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $9.4 MILLION', 540, 530, 100, '#ffd23f', lw=16)
    text(ctx, 'AMAZON FAKE-VENDOR', 540, 660, 86, '#ffffff', lw=16)
    text(ctx, 'SCAM', 540, 780, 96, '#ffffff', lw=14)
    for i, (bx, by) in enumerate(((180, 1500), (370, 1500), (275, 1355))):
        box(ctx, bx, by, 0.95, label='FAKE VENDOR' if i != 1 else None)
    check(ctx, 330, 1150, 0.42, rot=-0.12)
    wortham(ctx, 760, 1530, 0.62, 0.3, mouth='smirk', brow='sly', pose='hips', look=(-0.6, 0))
    stamp(ctx, 'FAKE VENDORS', 640, 1000, 1.0, size=84, rot=-0.12)
    rrect(ctx, 90, 1560, 900, 110, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, "Then she forged a judge's signature.", 540, 1615, 42, '#ffffff', lw=0)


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


HITS = [W_at('stole'), W_at('million'), W_at('Amazon.'), W_at('exist!'), W_at('herself.'), W_at('million.'),
        W_at('Lamborghini.'), W_at('Porsche.'), W_at('caught.'), W_at('Sixteen'), W_at('three.'), W_at('forged'),
        W_at('year.')]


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

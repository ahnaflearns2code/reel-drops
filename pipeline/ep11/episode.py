"""Case Files #011 - JPMorgan paid $175M for Frank's fake customers. Renders video (no audio)."""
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

KEY = {'JPMorgan', 'hundred', 'seventy-five', 'million...', 'fake', 'customers.', 'Four', 'million', 'made', 'up.',
       'Charlie', 'Javice', 'Frank,', 'four', 'users.', 'three', 'thousand.', 'data', 'scientist', 'invent', 'millions',
       'students.', 'bought', 'emailed', 'list.', 'Ten.', 'guilty.', 'seven', 'years.', 'light.', 'twist...', 'fooled',
       'legal', 'bills,', 'dollars.', 'Seven', 'Fair?', 'Comment', 'friend', 'startup', 'pitch.'}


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



# ---------------------------------------------------------------- ep11 props (JPMorgan buys Frank's fake customers)
BANK = '#1f3a6b'
FRANK = '#7b5cff'
HERO = dict(skin='light', hair='bun', hair_col='#3a2418', shirt='#f4f1ea', pants='#1d1d2b', seed=6, blush=True)
SCI = dict(skin='tan', hair='short', hair_col='#1a1a1a', shirt='#2b3a55', pants='#1b1f2b', seed=3)


def set_dark(ctx, c1='#140d1c', c2='#3a0d1c'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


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


def bank_tower(ctx, x, w, top, t, label='JPMORGAN', lit=0.0, col=BANK):
    rrect(ctx, x - w / 2, top, w, H - top + 40, 10)
    paint(ctx, col, lw=8)
    # columns / temple front
    ctx.move_to(x - w / 2 - 20, top)
    ctx.line_to(x, top - 120)
    ctx.line_to(x + w / 2 + 20, top)
    ctx.close_path()
    paint(ctx, '#2b4d86', lw=8)
    for r in range(int((H - top) / 80)):
        for c in range(int(w / 70)):
            on = ((r * 5 + c * 3 + int(t * 2)) % 6) != 0
            ctx.rectangle(x - w / 2 + 18 + c * 70, top + 40 + r * 80, 40, 46)
            ctx.set_source_rgba(1, 0.95, 0.75, (0.5 if on else 0.1) + lit * 0.3)
            ctx.fill()
    if label:
        rrect(ctx, x - 230, top - 250, 460, 100, 20)
        paint(ctx, '#111111', lw=0)
        text(ctx, label, x, top - 200, 58, '#ffffff', lw=0)


def check(ctx, x, y, s, rot=0.0, amount='$175,000,000', to='PAY TO: FRANK'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -420, -190, 840, 380, 18)
    paint(ctx, '#e8f6ea', lw=8)
    for i in range(7):
        ctx.move_to(-400, -170 + i * 55)
        ctx.line_to(400, -170 + i * 55)
        ctx.set_source_rgba(0.6, 0.8, 0.65, 0.35)
        ctx.set_line_width(3)
        ctx.stroke()
    text(ctx, 'JPMORGAN CHASE', -150, -130, 40, '#1f3a6b', lw=0)
    text(ctx, to, -110, -40, 40, '#1d1d2b', lw=0)
    rrect(ctx, -380, 20, 760, 110, 16)
    paint(ctx, '#ffffff', lw=5)
    text(ctx, amount, 0, 75, 86, '#127a32', lw=0)
    ctx.restore()


def ghost(ctx, x, y, s, t, seed=0, a=1.0, real=False):
    """a customer silhouette; fake ones are hollow, flickering, glitchy"""
    fl = 1.0 if real else (0.55 + 0.45 * math.sin(t * 13 + seed * 2.1))
    ctx.save()
    ctx.translate(x + (0 if real else math.sin(t * 31 + seed) * 3), y)
    ctx.scale(s, s)
    ctx.arc(0, -110, 48, 0, 2 * math.pi)
    ctx.move_to(-70, 40)
    ctx.curve_to(-70, -60, 70, -60, 70, 40)
    ctx.close_path()
    if real:
        ctx.set_source_rgba(1, 0.85, 0.4, a)
        ctx.fill()
    else:
        ctx.set_source_rgba(0.55, 0.9, 1.0, 0.32 * fl * a)
        ctx.fill_preserve()
        ctx.set_source_rgba(0.65, 0.95, 1.0, 1.0 * fl * a)
        ctx.set_line_width(7)
        ctx.set_dash([12, 8])
        ctx.stroke()
        ctx.set_dash([])
    ctx.restore()


def crowd(ctx, t, x0, y0, cols, rows, gap, s, seed=1, real_every=0, fade=1.0, dissolve=0.0):
    r = random.Random(seed)
    for j in range(rows):
        for i in range(cols):
            k = r.random()
            if dissolve > 0 and k < dissolve and not (real_every and (i + j * cols) % real_every == 0):
                continue
            real = bool(real_every) and (i + j * cols) % real_every == 0
            ghost(ctx, x0 + i * gap + (j % 2) * gap / 2, y0 + j * gap * 1.1, s * (0.8 + 0.06 * j), t, seed=i + j * 7,
                  a=fade, real=real)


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


def app_screen(ctx, x, y, s, t, rot=0.0):
    """Frank-style app on a phone: purple header, big user counter"""
    phone(ctx, x, y, s, rot)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -230, -440, 460, 200, 40)
    paint(ctx, FRANK, lw=0)
    text(ctx, 'FRANK', 0, -360, 70, '#ffffff', lw=0)
    text(ctx, 'college aid, made easy', 0, -290, 28, '#e6ddff', lw=0)
    for i in range(4):
        rrect(ctx, -190, -190 + i * 120, 380, 90, 20)
        paint(ctx, '#ffffff', lw=3)
        ctx.arc(-140, -145 + i * 120, 26, 0, 2 * math.pi)
        paint(ctx, '#cfc4ff', lw=0)
        ctx.rectangle(-90, -160 + i * 120, 200 - i * 20, 14)
        ctx.set_source_rgba(0.5, 0.5, 0.6, 0.6)
        ctx.fill()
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


def bill(ctx, x, y, s, rot=0.0, amt='$2,400,000'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -150, -200, 300, 400, 10)
    paint(ctx, '#fbfaf5', lw=5)
    rrect(ctx, -150, -200, 300, 70, 10)
    paint(ctx, '#6b2d2d', lw=0)
    text(ctx, 'LAW FIRM', 0, -165, 30, '#ffffff', lw=0)
    for i in range(4):
        ctx.rectangle(-110, -100 + i * 40, 160, 10)
        ctx.set_source_rgba(0.55, 0.57, 0.62, 0.7)
        ctx.fill()
    text(ctx, 'LEGAL FEES', 0, 80, 30, '#55607a', lw=0)
    text(ctx, amt, 0, 135, 40, '#b3262d', lw=0)
    ctx.restore()


def envelope(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -90, -60, 180, 120, 10)
    paint(ctx, '#ffffff', lw=5)
    ctx.move_to(-90, -60)
    ctx.line_to(0, 10)
    ctx.line_to(90, -60)
    paint(ctx, None, stroke=INK, lw=5)
    ctx.restore()


# ---------------------------------------------------------------- shots (real timings, 2026-12-11)
B_JOLT = W_at('hundred') - 0.08
B_FAKE = W_at('for') - 0.04
B_FOUR = W_at('Four') - 0.08
B_HERO = W_at('Charlie') - 0.06
B_SAID = W_at('She') - 0.06
B_SCI = W_at('So') - 0.04
B_BUY = W_at('JPMorgan', 2) - 0.06
B_MAIL = W_at('Then') - 0.06
B_TEN = W_at('New') - 0.04
B_JURY = W_at('A') - 0.04
B_OPIN = W_at('Honestly?') - 0.06
B_TWIST = W_at('But') - 0.06
B_ASK = W_at('Seven') - 0.06
B_SHARE = W_at('Send') - 0.06


@shot(0.0, B_JOLT, z0=1.12, z1=1.0, pan=(0, -12), punch=False)
def s_hook(ctx, t, lt):
    # signature opener: a giant $175M check flies out of the bank... straight into a crowd of see-through fake people
    vgrad(ctx, 0, 0, W, H, '#0b1630', '#03060f')
    for i in range(12):
        a = i / 12 * 2 * math.pi + t * 0.7
        ctx.move_to(540, 1200)
        ctx.line_to(540 + math.cos(a) * 1600, 1200 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.15) * 1600, 1200 + math.sin(a + 0.15) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(0.5, 0.85, 1, 0.06)
        ctx.fill()
    crowd(ctx, t, 150, 1330, 6, 3, 150, 0.85, seed=2)
    u = ease(min(1, (t + 0.45) / 1.2))
    check(ctx, 540 + 60 * math.sin(t * 2), 1050 - 120 * u, 0.9 + 0.25 * u, rot=-0.18 + 0.14 * u)
    rrect(ctx, 50, 230, 980, 310, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'JPMORGAN PAID', 540, 305, 80, '#7fb2ff', lw=10)
    text(ctx, '$175,000,000', 540, 400, 84, '#7CFC8A', lw=10)
    text(ctx, 'FOR FAKE CUSTOMERS', 540, 488, 58, '#ffffff', lw=8)


@shot(B_JOLT, B_FAKE, z0=1.3, z1=1.02, pan=(0, -18))
def s_jolt(ctx, t, lt):
    # second jolt: the counter races to $175M, the bank tower blasts cash out on "million"
    vgrad(ctx, 0, 0, W, H, '#10301c', '#050d08')
    st = W_at('million...')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.6
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a) * 1600, 1150 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.17) * 1600, 1150 + math.sin(a + 0.17) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.6, 0.08)
        ctx.fill()
    bank_tower(ctx, 540, 520, 1000, t, label='', lit=0.3)
    text(ctx, 'JPMORGAN', 540, 900, 70, '#ffffff', lw=12)
    money_rain(ctx, t, 34, 12, t0=B_JOLT - 0.3, speed=950)
    if t > st:
        glow(ctx, 540, 900, 600, '#ffffff', 0.75 * max(0, 1 - (t - st) * 3))
        rr = random.Random(8)
        for i in range(24):
            ang = rr.uniform(0, 2 * math.pi)
            dd = (t - st) * rr.uniform(700, 1400)
            cash(ctx, 540 + math.cos(ang) * dd, 1150 + math.sin(ang) * dd, 1.0, rot=ang + t * 4)
    v = int(175_000_000 * ease(min(1, max(0, t - B_JOLT) / (st + 0.2 - B_JOLT))))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 560)
    ctx.scale(k * (1.0 + (0.14 * max(0, 1 - (t - st) * 4) if t > st else 0)), k)
    rrect(ctx, -510, -150, 1020, 300, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'${v:,}', 0, -20, 118, '#7CFC8A', lw=12)
    text(ctx, 'PAID FOR A STARTUP', 0, 90, 52, '#ffffff', lw=8)
    ctx.restore()


@shot(B_FAKE, B_FOUR, z0=1.0, z1=1.2, pan=(0, 10))
def s_fake(ctx, t, lt):
    # ...for fake customers: the check lands in front of the crowd, and they are hollow outlines
    vgrad(ctx, 0, 0, W, H, '#07142a', '#02050c')
    glow(ctx, 540, 1100, 700, '#7fd8ff', 0.18)
    crowd(ctx, t, 110, 820, 6, 5, 160, 1.0, seed=5)
    check(ctx, 540, 650, 0.75, rot=-0.05)
    tf = W_at('fake')
    if t > tf:
        stamp(ctx, 'FAKE', 540, 1300, t - tf, col='#e02424', size=170, rot=-0.12)


@shot(B_FOUR, B_HERO, z0=1.25, z1=1.0, pan=(0, -20))
def s_four(ctx, t, lt):
    # 4,000,000 customers racing up... then almost all of them glitch away
    vgrad(ctx, 0, 0, W, H, '#140a2a', '#05030c')
    tm = W_at('made')
    diss = min(0.93, max(0, (t - tm + 0.1) / 0.6) * 0.93)
    crowd(ctx, t, 70, 760, 8, 7, 125, 0.62, seed=9, real_every=13, dissolve=diss)
    if diss > 0:
        rr = random.Random(int(t * 30))
        for i in range(30):
            ctx.rectangle(rr.uniform(0, W), rr.uniform(700, 1700), rr.uniform(10, 50), 8)
            ctx.set_source_rgba(0.55, 0.9, 1, 0.5 * (1 - diss))
            ctx.fill()
    v = int(4_000_000 * ease(min(1, max(0, t - B_FOUR) / 0.9)))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 450)
    ctx.scale(k, k)
    rrect(ctx, -470, -130, 940, 260, 36)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'{v:,}', 0, -25, 120, '#ffd23f', lw=10)
    text(ctx, 'CUSTOMERS', 0, 80, 56, '#ffffff', lw=8)
    ctx.restore()
    if t > tm:
        stamp(ctx, 'MADE UP', 540, 1250, t - tm, col='#e02424', size=150, rot=-0.1)


@shot(B_HERO, B_SAID, z0=1.2, z1=1.02, pan=(0, 18))
def s_hero(ctx, t, lt):
    # character treatment: the star founder on a startup stage, low angle, purple rim light, phone held high
    vgrad(ctx, 0, 0, W, H, '#1a0f3a', '#06040f')
    for i, xx in enumerate((180, 900)):
        ctx.move_to(xx, 0)
        ctx.line_to(540 - 260 + i * 520, 1900)
        ctx.line_to(540 - 60 + i * 120, 1900)
        ctx.close_path()
        ctx.set_source_rgba(0.75, 0.65, 1, 0.12)
        ctx.fill()
    glow(ctx, 540, 1250, 520, FRANK, 0.45)
    rrect(ctx, 0, 1720, W, 300, 0)
    paint(ctx, '#2a1d52', lw=0)
    char(ctx, 470, 1760, 1.45, t, pose='hips', mouth='smile', brow='sly', look=(1, 0), **HERO)
    app_screen(ctx, 830, 1000 - 30 * ease(min(1, lt / 0.6)), 0.42, t, rot=0.08)
    label_chip(ctx, 'CHARLIE JAVICE', 540, 420, t - W_at('Javice') + 0.05, size=66)
    if t > W_at('Frank,') - 0.05:
        label_chip(ctx, 'FOUNDER OF FRANK', 540, 540, t - W_at('Frank,') + 0.05, size=46, fg='#cfc4ff')
    if t > W_at('college-aid'):
        label_chip(ctx, 'COLLEGE-AID APP', 790, 1290, t - W_at('college-aid'), size=40, fg='#ffffff')


@shot(B_SAID, B_SCI, z0=1.0, z1=1.1, pan=(0, -10))
def s_said(ctx, t, lt):
    # screenshot moment 1: SHE SAID 4,000,000+ (tower of a bar) vs REALLY ~300,000 (a stub)
    vgrad(ctx, 0, 0, W, H, '#f4f1ea', '#d9d2c3')
    text(ctx, 'USERS', 540, 330, 84, '#1d1d2b', lw=0)
    base = 1280
    th = W_at('four')
    hs = 700 * ease(min(1, max(0, t - th + 0.2) / 0.7))
    rrect(ctx, 150, base - hs, 330, hs, 18)
    paint(ctx, FRANK, lw=8)
    text(ctx, 'SHE SAID', 315, base + 60, 50, '#1d1d2b', lw=0)
    if hs > 60:
        text(ctx, '4,000,000+', 315, max(520, base - hs - 60), 66, FRANK, lw=8, stroke='#ffffff')
    tr = W_at('three')
    if t > tr - 0.1:
        hr = 80 * ease(min(1, (t - tr + 0.1) / 0.4))
        rrect(ctx, 600, base - hr, 330, hr, 18)
        paint(ctx, '#2f9e44', lw=8)
        text(ctx, 'REALLY', 765, base + 60, 50, '#1d1d2b', lw=0)
        k = pop(t - tr, 0.25)
        ctx.save()
        ctx.translate(765, base - hr - 90)
        ctx.scale(k, k)
        text(ctx, '~300,000', 0, 0, 72, '#2f9e44', lw=8, stroke='#ffffff')
        ctx.restore()
    if t > W_at('thousand.') + 0.2:
        stamp(ctx, 'LIE', 760, 900, t - W_at('thousand.') - 0.2, col='#e02424', size=150, rot=0.12)


@shot(B_SCI, B_BUY, z0=1.15, z1=1.0, pan=(0, 15))
def s_sci(ctx, t, lt):
    # a hired data scientist (seen from behind) prints endless fake students out of a glowing screen
    vgrad(ctx, 0, 0, W, H, '#03121a', '#071f2b')
    glow(ctx, 540, 900, 600, '#33e0c0', 0.3)
    rrect(ctx, 170, 600, 740, 520, 26)
    paint(ctx, '#0b1a1f', lw=8)
    rr = random.Random(int(t * 10))
    for i in range(9):
        ctx.rectangle(210, 640 + i * 52, 200 + rr.uniform(0, 440), 14)
        ctx.set_source_rgba(0.3, 1, 0.8, 0.7)
        ctx.fill()
    # fake student cards flying out of the screen toward camera
    for i in range(14):
        ph = (lt * 0.9 + i / 14) % 1
        ang = i * 2.4
        x = 540 + math.cos(ang) * ph * 700
        y = 860 + math.sin(ang) * ph * 600 + ph * 300
        s_ = 0.3 + ph * 0.9
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(math.sin(i) * 0.4)
        ctx.scale(s_, s_)
        rrect(ctx, -150, -90, 300, 180, 16)
        paint(ctx, '#ffffff', lw=5)
        ghost(ctx, -85, 40, 0.42, t, seed=i)
        text(ctx, 'STUDENT', 50, -30, 30, '#1d1d2b', lw=0)
        text(ctx, f'#{(i * 284917 + int(t * 37)) % 4000000:,}', 50, 25, 26, '#7b5cff', lw=0)
        ctx.restore()
    # back of the hired data scientist
    char(ctx, 540, 2050, 1.3, t, pose='down', mouth='smile', brow='neutral', look=(0, -1), **SCI)
    rrect(ctx, 380, 1460, 320, 120, 30)
    paint(ctx, '#2b3a55', lw=0)
    label_chip(ctx, 'HIRED: A DATA SCIENTIST', 540, 380, lt - 0.1, size=52, fg='#ffffff')
    tf = W_at('fake', 2)
    if t > tf:
        stamp(ctx, 'FAKE STUDENTS', 540, 1320, t - tf, col='#e02424', size=96, rot=-0.08)


@shot(B_BUY, B_MAIL, z0=1.25, z1=1.0, pan=(0, -20))
def s_buy(ctx, t, lt):
    # JPMorgan bought it: low angle on the bank, SOLD stamp on the phone app
    vgrad(ctx, 0, 0, W, H, '#14233f', '#070c18')
    glow(ctx, 540, 500, 600, '#9fc6ff', 0.25)
    bank_tower(ctx, 540, 560, 820, t)
    app_screen(ctx, 540, 1350, 0.55, t, rot=-0.05)
    tb = W_at('bought')
    if t > tb:
        stamp(ctx, 'SOLD', 540, 1250, t - tb, col='#1f9d4a', size=170, rot=-0.15)
        label_chip(ctx, '$175,000,000', 540, 1660, t - tb - 0.1, size=72, fg='#7CFC8A')


@shot(B_MAIL, B_TEN, z0=1.0, z1=1.15, pan=(0, 0))
def s_mail(ctx, t, lt):
    # the bank emails the list: envelopes fly out to the crowd of outlines
    vgrad(ctx, 0, 0, W, H, '#0b1630', '#03060f')
    crowd(ctx, t, 110, 1250, 6, 3, 165, 0.85, seed=11)
    bank_tower(ctx, 540, 320, 1500, t, label='')
    for i in range(16):
        ph = (lt * 1.2 + i / 16) % 1
        x = 540 + (i % 8 - 3.5) * 140 * ph
        y = 1450 - ph * 600 - math.sin(ph * math.pi) * 200
        envelope(ctx, x, y, 0.7 + ph * 0.4, rot=math.sin(i + t) * 0.3)
    label_chip(ctx, 'EMAIL: THE WHOLE LIST', 540, 420, lt - 0.05, size=56, fg='#ffffff')


@shot(B_TEN, B_JURY, z0=1.08, z1=1.0, pan=(0, 10))
def s_ten(ctx, t, lt):
    # screenshot moment 2: a giant stadium of empty seats, NEW CUSTOMERS: 10
    vgrad(ctx, 0, 0, W, H, '#0e1424', '#1d2b4a')
    for r in range(11):
        for c in range(14):
            x = 40 + c * 75 + (r % 2) * 36
            y = 760 + r * 90
            rrect(ctx, x, y, 56, 50, 10)
            paint(ctx, '#3a4a6e', lw=3)
    seats = [(3, 2), (9, 4), (5, 6), (12, 1), (1, 8), (7, 9), (10, 7), (4, 10), (13, 5), (8, 3)]
    gq = W_at('customers?')
    tt = W_at('Ten.')
    if t > tt:
        for i, (c, r) in enumerate(seats):
            if t > tt + i * 0.05:
                glow(ctx, 68 + c * 75 + (r % 2) * 36, 760 + r * 90, 70, '#ffd23f', 0.5)
                ghost(ctx, 68 + c * 75 + (r % 2) * 36, 770 + r * 90, 0.42, t, real=True)
    rrect(ctx, 140, 270, 800, 380, 30)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'NEW CUSTOMERS:', 540, 350, 66, '#ffffff', lw=0)
    if t < tt:
        if t > gq:
            k = pop(t - gq, 0.18)
            ctx.save()
            ctx.translate(540, 530)
            ctx.scale(k, k)
            rrect(ctx, -250, -90, 500, 180, 30)
            paint(ctx, '#ffd23f', lw=8)
            text(ctx, 'GUESS?', 0, 0, 90, '#1d1d2b', lw=0)
            ctx.restore()
    else:
        k = pop(t - tt, 0.3)
        ctx.save()
        ctx.translate(540, 520)
        ctx.scale(k * (1 + 0.2 * max(0, 1 - (t - tt) * 4)), k)
        text(ctx, '10', 0, 0, 210, '#ff5c5c', lw=14)
        ctx.restore()


@shot(B_JURY, B_OPIN, z0=1.15, z1=1.0, pan=(0, -15))
def s_jury(ctx, t, lt):
    # GUILTY gavel, then a 7 YEARS prison calendar drops in
    vgrad(ctx, 0, 0, W, H, '#2a1206', '#0d0806')
    glow(ctx, 540, 900, 600, '#ffcf5c', 0.18)
    tg = W_at('guilty.')
    ts = W_at('seven')
    if t < ts - 0.1:
        gavel(ctx, 700, 1250, 1.3, -0.9 + 0.6 * ease(min(1, max(0, t - tg + 0.35) / 0.3)))
        char(ctx, 360, 1850, 1.0, t, pose='down', mouth='o', brow='sad', look=(1, 0), **HERO)
        if t > tg:
            stamp(ctx, 'GUILTY', 540, 640, t - tg, col='#e02424', size=150, rot=-0.08)
    else:
        k = pop(t - ts + 0.1, 0.3)
        calendar(ctx, 540, 900, 1.35 * k, 7)
        char(ctx, 540, 1900, 0.9, t, pose='down', mouth='o', brow='sad', look=(0, -1), **HERO)
        label_chip(ctx, '85 MONTHS', 540, 1320, t - W_at('years.') - 0.05, size=56, fg='#ffffff')


@shot(B_OPIN, B_TWIST, z0=1.0, z1=1.12, pan=(0, 10))
def s_opin(ctx, t, lt):
    # narrator opinion: a scale, 7 YEARS vs $175,000,000, tips toward the money
    vgrad(ctx, 0, 0, W, H, '#1a1a24', '#09090f')
    tip = 0.22 * ease(min(1, lt / 0.8))
    cx, cy = 540, 900
    rrect(ctx, cx - 16, cy, 32, 760, 10)
    paint(ctx, '#c9a24a', lw=6)
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(-tip)
    rrect(ctx, -420, -14, 840, 28, 10)
    paint(ctx, '#e0b85a', lw=6)
    ctx.restore()
    lx, ly = cx - 400 * math.cos(tip), cy + 400 * math.sin(tip)
    rx, ry = cx + 400 * math.cos(tip), cy - 400 * math.sin(tip)
    for (x, y, lab, col) in ((lx, ly, '$175M', '#7CFC8A'), (rx, ry, '7 YRS', '#ff8a8a')):
        ctx.move_to(x - 150, y + 200)
        ctx.line_to(x + 150, y + 200)
        ctx.line_to(x, y)
        ctx.close_path()
        paint(ctx, None, stroke='#e0b85a', lw=5)
        rrect(ctx, x - 160, y + 190, 320, 40, 14)
        paint(ctx, '#e0b85a', lw=5)
        text(ctx, lab, x, y + 300, 70, col, lw=8)
    label_chip(ctx, 'HONESTLY?', 540, 420, lt - 0.05, size=70, fg='#ffffff')
    tl = W_at('light.')
    if t > tl:
        stamp(ctx, 'TOO LIGHT', 540, 640, t - tl, col='#e02424', size=110, rot=-0.08)


@shot(B_TWIST, B_ASK, z0=1.18, z1=1.0, pan=(0, 15))
def s_twist(ctx, t, lt):
    # twist staging: lawyers' bills rain down on the bank she fooled, a red counter races past $100,000,000
    vgrad(ctx, 0, 0, W, H, '#2a0a0a', '#0b0303')
    police_lights(ctx, t, 0.25)
    bank_tower(ctx, 540, 520, 1150, t, label='', lit=-0.2)
    rr = random.Random(21)
    for i in range(26):
        d = rr.uniform(0, 4.5)
        lt2 = lt - d
        if lt2 < 0:
            continue
        y = -250 + lt2 * rr.uniform(500, 900)
        if y > 1700:
            y = 1700 + (i % 5) * 20
        bill(ctx, rr.uniform(120, 960), y, 0.55, rot=math.sin(lt2 * 2 + i) * 0.4)
    text(ctx, 'THE BANK SHE FOOLED', 540, 1060, 54, '#ffffff', lw=10)
    th = W_at('hundred', 3)
    tp = W_at('pay')
    v = int(100_000_000 * ease(min(1, max(0, t - tp) / (th + 0.6 - tp))))
    if t > tp - 0.1:
        k = pop(t - tp + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 520)
        ctx.scale(k * (1 + (0.15 * max(0, 1 - (t - th - 0.4) * 4) if t > th + 0.4 else 0)), k)
        rrect(ctx, -500, -150, 1000, 300, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}' + ('+' if t > th + 0.6 else ''), 0, -25, 108, '#ff5c5c', lw=10)
        text(ctx, 'HER LEGAL BILLS (+ PARTNER)', 0, 85, 44, '#ffffff', lw=6)
        ctx.restore()
    else:
        label_chip(ctx, 'THE TWIST...', 540, 520, lt - 0.05, size=84, fg='#ffd23f')
    if t > W_at('dollars.', 1):
        stamp(ctx, 'THE BANK PAID', 540, 860, t - W_at('dollars.', 1), col='#e02424', size=100, rot=-0.08)


@shot(B_ASK, B_SHARE, z0=1.1, z1=1.0, pan=(0, 15))
def s_ask(ctx, t, lt):
    # Test 2 arm B: the narrator asks it out loud, same words on screen + a comment box
    vgrad(ctx, 0, 0, W, H, '#2a1d52', '#0b0820')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.06)
        ctx.fill()
    calendar(ctx, 540, 640, 0.75 * pop(lt, 0.25), 7, rot=-0.05)
    tf = W_at('Fair?')
    if t > tf - 0.05:
        k = pop(t - tf + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 1080)
        ctx.scale(k, k)
        text(ctx, 'FAIR?', 0, 0, 160, '#ffd23f', lw=14)
        ctx.restore()
    tc = W_at('Comment')
    if t > tc - 0.05:
        k = pop(t - tc + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 1330)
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
    vgrad(ctx, 0, 0, W, H, '#1a0f3a', '#06040f')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    check(ctx, 0, -230, 0.45)
    text(ctx, 'SEND TO:', 0, -10, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -210, 40, 420, 170, 26)
    paint(ctx, FRANK, lw=0)
    text(ctx, 'Friend who believes', 0, 95, 36, '#ffffff')
    text(ctx, 'every startup pitch', 0, 155, 36, '#ffffff')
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
    set_dark(ctx, '#1a1006', '#3a2208')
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
    text(ctx, 'They stole $18 MILLION...', 0, -50, 54, '#1d1d2b')
    text(ctx, '...in MAPLE SYRUP', 0, 90, 70, '#b3262d')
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
    text(ctx, 'CASE FILE #011', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6   # long cover so the IG/TikTok thumbnail offset can't land on the tease card


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#0b1630', '#03060f')
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 1100)
        ctx.line_to(540 + math.cos(a) * 1600, 1100 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1100 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(0.5, 0.85, 1, 0.06)
        ctx.fill()
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #011', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $175 MILLION', 540, 540, 104, '#ffd23f', lw=16)
    text(ctx, 'JPMORGAN', 540, 670, 104, '#ffffff', lw=16)
    text(ctx, 'FAKE USERS SCAM', 540, 795, 96, '#ffffff', lw=16)
    crowd(ctx, 0.3, 560, 1180, 3, 2, 150, 0.8, seed=2)
    check(ctx, 760, 1050, 0.42, rot=0.1)
    char(ctx, 300, 1600, 0.95, 0.5, pose='hips', mouth='smile', brow='sly', look=(1, 0), bob=False, **HERO)
    stamp(ctx, 'FAKE', 760, 1300, 1.0, size=130, rot=-0.12)
    text(ctx, 'New customers? Ten.', 540, 1640, 60, '#ffffff', lw=10)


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


HITS = [W_at('million...'), W_at('fake'), W_at('made'), W_at('three'), W_at('fake', 2), W_at('bought'),
        W_at('Ten.'), W_at('guilty.'), W_at('seven'), W_at('light.'), W_at('hundred', 3), W_at('dollars.')]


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

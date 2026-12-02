"""Case Files #005 - Wendy's chili finger hoax. Renders video (no audio)."""
import json, math, random, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cairo
from toon import *

FPS = 30
VO_END = 47.28
TEASE_A = 47.35
D = 48.9
WORDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')))

KEY = {'finger...', "Wendy's", 'chili.', 'millions.', 'Anna', 'Ayala', 'worldwide.', 'crash.', 'shifts.',
       'nothing.', 'crazy', 'dozen', 'lawsuits', 'arrest', 'Nine', 'years', 'twenty-one', 'million',
       'dollars.', 'cheap.', 'finger?', 'coworker...', 'paving', 'fifty-dollar', 'debt.', "Wendy's..."}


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


# ---------------------------------------------------------------- props
def finger(ctx, x, y, s, rot=0.0, wiggle=0.0):
    """cartoon fingertip (no gore): skin capsule, nail, knuckle creases"""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot + wiggle)
    ctx.scale(s, s)
    rrect(ctx, -38, -130, 76, 230, 38)
    paint(ctx, '#f2b98f', lw=6)
    rrect(ctx, -24, -118, 48, 58, 20)
    paint(ctx, '#ffe3e8', lw=4)
    for yy in (-10, 30):
        ctx.move_to(-20, yy)
        ctx.curve_to(-8, yy + 8, 8, yy + 8, 20, yy)
        paint(ctx, None, stroke='#b97a55', lw=4)
    ctx.restore()


def chili_bowl(ctx, x, y, s, t=0.0, steam=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # bowl body
    ctx.move_to(-300, -20)
    ctx.curve_to(-290, 200, 290, 200, 300, -20)
    ctx.close_path()
    paint(ctx, '#f4f1ea', lw=8)
    ctx.move_to(-280, 60)
    ctx.curve_to(-150, 110, 150, 110, 280, 60)
    paint(ctx, None, stroke='#d62828', lw=14)
    # chili surface
    ctx.save()
    ctx.scale(1, 0.32)
    ctx.arc(0, -60, 290, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, '#9c3b1b', lw=8)
    r = random.Random(4)
    for i in range(26):
        bx, by = r.uniform(-240, 240), r.uniform(-60, 18)
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(r.uniform(0, 3))
        ctx.scale(1, 0.6)
        ctx.arc(0, 0, r.uniform(10, 16), 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(*hx(r.choice(['#5c1a0b', '#c4532b', '#7a2a10'])))
        ctx.fill()
    if steam:
        for i in range(3):
            ph = (t * 0.6 + i * 0.33) % 1
            ctx.move_to(-120 + i * 120, -80 - ph * 260)
            ctx.curve_to(-160 + i * 120, -140 - ph * 260, -80 + i * 120, -200 - ph * 260,
                         -120 + i * 120, -260 - ph * 260)
            ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph))
            ctx.set_line_width(14)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
    ctx.restore()


def paper_stack(ctx, x, y, n, t):
    for i in range(n):
        rot = math.sin(i * 1.7) * 0.06
        ctx.save()
        ctx.translate(x + math.sin(i * 2.3) * 10, y - i * 26)
        ctx.rotate(rot)
        rrect(ctx, -170, -14, 340, 30, 4)
        paint(ctx, '#fdfaf2', lw=5)
        ctx.restore()


def tv(ctx, x, y, s, label, t, col='#d62828'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -160, -110, 320, 220, 22)
    paint(ctx, '#2b2b3a', lw=7)
    rrect(ctx, -140, -92, 280, 184, 12)
    paint(ctx, '#8ecae6', lw=4)
    chili_bowl(ctx, 0, 0, 0.22, t, steam=False)
    rrect(ctx, -140, 40, 280, 52, 6)
    paint(ctx, col, lw=0)
    text(ctx, label, 0, 66, 30, '#ffffff')
    ctx.restore()


def cone(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-40, 0)
    ctx.line_to(0, -150)
    ctx.line_to(40, 0)
    ctx.close_path()
    paint(ctx, '#ff7a1a', lw=6)
    rrect(ctx, -26, -90, 52, 20, 6)
    paint(ctx, '#ffffff', lw=0)
    rrect(ctx, -60, -6, 120, 20, 6)
    paint(ctx, '#ff7a1a', lw=6)
    ctx.restore()


# ---------------------------------------------------------------- sets
def set_restaurant(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#ffe1c2', '#ffb48a')
    # menu boards
    for i in range(3):
        rrect(ctx, 60 + i * 330, 170, 300, 200, 18)
        paint(ctx, '#2b2b3a', lw=7)
        for j in range(4):
            rrect(ctx, 90 + i * 330, 205 + j * 40, 160 - (j % 2) * 40, 16, 8)
            ctx.set_source_rgba(1, 1, 1, 0.55)
            ctx.fill()
            rrect(ctx, 290 + i * 330, 205 + j * 40, 40, 16, 8)
            ctx.set_source_rgba(1, 0.85, 0.3, 0.8)
            ctx.fill()
    ctx.rectangle(0, 420, W, 40)
    ctx.set_source_rgba(*hx('#d62828'))
    ctx.fill()
    for r_ in range(8):
        for c in range(10):
            ctx.rectangle(c * 108, 1450 + r_ * 70, 108, 70)
            ctx.set_source_rgba(*(hx('#ffffff') if (r_ + c) % 2 == 0 else hx('#3a86c8')))
            ctx.fill()


def set_dark(ctx, c1='#140d1c', c2='#3a0d1c'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


def set_night(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#0e1633', '#23325e')
    r = random.Random(3)
    for i in range(60):
        x, y = r.uniform(0, W), r.uniform(0, 800)
        a = 0.4 + 0.4 * math.sin(t * 2 + i)
        ctx.arc(x, y, r.uniform(1.5, 3.5), 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.fill()
    ctx.rectangle(0, 1420, W, 500)
    ctx.set_source_rgba(*hx('#2a2d36'))
    ctx.fill()


def set_office(ctx, t, wall='#cfd8e6', wall2='#a9b6cc'):
    vgrad(ctx, 0, 0, W, H, wall, wall2)
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(*hx('#7b6a5a'))
    ctx.fill()
    ctx.rectangle(0, 1440, W, 16)
    ctx.set_source_rgba(*hx('#5b4c40'))
    ctx.fill()


def set_road(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#ffb347', '#ffd9a0')
    glow(ctx, 820, 380, 260, '#fff3c4', 0.8)
    ctx.arc(820, 380, 110, 0, 2 * math.pi)
    ctx.set_source_rgba(*hx('#fff1b8'))
    ctx.fill()
    # hills
    ctx.move_to(0, 1100)
    ctx.curve_to(300, 900, 600, 1050, W, 950)
    ctx.line_to(W, 1300)
    ctx.line_to(0, 1300)
    ctx.close_path()
    paint(ctx, '#c98b4b', lw=0)
    ctx.rectangle(0, 1250, W, 700)
    ctx.set_source_rgba(*hx('#2b2b30'))
    ctx.fill()
    for i in range(7):
        x = (i * 200 - t * 60) % 1400 - 200
        rrect(ctx, x, 1560, 120, 22, 8)
        ctx.set_source_rgba(1, 0.85, 0.2, 0.9)
        ctx.fill()


ANNA = dict(skin='tan', hair='side', hair_col='#2a1a14', shirt='#c2255c', pants='#3b2a4a', seed=3)
HUSB = dict(skin='tan', hair='short', hair_col='#1a1a1a', shirt='#3a5a40', stache=True, stache_col='#1a1a1a',
            seed=8)
WORKER = dict(skin='light', hat='cap', hat_col='#ffb703', shirt='#ff7a1a', pants='#3a3f4b', seed=14)


# ---------------------------------------------------------------- shots
@shot(0.0, 4.08, z0=1.15, z1=1.0)
def s_hook(ctx, t, lt):
    set_restaurant(ctx, t)
    glow(ctx, 540, 900, 520, '#fff6b0', 0.5)
    chili_bowl(ctx, 540, 1000, 1.35, t)
    # finger pops up out of the chili
    st = W_at('finger...')
    if t > st - 0.1:
        p = back_out(min(1, (t - st + 0.1) / 0.45))
        ctx.save()
        ctx.rectangle(0, 0, W, 940)
        ctx.clip()
        finger(ctx, 560, 1060 - 260 * p, 1.35, rot=0.12, wiggle=math.sin(lt * 5) * 0.05)
        ctx.restore()
        if lt > 1.1:
            text(ctx, '?!', 830, 640, 170, '#e02424', lw=12)
    if t > W_at("Wendy's"):
        stamp(ctx, "WENDY'S CHILI", 540, 1290, t - W_at("Wendy's"), col='#d62828', size=88, rot=-0.05)


@shot(4.08, 6.7, z0=1.0, z1=1.15)
def s_millions(ctx, t, lt):
    set_dark(ctx, '#0b3d2e', '#06201a')
    money_rain(ctx, t, 26, 5, t0=4.0, speed=650)
    # sales chart crashing
    rrect(ctx, 140, 620, 800, 520, 24)
    paint(ctx, '#0f1720', lw=8)
    pts = [(0, 0.2), (0.25, 0.25), (0.45, 0.22), (0.6, 0.3), (0.75, 0.75), (1.0, 0.92)]
    p = ease(lt / 1.6)
    ctx.move_to(180 + pts[0][0] * 720, 680 + pts[0][1] * 400)
    for x_, y_ in pts[1:]:
        if x_ <= p:
            ctx.line_to(180 + x_ * 720, 680 + y_ * 400)
    ctx.set_source_rgba(*hx('#ff4d4d'))
    ctx.set_line_width(16)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    text(ctx, 'SALES', 300, 1090, 44, '#9aa3b5')
    if t > W_at('millions.') - 0.05:
        stamp(ctx, '$ MILLIONS', 540, 470, t - W_at('millions.') + 0.05, col='#2f9e44', size=120, rot=-0.06)


@shot(6.7, 9.6, z0=1.12, z1=1.0, pan=(0, -20))
def s_map(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#5fb7e8', '#2f7fb8')
    # stylised California coast
    ctx.move_to(380, 200)
    ctx.curve_to(330, 500, 260, 700, 330, 950)
    ctx.curve_to(400, 1200, 520, 1400, 700, 1650)
    ctx.line_to(1100, 1650)
    ctx.line_to(1100, 200)
    ctx.close_path()
    paint(ctx, '#e9d8a6', lw=8)
    for i in range(5):
        ctx.arc(700 + (i % 3) * 120, 500 + i * 150, 40, 0, 2 * math.pi)
        ctx.set_source_rgba(0.55, 0.7, 0.4, 0.5)
        ctx.fill()
    # pin drop
    st = 6.8
    p = back_out(min(1, max(0, (t - st) / 0.4)))
    py = 820 - (1 - p) * 500
    ctx.save()
    ctx.translate(410, py)
    ctx.move_to(0, 0)
    ctx.curve_to(-70, -80, -70, -150, 0, -150)
    ctx.curve_to(70, -150, 70, -80, 0, 0)
    paint(ctx, '#e02424', lw=7)
    ctx.arc(0, -105, 22, 0, 2 * math.pi)
    paint(ctx, '#ffffff', lw=0)
    ctx.restore()
    if t > W_at('2005,'):
        k = back_out(min(1, (t - W_at('2005,')) / 0.3))
        ctx.save()
        ctx.translate(540, 450)
        ctx.scale(k, k)
        rrect(ctx, -300, -80, 600, 160, 26)
        paint(ctx, '#111111', lw=0)
        text(ctx, 'MARCH 2005', 0, 0, 96, '#ffd23f')
        ctx.restore()
    if t > W_at('San'):
        text(ctx, 'SAN JOSE, CA', 560, 960, 64, '#1d1d2b', lw=0)


@shot(9.6, 14.5, z0=1.0, z1=1.1, pan=(-20, 0))
def s_anna(ctx, t, lt):
    set_restaurant(ctx, t)
    # table
    rrect(ctx, 80, 1180, 920, 60, 18)
    paint(ctx, '#8b5a2b', lw=7)
    chili_bowl(ctx, 330, 1140, 0.5, t)
    scream = t > W_at('found')
    char(ctx, 680, 1760, 1.15, t, pose='up' if scream else 'down', mouth='o' if scream else 'smile',
         brow='up' if scream else 'neutral', look=(-1, 0), **ANNA)
    if t > W_at('Anna'):
        k = back_out(min(1, (t - W_at('Anna')) / 0.3))
        ctx.save()
        ctx.translate(540, 560)
        ctx.scale(k, k)
        rrect(ctx, -300, -70, 600, 140, 24)
        paint(ctx, '#fff3bf', lw=8)
        text(ctx, 'ANNA AYALA', 0, -18, 66, '#1d1d2b')
        text(ctx, 'THE CUSTOMER', 0, 38, 34, '#b3262d')
        ctx.restore()
    if t > W_at('worldwide.') - 0.1:
        lt2 = t - W_at('worldwide.') + 0.1
        for i, (xx, yy, lab) in enumerate(((240, 820, 'BREAKING'), (840, 760, 'NEWS'), (540, 300, 'LIVE'))):
            if lt2 > i * 0.18:
                k = back_out(min(1, (lt2 - i * 0.18) / 0.25))
                tv(ctx, xx, yy, 0.95 * k, lab, t)


@shot(14.5, 17.8, z0=1.08, z1=1.0)
def s_crash(ctx, t, lt):
    set_restaurant(ctx, t)
    ctx.rectangle(0, 0, W, H)
    ctx.set_source_rgba(0.1, 0.1, 0.2, 0.35)
    ctx.fill()
    # empty tables
    for xx in (220, 860):
        rrect(ctx, xx - 120, 1150, 240, 40, 12)
        paint(ctx, '#8b5a2b', lw=6)
        rrect(ctx, xx - 12, 1190, 24, 260, 6)
        paint(ctx, '#6b4423', lw=5)
    if t > W_at('crash.') - 0.1:
        lt2 = t - W_at('crash.') + 0.1
        ctx.save()
        ctx.translate(540, 520)
        ar = ease(min(1, lt2 / 0.5))
        ctx.rotate(0.5)
        rrect(ctx, -40, -260 * ar, 80, 260 * ar, 10)
        paint(ctx, '#e02424', lw=7)
        ctx.restore()
        stamp(ctx, 'SALES CRASH', 540, 400, lt2, col='#e02424', size=110, rot=-0.08)
    if t > W_at('Workers'):
        for i, xx in enumerate((300, 780)):
            char(ctx, xx, 1760, 0.95, t, skin=['light', 'brown'][i] if i else 'light', hat='cap',
                 hat_col='#d62828', shirt='#d62828', mouth='frown', brow='sad', seed=20 + i, look=(0, 1))
    if t > W_at('shifts.'):
        stamp(ctx, 'HOURS CUT', 540, 760, t - W_at('shifts.'), col='#1d3557', size=96, rot=0.06)


@shot(17.8, 22.2, z0=1.0, z1=1.12, pan=(15, 0))
def s_search(ctx, t, lt):
    set_office(ctx, t, '#e3ecf5', '#bccbdc')
    # steel kitchen counters
    rrect(ctx, -20, 1100, W + 40, 360, 10)
    paint(ctx, '#aeb8c6', lw=7)
    for i in range(4):
        rrect(ctx, 40 + i * 260, 1150, 220, 260, 10)
        paint(ctx, '#c7cfda', lw=5)
    # checklist
    rrect(ctx, 120, 300, 520, 640, 20)
    paint(ctx, '#fffdf2', lw=8)
    items = [('KITCHENS', W_at('kitchen,')), ('SUPPLIERS', W_at('supplier...')), ('STAFF', 20.7)]
    for i, (lab, st) in enumerate(items):
        y = 420 + i * 170
        text(ctx, lab, 330, y, 54, '#1d1d2b', align='center')
        rrect(ctx, 500, y - 40, 80, 80, 12)
        paint(ctx, '#ffffff', lw=5)
        if t > st:
            text(ctx, 'X', 540, y, 72, '#e02424')
    # inspector with magnifier
    ix = 820 + math.sin(lt * 2) * 30
    char(ctx, ix, 1720, 1.0, t, hair='short', shirt='#ffffff', pants='#2a2f45', mouth='flat', brow='angry',
         look=(-1, 0), pose='point', seed=31)
    ctx.arc(ix - 210, 1080 + math.sin(lt * 3) * 20, 70, 0, 2 * math.pi)
    paint(ctx, '#bde0fe', lw=10)
    if t > W_at('nothing.'):
        stamp(ctx, 'NOTHING', 540, 1050, t - W_at('nothing.'), col='#e02424', size=150, rot=-0.12)


@shot(22.2, 24.4, z0=1.2, z1=1.0)
def s_wait(ctx, t, lt):
    set_dark(ctx)
    glow(ctx, 540, 900, 600, '#ff3b3b', 0.3 + 0.1 * math.sin(lt * 9))
    k = back_out(min(1, lt / 0.2))
    ctx.save()
    ctx.translate(540, 860)
    ctx.scale(k, k)
    rrect(ctx, -400, -150, 800, 300, 30)
    paint(ctx, '#111111', lw=8)
    text(ctx, 'WAIT...', 0, -40, 130, '#ffd23f')
    text(ctx, 'IT GETS CRAZIER', 0, 70, 62, '#ffffff')
    ctx.restore()


@shot(24.4, 27.6, z0=1.0, z1=1.1)
def s_lawsuits(ctx, t, lt):
    set_office(ctx, t, '#f3e6d0', '#d8c4a4')
    rrect(ctx, 60, 1250, 640, 70, 14)
    paint(ctx, '#5b4636', lw=7)
    n = 0
    if t > W_at('dozen') - 0.3:
        n = min(12, int((t - W_at('dozen') + 0.3) / 0.09) + 1)
    paper_stack(ctx, 380, 1230, n * 3, t)
    if n:
        k = back_out(min(1, (t - W_at('dozen') + 0.3) / 0.25))
        ctx.save()
        ctx.translate(380, 420)
        ctx.scale(k, k)
        rrect(ctx, -300, -110, 600, 220, 30)
        paint(ctx, '#111111', lw=0)
        text(ctx, f'{n}', 0, -20, 130, '#ffd23f')
        text(ctx, 'PAST LAWSUITS', 0, 70, 48, '#ffffff')
        ctx.restore()
    char(ctx, 820, 1760, 1.05, t, pose='hips', mouth='smirk', brow='sly', look=(-1, 0), **ANNA)


@shot(27.6, 31.3, z0=1.12, z1=1.0)
def s_arrest(ctx, t, lt):
    set_night(ctx, t)
    police_lights(ctx, t)
    up = t > W_at('arrest')
    char(ctx, 330, 1760, 1.0, t, pose='up' if up else 'down', mouth='o', brow='up', **ANNA)
    if t > W_at('husband.') - 0.2:
        k = back_out(min(1, (t - W_at('husband.') + 0.2) / 0.3))
        ctx.save()
        ctx.translate(760, 1760)
        ctx.scale(k, k)
        char(ctx, 0, 0, 1.0, t, pose='up', mouth='o', brow='up', look=(-1, 0), **HUSB)
        ctx.restore()
    if up:
        stamp(ctx, 'BUSTED', 540, 460, t - W_at('arrest'), size=150)
    if t > W_at('Nine'):
        bars(ctx, 40, 1040, 900, 1460, n=11)
        stamp(ctx, '9 YEARS EACH', 540, 720, t - W_at('Nine'), col='#ff922b', size=104, rot=0.07)
    police_lights(ctx, t + 0.25, 0.4)


GUESS_A, GUESS_B = 32.2, W_at('twenty-one') - 0.02


@shot(31.3, 35.6, z0=1.0, z1=1.14)
def s_amount(ctx, t, lt):
    set_dark(ctx, '#0b3d2e', '#06201a')
    if t < GUESS_B:
        # judge's gavel
        ctx.save()
        ctx.translate(540, 1000)
        ctx.rotate(-0.5 + 0.5 * abs(math.sin(lt * 4)))
        rrect(ctx, -20, -40, 40, 360, 14)
        paint(ctx, '#8b5a2b', lw=6)
        rrect(ctx, -120, -110, 240, 110, 30)
        paint(ctx, '#a0522d', lw=7)
        ctx.restore()
        text(ctx, 'THE JUDGE SAYS', 540, 520, 72, '#ffffff', lw=10)
        if t > GUESS_A:
            k = back_out(min(1, (t - GUESS_A) / 0.15))
            ctx.save()
            ctx.translate(540, 760)
            ctx.scale(k, k)
            rrect(ctx, -440, -90, 880, 180, 30)
            paint(ctx, '#ffd23f', lw=8)
            text(ctx, 'GUESS THE AMOUNT?', 0, 0, 80, '#111111')
            ctx.restore()
    else:
        money_rain(ctx, t, 26, 17, t0=GUESS_B, speed=520)
        lt2 = t - GUESS_B
        v = int(21_000_000 * ease(lt2 / 1.1))
        k = back_out(min(1, lt2 / 0.3))
        ctx.save()
        ctx.translate(540, 760)
        ctx.scale(k, k)
        rrect(ctx, -480, -150, 960, 300, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, -20, 136, '#7CFC8A', lw=14)
        text(ctx, "OWED TO WENDY'S", 0, 95, 54, '#ffffff', lw=8)
        ctx.restore()


@shot(35.6, 38.6, z0=1.15, z1=1.0, pan=(0, 20))
def s_cheap(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#ff4fa3', '#7b2ff7')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.fill()
    # price tag swinging
    sw = math.sin(lt * 3) * 0.12
    ctx.save()
    ctx.translate(540, 420)
    ctx.rotate(sw)
    ctx.move_to(0, 0)
    ctx.line_to(0, 160)
    paint(ctx, None, stroke='#ffffff', lw=6)
    ctx.translate(0, 160)
    ctx.move_to(-260, 60)
    ctx.line_to(-170, 0)
    ctx.line_to(260, 0)
    ctx.line_to(260, 300)
    ctx.line_to(-170, 300)
    ctx.line_to(-260, 240)
    ctx.close_path()
    paint(ctx, '#fff3bf', lw=9)
    ctx.arc(-190, 150, 22, 0, 2 * math.pi)
    paint(ctx, '#7b2ff7', lw=5)
    text(ctx, '9 YEARS', 50, 110, 96, '#1d1d2b')
    text(ctx, 'PRISON', 50, 200, 56, '#b3262d')
    ctx.restore()
    if t > W_at('cheap.'):
        stamp(ctx, 'CHEAP?', 540, 1100, t - W_at('cheap.'), col='#e02424', size=150, rot=-0.12)


@shot(38.6, 42.45, z0=1.0, z1=1.06)
def s_evidence(ctx, t, lt):
    set_dark(ctx, '#10141f', '#1d2740')
    glow(ctx, 540, 760, 420, '#ffffff', 0.25)
    # evidence bag with finger
    ctx.save()
    ctx.translate(540, 760)
    ctx.rotate(math.sin(lt * 1.5) * 0.05)
    rrect(ctx, -200, -260, 400, 520, 24)
    ctx.set_source_rgba(0.85, 0.92, 1, 0.35)
    ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#16131f'))
    ctx.set_line_width(7)
    ctx.stroke()
    rrect(ctx, -200, -260, 400, 50, 10)
    paint(ctx, '#e02424', lw=5)
    text(ctx, 'EVIDENCE', 0, -235, 34, '#ffffff')
    finger(ctx, 0, 40, 1.1, rot=0.3)
    ctx.restore()
    if t > W_at('Her'):
        k = back_out(min(1, (t - W_at('Her')) / 0.3))
        ctx.save()
        ctx.translate(260, 1690)
        ctx.scale(k, k)
        char(ctx, 0, 0, 0.82, t, pose='down', mouth='smirk', brow='sly', look=(1, 0), **HUSB)
        ctx.restore()
    if t > W_at('coworker...'):
        k = back_out(min(1, (t - W_at('coworker...')) / 0.3))
        ctx.save()
        ctx.translate(820, 1690)
        ctx.scale(k, k)
        char(ctx, 0, 0, 0.82, t, pose='down', mouth='flat', brow='up', look=(-1, 0), **WORKER)
        ctx.restore()
        text(ctx, 'COWORKER', 820, 1120, 54, '#ffd23f', lw=10)


@shot(42.45, TEASE_A, z0=1.08, z1=1.0, pan=(-25, 0))
def s_debt(ctx, t, lt):
    set_road(ctx, t)
    for xx in (110, 980):
        cone(ctx, xx, 1330, 0.9)
    # road roller
    rx = 160 + lt * 25
    rrect(ctx, rx - 20, 1060, 300, 160, 24)
    paint(ctx, '#ffb703', lw=7)
    ctx.arc(rx + 20, 1250, 90, 0, 2 * math.pi)
    paint(ctx, '#555b66', lw=7)
    ctx.arc(rx + 240, 1260, 60, 0, 2 * math.pi)
    paint(ctx, '#3a3f4b', lw=7)
    if t > W_at('accident...'):
        stamp(ctx, 'PAVING ACCIDENT', 540, 470, t - W_at('accident...'), col='#ff7a1a', size=86, rot=-0.06)
    give = t > W_at('handed')
    char(ctx, 300, 1760, 1.0, t, pose='give' if give else 'down', give_side=1, mouth='flat', brow='sad',
         **WORKER)
    char(ctx, 790, 1760, 1.0, t, pose='give' if give else 'hips', give_side=-1, mouth='grin', brow='sly',
         look=(-1, 0), **HUSB)
    # bandage on worker's hand
    if give:
        g = ease((t - W_at('handed')) / 0.6)
        bx = 450 + 110 * g
        rrect(ctx, bx - 60, 1340 - 40, 120, 80, 12)
        paint(ctx, '#d9c9a3', lw=6)
        text(ctx, '?', bx, 1340, 56, '#5b4636')
    if t > W_at('fifty-dollar') - 0.05:
        lt2 = t - W_at('fifty-dollar') + 0.05
        k = back_out(min(1, lt2 / 0.25))
        ctx.save()
        ctx.translate(540, 760)
        ctx.scale(k, k)
        ctx.rotate(-0.06)
        rrect(ctx, -330, -150, 660, 300, 24)
        paint(ctx, '#b7e4a5', lw=10)
        rrect(ctx, -300, -120, 600, 240, 16)
        paint(ctx, None, stroke='#2f6b2a', lw=6)
        text(ctx, '$50', 0, 0, 190, '#1f4d1b')
        ctx.restore()
        if lt2 > 0.5:
            stamp(ctx, 'DEBT PAID', 540, 1000, lt2 - 0.5, col='#e02424', size=110, rot=0.1)


@shot(TEASE_A, D, z0=1.0, z1=1.08)
def s_tease(ctx, t, lt):
    set_dark(ctx, '#0a1020', '#1d2740')
    glow(ctx, 540, 900, 600, '#ffd23f', 0.18)
    k = back_out(min(1, lt / 0.25))
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    rrect(ctx, -440, -300, 880, 600, 36)
    paint(ctx, '#f2c94c', lw=8)
    rrect(ctx, -440, -360, 320, 90, 20)
    paint(ctx, '#f2c94c', lw=8)
    text(ctx, 'NEXT FILE', 0, -190, 84, '#1d1d2b')
    text(ctx, 'The man who bought', 0, -60, 66, '#1d1d2b')
    text(ctx, 'the U.S. Navy...', 0, 30, 66, '#1d1d2b')
    text(ctx, '...then cut off his', 0, 140, 58, '#b3262d')
    text(ctx, 'ankle monitor', 0, 220, 58, '#b3262d')
    ctx.restore()


# ---------------------------------------------------------------- captions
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
    if t < 2.6:
        k = back_out(min(1, t / 0.3))
        ctx.save()
        ctx.translate(540, 230)
        ctx.scale(k, k)
        rrect(ctx, -330, -62, 660, 124, 30)
        paint(ctx, '#111111', lw=0)
        rrect(ctx, -290, -32, 90, 64, 8)
        paint(ctx, '#f2c94c', lw=4)
        rrect(ctx, -290, -42, 40, 20, 6)
        paint(ctx, '#f2c94c', lw=4)
        text(ctx, 'CASE FILE #005', 40, 0, 64, '#ffffff')
        ctx.restore()
    else:
        ctx.save()
        rrect(ctx, 40, 120, 300, 64, 18)
        ctx.set_source_rgba(0, 0, 0, 0.55)
        ctx.fill()
        rrect(ctx, 58, 136, 44, 32, 5)
        paint(ctx, '#f2c94c', lw=3)
        text(ctx, 'CASE FILE #005', 215, 152, 32, '#ffffff', align='center')
        ctx.restore()


COVER_T = D - 0.15


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#1b1030', '#3a0d1c')
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 980)
        ctx.line_to(540 + math.cos(a) * 1600, 980 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 980 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.8, 0.3, 0.06)
        ctx.fill()
    glow(ctx, 540, 1000, 650, '#ffcf5c', 0.35)
    rrect(ctx, 190, 300, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 330, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 320, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #005', 590, 360, 60, '#ffffff')
    text(ctx, 'THE $21 MILLION', 540, 560, 104, '#ffd23f', lw=16)
    text(ctx, "WENDY'S CHILI", 540, 690, 120, '#ffffff', lw=16)
    text(ctx, 'FINGER SCAM', 540, 820, 120, '#ffffff', lw=16)
    chili_bowl(ctx, 330, 1240, 0.62, 0.3)
    ctx.save()
    ctx.rectangle(0, 0, W, 1225)
    ctx.clip()
    finger(ctx, 340, 1140, 0.8, rot=0.15)
    ctx.restore()
    char(ctx, 790, 1580, 1.0, 0.5, pose='hips', mouth='smirk', brow='sly', look=(-1, 0), bob=False, **ANNA)
    stamp(ctx, 'FAKE', 330, 1000, 1.0, size=130, rot=-0.15)
    text(ctx, 'The finger cost $50.', 540, 1625, 64, '#ffffff', lw=10)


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


HITS = [W_at('finger...'), W_at('millions.'), W_at('crash.'), W_at('nothing.'), W_at('arrest'), W_at('Nine'),
        W_at('twenty-one'), W_at('cheap.'), W_at('fifty-dollar')]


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

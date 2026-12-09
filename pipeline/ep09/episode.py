"""Case Files #009 - Coca-Cola secrets sold to Pepsi. Renders video (no audio)."""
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
D = round(TEASE_A + 1.32 + 0.6, 1)   # tease ~1.3s + 0.6s cover; music is trimmed to D in a sandbox node

KEY = {"Coca-Cola's", 'secrets', 'Pepsi.', 'one', 'point', 'five', 'million', 'dollars!', 'federal', 'crime.',
       'Joya', 'Williams', 'Coke.', 'Cameras', 'caught', 'files', 'drink', 'sample.', 'Pepsi', '"Dirk."',
       "didn't", 'buy.', 'Coke', 'FBI.', "FBI's", 'fake', 'buyer', 'thirty', 'thousand', 'dollars...', 'Girl',
       'Scout', 'cookie', 'box.', 'arrested.', 'eight', 'years.', 'More', 'prosecutors', 'Harsh.', 'friend', 'picks'}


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
RED = '#d7192a'
BLUE = '#1f4fbf'
JOYA = dict(skin='brown', hair='bun', hair_col='#1e130d', shirt='#b3122a', pants='#2a1d22', seed=6, blush=True)
DIRK = dict(skin='tan', hair='short', hair_col='#141414', shirt='#3b3f4a', pants='#1d1d2b', seed=11)
AGENT = dict(skin='light', hair='short', hair_col='#3b2a20', shirt='#2b2f3a', pants='#1d1d2b', detail='tie',
             tie_col='#111111', shades=True, seed=21)


def secret_bottle(ctx, x, y, s, t, rot=0.0, glow_a=0.5):
    """generic glass bottle with a plain white label (no brand shape), base at y"""
    glow(ctx, x, y - 230 * s, 330 * s, '#fff2a8', glow_a * (0.8 + 0.2 * math.sin(t * 7)))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.move_to(-38, -460)
    ctx.line_to(38, -460)
    ctx.line_to(38, -330)
    ctx.curve_to(100, -290, 110, -230, 110, -180)
    ctx.line_to(110, -20)
    ctx.curve_to(110, 0, 90, 0, 80, 0)
    ctx.line_to(-80, 0)
    ctx.curve_to(-90, 0, -110, 0, -110, -20)
    ctx.line_to(-110, -180)
    ctx.curve_to(-110, -230, -100, -290, -38, -330)
    ctx.close_path()
    ctx.set_source_rgba(0.55, 0.85, 0.7, 0.55)
    ctx.fill_preserve()
    ctx.set_source_rgba(*hx('#17141f'))
    ctx.set_line_width(8)
    ctx.stroke()
    # liquid
    ctx.rectangle(-104, -230, 208, 224)
    ctx.set_source_rgba(0.35, 0.12, 0.05, 0.75)
    ctx.fill()
    rrect(ctx, -46, -500, 92, 46, 10)
    paint(ctx, '#c9ced8', lw=6)
    rrect(ctx, -112, -200, 224, 120, 6)
    paint(ctx, '#ffffff', lw=6)
    text(ctx, 'SAMPLE', 0, -158, 34, '#1d1d2b')
    text(ctx, 'NOT FOR SALE', 0, -112, 20, '#e02424')
    ctx.rectangle(-70, -440, 22, 300)
    ctx.set_source_rgba(1, 1, 1, 0.35)
    ctx.fill()
    ctx.restore()


def folder(ctx, x, y, s, rot=0.0, label='TOP SECRET', col='#e9c46a'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -170, -150, 130, 40, 10)
    paint(ctx, col, lw=6)
    rrect(ctx, -170, -125, 340, 250, 14)
    paint(ctx, col, lw=7)
    rrect(ctx, -120, -40, 240, 70, 8)
    ctx.set_source_rgba(1, 1, 1, 0.9)
    ctx.fill()
    text(ctx, label, 0, -5, 34, '#e02424')
    ctx.restore()


def red_case(ctx, x, y, s, open_amt=0.0, t=0.0):
    """red briefcase; when open shows a folder and the glowing bottle"""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -60, -190, 120, 60, 20)
    paint(ctx, None, stroke='#4a0d14', lw=18)
    if open_amt > 0:
        ctx.save()
        ctx.translate(0, -150)
        ctx.scale(1, -0.25 - 0.75 * open_amt)
        rrect(ctx, -200, 0, 400, 150, 22)
        paint(ctx, '#8f1420', lw=7)
        ctx.restore()
        glow(ctx, 0, -160, 320, '#fff2a8', 0.55 * open_amt)
    rrect(ctx, -200, -150, 400, 260, 26)
    paint(ctx, '#b3122a', lw=8)
    if open_amt > 0:
        folder(ctx, -70, -150, 0.6 * open_amt, rot=-0.15)
        secret_bottle(ctx, 95, -60, 0.48 * open_amt, t, glow_a=0.0)
    rrect(ctx, -40, -50, 80, 36, 8)
    paint(ctx, '#e3b341', lw=5)
    ctx.restore()


def cookie_box(ctx, x, y, s, t, open_amt=0.0, rot=0.0):
    """generic yellow cookie box (no logo); open_amt 0..1 flips the lid, cash bursts out"""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    # back + cash inside
    rrect(ctx, -230, -300, 460, 300, 18)
    paint(ctx, '#e8b52a', lw=8)
    if open_amt > 0:
        r = random.Random(4)
        for i in range(16):
            cash(ctx, r.uniform(-160, 160), -260 - r.uniform(0, 160) * open_amt, 1.0,
                 rot=r.uniform(-0.8, 0.8))
    # front panel
    rrect(ctx, -240, -230, 480, 300, 18)
    paint(ctx, '#ffd23f', lw=8)
    rrect(ctx, -200, -200, 400, 120, 14)
    paint(ctx, '#ffffff', lw=5)
    text(ctx, 'COOKIES', 0, -140, 70, '#7a4a12')
    for i in range(3):
        cx = -120 + i * 120
        ctx.arc(cx, -10, 44, 0, 2 * math.pi)
        paint(ctx, '#c98a3c', lw=5)
        for j in range(4):
            ctx.arc(cx - 18 + (j % 2) * 30, -24 + (j // 2) * 26, 6, 0, 2 * math.pi)
            paint(ctx, '#4a2a0e', stroke=None)
    # lid
    ctx.save()
    ctx.translate(-240, -230)
    ctx.rotate(-1.9 * open_amt)
    rrect(ctx, 0, -60, 480, 60, 14)
    paint(ctx, '#f2c230', lw=7)
    ctx.restore()
    ctx.restore()


def desk_phone(ctx, x, y, s, t, col, ring=0.0, label=''):
    sh = math.sin(t * 60) * 8 * ring
    ctx.save()
    ctx.translate(x + sh, y)
    ctx.scale(s, s)
    rrect(ctx, -170, -60, 340, 160, 30)
    paint(ctx, col, lw=8)
    rrect(ctx, -70, -10, 140, 90, 14)
    paint(ctx, '#f4f4f4', lw=5)
    for i in range(9):
        ctx.arc(-40 + (i % 3) * 40, 10 + (i // 3) * 26, 8, 0, 2 * math.pi)
        paint(ctx, '#555555', stroke=None)
    lift = 60 * ring
    ctx.save()
    ctx.translate(0, -80 - lift)
    ctx.rotate(-0.2 * ring)
    rrect(ctx, -200, -36, 400, 72, 36)
    paint(ctx, col, lw=8)
    ctx.restore()
    if label:
        text(ctx, label, 0, 160, 54, '#ffffff', lw=10)
    if ring > 0:
        for k in range(3):
            a = 0.3 + 0.7 * ((t * 3 + k / 3) % 1)
            ctx.arc(0, -90, 230 + 80 * ((t * 3 + k / 3) % 1), math.pi * 1.15, math.pi * 1.85)
            ctx.set_source_rgba(1, 1, 1, 0.6 * (1 - a) * ring)
            ctx.set_line_width(8)
            ctx.stroke()
    ctx.restore()


def envelope(ctx, x, y, s, rot=0.0, to='TO: PEPSI'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -260, -160, 520, 320, 12)
    paint(ctx, '#f7f0dd', lw=7)
    ctx.move_to(-260, -160)
    ctx.line_to(0, 30)
    ctx.line_to(260, -160)
    paint(ctx, None, lw=6)
    rrect(ctx, 150, -130, 80, 90, 6)
    paint(ctx, RED, lw=4)
    text(ctx, to, 0, 100, 44, '#1d1d2b')
    ctx.restore()


def scanlines(ctx, t, a=0.12):
    for y in range(0, H, 8):
        ctx.rectangle(0, y, W, 3)
    ctx.set_source_rgba(0, 0, 0, a)
    ctx.fill()
    yb = (t * 600) % (H + 200) - 100
    ctx.rectangle(0, yb, W, 60)
    ctx.set_source_rgba(1, 1, 1, 0.05)
    ctx.fill()


def set_dark(ctx, c1='#140d1c', c2='#3a0d1c'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


def split_bg(ctx, t, mid=540):
    vgrad(ctx, 0, 0, mid, H, '#7a0c18', '#2a0408')
    ctx.rectangle(mid, 0, W - mid, H)
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hx('#0c2a7a'))
    g.add_color_stop_rgba(1, *hx('#040c2a'))
    ctx.set_source(g)
    ctx.fill()
    glow(ctx, mid, 1000, 120, '#ffffff', 0.25)
    ctx.rectangle(mid - 4, 0, 8, H)
    ctx.set_source_rgba(1, 1, 1, 0.6)
    ctx.fill()


# ---------------------------------------------------------------- shots (real timings, 2026-12-09)
B_VAULT = 1.55
B_MONEY = W_at('For') - 0.12
B_RULE = W_at('Selling') - 0.06
B_JOYA = W_at('Joya') - 0.04
B_CAM = W_at('Cameras') - 0.02
B_LETTER = W_at('Her') - 0.04
B_BUT = W_at('But') - 0.08
B_PHONES = W_at('Pepsi', 2) - 0.04
B_AIR = W_at('The', 1) - 0.06
GUESS_B = W_at('dollars...') + 0.1
REVEAL = W_at('cookie') - 0.15
B_ARREST = W_at('All') - 0.06
B_YEARS = W_at('Williams', 2) - 0.06
B_CARD = W_at('Honestly?') - 0.06
B_SHARE = W_at('Send') - 0.06


@shot(0.0, B_VAULT, z0=1.1, z1=1.0, pan=(0, -10), punch=False)
def s_hook(ctx, t, lt):
    # signature opener: a red briefcase sliding across the line from the COKE side to the PEPSI side
    split_bg(ctx, t)
    text(ctx, 'COCA-COLA', 270, 700, 70, '#ffffff', lw=10)
    text(ctx, 'PEPSI', 810, 700, 80, '#ffffff', lw=10)
    u = ease(min(1, t / 1.4))
    x = 400 + 280 * u
    shake = math.sin(t * 60) * 5
    red_case(ctx, x + shake, 1260, 1.75, open_amt=1.0, t=t)
    # motion streaks
    for i in range(6):
        ctx.rectangle(x - 520 - i * 30, 1000 + i * 45, 260, 10)
        ctx.set_source_rgba(1, 1, 1, 0.18 * (1 - u * 0.7))
        ctx.fill()
    # hook text + exact $ from frame 1
    rrect(ctx, 60, 230, 960, 300, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, "COCA-COLA'S SECRETS", 540, 305, 74, '#ff5c5c', lw=10)
    text(ctx, 'FOR SALE... TO PEPSI', 540, 395, 64, '#7fb2ff', lw=10)
    text(ctx, 'ASKING $1,500,000', 540, 475, 56, '#7CFC8A', lw=8)


@shot(B_VAULT, B_MONEY, z0=1.35, z1=1.05, pan=(0, 20))
def s_vault(ctx, t, lt):
    # whip in: the secret itself, a glowing unreleased drink in a laser-grid vault
    set_dark(ctx, '#1a0508', '#3a0a12')
    for i in range(9):
        y = 650 + i * 110 + math.sin(t * 3 + i) * 12
        ctx.move_to(0, y)
        ctx.line_to(W, y + 80)
        ctx.set_source_rgba(1, 0.15, 0.2, 0.35)
        ctx.set_line_width(5)
        ctx.stroke()
    rrect(ctx, 340, 1350, 400, 120, 10)
    paint(ctx, '#2a2f3a', lw=8)
    secret_bottle(ctx, 540, 1350, 1.35, t, rot=math.sin(t * 2) * 0.03, glow_a=0.7)
    text(ctx, 'COCA-COLA', 540, 420, 96, '#ffffff', lw=12)
    text(ctx, 'TRADE SECRETS', 540, 525, 72, '#ffd23f', lw=10)
    stamp(ctx, 'TOP SECRET', 540, 690, lt - 0.15, col='#e02424', size=96, rot=-0.08)
    # a hand reaching in from the right (the buyer is Pepsi?)
    stamp(ctx, 'FOR PEPSI?', 800, 1560, t - W_at('Pepsi.', 1), col=BLUE, size=70, rot=0.1)


@shot(B_MONEY, B_RULE, z0=1.3, z1=1.0, pan=(0, -18))
def s_money(ctx, t, lt):
    # second jolt, the biggest moment of the opening: $1.5M explodes out of the case
    split_bg(ctx, t)
    st = W_at('million') - 0.05
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.6
        ctx.move_to(540, 1100)
        ctx.line_to(540 + math.cos(a) * 1600, 1100 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.17) * 1600, 1100 + math.sin(a + 0.17) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 0.6, 0.08)
        ctx.fill()
    red_case(ctx, 540, 1350, 1.2, open_amt=1.0, t=t)
    money_rain(ctx, t, 46, 31, t0=B_MONEY - 0.3, speed=1000)
    if t > st:
        glow(ctx, 540, 900, 520, '#ffffff', 0.7 * max(0, 1 - (t - st) * 3))
        r = random.Random(8)
        for i in range(22):
            ang = r.uniform(0, 2 * math.pi)
            dd = (t - st) * r.uniform(700, 1400)
            cash(ctx, 540 + math.cos(ang) * dd, 1150 + math.sin(ang) * dd, 1.0, rot=ang + t * 4)
    v = int(1_500_000 * ease(min(1, max(0, t - W_at('one') + 0.1) / (st + 0.5 - W_at('one')))))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 560)
    ctx.scale(k * (1.0 + (0.12 * max(0, 1 - (t - st) * 4) if t > st else 0)), k)
    rrect(ctx, -510, -170, 1020, 340, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'${v:,}', 0, -30, 130, '#7CFC8A', lw=12)
    text(ctx, 'ASKING PRICE', 0, 100, 60, '#ffffff', lw=8)
    ctx.restore()


@shot(B_RULE, B_JOYA, z0=1.0, z1=1.14, pan=(-12, 0))
def s_rule(ctx, t, lt):
    # the one-line rule: selling company secrets = federal crime; cell bars slam down on "crime"
    set_dark(ctx, '#151a28', '#262c40')
    glow(ctx, 540, 900, 600, '#ffd23f', 0.2)
    folder(ctx, 540, 920, 1.8, rot=-0.05 + math.sin(t * 2) * 0.02, label='COMPANY SECRETS')
    for i in range(3):
        k = pop(lt - 0.2 - i * 0.12, 0.2)
        if k > 0:
            cash(ctx, 260 + i * 260, 1300, 1.3 * k, rot=-0.2 + i * 0.2)
    ct = W_at('crime.')
    if t > ct:
        u = ease(min(1, (t - ct) / 0.2))
        ctx.save()
        ctx.translate(0, -H * (1 - u))
        bars(ctx, 100, 980, 0, H, n=7)
        ctx.restore()
    rrect(ctx, 110, 330, 860, 190, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'THE RULE:', 540, 380, 50, '#ffd23f')
    text(ctx, 'SELLING THEM = CRIME', 540, 460, 70, '#ffffff', lw=8)
    if t > W_at('federal'):
        stamp(ctx, 'FEDERAL CRIME', 540, 1300, t - W_at('federal'), col='#e02424', size=96, rot=-0.06)


@shot(B_JOYA, B_CAM, z0=1.2, z1=1.0, pan=(0, -25))
def s_joya(ctx, t, lt):
    # main character: low angle, red power blazer, cold rim light, a sideways glance in a glass tower
    vgrad(ctx, 0, 0, W, H, '#2a0a10', '#0d0a1a')
    for i in range(8):
        ctx.rectangle(60 + i * 125, 150, 100, 1000)
        ctx.set_source_rgba(0.85, 0.2, 0.25, 0.12 + 0.05 * (i % 2))
        ctx.fill()
    for j in range(10):
        ctx.rectangle(0, 180 + j * 100, W, 4)
        ctx.set_source_rgba(1, 1, 1, 0.06)
        ctx.fill()
    text(ctx, 'COCA-COLA HQ', 540, 380, 70, '#ffffff', lw=10)
    glow(ctx, 760, 1100, 420, '#9fd0ff', 0.35)
    look = (-1, 0) if (lt % 1.6) < 0.8 else (1, 0)
    char(ctx, 540, 1720, 1.35, t, pose='hips', mouth='smirk', brow='sly', look=look, **JOYA)
    # desk with the boss's door behind
    rrect(ctx, 80, 1460, 920, 90, 14)
    paint(ctx, '#3a2a22', lw=8)
    k = pop(lt - 0.15, 0.25)
    ctx.save()
    ctx.translate(540, 1640)
    ctx.scale(k, k)
    rrect(ctx, -400, -60, 800, 120, 24)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'JOYA WILLIAMS', 0, -10, 56, '#ffd23f', lw=0)
    text(ctx, "secretary to a top Coke exec", 0, 40, 30, '#ffffff', lw=0)
    ctx.restore()


@shot(B_CAM, B_LETTER, z0=1.0, z1=1.1, pan=(10, 0))
def s_cam(ctx, t, lt):
    # security-camera POV: she stuffs files into bags, then lifts the glowing sample
    vgrad(ctx, 0, 0, W, H, '#3d4a44', '#1d2622')
    rrect(ctx, 90, 1250, 900, 120, 10)
    paint(ctx, '#4b5a52', lw=6)
    for i in range(4):
        rrect(ctx, 120 + i * 60, 380, 50, 860, 6)
        paint(ctx, '#56665d', lw=4)
    st_d = W_at('drink')
    char(ctx, 470, 1700, 1.1, t, pose='give' if t < st_d else 'up', mouth='flat', brow='sly', look=(1, 0.3),
         **JOYA)
    # tote bags on the desk
    for bx in (720, 880):
        ctx.move_to(bx - 70, 1250)
        ctx.line_to(bx - 85, 1060)
        ctx.line_to(bx + 85, 1060)
        ctx.line_to(bx + 70, 1250)
        ctx.close_path()
        paint(ctx, '#2f3b35', lw=7)
    # files flying into bags
    if t < st_d + 0.3:
        for i in range(6):
            ph = (lt * 1.6 + i / 6) % 1
            fx = 560 + ph * 260
            fy = 1150 - math.sin(ph * math.pi) * 260
            folder(ctx, fx, fy, 0.35, rot=ph * 2, label='CONFIDENTIAL')
    if t > st_d - 0.2:
        k = pop(t - st_d + 0.2, 0.3)
        secret_bottle(ctx, 640, 800, 0.85 * k, t, glow_a=0.6)
        map_card(ctx, 'UNRELEASED DRINK', 540, 1200, 56, '#111111', '#ffd23f', k)
    # camera overlay
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_SATURATE)
    ctx.restore()
    scanlines(ctx, t)
    if int(t * 2) % 2 == 0:
        ctx.arc(110, 300, 18, 0, 2 * math.pi)
        paint(ctx, '#ff2d2d', stroke=None)
    text(ctx, 'REC   CAM 04', 280, 300, 40, '#ffffff', lw=0)
    text(ctx, f'00:{int(lt * 10) % 60:02d}:{int(lt * 30) % 30:02d}', 860, 300, 40, '#ffffff', lw=0)
    for (cx, cy, dx, dy) in ((60, 240, 1, 1), (1020, 240, -1, 1), (60, 1820, 1, -1), (1020, 1820, -1, -1)):
        ctx.move_to(cx, cy + dy * 80)
        ctx.line_to(cx, cy)
        ctx.line_to(cx + dx * 80, cy)
        paint(ctx, None, stroke='#ffffff', lw=6)
    if t > W_at('caught'):
        stamp(ctx, 'CAUGHT ON CAMERA', 540, 520, t - W_at('caught'), col='#e02424', size=78, rot=-0.05)


@shot(B_LETTER, B_BUT, z0=1.2, z1=1.0, pan=(0, 15))
def s_letter(ctx, t, lt):
    # the offer letter flies in and unfolds; "Dirk" is signed on the word
    vgrad(ctx, 0, 0, W, H, '#0c1f4f', '#040c22')
    glow(ctx, 540, 900, 600, '#9fd0ff', 0.25)
    u = ease(min(1, lt / 0.5))
    envelope(ctx, 540 + (1 - u) * 900, 470, 0.75, rot=-0.08 * (1 - u) - 0.05)
    k = pop(lt - 0.6, 0.3)
    if k > 0:
        ctx.save()
        ctx.translate(540, 1010)
        ctx.rotate(0.03)
        ctx.scale(k, k)
        rrect(ctx, -380, -330, 760, 660, 14)
        paint(ctx, '#fffdf4', lw=8)
        text(ctx, 'To Pepsi:', -170, -250, 46, '#1d1d2b')
        text(ctx, 'Offering "very detailed', 0, -150, 46, '#1d1d2b')
        text(ctx, 'and confidential', 0, -80, 46, '#1d1d2b')
        text(ctx, 'information"', 0, -10, 46, '#1d1d2b')
        sd = W_at('"Dirk."')
        if t > sd - 0.1:
            n = min(1, (t - sd + 0.1) / 0.5)
            ctx.move_to(-120, 210)
            m = int(40 * n)
            for i in range(1, max(2, m)):
                q = i / 40
                ctx.line_to(-120 + 300 * q, 210 - 40 * math.sin(q * 14) * (1 - q * 0.4))
            ctx.set_source_rgba(*hx('#1f3fbf'))
            ctx.set_line_width(8)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
            if n >= 1:
                text(ctx, '"Dirk"', 140, 270, 50, '#1f3fbf')
        ctx.restore()
    char(ctx, 170, 1900, 0.75, t, pose='point', mouth='smirk', brow='sly', look=(1, -0.5),
         label='PARTNER', **DIRK)
    if t > W_at('"Dirk."') + 0.2:
        stamp(ctx, 'WHO IS DIRK?', 700, 1620, t - W_at('"Dirk."') - 0.2, col='#e02424', size=64, rot=0.08)


@shot(B_BUT, B_PHONES, z0=1.0, z1=1.25, punch=False)
def s_but(ctx, t, lt):
    # a beat of silence: a single spotlight on the letter on a dark Pepsi desk... then a big red NO
    set_dark(ctx, '#05070f', '#0a0f22')
    glow(ctx, 540, 1000, 420, '#fff3c4', 0.45)
    rrect(ctx, 140, 1150, 800, 60, 10)
    paint(ctx, '#2a2f45', lw=6)
    envelope(ctx, 540, 1000, 0.8, rot=0.04)
    text(ctx, 'PEPSI HQ', 540, 420, 70, '#7fb2ff', lw=10)
    text(ctx, 'BUT THEN...', 540, 560, 96, '#ffffff', lw=12)


@shot(B_PHONES, B_AIR, z0=1.12, z1=1.0, pan=(0, 15))
def s_phones(ctx, t, lt):
    # rival hotline: Pepsi declines, picks up the phone, calls Coke; Coke calls the FBI
    split_bg(ctx, t)
    t_no = W_at('buy.')
    t_call = W_at('called', 1)
    t_fbi = W_at('FBI.', 1)
    if t < t_call - 0.15:
        red_case(ctx, 540, 1250, 1.2, open_amt=1.0, t=t)
        if t > W_at('didn\'t') - 0.05:
            stamp(ctx, 'NO DEAL', 540, 760, t - W_at("didn't") + 0.05, col='#e02424', size=120, rot=-0.08)
        text(ctx, "PEPSI DIDN'T BUY", 540, 400, 80, '#ffffff', lw=12)
    else:
        ring1 = 1.0
        desk_phone(ctx, 810, 780, 1.05, t, BLUE, ring=ring1, label='PEPSI')
        desk_phone(ctx, 270, 780, 1.05, t + 0.3, RED, ring=1.0 if t > t_call + 0.2 else 0.0, label='COCA-COLA')
        # cord crossing the line
        ctx.move_to(700, 740)
        ctx.curve_to(600, 480 + math.sin(t * 6) * 40, 480, 480 - math.sin(t * 6) * 40, 380, 740)
        paint(ctx, None, stroke='#ffffff', lw=8)
        text(ctx, 'PEPSI CALLED COKE', 540, 400, 76, '#ffd23f', lw=12)
        if t > W_at('Coke', 1) - 0.1:
            k = pop(t - W_at('Coke', 1) + 0.1, 0.3)
            ctx.save()
            ctx.translate(540, 1150)
            ctx.scale(k * 0.85, k * 0.85)
            desk_phone(ctx, 0, 0, 0.9, t, '#111111', ring=1.0 if t > t_fbi - 0.2 else 0.3, label='')
            rrect(ctx, -170, 120, 340, 110, 20)
            paint(ctx, '#111111', lw=6)
            text(ctx, 'FBI', 0, 175, 80, '#ffffff', lw=0)
            ctx.restore()
        if t > t_fbi:
            police_lights(ctx, t, min(1, (t - t_fbi) * 3))


@shot(B_AIR, REVEAL, z0=1.0, z1=1.12, pan=(-15, 0))
def s_airport(ctx, t, lt):
    # the sting: an airport handoff; the undercover "buyer" in shades; GUESS flash before the reveal
    vgrad(ctx, 0, 0, W, H, '#c9d6e6', '#8fa3bd')
    for i in range(5):
        rrect(ctx, 40 + i * 210, 250, 180, 700, 10)
        paint(ctx, '#e6eef8', lw=5)
        ctx.move_to(60 + i * 210, 900)
        ctx.line_to(200 + i * 210, 300)
        ctx.set_source_rgba(1, 1, 1, 0.5)
        ctx.set_line_width(10)
        ctx.stroke()
    ph = (t * 0.12) % 1
    ctx.save()
    ctx.translate(-200 + ph * 1500, 520 - ph * 220)
    ctx.rotate(-0.15)
    rrect(ctx, -120, -18, 240, 36, 18)
    paint(ctx, '#ffffff', lw=4)
    ctx.restore()
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(*hx('#6d7a8c'))
    ctx.fill()
    text(ctx, 'AIRPORT, JUNE 2006', 540, 1040, 54, '#1d1d2b', lw=0)
    char(ctx, 300, 1760, 1.05, t, pose='give', give_side=1, mouth='flat', brow='neutral', look=(1, 0),
         label='FBI', **AGENT)
    char(ctx, 800, 1760, 1.05, t, pose='hips', mouth='grin', brow='sly', look=(-1, 0), label='PARTNER', **DIRK)
    cookie_box(ctx, 540, 1330, 0.6, t, open_amt=0.0, rot=-0.05)
    text(ctx, 'THE "BUYER" WAS FBI', 540, 330, 72, '#111111', lw=0)
    if t < GUESS_B:
        v = int(30_000 * ease(min(1, max(0, t - W_at('thirty') + 0.1) / 0.7)))
        if t > W_at('thirty') - 0.1:
            rrect(ctx, 200, 420, 680, 140, 30)
            paint(ctx, '#000000', lw=0)
            text(ctx, f'${v:,} CASH', 540, 490, 80, '#7CFC8A', lw=8)
    else:
        k = pop(t - GUESS_B, 0.18)
        ctx.save()
        ctx.translate(540, 560)
        ctx.scale(k, k)
        rrect(ctx, -470, -110, 940, 220, 30)
        paint(ctx, '#ffd23f', lw=8)
        text(ctx, 'GUESS WHERE', 0, -40, 72, '#111111')
        text(ctx, 'THE CASH WAS?', 0, 45, 64, '#111111')
        bob = math.sin((t - GUESS_B) * 12) * 10
        ctx.move_to(-35, 125 + bob)
        ctx.line_to(35, 125 + bob)
        ctx.line_to(0, 180 + bob)
        ctx.close_path()
        paint(ctx, '#ffd23f', lw=6)
        ctx.restore()


@shot(REVEAL, B_ARREST, z0=1.25, z1=1.0, pan=(0, -20))
def s_cookies(ctx, t, lt):
    # SCREENSHOT MOMENT: a giant cookie box bursting open with $30,000
    vgrad(ctx, 0, 0, W, H, '#ffcf3f', '#ff7a1a')
    for i in range(16):
        a = i / 16 * 2 * math.pi + lt * 0.5
        ctx.move_to(540, 1150)
        ctx.line_to(540 + math.cos(a) * 1700, 1150 + math.sin(a) * 1700)
        ctx.line_to(540 + math.cos(a + 0.16) * 1700, 1150 + math.sin(a + 0.16) * 1700)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.13)
        ctx.fill()
    u = ease(min(1, lt / 0.35))
    cookie_box(ctx, 540, 1500, 1.5, t, open_amt=u, rot=math.sin(t * 9) * 0.02)
    money_rain(ctx, t, 30, 51, t0=REVEAL + 0.15, speed=900)
    rrect(ctx, 70, 250, 940, 300, 34)
    paint(ctx, '#111111', lw=0)
    text(ctx, '$30,000 IN A', 540, 330, 86, '#7CFC8A', lw=10)
    text(ctx, 'GIRL SCOUT COOKIE BOX', 540, 450, 66, '#ffd23f', lw=10)


@shot(B_ARREST, B_YEARS, z0=1.0, z1=1.15)
def s_arrest(ctx, t, lt):
    set_dark(ctx, '#0b0d1a', '#1a0d1a')
    police_lights(ctx, t, 1.0)
    for i, (cfg, lab) in enumerate(((DIRK, 'PARTNER'), (JOYA, 'WILLIAMS'), (DIRK, 'PARTNER 2'))):
        k = pop(lt - 0.1 - i * 0.18, 0.2)
        if k > 0:
            c = dict(cfg)
            if i == 2:
                c.update(skin='light', hair_col='#5a4632', shirt='#4a4f5a', seed=31)
            char(ctx, 220 + i * 320, 1650, 0.85 * k, t, pose='down', mouth='o', brow='sad', look=(0, 0), **c)
            text(ctx, lab, 220 + i * 320, 1720, 40, '#ffffff', lw=8)
    text(ctx, 'ALL THREE', 540, 360, 110, '#ffffff', lw=12)
    if t > W_at('arrested.'):
        stamp(ctx, 'ARRESTED', 540, 640, t - W_at('arrested.'), col='#e02424', size=130, rot=-0.07)


@shot(B_YEARS, B_CARD, z0=1.12, z1=1.0, pan=(0, -15))
def s_years(ctx, t, lt):
    # twist staging: the judge's sentence bar smashes past what prosecutors asked for
    vgrad(ctx, 0, 0, W, H, '#20140e', '#0d0806')
    glow(ctx, 540, 900, 600, '#ffcf5c', 0.2)
    te = W_at('eight')
    tm = W_at('More')
    if t < tm - 0.1:
        char(ctx, 540, 1800, 1.2, t, pose='down', mouth='o', brow='sad', look=(0, 0), **JOYA)
        bars(ctx, 120, 960, 900, 1900, n=7)
        if t > te - 0.05:
            k = pop(t - te + 0.05, 0.25)
            ctx.save()
            ctx.translate(540, 520)
            ctx.scale(k, k)
            rrect(ctx, -440, -150, 880, 300, 36)
            paint(ctx, '#000000', lw=0)
            text(ctx, '8 YEARS', 0, -20, 150, '#ff5c5c', lw=12)
            text(ctx, 'IN FEDERAL PRISON', 0, 95, 50, '#ffffff', lw=0)
            ctx.restore()
    else:
        lt2 = t - tm + 0.1
        text(ctx, 'THE SENTENCE', 540, 330, 80, '#ffffff', lw=10)
        # prosecutors' bar
        rrect(ctx, 120, 600, 840, 220, 24)
        paint(ctx, '#2a2f45', lw=6)
        u1 = ease(min(1, lt2 / 0.4))
        rrect(ctx, 140, 620, 560 * u1, 180, 18)
        paint(ctx, '#7fb2ff', lw=4)
        text(ctx, 'PROSECUTORS ASKED', 540, 560, 46, '#7fb2ff', lw=0)
        text(ctx, 'UP TO 6.5 YRS', 420, 710, 64, '#111111', lw=0)
        # judge's bar breaks past the frame
        rrect(ctx, 120, 1000, 840, 220, 24)
        paint(ctx, '#2a2f45', lw=6)
        text(ctx, 'THE JUDGE GAVE', 540, 960, 46, '#ff5c5c', lw=0)
        ta = W_at('prosecutors')
        u2 = ease(min(1, max(0, t - ta) / 0.5))
        wbar = 160 + 900 * u2
        rrect(ctx, 140, 1020, wbar, 180, 18)
        paint(ctx, '#ff3b3b', lw=4)
        text(ctx, '8 YRS', 140 + min(wbar, 800) / 2, 1110, 72, '#ffffff', lw=8)
        if u2 >= 1:
            glow(ctx, 1000, 1110, 200, '#ffffff', 0.5 * max(0, 1 - (t - ta - 0.5) * 2))
            stamp(ctx, 'MORE THAN ASKED', 540, 1320, t - ta - 0.5, col='#e02424', size=86, rot=-0.06)


@shot(B_CARD, B_SHARE, z0=1.12, z1=1.0, pan=(0, 20))
def s_card(ctx, t, lt):
    # Test 2 arm A: pick-a-side card
    vgrad(ctx, 0, 0, W, H, RED, BLUE)
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.fill()
    text(ctx, 'PEPSI TURNED THEM IN', 540, 330, 64, '#ffffff', lw=10)
    k = pop(lt - 0.1, 0.25)
    if k > 0:
        ctx.save()
        ctx.translate(540, 820)
        ctx.scale(k, k)
        rrect(ctx, -470, -260, 940, 520, 40)
        paint(ctx, '#111111', lw=0)
        text(ctx, '8 YEARS:', 0, -180, 64, '#ffd23f')
        rrect(ctx, -420, -100, 380, 200, 30)
        paint(ctx, '#2f9e44', lw=6)
        text(ctx, 'FAIR', -230, 0, 96, '#ffffff', lw=8)
        text(ctx, 'or', 0, 0, 56, '#ffffff')
        rrect(ctx, 40, -100, 380, 200, 30)
        paint(ctx, '#e02424', lw=6)
        text(ctx, 'TOO', 230, -40, 72, '#ffffff', lw=8)
        text(ctx, 'MUCH?', 230, 45, 72, '#ffffff', lw=8)
        bob = math.sin(lt * 10) * 12
        ctx.move_to(-40, 170 + bob)
        ctx.line_to(40, 170 + bob)
        ctx.line_to(0, 235 + bob)
        ctx.close_path()
        paint(ctx, '#ffd23f', lw=0)
        ctx.restore()


def can(ctx, x, y, s, col, label, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -70, -220, 140, 220, 22)
    paint(ctx, col, lw=6)
    rrect(ctx, -60, -232, 120, 24, 10)
    paint(ctx, '#c9ced8', lw=5)
    text(ctx, label, 0, -110, 30, '#ffffff', lw=0)
    ctx.restore()


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    # spoken share line on a phone share sheet
    split_bg(ctx, t)
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    rrect(ctx, -200, -380, 400, 300, 24)
    paint(ctx, '#1d2433', lw=0)
    can(ctx, -70, -110, 0.8, RED, 'COKE', rot=-0.1)
    can(ctx, 70, -110, 0.8, BLUE, 'PEPSI', rot=0.1)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -200, 50, 400, 150, 26)
    paint(ctx, BLUE, lw=0)
    text(ctx, 'Friend who', 0, 100, 40, '#ffffff')
    text(ctx, 'always picks Pepsi', 0, 155, 34, '#ffffff')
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
    text(ctx, 'He sent Google & Facebook', 0, -60, 52, '#1d1d2b')
    text(ctx, 'fake bills...', 0, 20, 62, '#1d1d2b')
    text(ctx, '...they paid $100 MILLION', 0, 150, 54, '#b3262d')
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
    # small corner chip only: it must not compete with the hook
    ctx.save()
    rrect(ctx, 40, 120, 300, 64, 18)
    ctx.set_source_rgba(0, 0, 0, 0.55)
    ctx.fill()
    rrect(ctx, 58, 136, 44, 32, 5)
    paint(ctx, '#f2c94c', lw=3)
    text(ctx, 'CASE FILE #009', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6   # long cover so the IG/TikTok thumbnail offset can't land on the tease card


def draw_cover(ctx):
    split_bg(ctx, 0.3)
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 1100)
        ctx.line_to(540 + math.cos(a) * 1600, 1100 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1100 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.9, 0.4, 0.06)
        ctx.fill()
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #009', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $1.5 MILLION', 540, 540, 104, '#ffd23f', lw=16)
    text(ctx, 'COCA-COLA', 540, 670, 124, '#ffffff', lw=16)
    text(ctx, 'SECRETS SCAM', 540, 795, 100, '#ffffff', lw=16)
    secret_bottle(ctx, 800, 1430, 0.95, 0.3, glow_a=0.6)
    cookie_box(ctx, 800, 1560, 0.55, 0.3, open_amt=0.8)
    char(ctx, 300, 1600, 0.95, 0.5, pose='hips', mouth='smirk', brow='sly', look=(1, 0), bob=False, **JOYA)
    stamp(ctx, 'BUSTED', 560, 1010, 1.0, size=120, rot=-0.1)
    text(ctx, 'Pepsi turned her in.', 540, 1640, 64, '#ffffff', lw=10)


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


HITS = [W_at('million'), W_at('crime.'), W_at('caught'), W_at('"Dirk."') + 0.2, W_at("didn't"),
        W_at('FBI.', 1), REVEAL, W_at('arrested.'), W_at('eight'), W_at('prosecutors') + 0.5]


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

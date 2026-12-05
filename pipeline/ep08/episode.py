"""Case Files #008 - Wells Fargo fake accounts. Renders video (no audio)."""
import json, math, random, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cairo
from toon import *

FPS = 30
_wf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')
if not os.path.exists(_wf):
    _wf = _wf.replace('words.json', 'words_est.json')
WORDS = json.load(open(_wf))
VO_END = WORDS[-1][2]
TEASE_A = VO_END + 0.1
D = max(45.7, TEASE_A + 1.25 + 0.6)   # >= the 45.67s reusable music track; 1.25s tease + 0.6s cover

KEY = {'two', 'million', 'fake', 'accounts.', 'Wells', 'Fargo.', 'Fargo', 'brutal', 'quotas,', 'faked', 'Forged',
       'signatures.', 'Secret', 'debit', 'cards.', 'money', 'existed.', 'fees', 'never', 'opened.', 'crazy',
       'twenty', 'sixteen,', 'fired', 'five', 'thousand', 'three', 'hundred', 'workers.', 'billion', 'dollars.',
       'CEO?', 'seventeen', 'half', 'million...', 'banned', 'life.', 'cheap.'}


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




# ---------------------------------------------------------------- price tag
def price_tag(ctx, x, y, s, t, label='$35,000,000', sold=0.0):
    sw = math.sin(t * 2.6) * 0.1
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.move_to(0, 0)
    ctx.line_to(0, 90 * s)
    paint(ctx, None, stroke='#ffffff', lw=6)
    ctx.translate(0, 90 * s)
    ctx.scale(s, s)
    ctx.move_to(-300, 60)
    ctx.line_to(-210, 0)
    ctx.line_to(300, 0)
    ctx.line_to(300, 200)
    ctx.line_to(-210, 200)
    ctx.line_to(-300, 140)
    ctx.close_path()
    paint(ctx, '#fff3bf', lw=9)
    ctx.arc(-230, 100, 20, 0, 2 * math.pi)
    paint(ctx, '#7b2ff7', lw=5)
    text(ctx, label, 45, 100, 74, '#1f7a2e')
    if sold > 0:
        stamp(ctx, 'SOLD', 200, -10, sold, col='#e02424', size=72, rot=0.18)
    ctx.restore()




# ---------------------------------------------------------------- ep08 props (Wells Fargo)
def bank(ctx, x, y, s, t, label='WELLS FARGO'):
    """generic columned bank building (no logo, name as plain text), base at y"""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -380, -60, 760, 60, 6)
    paint(ctx, '#c9ced8', lw=7)
    rrect(ctx, -340, -480, 680, 420, 4)
    paint(ctx, '#e6e9ef', lw=7)
    for i in range(5):
        rrect(ctx, -300 + i * 140, -460, 60, 400, 10)
        paint(ctx, '#f7f8fb', lw=5)
    ctx.move_to(-400, -480)
    ctx.line_to(0, -680)
    ctx.line_to(400, -480)
    ctx.close_path()
    paint(ctx, '#d5d9e2', lw=8)
    rrect(ctx, -300, -560, 600, 70, 8)
    paint(ctx, '#2b3245', lw=5)
    text(ctx, label, 0, -525, 50, '#ffffff')
    rrect(ctx, -70, -220, 140, 160, 8)
    paint(ctx, '#3a2a1a', lw=6)
    ctx.restore()


def card(ctx, x, y, s, rot=0.0, col='#3d6bd6', label='DEBIT'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -110, -70, 220, 140, 16)
    paint(ctx, col, lw=6)
    rrect(ctx, -80, -30, 46, 34, 6)
    paint(ctx, '#f2c94c', lw=3)
    text(ctx, label, 30, 40, 26, '#ffffff')
    text(ctx, '**** ****', 20, -10, 22, '#ffffff')
    ctx.restore()


def form(ctx, x, y, s, t, sig=0.0, rot=0.0):
    """account application; sig 0..1 = forged signature drawn"""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -300, -400, 600, 800, 16)
    paint(ctx, '#fffdf4', lw=8)
    text(ctx, 'NEW ACCOUNT', 0, -330, 52, '#1d1d2b')
    for i in range(5):
        rrect(ctx, -240, -230 + i * 80, 300 - (i % 2) * 80, 18, 9)
        ctx.set_source_rgba(0.1, 0.1, 0.15, 0.25)
        ctx.fill()
    ctx.move_to(-240, 260)
    ctx.line_to(240, 260)
    paint(ctx, None, stroke='#1d1d2b', lw=4)
    text(ctx, 'CUSTOMER SIGNATURE', 0, 300, 26, '#555555')
    if sig > 0:
        n = int(60 * min(1, sig))
        ctx.move_to(-220, 230)
        for i in range(1, n):
            u = i / 60
            ctx.line_to(-220 + 440 * u, 230 - 40 * math.sin(u * 18) * (1 - u * 0.5) + 10 * math.cos(u * 41))
        ctx.set_source_rgba(*hx('#1f3fbf'))
        ctx.set_line_width(7)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.restore()


def pen(ctx, x, y, s, rot=-0.6):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -18, -260, 36, 240, 14)
    paint(ctx, '#1d1d2b', lw=5)
    ctx.move_to(-18, -20)
    ctx.line_to(0, 30)
    ctx.line_to(18, -20)
    ctx.close_path()
    paint(ctx, '#d9b56b', lw=4)
    ctx.restore()


def acct_box(ctx, x, y, label, sub, col, k=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -200, -150, 400, 300, 26)
    paint(ctx, col, lw=8)
    text(ctx, label, 0, -60, 48, '#ffffff', lw=8)
    text(ctx, sub, 0, 40, 34, '#ffffff')
    ctx.restore()


def letter(ctx, x, y, s, t, label='FEE', amt='$15'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -260, -180, 520, 360, 14)
    paint(ctx, '#fffdf4', lw=7)
    text(ctx, 'ACCOUNT NOTICE', 0, -120, 40, '#1d1d2b')
    text(ctx, label, -100, 10, 64, '#e02424')
    text(ctx, amt, 120, 10, 64, '#e02424')
    ctx.restore()


GRANDMA = dict(skin='light', hair='side', hair_col='#d9d9d9', shirt='#7b5ea7', pants='#4a3b5c', seed=4)
TELLER = dict(skin='brown', hair='short', hair_col='#1a1a1a', shirt='#e9eef5', pants='#2a2f45', detail='tie',
              tie_col='#c0392b', seed=9)
BOSS = dict(skin='light', hair='short', hair_col='#5a4632', shirt='#2b2b3a', pants='#1d1d2b', detail='tie',
            tie_col='#f2c94c', seed=13)
CEO = dict(skin='pale', hair='side', hair_col='#cfcfcf', shirt='#1d1d2b', pants='#141414', detail='tie',
           tie_col='#b3262d', seed=17)


# ---------------------------------------------------------------- sets
def set_dark(ctx, c1='#140d1c', c2='#3a0d1c'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


def set_street(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#7fb3e0', '#d7ecfb')
    r = random.Random(5)
    x = 0
    while x < W:
        w = r.uniform(70, 140)
        h = r.uniform(300, 700)
        ctx.rectangle(x, 1300 - h, w, h)
        ctx.set_source_rgba(0.45, 0.55, 0.7, 0.35)
        ctx.fill()
        x += w + 8
    ctx.rectangle(0, 1300, W, 620)
    ctx.set_source_rgba(*hx('#9aa1ad'))
    ctx.fill()


def set_office(ctx, t, wall='#cfd8e6', wall2='#a9b6cc'):
    vgrad(ctx, 0, 0, W, H, wall, wall2)
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(*hx('#7b6a5a'))
    ctx.fill()
    ctx.rectangle(0, 1440, W, 16)
    ctx.set_source_rgba(*hx('#5b4c40'))
    ctx.fill()


# ---------------------------------------------------------------- shots
B_WELLS = W_at('Wells')
B_WORK = W_at('Workers') - 0.1
B_FORGED = W_at('Forged') - 0.1
B_MOVED = W_at('They') - 0.1
B_FEES = W_at('People') - 0.1
B_WAIT = W_at('But') - 0.1
B_FIRED = W_at('When') - 0.1
B_FINE = W_at('Then') - 0.1
B_CEO = W_at('And', 1) - 0.1
B_CHEAP = W_at('Honestly?') - 0.1


@shot(0.0, B_WELLS - 0.05, z0=1.06, z1=1.0, pan=(0, -12), punch=False)
def s_hook(ctx, t, lt):
    # frame 1: a bank spewing cards/accounts, counter already racing
    set_street(ctx, t)
    glow(ctx, 540, 1000, 600, '#fff3c4', 0.4)
    r = random.Random(11)
    for i in range(22):
        ph = (t * 0.9 + r.random()) % 1
        ang = r.uniform(-2.6, -0.5)
        dist = 150 + ph * 900
        cx = 540 + math.cos(ang) * dist
        cy = 1050 + math.sin(ang) * dist * 0.9
        card(ctx, cx, cy, 0.55 + 0.3 * ph, rot=r.uniform(-1, 1) + t * 2,
             col=r.choice(['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c']),
             label=r.choice(['DEBIT', 'CREDIT', 'SAVINGS']))
    bank(ctx, 540, 1420, 0.95, t, label='THE BANK')
    v = int(2_000_000 * ease(min(1, (t + 0.4) / 2.0)))
    rrect(ctx, 90, 250, 900, 240, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, f'{v:,}', 540, 320, 104, '#ff5c5c', lw=10)
    text(ctx, 'FAKE ACCOUNTS', 540, 425, 64, '#ffffff')


@shot(B_WELLS - 0.05, B_WORK, z0=1.25, z1=1.0, pan=(0, 15))
def s_wells(ctx, t, lt):
    # second jolt: the name lands on the bank with a hit, money flying
    set_street(ctx, t)
    money_rain(ctx, t, 26, 3, t0=B_WELLS - 0.3, speed=900)
    bank(ctx, 540, 1420, 1.05, t, label='WELLS FARGO')
    stamp(ctx, 'WELLS FARGO', 540, 470, lt, col='#e02424', size=120, rot=-0.06)
    if lt > 0.5:
        map_card(ctx, '$3 BILLION FINE', 540, 680, 64, '#111111', '#7CFC8A', pop(lt - 0.5))


@shot(B_WORK, B_FORGED, z0=1.0, z1=1.12, pan=(-15, 0))
def s_quota(ctx, t, lt):
    set_office(ctx, t, '#e8eef6', '#c3cfdf')
    # quota board
    rrect(ctx, 120, 260, 840, 520, 22)
    paint(ctx, '#1d2433', lw=8)
    text(ctx, 'SALES QUOTA', 540, 330, 60, '#ffd23f')
    for i in range(6):
        h = 80 + i * 55
        hit = i < 2
        rrect(ctx, 180 + i * 125, 740 - h * ease(lt / 0.8), 90, h * ease(lt / 0.8), 8)
        paint(ctx, '#2f9e44' if hit else '#e02424', lw=4)
    ctx.move_to(160, 420)
    ctx.line_to(920, 420)
    ctx.set_dash([20, 14])
    paint(ctx, None, stroke='#ffd23f', lw=6)
    ctx.set_dash([])
    text(ctx, 'GOAL', 880, 395, 30, '#ffd23f')
    char(ctx, 300, 1760, 1.0, t, pose='point', mouth='frown', brow='angry', look=(1, 0), **BOSS)
    char(ctx, 790, 1760, 1.0, t, pose='shrug', mouth='o', brow='sad', look=(-1, 0), **TELLER)
    text(ctx, 'MANAGER', 300, 1030, 40, '#1d1d2b', lw=0)
    text(ctx, 'BANK WORKER', 790, 1030, 40, '#1d1d2b', lw=0)
    if t > W_at('faked'):
        stamp(ctx, 'SO THEY FAKED IT', 540, 900, t - W_at('faked'), col='#e02424', size=86, rot=-0.06)


@shot(B_FORGED, B_MOVED, z0=1.18, z1=1.0, pan=(0, -15))
def s_forged(ctx, t, lt):
    set_dark(ctx, '#2a2f45', '#141826')
    glow(ctx, 540, 900, 600, '#fff3c4', 0.25)
    st = W_at('Secret')
    sig = min(1, lt / 0.9)
    form(ctx, 540 if t < st else 360, 900, 1.0 if t < st else 0.7, t, sig=sig, rot=-0.04)
    if t < st:
        u = sig
        pen(ctx, 320 + 440 * u, 1130 - 40 * math.sin(u * 18), 1.0)
        if lt > 0.6:
            stamp(ctx, 'FORGED', 540, 420, lt - 0.6, col='#e02424', size=120, rot=-0.1)
    else:
        lt2 = t - st
        for i in range(4):
            k = pop(lt2 - i * 0.12, 0.25)
            if k > 0:
                card(ctx, 730, 700 + i * 170, 1.1 * k, rot=-0.15 + i * 0.1,
                     col=['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c'][i])
        map_card(ctx, 'SECRET PINs SET', 540, 380, 60, '#111111', '#ffd23f', pop(lt2))


@shot(B_MOVED, B_FEES, z0=1.0, z1=1.1, pan=(15, 0))
def s_moved(ctx, t, lt):
    set_office(ctx, t, '#f3e6d0', '#d8c4a4')
    acct_box(ctx, 270, 650, 'YOUR', 'CHECKING', '#3d6bd6', pop(lt, 0.25))
    acct_box(ctx, 810, 650, '???', 'SECRET ACCOUNT', '#c2255c', pop(lt - 0.3, 0.25))
    # coins flowing left -> right
    for i in range(8):
        ph = (lt * 0.9 + i / 8) % 1
        x = 470 + ph * 140
        y = 650 - math.sin(ph * math.pi) * 160
        ctx.arc(x, y, 26, 0, 2 * math.pi)
        paint(ctx, '#f2c94c', lw=5)
        text(ctx, '$', x, y, 30, '#8a6d1a')
    char(ctx, 540, 1760, 1.05, t, pose='down', mouth='smile', brow='neutral', look=(0, 0), **GRANDMA)
    text(ctx, 'THE CUSTOMER (HAS NO IDEA)', 540, 1050, 42, '#1d1d2b', lw=0)


@shot(B_FEES, B_WAIT, z0=1.12, z1=1.0)
def s_fees(ctx, t, lt):
    set_office(ctx, t, '#e8eef6', '#c3cfdf')
    char(ctx, 540, 1760, 1.05, t, pose='up', mouth='o', brow='angry', look=(0, 0), **GRANDMA)
    for i in range(3):
        k = pop(lt - 0.15 - i * 0.25, 0.25)
        if k > 0:
            ctx.save()
            ctx.translate([270, 810, 540][i], [560, 560, 880][i])
            ctx.rotate([-0.12, 0.1, -0.04][i])
            ctx.scale(k, k)
            letter(ctx, 0, 0, 0.85, t, 'FEE', '$$$')
            ctx.restore()
    if t > W_at('never'):
        stamp(ctx, 'NEVER OPENED', 540, 300, t - W_at('never'), col='#e02424', size=96, rot=-0.06)


@shot(B_WAIT, B_FIRED, z0=1.2, z1=1.0)
def s_wait(ctx, t, lt):
    set_dark(ctx)
    glow(ctx, 540, 900, 600, '#ff3b3b', 0.3 + 0.1 * math.sin(lt * 9))
    k = pop(lt, 0.2)
    ctx.save()
    ctx.translate(540, 860)
    ctx.scale(k, k)
    rrect(ctx, -400, -150, 800, 300, 30)
    paint(ctx, '#111111', lw=8)
    text(ctx, 'WAIT...', 0, -40, 130, '#ffd23f')
    text(ctx, 'IT GETS CRAZIER', 0, 70, 62, '#ffffff')
    ctx.restore()


@shot(B_FIRED, B_FINE, z0=1.0, z1=1.14, pan=(0, 20))
def s_fired(ctx, t, lt):
    set_dark(ctx, '#1d2433', '#0d1120')
    map_card(ctx, '2016', 540, 300, 80, '#ffd23f', '#111111', pop(lt))
    st = W_at('fired')
    n = 0 if t < st else min(120, int((t - st) / 0.012))
    for i in range(n):
        cx = 120 + (i % 12) * 76
        cy = 560 + (i // 12) * 80
        ctx.arc(cx, cy - 18, 14, 0, 2 * math.pi)
        paint(ctx, '#e9eef5', lw=3)
        rrect(ctx, cx - 16, cy - 2, 32, 34, 10)
        paint(ctx, '#e9eef5', lw=3)
    if t > st + 0.2:
        stamp(ctx, '5,300 FIRED', 540, 1060, t - st - 0.2, col='#e02424', size=120, rot=-0.06)


@shot(B_FINE, B_CEO, z0=1.0, z1=1.12)
def s_fine(ctx, t, lt):
    set_dark(ctx, '#0b3d2e', '#06201a')
    st = W_at('three', 2) - 0.02
    money_rain(ctx, t, 26, 17, t0=st, speed=560)
    # gavel
    ctx.save()
    ctx.translate(540, 1150)
    ctx.rotate(-0.5 + 0.5 * abs(math.sin(lt * 4)))
    rrect(ctx, -20, -40, 40, 300, 14)
    paint(ctx, '#8b5a2b', lw=6)
    rrect(ctx, -110, -100, 220, 100, 28)
    paint(ctx, '#a0522d', lw=7)
    ctx.restore()
    text(ctx, 'U.S. GOVERNMENT, 2020', 540, 380, 56, '#ffffff', lw=10)
    if t > st:
        v = int(3_000_000_000 * ease((t - st) / 1.0))
        k = pop(t - st, 0.3)
        ctx.save()
        ctx.translate(540, 700)
        ctx.scale(k, k)
        rrect(ctx, -500, -150, 1000, 300, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, -20, 104, '#7CFC8A', lw=12)
        text(ctx, 'FINE', 0, 95, 54, '#ffffff', lw=8)
        ctx.restore()


GUESS_B = W_at('seventeen') - 0.02


@shot(B_CEO, B_CHEAP, z0=1.0, z1=1.1, pan=(-15, 0))
def s_ceo(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2b2140', '#5a3a5e')
    # top-floor office window
    rrect(ctx, 140, 220, 800, 760, 16)
    paint(ctx, '#9cc3e6', lw=10)
    for i in range(6):
        ctx.rectangle(180 + i * 130, 980 - (200 + (i * 97) % 400), 90, 200 + (i * 97) % 400)
        ctx.set_source_rgba(0.3, 0.4, 0.55, 0.5)
        ctx.fill()
    banned = t > W_at('banned')
    char(ctx, 540, 1760, 1.15, t, pose='cross' if not banned else 'shrug',
         mouth='smirk' if t < GUESS_B else 'o', brow='sly' if t < GUESS_B else 'up', **CEO)
    text(ctx, 'THE CEO: JOHN STUMPF', 540, 1080, 44, '#ffffff', lw=8)
    if t < GUESS_B:
        if lt > 0.25:
            k = pop(lt - 0.25, 0.15)
            ctx.save()
            ctx.translate(540, 520)
            ctx.scale(k, k)
            rrect(ctx, -440, -90, 880, 180, 30)
            paint(ctx, '#ffd23f', lw=8)
            text(ctx, 'GUESS HIS FINE?', 0, 0, 80, '#111111')
            ctx.restore()
    else:
        v = int(17_500_000 * ease((t - GUESS_B) / 1.0))
        k = pop(t - GUESS_B, 0.3)
        ctx.save()
        ctx.translate(540, 520)
        ctx.scale(k, k)
        rrect(ctx, -460, -110, 920, 220, 30)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, 0, 110, '#7CFC8A', lw=12)
        ctx.restore()
    if banned:
        stamp(ctx, 'BANNED FOR LIFE', 540, 800, t - W_at('banned'), col='#e02424', size=96, rot=-0.07)


@shot(B_CHEAP, TEASE_A, z0=1.15, z1=1.0, pan=(0, 20))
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
    price_tag(ctx, 540, 380, 1.0, t, label='$17.5M')
    text(ctx, 'vs 5,300 jobs', 540, 900, 70, '#ffffff', lw=10)
    if t > W_at('cheap.'):
        stamp(ctx, 'STILL CHEAP?', 540, 1120, t - W_at('cheap.'), col='#e02424', size=120, rot=-0.1)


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
    text(ctx, 'She tried to sell', 0, -60, 66, '#1d1d2b')
    text(ctx, "Coca-Cola's secrets...", 0, 30, 62, '#1d1d2b')
    text(ctx, '...to Pepsi', 0, 160, 72, '#b3262d')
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
    text(ctx, 'CASE FILE #008', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6   # long cover so the IG/TikTok thumbnail offset can't land on the tease card


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#0f1a33', '#3a0d1c')
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 980)
        ctx.line_to(540 + math.cos(a) * 1600, 980 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 980 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.8, 0.3, 0.06)
        ctx.fill()
    glow(ctx, 540, 1000, 650, '#ffcf5c', 0.3)
    rrect(ctx, 190, 300, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 330, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 320, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #008', 590, 360, 60, '#ffffff')
    text(ctx, 'THE $3 BILLION', 540, 560, 110, '#ffd23f', lw=16)
    text(ctx, 'WELLS FARGO', 540, 690, 120, '#ffffff', lw=16)
    text(ctx, 'FAKE ACCOUNT SCAM', 540, 815, 88, '#ffffff', lw=16)
    bank(ctx, 600, 1420, 0.6, 0.3, label='WELLS FARGO')
    for i, col in enumerate(('#3d6bd6', '#2f9e44', '#c2255c')):
        card(ctx, 760 + i * 40, 1150 - i * 70, 0.8, rot=-0.3 + i * 0.25, col=col)
    char(ctx, 280, 1600, 0.95, 0.5, pose='cross', mouth='smirk', brow='sly', look=(1, 0), bob=False, **CEO)
    stamp(ctx, 'FAKE', 790, 1000, 1.0, size=120, rot=0.12)
    text(ctx, 'The CEO was banned for life.', 540, 1630, 56, '#ffffff', lw=10)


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


HITS = [W_at('Wells'), W_at('faked'), W_at('Forged'), W_at('never'), W_at('fired'), W_at('three', 2),
        GUESS_B, W_at('banned'), W_at('cheap.')]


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

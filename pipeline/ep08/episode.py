"""Case Files #008 - Wells Fargo fake accounts. Renders video (no audio)."""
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

KEY = {'Wells', 'Fargo', 'two', 'million', 'fake', 'accounts.', 'three', 'billion', 'dollar', 'penalty.',
       "can't", 'asking', 'bosses', 'eight', 'products.', 'Eight', 'great.', 'faked', 'Forged', 'signatures.',
       'Secret', 'debit', 'cards.', 'money', 'existed,', 'fees.', 'crazy', 'five', 'thousand', 'fired.', 'CEO?',
       'seventeen', 'half', 'million...', 'banned', 'life.', 'cheap.', 'friend', 'trusts', 'bank.'}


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


# ---------------------------------------------------------------- new props for the real-timing build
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


# ---------------------------------------------------------------- shots (real timings, 2026-12-05)
B_PEN = W_at('It') - 0.25
B_RULE = W_at('A') - 0.15
B_BOSS = W_at('But', 1) - 0.08
B_SLOGAN = W_at('Their') - 0.1
B_FAKED = W_at('So') - 0.06
B_FORGED = W_at('Forged') - 0.06
B_MOVED = W_at('They') - 0.06
B_FEES = W_at('then') - 0.1
B_WAIT = W_at('But', 2) - 0.06
B_FIRED = W_at('Over') - 0.06
B_CEO = W_at('And', 1) - 0.05
B_CHEAP = W_at('Honestly?') - 0.08
B_SHARE = W_at('Send') - 0.06
B_PULL = 1.35


@shot(0.0, B_PULL, z0=1.12, z1=1.0, pan=(0, -10), punch=False)
def s_hook(ctx, t, lt):
    # signature opener: a customer's phone exploding with "new account opened" notifications
    set_dark(ctx, '#1b2340', '#3a0d1c')
    r = random.Random(3)
    for i in range(30):
        ph = (t * 0.8 + r.random()) % 1
        card(ctx, r.uniform(0, W), -100 + ph * 2100, 0.5, rot=r.uniform(-1, 1) + t * 3,
             col=r.choice(['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c']))
    glow(ctx, 540, 1050, 520, '#9fd0ff', 0.35)
    shake = math.sin(t * 70) * 6
    phone(ctx, 540 + shake, 1080, 0.98, rot=-0.05)
    ctx.save()
    ctx.translate(540 + shake, 1080)
    ctx.rotate(-0.05)
    n = 2 + int(t / 0.09)
    for i in range(min(n, 9)):
        k = 1.0 if i == 0 else pop(t + 0.09 - i * 0.09, 0.12)
        notif(ctx, 0, -340 + i * 95, 0.98 * k, 'NEW ACCOUNT OPENED', 'You did not ask for this',
              ['#2f9e44', '#3d6bd6', '#c2255c'][i % 3])
    ctx.restore()
    # hook text + exact numbers from frame 1
    rrect(ctx, 70, 230, 940, 300, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'WELLS FARGO', 540, 300, 74, '#ffd23f', lw=10)
    v = int(2_000_000 * ease(min(1, (t + 0.5) / 2.4)))
    text(ctx, f'{v:,} FAKE ACCOUNTS', 540, 400, 66, '#ff5c5c', lw=10)
    text(ctx, '$3,000,000,000 PENALTY', 540, 480, 44, '#7CFC8A', lw=8)


@shot(B_PULL, B_PEN, z0=1.3, z1=1.0, pan=(0, 15))
def s_pull(ctx, t, lt):
    # whip pull-back: the bank itself is spewing cards
    set_street(ctx, t)
    glow(ctx, 540, 1000, 600, '#fff3c4', 0.4)
    r = random.Random(11)
    for i in range(26):
        ph = (t * 0.9 + r.random()) % 1
        ang = r.uniform(-2.6, -0.5)
        dist = 150 + ph * 950
        card(ctx, 540 + math.cos(ang) * dist, 1050 + math.sin(ang) * dist * 0.9, 0.55 + 0.35 * ph,
             rot=r.uniform(-1, 1) + t * 2, col=r.choice(['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c']),
             label=r.choice(['DEBIT', 'CREDIT', 'SAVINGS']))
    bank(ctx, 540, 1420, 1.0, t, label='WELLS FARGO')
    v = int(2_000_000 * ease(min(1, (t + 0.5) / 2.4)))
    rrect(ctx, 90, 250, 900, 230, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, f'{v:,}', 540, 320, 110, '#ff5c5c', lw=10)
    text(ctx, 'FAKE ACCOUNTS', 540, 425, 64, '#ffffff')
    if t > W_at('fake'):
        stamp(ctx, 'FAKE', 820, 620, t - W_at('fake'), col='#e02424', size=110, rot=0.15)


@shot(B_PEN, B_RULE, z0=1.28, z1=1.0, pan=(0, -18))
def s_penalty(ctx, t, lt):
    # second jolt: the biggest moment of the opening. gavel slams on "three", money explodes, counter races
    set_dark(ctx, '#0b3d2e', '#06201a')
    st = W_at('three') - 0.05
    for i in range(12):
        a = i / 12 * 2 * math.pi + lt * 0.5
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.2) * 1600, 900 + math.sin(a + 0.2) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(0.5, 1, 0.6, 0.06)
        ctx.fill()
    bank(ctx, 540, 1700, 0.75, t, label='WELLS FARGO')
    if t > st:
        money_rain(ctx, t, 40, 17, t0=st, speed=900)
    # gavel swings down and slams on "three"
    if t < st:
        ang = -1.2 + 0.5 * ease(lt / max(0.01, st - B_PEN))
    else:
        ang = 0.15 * math.exp(-(t - st) * 8) * math.cos((t - st) * 30)
    gavel(ctx, 760, 1150, 1.05, ang)
    if t > st:
        glow(ctx, 640, 1250, 400, '#ffffff', 0.6 * max(0, 1 - (t - st) * 3))
        v = int(3_000_000_000 * ease(min(1, (t - st) / 1.0)))
        k = pop(t - st, 0.25)
        ctx.save()
        ctx.translate(540, 560)
        ctx.scale(k, k)
        rrect(ctx, -510, -170, 1020, 340, 40)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, -35, 108, '#7CFC8A', lw=12)
        text(ctx, 'PENALTY', 0, 95, 62, '#ffffff', lw=8)
        ctx.restore()
    else:
        text(ctx, 'IT ENDED IN...', 540, 560, 90, '#ffffff', lw=12)


@shot(B_RULE, B_BOSS, z0=1.0, z1=1.12, pan=(-12, 0))
def s_rule(ctx, t, lt):
    # the basic rule, one line: a bank must ask you first
    set_office(ctx, t, '#e8eef6', '#c3cfdf')
    form(ctx, 380, 820, 0.85, t, sig=0.0, rot=-0.05)
    # empty consent checkbox
    ctx.save()
    ctx.translate(380, 1225)
    rrect(ctx, -170, -40, 80, 80, 12)
    paint(ctx, '#ffffff', lw=6)
    text(ctx, 'I AGREE', 40, 0, 40, '#1d1d2b')
    ctx.restore()
    char(ctx, 800, 1780, 0.95, t, pose='point', mouth='o', brow='up', look=(-1, 0), **GRANDMA)
    k = pop(lt - 0.3, 0.25)
    if k > 0:
        ctx.save()
        ctx.translate(540, 330)
        ctx.scale(k, k)
        rrect(ctx, -460, -95, 920, 190, 30)
        paint(ctx, '#111111', lw=0)
        text(ctx, 'THE RULE:', 0, -40, 50, '#ffd23f')
        text(ctx, 'THEY MUST ASK YOU', 0, 35, 70, '#ffffff', lw=8)
        ctx.restore()
    if t > W_at('asking'):
        stamp(ctx, 'NO ASK = ILLEGAL', 560, 1350, t - W_at('asking'), col='#e02424', size=76, rot=-0.06)


@shot(B_BOSS, B_SLOGAN, z0=1.0, z1=1.12, pan=(15, 0))
def s_quota(ctx, t, lt):
    set_office(ctx, t, '#e8eef6', '#c3cfdf')
    rrect(ctx, 110, 240, 860, 560, 22)
    paint(ctx, '#1d2433', lw=8)
    text(ctx, 'GOAL: 8 PER CUSTOMER', 540, 310, 58, '#ffd23f')
    st = W_at('eight')
    for i in range(8):
        k = pop(t - st + 0.3 - i * 0.07, 0.2) if t > st - 0.3 else 0
        x = 200 + (i % 4) * 225
        y = 470 + (i // 4) * 200
        rrect(ctx, x - 90, y - 70, 180, 140, 18)
        paint(ctx, '#2a3247', lw=4)
        if k > 0:
            card(ctx, x, y, 0.7 * k, rot=0.0, col=['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c'][i % 4],
                 label=['CHECKING', 'SAVINGS', 'CREDIT', 'DEBIT'][i % 4])
    char(ctx, 300, 1760, 1.0, t, pose='point', mouth='frown', brow='angry', look=(1, 0), talk=True, **BOSS)
    char(ctx, 790, 1760, 1.0, t, pose='shrug', mouth='o', brow='sad', look=(-1, 0), **TELLER)
    text(ctx, 'THE BOSS', 300, 1030, 40, '#1d1d2b', lw=0)
    text(ctx, 'BANK WORKER', 790, 1030, 40, '#1d1d2b', lw=0)


@shot(B_SLOGAN, B_FAKED, z0=1.22, z1=1.0, pan=(0, 25))
def s_slogan(ctx, t, lt):
    # SCREENSHOT MOMENT: giant neon "EIGHT IS GREAT" over a mountain of cards, a tiny worker at the bottom
    set_dark(ctx, '#0c0a1e', '#2a0b2e')
    r = random.Random(21)
    for i in range(170):
        x = r.gauss(540, 300)
        y = 1900 - abs(r.gauss(0, 1)) * 520 - (1 - abs(x - 540) / 900) * 380
        card(ctx, x, y, 0.62, rot=r.uniform(-1.4, 1.4),
             col=r.choice(['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c', '#7b2ff7']))
    st = W_at('Eight')
    flick = 0.2 if t < st - 0.05 else (1.0 if (t - st) > 0.25 or int((t - st) * 30) % 2 == 0 else 0.3)
    neon(ctx, 'EIGHT', 540, 520, 200, '#ff4fa3', flick)
    neon(ctx, 'IS GREAT', 540, 760, 150, '#4fd1ff', flick)
    char(ctx, 540, 1420, 0.45, t, pose='up', mouth='o', brow='up', look=(0, -1), **TELLER)
    text(ctx, 'THEIR REAL SLOGAN', 540, 300, 46, '#ffd23f', lw=8)


@shot(B_FAKED, B_FORGED, z0=1.0, z1=1.15, pan=(-10, 0))
def s_faked(ctx, t, lt):
    # low angle on a sweating worker at a screen filling with accounts nobody asked for
    vgrad(ctx, 0, 0, W, H, '#1a2236', '#0c1020')
    glow(ctx, 540, 640, 520, '#7fb3ff', 0.35)
    rrect(ctx, 120, 260, 840, 620, 24)
    paint(ctx, '#0f1626', lw=10)
    rrect(ctx, 150, 290, 780, 560, 14)
    paint(ctx, '#e8f0ff', lw=0)
    n = int(lt / 0.12) + 1
    for i in range(min(n, 9)):
        y = 320 + i * 58
        rrect(ctx, 175, y, 730, 46, 8)
        paint(ctx, '#ffffff', lw=2)
        text(ctx, f'ACCOUNT #{48213 + i * 7}', 400, y + 23, 28, '#1d1d2b')
        text(ctx, 'OPENED', 800, y + 23, 28, '#2f9e44')
    char(ctx, 540, 1720, 1.0, t, pose='up', mouth='frown', brow='sad', look=(0, -1), **TELLER)
    for i in range(3):
        ph = (lt * 1.5 + i / 3) % 1
        ctx.arc(420 + i * 120, 1080 + ph * 120, 12, 0, 2 * math.pi)
        paint(ctx, '#7fd0ff', lw=3)
    if t > W_at('faked'):
        stamp(ctx, 'SO THEY FAKED IT', 540, 1000, t - W_at('faked'), col='#e02424', size=86, rot=-0.06)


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
        if lt > 0.5:
            stamp(ctx, 'FORGED', 540, 420, lt - 0.5, col='#e02424', size=120, rot=-0.1)
    else:
        lt2 = t - st
        for i in range(4):
            k = pop(lt2 - i * 0.12, 0.25)
            if k > 0:
                card(ctx, 730, 700 + i * 170, 1.1 * k, rot=-0.15 + i * 0.1,
                     col=['#3d6bd6', '#2f9e44', '#c2255c', '#e8590c'][i])
        map_card(ctx, 'SECRET DEBIT CARDS', 540, 380, 60, '#111111', '#ffd23f', pop(lt2))


@shot(B_MOVED, B_FEES, z0=1.0, z1=1.1, pan=(15, 0))
def s_moved(ctx, t, lt):
    set_office(ctx, t, '#f3e6d0', '#d8c4a4')
    acct_box(ctx, 270, 650, 'YOUR', 'CHECKING', '#3d6bd6', pop(lt, 0.25))
    acct_box(ctx, 810, 650, '???', 'SECRET ACCOUNT', '#c2255c', pop(lt - 0.3, 0.25))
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
        k = pop(lt - 0.1 - i * 0.2, 0.2)
        if k > 0:
            ctx.save()
            ctx.translate([270, 810, 540][i], [560, 560, 880][i])
            ctx.rotate([-0.12, 0.1, -0.04][i])
            ctx.scale(k, k)
            letter(ctx, 0, 0, 0.85, t, 'FEE', ['$15', '$35', '$12'][i])
            ctx.restore()
    if t > W_at('fees.'):
        stamp(ctx, 'FEES?!', 540, 300, t - W_at('fees.'), col='#e02424', size=120, rot=-0.06)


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


@shot(B_FIRED, B_CEO, z0=1.0, z1=1.14, pan=(0, 20))
def s_fired(ctx, t, lt):
    set_dark(ctx, '#1d2433', '#0d1120')
    map_card(ctx, 'WORKERS FIRED', 540, 300, 80, '#ffd23f', '#111111', pop(lt))
    st = W_at('Over')
    n = min(120, int((t - st) / 0.016)) if t > st else 0
    for i in range(n):
        cx = 120 + (i % 12) * 76
        cy = 560 + (i // 12) * 80
        ctx.arc(cx, cy - 18, 14, 0, 2 * math.pi)
        paint(ctx, '#e9eef5', lw=3)
        rrect(ctx, cx - 16, cy - 2, 32, 34, 10)
        paint(ctx, '#e9eef5', lw=3)
    if t > W_at('fired.'):
        stamp(ctx, '5,300 FIRED', 540, 1060, t - W_at('fired.'), col='#e02424', size=120, rot=-0.06)


GUESS_B = W_at('seventeen') - 0.02
BAN_T = W_at('banned')


@shot(B_CEO, B_CHEAP, z0=1.18, z1=1.0, pan=(0, -25))
def s_ceo(ctx, t, lt):
    # main character: the untouchable boss in the top-floor glass office, low angle, cold rim light
    vgrad(ctx, 0, 0, W, H, '#0d1a33', '#2b2140')
    rrect(ctx, 100, 180, 880, 860, 16)
    paint(ctx, '#20365c', lw=10)
    for i in range(7):
        h = 200 + (i * 131) % 460
        ctx.rectangle(130 + i * 120, 1040 - h, 90, h)
        ctx.set_source_rgba(0.45, 0.6, 0.85, 0.45)
        ctx.fill()
    glow(ctx, 540, 1250, 520, '#8fd3ff', 0.35)
    banned = t > BAN_T
    char(ctx, 540, 1610, 1.2, t, pose='cross' if not banned else 'shrug',
         mouth='smirk' if t < GUESS_B else 'o', brow='neutral' if t < GUESS_B else 'up', **CEO)
    rrect(ctx, 250, 835, 580, 70, 18)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'CEO JOHN STUMPF', 540, 870, 44, '#ffffff', lw=0)
    if t < GUESS_B:
        if lt > 0.3:
            k = pop(lt - 0.3, 0.15)
            ctx.save()
            ctx.translate(540, 520)
            ctx.scale(k, k)
            rrect(ctx, -440, -90, 880, 180, 30)
            paint(ctx, '#ffd23f', lw=8)
            text(ctx, 'GUESS HIS FINE?', 0, 0, 80, '#111111')
            ctx.restore()
    elif not banned:
        v = int(17_500_000 * ease((t - GUESS_B) / 0.9))
        k = pop(t - GUESS_B, 0.3)
        ctx.save()
        ctx.translate(540, 520)
        ctx.scale(k, k)
        rrect(ctx, -460, -110, 920, 220, 30)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, 0, 110, '#7CFC8A', lw=12)
        ctx.restore()
    if banned:
        # twist staging: two giant bank-vault doors slam shut in front of him
        u = ease(min(1, (t - BAN_T) / 0.35))
        for side in (-1, 1):
            x0 = 540 + side * (540 + 30) * (1 - u)
            ctx.save()
            ctx.translate(x0, 0)
            ctx.rectangle(0 if side > 0 else -560, 0, 560, H)
            ctx.set_source_rgba(*hx('#5d6675'))
            ctx.fill()
            for j in range(5):
                ctx.rectangle((40 if side > 0 else -520), 200 + j * 330, 480, 20)
                ctx.set_source_rgba(0, 0, 0, 0.25)
                ctx.fill()
            ctx.arc(70 * side, 960, 60, 0, 2 * math.pi)
            paint(ctx, '#c9ced8', lw=8)
            ctx.restore()
        if t - BAN_T > 0.3:
            stamp(ctx, 'BANNED FOR LIFE', 540, 700, t - BAN_T - 0.3, col='#e02424', size=104, rot=-0.07)
            text(ctx, 'FROM BANKING', 540, 1180, 64, '#ffffff', lw=10)


@shot(B_CHEAP, B_SHARE, z0=1.12, z1=1.0, pan=(0, 20))
def s_cheap(ctx, t, lt):
    # Test 2 arm A: pick-a-side card, ~1.6s
    vgrad(ctx, 0, 0, W, H, '#ff4fa3', '#7b2ff7')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.fill()
    text(ctx, '$17.5M FINE  vs  5,300 JOBS', 540, 330, 60, '#ffffff', lw=10)
    k = pop(lt - 0.15, 0.25)
    if k > 0:
        ctx.save()
        ctx.translate(540, 820)
        ctx.scale(k, k)
        rrect(ctx, -470, -260, 940, 520, 40)
        paint(ctx, '#111111', lw=0)
        text(ctx, 'HIS PUNISHMENT:', 0, -180, 56, '#ffd23f')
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
    set_dark(ctx, '#10233a', '#1d1033')
    glow(ctx, 540, 900, 560, '#4fd1ff', 0.3)
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    rrect(ctx, -200, -380, 400, 300, 24)
    paint(ctx, '#1d2433', lw=0)
    bank(ctx, 0, -110, 0.3, t, label='YOUR BANK')
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -200, 50, 400, 150, 26)
    paint(ctx, '#3d6bd6', lw=0)
    text(ctx, 'Friend who', 0, 100, 40, '#ffffff')
    text(ctx, 'trusts their bank', 0, 155, 36, '#ffffff')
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


HITS = [W_at('three'), W_at('fake'), W_at('asking'), W_at('Eight'), W_at('faked'), W_at('Forged'),
        W_at('fees.'), W_at('fired.'), GUESS_B, BAN_T + 0.3]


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

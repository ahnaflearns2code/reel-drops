"""Case Files #014 - Bangladesh Bank heist ($951M ordered out, $81M gone, a typo stopped $20M). Renders video (no audio)."""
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

KEY = {'billion-dollar', 'heist...', 'typo.', 'Hackers', 'nine', 'hundred', 'fifty-one', 'million', 'dollars',
       "Bangladesh's", 'central', 'bank!', 'hacked', 'printer,', 'receipts', 'Four', 'through.', 'Eighty-one',
       'million...', 'Philippines,', 'casinos.', 'twenty', '"Shalika', 'Fandation."', 'Fan-dation.', 'questioned',
       'spelling.', 'stopped.', 'billion', 'never', 'left.', 'Spell-check', 'security', 'twist:', 'America', 'charged',
       'North', 'Korean', 'hacker...', 'eighty-one', 'recovered.', 'friend'}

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



# ---------------------------------------------------------------- #014 props
GREEN = '#7CFC8A'
RED = '#ff5c5c'
NAVY = '#0b1a2e'


def printer_box(ctx, x, y, s, t, jam=0.0, screen='ERROR', paper=0.0):
    """Office printer. Center bottom at (x, y). jam 0..1 shakes it; paper 0..1 sheet sticking out crumpled."""
    sh = jam * 10 * math.sin(t * 60)
    ctx.save()
    ctx.translate(x + sh, y)
    ctx.scale(s, s)
    rrect(ctx, -300, -360, 600, 360, 40)
    paint(ctx, '#d9dde4', lw=8)
    rrect(ctx, -300, -430, 600, 110, 30)
    paint(ctx, '#c3c9d3', lw=8)
    # output slot
    rrect(ctx, -220, -250, 440, 40, 12)
    paint(ctx, '#2a2f3a', lw=0)
    if paper > 0:
        ctx.save()
        ctx.translate(0, -240)
        ctx.rotate(0.15 * math.sin(t * 25) * jam)
        ctx.move_to(-180, 0)
        for i in range(9):
            ctx.line_to(-180 + i * 45, -260 * paper - (30 if i % 2 else 0) * jam)
        ctx.line_to(180, 0)
        ctx.close_path()
        paint(ctx, '#ffffff', lw=6)
        ctx.restore()
    # screen
    rrect(ctx, 110, -180, 150, 80, 10)
    blink = (int(t * 6) % 2 == 0)
    paint(ctx, '#ff2d2d' if (blink and screen == 'ERROR') else '#2a0b0b', lw=4)
    text(ctx, screen, 185, -140, 28, '#ffffff', lw=0)
    ctx.arc(-230, -140, 16, 0, 2 * math.pi)
    paint(ctx, '#ff2d2d' if blink else '#5a1010', lw=3)
    rrect(ctx, -260, -60, 520, 40, 12)
    paint(ctx, '#aeb5c1', lw=4)
    ctx.restore()


def hooded(ctx, x, y, s, t, glow_col='#3cff8a'):
    """Anonymous hooded hacker silhouette lit from a screen (no face)."""
    ctx.save()
    ctx.translate(x, y + 4 * math.sin(t * 2.5))
    ctx.scale(s, s)
    ctx.move_to(-230, 0)
    ctx.curve_to(-230, -260, -160, -330, -120, -350)
    ctx.curve_to(-170, -480, -120, -620, 0, -630)
    ctx.curve_to(120, -620, 170, -480, 120, -350)
    ctx.curve_to(160, -330, 230, -260, 230, 0)
    ctx.close_path()
    paint(ctx, '#11141c', lw=8)
    ctx.move_to(-80, -420)
    ctx.curve_to(-80, -560, 80, -560, 80, -420)
    ctx.curve_to(80, -360, -80, -360, -80, -420)
    paint(ctx, '#050608', lw=0)
    ctx.restore()
    glow(ctx, x, y - 420 * s, 140 * s, glow_col, 0.25)


def vault(ctx, x, y, s, open_amt, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.arc(0, 0, 400, 0, 2 * math.pi)
    paint(ctx, '#3a3f4b', lw=10)
    ctx.arc(0, 0, 340, 0, 2 * math.pi)
    paint(ctx, '#111318', lw=0)
    glow(ctx, 0, 0, 340, GOLD, 0.5 * open_amt)
    # door swinging open (squashed horizontally)
    ctx.save()
    ctx.translate(340 * open_amt, 0)
    ctx.scale(max(0.05, 1 - 0.85 * open_amt), 1)
    ctx.arc(0, 0, 340, 0, 2 * math.pi)
    paint(ctx, '#8a93a6', lw=10)
    ctx.arc(0, 0, 120, 0, 2 * math.pi)
    paint(ctx, '#5c6475', lw=8)
    for i in range(6):
        a = i / 6 * 2 * math.pi + t * 2 * (1 - open_amt)
        ctx.move_to(math.cos(a) * 40, math.sin(a) * 40)
        ctx.line_to(math.cos(a) * 200, math.sin(a) * 200)
    ctx.set_source_rgba(0.2, 0.22, 0.27, 1)
    ctx.set_line_width(22)
    ctx.stroke()
    ctx.restore()
    ctx.restore()


def bank_building(ctx, x, y, s, label='BANGLADESH BANK', col='#e9e2cf'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-380, -520)
    ctx.line_to(0, -700)
    ctx.line_to(380, -520)
    ctx.close_path()
    paint(ctx, col, lw=8)
    rrect(ctx, -400, -530, 800, 60, 6)
    paint(ctx, col, lw=8)
    for i in range(6):
        rrect(ctx, -330 + i * 128, -460, 50, 400, 8)
        paint(ctx, col, lw=6)
    rrect(ctx, -420, -60, 840, 60, 6)
    paint(ctx, col, lw=8)
    text(ctx, label, 0, -580, 44, '#1d1d2b', lw=0)
    ctx.restore()


def order_slip(ctx, x, y, s, amt, to, rot=0.0, status=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -260, -150, 520, 300, 18)
    paint(ctx, '#fbf8ef', lw=6)
    rrect(ctx, -260, -150, 520, 60, 18)
    paint(ctx, '#2f5d9e', lw=0)
    text(ctx, 'PAYMENT ORDER', 0, -120, 34, '#ffffff', lw=0)
    text(ctx, amt, 0, -30, 64, '#1d1d2b', lw=0)
    text(ctx, 'TO: ' + to, 0, 50, 36, '#55607a', lw=0)
    if status:
        col = '#2f9e44' if status == 'SENT' else '#b3262d'
        rrect(ctx, 70, 85, 170, 50, 12)
        paint(ctx, col, lw=0)
        text(ctx, status, 155, 110, 30, '#ffffff', lw=0)
    ctx.restore()


def chip(ctx, x, y, r, col):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    paint(ctx, col, lw=5)
    for i in range(8):
        a = i / 8 * 2 * math.pi
        ctx.arc(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, r * 0.12, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.9)
        ctx.fill()
    ctx.arc(x, y, r * 0.55, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.25)
    ctx.fill()


def squiggle(ctx, x0, x1, y, t, p=1.0):
    ctx.move_to(x0, y)
    n = int((x1 - x0) / 18 * p)
    for i in range(n):
        ctx.line_to(x0 + i * 18 + 9, y + (10 if i % 2 else -10))
    ctx.set_source_rgba(0.9, 0.1, 0.1, 1)
    ctx.set_line_width(8)
    ctx.stroke()


def magnifier(ctx, x, y, s, rot=0.4):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -22, 150, 44, 220, 16)
    paint(ctx, '#5a3a22', lw=6)
    ctx.arc(0, 0, 160, 0, 2 * math.pi)
    ctx.set_source_rgba(0.75, 0.9, 1, 0.25)
    ctx.fill_preserve()
    ctx.set_source_rgba(0.08, 0.08, 0.12, 1)
    ctx.set_line_width(26)
    ctx.stroke()
    ctx.restore()


def wanted(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -300, -400, 600, 800, 16)
    paint(ctx, '#efe6cf', lw=8)
    text(ctx, 'CHARGED', 0, -320, 86, '#b3262d', lw=0)
    rrect(ctx, -200, -250, 400, 380, 10)
    paint(ctx, '#c9c2ae', lw=5)
    hooded(ctx, 0, 130, 0.55, 0.0, glow_col='#c9c2ae')
    text(ctx, 'NORTH KOREAN', 0, 200, 50, '#1d1d2b', lw=0)
    text(ctx, 'HACKER', 0, 260, 50, '#1d1d2b', lw=0)
    text(ctx, 'U.S. JUSTICE DEPT · 2018', 0, 340, 30, '#55607a', lw=0)
    ctx.restore()


def office_night(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#0d1626', '#04070d')
    # window with city lights
    rrect(ctx, 120, 300, 840, 600, 10)
    paint(ctx, '#0a1424', lw=10)
    rr = random.Random(3)
    for i in range(40):
        x = rr.uniform(150, 930)
        y = rr.uniform(560, 880)
        ctx.rectangle(x, y, 14, 18)
        ctx.set_source_rgba(1, 0.85, 0.5, 0.25 + 0.25 * (int(t * 2 + i) % 2))
        ctx.fill()
    ctx.move_to(540, 300)
    ctx.line_to(540, 900)
    ctx.move_to(120, 600)
    ctx.line_to(960, 600)
    ctx.set_source_rgba(0.05, 0.07, 0.1, 1)
    ctx.set_line_width(12)
    ctx.stroke()
    ctx.rectangle(0, 1400, W, 520)
    paint(ctx, '#3b3027', lw=0)


# ---------------------------------------------------------------- beats
B_JOLT = W_at('Hackers') - 0.12
B_BANK = W_at('dollars') - 0.06
B_PRINT = W_at('They') - 0.06
B_ORDERS = W_at('Four') - 0.06
B_CASINO = W_at('Eighty-one') - 0.06
B_TYPO = W_at('Next,') - 0.06
B_STOP = W_at('A', 2) - 0.06
B_SAVED = W_at('Most') - 0.06
B_OPIN = W_at('Honestly?') - 0.1
B_TWIST = W_at('The') - 0.08
B_LOST = W_at('and', 2) - 0.06
B_SHARE = W_at('Send') - 0.04
T_REVEAL = 1.15


@shot(0.0, B_JOLT, z0=1.16, z1=1.0, pan=(0, -16), punch=False)
def s_hook(ctx, t, lt):
    # MISDIRECTION opener (Test 3 arm A): a printer jams in a dark bank office... snap-reveal to a vault spewing $951M
    if t < T_REVEAL:
        office_night(ctx, t)
        glow(ctx, 540, 1250, 500, '#ff2d2d', 0.25 + 0.2 * (int(t * 6) % 2))
        printer_box(ctx, 540, 1330, 1.25, t, jam=1.0, screen='ERROR', paper=min(1, t / 0.6))
        k = pop(t - 0.45, 0.2)
        if k > 0:
            label_chip(ctx, 'BANGLADESH BANK · 10TH FLOOR', 540, 700, t - 0.45, size=44, fg='#ffffff', bg='#b3262d')
    else:
        l2 = t - T_REVEAL
        vgrad(ctx, 0, 0, W, H, '#1a1406', '#060402')
        rays(ctx, 540, 1150, t, col=(1, 0.85, 0.4), a=0.08)
        vault(ctx, 540, 1150, 1.15, min(1, l2 / 0.5), t)
        rr = random.Random(5)
        for i in range(30):
            d0 = rr.uniform(0, 1.5)
            ph = l2 - d0
            if ph < 0:
                continue
            ph = ph % 1.4
            an = rr.uniform(0, 2 * math.pi)
            dd = 120 + ph * rr.uniform(500, 900)
            cash(ctx, 540 + math.cos(an) * dd, 1150 + math.sin(an) * dd * 0.8, 0.9, rot=ph * 5 + i)
        ty = W_at('typo.')
        if t > ty - 0.1:
            k = pop(t - ty + 0.1, 0.25)
            ctx.save()
            ctx.translate(540, 1200)
            ctx.rotate(-0.06)
            ctx.scale(k * 1.15, k * 1.15)
            rrect(ctx, -380, -110, 760, 220, 24)
            paint(ctx, '#ffffff', lw=8)
            text(ctx, 'FANDATION', 0, -5, 110, '#1d1d2b', lw=0)
            squiggle(ctx, -320, 320, 70, t, p=min(1, (t - ty) / 0.4))
            ctx.restore()
            stamp(ctx, 'TYPO', 800, 950, t - ty - 0.2, col='#e02424', size=120, rot=0.14)
    # hook text from frame 1
    rrect(ctx, 50, 270, 980, 340, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'A BANK HEIST WORTH', 540, 345, 66, '#ffffff', lw=10)
    text(ctx, '$1,000,000,000', 540, 445, 104, GREEN, lw=10)
    text(ctx, 'UNDONE BY ONE TYPO', 540, 545, 64, GOLD, lw=10)


@shot(B_JOLT, B_BANK, z0=1.3, z1=1.02, pan=(0, -18))
def s_jolt(ctx, t, lt):
    # second jolt: hooded hackers at glowing screens fire off orders; $951M counter races and lands on "million"
    vgrad(ctx, 0, 0, W, H, '#03140a', '#010503')
    st = W_at('million')
    rr = random.Random(11)
    for i in range(28):  # falling code
        x = 40 + i * 37
        y = (rr.uniform(0, H) + t * rr.uniform(300, 700)) % H
        text(ctx, rr.choice(['$', '0', '1', '9', '5']), x, y, 34, '#1f8f4a', lw=0)
    for i, x in enumerate((260, 820)):
        rrect(ctx, x - 200, 1120, 400, 260, 16)
        paint(ctx, '#1a1f2a', lw=6)
        rrect(ctx, x - 180, 1140, 360, 220, 8)
        paint(ctx, '#0f3d22', lw=0)
        text(ctx, 'SEND $$$', x, 1250, 44, GREEN, lw=0)
        hooded(ctx, x, 1900, 0.95, t + i)
    v = int(951_000_000 * ease(min(1, max(0, t - B_JOLT) / (st + 0.2 - B_JOLT))))
    if t > st:
        glow(ctx, 540, 800, 700, '#ffffff', 0.8 * max(0, 1 - (t - st) * 3))
        money_rain(ctx, t, 26, 4, t0=st, speed=900)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 560)
    bump = 0.14 * max(0, 1 - (t - st) * 4) if t > st else 0
    ctx.scale(k * (1 + bump), k)
    rrect(ctx, -500, -170, 1000, 330, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'HACKERS ORDERED OUT', 0, -95, 54, '#ffffff', lw=0)
    text(ctx, f'${v:,}', 0, 20, 116, GREEN, lw=12)
    text(ctx, '35 FAKE PAYMENT ORDERS', 0, 120, 44, GOLD, lw=0)
    ctx.restore()


@shot(B_BANK, B_PRINT, z0=1.0, z1=1.12, pan=(0, -10))
def s_bank(ctx, t, lt):
    # Bangladesh's central bank, low angle, orders flying out of it toward the New York Fed
    vgrad(ctx, 0, 0, W, H, '#20314f', '#0a1222')
    glow(ctx, 540, 900, 600, '#7fb2ff', 0.25)
    bank_building(ctx, 540, 1560, 1.15, 'CENTRAL BANK')
    rr = random.Random(13)
    for i in range(12):
        ph = (lt * 0.8 + i * 0.12) % 1.2
        x = 540 + (i - 6) * 40 + ph * 700 * (1 if i % 2 else -1) * 0.5
        y = 900 - ph * 700
        order_slip(ctx, x, y, 0.4, '$$$', 'NY FED', rot=ph * 3 + i)
    label_chip(ctx, "BANGLADESH'S CENTRAL BANK", 540, 330, t - W_at("Bangladesh's") + 0.1, size=50, fg='#ffffff', bg='#006a4e')
    label_chip(ctx, 'ITS MONEY SITS AT THE NEW YORK FED', 540, 450, t - W_at("Bangladesh's") - 0.4, size=36, fg=GOLD, bg='#000000')


@shot(B_PRINT, B_ORDERS, z0=1.25, z1=1.0, pan=(0, 12))
def s_print(ctx, t, lt):
    # the hacked printer: green skull glitch on its screen, nothing comes out
    office_night(ctx, t)
    glow(ctx, 540, 1250, 500, '#3cff8a', 0.2)
    printer_box(ctx, 540, 1350, 1.3, t, jam=0.25, screen='HACKED', paper=0.0)
    # glitch bars
    rr = random.Random(int(t * 12))
    for i in range(5):
        ctx.rectangle(0, rr.uniform(0, H), W, rr.uniform(4, 16))
        ctx.set_source_rgba(0.2, 1, 0.5, 0.12)
        ctx.fill()
    label_chip(ctx, 'THEY HACKED THE PRINTER', 540, 330, lt - 0.1, size=58, fg='#ffffff', bg='#000000')
    tn = W_at('receipts')
    if t > tn - 0.1:
        stamp(ctx, 'NO RECEIPTS', 540, 760, t - tn + 0.1, col='#e02424', size=110, rot=-0.1)


@shot(B_ORDERS, B_CASINO, z0=1.0, z1=1.1, pan=(0, -12))
def s_orders(ctx, t, lt):
    # 35 orders on a grid: 4 turn green SENT
    vgrad(ctx, 0, 0, W, H, '#151a26', '#07090f')
    for i in range(35):
        r, c = divmod(i, 5)
        x = 150 + c * 195
        y = 560 + r * 160
        sent = i in (6, 13, 17, 24)
        on = sent and t > W_at('through.') - 0.3 + (0.12 * (6, 13, 17, 24).index(i) if sent else 0)
        rrect(ctx, x - 80, y - 55, 160, 110, 12)
        paint(ctx, '#2f9e44' if on else '#2a3142', lw=4)
        text(ctx, 'SENT' if on else '$$$', x, y, 34, '#ffffff', lw=0)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 330)
    ctx.scale(k, k)
    rrect(ctx, -450, -90, 900, 180, 30)
    paint(ctx, '#000000', lw=0)
    text(ctx, '4 OF 35 ORDERS', 0, -25, 70, GOLD, lw=0)
    text(ctx, 'WENT THROUGH', 0, 50, 50, '#ffffff', lw=0)
    ctx.restore()


@shot(B_CASINO, B_TYPO, z0=1.3, z1=1.02, pan=(0, -16))
def s_casino(ctx, t, lt):
    # $81M flies to the Philippines and disappears onto casino tables
    vgrad(ctx, 0, 0, W, H, '#3a0b2a', '#0b0208')
    tc = W_at('casinos.')
    if t < W_at('and', 1) - 0.1:
        # map flight: dashed line Bangladesh -> Philippines
        ctx.rectangle(0, 0, W, H)
        paint(ctx, '#0b2840', lw=0)
        for (x, y, r) in ((260, 1050, 160), (820, 1250, 130), (560, 800, 220)):
            ctx.arc(x, y, r, 0, 2 * math.pi)
            paint(ctx, '#1f5a3a', lw=5)
        text(ctx, 'BANGLADESH', 260, 1050, 40, '#ffffff', lw=6)
        text(ctx, 'PHILIPPINES', 820, 1250, 40, '#ffffff', lw=6)
        p = min(1, lt / 1.6)
        ctx.move_to(260, 1050)
        ctx.line_to(260 + (820 - 260) * p, 1050 + (1250 - 1050) * p - 200 * math.sin(p * math.pi))
        ctx.set_dash([24, 18])
        ctx.set_source_rgba(1, 0.3, 0.3, 1)
        ctx.set_line_width(10)
        ctx.stroke()
        ctx.set_dash([])
        cash(ctx, 260 + (820 - 260) * p, 1050 + (1250 - 1050) * p - 200 * math.sin(p * math.pi), 1.0, rot=t * 3)
    else:
        rays(ctx, 540, 1250, t, col=(1, 0.3, 0.6), a=0.06)
        ctx.save()
        ctx.translate(540, 1300)
        ctx.scale(1, 0.45)
        ctx.arc(0, 0, 520, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#0f6b3a', lw=10)
        rr = random.Random(17)
        for i in range(22):
            l2 = lt - 0.05 * i
            if l2 < 0:
                continue
            x = 540 + rr.uniform(-380, 380)
            y = 1300 + rr.uniform(-160, 160) - max(0, 500 * (1 - l2 / 0.4))
            chip(ctx, x, y, 46, rr.choice(['#e02424', '#2f5d9e', '#1d1d2b', GOLD]))
        if t > tc:
            label_chip(ctx, 'CASINOS', 540, 1000, t - tc, size=90, fg=GOLD, bg='#000000')
    v = int(81_000_000 * ease(min(1, lt / 1.3)))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 450)
    ctx.scale(k, k)
    rrect(ctx, -470, -140, 940, 280, 34)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'${v:,}', 0, -30, 116, RED, lw=12)
    text(ctx, 'GONE', 0, 80, 60, '#ffffff', lw=0)
    ctx.restore()


@shot(B_TYPO, B_STOP, z0=1.0, z1=1.25, pan=(0, -30))
def s_typo(ctx, t, lt):
    # SCREENSHOT MOMENT: the $20M order to "Shalika FANDATION", red squiggle, slow push-in on the typo
    vgrad(ctx, 0, 0, W, H, '#14202e', '#060a10')
    glow(ctx, 540, 1000, 700, '#ffffff', 0.12)
    ctx.save()
    ctx.translate(540, 1000)
    ctx.rotate(-0.03)
    rrect(ctx, -470, -380, 940, 760, 24)
    paint(ctx, '#fbf8ef', lw=8)
    rrect(ctx, -470, -380, 940, 100, 24)
    paint(ctx, '#2f5d9e', lw=0)
    text(ctx, 'PAYMENT ORDER #5', 0, -330, 52, '#ffffff', lw=0)
    text(ctx, 'AMOUNT', -300, -200, 36, '#55607a', lw=0)
    tw = W_at('twenty')
    if t > tw - 0.1:
        text(ctx, '$20,000,000', 0, -120, 110, '#1d1d2b', lw=0)
    text(ctx, 'PAY TO', -300, 10, 36, '#55607a', lw=0)
    ts = W_at('"Shalika')
    if t > ts - 0.1:
        text(ctx, 'SHALIKA', 0, 100, 96, '#1d1d2b', lw=0)
    tf = W_at('Fandation."')
    if t > tf - 0.1:
        fx = 1.0 + 0.12 * max(0, math.sin(min(1, (t - W_at('Fan-dation.')) / 0.5) * math.pi)) if t > W_at('Fan-dation.') else 1.0
        ctx.save()
        ctx.translate(0, 230)
        ctx.scale(fx, fx)
        text(ctx, 'FANDATION', 0, 0, 120, '#b3262d', lw=0)
        squiggle(ctx, -330, 330, 80, t, p=min(1, (t - tf) / 0.5))
        ctx.restore()
    ctx.restore()
    tfd = W_at('Fan-dation.')
    if t > tfd:
        k = pop(t - tfd, 0.25)
        ctx.save()
        ctx.translate(540, 380)
        ctx.scale(k, k)
        rrect(ctx, -380, -80, 760, 160, 30)
        paint(ctx, '#000000', lw=0)
        text(ctx, 'FOUNDATION?', 0, 0, 84, GOLD, lw=0)
        ctx.restore()


@shot(B_STOP, B_SAVED, z0=1.15, z1=1.0, pan=(0, 12))
def s_stop(ctx, t, lt):
    # a routing bank squints at the spelling with a magnifier -> STOPPED
    vgrad(ctx, 0, 0, W, H, '#1d2a3a', '#0a1018')
    char(ctx, 300, 1780, 1.25, t, skin='tan', hair='short', shirt='#ffffff', pants='#2a2f45', detail='tie',
         mouth='o', brow='up', look=(1, 0), seed=3)
    order_slip(ctx, 720, 1100, 0.85, '$20,000,000', 'FANDATION', rot=0.06,
               status='STOPPED' if t > W_at('stopped.') else None)
    magnifier(ctx, 700 + 30 * math.sin(t * 3), 1130, 0.75)
    label_chip(ctx, 'A BANK ASKED ABOUT THE SPELLING', 540, 330, lt - 0.1, size=44, fg='#ffffff', bg='#000000')
    tsp = W_at('stopped.')
    if t > tsp:
        stamp(ctx, 'STOPPED', 620, 720, t - tsp, col='#e02424', size=140, rot=-0.12)


@shot(B_SAVED, B_OPIN, z0=1.0, z1=1.12, pan=(0, -10))
def s_saved(ctx, t, lt):
    # vault doors slam shut on most of the billion
    vgrad(ctx, 0, 0, W, H, '#1a1406', '#060402')
    glow(ctx, 540, 1150, 600, GOLD, 0.35)
    for i in range(7):
        for j in range(4):
            rrect(ctx, 180 + i * 105, 1000 + j * 90, 95, 80, 8)
            paint(ctx, '#d4a017', lw=5)
    tl = W_at('left.')
    p = ease(min(1, max(0, (t - tl + 0.4) / 0.4)))
    for side in (-1, 1):
        x = 540 + side * (540 - 540 * p) * 1.0
        ctx.rectangle(x - (540 if side < 0 else 0), 700, 540, 900)
        paint(ctx, '#6b7385', lw=10)
    if p > 0.95:
        ctx.arc(540, 1150, 150, 0, 2 * math.pi)
        paint(ctx, '#8a93a6', lw=10)
        for i in range(6):
            a = i / 6 * 2 * math.pi + (t - tl) * 3
            ctx.move_to(540 + math.cos(a) * 30, 1150 + math.sin(a) * 30)
            ctx.line_to(540 + math.cos(a) * 140, 1150 + math.sin(a) * 140)
        ctx.set_source_rgba(0.2, 0.22, 0.27, 1)
        ctx.set_line_width(20)
        ctx.stroke()
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 420)
    ctx.scale(k, k)
    rrect(ctx, -470, -140, 940, 280, 34)
    paint(ctx, '#000000', lw=0)
    text(ctx, '$850,000,000+', 0, -35, 100, GREEN, lw=10)
    text(ctx, 'NEVER LEFT', 0, 75, 62, '#ffffff', lw=0)
    ctx.restore()
    if t > tl:
        stamp(ctx, 'SAVED', 540, 1150, t - tl, col='#2f9e44', size=150, rot=-0.1)


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # opinion: scoreboard SPELL-CHECK 1 - SECURITY 0
    vgrad(ctx, 0, 0, W, H, '#1c2a1a', '#070b06')
    rays(ctx, 540, 1100, t, col=(1, 0.95, 0.6), a=0.06, spd=0.3)
    rrect(ctx, 90, 620, 900, 640, 30)
    paint(ctx, '#111111', lw=10)
    text(ctx, 'SPELL-CHECK', 300, 720, 54, GOLD, lw=0)
    text(ctx, 'SECURITY', 780, 720, 54, '#ffffff', lw=0)
    ts = W_at('Spell-check')
    tb = W_at('beat')
    text(ctx, '1' if t > tb else '0', 300, 960, 260, GREEN, lw=0)
    text(ctx, '0', 780, 960, 260, RED, lw=0)
    rrect(ctx, 200, 1110, 200, 90, 20)
    paint(ctx, '#ffffff', lw=5)
    text(ctx, 'ABC', 300, 1155, 50, '#2f9e44', lw=0)
    if t > tb:
        stamp(ctx, 'WINNER', 660, 1170, t - tb, col='#2f9e44', size=90, rot=-0.12)
    label_chip(ctx, 'HONESTLY?', 540, 400, lt, size=80, fg='#1d1d2b', bg=GOLD)


@shot(B_TWIST, B_LOST, z0=1.0, z1=1.14, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist part 1: a CHARGED poster slams onto a wall
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    police_lights(ctx, t, 0.5)
    ta = W_at('America')
    if t > ta - 0.1:
        k = pop(t - ta + 0.1, 0.3)
        wanted(ctx, 540, 930, 1.0 * k, rot=-0.04)
    label_chip(ctx, 'THE TWIST', 540, 330, lt, size=80, fg='#ffffff', bg='#b3262d')


@shot(B_LOST, B_SHARE, z0=1.2, z1=1.0, pan=(0, -12))
def s_lost(ctx, t, lt):
    # twist part 2: most of the $81M fades away, never recovered
    vgrad(ctx, 0, 0, W, H, '#1a0b0b', '#060202')
    rr = random.Random(23)
    fade = max(0.0, 1 - max(0, t - W_at('never', 2)) / 0.9)
    for i in range(40):
        x = 140 + (i % 8) * 115
        y = 900 + (i // 8) * 110
        if i % 5 == 0 or fade > rr.random():
            cash(ctx, x, y + (1 - fade) * 60 * math.sin(i), 0.9, rot=0.1 * math.sin(i + t))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 420)
    ctx.scale(k, k)
    rrect(ctx, -470, -140, 940, 280, 34)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'MOST OF THE $81,000,000', 0, -40, 60, '#ffffff', lw=0)
    text(ctx, 'NEVER RECOVERED', 0, 60, 76, RED, lw=0)
    ctx.restore()
    tr = W_at('recovered.')
    if t > tr:
        stamp(ctx, 'STILL MISSING', 540, 1200, t - tr, col='#e02424', size=110, rot=-0.1)


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#14202e', '#060a10')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    rrect(ctx, -170, -380, 340, 300, 20)
    paint(ctx, '#ffffff', lw=5)
    text(ctx, 'FANDATION', 0, -250, 50, '#b3262d', lw=0)
    squiggle(ctx, -140, 140, -205, t)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -210, 40, 420, 170, 26)
    paint(ctx, '#2f5d9e', lw=0)
    text(ctx, 'Friend who never', 0, 95, 36, '#ffffff')
    text(ctx, 'checks their spelling', 0, 155, 32, '#ffffff')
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
    vgrad(ctx, 0, 0, W, H, '#06140c', '#0c2a18')
    glow(ctx, 540, 900, 600, '#3cff8a', 0.18)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    rrect(ctx, -440, -300, 880, 600, 36)
    paint(ctx, '#f2c94c', lw=8)
    rrect(ctx, -440, -360, 320, 90, 20)
    paint(ctx, '#f2c94c', lw=8)
    text(ctx, 'NEXT FILE', 0, -190, 84, '#1d1d2b')
    text(ctx, 'A $30 BILLION lie hidden', 0, -50, 50, '#1d1d2b')
    text(ctx, 'inside 11 MILLION cars', 0, 90, 54, '#b3262d')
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
    text(ctx, 'CASE FILE #014', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#14202e', '#060a10')
    rays(ctx, 540, 1150, 0.0, col=(1, 0.85, 0.4), a=0.06, n=16)
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #014', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $1 BILLION', 540, 540, 110, '#ffd23f', lw=16)
    text(ctx, 'HEIST vs ONE TYPO', 540, 670, 92, '#ffffff', lw=16)
    text(ctx, 'BANGLADESH BANK HACK', 540, 790, 70, '#7CFC8A', lw=14)
    glow(ctx, 250, 1300, 300, '#3cff8a', 0.35)
    hooded(ctx, 250, 1600, 0.85, 0.5)
    ctx.save()
    ctx.translate(700, 1150)
    ctx.rotate(-0.05)
    rrect(ctx, -300, -100, 600, 200, 22)
    paint(ctx, '#ffffff', lw=8)
    text(ctx, 'FANDATION', 0, -5, 92, '#b3262d', lw=0)
    squiggle(ctx, -250, 250, 60, 0.0)
    ctx.restore()
    stamp(ctx, 'STOPPED', 720, 1400, 1.0, size=110, rot=-0.12)
    text(ctx, 'But most of the $81M is still missing.', 540, 1650, 46, '#ffffff', lw=10)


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


HITS = [T_REVEAL, W_at('typo.'), W_at('million'), W_at('receipts'), W_at('through.'), W_at('casinos.'),
        W_at('Fan-dation.'), W_at('stopped.'), W_at('left.'), W_at('America'), W_at('recovered.')]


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

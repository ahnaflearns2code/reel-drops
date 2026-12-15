"""Case Files #015 - Volkswagen Dieselgate ($30B+ cost, 11M cars, caught by a $70K study). Renders video (no audio)."""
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

KEY = {'thirty-billion-dollar', 'lie...', 'software.', 'Volkswagen', 'cheat', 'eleven', 'million', 'diesel',
       'cars!', 'pollution', 'test.', "VW's", 'knew', 'tested.', 'lab:', 'clean.', 'road:', 'forty', 'times', 'legal',
       'limit.', 'grad', 'students', 'road', 'trip...', 'real', 'exhaust.', 'Busted.', 'guilty', 'billions.', 'liar',
       'twist:', 'seventy-thousand-dollar', 'study.', 'friend', 'diesel.'}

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



# ---------------------------------------------------------------- #015 props
GREEN = '#7CFC8A'
RED = '#ff5c5c'
CAR_COL = '#3f7fd1'


def smoke(ctx, x, y, t, amt=1.0, seed=1, n=26, spread=1.0, dark=0.12, dirx=-1):
    """Black diesel smoke billowing from a tailpipe at (x, y), drifting in dirx."""
    if amt <= 0:
        return
    rr = random.Random(seed)
    for i in range(n):
        ph = (t * 0.9 + rr.random()) % 1.0
        r = (30 + 260 * ph) * amt * rr.uniform(0.7, 1.2) * spread
        px = x + dirx * ph * 700 * spread + rr.uniform(-40, 40) * ph
        py = y - ph * 260 * spread + rr.uniform(-60, 60) * ph
        a = (1 - ph) * 0.85 * min(1, amt * 1.5)
        ctx.arc(px, py, r, 0, 2 * math.pi)
        ctx.set_source_rgba(dark, dark, dark + 0.02, a)
        ctx.fill()


def puff_clean(ctx, x, y, t, seed=2):
    rr = random.Random(seed)
    for i in range(10):
        ph = (t * 0.8 + rr.random()) % 1.0
        r = 14 + 60 * ph
        ctx.arc(x - ph * 260, y - ph * 60 + rr.uniform(-20, 20), r, 0, 2 * math.pi)
        ctx.set_source_rgba(0.85, 1, 0.95, (1 - ph) * 0.35)
        ctx.fill()
    for i in range(6):  # sparkles
        ph = (t * 1.3 + i * 0.17) % 1.0
        sx = x - 40 - i * 45
        sy = y - 40 - (i % 3) * 40
        star(ctx, sx, sy, 22 * math.sin(ph * math.pi) + 2, 6, 4)
        ctx.set_source_rgba(1, 1, 1, 0.9 * math.sin(ph * math.pi))
        ctx.fill()


def car(ctx, x, y, s, t, mood='sly', wheel_spin=1.0, label='DIESEL', col=CAR_COL, flip=False):
    """Cartoon diesel hatchback, side view facing right, bottom of wheels at (x, y).
    The car is the villain: headlight eye + bumper mouth. Tailpipe at local (-330, -70)."""
    ctx.save()
    ctx.translate(x, y + 3 * math.sin(t * 18) * wheel_spin * 0.4)
    ctx.scale(-s if flip else s, s)
    # body
    ctx.move_to(-360, -70)
    ctx.line_to(-360, -190)
    ctx.curve_to(-350, -220, -330, -230, -300, -232)
    ctx.line_to(-200, -240)
    ctx.curve_to(-150, -360, -110, -370, 20, -370)
    ctx.curve_to(110, -370, 160, -330, 200, -250)
    ctx.curve_to(300, -240, 370, -220, 380, -160)
    ctx.line_to(380, -70)
    ctx.close_path()
    paint(ctx, col, lw=9)
    # windows
    ctx.move_to(-170, -245)
    ctx.curve_to(-130, -340, -100, -345, -10, -345)
    ctx.line_to(-10, -245)
    ctx.close_path()
    paint(ctx, '#bfe3ff', lw=6)
    ctx.move_to(15, -245)
    ctx.line_to(15, -345)
    ctx.curve_to(100, -345, 140, -310, 170, -250)
    ctx.close_path()
    paint(ctx, '#bfe3ff', lw=6)
    ctx.move_to(-120, -330)
    ctx.line_to(-80, -260)
    ctx.set_source_rgba(1, 1, 1, 0.6)
    ctx.set_line_width(10)
    ctx.stroke()
    # door line + label
    ctx.move_to(5, -240)
    ctx.line_to(5, -90)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(5)
    ctx.stroke()
    if label:
        ctx.save()
        if flip:
            ctx.scale(-1, 1)
        text(ctx, label, 0, -165, 46, '#ffffff', lw=6)
        ctx.restore()
    # tailpipe
    rrect(ctx, -385, -95, 50, 28, 10)
    paint(ctx, '#7d828c', lw=5)
    # headlight eye (front, right)
    ex, ey = 330, -175
    ctx.arc(ex, ey, 40, 0, 2 * math.pi)
    paint(ctx, '#fffbe0', lw=6)
    lk = {'sly': 0.55, 'innocent': 0.0, 'shock': -0.1, 'cool': 0.5}.get(mood, 0.3)
    px = 8 if mood != 'innocent' else 4
    ctx.arc(ex + px, ey + 4, 16 if mood != 'shock' else 10, 0, 2 * math.pi)
    ctx.set_source_rgba(*INK, 1)
    ctx.fill()
    if mood == 'innocent':
        ctx.arc(ex + 10, ey - 6, 6, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 1)
        ctx.fill()
    if lk > 0:  # half-lidded
        ctx.save()
        ctx.arc(ex, ey, 42, 0, 2 * math.pi)
        ctx.clip()
        ctx.rectangle(ex - 50, ey - 50, 100, 100 * lk)
        paint(ctx, '#2c5fa3' if col == CAR_COL else col, lw=0)
        ctx.restore()
        ctx.move_to(ex - 42, ey - 50 + 100 * lk - 4)
        ctx.line_to(ex + 42, ey - 50 + 100 * lk + 6)
        ctx.set_source_rgba(*INK, 1)
        ctx.set_line_width(7)
        ctx.stroke()
    if mood == 'cool':  # sunglasses
        rrect(ctx, ex - 52, ey - 30, 104, 50, 16)
        paint(ctx, '#0b0b10', lw=4)
        ctx.move_to(ex - 40, ey - 18)
        ctx.line_to(ex - 10, ey - 18)
        ctx.set_source_rgba(1, 1, 1, 0.5)
        ctx.set_line_width(5)
        ctx.stroke()
    # bumper mouth
    ctx.save()
    ctx.translate(320, -105)
    if mood in ('sly', 'cool'):
        ctx.move_to(-60, 0)
        ctx.curve_to(-30, 18, 10, 14, 50, -14)
    elif mood == 'innocent':
        ctx.move_to(-50, -4)
        ctx.curve_to(-20, 16, 20, 16, 45, -4)
    elif mood == 'shock':
        ctx.arc(0, 2, 18, 0, 2 * math.pi)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.restore()
    # wheels
    for wx in (-220, 230):
        ctx.arc(wx, -70, 78, 0, 2 * math.pi)
        paint(ctx, '#1b1d24', lw=6)
        ctx.arc(wx, -70, 42, 0, 2 * math.pi)
        paint(ctx, '#b9bec9', lw=5)
        for k in range(5):
            a = k / 5 * 2 * math.pi + t * 14 * wheel_spin
            ctx.move_to(wx, -70)
            ctx.line_to(wx + math.cos(a) * 40, -70 + math.sin(a) * 40)
        ctx.set_source_rgba(*INK, 1)
        ctx.set_line_width(6)
        ctx.stroke()
    ctx.restore()


def tailpipe_xy(x, y, s, flip=False):
    return (x + (330 if flip else -385) * s, y - 82 * s)


def lab_bg(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#eaf3fb', '#b9cfe2')
    for i in range(7):
        ctx.rectangle(80 + i * 150, 620, 8, 700)
        ctx.set_source_rgba(0.6, 0.7, 0.8, 0.35)
        ctx.fill()
    ctx.rectangle(0, 1420, W, 500)
    paint(ctx, '#d5dde6', lw=0)
    # dyno rollers
    for rx in (320, 770):
        ctx.save()
        ctx.translate(rx, 1430)
        ctx.scale(1, 0.35)
        ctx.arc(0, 0, 120, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#6b7385', lw=5)
    text(ctx, 'EMISSIONS LAB', 540, 700, 54, '#5a6b80', lw=0)


def pass_light(ctx, x, y, s, lt, txt='PASS!', col='#2f9e44'):
    k = pop(lt, 0.25)
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k * s, k * s)
    glow(ctx, 0, 0, 260, col, 0.45)
    rrect(ctx, -230, -90, 460, 180, 40)
    paint(ctx, col, lw=8)
    text(ctx, txt, 0, 0, 96, '#ffffff', lw=0)
    ctx.restore()


def road_bg(ctx, t, sky=('#ff9a5a', '#5b3a6b'), speed=1.0):
    vgrad(ctx, 0, 0, W, 1250, sky[1], sky[0])
    glow(ctx, 760, 1150, 300, '#ffd27a', 0.6)
    # hills
    ctx.move_to(0, 1200)
    for i in range(12):
        ctx.line_to(i * 100, 1150 - 60 * math.sin(i * 1.3))
    ctx.line_to(W, 1250)
    ctx.line_to(0, 1250)
    ctx.close_path()
    paint(ctx, '#3c2c4d', lw=0)
    ctx.rectangle(0, 1250, W, 670)
    paint(ctx, '#3a3a42', lw=0)
    for i in range(7):  # lane dashes
        x = (i * 220 - t * 900 * speed) % (W + 220) - 110
        ctx.rectangle(x, 1560, 120, 20)
        ctx.set_source_rgba(1, 0.9, 0.4, 1)
        ctx.fill()


def chip_eyes(ctx, x, y, s, t, look=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for i in range(8):
        for sgn in (-1, 1):
            ctx.rectangle(-200 + i * 52, sgn * 200 - (14 if sgn > 0 else 0) - (0 if sgn > 0 else 14) + (0 if sgn > 0 else 0), 20, 40)
            ctx.set_source_rgba(0.75, 0.78, 0.82, 1)
            ctx.fill()
    rrect(ctx, -220, -200, 440, 400, 30)
    paint(ctx, '#1d2230', lw=8)
    rrect(ctx, -180, -160, 360, 320, 20)
    paint(ctx, '#273047', lw=0)
    for ex in (-80, 80):
        ctx.arc(ex, -10, 52, 0, 2 * math.pi)
        paint(ctx, '#ffffff', lw=5)
        ctx.arc(ex + 22 * look, -6, 22, 0, 2 * math.pi)
        ctx.set_source_rgba(*INK, 1)
        ctx.fill()
        ctx.move_to(ex - 55, -70)
        ctx.line_to(ex + 50, -55 if ex < 0 else -80)
        ctx.set_source_rgba(*INK, 1)
        ctx.set_line_width(10)
        ctx.stroke()
    ctx.move_to(-60, 90)
    ctx.curve_to(-20, 115, 30, 110, 70, 75)
    ctx.set_source_rgba(1, 1, 1, 1)
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.restore()


def gauge(ctx, x, y, s, v):
    """Semicircle pollution meter, v 0..1 (0.25 = legal limit)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.arc(0, 0, 260, math.pi, 2 * math.pi)
    ctx.close_path()
    paint(ctx, '#f5f1e6', lw=8)
    for a0, a1, c in ((math.pi, math.pi * 1.25, (0.2, 0.7, 0.3)), (math.pi * 1.25, 2 * math.pi, (0.9, 0.2, 0.2))):
        ctx.arc(0, 0, 220, a0, a1)
        ctx.set_source_rgba(*c, 1)
        ctx.set_line_width(40)
        ctx.stroke()
    a = math.pi + math.pi * min(1.0, v)
    ctx.move_to(0, 0)
    ctx.line_to(math.cos(a) * 200, math.sin(a) * 200)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.arc(0, 0, 24, 0, 2 * math.pi)
    paint(ctx, '#1d1d2b', lw=0)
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


# ---------------------------------------------------------------- beats
T_REVEAL = 1.1
B_JOLT = W_at('Volkswagen') - 0.12
B_RULE = W_at('Every') - 0.08
B_KNEW = W_at("VW's") - 0.06
B_LAB = W_at('In') - 0.06
B_ROAD = W_at('On') - 0.06
B_TRIP = W_at('Then') - 0.06
B_BUST = W_at('Busted.') - 0.06
B_GUILTY = W_at('VW') - 0.06
B_OPIN = W_at('Honestly?') - 0.08
B_TWIST = W_at('The') - 0.08
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_JOLT, z0=1.14, z1=1.0, pan=(0, -14), punch=False)
def s_hook(ctx, t, lt):
    # MISDIRECTION opener (Test 3 arm A reel 2): a spotless car aces a lab test, green PASS... snap to the road: black smoke
    if t < T_REVEAL:
        lab_bg(ctx, t)
        car(ctx, 540, 1360, 1.15, t, mood='innocent', wheel_spin=1.0)
        px, py = tailpipe_xy(540, 1360, 1.15)
        puff_clean(ctx, px, py, t)
        pass_light(ctx, 540, 860, 1.0, t + 0.2)
    else:
        l2 = t - T_REVEAL
        road_bg(ctx, t)
        cx = 600 + 20 * math.sin(t * 2)
        px, py = tailpipe_xy(cx, 1390, 1.15)
        smoke(ctx, px, py, t, amt=min(1.3, 0.8 + l2 / 0.6), seed=3, n=40, spread=1.5, dark=0.07)
        car(ctx, cx, 1390, 1.15, t, mood='sly', wheel_spin=2.0)
        # the PASS sign cracks and flips to FAKE
        if l2 < 0.5:
            pass_light(ctx, 540, 860, 1.0 - 0.2 * l2, 1.0)
        tf = T_REVEAL + 0.35
        stamp(ctx, 'FAKE', 540, 860, t - tf, col='#e02424', size=150, rot=-0.12)
        ts = W_at('software.')
        if t > W_at('hidden') - 0.05:
            # zoom bubble into the car's brain: secret switch
            k = pop(t - W_at('hidden') + 0.05, 0.25)
            ctx.save()
            ctx.translate(800, 1010)
            ctx.scale(k, k)
            rrect(ctx, -230, -120, 460, 240, 30)
            paint(ctx, '#0f1a2a', lw=8)
            text(ctx, 'SECRET', 0, -60, 46, GOLD, lw=0)
            text(ctx, 'CHEAT SWITCH', 0, -5, 46, '#ffffff', lw=0)
            on = t > ts
            rrect(ctx, -80, 40, 160, 60, 30)
            paint(ctx, '#2f9e44' if on else '#555b66', lw=5)
            ctx.arc(45 if on else -45, 70, 24, 0, 2 * math.pi)
            paint(ctx, '#ffffff', lw=4)
            ctx.restore()
    # hook text from frame 1
    rrect(ctx, 50, 270, 980, 340, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'A LIE THAT COST', 540, 345, 66, '#ffffff', lw=10)
    text(ctx, '$30,000,000,000', 540, 445, 104, GREEN if t < T_REVEAL else RED, lw=10)
    text(ctx, 'HIDDEN IN CAR SOFTWARE', 540, 545, 58, GOLD, lw=10)


@shot(B_JOLT, B_RULE, z0=1.3, z1=1.02, pan=(0, -18))
def s_jolt(ctx, t, lt):
    # second jolt: a high-angle sea of cars, every tailpipe smoking; 11,000,000 counter slams on "million"
    vgrad(ctx, 0, 0, W, H, '#2a2f3a', '#0d0f14')
    st = W_at('million')
    rr = random.Random(9)
    for row in range(5):
        for c in range(4):
            x = 150 + c * 260 + (row % 2) * 120
            y = 860 + row * 135
            s = 0.33 + row * 0.02
            px, py = tailpipe_xy(x, y, s)
            smoke(ctx, px, py, t + c * 0.3 + row, amt=0.35 + (0.4 if t > st else 0.15), seed=row * 7 + c, n=8,
                  spread=0.45)
            car(ctx, x, y, s, t + c, mood='sly', wheel_spin=0.0, label='',
                col=rr.choice([CAR_COL, '#d64545', '#e8e8ea', '#2b2f3a', '#4c9a6a']))
    if t > st:
        glow(ctx, 540, 800, 700, '#ffffff', 0.8 * max(0, 1 - (t - st) * 3))
    v = int(11_000_000 * ease(min(1, max(0, t - B_JOLT) / (st + 0.15 - B_JOLT))))
    label_chip(ctx, 'VOLKSWAGEN', 540, 420, lt, size=64, fg='#ffffff', bg='#1f4fa3')
    k = pop(lt - 0.1, 0.25)
    ctx.save()
    ctx.translate(540, 640)
    bump = 0.14 * max(0, 1 - (t - st) * 4) if t > st else 0
    ctx.scale(k * (1 + bump), k)
    rrect(ctx, -480, -130, 960, 260, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, f'{v:,}', 0, -25, 124, RED, lw=12)
    text(ctx, 'CHEATING DIESEL CARS', 0, 80, 52, '#ffffff', lw=0)
    ctx.restore()


@shot(B_RULE, B_KNEW, z0=1.0, z1=1.12, pan=(0, -10))
def s_rule(ctx, t, lt):
    # the rule: every car must pass a pollution test (inspector with a tailpipe probe + gauge)
    lab_bg(ctx, t)
    car(ctx, 560, 1370, 0.95, t, mood='innocent', wheel_spin=0.0)
    px, py = tailpipe_xy(560, 1370, 0.95)
    ctx.move_to(px, py)
    ctx.curve_to(px - 100, py + 40, 150, 1200, 160, 1000)
    ctx.set_source_rgba(0.2, 0.2, 0.25, 1)
    ctx.set_line_width(14)
    ctx.stroke()
    gauge(ctx, 220, 960, 0.55, 0.12 + 0.05 * math.sin(t * 4))
    char(ctx, 950, 1400, 0.62, t, skin='brown', hair='short', shirt='#ffffff', pants='#2a2f45', mouth='flat',
         brow='neutral', look=(-1, 0), pose='hips', seed=5)
    label_chip(ctx, 'THE RULE', 540, 330, lt, size=70, fg='#1d1d2b', bg=GOLD)
    label_chip(ctx, 'PASS THE POLLUTION TEST', 540, 460, lt - 0.3, size=52, fg='#ffffff', bg='#000000')


@shot(B_KNEW, B_LAB, z0=1.25, z1=1.0, pan=(0, 12))
def s_knew(ctx, t, lt):
    # the car's chip has eyes: it watches for the test
    vgrad(ctx, 0, 0, W, H, '#0c1a2c', '#03070d')
    rr = random.Random(4)
    for i in range(26):  # circuit traces
        y = 600 + i * 50
        ctx.move_to(0, y)
        ctx.line_to(rr.uniform(100, 400), y)
        ctx.line_to(rr.uniform(400, 700), y + rr.choice([-50, 50]))
        ctx.set_source_rgba(0.2, 0.8, 1, 0.15)
        ctx.set_line_width(4)
        ctx.stroke()
    look = math.sin(lt * 5) if t < W_at('tested.') else 1.0
    chip_eyes(ctx, 540, 1080, 1.25, t, look=look)
    label_chip(ctx, "VW'S SOFTWARE", 540, 330, lt, size=60, fg='#ffffff', bg='#1f4fa3')
    tt = W_at('tested.')
    if t > W_at('knew') - 0.1:
        k = pop(t - W_at('knew') + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 560)
        ctx.scale(k, k)
        rrect(ctx, -400, -80, 800, 160, 40)
        paint(ctx, '#ffffff', lw=8)
        text(ctx, 'AM I BEING TESTED?', 0, 0, 60, '#1d1d2b', lw=0)
        ctx.restore()
    if t > tt:
        stamp(ctx, 'TEST MODE: ON', 540, 1500, t - tt, col='#2f9e44', size=90, rot=-0.08)


@shot(B_LAB, B_ROAD, z0=1.0, z1=1.1, pan=(0, -10))
def s_lab(ctx, t, lt):
    # in the lab: an angelic, squeaky-clean car with a halo
    lab_bg(ctx, t)
    glow(ctx, 540, 1100, 600, '#ffffff', 0.5)
    car(ctx, 540, 1360, 1.15, t, mood='innocent', wheel_spin=1.0)
    ctx.save()
    ctx.translate(560, 910 + 8 * math.sin(t * 3))
    ctx.scale(1, 0.3)
    ctx.arc(0, 0, 140, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(1, 0.85, 0.2, 1)
    ctx.set_line_width(18)
    ctx.stroke()
    px, py = tailpipe_xy(540, 1360, 1.15)
    puff_clean(ctx, px, py, t, seed=7)
    label_chip(ctx, 'IN THE LAB', 540, 330, lt, size=70, fg='#ffffff', bg='#2f9e44')
    tc = W_at('clean.')
    if t > tc - 0.1:
        pass_light(ctx, 540, 700, 1.0, t - tc + 0.1, txt='CLEAN!')


@shot(B_ROAD, B_TRIP, z0=1.25, z1=1.0, pan=(0, 14))
def s_road(ctx, t, lt):
    # on the road: the smirking car buries the highway in black smoke; meter smashes to 40X
    road_bg(ctx, t, sky=('#a8a6a0', '#4a4a52'), speed=1.5)
    cx = 640
    px, py = tailpipe_xy(cx, 1400, 1.1)
    tf = W_at('forty')
    big = 1.0 + (1.2 * ease(min(1, (t - tf) / 0.6)) if t > tf else 0)
    smoke(ctx, px, py, t, amt=min(1.4, 0.6 + lt / 1.2), seed=11, n=40, spread=1.2 * big, dark=0.08)
    car(ctx, cx, 1400, 1.1, t, mood='sly', wheel_spin=2.0)
    label_chip(ctx, 'ON THE ROAD', 540, 330, lt, size=70, fg='#ffffff', bg='#b3262d')
    if t > tf - 0.1:
        k = pop(t - tf + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 640)
        ctx.scale(k, k)
        rrect(ctx, -430, -150, 860, 300, 40)
        paint(ctx, '#000000', lw=0)
        text(ctx, 'UP TO 40X', 0, -40, 130, RED, lw=12)
        text(ctx, 'THE LEGAL LIMIT', 0, 80, 60, '#ffffff', lw=0)
        ctx.restore()
        # legal-limit bar vs 40x bar
        ctx.rectangle(110, 900, 40, 30)
        paint(ctx, '#2f9e44', lw=4)
        bw = 800 * ease(min(1, (t - tf) / 0.8))
        ctx.rectangle(110, 950, 40 + bw, 40)
        paint(ctx, '#e02424', lw=4)


@shot(B_TRIP, B_BUST, z0=1.0, z1=1.12, pan=(-20, 0))
def s_trip(ctx, t, lt):
    # heroes: grad students road-trip the car with a homemade exhaust lab strapped to the back
    road_bg(ctx, t, sky=('#ffd59a', '#5aa0e0'), speed=1.0)
    rr = random.Random(2)
    for i in range(4):  # passing road signs
        x = (W + 300) - ((t * 500 + i * 420) % (W + 600))
        rrect(ctx, x - 110, 880, 220, 110, 12)
        paint(ctx, '#2f7d4a', lw=5)
        text(ctx, ['SEATTLE', 'OREGON', 'ROAD TRIP', 'NO. CALIF'][i], x, 935, 34, '#ffffff', lw=0)
        ctx.rectangle(x - 6, 990, 12, 270)
        paint(ctx, '#777777', lw=0)
    cx = 600
    car(ctx, cx, 1400, 1.05, t, mood='shock' if t > W_at('measured') else 'sly', wheel_spin=1.5)
    # equipment box + hose from tailpipe
    px, py = tailpipe_xy(cx, 1400, 1.05)
    rrect(ctx, px - 40, py - 260, 230, 150, 16)
    paint(ctx, '#e3e6eb', lw=6)
    text(ctx, 'EXHAUST', px + 75, py - 210, 30, '#1d1d2b', lw=0)
    text(ctx, 'TESTER', px + 75, py - 170, 30, '#1d1d2b', lw=0)
    ctx.move_to(px - 10, py)
    ctx.curve_to(px - 70, py - 40, px - 60, py - 140, px - 40, py - 180)
    ctx.set_source_rgba(0.15, 0.15, 0.2, 1)
    ctx.set_line_width(14)
    ctx.stroke()
    smoke(ctx, px, py, t, amt=0.6, seed=12, n=14, spread=0.8)
    # three students in the windows (heads only)
    for i, (hx_, sk, hr) in enumerate(((470, 'light', 'short'), (560, 'tan', 'side'), (650, 'brown', 'bun'))):
        head(ctx, hx_, 1400 - 1.05 * 300 + 5 * math.sin(t * 6 + i), 40, t,
             {'skin': sk, 'hair': hr, 'mouth': 'o' if t > W_at('real') else 'smile', 'brow': 'up', 'seed': i + 1,
              'look': (1, 0)})
    label_chip(ctx, 'GRAD STUDENTS', 540, 330, lt, size=66, fg='#1d1d2b', bg=GOLD)
    label_chip(ctx, 'WEST VIRGINIA UNIVERSITY', 540, 450, lt - 0.3, size=40, fg='#ffffff', bg='#000000')
    tm = W_at('measured')
    if t > tm:
        k = pop(t - tm, 0.25)
        ctx.save()
        ctx.translate(540, 700)
        ctx.scale(k, k)
        rrect(ctx, -330, -110, 660, 220, 30)
        paint(ctx, '#0f1a10', lw=8)
        v = 35 * ease(min(1, (t - tm) / 1.0))
        text(ctx, 'REAL EXHAUST', 0, -50, 44, GREEN, lw=0)
        text(ctx, f'{v:.0f}X LIMIT', 0, 30, 90, RED, lw=0)
        ctx.restore()


@shot(B_BUST, B_GUILTY, z0=1.35, z1=1.05, pan=(0, -10))
def s_bust(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    police_lights(ctx, t, 0.7)
    car(ctx, 540, 1390, 1.2, t, mood='shock', wheel_spin=0.0)
    stamp(ctx, 'BUSTED', 540, 900, lt - 0.05, col='#e02424', size=170, rot=-0.12)


@shot(B_GUILTY, B_OPIN, z0=1.0, z1=1.12, pan=(0, -10))
def s_guilty(ctx, t, lt):
    # guilty plea: gavel slams, a U.S. penalty bill and cash pours
    vgrad(ctx, 0, 0, W, H, '#3a2617', '#120b06')
    rrect(ctx, 80, 1250, 920, 300, 20)
    paint(ctx, '#5a3a22', lw=8)
    tg = W_at('guilty')
    ang = -0.9 + 0.9 * ease(min(1, max(0, (t - tg + 0.25) / 0.25)))
    gavel(ctx, 700, 1150, 1.4, ang)
    if t > tg:
        stamp(ctx, 'GUILTY', 400, 1000, t - tg, col='#e02424', size=140, rot=-0.1)
    tp = W_at('paid')
    if t > tp - 0.1:
        money_rain(ctx, t, 26, 8, t0=tp - 0.1, speed=900)
        k = pop(t - tp + 0.1, 0.25)
        ctx.save()
        ctx.translate(540, 520)
        ctx.scale(k, k)
        rrect(ctx, -470, -150, 940, 300, 34)
        paint(ctx, '#000000', lw=0)
        text(ctx, 'U.S. PENALTY', 0, -80, 50, '#ffffff', lw=0)
        text(ctx, '$4,300,000,000', 0, 20, 104, GREEN, lw=10)
        text(ctx, 'TOTAL COST: $30B+', 0, 110, 46, GOLD, lw=0)
        ctx.restore()


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # opinion: the car in sunglasses passes a lie-detector test
    vgrad(ctx, 0, 0, W, H, '#1c2233', '#070910')
    rays(ctx, 540, 1200, t, col=(0.7, 0.8, 1), a=0.05, spd=0.3)
    car(ctx, 600, 1410, 0.9, t, mood='cool', wheel_spin=0.0)
    # polygraph strip
    rrect(ctx, 90, 680, 900, 260, 20)
    paint(ctx, '#f5f1e6', lw=8)
    ctx.move_to(110, 820)
    for i in range(80):
        x = 110 + i * 11
        ctx.line_to(x, 820 + 8 * math.sin(i * 0.9 + t * 8))
    ctx.set_source_rgba(0.1, 0.1, 0.5, 1)
    ctx.set_line_width(5)
    ctx.stroke()
    text(ctx, 'LIE DETECTOR', 540, 715, 40, '#55607a', lw=0)
    tl = W_at('liar')
    if t > tl:
        pass_light(ctx, 540, 1000, 0.6, t - tl, txt='TRUTHFUL!')
    label_chip(ctx, 'HONESTLY?', 540, 400, lt, size=80, fg='#1d1d2b', bg=GOLD)
    if t > W_at('better') - 0.1:
        label_chip(ctx, 'BETTER LIAR THAN MOST PEOPLE', 540, 560, t - W_at('better') + 0.1, size=44,
                   fg='#ffffff', bg='#b3262d')


@shot(B_TWIST, B_SHARE, z0=1.0, z1=1.14, pan=(0, 10))
def s_twist(ctx, t, lt):
    # SCREENSHOT MOMENT / twist: a giant $30B tower of cash vs a tiny $70K clipboard on a seesaw; the tiny one wins
    vgrad(ctx, 0, 0, W, H, '#1a1406', '#060402')
    rays(ctx, 540, 1300, t, col=(1, 0.85, 0.4), a=0.06)
    t30 = W_at('thirty-billion-dollar', 2)
    t70 = W_at('seventy-thousand-dollar')
    ts = W_at('study.')
    tilt = 0.0
    if t > ts - 0.1:
        tilt = 0.28 * back_out(min(1, (t - ts + 0.1) / 0.4))   # tips toward the tiny study
    # fulcrum
    ctx.move_to(540, 1250)
    ctx.line_to(460, 1400)
    ctx.line_to(620, 1400)
    ctx.close_path()
    paint(ctx, '#6b7385', lw=8)
    ctx.save()
    ctx.translate(540, 1250)
    ctx.rotate(tilt)
    rrect(ctx, -470, -22, 940, 44, 16)
    paint(ctx, '#8b5a2b', lw=7)
    # left: giant cash tower ($30B lie)
    if t > t30 - 0.1:
        k = pop(t - t30 + 0.1, 0.3)
        for i in range(int(7 * k)):
            rrect(ctx, -420, -80 - i * 62, 280, 58, 8)
            paint(ctx, '#3d8b4f', lw=5)
        ctx.save()
        ctx.translate(-280, -560)
        ctx.rotate(-tilt)
        text(ctx, '$30,000,000,000', 0, 0, 52, GREEN, lw=10)
        text(ctx, 'THE LIE', 0, 60, 44, '#ffffff', lw=8)
        ctx.restore()
    # right: tiny clipboard ($70K study)
    if t > t70 - 0.1:
        k = pop(t - t70 + 0.1, 0.3)
        ctx.save()
        ctx.translate(330, -110)
        ctx.rotate(-tilt)
        ctx.scale(k, k)
        rrect(ctx, -70, -90, 140, 180, 12)
        paint(ctx, '#c79a5b', lw=6)
        rrect(ctx, -55, -70, 110, 150, 6)
        paint(ctx, '#ffffff', lw=0)
        for j in range(4):
            ctx.rectangle(-40, -40 + j * 30, 80, 8)
            ctx.set_source_rgba(0.5, 0.55, 0.65, 1)
            ctx.fill()
        text(ctx, '$70,000', 0, -150, 56, GOLD, lw=10)
        text(ctx, 'THE STUDY', 0, -95, 36, '#ffffff', lw=8)
        ctx.restore()
    ctx.restore()
    if t < ts:
        label_chip(ctx, 'THE TWIST', 540, 330, lt, size=80, fg='#ffffff', bg='#b3262d')
    if t > ts:
        stamp(ctx, 'CAUGHT', 540, 420, t - ts, col='#e02424', size=150, rot=-0.1)


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#14202e', '#060a10')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    # diesel pump nozzle icon
    rrect(ctx, -110, -390, 220, 300, 24)
    paint(ctx, '#1f9e5a', lw=6)
    rrect(ctx, -70, -350, 140, 90, 10)
    paint(ctx, '#0b1a10', lw=0)
    text(ctx, 'DIESEL', 0, -305, 36, GREEN, lw=0)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -210, 40, 420, 170, 26)
    paint(ctx, '#2f5d9e', lw=0)
    text(ctx, 'Friend who swears', 0, 95, 36, '#ffffff')
    text(ctx, 'by diesel', 0, 155, 36, '#ffffff')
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
    vgrad(ctx, 0, 0, W, H, '#2a1206', '#4a2208')
    glow(ctx, 540, 900, 600, '#ff9a3c', 0.22)
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    rrect(ctx, -440, -300, 880, 600, 36)
    paint(ctx, '#f2c94c', lw=8)
    rrect(ctx, -440, -360, 320, 90, 20)
    paint(ctx, '#f2c94c', lw=8)
    text(ctx, 'NEXT FILE', 0, -190, 84, '#1d1d2b')
    text(ctx, 'She stole $1.5 MILLION...', 0, -50, 52, '#1d1d2b')
    text(ctx, 'in CHICKEN WINGS', 0, 90, 64, '#b3262d')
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
    text(ctx, 'CASE FILE #015', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    road_bg(ctx, 0.0, sky=('#ff9a5a', '#5b3a6b'))
    ctx.rectangle(0, 0, W, H)
    ctx.set_source_rgba(0, 0, 0, 0.25)
    ctx.fill()
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #015', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $30 BILLION', 540, 540, 110, '#ffd23f', lw=16)
    text(ctx, 'VOLKSWAGEN', 540, 670, 100, '#ffffff', lw=16)
    text(ctx, 'DIESEL SCAM', 540, 790, 84, '#ffffff', lw=14)
    px, py = tailpipe_xy(620, 1400, 1.0)
    smoke(ctx, px, py, 0.55, amt=1.0, seed=3, n=34, spread=1.0)
    car(ctx, 620, 1400, 1.0, 0.0, mood='sly', wheel_spin=0.0)
    stamp(ctx, 'RIGGED', 760, 1000, 1.0, size=120, rot=-0.12)
    rrect(ctx, 90, 1560, 900, 110, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'Caught by a $70,000 study.', 540, 1615, 52, '#ffffff', lw=0)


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


HITS = [T_REVEAL, W_at('million'), W_at('test.'), W_at('tested.'), W_at('clean.'), W_at('forty'),
        W_at('measured'), W_at('Busted.'), W_at('guilty'), W_at('liar'), W_at('study.')]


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

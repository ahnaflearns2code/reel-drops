"""Case Files #013 - Fyre Festival ($12,000 tickets, a cheese sandwich in a foam box). Renders video (no audio)."""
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

KEY = {'paid', 'thousands...', 'cheese', 'sandwich.', 'investors', 'twenty-four', 'million', 'dollars!', 'Billy',
       'McFarland', 'luxury', 'island', 'Private', 'jets.', 'Yachts.', 'Supermodels', 'orange', 'square.',
       'disaster-relief', 'tents.', 'dinner', 'foam', 'box.', 'canceled.', 'guilty', 'fraud.', 'Six', 'years',
       'prison.', 'sandwich', 'honest', 'twist:', 'bail,', 'fake', 'tickets...', 'Met', 'Gala.', 'years.', 'Fair?',
       'Comment', 'friend', 'influencer.'}

ORANGE = '#ff7a1a'
FYRE = '#ff5a1f'
GOLD = '#ffd23f'
BILLY = dict(skin='light', hair='short', hair_col='#5a3b22', shirt='#1f2a44', pants='#2a2f45', seed=6)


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


# ---------------------------------------------------------------- props
def sandwich_box(ctx, x, y, s, lid=1.0, t=0.0, droop=1.0):
    """Styrofoam clamshell with a sad cheese sandwich + a bit of salad. Center of the base at (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # lid (hinged at back edge, y=-120)
    ctx.save()
    ctx.translate(0, -120)
    ctx.scale(1, -0.15 - 0.85 * lid if lid > 0 else 1)
    rrect(ctx, -330, -10, 660, 230, 40)
    paint(ctx, '#f4f1ea', lw=7)
    rrect(ctx, -290, 20, 580, 170, 30)
    paint(ctx, '#e6e1d6', lw=0)
    ctx.restore()
    # base
    ctx.move_to(-360, -120)
    ctx.line_to(360, -120)
    ctx.line_to(320, 110)
    ctx.line_to(-320, 110)
    ctx.close_path()
    paint(ctx, '#f7f4ee', lw=7)
    ctx.move_to(-320, -100)
    ctx.line_to(320, -100)
    ctx.line_to(290, 80)
    ctx.line_to(-290, 80)
    ctx.close_path()
    paint(ctx, '#e9e4d9', lw=0)
    # salad
    rr = random.Random(2)
    for i in range(9):
        ctx.save()
        ctx.translate(170 + rr.uniform(-80, 80), -40 + rr.uniform(-40, 50))
        ctx.rotate(rr.uniform(0, 3))
        ctx.scale(1, 0.55)
        ctx.arc(0, 0, rr.uniform(30, 50), 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, ['#7cb342', '#9ccc65', '#558b2f'][i % 3], lw=3)
    # bread bottom
    rrect(ctx, -270, -60, 330, 120, 40)
    paint(ctx, '#e8c48a', lw=6)
    rrect(ctx, -255, -50, 300, 95, 34)
    paint(ctx, '#f5deb0', lw=0)
    # cheese slice (droops over the edge)
    dr = 30 * droop + 6 * math.sin(t * 2)
    ctx.move_to(-280, -70)
    ctx.line_to(70, -78)
    ctx.line_to(80, -20 + dr)
    ctx.curve_to(40, 30 + dr, 10, 10 + dr, -20, -10)
    ctx.line_to(-290, -12)
    ctx.close_path()
    paint(ctx, '#ffcf3a', lw=5)
    # bread top, slightly askew
    ctx.save()
    ctx.translate(-105, -95)
    ctx.rotate(-0.06)
    rrect(ctx, -175, -55, 340, 110, 44)
    paint(ctx, '#d9a861', lw=6)
    rrect(ctx, -160, -45, 310, 80, 36)
    paint(ctx, '#e8c48a', lw=0)
    ctx.restore()
    ctx.restore()


def fly(ctx, x, y, t, seed):
    rr = random.Random(seed)
    cx = x + 80 * math.sin(t * rr.uniform(3, 5) + seed)
    cy = y + 50 * math.cos(t * rr.uniform(4, 6) + seed)
    ctx.arc(cx, cy, 9, 0, 2 * math.pi)
    paint(ctx, '#1a1a1a', lw=0)
    for sx in (-1, 1):
        ctx.save()
        ctx.translate(cx + sx * 10, cy - 8)
        ctx.scale(1, 0.5 + 0.5 * abs(math.sin(t * 40 + sx)))
        ctx.arc(0, 0, 10, 0, 2 * math.pi)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.6)
        ctx.fill()


def price_tag(ctx, x, y, s, label, t, col=GOLD):
    sw = 0.22 * math.sin(t * 4.5)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.scale(s, s)
    ctx.move_to(0, 0)
    ctx.line_to(0, 110)
    ctx.set_source_rgba(1, 1, 1, 0.85)
    ctx.set_line_width(5)
    ctx.stroke()
    w = text_w(ctx, label, 78) + 70
    rrect(ctx, -w / 2, 110, w, 130, 18)
    paint(ctx, col, lw=6)
    ctx.arc(-w / 2 + 30, 175, 12, 0, 2 * math.pi)
    paint(ctx, '#1d1d2b', lw=0)
    text(ctx, label, 15, 175, 78, '#1d1d2b', lw=0)
    ctx.restore()


def tent(ctx, x, y, s, sag=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-170, 0)
    ctx.line_to(0, -190 + sag)
    ctx.line_to(170, 0)
    ctx.close_path()
    paint(ctx, '#e9eef2', lw=6)
    ctx.move_to(0, -190 + sag)
    ctx.line_to(-40, 0)
    ctx.line_to(40, 0)
    ctx.close_path()
    paint(ctx, '#9aa6b2', lw=4)
    ctx.restore()


def jet(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.move_to(-260, 0)
    ctx.curve_to(-260, -50, 200, -55, 270, 0)
    ctx.curve_to(200, 45, -260, 45, -260, 0)
    paint(ctx, '#f4f6fa', lw=7)
    ctx.move_to(-40, 10)
    ctx.line_to(-150, 150)
    ctx.line_to(-90, 150)
    ctx.line_to(40, 15)
    ctx.close_path()
    paint(ctx, '#d6dbe4', lw=6)
    ctx.move_to(-200, -20)
    ctx.line_to(-260, -120)
    ctx.line_to(-215, -120)
    ctx.line_to(-150, -25)
    ctx.close_path()
    paint(ctx, FYRE, lw=6)
    for i in range(5):
        ctx.arc(-60 + i * 50, -12, 11, 0, 2 * math.pi)
        paint(ctx, '#2b3a55', lw=0)
    ctx.restore()


def yacht(ctx, x, y, s, t):
    ctx.save()
    ctx.translate(x, y + 8 * math.sin(t * 2))
    ctx.rotate(0.03 * math.sin(t * 1.7))
    ctx.scale(s, s)
    ctx.move_to(-330, 0)
    ctx.line_to(330, 0)
    ctx.line_to(260, 110)
    ctx.line_to(-280, 110)
    ctx.close_path()
    paint(ctx, '#ffffff', lw=7)
    rrect(ctx, -200, -110, 330, 110, 20)
    paint(ctx, '#f1f3f7', lw=6)
    rrect(ctx, -140, -190, 200, 80, 16)
    paint(ctx, '#f1f3f7', lw=6)
    for i in range(4):
        rrect(ctx, -180 + i * 75, -85, 55, 40, 8)
        paint(ctx, '#2b3a55', lw=0)
    ctx.rectangle(-280, 40, 540, 14)
    paint(ctx, '#1f2a44', lw=0)
    ctx.restore()


def mini_phone(ctx, x, y, s, inner='square', rot=0.0, likes=0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -110, -200, 220, 400, 34)
    paint(ctx, '#15151c', lw=6)
    rrect(ctx, -96, -180, 192, 360, 22)
    paint(ctx, '#ffffff', lw=0)
    if inner == 'square':
        ctx.rectangle(-90, -120, 180, 180)
        paint(ctx, ORANGE, lw=0)
    ctx.arc(-60, -150, 16, 0, 2 * math.pi)
    paint(ctx, '#c9cfd8', lw=0)
    rrect(ctx, -35, -158, 100, 14, 7)
    paint(ctx, '#c9cfd8', lw=0)
    heart(ctx, -60, 110, 22, '#e02424')
    if likes:
        text(ctx, f'{likes:,}', 20, 110, 30, '#1d1d2b', lw=0)
    ctx.restore()


def heart(ctx, x, y, r, col):
    ctx.move_to(x, y + r * 0.9)
    ctx.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.4, x, y - r * 0.5)
    ctx.curve_to(x + r * 0.6, y - r * 1.4, x + r * 1.6, y - r * 0.2, x, y + r * 0.9)
    paint(ctx, col, lw=0)


def ticket(ctx, x, y, s, line1, line2='VIP', rot=0.0, col=GOLD):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -230, -100, 460, 200, 20)
    paint(ctx, col, lw=6)
    for sy in (-1, 1):
        ctx.arc(-230, 0, 26, -math.pi / 2, math.pi / 2)
        paint(ctx, '#1d1d2b', lw=0)
        ctx.arc(230, 0, 26, math.pi / 2, 3 * math.pi / 2)
        paint(ctx, '#1d1d2b', lw=0)
    ctx.move_to(120, -90)
    ctx.line_to(120, 90)
    ctx.set_dash([10, 10])
    ctx.set_source_rgba(0.1, 0.1, 0.15, 0.6)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.set_dash([])
    text(ctx, line1, -50, -20, 52, '#1d1d2b', lw=0)
    text(ctx, line2, -50, 45, 34, '#7a2b00', lw=0)
    text(ctx, 'ADMIT', 175, 0, 26, '#1d1d2b', lw=0)
    ctx.restore()


def flames(ctx, cx, base_y, w, h, t, seed=1):
    rr = random.Random(seed)
    for layer, (col, sc) in enumerate((('#ff3b1f', 1.0), ('#ff8a1f', 0.75), ('#ffd23f', 0.5))):
        n = 9
        ctx.move_to(cx - w / 2 * sc, base_y)
        for i in range(n + 1):
            fx = cx - w / 2 * sc + w * sc * i / n
            fh = h * sc * (0.55 + 0.45 * abs(math.sin(t * rr.uniform(5, 9) + i * 1.7 + layer)))
            if i % 2 == 0:
                ctx.line_to(fx, base_y - fh)
            else:
                ctx.line_to(fx, base_y - fh * 0.55)
        ctx.line_to(cx + w / 2 * sc, base_y)
        ctx.close_path()
        paint(ctx, col, lw=0)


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


def billy(ctx, x, y, s, t, **kw):
    o = dict(BILLY)
    o.update(kw)
    char(ctx, x, y, s, t, **o)


def sea_sunset(ctx, t, horizon=1150):
    vgrad(ctx, 0, 0, W, horizon, '#ff9a3c', '#ff5a7a')
    glow(ctx, 540, horizon - 40, 420, '#fff1a8', 0.6)
    ctx.arc(540, horizon, 190, math.pi, 2 * math.pi)
    paint(ctx, '#ffe07a', lw=0)
    vgrad(ctx, 0, horizon, W, H - horizon, '#1f8fb3', '#0b3d5c')
    for i in range(10):
        yy = horizon + 30 + i * 70
        off = (t * 60 + i * 37) % 200
        for k in range(-1, 7):
            ctx.move_to(k * 200 + off - 60, yy)
            ctx.line_to(k * 200 + off + 40, yy)
        ctx.set_source_rgba(1, 1, 1, 0.18)
        ctx.set_line_width(5)
        ctx.stroke()


# ---------------------------------------------------------------- beats
B_JOLT = W_at('investors') - 0.12
B_PITCH = W_at('Billy') - 0.06
B_PROM = W_at('Private') - 0.06
B_SQUARE = W_at('Supermodels') - 0.06
B_LAND = W_at('Guests') - 0.06
B_DINNER = W_at('And', 2) - 0.06
B_CANCEL = W_at('The') - 0.06
B_GUILTY = W_at('He') - 0.06
B_OPIN = W_at('Honestly?') - 0.2
B_TWIST = W_at('But') - 0.1
B_ASK = W_at('Six', 2) - 0.04
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_JOLT, z0=1.16, z1=1.0, pan=(0, -16), punch=False)
def s_hook(ctx, t, lt):
    # signature opener: a luxury gold ticket bursts... into a styrofoam box that snaps open on a sad cheese sandwich
    vgrad(ctx, 0, 0, W, H, '#2b1a3d', '#0c0814')
    rays(ctx, 540, 1180, t, col=(1, 0.85, 0.4), a=0.07)
    glow(ctx, 540, 1180, 700, GOLD, 0.3)
    # gold VIP ticket flies past and away in the first beat
    if t < 0.9:
        ticket(ctx, 540 + 900 * ease(t / 0.9), 1100 - 300 * t, 1.5 - 0.6 * t, 'LUXURY FEST', 'VIP $12,000',
               rot=0.2 + t)
    lid = min(1.0, 0.35 + t / 0.5)
    k = 0.75 + 0.25 * pop(t, 0.3)
    ctx.save()
    ctx.translate(540, 1250)
    ctx.scale(max(0.01, k), max(0.01, k))
    sandwich_box(ctx, 0, 0, 1.25, lid=lid, t=t, droop=min(1, t / 1.5))
    ctx.restore()
    for i in range(3):
        fly(ctx, 380 + i * 160, 1000 - i * 40, t, i + 1)
    price_tag(ctx, 790, 860, 0.95, '$12,000', t)
    rrect(ctx, 50, 270, 980, 340, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'THEY PAID UP TO', 540, 345, 70, '#ffffff', lw=10)
    text(ctx, '$12,000', 540, 445, 104, '#7CFC8A', lw=10)
    text(ctx, 'FOR A CHEESE SANDWICH', 540, 545, 62, GOLD, lw=10)
    tc = W_at('cheese')
    if t > tc:
        stamp(ctx, 'DINNER', 280, 870, t - tc, col='#e02424', size=110, rot=-0.15)


@shot(B_JOLT, B_PITCH, z0=1.3, z1=1.02, pan=(0, -18))
def s_jolt(ctx, t, lt):
    # second jolt: investors' cash pours into a giant FYRE bonfire, counter races to $24M
    vgrad(ctx, 0, 0, W, H, '#3a0b05', '#0b0302')
    st = W_at('million')
    rays(ctx, 540, 1300, lt, col=(1, 0.6, 0.2), a=0.08)
    glow(ctx, 540, 1400, 700, FYRE, 0.55)
    flames(ctx, 540, 1720, 1000, 560 + 80 * math.sin(t * 3), t)
    rr = random.Random(9)
    for i in range(26):
        d0 = rr.uniform(0, 2.4)
        l2 = lt - d0
        if l2 < 0:
            continue
        ph = (l2 * rr.uniform(0.8, 1.3)) % 1.2
        x0 = rr.choice([-80, 1160])
        xx = x0 + (540 + rr.uniform(-300, 300) - x0) * min(1, ph / 0.9)
        yy = 800 + rr.uniform(-150, 150) + 600 * (ph / 1.2) ** 2
        if yy < 1500:
            cash(ctx, xx, yy, 0.9, rot=ph * 6 + i)
    # burning embers
    for i in range(30):
        ph = (t * rr.uniform(0.4, 0.9) + rr.random()) % 1
        ctx.arc(540 + rr.uniform(-450, 450), 1600 - ph * 900, 7 * (1 - ph) + 2, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.7 * (1 - ph) + 0.2, 0.1, 0.9 * (1 - ph))
        ctx.fill()
    text(ctx, 'FYRE', 540, 1600, 150, '#ffffff', lw=14)
    if t > st:
        glow(ctx, 540, 900, 700, '#ffffff', 0.8 * max(0, 1 - (t - st) * 3))
    v = int(24_000_000 * ease(min(1, max(0, t - B_JOLT) / (W_at('dollars!') + 0.1 - B_JOLT))))
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 520)
    bump = 0.14 * max(0, 1 - (t - st) * 4) if t > st else 0
    ctx.scale(k * (1 + bump), k)
    rrect(ctx, -500, -170, 1000, 330, 40)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'INVESTORS LOST', 0, -95, 56, '#ffffff', lw=0)
    text(ctx, f'${v:,}', 0, 20, 124, '#ff5c5c', lw=12)
    text(ctx, 'UP IN FLAMES', 0, 120, 50, GOLD, lw=0)
    ctx.restore()


@shot(B_PITCH, B_PROM, z0=1.2, z1=1.0, pan=(0, 16))
def s_pitch(ctx, t, lt):
    # character treatment: the salesman on a yacht deck at golden hour, low angle, sunglasses up, grin
    sea_sunset(ctx, t, horizon=1050)
    glow(ctx, 540, 900, 520, '#fff1a8', 0.35)
    # deck rail
    ctx.rectangle(0, 1500, W, 420)
    paint(ctx, '#c08a50', lw=0)
    for i in range(12):
        ctx.rectangle(i * 95, 1500, 6, 420)
        ctx.set_source_rgba(0, 0, 0, 0.2)
        ctx.fill()
    ctx.rectangle(0, 1380, W, 16)
    paint(ctx, '#ffffff', lw=4)
    # rim light behind him
    glow(ctx, 540, 1050, 420, '#ffd59a', 0.55)
    billy(ctx, 540, 1720, 1.55, t, pose='give', give_side=1, mouth='grin', brow='sly', look=(1, 0), shades=False)
    # poster he's selling
    k = pop(lt - 0.6, 0.3)
    if k > 0:
        ctx.save()
        ctx.translate(820, 1080)
        ctx.rotate(0.08)
        ctx.scale(k, k)
        rrect(ctx, -190, -240, 380, 420, 20)
        paint(ctx, ORANGE, lw=7)
        text(ctx, 'LUXURY', 0, -170, 52, '#ffffff', lw=0)
        text(ctx, 'ISLAND', 0, -115, 52, '#ffffff', lw=0)
        text(ctx, 'FESTIVAL', 0, -60, 52, '#ffffff', lw=0)
        ctx.arc(0, 70, 80, math.pi, 2 * math.pi)
        paint(ctx, '#ffe07a', lw=0)
        ctx.rectangle(-170, 70, 340, 90)
        paint(ctx, '#1f8fb3', lw=0)
        ctx.restore()
    label_chip(ctx, 'BILLY McFARLAND', 540, 300, lt - 0.1, size=64, fg='#ffffff', bg='#1f2a44')
    label_chip(ctx, 'THE ORGANIZER', 540, 420, lt - 0.35, size=44, fg=GOLD, bg='#000000')


@shot(B_PROM, B_SQUARE, z0=1.0, z1=1.12, pan=(0, -12))
def s_promises(ctx, t, lt):
    # the pitch: jets and yachts
    sea_sunset(ctx, t, horizon=1250)
    tj = lt
    jet(ctx, -300 + tj * 700, 650 - tj * 90, 1.1, rot=-0.12)
    ty = W_at('Yachts.')
    if t > ty - 0.3:
        yy = pop(t - ty + 0.3, 0.4)
        yacht(ctx, 540, 1330 + 300 * (1 - yy), 1.25, t)
    for i, (s, w) in enumerate((('PRIVATE JETS', 'Private'), ('YACHTS', 'Yachts.'))):
        tw = W_at(w)
        if t > tw - 0.05:
            k = pop(t - tw + 0.05, 0.25)
            ctx.save()
            ctx.translate(540, 300 + i * 150)
            ctx.scale(k, k)
            wdt = text_w(ctx, s, 80) + 160
            rrect(ctx, -wdt / 2, -65, wdt, 130, 30)
            paint(ctx, '#000000', lw=0)
            text(ctx, s, 40, 0, 80, '#ffffff', lw=0)
            ctx.arc(-wdt / 2 + 70, 0, 38, 0, 2 * math.pi)
            paint(ctx, '#2f9e44', lw=0)
            ctx.move_to(-wdt / 2 + 50, 2)
            ctx.line_to(-wdt / 2 + 66, 20)
            ctx.line_to(-wdt / 2 + 92, -18)
            ctx.set_source_rgba(1, 1, 1, 1)
            ctx.set_line_width(9)
            ctx.stroke()
            ctx.restore()


@shot(B_SQUARE, B_LAND, z0=1.25, z1=1.0, pan=(0, -10))
def s_square(ctx, t, lt):
    # the ad: an orange square multiplies across a wall of phones, likes exploding
    vgrad(ctx, 0, 0, W, H, '#2a1208', '#0d0604')
    glow(ctx, 540, 1000, 800, ORANGE, 0.35)
    n = min(12, 1 + int(lt * 6))
    pos = [(540, 1000)]
    rr = random.Random(4)
    for i in range(11):
        pos.append((rr.uniform(130, 950), rr.uniform(700, 1700)))
    for i in range(n - 1, -1, -1):
        x, y = pos[i]
        s = 1.6 if i == 0 else 0.75
        mini_phone(ctx, x, y, s * pop(lt - i * 0.16, 0.25), rot=(rr.uniform(-0.2, 0.2) if i else 0.0),
                   likes=int(400000 * ease(min(1, lt / 2.4))) if i == 0 else 0)
    for i in range(16):
        ph = (lt * 0.9 + i * 0.13) % 1
        heart(ctx, 540 + 420 * math.sin(i * 2.3), 1500 - ph * 900, 26 * (1 - ph) + 8, '#ff3b5c')
    k = pop(lt - 0.05, 0.25)
    ctx.save()
    ctx.translate(540, 360)
    ctx.scale(k, k)
    rrect(ctx, -470, -120, 940, 240, 30)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'SUPERMODELS POSTED', 0, -45, 60, '#ffffff', lw=0)
    text(ctx, 'ONE ORANGE SQUARE', 0, 50, 66, ORANGE, lw=0)
    ctx.restore()


@shot(B_LAND, B_DINNER, z0=1.0, z1=1.15, pan=(0, -14))
def s_land(ctx, t, lt):
    # expectation vs reality: the poster villa tears away to rows of white relief tents in the rain
    tr = W_at('disaster-relief') - 0.1
    vgrad(ctx, 0, 0, W, H, '#5b6b7a', '#2a333d')
    # rows of tents (back to front)
    ctx.rectangle(0, 980, W, 940)
    paint(ctx, '#6b6250', lw=0)
    for row in range(4):
        sc = 0.45 + row * 0.25
        y = 1020 + row * 210
        n = 5 - row // 2
        for i in range(n):
            x = (i + 0.5) * W / n + (row % 2) * 60 - 30
            tent(ctx, x, y, sc, sag=18 * math.sin(t * 2 + i + row))
    # rain
    rr = random.Random(7)
    for i in range(70):
        x = rr.uniform(0, W)
        y = (rr.uniform(0, H) + t * 1600) % H
        ctx.move_to(x, y)
        ctx.line_to(x - 12, y + 50)
    ctx.set_source_rgba(0.85, 0.9, 1, 0.35)
    ctx.set_line_width(3)
    ctx.stroke()
    # luxury poster tearing away before the reveal
    if t < tr + 0.5:
        p = max(0, (t - tr) / 0.5)
        ctx.save()
        ctx.translate(540 - 1300 * ease(p), 960)
        ctx.rotate(-0.5 * p)
        ctx.rectangle(-540, -960, W, H)
        ctx.clip()
        sea_sunset(ctx, t, horizon=1100)
        yacht(ctx, 540, 1250, 1.1, t)
        text(ctx, 'WHAT THEY EXPECTED', 0 + 540, 720, 64, '#ffffff', lw=10)
        ctx.restore()
        if t < tr:
            jet(ctx, -200 + lt * 700, 500 + lt * 120, 0.9, rot=0.18)
    if t > tr:
        k = pop(t - tr, 0.25)
        ctx.save()
        ctx.translate(540, 420)
        ctx.scale(k, k)
        rrect(ctx, -440, -110, 880, 220, 30)
        paint(ctx, '#000000', lw=0)
        text(ctx, 'WHAT THEY GOT', 0, -40, 56, '#ffffff', lw=0)
        text(ctx, 'RELIEF TENTS', 0, 45, 84, '#ff5c5c', lw=0)
        ctx.restore()
        stamp(ctx, 'LUXURY?', 760, 760, t - tr - 0.35, col='#e02424', size=96, rot=0.12)


@shot(B_DINNER, B_CANCEL, z0=1.35, z1=1.05, pan=(0, -20))
def s_dinner(ctx, t, lt):
    # screenshot moment: the sandwich, huge, under a gold spotlight, with the price next to it
    vgrad(ctx, 0, 0, W, H, '#1a1a24', '#07070b')
    rays(ctx, 540, 1150, t, col=(1, 0.95, 0.6), a=0.05, spd=0.2)
    glow(ctx, 540, 1150, 650, GOLD, 0.35)
    sandwich_box(ctx, 540, 1200, 1.4, lid=1.0, t=t, droop=1.0)
    for i in range(4):
        fly(ctx, 300 + i * 150, 930 - (i % 2) * 60, t, i + 11)
    tf = W_at('foam')
    if t > tf - 0.1:
        label_chip(ctx, 'FOAM BOX', 260, 1560, t - tf + 0.1, size=60, fg='#1d1d2b', bg='#f4f1ea')
    k = pop(lt, 0.25)
    ctx.save()
    ctx.translate(540, 400)
    ctx.scale(k, k)
    rrect(ctx, -460, -150, 920, 300, 34)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'THE $12,000 DINNER', 0, -55, 72, GOLD, lw=0)
    text(ctx, 'bread · cheese · salad', 0, 55, 54, '#ffffff', lw=0)
    ctx.restore()


@shot(B_CANCEL, B_GUILTY, z0=1.0, z1=1.12, pan=(0, 12))
def s_cancel(ctx, t, lt):
    # festival gate sign swings, CANCELED slams; guests run for the airport
    vgrad(ctx, 0, 0, W, H, '#3a4a5a', '#12181f')
    ctx.rectangle(0, 1450, W, 470)
    paint(ctx, '#c9b48a', lw=0)
    for x in (170, 910):
        ctx.rectangle(x - 25, 520, 50, 940)
        paint(ctx, '#7a5230', lw=6)
    sw = 0.08 * math.sin(t * 5)
    ctx.save()
    ctx.translate(540, 560)
    ctx.rotate(sw)
    rrect(ctx, -420, 0, 840, 230, 24)
    paint(ctx, ORANGE, lw=8)
    text(ctx, 'LUXURY FESTIVAL', 0, 115, 76, '#ffffff', lw=8)
    ctx.restore()
    rr = random.Random(12)
    for i in range(7):
        ph = (lt * 0.7 + i * 0.14)
        x = 120 + ph * 700 + i * 40
        if x < 1200:
            char(ctx, x, 1650 + (i % 3) * 60, 0.42, t * 3, skin=['light', 'tan', 'brown', 'pale'][i % 4],
                 hair=['short', 'bun', 'side', 'short'][i % 4], shirt=['#e0563f', '#3d6bd6', '#f2c94c', '#2f9e44'][i % 4],
                 pose='up', mouth='o', brow='up', seed=i + 2, look=(1, 0))
    label_chip(ctx, 'TO THE AIRPORT', 740, 1360, lt - 0.5, size=52, fg='#ffffff', bg='#1f2a44')
    tc = W_at('canceled.')
    if t > tc - 0.05:
        stamp(ctx, 'CANCELED', 540, 1000, t - tc + 0.05, col='#e02424', size=150, rot=-0.14)


@shot(B_GUILTY, B_OPIN, z0=1.15, z1=1.0, pan=(0, 15))
def s_guilty(ctx, t, lt):
    # GUILTY to fraud -> six-year prison calendar slams
    vgrad(ctx, 0, 0, W, H, '#2a1d14', '#0c0806')
    tsx = W_at('Six') - 0.05
    if t < tsx:
        tg = W_at('guilty')
        ang = -0.9 + 0.9 * ease(min(1, max(0, (t - tg + 0.25) / 0.25)))
        gavel(ctx, 620, 1050, 1.3, ang)
        rrect(ctx, 300, 1290, 480, 70, 20)
        paint(ctx, '#5a3a22', lw=6)
        billy(ctx, 250, 1750, 0.95, t, pose='down', mouth='frown', brow='sad', look=(1, 0))
        if t > tg:
            stamp(ctx, 'GUILTY', 600, 650, t - tg, col='#e02424', size=150, rot=-0.12)
        tfr = W_at('fraud.')
        if t > tfr:
            label_chip(ctx, 'WIRE FRAUD', 600, 820, t - tfr, size=60, fg='#ffffff', bg='#b3262d')
    else:
        l2 = t - tsx
        k = pop(l2, 0.3)
        calendar(ctx, 540, 1000, 1.6 * k, 6, rot=-0.05)
        for i in range(8):
            x = 60 + i * 140
            rrect(ctx, x, 0, 34, H, 14)
            ctx.set_source_rgba(0.55, 0.58, 0.65, min(1, l2 * 3) * 0.9)
            ctx.fill()


@shot(B_OPIN, B_TWIST, z0=1.12, z1=1.0, pan=(0, -12))
def s_opin(ctx, t, lt):
    # opinion: the sandwich wins a trophy for honesty
    vgrad(ctx, 0, 0, W, H, '#1c2a1a', '#070b06')
    rays(ctx, 540, 1100, t, col=(1, 0.95, 0.6), a=0.07, spd=0.3)
    glow(ctx, 540, 1100, 600, GOLD, 0.4)
    # podium
    rrect(ctx, 260, 1380, 560, 300, 16)
    paint(ctx, '#d4a017', lw=8)
    text(ctx, '1', 540, 1530, 160, '#ffffff', lw=12)
    sandwich_box(ctx, 540, 1250, 0.85, lid=1.0, t=t)
    # ribbon medal
    th = W_at('honest')
    if t > th - 0.15:
        k = pop(t - th + 0.15, 0.3)
        ctx.save()
        ctx.translate(820, 1050)
        ctx.scale(k, k)
        ctx.move_to(-40, -160)
        ctx.line_to(-10, -20)
        ctx.line_to(20, -160)
        paint(ctx, '#3d6bd6', lw=5)
        ctx.arc(-10, 30, 80, 0, 2 * math.pi)
        paint(ctx, GOLD, lw=7)
        text(ctx, 'No.1', -10, 30, 44, '#7a5200', lw=0)
        ctx.restore()
    k = pop(lt - 0.1, 0.25)
    ctx.save()
    ctx.translate(540, 420)
    ctx.scale(k, k)
    rrect(ctx, -470, -130, 940, 260, 34)
    paint(ctx, '#000000', lw=0)
    text(ctx, 'MOST HONEST', 0, -45, 92, GOLD, lw=0)
    text(ctx, 'THING THERE', 0, 60, 70, '#ffffff', lw=0)
    ctx.restore()


@shot(B_TWIST, B_ASK, z0=1.0, z1=1.14, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist: out on bail he sells fake VIP tickets from a laptop - the tickets crumble into FAKE, then a red carpet
    tb = W_at('bail,')
    tf = W_at('fake')
    tm = W_at('Met')
    vgrad(ctx, 0, 0, W, H, '#1b1030', '#07040e')
    glow(ctx, 540, 1250, 520, '#7f5cff', 0.4)
    if t < tm - 0.1:
        rrect(ctx, 250, 1000, 580, 360, 20)
        paint(ctx, '#2b2b35', lw=7)
        rrect(ctx, 280, 1030, 520, 300, 10)
        paint(ctx, '#ff7a1a', lw=0)
        text(ctx, 'VIP ACCESS', 540, 1180, 70, '#ffffff', lw=0)
        rrect(ctx, 200, 1360, 680, 40, 12)
        paint(ctx, '#3a3a45', lw=6)
        billy(ctx, 540, 1820, 1.05, t, pose='down', mouth='smirk', brow='sly', look=(0, 1))
        rr = random.Random(21)
        names = ['MET GALA', 'SUPER BOWL', 'COACHELLA', 'GRAMMYS', 'BURNING MAN']
        for i in range(10):
            d0 = 0.15 * i
            l2 = lt - d0
            if l2 < 0:
                continue
            ang = rr.uniform(-2.6, -0.5)
            dd = l2 * rr.uniform(500, 800)
            x = 540 + math.cos(ang) * dd
            y = 1040 + math.sin(ang) * dd
            if t > tf:
                ticket(ctx, x, y, 0.55, names[i % 5], 'FAKE', rot=l2 * 2 + i, col='#bdbdbd')
            else:
                ticket(ctx, x, y, 0.55, names[i % 5], 'VIP', rot=l2 * 2 + i)
        if t > tb - 0.1:
            label_chip(ctx, 'WHILE OUT ON BAIL', 540, 330, t - tb + 0.1, size=66, fg='#1d1d2b', bg=GOLD)
        if t > tf:
            stamp(ctx, 'FAKE', 760, 620, t - tf, col='#e02424', size=150, rot=-0.15)
    else:
        l2 = t - tm + 0.1
        # red carpet + velvet ropes + a giant gold MET GALA ticket stamped FAKE
        ctx.move_to(380, 900)
        ctx.line_to(700, 900)
        ctx.line_to(1080, H)
        ctx.line_to(0, H)
        ctx.close_path()
        paint(ctx, '#b3262d', lw=0)
        for side in (-1, 1):
            for i in range(4):
                fr = i / 3
                x = 540 + side * (190 + 360 * fr)
                y = 950 + 900 * fr
                rrect(ctx, x - 8, y - 140 * (0.6 + fr), 16, 140 * (0.6 + fr), 6)
                paint(ctx, GOLD, lw=3)
        for i in range(12):
            ph = (l2 * 2 + i * 0.3) % 1
            if ph < 0.15:
                glow(ctx, 100 + (i * 173) % 880, 300 + (i * 97) % 500, 120, '#ffffff', 0.6)
        k = pop(l2, 0.3)
        ctx.save()
        ctx.translate(540, 760)
        ctx.scale(k * 1.7, k * 1.7)
        ticket(ctx, 0, 0, 1.0, 'MET GALA', 'VIP ACCESS', rot=-0.08)
        ctx.restore()
        stamp(ctx, 'FAKE', 600, 820, l2 - 0.35, col='#e02424', size=160, rot=-0.16)
        label_chip(ctx, 'TICKETS TO EVENTS HE COULD NOT DELIVER', 540, 1240, l2 - 0.5, size=38, fg='#ffffff',
                   bg='#000000')


@shot(B_ASK, B_SHARE, z0=1.1, z1=1.0, pan=(0, 15))
def s_ask(ctx, t, lt):
    # Test 2 arm B reel 3: the narrator asks out loud, same words on screen + a comment box
    vgrad(ctx, 0, 0, W, H, '#2a1208', '#0d0604')
    rays(ctx, 540, 900, lt, a=0.06, spd=0.4)
    k = pop(lt, 0.25)
    calendar(ctx, 540, 620, 0.85 * k, 6, rot=-0.04)
    tf = W_at('Fair?')
    if t > tf - 0.05:
        k = pop(t - tf + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 1050)
        ctx.scale(k, k)
        text(ctx, 'FAIR?', 0, 0, 170, GOLD, lw=14)
        ctx.restore()
    tc = W_at('Comment')
    if t > tc - 0.05:
        k = pop(t - tc + 0.05, 0.25)
        ctx.save()
        ctx.translate(540, 1290)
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
    vgrad(ctx, 0, 0, W, H, '#2a1208', '#0d0604')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    ctx.rectangle(-150, -360, 300, 300)
    paint(ctx, ORANGE, lw=0)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -210, 40, 420, 170, 26)
    paint(ctx, ORANGE, lw=0)
    text(ctx, 'Friend who believes', 0, 95, 34, '#ffffff')
    text(ctx, 'every influencer', 0, 155, 36, '#ffffff')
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
    text(ctx, 'Hackers tried to steal $1 BILLION', 0, -50, 46, '#1d1d2b')
    text(ctx, 'and a TYPO gave them away', 0, 90, 50, '#b3262d')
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
    text(ctx, 'CASE FILE #013', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#2b1a3d', '#0c0814')
    rays(ctx, 540, 1150, 0.0, col=(1, 0.85, 0.4), a=0.06, n=16)
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 300, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #013', 590, 340, 60, '#ffffff')
    text(ctx, 'THE $12,000', 540, 540, 110, '#ffd23f', lw=16)
    text(ctx, 'CHEESE SANDWICH', 540, 670, 96, '#ffffff', lw=16)
    text(ctx, 'FYRE FESTIVAL SCAM', 540, 790, 74, '#ff7a1a', lw=14)
    glow(ctx, 700, 1170, 320, '#ffd23f', 0.35)
    sandwich_box(ctx, 700, 1200, 0.75, lid=1.0, t=0.5)
    billy(ctx, 250, 1600, 0.85, 0.5, pose='give', give_side=1, mouth='grin', brow='sly', look=(1, 0), bob=False)
    stamp(ctx, 'FRAUD', 760, 1420, 1.0, size=110, rot=-0.12)
    text(ctx, 'Then he sold fake Met Gala tickets.', 540, 1650, 48, '#ffffff', lw=10)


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


HITS = [W_at('thousands...'), W_at('million'), W_at('square.'), W_at('tents.'), W_at('canceled.'), W_at('guilty'),
        W_at('Six'), W_at('fake'), W_at('Gala.')]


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

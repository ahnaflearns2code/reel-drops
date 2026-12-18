"""Arms Race #001 - The Bank Vault Arms Race. Renders video (no audio)."""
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




# ---------------------------------------------------------------- Arms Race props
RED = '#ff5c5c'
GREEN = '#7CFC8A'
STEEL = '#b9c0cc'
STEEL_D = '#7d8594'
NIGHT = ('#0b1220', '#03060b')


def cnt(n):
    return f'UPGRADE {n}/4'


def upgrade_chip(ctx, n, name, lt):
    label_chip(ctx, f'UPGRADE {n}', 540, 330, lt, size=60, fg='#1d1d2b', bg=GOLD)
    label_chip(ctx, name, 540, 440, lt - 0.1, size=52, fg='#ffffff', bg='#000000')


def attack_chip(ctx, name, lt):
    label_chip(ctx, 'BUT...', 540, 330, lt, size=64, fg='#ffffff', bg='#b3262d')
    label_chip(ctx, name, 540, 440, lt - 0.1, size=52, fg='#ffffff', bg='#000000')


def bolt_row(ctx, x, y, s, out):
    """Massive locking bolts sticking out of the door's right edge (out 0..1)."""
    for i in range(5):
        by = y - 360 * s + i * 180 * s
        rrect(ctx, x + 300 * s - 60 * s + out * 120 * s, by - 34 * s, 200 * s, 68 * s, 30 * s)
        paint(ctx, '#e6e9ef', lw=5)
        ctx.rectangle(x + 300 * s - 40 * s + out * 120 * s, by - 26 * s, 160 * s, 10 * s)
        ctx.set_source_rgba(1, 1, 1, 0.6)
        ctx.fill()


def dial(ctx, x, y, r, ang, col='#2b2f38'):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    paint(ctx, '#d7dbe3', lw=6)
    ctx.arc(x, y, r * 0.8, 0, 2 * math.pi)
    paint(ctx, col, lw=4)
    for i in range(20):
        a = ang + i / 20 * 2 * math.pi
        ctx.move_to(x + math.cos(a) * r * 0.62, y + math.sin(a) * r * 0.62)
        ctx.line_to(x + math.cos(a) * r * 0.76, y + math.sin(a) * r * 0.76)
    ctx.set_source_rgba(1, 1, 1, 0.8)
    ctx.set_line_width(max(2, r * 0.04))
    ctx.stroke()
    ctx.arc(x, y, r * 0.3, 0, 2 * math.pi)
    paint(ctx, '#9aa1ae', lw=4)
    ctx.move_to(x, y - r * 1.02)
    ctx.line_to(x - r * 0.1, y - r * 1.2)
    ctx.line_to(x + r * 0.1, y - r * 1.2)
    ctx.close_path()
    paint(ctx, '#e02424', lw=3)


def clock_face(ctx, x, y, r, hrs, mins=0.0, label=None):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    paint(ctx, '#fbf6e6', lw=7)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        ctx.move_to(x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78)
        ctx.line_to(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9)
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(max(2, r * 0.05))
    ctx.stroke()
    for ln, val, wdt in ((0.5, (hrs % 12) / 12, 0.08), (0.75, mins / 60, 0.05)):
        a = val * 2 * math.pi - math.pi / 2
        ctx.move_to(x, y)
        ctx.line_to(x + math.cos(a) * r * ln, y + math.sin(a) * r * ln)
        ctx.set_line_width(r * wdt)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.arc(x, y, r * 0.07, 0, 2 * math.pi)
    paint(ctx, '#e02424', lw=0)
    if label:
        text(ctx, label, x, y + r + 50, 40, '#ffffff', lw=8)


def vault_door(ctx, x, y, s, t, stage=4, swing=0.0, bolts=1.0, glow_parts=False, dial_ang=0.0):
    """The door built up in layers. stage 1 = steel + keyhole, 2 = +combination dial (keyhole plugged),
    3 = +time-lock clock, 4 = huge thick door, massive bolts, two dials."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    R = 360 if stage >= 4 else 300
    if stage >= 4:  # frame ring + thickness
        ctx.arc(0, 0, R + 70, 0, 2 * math.pi)
        paint(ctx, '#4a505c', lw=8)
    # swing: squash horizontally around the left hinge
    ctx.save()
    sw = 1 - 0.75 * swing
    ctx.translate(-R, 0)
    ctx.scale(sw, 1)
    ctx.translate(R, 0)
    if stage >= 4:
        for k in range(1, 5):  # thick edge visible when swinging
            ctx.arc(k * 18 * swing, 0, R, 0, 2 * math.pi)
            paint(ctx, STEEL_D, lw=4)
        bolt_row(ctx, 0, 0, 1.0, bolts)
    ctx.arc(0, 0, R, 0, 2 * math.pi)
    g = cairo.LinearGradient(-R, -R, R, R)
    g.add_color_stop_rgb(0, 0.86, 0.88, 0.92)
    g.add_color_stop_rgb(1, 0.52, 0.56, 0.63)
    ctx.set_source(g)
    ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 1)
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.arc(0, 0, R * 0.86, 0, 2 * math.pi)
    ctx.set_source_rgba(0, 0, 0, 0.25)
    ctx.set_line_width(6)
    ctx.stroke()
    for i in range(16):  # rivets
        a = i / 16 * 2 * math.pi
        ctx.arc(math.cos(a) * R * 0.93, math.sin(a) * R * 0.93, 9, 0, 2 * math.pi)
        paint(ctx, '#9aa1ae', lw=3)
    if stage == 1:
        ctx.arc(0, -10, 34, 0, 2 * math.pi)
        paint(ctx, '#15151a', lw=5)
        ctx.move_to(-16, 10)
        ctx.line_to(16, 10)
        ctx.line_to(8, 80)
        ctx.line_to(-8, 80)
        ctx.close_path()
        paint(ctx, '#15151a', lw=5)
    if stage >= 2:
        dx = -110 if stage >= 4 else 0
        dial(ctx, dx, 20 if stage < 3 else 90, 110, dial_ang)
        if stage >= 4:
            dial(ctx, 110, 90, 110, -dial_ang * 1.3)
        if glow_parts:
            glow(ctx, dx, 90, 170, '#ffd23f', 0.35)
    if stage >= 3:
        rrect(ctx, -150, -250, 300, 190, 20)
        paint(ctx, '#3a3f4a', lw=6)
        clock_face(ctx, -60, -155, 70, 9 + t * 0.4, (t * 25) % 60)
        clock_face(ctx, 60, -155, 70, 9 + t * 0.4, (t * 25 + 20) % 60)
        if glow_parts:
            glow(ctx, 0, -155, 200, '#ffd23f', 0.35)
    # handle spokes
    if stage >= 4:
        for i in range(3):
            a = i / 3 * 2 * math.pi + dial_ang * 0.2
            ctx.move_to(0, 260)
            ctx.line_to(math.cos(a) * 70, 260 + math.sin(a) * 70)
        ctx.set_source_rgba(0.2, 0.2, 0.25, 1)
        ctx.set_line_width(16)
        ctx.stroke()
    ctx.restore()
    ctx.restore()


def robber(ctx, x, y, s, t, pose='down', mouth='grin', brow='sly', look=(0, 0), seed=7, flip=False):
    """Masked old-time robber: dark striped shirt, cap, black eye mask. Generic, fictional."""
    char(ctx, x, y, s, t, skin='tan', hair='short', hair_col='#2a1a12', shirt='#2b2b33', pants='#1a1a22',
         mouth=mouth, brow=brow, look=look, pose=pose, seed=seed, hat='cap', hat_col='#1b1b22')
    r = 120 * s
    hy = y - 150 * s - 190 * s - r * 0.82
    ey = hy - r * 0.05
    rrect(ctx, x - r * 0.95, ey - r * 0.2, r * 1.9, r * 0.4, r * 0.18)
    ctx.set_source_rgba(0.05, 0.05, 0.07, 0.92)
    ctx.fill()
    for sx in (-1, 1):
        ctx.arc(x + sx * r * 0.34 + look[0] * r * 0.06, ey, r * 0.11, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 1)
        ctx.fill()
        ctx.arc(x + sx * r * 0.34 + look[0] * r * 0.1, ey + look[1] * r * 0.05, r * 0.05, 0, 2 * math.pi)
        ctx.set_source_rgba(0.08, 0.08, 0.1, 1)
        ctx.fill()
    for i in range(3):  # stripes
        ty = y - 150 * s - 160 * s + i * 50 * s
        ctx.rectangle(x - 86 * s, ty, 172 * s, 14 * s)
        ctx.set_source_rgba(1, 1, 1, 0.18)
        ctx.fill()


def manager(ctx, x, y, s, t, pose='down', mouth='o', brow='up', look=(0, 0)):
    char(ctx, x, y, s, t, skin='light', hair='short', hair_col='#5b4636', shirt='#2f3a5a', pants='#22283b',
         mouth=mouth, brow=brow, look=look, pose=pose, seed=3, detail='tie', stache=True, stache_col='#5b4636')


def bank_bg(ctx, t, night=False):
    if night:
        vgrad(ctx, 0, 0, W, H, *NIGHT)
    else:
        vgrad(ctx, 0, 0, W, H, '#f3e9d2', '#cdb98f')
    for i in range(4):  # columns
        x = 120 + i * 280
        rrect(ctx, x - 50, 300, 100, 1100, 10)
        paint(ctx, '#2a2f3d' if night else '#efe4c8', lw=5)
    ctx.rectangle(0, 1400, W, 520)
    paint(ctx, '#1a1f2b' if night else '#7a5a3a', lw=0)


def counter_badge(ctx, n):
    """Running upgrade counter, top-right."""
    rrect(ctx, 700, 210, 280, 64, 18)
    ctx.set_source_rgba(0, 0, 0, 0.55)
    ctx.fill()
    for i in range(4):
        ctx.arc(740 + i * 40, 242, 13, 0, 2 * math.pi)
        paint(ctx, GOLD if i < n else '#444a55', lw=3)
    text(ctx, f'{n}/4', 930, 242, 32, '#ffffff')


def dynamite(ctx, x, y, s, rot, fuse_t):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    for i in range(3):
        rrect(ctx, -75 + i * 50, -110, 46, 220, 14)
        paint(ctx, '#c8312b', lw=5)
    rrect(ctx, -85, -20, 170, 30, 6)
    paint(ctx, '#2b2b33', lw=4)
    ctx.move_to(0, -110)
    ctx.curve_to(30, -170, -30, -210, 20, -260)
    ctx.set_source_rgba(0.2, 0.2, 0.2, 1)
    ctx.set_line_width(7)
    ctx.stroke()
    sx, sy = 20 - fuse_t * 10, -260 + fuse_t * 60
    for k in range(8):
        a = k / 8 * 2 * math.pi + fuse_t * 20
        ctx.move_to(sx, sy)
        ctx.line_to(sx + math.cos(a) * 40, sy + math.sin(a) * 40)
    ctx.set_source_rgba(1, 0.85, 0.2, 1)
    ctx.set_line_width(5)
    ctx.stroke()
    glow(ctx, sx, sy, 70, '#ffcc33', 0.8)
    ctx.restore()


def explosion(ctx, x, y, lt, scale=1.0):
    if lt < 0 or lt > 1.2:
        return
    k = ease(min(1, lt / 0.35))
    a = max(0, 1 - lt / 1.2)
    rr = random.Random(9)
    for i in range(14):
        an = i / 14 * 2 * math.pi
        d = (180 + rr.uniform(0, 260)) * k * scale
        ctx.arc(x + math.cos(an) * d * 0.6, y + math.sin(an) * d * 0.6, (90 + rr.uniform(0, 70)) * k * scale,
                0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.55 + rr.uniform(0, 0.35), 0.1, 0.8 * a)
        ctx.fill()
    ctx.arc(x, y, 200 * k * scale, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 0.95, 0.7, 0.9 * a)
    ctx.fill()
    for i in range(10):
        an = rr.uniform(0, 2 * math.pi)
        d = 500 * ease(min(1, lt / 0.8)) * scale
        rrect(ctx, x + math.cos(an) * d - 20, y + math.sin(an) * d - 12, 40, 24, 6)
        ctx.set_source_rgba(0.3, 0.3, 0.35, a)
        ctx.fill()


def money_pile(ctx, cx, cy, n=14):
    rr = random.Random(2)
    for i in range(n):
        cash(ctx, cx + rr.uniform(-260, 260), cy - (i % 5) * 34 + rr.uniform(-20, 20), 0.9, rot=rr.uniform(-0.4, 0.4))


# ---------------------------------------------------------------- beats
B_BANK = W_at("You've") - 0.1
B_UP1 = W_at('So') - 0.08
B_ATK1 = W_at('But') - 0.06
B_BOOM = W_at('Boom!') - 0.04
B_UP2 = W_at('So', 2) - 0.08
B_ATK2 = W_at('But', 2) - 0.06
B_UP3 = W_at('So,') - 0.08
B_LOCKED = W_at('Nobody') - 0.08
B_DYN = W_at('So', 3) - 0.08
B_UP4 = W_at('So', 4) - 0.08
B_FINAL = W_at('And') - 0.08
B_TWIST = W_at('The') - 0.06
B_SHARE = W_at('Send') - 0.04


@shot(0.0, B_BANK, z0=1.14, z1=1.0, pan=(0, -12), punch=False)
def s_hook(ctx, t, lt):
    # frame 1 = the final-form vault door already swinging open, bolts retracting, gold glow pouring out
    vgrad(ctx, 0, 0, W, H, '#141821', '#05070b')
    rays(ctx, 540, 1080, t, col=(1, 0.85, 0.4), a=0.08, spd=0.6)
    glow(ctx, 540, 1080, 700, '#ffcf5c', 0.45 + 0.1 * math.sin(t * 6))
    money_pile(ctx, 540, 1350, 18)
    bolts = 1 - ease(min(1, t / 0.7))
    swing = ease(min(1, max(0, (t - 0.5) / 1.6)))
    vault_door(ctx, 540, 1080, 1.05, t, stage=4, swing=swing * 0.7, bolts=bolts, dial_ang=t * 3)
    tn = W_at('Not')
    if t > tn - 0.05:
        stamp(ctx, 'NOT ON PURPOSE', 540, 1730, t - tn + 0.05, col='#e02424', size=78, rot=-0.08)
    rrect(ctx, 50, 260, 980, 300, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'ROBBERS BUILT', 540, 350, 84, '#ffffff', lw=10)
    text(ctx, 'THIS DOOR', 540, 470, 108, GOLD, lw=10)


@shot(B_BANK, B_UP1, z0=1.0, z1=1.12, pan=(0, 10))
def s_bank(ctx, t, lt):
    bank_bg(ctx, t)
    text(ctx, 'BANK', 540, 240, 120, '#5a4026', lw=0)
    money_pile(ctx, 540, 1300, 22)
    glow(ctx, 540, 1250, 400, '#7CFC8A', 0.2)
    tr = W_at('robbers.')
    if t > tr - 0.15:
        k = ease(min(1, (t - tr + 0.15) / 0.5))
        robber(ctx, -150 + k * 330, 1700, 0.9, t, pose='give', look=(1, 0))
        robber(ctx, W + 150 - k * 330, 1700, 0.9, t, pose='point', look=(-1, 0), seed=9)
    tp = W_at('Problem:')
    if t > tp - 0.05:
        stamp(ctx, 'PROBLEM', 540, 700, t - tp + 0.05, col='#e02424', size=120, rot=-0.1)
    label_chip(ctx, 'A BANK FULL OF CASH', 540, 420, lt, size=60, fg='#ffffff', bg='#000000')


@shot(B_UP1, B_ATK1, z0=1.25, z1=1.02, pan=(0, -12))
def s_up1(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1d2433', '#080a10')
    rays(ctx, 540, 1100, t, col=(0.7, 0.85, 1), a=0.06, spd=0.4)
    k = back_out(min(1, lt / 0.35))
    ctx.save()
    ctx.translate(540, 1100)
    ctx.scale(k, k)
    vault_door(ctx, 0, 0, 1.0, t, stage=1)
    ctx.restore()
    tk = W_at('key.')
    if t > tk - 0.1:  # big key slides into the keyhole
        kk = ease(min(1, (t - tk + 0.1) / 0.4))
        x = 900 - kk * 330
        rrect(ctx, x, 1075, 200, 28, 10)
        paint(ctx, GOLD, lw=5)
        ctx.arc(x + 230, 1089, 55, 0, 2 * math.pi)
        paint(ctx, GOLD, lw=6)
    upgrade_chip(ctx, 1, 'STEEL SAFE + KEY', lt)
    counter_badge(ctx, 1)


@shot(B_ATK1, B_UP2, z0=1.0, z1=1.15, pan=(10, 0))
def s_atk1(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, *NIGHT)
    tb = W_at('Boom!')
    vault_door(ctx, 680, 1050, 0.85, t, stage=1, swing=0.8 if t > tb else 0.0)
    robber(ctx, 260, 1750, 0.85, t, pose='give', look=(1, -0.3), mouth='grin')
    tp = W_at('pour')
    if tp - 0.1 < t < tb:  # gunpowder stream from a horn into the keyhole
        rrect(ctx, 360, 900, 170, 70, 30)
        paint(ctx, '#6b4a2b', lw=5)
        rr = random.Random(int(t * 30))
        for i in range(26):
            f = rr.random()
            ctx.arc(530 + f * 150 + rr.uniform(-6, 6), 935 + f * 110 + f * f * 30, 5, 0, 2 * math.pi)
            ctx.set_source_rgba(0.15, 0.13, 0.12, 1)
            ctx.fill()
        label_chip(ctx, 'GUNPOWDER', 380, 820, t - tp, size=46, fg='#ffffff', bg='#b3262d')
    if t > tb - 0.05:
        explosion(ctx, 680, 1050, t - tb + 0.05, 1.3)
        glow(ctx, 540, 960, 900, '#ffffff', max(0, 0.9 - (t - tb) * 3))
        stamp(ctx, 'BOOM!', 540, 700, t - tb + 0.05, col='#ff7a1a', size=170, rot=-0.12)
    attack_chip(ctx, 'GUNPOWDER IN THE KEYHOLE', lt)
    counter_badge(ctx, 1)


@shot(B_UP2, B_ATK2, z0=1.25, z1=1.02, pan=(0, -12))
def s_up2(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1d2433', '#080a10')
    rays(ctx, 540, 1100, t, col=(0.7, 0.85, 1), a=0.06, spd=0.4)
    tr = W_at('keyhole:')
    tc = W_at('combination')
    stage = 2 if t > tc - 0.1 else 1
    vault_door(ctx, 540, 1100, 1.0, t, stage=stage, dial_ang=(t - tc) * 4 if t > tc else 0)
    if t > tr - 0.1 and t < tc - 0.1:
        stamp(ctx, 'NO KEYHOLE', 540, 1100, t - tr + 0.1, col='#e02424', size=90, rot=-0.1)
    upgrade_chip(ctx, 2, 'COMBINATION DIAL', lt)
    counter_badge(ctx, 2)


@shot(B_ATK2, B_UP3, z0=1.0, z1=1.12, pan=(-12, 0))
def s_atk2(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, *NIGHT)
    ctx.arc(860, 380, 80, 0, 2 * math.pi)
    paint(ctx, '#f4f1d9', lw=0)
    glow(ctx, 860, 380, 220, '#f4f1d9', 0.3)
    tk = W_at('kidnap')
    to = W_at('open')
    if t < to - 0.1:
        # manager in pajamas-ish pulled out of bed by two robbers
        k = ease(min(1, max(0, (t - tk) / 0.5)))
        manager(ctx, 540, 1700, 1.0, t, pose='up', mouth='o', brow='up')
        robber(ctx, 260 + k * 60, 1720, 0.9, t, pose='give', look=(1, 0))
        robber(ctx, 820 - k * 60, 1720, 0.9, t, pose='give', look=(-1, 0), seed=9)
        if t > tk - 0.05:
            stamp(ctx, 'KIDNAPPED', 540, 900, t - tk + 0.05, col='#e02424', size=110, rot=-0.1)
    else:
        vault_door(ctx, 660, 1000, 0.75, t, stage=2, swing=ease(min(1, (t - to) / 0.6)) * 0.8,
                   dial_ang=(t - to) * 6)
        manager(ctx, 330, 1750, 0.85, t, pose='give', mouth='frown', brow='sad', look=(1, 0))
        robber(ctx, 140, 1760, 0.8, t, pose='point', look=(1, 0))
        glow(ctx, 660, 1000, 300, '#ffd23f', 0.3)
        label_chip(ctx, '"OPEN IT."', 660, 1330, t - to + 0.1, size=60, fg='#ffffff', bg='#b3262d')
    attack_chip(ctx, 'THEY GRAB THE MANAGER', lt)
    counter_badge(ctx, 2)


@shot(B_UP3, B_LOCKED, z0=1.25, z1=1.02, pan=(0, -12))
def s_up3(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1d2433', '#080a10')
    rays(ctx, 540, 1100, t, col=(1, 0.9, 0.6), a=0.06, spd=0.4)
    tc = W_at('clock.')
    stage = 3 if t > tc - 0.1 else 2
    vault_door(ctx, 540, 1100, 1.0, t, stage=stage, glow_parts=t > tc - 0.1)
    te = W_at('eighteen-seventies,')
    if t > te - 0.1:
        label_chip(ctx, '1870s', 860, 640, t - te + 0.1, size=64, fg='#1d1d2b', bg='#ffffff')
    upgrade_chip(ctx, 3, 'TIME LOCK', lt)
    counter_badge(ctx, 3)


@shot(B_LOCKED, B_DYN, z0=1.0, z1=1.1, pan=(0, 10))
def s_locked(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, *NIGHT)
    vault_door(ctx, 600, 980, 0.8, t, stage=3)
    manager(ctx, 300, 1760, 0.85, t, pose='shrug', mouth='flat', brow='up', look=(1, 0))
    robber(ctx, 820, 1780, 0.8, t, pose='cross', mouth='frown', brow='angry', look=(-1, 0))
    label_chip(ctx, 'OPENS AT 9:00 AM', 600, 560, lt, size=58, fg='#1d1d2b', bg=GOLD)
    tm = W_at('manager.')
    if t > tm - 0.1:
        stamp(ctx, 'NOT EVEN HIM', 540, 1320, t - tm + 0.1, col='#e02424', size=90, rot=-0.08)
    label_chip(ctx, 'LOCKED TILL MORNING', 540, 330, lt, size=56, fg='#ffffff', bg='#000000')
    counter_badge(ctx, 3)


@shot(B_DYN, B_UP4, z0=1.35, z1=1.05, pan=(0, -10))
def s_dyn(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1a0d08', '#050302')
    glow(ctx, 540, 1000, 500, '#ff7a1a', 0.3 + 0.15 * math.sin(t * 30))
    dynamite(ctx, 540, 1080, 1.5, 0.15 * math.sin(t * 3), (lt * 0.8) % 1)
    td = W_at('dynamite.')
    if t > td - 0.05:
        stamp(ctx, 'DYNAMITE', 540, 680, t - td + 0.05, col='#ff7a1a', size=120, rot=-0.1)
    attack_chip(ctx, 'THEY BRING DYNAMITE', lt)
    counter_badge(ctx, 3)


@shot(B_UP4, B_FINAL, z0=1.15, z1=0.98, pan=(0, -10))
def s_up4(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1d2433', '#080a10')
    rays(ctx, 540, 1080, t, col=(0.8, 0.9, 1), a=0.07, spd=0.5)
    tb = W_at('bigger.')
    ts = W_at('Solid')
    tm = W_at('Massive')
    td = W_at('dials.')
    tp = W_at('people')
    grow = ease(min(1, max(0, (t - tb + 0.2) / 0.5)))
    if t < ts - 0.1:
        vault_door(ctx, 540, 1080, 0.85 + 0.2 * grow, t, stage=3)
    else:
        bo = ease(min(1, max(0, (t - tm) / 0.6)))
        vault_door(ctx, 540, 1080, 1.0, t, stage=4, bolts=bo, dial_ang=t * 2)
    if t > ts - 0.1:
        label_chip(ctx, 'SOLID STEEL', 300, 640, t - ts + 0.1, size=46, fg='#1d1d2b', bg='#ffffff')
    if t > tm - 0.1:
        label_chip(ctx, 'MASSIVE BOLTS', 800, 700, t - tm + 0.1, size=46, fg='#1d1d2b', bg='#ffffff')
    if t > td - 0.2:
        label_chip(ctx, 'TWO DIALS', 540, 1340, t - td + 0.2, size=46, fg='#1d1d2b', bg='#ffffff')
    if t > tp - 0.1:
        manager(ctx, 120, 1900, 0.55, t, pose='give', mouth='smile', brow='neutral', look=(1, 0))
        char(ctx, 960, 1900, 0.55, t, skin='brown', hair='short', shirt='#5a2f3a', pants='#22283b',
             mouth='smile', pose='give', give_side=-1, look=(-1, 0), seed=5, detail='tie')
        label_chip(ctx, 'TWO PEOPLE TO OPEN', 540, 1720, t - tp + 0.1, size=44, fg='#1d1d2b', bg=GOLD)
    upgrade_chip(ctx, 4, 'GO BIGGER', lt)
    counter_badge(ctx, 4)


@shot(B_FINAL, B_TWIST, z0=1.0, z1=1.12, pan=(0, -6))
def s_final(ctx, t, lt):
    # SCREENSHOT MOMENT: the final form, hero-lit, every upgrade glowing with its label
    vgrad(ctx, 0, 0, W, H, '#16120a', '#050403')
    rays(ctx, 540, 1060, t, col=(1, 0.85, 0.4), a=0.1, spd=0.5)
    glow(ctx, 540, 1060, 650, '#ffcf5c', 0.5)
    vault_door(ctx, 540, 1060, 1.0, t, stage=4, glow_parts=True, dial_ang=t)
    tags = [('1. STEEL', 200, 640), ('2. DIALS', 540, 1720), ('3. TIME LOCK', 540, 560), ('4. BOLTS', 880, 700)]
    for i, (s_, x, y) in enumerate(tags):
        label_chip(ctx, s_, x, y, lt - i * 0.12, size=44, fg='#1d1d2b', bg=GOLD)
    tt = W_at('this.')
    if t > tt - 0.1:
        stamp(ctx, 'FINAL FORM', 540, 330, t - tt + 0.1, col='#2f9e44', size=110, rot=-0.06)


@shot(B_TWIST, B_SHARE, z0=1.0, z1=1.12, pan=(0, 10))
def s_twist(ctx, t, lt):
    # twist: broad daylight, the clock says noon, robbers just stroll in the front door
    vgrad(ctx, 0, 0, W, H, '#8fd3ff', '#fff3c4')
    glow(ctx, 880, 300, 260, '#fff7b0', 0.8)
    ctx.arc(880, 300, 100, 0, 2 * math.pi)
    paint(ctx, '#ffe066', lw=0)
    ctx.rectangle(140, 620, 800, 820)
    paint(ctx, '#efe4c8', lw=7)
    ctx.move_to(100, 640)
    ctx.line_to(540, 470)
    ctx.line_to(980, 640)
    ctx.close_path()
    paint(ctx, '#e2d3ad', lw=7)
    text(ctx, 'BANK', 540, 580, 70, '#5a4026', lw=0)
    rrect(ctx, 400, 1020, 280, 420, 10)
    paint(ctx, '#3a2a1a', lw=6)
    clock_face(ctx, 540, 820, 110, 12, 0)
    ctx.rectangle(0, 1440, W, 480)
    paint(ctx, '#9aa3b2', lw=0)
    tw = W_at('walk')
    k = ease(min(1, max(0, (t - W_at('Stop')) / 1.8)))
    robber(ctx, 200 + k * 260, 1760, 0.8, t, pose='down', look=(1, 0), mouth='grin')
    robber(ctx, 60 + k * 260, 1780, 0.8, t, pose='hips', look=(1, 0), seed=9)
    if t > tw - 0.1:
        stamp(ctx, 'LUNCHTIME', 540, 1200, t - W_at('lunchtime.') + 0.1, col='#e02424', size=120, rot=-0.1)
    label_chip(ctx, 'THE ROBBERS\' ANSWER?', 540, 330, lt, size=56, fg='#ffffff', bg='#b3262d')
    if t > W_at('Stop') - 0.1:
        label_chip(ctx, 'NO MORE NIGHT JOBS', 540, 440, t - W_at('Stop') + 0.1, size=48, fg='#1d1d2b', bg=GOLD)


@shot(B_SHARE, TEASE_A, z0=1.0, z1=1.1)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#0f1a2a', '#05080f')
    phone(ctx, 540, 960, 0.95, rot=0.04)
    ctx.save()
    ctx.translate(540, 960)
    ctx.rotate(0.04)
    vault_door(ctx, 0, -230, 0.32, t, stage=4)
    text(ctx, 'SEND TO:', 0, 0, 44, '#1d1d2b')
    k = pop(lt - 0.3, 0.25)
    rrect(ctx, -215, 40, 430, 170, 26)
    paint(ctx, '#3d6bd6', lw=0)
    text(ctx, 'Friend who thinks', 0, 95, 38, '#ffffff')
    text(ctx, 'their bank is safe', 0, 155, 38, '#ffffff')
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
    text(ctx, 'She stole nearly $10 MILLION...', 0, -50, 46, '#1d1d2b')
    text(ctx, 'from AMAZON', 0, 90, 72, '#b3262d')
    ctx.restore()


KEY = {'Robbers', 'door.', 'purpose.', 'cash.', 'Problem:', 'robbers.', 'steel', 'safe', 'key.', 'gunpowder',
       'keyhole.', 'Boom!', 'keyhole:', 'combination', 'dial.', 'kidnap', 'manager', 'night...', 'eighteen-seventies,',
       'clock.', 'time', 'lock.', 'morning.', 'manager.', 'dynamite.', 'bigger.', 'Solid', 'steel.', 'Massive',
       'bolts.', 'Two', 'dials.', 'people', 'this.', 'answer?', 'lunchtime.', 'friend', 'untouchable.'}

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
    text(ctx, 'ARMS RACE #001', 218, 152, 25, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#16120a', '#050403')
    rays(ctx, 540, 1200, 0.3, col=(1, 0.85, 0.4), a=0.1)
    glow(ctx, 540, 1200, 620, '#ffcf5c', 0.5)
    rrect(ctx, 190, 280, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 310, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'ARMS RACE #001', 590, 340, 58, '#ffffff')
    text(ctx, '150 YEARS OF', 540, 520, 100, '#ffd23f', lw=16)
    text(ctx, 'ROBBERS BUILT', 540, 640, 96, '#ffffff', lw=16)
    text(ctx, 'THIS DOOR', 540, 760, 100, '#ffffff', lw=14)
    vault_door(ctx, 540, 1200, 0.78, 0.3, stage=4, glow_parts=True)
    robber(ctx, 170, 1720, 0.6, 0.3, pose='point', look=(1, 0))
    stamp(ctx, 'FINAL FORM', 800, 950, 1.0, size=84, rot=-0.12)
    rrect(ctx, 90, 1560, 900, 110, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'Then they just came at lunchtime.', 540, 1615, 44, '#ffffff', lw=0)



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



HITS = [W_at('Problem:'), W_at('key.'), W_at('Boom!'), W_at('dial.'), W_at('kidnap'), W_at('clock.'),
        W_at('manager.'), W_at('dynamite.'), W_at('bolts.'), W_at('this.'), W_at('lunchtime.')]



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

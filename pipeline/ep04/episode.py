"""Case Files #004 - McDonald's Monopoly scam. Renders video (no audio)."""
import json, math, random, sys, os, subprocess
import cairo
from toon import *

FPS = 30
D = 53.0
WORDS = json.load(open(os.path.join(os.path.dirname(__file__), 'words.json')))

KEY = {"McDonald's", 'Monopoly.', 'Jerry', 'Jacobson.', 'Ex-cop.', '$50,000.', 'cash.',
       '"winning."', 'crazy', 'hospital.', 'FBI.', 'arrested', '$24', 'million', '50',
       'convicted.', 'Jerry?', '37', 'months.', 'pocket.', 'stealing', 'Anonymously.', 'six', 'years,'}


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
    """start time of the n-th occurrence of a word"""
    c = 0
    for w, s, e in WORDS:
        if w == word:
            c += 1
            if c == n:
                return s
    raise KeyError(word)


# ---------------------------------------------------------------- sets
def set_restaurant(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#ffcf5c', '#ff8a3d')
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
    # wall stripe
    ctx.rectangle(0, 420, W, 40)
    ctx.set_source_rgba(*hx('#d62828'))
    ctx.fill()
    # checker floor
    for r in range(8):
        for c in range(10):
            if (r + c) % 2 == 0:
                ctx.rectangle(c * 108, 1450 + r * 70, 108, 70)
                ctx.set_source_rgba(1, 1, 1, 0.9)
            else:
                ctx.rectangle(c * 108, 1450 + r * 70, 108, 70)
                ctx.set_source_rgba(*hx('#c0392b'))
            ctx.fill()
    # counter
    rrect(ctx, -40, 1080, W + 80, 400, 24)
    paint(ctx, '#d62828', lw=8)
    rrect(ctx, -40, 1060, W + 80, 60, 20)
    paint(ctx, '#f5f0e6', lw=8)
    # fries cups and trays
    for i, xx in enumerate((150, 900)):
        ctx.move_to(xx - 60, 920)
        ctx.line_to(xx + 60, 920)
        ctx.line_to(xx + 45, 1060)
        ctx.line_to(xx - 45, 1060)
        ctx.close_path()
        paint(ctx, '#d62828', lw=6)
        for k in range(6):
            rrect(ctx, xx - 50 + k * 18, 860 + (k % 3) * 12, 14, 80, 5)
            paint(ctx, '#ffd23f', lw=4)


def set_office(ctx, t, wall='#cfd8e6', wall2='#a9b6cc'):
    vgrad(ctx, 0, 0, W, H, wall, wall2)
    rrect(ctx, 600, 260, 380, 420, 14)
    paint(ctx, '#e8f3ff', lw=8)
    for i in range(9):
        ctx.rectangle(612, 280 + i * 44, 356, 22)
        ctx.set_source_rgba(*hx('#b8c4d6'))
        ctx.fill()
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(*hx('#7b6a5a'))
    ctx.fill()
    ctx.rectangle(0, 1440, W, 16)
    ctx.set_source_rgba(*hx('#5b4c40'))
    ctx.fill()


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
    for i in range(6):
        ctx.rectangle(60 + i * 190, 1640, 110, 14)
        ctx.set_source_rgba(1, 0.9, 0.4, 0.8)
        ctx.fill()
    # lamp
    rrect(ctx, 880, 520, 26, 920, 10)
    paint(ctx, '#3c4150', lw=5)
    rrect(ctx, 820, 500, 150, 40, 14)
    paint(ctx, '#3c4150', lw=5)
    glow(ctx, 895, 560, 520, '#ffd58a', 0.35)


def set_hospital(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#8fd3ff', '#d9f1ff')
    for i, (cx, cy) in enumerate(((180, 300), (820, 220))):
        cx += math.sin(t * 0.3 + i) * 30
        for dx, dy, rr in ((0, 0, 60), (55, 10, 50), (-55, 12, 45)):
            ctx.arc(cx + dx, cy + dy, rr, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.95)
            ctx.fill()
    rrect(ctx, 140, 560, 800, 900, 20)
    paint(ctx, '#f7f3ea', lw=8)
    rrect(ctx, 140, 560, 800, 120, 20)
    paint(ctx, '#ff9fb2', lw=8)
    text(ctx, "CHILDREN'S HOSPITAL", 540, 620, 56, '#ffffff', lw=8)
    for r_ in range(4):
        for c in range(4):
            rrect(ctx, 200 + c * 180, 730 + r_ * 150, 120, 100, 12)
            paint(ctx, '#9bd4f5', lw=5)
    rrect(ctx, 460, 1290, 160, 170, 14)
    paint(ctx, '#ffb84d', lw=6)
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(*hx('#7cc46d'))
    ctx.fill()
    glow(ctx, 540, 600, 200, '#ffffff', 0.25)


def set_jail(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#5a606e', '#3a3f4b')
    for r_ in range(14):
        for c in range(6):
            off = 90 if r_ % 2 else 0
            rrect(ctx, c * 200 - off + 10, r_ * 110 + 10, 180, 90, 8)
            ctx.set_source_rgba(1, 1, 1, 0.05)
            ctx.fill()
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(*hx('#2d3038'))
    ctx.fill()


# ---------------------------------------------------------------- shots
JERRY = dict(skin='light', hat='cap', hat_col='#1f2a44', shirt='#24365e', pants='#1c2236',
             detail='badge', stache=True, stache_col='#7a5a40', seed=2)


@shot(0.0, 5.45, z0=1.12, z1=1.0)
def s_hook(ctx, t, lt):
    set_restaurant(ctx, t)
    # spinning prize piece
    k = back_out(min(1, lt / 0.45))
    wob = math.sin(lt * 2.2) * 0.06
    glow(ctx, 540, 700, 420, '#fff6b0', 0.6)
    game_piece(ctx, 540, 700, 1.9 * k, '$1,000,000', rot=wob, shine=(lt * 0.6) % 1)
    # counter of years
    if lt > 0.4:
        yrs = min(6, int((lt - 0.4) / 0.13) + 1)
        stamp(ctx, f'{yrs} YEARS', 540, 1010, lt - 0.4, col='#1d3557', size=90, rot=0.06)
    if t > W_at('nobody') - 0.05:
        stamp(ctx, 'NO WINNER', 560, 760, t - W_at('nobody') + 0.05, size=110)
    # customers sad at counter
    for i, xx in enumerate((230, 850)):
        char(ctx, xx, 1700, 0.85, t, skin=['tan', 'light'][i], shirt=['#2f9e44', '#7048e8'][i],
             hair='short', mouth='frown', brow='sad', seed=i + 5, look=(0, -1))


@shot(5.45, 8.0, z0=1.0, z1=1.18)
def s_thief(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1a0f14', '#3d0f17')
    glow(ctx, 540, 820, 700, '#ff3b3b', 0.35 + 0.1 * math.sin(lt * 8))
    # silhouette scooping pieces
    for i in range(7):
        a = lt * 1.6 + i
        px = 540 + math.cos(a) * 300
        py = 600 + math.sin(a * 0.7) * 120
        game_piece(ctx, px, py, 0.55, '$1,000,000', rot=math.sin(a) * 0.4)
    ctx.save()
    ctx.translate(540, 1720)
    ctx.push_group()
    char(ctx, 0, 0, 1.25, t, hat='cap', stache=True, pose='up', mouth='grin', brow='sly', seed=2)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()
    # darken figure into silhouette using overlay
    ctx.rectangle(0, 900, W, 1020)
    ctx.set_source_rgba(0.05, 0.02, 0.04, 0.82)
    ctx.fill()
    for sx in (-1, 1):
        ctx.arc(540 + sx * 52, 1060, 16, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 0.25, 0.25, 0.95)
        ctx.fill()
    text(ctx, '?', 540, 860, 160, '#ff5a5a', lw=10)


@shot(8.0, 13.68, z0=1.08, z1=1.0, pan=(-30, 0))
def s_jerry(ctx, t, lt):
    set_office(ctx, t)
    # filing cabinet & framed badge
    rrect(ctx, 60, 900, 260, 560, 16)
    paint(ctx, '#8a94a6', lw=7)
    for i in range(3):
        rrect(ctx, 85, 930 + i * 175, 210, 150, 10)
        paint(ctx, '#a3adbf', lw=5)
        rrect(ctx, 160, 990 + i * 175, 60, 16, 6)
        paint(ctx, '#5a6172', lw=3)
    rrect(ctx, 120, 420, 260, 300, 12)
    paint(ctx, '#8b5a2b', lw=7)
    rrect(ctx, 145, 445, 210, 250, 6)
    paint(ctx, '#fdf6e3', lw=4)
    ctx.save()
    ctx.translate(250, 560)
    star(ctx, 0, 0, 70, 30, 5)
    paint(ctx, '#f2c94c', lw=5)
    ctx.restore()
    talk = any(s <= t <= e for w_, s, e in WORDS if 8.0 <= s < 13.6) and False
    char(ctx, 640, 1720, 1.35, t, pose='hips', mouth='smirk', brow='sly', **JERRY)
    # name card
    if t > W_at('Jerry'):
        k = back_out(min(1, (t - W_at('Jerry')) / 0.3))
        ctx.save()
        ctx.translate(540, 760)
        ctx.scale(k, k)
        rrect(ctx, -330, -70, 660, 140, 24)
        paint(ctx, '#fff3bf', lw=8)
        text(ctx, 'JERRY JACOBSON', 0, -18, 62, '#1d1d2b')
        text(ctx, 'HEAD OF SECURITY', 0, 38, 34, '#b3262d')
        ctx.restore()
    if t > W_at('Ex-cop.'):
        stamp(ctx, 'EX-COP', 790, 470, t - W_at('Ex-cop.'), col='#1d4ed8', size=80, rot=0.15)


@shot(13.68, 16.2, z0=1.0, z1=1.12)
def s_guard(ctx, t, lt):
    set_office(ctx, t, '#2e3a55', '#1b2236')
    # vault
    ctx.arc(330, 900, 260, 0, 2 * math.pi)
    paint(ctx, '#9aa3b5', lw=9)
    ctx.arc(330, 900, 200, 0, 2 * math.pi)
    paint(ctx, '#b9c1cf', lw=7)
    ctx.save()
    ctx.translate(330, 900)
    ctx.rotate(lt * 1.2)
    for i in range(4):
        ctx.rotate(math.pi / 2)
        rrect(ctx, -12, -150, 24, 120, 10)
        paint(ctx, '#6c7386', lw=5)
    ctx.restore()
    ctx.arc(330, 900, 46, 0, 2 * math.pi)
    paint(ctx, '#e3b341', lw=6)
    glow(ctx, 330, 900, 380, '#ffe066', 0.25 + 0.1 * math.sin(lt * 5))
    for i in range(3):
        game_piece(ctx, 220 + i * 110, 1250, 0.45, '$1M', rot=(i - 1) * 0.2, shine=(lt + i * 0.3) % 1)
    char(ctx, 760, 1720, 1.25, t, pose='cross', mouth='flat', brow='angry', look=(-1, 0), **JERRY)
    text(ctx, 'TOP SECRET', 330, 560, 54, '#ff5a5a', lw=8)


@shot(16.2, 19.4, z0=1.2, z1=1.0)
def s_pocket(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#24365e', '#14203d')
    # close-up of uniform pocket
    rrect(ctx, 140, 700, 800, 1300, 60)
    paint(ctx, '#2b4170', lw=10)
    rrect(ctx, 300, 1050, 480, 420, 30)
    paint(ctx, '#203258', lw=9)
    rrect(ctx, 280, 1020, 520, 110, 26)
    paint(ctx, '#2b4170', lw=9)
    ctx.arc(540, 1075, 18, 0, 2 * math.pi)
    paint(ctx, '#f2c94c', lw=5)
    ctx.save()
    ctx.translate(250, 860)
    star(ctx, 0, 0, 80, 36, 5)
    paint(ctx, '#f2c94c', lw=6)
    ctx.restore()
    # piece sliding into pocket
    p = ease((lt - 0.9) / 1.2)
    py = 600 + p * 520
    ctx.save()
    rrect(ctx, 0, 0, W, 1060 + 0 * p, 0)
    ctx.clip()
    game_piece(ctx, 540, py, 1.15, '$1,000,000', rot=-0.15 + p * 0.15, shine=(lt * 0.8) % 1)
    ctx.restore()
    # hand
    ctx.arc(540 + 150, py + 40, 70, 0, 2 * math.pi)
    paint(ctx, '#f6c9a0', lw=7)
    rrect(ctx, 600 + 150, py - 10, 260, 110, 50)
    paint(ctx, '#2b4170', lw=8)
    if lt > 2.3:
        text(ctx, 'SNEAKY.', 540, 420, 120, '#ffd23f', lw=12)


@shot(19.4, 26.24, z0=1.0, z1=1.1, pan=(20, 0))
def s_sold(ctx, t, lt):
    set_night(ctx, t)
    # car
    rrect(ctx, 80, 1180, 460, 220, 60)
    paint(ctx, '#5b3a8c', lw=8)
    rrect(ctx, 150, 1090, 300, 140, 50)
    paint(ctx, '#7c5bb0', lw=8)
    for xx in (180, 440):
        ctx.arc(xx, 1400, 60, 0, 2 * math.pi)
        paint(ctx, '#1d1d24', lw=7)
    give = t > W_at('handed')
    char(ctx, 330, 1760, 1.05, t, skin='tan', hair='short', shirt='#e8590c', pose='give' if give else 'down',
         give_side=1, mouth='grin', brow='up', seed=7)
    char(ctx, 790, 1760, 1.05, t, pose='give' if give else 'hips', give_side=-1, mouth='grin', brow='sly',
         look=(-1, 0), **JERRY)
    if give:
        g = ease((t - W_at('handed')) / 0.6)
        briefcase(ctx, 470 + 110 * g, 1330 - 40 * g, 0.75, open_amt=1 if t > W_at('$50,000.') else 0)
    if t > W_at('$50,000.'):
        lt2 = t - W_at('$50,000.')
        v = int(50000 * ease(lt2 / 1.1))
        k = back_out(min(1, lt2 / 0.25))
        ctx.save()
        ctx.translate(540, 520)
        ctx.scale(k, k)
        text(ctx, f'${v:,}', 0, 0, 150, '#7CFC8A', lw=14)
        ctx.restore()
    if t > W_at('cash.'):
        money_rain(ctx, t, 18, 4, t0=W_at('cash.'), speed=650)
        stamp(ctx, 'IN CASH', 540, 780, t - W_at('cash.'), col='#2f9e44', size=96, rot=-0.08)


@shot(26.24, 31.3, z0=1.05, z1=1.0)
def s_lineup(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#ff4fa3', '#7b2ff7')
    for i in range(14):
        a = i / 14 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1600, 900 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.18) * 1600, 900 + math.sin(a + 0.18) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.fill()
    people = [
        ('Mobsters.', 230, dict(hat='fedora', shirt='#2b2b33', detail='tie', tie_col='#c92a2a', stache=True,
                                stache_col='#222222', mouth='smirk', brow='angry', seed=11)),
        ('Strip', 540, dict(shades=True, hair='short', hair_col='#111111', shirt='#c2255c', mouth='grin', seed=12)),
        ('Friends', 850, dict(skin='pale', hair='side', hair_col='#b07d48', shirt='#1971c2', mouth='grin',
                              brow='up', seed=13)),
    ]
    for word, xx, o in people:
        st = W_at(word)
        if t < st - 0.05:
            continue
        k = back_out(min(1, (t - st + 0.05) / 0.3))
        ctx.save()
        ctx.translate(xx, 1700)
        ctx.scale(k, k)
        char(ctx, 0, 0, 0.95, t, pose='up' if t > W_at('All') else 'down', **o)
        # giant cheque
        rrect(ctx, -150, -300, 300, 120, 12)
        paint(ctx, '#fffdf2', lw=6)
        text(ctx, 'WINNER', 0, -258, 48, '#1a7f37')
        text(ctx, '$$$', 0, -212, 34, '#555555')
        ctx.restore()
    labels = {'Mobsters.': 'MOBSTERS', 'Strip': 'CLUB OWNERS', 'Friends': 'FRIENDS & FAMILY'}
    y = 330
    for word, xx, o in people:
        st = W_at(word)
        if t >= st:
            k = back_out(min(1, (t - st) / 0.25))
            ctx.save()
            ctx.translate(540, y)
            ctx.scale(k, k)
            text(ctx, labels[word], 0, 0, 84, '#ffffff', lw=12)
            ctx.restore()
        y += 120
    if t > W_at('All'):
        money_rain(ctx, t, 14, 9, t0=W_at('All'), speed=600)


@shot(31.3, 37.8, z0=1.0, z1=1.1)
def s_hospital(ctx, t, lt):
    set_hospital(ctx, t)
    st = W_at('gave')
    if t > st:
        p = ease((t - st) / 1.6)
        x = 950 - p * 410
        y = 1100 + math.sin(p * math.pi) * -380
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate((1 - p) * 1.5)
        rrect(ctx, -130, -85, 260, 170, 12)
        paint(ctx, '#fffaf0', lw=7)
        ctx.move_to(-130, -85)
        ctx.line_to(0, 10)
        ctx.line_to(130, -85)
        paint(ctx, None, lw=6)
        text(ctx, '$1M', 0, 45, 50, '#1a7f37')
        ctx.restore()
    if t > W_at('Anonymously.'):
        lt2 = t - W_at('Anonymously.')
        for i in range(6):
            a = i / 6 * 2 * math.pi + lt2
            hx_, hy_ = 540 + math.cos(a) * (160 + lt2 * 120), 1000 + math.sin(a) * (120 + lt2 * 80) - lt2 * 120
            ctx.save()
            ctx.translate(hx_, hy_)
            ctx.scale(0.8, 0.8)
            ctx.move_to(0, 30)
            ctx.curve_to(-60, -10, -40, -60, 0, -30)
            ctx.curve_to(40, -60, 60, -10, 0, 30)
            paint(ctx, '#ff4d6d', lw=5)
            ctx.restore()
        stamp(ctx, 'ANONYMOUS', 540, 470, lt2, col='#7048e8', size=92, rot=0.1)
    if lt < 1.9:
        # record-scratch "wait what" card
        k = back_out(min(1, lt / 0.2))
        ctx.save()
        ctx.translate(540, 1000)
        ctx.scale(k, k)
        rrect(ctx, -380, -120, 760, 240, 30)
        paint(ctx, '#111111', lw=8)
        text(ctx, 'WAIT...', 0, -30, 110, '#ffd23f')
        text(ctx, "IT GETS CRAZIER", 0, 60, 54, '#ffffff')
        ctx.restore()


@shot(37.8, 44.5, z0=1.12, z1=1.0)
def s_fbi(ctx, t, lt):
    arrest = t > W_at('arrested') - 0.1
    if not arrest:
        set_office(ctx, t, '#2b3245', '#161b29')
        rrect(ctx, 300, 300, 480, 220, 20)
        paint(ctx, '#0f1630', lw=8)
        text(ctx, 'FBI', 540, 410, 150, '#f2c94c', lw=0)
        # desk + phone
        rrect(ctx, 80, 1250, 920, 90, 16)
        paint(ctx, '#5b4636', lw=7)
        ring = t < W_at('FBI.') + 0.6
        shake = math.sin(t * 60) * 10 if ring else 0
        rrect(ctx, 200 + shake, 1150, 220, 110, 30)
        paint(ctx, '#c92a2a', lw=6)
        rrect(ctx, 180 + shake, 1110, 260, 60, 30)
        paint(ctx, '#a61e1e', lw=6)
        if ring:
            for i in range(3):
                ctx.arc(310, 1180, 140 + i * 40 + (t * 120 % 40), math.pi * 1.15, math.pi * 1.45)
                paint(ctx, None, stroke='#ffd23f', lw=8)
            text(ctx, 'RING!', 320, 1000, 90, '#ffd23f', lw=10)
        char(ctx, 760, 1760, 1.2, t, hair='short', shirt='#0f1630', label='FBI', mouth='o' if ring else 'flat',
             brow='up' if ring else 'angry', look=(-1, 0), seed=21)
        if t > W_at('next'):
            game_piece(ctx, 260, 720, 0.8, '$1,000,000', rot=-0.1, shine=(lt * 0.7) % 1)
            text(ctx, 'THE TRAP', 260, 560, 64, '#ffffff', lw=10)
    else:
        set_night(ctx, t)
        police_lights(ctx, t)
        bars(ctx, 0, 0, 0, 0, n=1) if False else None
        for i, (xx, o) in enumerate(((250, dict(hat='fedora', shirt='#2b2b33', stache=True, seed=31)),
                                      (540, dict(**JERRY)),
                                      (830, dict(shades=True, hair='short', shirt='#c2255c', seed=32)))):
            char(ctx, xx, 1760, 0.95, t, pose='up', mouth='o', brow='up', **o)
        stamp(ctx, 'BUSTED', 540, 600, t - W_at('arrested') + 0.1, size=150)
        police_lights(ctx, t + 0.25, 0.5)


@shot(44.5, 49.25, z0=1.0, z1=1.12)
def s_totals(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#0b3d2e', '#06201a')
    money_rain(ctx, t, 22, 17, t0=44.3, speed=500)
    v = int(24_000_000 * ease((t - W_at('$24') + 0.2) / 1.2))
    k = back_out(min(1, lt / 0.3))
    ctx.save()
    ctx.translate(540, 560)
    ctx.scale(k, k)
    rrect(ctx, -470, -140, 940, 280, 36)
    paint(ctx, '#000000', lw=0)
    ctx.restore()
    ctx.save()
    ctx.translate(540, 520)
    ctx.scale(k, k)
    text(ctx, f'${max(v, 0):,}', 0, 0, 132, '#7CFC8A', lw=14)
    text(ctx, 'STOLEN IN PRIZES', 0, 110, 52, '#ffffff', lw=8)
    ctx.restore()
    if t > W_at('About'):
        lt2 = t - W_at('About')
        n = min(50, int(lt2 / 0.025))
        for i in range(n):
            r_, c = divmod(i, 10)
            x = 100 + c * 98
            y = 950 + r_ * 150
            ctx.arc(x, y, 30, 0, 2 * math.pi)
            paint(ctx, '#f6c9a0', lw=4)
            rrect(ctx, x - 32, y + 30, 64, 70, 18)
            paint(ctx, '#ff922b', lw=4)
        if lt2 > 0.6:
            bars(ctx, 60, 1020, 880, 1700, n=11)
            stamp(ctx, '~50 CONVICTED', 540, 1780, lt2 - 0.6, size=84, rot=-0.05)


@shot(49.25, D, z0=1.25, z1=1.0, punch=False)
def s_end(ctx, t, lt):
    set_jail(ctx, t)
    char(ctx, 540, 1720, 1.4, t, pose='down', mouth='flat', brow='sad', look=(0, 0),
         **{**JERRY, 'hat': None, 'hair': 'short', 'shirt': '#ff922b', 'detail': None, 'label': '#004'})
    bars(ctx, 60, 1020, 380, 1500, n=9)
    if t > W_at('37'):
        lt2 = t - W_at('37')
        stamp(ctx, '37 MONTHS', 540, 640, lt2, size=128, rot=-0.1)
        if lt2 > 0.9:
            text(ctx, 'for $24,000,000', 540, 820, 64, '#ffffff', lw=10)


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
        b = chunks[i + 1][0][1] - 0.05 if i + 1 < len(chunks) else D
        b = min(b, c[-1][2] + 0.6)
        out.append((a, b, c))
    return out


CHUNKS = build_chunks()
CAP_Y = 1480


def draw_captions(ctx, t):
    for a, b, c in CHUNKS:
        if a <= t < b:
            words = [w.strip('"') .upper() for w, s, e in c]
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
                text(ctx, word, 0, 0, size, col if active else '#ffffff', lw=16,
                     stroke='#120f1a')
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
        # folder icon
        rrect(ctx, -290, -32, 90, 64, 8)
        paint(ctx, '#f2c94c', lw=4)
        rrect(ctx, -290, -42, 40, 20, 6)
        paint(ctx, '#f2c94c', lw=4)
        text(ctx, 'CASE FILE #004', 40, 0, 64, '#ffffff')
        ctx.restore()
    else:
        ctx.save()
        rrect(ctx, 40, 120, 300, 64, 18)
        ctx.set_source_rgba(0, 0, 0, 0.55)
        ctx.fill()
        rrect(ctx, 58, 136, 44, 32, 5)
        paint(ctx, '#f2c94c', lw=3)
        text(ctx, 'CASE FILE #004', 215, 152, 32, '#ffffff', align='center')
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
    # folder chip
    rrect(ctx, 190, 300, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 330, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 320, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #004', 590, 360, 60, '#ffffff')
    # title
    text(ctx, 'THE $24 MILLION', 540, 560, 104, '#ffd23f', lw=16)
    text(ctx, "McDONALD'S", 540, 690, 124, '#ffffff', lw=16)
    text(ctx, 'MONOPOLY SCAM', 540, 820, 112, '#ffffff', lw=16)
    game_piece(ctx, 330, 1130, 1.05, '$1,000,000', rot=-0.12)
    char(ctx, 800, 1580, 1.05, 0.5, pose='hips', mouth='smirk', brow='sly', look=(-1, 0), bob=False, **JERRY)
    stamp(ctx, 'RIGGED', 360, 1350, 1.0, size=120, rot=-0.15)
    text(ctx, 'He got 37 months.', 540, 1615, 64, '#ffffff', lw=10)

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
    # flash on cuts
    if s.punch and lt < 0.08:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - lt / 0.08))
        ctx.fill()
    # vignette
    g = cairo.RadialGradient(W / 2, H / 2, 500, W / 2, H / 2, 1250)
    g.add_color_stop_rgba(0, 0, 0, 0, 0)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.45)
    ctx.rectangle(0, 0, W, H)
    ctx.set_source(g)
    ctx.fill()
    draw_badge(ctx, t)
    draw_captions(ctx, t)
    # loop: last 0.35s fade toward opening frame colours
    return surf


HITS = [W_at('nobody'), W_at('Ex-cop.'), W_at('$50,000.'), W_at('arrested'), W_at('37'), W_at('About') + 0.6]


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
        for tt in sys.argv[2:]:
            frame(float(tt)).write_to_png(f'/tmp/st_{float(tt):.2f}.png')
    elif mode == 'part':
        i0, i1, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render_range(i0, i1, out)

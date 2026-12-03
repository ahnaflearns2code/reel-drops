"""Case Files #006 - Fat Leonard (Glenn Defense Marine Asia). Renders video (no audio)."""
import json, math, random, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cairo
from toon import *

FPS = 30
VO_END = 43.84
TEASE_A = 43.95
D = 45.7          # >= the 45.67s reusable music track, so the cover frame is the true last frame
WORDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')))

KEY = {'U.S.', 'Navy...', 'steak', 'dinners.', 'Leonard', 'Francis.', 'Fat', 'Leonard.', 'Asia.', 'cash,',
       'luxury', 'hotels,', 'Kobe', 'beef...', 'secret', 'schedules.', 'padded', 'Fuel,', 'tugboats,',
       'sewage.', 'Thirty-five', 'million', 'dollars.', 'Busted', 'twenty', 'thirteen,', 'deal', 'crazy',
       'ankle', 'monitor...', 'vanished.', 'Venezuela.', 'prisoner', 'swap.', 'Fifteen', 'years.', 'bargain.'}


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


# ---------------------------------------------------------------- props
def warship(ctx, x, y, s, t=0.0, label='NAVY'):
    """generic grey warship, waterline at y"""
    ctx.save()
    ctx.translate(x, y + math.sin(t * 1.6) * 6 * s)
    ctx.rotate(math.sin(t * 1.1) * 0.012)
    ctx.scale(s, s)
    # hull
    ctx.move_to(-460, -120)
    ctx.line_to(470, -150)
    ctx.line_to(400, 20)
    ctx.line_to(-420, 20)
    ctx.close_path()
    paint(ctx, '#7d8796', lw=8)
    ctx.move_to(-440, -40)
    ctx.line_to(420, -40)
    paint(ctx, None, stroke='#5c6573', lw=5)
    text(ctx, label, -40, -85, 56, '#ffffff')
    # superstructure
    rrect(ctx, -220, -300, 300, 190, 10)
    paint(ctx, '#9aa4b3', lw=7)
    rrect(ctx, -160, -400, 180, 110, 10)
    paint(ctx, '#aab3c0', lw=7)
    for i in range(4):
        rrect(ctx, -190 + i * 66, -260, 44, 26, 4)
        paint(ctx, '#1d2433', lw=3)
    rrect(ctx, -84, -530, 16, 140, 4)
    paint(ctx, '#5c6573', lw=4)
    ctx.move_to(-140, -500)
    ctx.line_to(0, -500)
    paint(ctx, None, stroke='#5c6573', lw=7)
    # gun
    rrect(ctx, 200, -210, 90, 60, 16)
    paint(ctx, '#8b95a4', lw=6)
    rrect(ctx, 280, -195, 150, 18, 8)
    paint(ctx, '#6c7584', lw=5)
    ctx.restore()


def sea(ctx, t, y0=1250, c1='#1f5f99', c2='#0d2f52'):
    vgrad(ctx, 0, y0, W, H - y0, c1, c2)
    for i in range(9):
        yy = y0 + 30 + i * 70
        ctx.move_to(0, yy)
        for xx in range(0, W + 80, 80):
            ctx.line_to(xx, yy + math.sin(xx / 70 + t * 2 + i) * 8)
        ctx.set_source_rgba(1, 1, 1, 0.12)
        ctx.set_line_width(4)
        ctx.stroke()


def steak(ctx, x, y, s, rot=0.0, plate=True, sizzle=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    if plate:
        ctx.save()
        ctx.scale(1, 0.55)
        ctx.arc(0, 0, 230, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#f4f1ea', lw=7)
        ctx.save()
        ctx.scale(1, 0.55)
        ctx.arc(0, 0, 185, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, None, stroke='#d8d2c4', lw=4)
    ctx.move_to(-150, -10)
    ctx.curve_to(-160, -90, 40, -110, 130, -60)
    ctx.curve_to(190, -20, 150, 70, 60, 70)
    ctx.curve_to(-40, 80, -140, 60, -150, -10)
    paint(ctx, '#8c3b22', lw=7)
    ctx.move_to(-130, -10)
    ctx.curve_to(-120, -70, 20, -85, 110, -50)
    paint(ctx, None, stroke='#f3d9c4', lw=9)
    for i in range(4):
        ctx.move_to(-90 + i * 55, -40)
        ctx.line_to(-50 + i * 55, 30)
        paint(ctx, None, stroke='#5a2414', lw=8)
    if sizzle > 0:
        for i in range(3):
            ph = (sizzle * 0.7 + i * 0.33) % 1
            ctx.move_to(-60 + i * 60, -90 - ph * 160)
            ctx.curve_to(-90 + i * 60, -130 - ph * 160, -30 + i * 60, -170 - ph * 160, -60 + i * 60,
                         -210 - ph * 160)
            ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - ph))
            ctx.set_line_width(12)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
    ctx.restore()


def hotel(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -110, -300, 220, 300, 10)
    paint(ctx, '#e8d5a8', lw=7)
    for r_ in range(5):
        for c in range(3):
            rrect(ctx, -85 + c * 62, -275 + r_ * 50, 44, 32, 4)
            paint(ctx, '#ffd86b' if (r_ + c) % 2 else '#7fa7d9', lw=3)
    rrect(ctx, -130, -340, 260, 50, 10)
    paint(ctx, '#7b2d26', lw=6)
    text(ctx, 'LUXURY', 0, -315, 30, '#ffd23f')
    for i in range(5):
        ctx.save()
        star(ctx, -64 + i * 32, -370, 14, 6, 5)
        paint(ctx, '#ffd23f', lw=3)
        ctx.restore()
    ctx.restore()


def folder(ctx, x, y, s, label='SECRET', sub='SHIP SCHEDULES', rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -230, -200, 160, 60, 14)
    paint(ctx, '#d9a441', lw=6)
    rrect(ctx, -230, -160, 460, 330, 18)
    paint(ctx, '#e9b94f', lw=7)
    rrect(ctx, -180, -110, 360, 60, 8)
    paint(ctx, '#e02424', lw=0)
    text(ctx, label, 0, -80, 44, '#ffffff')
    text(ctx, sub, 0, 10, 36, '#1d1d2b')
    for i in range(3):
        rrect(ctx, -160, 50 + i * 34, 320 - i * 50, 14, 7)
        ctx.set_source_rgba(0.1, 0.1, 0.15, 0.35)
        ctx.fill()
    ctx.restore()


def house(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-260, -200)
    ctx.line_to(0, -400)
    ctx.line_to(260, -200)
    ctx.close_path()
    paint(ctx, '#b5523b', lw=8)
    rrect(ctx, -220, -210, 440, 290, 8)
    paint(ctx, '#f2e3c6', lw=8)
    rrect(ctx, -50, -80, 100, 160, 8)
    paint(ctx, '#7b4a2b', lw=6)
    for xx in (-160, 100):
        rrect(ctx, xx, -170, 70, 70, 6)
        paint(ctx, '#ffd86b', lw=5)
    ctx.restore()


def ankle_monitor(ctx, x, y, s, t, cut=0.0):
    """leg + strap + GPS box. cut 0..1 = strap snapped and falling"""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # leg + foot
    rrect(ctx, -110, -700, 220, 760, 90)
    paint(ctx, '#3d4f7a', lw=8)
    rrect(ctx, -105, -60, 210, 200, 60)
    paint(ctx, '#d9a274', lw=8)
    ctx.move_to(-110, 120)
    ctx.curve_to(-120, 230, 300, 250, 330, 170)
    ctx.curve_to(340, 110, 200, 80, 100, 90)
    ctx.line_to(100, 120)
    ctx.close_path()
    paint(ctx, '#d9a274', lw=8)
    # strap + box
    drop = ease(cut) * 260
    rot = ease(cut) * 0.5
    ctx.save()
    ctx.translate(0, drop)
    ctx.rotate(rot)
    if cut < 0.05:
        rrect(ctx, -120, 0, 240, 56, 20)
        paint(ctx, '#1d1d2b', lw=6)
    else:
        rrect(ctx, -140, 10, 120, 50, 20)
        paint(ctx, '#1d1d2b', lw=6)
        rrect(ctx, 30, 30, 120, 50, 20)
        paint(ctx, '#1d1d2b', lw=6)
    rrect(ctx, -80, -30, 160, 110, 18)
    paint(ctx, '#3a3f4b', lw=7)
    led = '#2bd96b' if cut < 0.05 else ('#ff3030' if int(t * 6) % 2 else '#551010')
    ctx.arc(40, 0, 14, 0, 2 * math.pi)
    paint(ctx, led, lw=3)
    if cut < 0.05:
        glow(ctx, 40, 0, 50, '#2bd96b', 0.4 + 0.2 * math.sin(t * 8))
    text(ctx, 'GPS', -20, 30, 30, '#cfd6e4')
    ctx.restore()
    ctx.restore()


def scissors(ctx, x, y, s, open_amt):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.save()
        ctx.rotate(sgn * (0.08 + 0.35 * open_amt))
        rrect(ctx, -10, -12, 260, 24, 12)
        paint(ctx, '#d7dde8', lw=6)
        ctx.arc(-70, 0, 46, 0, 2 * math.pi)
        paint(ctx, '#e02424', lw=7)
        ctx.arc(-70, 0, 22, 0, 2 * math.pi)
        paint(ctx, '#1b1030', lw=4)
        ctx.restore()
    ctx.arc(0, 0, 10, 0, 2 * math.pi)
    paint(ctx, '#555555', lw=3)
    ctx.restore()


def plane(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -260, -40, 520, 80, 40)
    paint(ctx, '#f4f6fb', lw=7)
    ctx.move_to(-40, -10)
    ctx.line_to(-140, -200)
    ctx.line_to(-80, -200)
    ctx.line_to(60, -10)
    ctx.close_path()
    paint(ctx, '#cfd6e4', lw=6)
    ctx.move_to(-40, 10)
    ctx.line_to(-140, 180)
    ctx.line_to(-80, 180)
    ctx.line_to(60, 10)
    ctx.close_path()
    paint(ctx, '#cfd6e4', lw=6)
    ctx.move_to(-230, -20)
    ctx.line_to(-280, -120)
    ctx.line_to(-220, -120)
    ctx.line_to(-170, -20)
    ctx.close_path()
    paint(ctx, '#cfd6e4', lw=6)
    for i in range(6):
        ctx.arc(-120 + i * 50, -6, 9, 0, 2 * math.pi)
        paint(ctx, '#7fa7d9', lw=3)
    ctx.restore()


def invoice(ctx, x, y, s, t, rows, p):
    """rows = [(label, base, padded, t_start)]"""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -380, -470, 760, 940, 20)
    paint(ctx, '#fffdf4', lw=8)
    rrect(ctx, -380, -470, 760, 120, 20)
    paint(ctx, '#1f2a44', lw=8)
    text(ctx, 'INVOICE: U.S. NAVY', 0, -410, 48, '#ffffff')
    for i, (lab, base, pad, st) in enumerate(rows):
        yy = -260 + i * 170
        text(ctx, lab, -330, yy, 54, '#1d1d2b', align='left')
        if t > st:
            k = ease((t - st) / 0.7)
            v = int(base + (pad - base) * k)
            col = '#1d1d2b' if k < 0.3 else '#e02424'
            text(ctx, '$' * (1 + int(5 * k)), 330, yy, 58, col, align='right')
            if k > 0.95:
                ctx.save()
                ctx.translate(250, yy - 40)
                ctx.rotate(-0.2)
                ctx.move_to(-10, 0)
                ctx.line_to(30, -40)
                ctx.line_to(70, 0)
                paint(ctx, None, stroke='#e02424', lw=10)
                ctx.restore()
        ctx.move_to(-330, yy + 70)
        ctx.line_to(330, yy + 70)
        paint(ctx, None, stroke='#ddd6c6', lw=4)
    if rows and t > rows[-1][3] + 0.4:
        k = ease((t - rows[-1][3] - 0.4) / 0.5)
        tot = int(sum(r[2] for r in rows) * k)
        rrect(ctx, -350, 200, 700, 150, 18)
        paint(ctx, '#ffe3e3', lw=6)
        text(ctx, 'TOTAL', -300, 275, 58, '#1d1d2b', align='left')
        text(ctx, 'OVERBILLED', 300, 275, 50, '#e02424', align='right')
    ctx.restore()


LEO = dict(skin='tan', hair='short', hair_col='#141414', shirt='#1f2a44', pants='#1a1f30', detail='tie',
           tie_col='#e3b341', seed=5)
OFFICER = dict(skin='light', hat='cap', hat_col='#f4f4f4', shirt='#f4f4f4', pants='#1f2a44', detail='badge',
               seed=11)


def leonard(ctx, x, y, s, t, **kw):
    """big-bellied Leonard: belly drawn behind the standard body so the silhouette is wider"""
    o = dict(LEO)
    o.update(kw)
    bob = math.sin(t * 3.2 + o.get('seed', 1)) * 4 * s if o.get('bob', True) else 0
    ty = y - 150 * s + bob
    ctx.save()
    ctx.translate(x, ty - 80 * s)
    ctx.scale(1, 0.85)
    ctx.arc(0, 0, 150 * s, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, o['shirt'], lw=7)
    char(ctx, x, y, s, t, **o)


def map_card(ctx, lab, x, y, size=60, bg='#111111', fg='#ffd23f', k=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = text_w(ctx, lab, size) + 70
    rrect(ctx, -w / 2, -size * 0.8, w, size * 1.6, 24)
    paint(ctx, bg, lw=0)
    text(ctx, lab, 0, 0, size, fg)
    ctx.restore()


# ---------------------------------------------------------------- sets
def set_dark(ctx, c1='#140d1c', c2='#3a0d1c'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


def set_harbor(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#ff9a5a', '#ffd2a0')
    glow(ctx, 760, 520, 300, '#fff3c4', 0.8)
    ctx.arc(760, 520, 120, 0, 2 * math.pi)
    ctx.set_source_rgba(*hx('#fff1b8'))
    ctx.fill()
    # distant skyline (Asian port)
    r = random.Random(2)
    x = 0
    while x < W:
        w = r.uniform(50, 110)
        h = r.uniform(120, 380)
        ctx.rectangle(x, 1250 - h, w, h)
        ctx.set_source_rgba(0.35, 0.25, 0.35, 0.55)
        ctx.fill()
        x += w + 6
    for cx in (140, 940):
        ctx.move_to(cx, 1250)
        ctx.line_to(cx, 820)
        ctx.line_to(cx + 160, 820)
        paint(ctx, None, stroke='#4a3a4a', lw=10)
    sea(ctx, t, 1250, '#2a6aa0', '#0f3358')


def set_dining(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#3b1d2e', '#1a0d18')
    # chandelier glow + wallpaper stripes
    for i in range(12):
        ctx.rectangle(i * 90, 0, 45, 1300)
        ctx.set_source_rgba(1, 0.85, 0.6, 0.04)
        ctx.fill()
    glow(ctx, 540, 260, 420, '#ffd27a', 0.45)
    for i in range(5):
        ctx.arc(380 + i * 80, 300 + (i % 2) * 20, 16, 0, 2 * math.pi)
        paint(ctx, '#fff1b8', lw=3)
    # tablecloth
    rrect(ctx, -20, 1150, W + 40, 800, 30)
    paint(ctx, '#f6efe2', lw=8)
    ctx.rectangle(0, 1150, W, 18)
    ctx.set_source_rgba(0.8, 0.1, 0.15, 0.7)
    ctx.fill()


def set_office(ctx, t, wall='#cfd8e6', wall2='#a9b6cc'):
    vgrad(ctx, 0, 0, W, H, wall, wall2)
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


# ---------------------------------------------------------------- shots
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


@shot(0.0, 2.8, z0=1.08, z1=1.0, pan=(0, -15), punch=False)
def s_hook(ctx, t, lt):
    # frame 1 = the shocking thing: a U.S. Navy warship with a price tag, being paid off
    set_harbor(ctx, t)
    warship(ctx, 560, 1230, 1.0, t, label='U.S. NAVY')
    hit = W_at('U.S.')
    pulse = 1.0 + (0.18 * (1 - ease((t - hit) / 0.3)) if t > hit else 0)
    price_tag(ctx, 540, 640, 1.0 * pulse, t, sold=(t - hit) if t > hit else 0.0)
    # headline from frame 1, matching the spoken line
    rrect(ctx, 90, 250, 900, 230, 30)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'HE BOUGHT', 540, 315, 92, '#ffffff')
    text(ctx, 'THE U.S. NAVY', 540, 415, 92, '#ffd23f')
    # payoff already happening: Leonard hands cash to an officer
    leonard(ctx, 290, 1720, 1.0, t, pose='give', give_side=1, mouth='grin', brow='sly', look=(1, 0))
    char(ctx, 800, 1720, 1.0, t, pose='give', give_side=-1, mouth='grin', brow='up', look=(-1, 0), **OFFICER)
    for i in range(3):
        cash(ctx, 545 + math.sin(t * 6 + i) * 25, 1330 - i * 22 + math.sin(t * 9 + i) * 8, 0.9,
             rot=-0.2 + i * 0.15 + math.sin(t * 5) * 0.1)


@shot(2.8, 4.95, z0=1.25, z1=1.0, pan=(0, 20))
def s_steak(ctx, t, lt):
    # second jolt = biggest moment of the opening: giant steak slams down, cash pours
    set_dining(ctx, t)
    money_rain(ctx, t, 30, 9, t0=2.8, speed=900)
    st = W_at('steak')
    if t > st - 0.15:
        p = min(1, (t - st + 0.15) / 0.15)
        y = -500 + (1150 + 500) * p
        sq = 1.0 + (0.12 * (1 - ease((t - st) / 0.25)) if t > st else 0)
        ctx.save()
        ctx.translate(540, y)
        ctx.scale(sq, 2 - sq)
        steak(ctx, 0, 0, 2.0, rot=-0.05, sizzle=t)
        ctx.restore()
    for xx, sd in ((170, 1), (910, -1)):
        char(ctx, xx, 1760, 0.95, t, pose='up', mouth='grin', brow='up', look=(sd, 0), **OFFICER)
    if t > W_at('dinners.'):
        stamp(ctx, 'STEAK DINNERS', 540, 470, t - W_at('dinners.'), col='#e02424', size=100, rot=-0.07)
    else:
        text(ctx, 'FOR NAVY OFFICERS', 540, 470, 70, '#ffd23f', lw=12)


@shot(4.95, 7.6, z0=1.0, z1=1.14)
def s_name(ctx, t, lt):
    set_dark(ctx, '#1d2a4a', '#0d1426')
    glow(ctx, 540, 1000, 600, '#ffd23f', 0.22)
    # mugshot-style height lines
    for i in range(8):
        yy = 560 + i * 110
        ctx.move_to(80, yy)
        ctx.line_to(1000, yy)
        ctx.set_source_rgba(1, 1, 1, 0.08)
        ctx.set_line_width(3)
        ctx.stroke()
    leonard(ctx, 540, 1880, 1.45, t, mouth='smirk', brow='sly', look=(0, 0), pose='hips')
    k = pop(t - W_at('Leonard'), 0.3)
    if t > W_at('Leonard'):
        ctx.save()
        ctx.translate(540, 420)
        ctx.scale(k, k)
        rrect(ctx, -380, -80, 760, 160, 26)
        paint(ctx, '#fff3bf', lw=8)
        text(ctx, 'LEONARD FRANCIS', 0, -18, 70, '#1d1d2b')
        text(ctx, 'NAVY CONTRACTOR', 0, 42, 34, '#b3262d')
        ctx.restore()
    if t > W_at('Fat'):
        stamp(ctx, '"FAT LEONARD"', 540, 660, t - W_at('Fat'), col='#e02424', size=88, rot=-0.06)


PORTS = [(300, 1000, 'JAPAN'), (520, 1260, 'HONG KONG'), (640, 1500, 'PHILIPPINES'), (360, 1530, 'THAILAND'),
         (470, 1720, 'SINGAPORE')]


@shot(7.6, 10.65, z0=1.12, z1=1.0, pan=(-20, 10))
def s_map(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#5fb7e8', '#2f7fb8')
    # stylised East/South-East Asia land masses
    ctx.move_to(-20, 560)
    ctx.curve_to(200, 520, 380, 700, 360, 900)
    ctx.curve_to(340, 1150, 420, 1300, 330, 1450)
    ctx.curve_to(300, 1600, 430, 1700, 470, 1760)
    ctx.line_to(-20, 1760)
    ctx.close_path()
    paint(ctx, '#e9d8a6', lw=8)
    ctx.move_to(780, 700)
    ctx.curve_to(860, 820, 820, 980, 740, 1060)
    ctx.curve_to(700, 1000, 720, 820, 780, 700)
    paint(ctx, '#e9d8a6', lw=7)
    ctx.move_to(640, 1380)
    ctx.curve_to(700, 1420, 720, 1560, 660, 1600)
    ctx.curve_to(620, 1540, 600, 1420, 640, 1380)
    paint(ctx, '#e9d8a6', lw=7)
    for i, (px, py, lab) in enumerate(PORTS):
        st = 7.8 + i * 0.35
        if t > st:
            k = pop(t - st, 0.25)
            ctx.arc(px + 120, py - 120, 20 * k, 0, 2 * math.pi)
            paint(ctx, '#e02424', lw=5)
            text(ctx, lab, px + 120, py - 70, 30, '#1d1d2b', lw=0)
    # ships sailing between ports
    for i in range(3):
        ph = (lt * 0.35 + i * 0.33) % 1
        x0, y0 = 440 + i * 30, 1640 - i * 200
        sx, sy = x0 + ph * 300, y0 - ph * 420
        warship(ctx, sx, sy, 0.13, t, label='')
    k = pop(lt - 0.1, 0.3)
    ctx.save()
    ctx.translate(540, 330)
    ctx.scale(k, k)
    rrect(ctx, -460, -100, 920, 200, 28)
    paint(ctx, '#111111', lw=0)
    text(ctx, 'GLENN DEFENSE', 0, -38, 64, '#ffd23f')
    text(ctx, 'MARINE ASIA', 0, 42, 64, '#ffd23f')
    ctx.restore()
    if t > W_at('refueled'):
        map_card(ctx, 'FUELS NAVY SHIPS', 700, 560, 44, '#ffffff', '#1d1d2b', pop(t - W_at('refueled')))


@shot(10.65, 14.8, z0=1.0, z1=1.1, pan=(15, 0))
def s_bribes(ctx, t, lt):
    set_dining(ctx, t)
    char(ctx, 280, 1740, 1.05, t, mouth='grin' if t > W_at('cash,') else 'smile', brow='up', look=(1, 0),
         pose='up' if t > W_at('Kobe') else 'down', **OFFICER)
    leonard(ctx, 830, 1740, 1.05, t, pose='give', give_side=-1, mouth='grin', brow='sly', look=(-1, 0))
    text(ctx, 'NAVY OFFICER', 280, 1040, 40, '#ffffff', lw=8)
    items = [('cash,', 'CASH'), ('hotels,', 'HOTELS'), ('Kobe', 'KOBE BEEF')]
    for i, (w, lab) in enumerate(items):
        st = W_at(w) - 0.05
        if t < st:
            continue
        k = pop(t - st, 0.3)
        cx = 200 + i * 340
        cy = 640 + math.sin(lt * 2 + i) * 12
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(k, k)
        ctx.arc(0, 0, 150, 0, 2 * math.pi)
        paint(ctx, '#fff7e0', lw=8)
        if i == 0:
            for j in range(3):
                cash(ctx, 0, 30 - j * 26, 0.9, rot=-0.15 + j * 0.12)
        elif i == 1:
            hotel(ctx, 0, 120, 0.62)
        else:
            steak(ctx, 0, 20, 0.5, plate=True, sizzle=t)
        text(ctx, lab, 0, 200, 46, '#ffd23f', lw=10)
        ctx.restore()


@shot(14.8, 17.2, z0=1.18, z1=1.0)
def s_secret(ctx, t, lt):
    set_dark(ctx, '#0a0f1c', '#141a2e')
    # desk lamp cone
    ctx.move_to(400, 0)
    ctx.line_to(80, 1500)
    ctx.line_to(1000, 1500)
    ctx.line_to(680, 0)
    ctx.close_path()
    ctx.set_source_rgba(1, 0.95, 0.7, 0.1)
    ctx.fill()
    # hand slides folder across
    p = ease(min(1, lt / 0.9))
    folder(ctx, 900 - 360 * p, 900, 1.25, rot=-0.06 + 0.06 * p)
    ctx.save()
    ctx.translate(1080 - 360 * p + 120, 1080)
    rrect(ctx, 0, -50, 420, 100, 50)
    paint(ctx, '#f4f4f4', lw=7)
    ctx.arc(0, 0, 60, 0, 2 * math.pi)
    paint(ctx, '#f6c9a0', lw=7)
    ctx.restore()
    if t > W_at('schedules.') - 0.2:
        stamp(ctx, 'CLASSIFIED', 540, 440, t - W_at('schedules.') + 0.2, col='#e02424', size=110, rot=-0.1)
    text(ctx, 'shh...', 230, 300, 80, '#8ea2c8', italic=True) if lt > 0.3 else None


@shot(17.2, 21.75, z0=1.0, z1=1.12, pan=(0, -20))
def s_bills(ctx, t, lt):
    set_office(ctx, t, '#f3e6d0', '#d8c4a4')
    rows = [('FUEL', 120_000, 480_000, W_at('Fuel,')), ('TUGBOATS', 30_000, 210_000, W_at('tugboats,')),
            ('SEWAGE', 8_000, 96_000, W_at('sewage.'))]
    invoice(ctx, 540, 860, 1.0, t, rows, lt)
    leonard(ctx, 880, 1700, 0.8, t, pose='point', mouth='smirk', brow='sly', look=(-1, 0))
    if t > W_at('padded'):
        stamp(ctx, 'PADDED', 300, 1380, t - W_at('padded'), col='#e02424', size=100, rot=-0.14)


GUESS_A, GUESS_B = 21.85, W_at('Thirty-five') - 0.02


@shot(21.75, 24.95, z0=1.0, z1=1.14)
def s_amount(ctx, t, lt):
    set_dark(ctx, '#0b3d2e', '#06201a')
    if t < GUESS_B:
        warship(ctx, 540, 1250, 0.8, t, label='U.S. NAVY')
        k = pop(t - GUESS_A, 0.15)
        ctx.save()
        ctx.translate(540, 620)
        ctx.scale(k, k)
        rrect(ctx, -440, -90, 880, 180, 30)
        paint(ctx, '#ffd23f', lw=8)
        text(ctx, 'GUESS THE TOTAL?', 0, 0, 80, '#111111')
        ctx.restore()
    else:
        money_rain(ctx, t, 26, 17, t0=GUESS_B, speed=520)
        lt2 = t - GUESS_B
        v = int(35_000_000 * ease(lt2 / 1.2))
        k = pop(lt2, 0.3)
        ctx.save()
        ctx.translate(540, 760)
        ctx.scale(k, k)
        rrect(ctx, -480, -150, 960, 300, 36)
        paint(ctx, '#000000', lw=0)
        text(ctx, f'${v:,}', 0, -20, 136, '#7CFC8A', lw=14)
        text(ctx, 'BILLED TO THE NAVY', 0, 95, 54, '#ffffff', lw=8)
        ctx.restore()


@shot(24.95, 27.05, z0=1.12, z1=1.0)
def s_busted(ctx, t, lt):
    set_night(ctx, t)
    police_lights(ctx, t)
    leonard(ctx, 540, 1760, 1.15, t, pose='up', mouth='o', brow='up')
    stamp(ctx, 'BUSTED', 540, 430, t - W_at('Busted'), size=150)
    if t > W_at('twenty'):
        map_card(ctx, 'SAN DIEGO, 2013', 540, 680, 60, '#111111', '#ffd23f', pop(t - W_at('twenty')))
    police_lights(ctx, t + 0.25, 0.35)


@shot(27.05, 28.8, z0=1.0, z1=1.1, pan=(-15, 0))
def s_home(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#8ecae6', '#cde8f5')
    ctx.rectangle(0, 1300, W, 620)
    ctx.set_source_rgba(*hx('#7cb26a'))
    ctx.fill()
    house(ctx, 540, 1300, 1.5)
    stamp(ctx, 'PLEA DEAL', 540, 420, lt, col='#1d3557', size=110, rot=-0.06)
    if t > W_at('waited'):
        map_card(ctx, 'HOUSE ARREST', 540, 1560, 70, '#111111', '#ffffff', pop(t - W_at('waited')))


@shot(28.8, 30.95, z0=1.2, z1=1.0)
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


@shot(30.95, 35.7, z0=1.0, z1=1.14, pan=(0, 25))
def s_ankle(ctx, t, lt):
    set_dark(ctx, '#5a4a6e', '#2a2036')
    ctx.rectangle(0, 1260, W, 660)
    ctx.set_source_rgba(*hx('#7a5f4a'))
    ctx.fill()
    st = W_at('cut')
    cut = 0 if t < st + 0.15 else min(1, (t - st - 0.15) / 0.6)
    gone = 0 if t < W_at('vanished.') else min(1, (t - W_at('vanished.')) / 0.4)
    ctx.push_group()
    ankle_monitor(ctx, 540, 960, 1.3, t, cut=cut)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(1 - 0.85 * gone)
    if t > st - 0.6:
        o = 1 - min(1, max(0, t - st + 0.6) / 0.6)
        if t < st + 0.6:
            scissors(ctx, 290, 1000, 1.3, o)
    map_card(ctx, 'SEPT 2022', 540, 330, 64, '#111111', '#ffd23f', pop(lt - 0.1))
    if t > W_at('sentencing,'):
        map_card(ctx, '3 WEEKS BEFORE SENTENCING', 540, 470, 40, '#ffffff', '#1d1d2b', pop(t - W_at('sentencing,')))
    if cut > 0:
        stamp(ctx, 'GPS OFF', 540, 700, t - st - 0.15, col='#e02424', size=110, rot=0.08)
    if gone > 0:
        stamp(ctx, 'VANISHED', 540, 960, t - W_at('vanished.'), col='#ff922b', size=120, rot=-0.08)


@shot(35.7, 37.5, z0=1.12, z1=1.0, pan=(0, -15))
def s_venezuela(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#5fb7e8', '#2f7fb8')
    ctx.move_to(-20, 700)
    ctx.curve_to(300, 640, 700, 720, 1100, 640)
    ctx.line_to(1100, 1900)
    ctx.line_to(-20, 1900)
    ctx.close_path()
    paint(ctx, '#bfd89a', lw=8)
    # dashed escape route arriving from the top-left
    p = ease(min(1, lt / 0.8))
    ctx.set_dash([24, 18])
    ctx.move_to(40, 200)
    ctx.curve_to(200, 400, 400, 500, 40 + 520 * p, 200 + 760 * p)
    ctx.set_source_rgba(*hx('#e02424'))
    ctx.set_line_width(10)
    ctx.stroke()
    ctx.set_dash([])
    pp = back_out(min(1, max(0, lt - 0.6) / 0.4))
    ctx.save()
    ctx.translate(560, 960 - (1 - pp) * 400)
    ctx.move_to(0, 0)
    ctx.curve_to(-70, -80, -70, -150, 0, -150)
    ctx.curve_to(70, -150, 70, -80, 0, 0)
    paint(ctx, '#e02424', lw=7)
    ctx.arc(0, -105, 22, 0, 2 * math.pi)
    paint(ctx, '#ffffff', lw=0)
    ctx.restore()
    text(ctx, 'VENEZUELA', 560, 1060, 80, '#1d1d2b', lw=0)
    if t > W_at('Caught'):
        stamp(ctx, 'CAUGHT', 540, 440, t - W_at('Caught'), col='#1d3557', size=130, rot=-0.06)


@shot(37.5, 40.5, z0=1.0, z1=1.12, pan=(20, 0))
def s_swap(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#f7a072', '#ffd6a5')
    ctx.rectangle(0, 1250, W, 670)
    ctx.set_source_rgba(*hx('#3a3f4b'))
    ctx.fill()
    for i in range(6):
        rrect(ctx, (i * 220 - lt * 40) % 1300 - 100, 1560, 140, 18, 8)
        ctx.set_source_rgba(1, 1, 1, 0.7)
        ctx.fill()
    plane(ctx, 540, 900, 1.3)
    # two figures walking past each other
    p = ease(min(1, lt / 2.6))
    leonard(ctx, 980 - 520 * p, 1700, 0.85, t, pose='down', mouth='frown', brow='sad', look=(-1, 0))
    char(ctx, 100 + 520 * p, 1700, 0.85, t, skin='tan', hair='short', hair_col='#333333', shirt='#6c757d',
         pants='#343a40', mouth='smile', look=(1, 0), seed=21)
    k = pop(lt - 0.2)
    ctx.save()
    ctx.translate(540, 1170)
    ctx.scale(k, k)
    ctx.move_to(-220, 0)
    ctx.line_to(220, 0)
    paint(ctx, None, stroke='#ffffff', lw=12)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 220, 0)
        ctx.line_to(sgn * 170, -40)
        ctx.move_to(sgn * 220, 0)
        ctx.line_to(sgn * 170, 40)
        paint(ctx, None, stroke='#ffffff', lw=12)
    ctx.restore()
    if t > W_at('prisoner'):
        stamp(ctx, 'PRISONER SWAP', 540, 430, t - W_at('prisoner'), col='#e02424', size=96, rot=-0.06)
        map_card(ctx, 'DEC 2023', 540, 620, 56, '#111111', '#ffd23f', pop(t - W_at('prisoner') - 0.3))


@shot(40.5, TEASE_A, z0=1.12, z1=1.0)
def s_sentence(ctx, t, lt):
    set_dark(ctx, '#1b1030', '#3a0d1c')
    leonard(ctx, 540, 1830, 1.25, t, pose='down', mouth='frown', brow='sad')
    bars(ctx, 40, 1040, 820, 1900, n=9)
    if t > W_at('Fifteen'):
        stamp(ctx, '15 YEARS', 540, 430, t - W_at('Fifteen'), col='#ff922b', size=130, rot=0.06)
    if t > W_at('bargain.') - 0.1:
        stamp(ctx, 'A BARGAIN?', 540, 650, t - W_at('bargain.') + 0.1, col='#e02424', size=110, rot=-0.08)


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
    text(ctx, 'The bank that opened', 0, -60, 62, '#1d1d2b')
    text(ctx, 'millions of accounts', 0, 30, 62, '#1d1d2b')
    text(ctx, '...nobody asked for', 0, 160, 62, '#b3262d')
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
    text(ctx, 'CASE FILE #006', 215, 152, 32, '#ffffff', align='center')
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
    text(ctx, 'CASE FILE #006', 590, 360, 60, '#ffffff')
    text(ctx, 'THE $35 MILLION', 540, 560, 104, '#ffd23f', lw=16)
    text(ctx, 'U.S. NAVY', 540, 690, 120, '#ffffff', lw=16)
    text(ctx, 'BRIBERY SCAM', 540, 820, 110, '#ffffff', lw=16)
    warship(ctx, 560, 1230, 0.62, 0.3, label='NAVY')
    leonard(ctx, 320, 1600, 0.95, 0.5, pose='give', give_side=1, mouth='grin', brow='sly', look=(1, 0), bob=False)
    steak(ctx, 650, 1330, 0.6, rot=-0.08)
    stamp(ctx, 'BUSTED', 780, 1000, 1.0, size=110, rot=0.12)
    text(ctx, 'Then he cut off his ankle monitor.', 540, 1630, 52, '#ffffff', lw=10)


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


HITS = [W_at('U.S.'), W_at('steak'), W_at('Navy...'), W_at('Fat'), W_at('schedules.'), W_at('padded'), W_at('Thirty-five'), W_at('Busted'),
        W_at('cut') + 0.15, W_at('Caught'), W_at('prisoner'), W_at('Fifteen')]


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

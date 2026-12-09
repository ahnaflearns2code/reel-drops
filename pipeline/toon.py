"""Cartoon drawing helpers (pycairo) for Case Files episodes."""
import math, random
import cairo

W, H = 1080, 1920
INK = (0.09, 0.08, 0.14)


def hx(c, a=1.0):
    c = c.lstrip('#')
    return (int(c[0:2], 16) / 255, int(c[2:4], 16) / 255, int(c[4:6], 16) / 255, a)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def back_out(x, s=1.70158):
    x = max(0.0, min(1.0, x)) - 1
    return x * x * ((s + 1) * x + s) + 1


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def paint(ctx, fill, stroke=INK, lw=6):
    if fill is not None:
        ctx.set_source_rgba(*(hx(fill) if isinstance(fill, str) else fill))
        if stroke is not None:
            ctx.fill_preserve()
        else:
            ctx.fill()
    if stroke is not None:
        ctx.set_source_rgba(*(hx(stroke) if isinstance(stroke, str) else stroke))
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()


def vgrad(ctx, x, y, w, h, c1, c2):
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, *hx(c1))
    g.add_color_stop_rgba(1, *hx(c2))
    ctx.rectangle(x, y, w, h)
    ctx.set_source(g)
    ctx.fill()


def glow(ctx, x, y, r, col, a=0.5):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    c = hx(col)
    g.add_color_stop_rgba(0, c[0], c[1], c[2], a)
    g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    ctx.set_source(g)
    ctx.fill()


def text(ctx, s, x, y, size, col='#ffffff', stroke='#16131f', lw=0, font='Poppins',
         bold=True, align='center', italic=False):
    ctx.select_font_face(font, cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    ext = ctx.text_extents(s)
    if align == 'center':
        tx = x - ext.width / 2 - ext.x_bearing
    elif align == 'left':
        tx = x - ext.x_bearing
    else:
        tx = x - ext.width - ext.x_bearing
    ty = y - ext.height / 2 - ext.y_bearing
    ctx.move_to(tx, ty)
    ctx.text_path(s)
    if lw:
        ctx.set_source_rgba(*hx(stroke))
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    ctx.set_source_rgba(*hx(col))
    ctx.fill()
    return ext.width


def text_w(ctx, s, size, font='Poppins'):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    return ctx.text_extents(s).x_advance


# ---------------------------------------------------------------- characters
SKIN = {'light': '#f6c9a0', 'tan': '#d9a274', 'brown': '#9c6644', 'pale': '#ffe0c2'}


def blink_open(t, seed):
    ph = (t * 0.55 + seed * 0.37) % 3.1
    return 0.08 if ph < 0.12 else 1.0


def head(ctx, x, y, r, t, o):
    seed = o.get('seed', 1)
    skin = SKIN.get(o.get('skin', 'light'), o.get('skin', '#f6c9a0'))
    # ears
    for sx in (-1, 1):
        ctx.arc(x + sx * r * 0.96, y + r * 0.08, r * 0.17, 0, 2 * math.pi)
        paint(ctx, skin, lw=5)
    ctx.arc(x, y, r, 0, 2 * math.pi)
    paint(ctx, skin, lw=7)
    # cheek shading
    ctx.save()
    ctx.arc(x, y, r - 4, 0, 2 * math.pi)
    ctx.clip()
    glow(ctx, x - r * 0.35, y + r * 0.3, r * 0.35, '#ff7a6b', 0.25 if o.get('blush') else 0.12)
    glow(ctx, x + r * 0.35, y + r * 0.3, r * 0.35, '#ff7a6b', 0.25 if o.get('blush') else 0.12)
    ctx.restore()
    hair = o.get('hair')
    if hair == 'short':
        ctx.save()
        ctx.arc(x, y, r + 2, math.pi * 1.05, math.pi * 1.95)
        ctx.close_path()
        paint(ctx, o.get('hair_col', '#3b2a20'), lw=6)
        ctx.restore()
    elif hair == 'bun':
        hc = o.get('hair_col', '#2a1a12')
        ctx.arc(x, y - r * 1.02, r * 0.36, 0, 2 * math.pi)
        paint(ctx, hc, lw=6)
        ctx.move_to(x - r * 1.0, y + r * 0.1)
        ctx.curve_to(x - r * 1.05, y - r * 1.25, x + r * 1.05, y - r * 1.25, x + r * 1.0, y + r * 0.1)
        ctx.curve_to(x + r * 0.75, y - r * 0.55, x - r * 0.75, y - r * 0.55, x - r * 1.0, y + r * 0.1)
        paint(ctx, hc, lw=6)
    elif hair == 'side':
        ctx.move_to(x - r * 0.98, y - r * 0.05)
        ctx.curve_to(x - r * 1.0, y - r * 1.2, x + r * 1.1, y - r * 1.25, x + r * 0.98, y - r * 0.1)
        ctx.curve_to(x + r * 0.6, y - r * 0.6, x - r * 0.2, y - r * 0.75, x - r * 0.98, y - r * 0.05)
        paint(ctx, o.get('hair_col', '#8a8a8a'), lw=6)
    # eyes
    ey = y - r * 0.05
    op = blink_open(t, seed) * o.get('eye_open', 1.0)
    look = o.get('look', (0, 0))
    if o.get('shades'):
        for sx in (-1, 1):
            rrect(ctx, x + sx * r * 0.36 - r * 0.27, ey - r * 0.16, r * 0.54, r * 0.3, r * 0.1)
            paint(ctx, '#141414', lw=5)
        ctx.move_to(x - r * 0.1, ey - r * 0.05)
        ctx.line_to(x + r * 0.1, ey - r * 0.05)
        paint(ctx, None, lw=5)
        glow(ctx, x - r * 0.42, ey - r * 0.08, r * 0.12, '#ffffff', 0.6)
    else:
        for sx in (-1, 1):
            ex = x + sx * r * 0.34
            ctx.save()
            ctx.translate(ex, ey)
            ctx.scale(1, max(0.06, op))
            ctx.arc(0, 0, r * 0.19, 0, 2 * math.pi)
            ctx.restore()
            paint(ctx, '#ffffff', lw=5)
            if op > 0.3:
                ctx.arc(ex + look[0] * r * 0.07, ey + look[1] * r * 0.07, r * 0.095, 0, 2 * math.pi)
                paint(ctx, '#1d1a26', stroke=None)
                ctx.arc(ex + look[0] * r * 0.07 + r * 0.03, ey + look[1] * r * 0.07 - r * 0.04,
                        r * 0.03, 0, 2 * math.pi)
                paint(ctx, '#ffffff', stroke=None)
    # brows
    br = o.get('brow', 'neutral')
    for sx in (-1, 1):
        bx = x + sx * r * 0.34
        by = ey - r * 0.3
        if br == 'angry':
            a, b = (by - r * 0.06, by + r * 0.06) if sx < 0 else (by + r * 0.06, by - r * 0.06)
        elif br == 'sly':
            a, b = (by + r * 0.02, by - r * 0.08) if sx < 0 else (by - r * 0.08, by + r * 0.02)
        elif br == 'up':
            a = b = by - r * 0.1
        elif br == 'sad':
            a, b = (by + r * 0.05, by - r * 0.05) if sx < 0 else (by - r * 0.05, by + r * 0.05)
        else:
            a = b = by
        ctx.move_to(bx - r * 0.17, a)
        ctx.line_to(bx + r * 0.17, b)
        paint(ctx, None, lw=r * 0.07)
    # nose
    ctx.arc(x, y + r * 0.16, r * 0.11, 0, 2 * math.pi)
    paint(ctx, skin, lw=4)
    # mustache
    if o.get('stache'):
        ctx.move_to(x - r * 0.42, y + r * 0.36)
        ctx.curve_to(x - r * 0.3, y + r * 0.2, x - r * 0.05, y + r * 0.22, x, y + r * 0.3)
        ctx.curve_to(x + r * 0.05, y + r * 0.22, x + r * 0.3, y + r * 0.2, x + r * 0.42, y + r * 0.36)
        ctx.curve_to(x + r * 0.2, y + r * 0.38, x + r * 0.05, y + r * 0.34, x, y + r * 0.36)
        ctx.curve_to(x - r * 0.05, y + r * 0.34, x - r * 0.2, y + r * 0.38, x - r * 0.42, y + r * 0.36)
        paint(ctx, o.get('stache_col', '#4a3428'), lw=4)
    # mouth
    m = o.get('mouth', 'smile')
    my = y + r * 0.5
    if o.get('talk'):
        amt = 0.5 + 0.5 * math.sin(t * 22 + seed)
        ctx.save()
        ctx.translate(x, my)
        ctx.scale(1, 0.25 + 0.75 * amt)
        ctx.arc(0, 0, r * 0.16, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#5a1e24', lw=5)
    elif m == 'smile':
        ctx.arc(x, my - r * 0.12, r * 0.2, math.pi * 0.2, math.pi * 0.8)
        paint(ctx, None, lw=r * 0.06)
    elif m == 'grin':
        ctx.move_to(x - r * 0.28, my - r * 0.06)
        ctx.curve_to(x - r * 0.1, my + r * 0.18, x + r * 0.1, my + r * 0.18, x + r * 0.28, my - r * 0.06)
        ctx.close_path()
        paint(ctx, '#ffffff', lw=5)
    elif m == 'smirk':
        ctx.move_to(x - r * 0.18, my)
        ctx.curve_to(x, my + r * 0.05, x + r * 0.15, my, x + r * 0.26, my - r * 0.12)
        paint(ctx, None, lw=r * 0.06)
    elif m == 'o':
        ctx.save()
        ctx.translate(x, my)
        ctx.scale(0.8, 1)
        ctx.arc(0, 0, r * 0.14, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#5a1e24', lw=5)
    elif m == 'flat':
        ctx.move_to(x - r * 0.18, my)
        ctx.line_to(x + r * 0.18, my)
        paint(ctx, None, lw=r * 0.06)
    elif m == 'frown':
        ctx.arc(x, my + r * 0.15, r * 0.18, math.pi * 1.2, math.pi * 1.8)
        paint(ctx, None, lw=r * 0.06)
    # hats
    hat = o.get('hat')
    if hat == 'cap':
        ctx.move_to(x - r * 0.95, y - r * 0.35)
        ctx.curve_to(x - r * 0.9, y - r * 1.25, x + r * 0.9, y - r * 1.25, x + r * 0.95, y - r * 0.35)
        ctx.close_path()
        paint(ctx, o.get('hat_col', '#1f2a44'), lw=6)
        rrect(ctx, x - r * 1.0, y - r * 0.45, r * 2.0, r * 0.18, r * 0.08)
        paint(ctx, '#151c30', lw=5)
        ctx.arc(x, y - r * 0.72, r * 0.16, 0, 2 * math.pi)
        paint(ctx, '#f2c94c', lw=4)
    elif hat == 'fedora':
        ctx.save()
        ctx.translate(x, y - r * 0.62)
        ctx.scale(1, 0.28)
        ctx.arc(0, 0, r * 1.35, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, o.get('hat_col', '#2b2b33'), lw=6)
        ctx.move_to(x - r * 0.72, y - r * 0.6)
        ctx.curve_to(x - r * 0.75, y - r * 1.45, x + r * 0.75, y - r * 1.45, x + r * 0.72, y - r * 0.6)
        ctx.close_path()
        paint(ctx, o.get('hat_col', '#2b2b33'), lw=6)
        rrect(ctx, x - r * 0.74, y - r * 0.82, r * 1.48, r * 0.18, 4)
        paint(ctx, '#8b1e2d', lw=4)


def body(ctx, x, y, s, t, o):
    """Feet at (x, y)."""
    col = o.get('shirt', '#3d6bd6')
    pants = o.get('pants', '#2a2f45')
    bob = math.sin(t * 3.2 + o.get('seed', 1)) * 4 * s if o.get('bob', True) else 0
    hop = o.get('hop', 0)
    y = y - hop
    # legs
    for sx in (-1, 1):
        rrect(ctx, x + sx * 32 * s - 22 * s, y - 150 * s, 44 * s, 150 * s, 18 * s)
        paint(ctx, pants, lw=6)
        ctx.save()
        ctx.translate(x + sx * 38 * s, y - 6 * s)
        ctx.scale(1, 0.5)
        ctx.arc(0, 0, 34 * s, 0, 2 * math.pi)
        ctx.restore()
        paint(ctx, '#2a2222', lw=5)
    ty = y - 150 * s + bob
    # torso
    rrect(ctx, x - 88 * s, ty - 190 * s, 176 * s, 200 * s, 60 * s)
    paint(ctx, col, lw=7)
    det = o.get('detail')
    if det == 'tie':
        ctx.move_to(x, ty - 180 * s)
        ctx.line_to(x - 16 * s, ty - 150 * s)
        ctx.line_to(x, ty - 60 * s)
        ctx.line_to(x + 16 * s, ty - 150 * s)
        ctx.close_path()
        paint(ctx, o.get('tie_col', '#b3262d'), lw=4)
    if det == 'badge':
        ctx.save()
        ctx.translate(x - 42 * s, ty - 130 * s)
        star(ctx, 0, 0, 22 * s, 10 * s, 5)
        paint(ctx, '#f2c94c', lw=4)
        ctx.restore()
        rrect(ctx, x + 10 * s, ty - 150 * s, 62 * s, 22 * s, 6 * s)
        paint(ctx, '#f4f4f4', lw=3)
    if det == 'vest':
        ctx.move_to(x - 40 * s, ty - 188 * s)
        ctx.line_to(x, ty - 90 * s)
        ctx.line_to(x + 40 * s, ty - 188 * s)
        paint(ctx, None, lw=6)
    if o.get('label'):
        text(ctx, o['label'], x, ty - 80 * s, 30 * s, '#ffffff', lw=6 * s)
    # arms
    pose = o.get('pose', 'down')
    sw = math.sin(t * 2.4 + o.get('seed', 1)) * 0.06
    shoulders = [(x - 82 * s, ty - 160 * s, -1), (x + 82 * s, ty - 160 * s, 1)]
    hands = []
    for (sx0, sy0, side) in shoulders:
        if pose == 'down':
            ang = math.pi / 2 + side * (0.25 + sw)
        elif pose == 'hips':
            ang = math.pi / 2 + side * 0.9
        elif pose == 'up':
            ang = -math.pi / 2 + side * (0.55 + sw * 2)
        elif pose == 'give':
            ang = math.pi / 2 + side * 1.3 if side == o.get('give_side', 1) else math.pi / 2 + side * 0.2
        elif pose == 'point':
            ang = math.pi / 2 + side * 1.45 if side == 1 else math.pi / 2 - 0.25
        elif pose == 'cross':
            ang = math.pi / 2 - side * 1.1
        elif pose == 'shrug':
            ang = -math.pi / 2 + side * 1.9
        else:
            ang = math.pi / 2
        L = 150 * s
        hxp, hyp = sx0 + math.cos(ang) * L * (-1 if False else 1), sy0 + math.sin(ang) * L
        if pose == 'down' or pose == 'hips' or (pose == 'give' and side != o.get('give_side', 1)):
            hxp = sx0 + side * abs(math.cos(ang)) * L
        if pose in ('up', 'shrug'):
            hxp = sx0 + side * abs(math.cos(ang)) * L
        if pose == 'give' and side == o.get('give_side', 1):
            hxp = sx0 + side * abs(math.cos(ang)) * L
            hyp = sy0 + 40 * s
        if pose == 'point':
            if side == 1:
                hxp, hyp = sx0 + 150 * s, sy0 - 10 * s
            else:
                hxp = sx0 - abs(math.cos(ang)) * L
        if pose == 'cross':
            hxp, hyp = x - side * 30 * s, ty - 90 * s
        ctx.move_to(sx0, sy0)
        ctx.line_to(hxp, hyp)
        ctx.set_source_rgba(*hx(INK_HEX))
        ctx.set_line_width(46 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.move_to(sx0, sy0)
        ctx.line_to(hxp, hyp)
        ctx.set_source_rgba(*hx(col))
        ctx.set_line_width(34 * s)
        ctx.stroke()
        hands.append((hxp, hyp))
    skin = SKIN.get(o.get('skin', 'light'), o.get('skin', '#f6c9a0'))
    for (hxp, hyp) in hands:
        ctx.arc(hxp, hyp, 24 * s, 0, 2 * math.pi)
        paint(ctx, skin, lw=5)
    hr = o.get('head_r', 120) * s
    head(ctx, x, ty - 190 * s - hr * 0.82, hr, t, o)
    return hands


INK_HEX = '#17141f'


def char(ctx, x, y, s, t, **o):
    return body(ctx, x, y, s, t, o)


def star(ctx, x, y, r1, r2, n):
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        a = -math.pi / 2 + i * math.pi / n
        if i == 0:
            ctx.move_to(x + math.cos(a) * r, y + math.sin(a) * r)
        else:
            ctx.line_to(x + math.cos(a) * r, y + math.sin(a) * r)
    ctx.close_path()


# ---------------------------------------------------------------- props
def game_piece(ctx, x, y, s, label='$1,000,000', rot=0.0, shine=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -170, -110, 340, 220, 22)
    paint(ctx, '#fffaf0', lw=8)
    rrect(ctx, -170, -110, 340, 62, 22)
    ctx.save()
    rrect(ctx, -170, -110, 340, 220, 22)
    ctx.clip()
    ctx.rectangle(-170, -110, 340, 62)
    ctx.set_source_rgba(*hx('#d62828'))
    ctx.fill()
    ctx.restore()
    rrect(ctx, -170, -110, 340, 220, 22)
    paint(ctx, None, lw=8)
    text(ctx, 'INSTANT WIN', 0, -79, 30, '#ffffff')
    text(ctx, label, 0, 4, 54, '#1a7f37')
    text(ctx, 'GAME PIECE', 0, 66, 26, '#555555')
    if shine > 0:
        ctx.save()
        rrect(ctx, -170, -110, 340, 220, 22)
        ctx.clip()
        sx = -300 + 600 * shine
        g = cairo.LinearGradient(sx - 60, 0, sx + 60, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0)
        g.add_color_stop_rgba(0.5, 1, 1, 1, 0.75)
        g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.rectangle(-170, -110, 340, 220)
        ctx.set_source(g)
        ctx.fill()
        ctx.restore()
    ctx.restore()


def cash(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -90, -45, 180, 90, 10)
    paint(ctx, '#5fbf6a', lw=6)
    rrect(ctx, -72, -32, 144, 64, 8)
    paint(ctx, None, stroke='#2f7a3a', lw=4)
    ctx.arc(0, 0, 20, 0, 2 * math.pi)
    paint(ctx, '#2f7a3a', stroke=None)
    text(ctx, '$', 0, 0, 30, '#bff0c4')
    rrect(ctx, -14, -47, 28, 94, 4)
    paint(ctx, '#f2e6c4', lw=4)
    ctx.restore()


def briefcase(ctx, x, y, s, open_amt=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -50, -150, 100, 50, 18)
    paint(ctx, None, stroke='#3a2a1a', lw=16)
    rrect(ctx, -160, -120, 320, 210, 22)
    paint(ctx, '#6b4a2b', lw=7)
    if open_amt > 0:
        for i in range(6):
            cash(ctx, -100 + (i % 3) * 100, -60 + (i // 3) * 70, 0.55, rot=0.05 * (i - 2))
    rrect(ctx, -30, -40, 60, 30, 6)
    paint(ctx, '#e3b341', lw=5)
    ctx.restore()


def stamp(ctx, s, x, y, lt, col='#e02424', size=120, rot=-0.18):
    if lt < 0:
        return
    k = back_out(min(1, lt / 0.22))
    sc = 1.9 - 0.9 * k
    a = min(1, lt / 0.1)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(sc, sc)
    w = text_w(ctx, s, size) + 70
    h = size * 1.35
    ctx.push_group()
    rrect(ctx, -w / 2, -h / 2, w, h, 18)
    ctx.set_source_rgba(1, 1, 1, 0.92)
    ctx.fill_preserve()
    ctx.set_source_rgba(*hx(col))
    ctx.set_line_width(12)
    ctx.stroke()
    text(ctx, s, 0, 0, size, col)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def money_rain(ctx, t, n, seed, t0=0.0, speed=700):
    r = random.Random(seed)
    for i in range(n):
        x0 = r.uniform(40, W - 40)
        delay = r.uniform(0, 1.2)
        rot0 = r.uniform(-1, 1)
        lt = t - t0 - delay
        if lt < 0:
            continue
        y = -100 + lt * speed * r.uniform(0.8, 1.2)
        if y > H + 100:
            continue
        cash(ctx, x0 + math.sin(lt * 3 + i) * 40, y, 0.7, rot=rot0 + lt * 1.5)


def police_lights(ctx, t, amt=1.0):
    ph = (t * 4) % 2
    if ph < 1:
        glow(ctx, 0, 300, 900, '#ff2d2d', 0.55 * amt)
    else:
        glow(ctx, W, 300, 900, '#2d6bff', 0.55 * amt)


def bars(ctx, x0, x1, y0, y1, n=7):
    step = (x1 - x0) / (n - 1)
    for i in range(n):
        bx = x0 + i * step
        rrect(ctx, bx - 14, y0, 28, y1 - y0, 12)
        paint(ctx, '#6e7380', lw=5)
        ctx.rectangle(bx - 6, y0, 5, y1 - y0)
        ctx.set_source_rgba(1, 1, 1, 0.25)
        ctx.fill()
    for yy in (y0 + 60, y1 - 60):
        rrect(ctx, x0 - 20, yy - 16, x1 - x0 + 40, 32, 10)
        paint(ctx, '#5c606b', lw=5)

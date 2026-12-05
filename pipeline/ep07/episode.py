"""Case Files #007 v2 (simpler re-cut, 2026-12-04 ~11 PM) - $2.5B of Nvidia-chip servers, a hair dryer, and Jensen Huang's 'no evidence'.
Renders video (no audio). Legal: Huang/Nvidia are not accused of anything; the men are charged
(one pleaded guilty, the co-founder pleaded not guilty). Jensen gets the 'mad aura' treatment."""
import json, math, random, sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import cairo
from toon import *

FPS = 30
VO_END = 40.35
TEASE_A = 40.45
D = 42.6          # music is trimmed to 42.6s in the ElevenLabs flow, so the cover is the true last frame
WORDS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'words.json')))

KEY = {'billion', 'Nvidia', 'chips.', 'hair', 'dryer.', 'dryer', 'America\'s', 'AI', 'China', 'banned.',
       'Prosecutors', 'Super', 'Micro', 'co-founder', 'sneak', 'servers.', 'auditors', 'thousands', 'fake',
       'servers...', 'move', 'serial', 'stickers', 'fakes.', 'three', 'charged.', 'guilty.', 'scandal.',
       "Nvidia's", 'CEO', '"no', 'evidence"', 'diverted.', 'friend', 'AI.', 'Two', 'point', 'five'}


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


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


# ---------------------------------------------------------------- props
def server(ctx, x, y, s, t=0.0, label=True, serial='SN-4471-H', dummy=False, lit=True, sticker=True):
    """rack server box, centre (x, y)"""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    rrect(ctx, -260, -90, 520, 180, 14)
    paint(ctx, '#2b2f3a' if not dummy else '#3a3d44', lw=7)
    rrect(ctx, -240, -70, 480, 60, 8)
    paint(ctx, '#1b1e26', lw=4)
    for i in range(10):
        rrect(ctx, -225 + i * 46, -60, 34, 40, 4)
        ctx.set_source_rgba(0.45, 0.5, 0.6, 0.35)
        ctx.fill()
    if lit and not dummy:
        for i in range(4):
            on = (math.sin(t * 9 + i * 1.7) > -0.2)
            ctx.arc(170 + i * 20, 40, 6, 0, 2 * math.pi)
            ctx.set_source_rgba(*(hx('#76ff7a') if on else hx('#1d4d22')))
            ctx.fill()
    rrect(ctx, -240, 10, 220, 60, 8)
    paint(ctx, '#3f4553', lw=4)
    if label:
        text(ctx, 'GPU', -130, 40, 40, '#76ff7a' if not dummy else '#9aa0aa', lw=0)
    if sticker:
        rrect(ctx, 0, 14, 140, 52, 6)
        paint(ctx, '#f4f1e8', lw=3)
        text(ctx, serial, 70, 40, 20, '#1d1d2b', lw=0)
    ctx.restore()


def hair_dryer(ctx, x, y, s, t, rot=0.0, blowing=True, col='#e84a8a'):
    """nozzle points to +x"""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot + math.sin(t * 40) * 0.01)
    ctx.scale(s, s)
    if blowing:
        for i in range(7):
            ph = (t * 3.2 + i / 7) % 1
            ctx.move_to(170 + ph * 380, -40 + (i - 3) * 14 * (1 + ph))
            ctx.line_to(230 + ph * 380, -40 + (i - 3) * 14 * (1 + ph) + math.sin(t * 20 + i) * 6)
            ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - ph))
            ctx.set_line_width(7)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
    # handle
    rrect(ctx, -70, 0, 70, 210, 30)
    paint(ctx, col, lw=7)
    rrect(ctx, -52, 40, 34, 50, 10)
    paint(ctx, '#f4f4f4', lw=4)
    # barrel
    rrect(ctx, -130, -110, 290, 140, 60)
    paint(ctx, col, lw=7)
    rrect(ctx, 130, -95, 60, 110, 18)
    paint(ctx, '#3a3a46', lw=6)
    # back vent
    ctx.arc(-120, -40, 58, 0, 2 * math.pi)
    paint(ctx, '#ffffff', lw=6)
    for i in range(6):
        a = i / 6 * 2 * math.pi + t * 30
        ctx.move_to(-120, -40)
        ctx.line_to(-120 + math.cos(a) * 46, -40 + math.sin(a) * 46)
        paint(ctx, None, stroke='#9a9aa8', lw=5)
    ctx.move_to(-90, -95)
    ctx.curve_to(-40, -105, 40, -105, 100, -95)
    ctx.set_source_rgba(1, 1, 1, 0.5)
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.restore()


def glove(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    rrect(ctx, -60, -40, 120, 90, 36)
    paint(ctx, '#202228', lw=6)
    for i in range(4):
        rrect(ctx, -54 + i * 30, -95, 26, 70, 13)
        paint(ctx, '#202228', lw=5)
    rrect(ctx, -70, 40, 140, 60, 12)
    paint(ctx, '#2e3038', lw=5)
    ctx.restore()


def warehouse(ctx, t, dark=True):
    vgrad(ctx, 0, 0, W, H, '#06080d' if dark else '#2a2f3a', '#141821' if dark else '#4a5160')
    # roof beams
    for i in range(6):
        ctx.move_to(-50 + i * 230, 0)
        ctx.line_to(540 + (i - 2.5) * 60, 700)
        ctx.set_source_rgba(1, 1, 1, 0.04)
        ctx.set_line_width(14)
        ctx.stroke()
    # shelving silhouettes
    for row in range(3):
        y0 = 760 + row * 230
        ctx.rectangle(0, y0, W, 16)
        ctx.set_source_rgba(0.3, 0.33, 0.4, 0.5)
        ctx.fill()
        for i in range(7):
            rrect(ctx, 20 + i * 155, y0 - 120, 130, 115, 8)
            ctx.set_source_rgba(0.55, 0.42, 0.28, 0.45 if dark else 0.8)
            ctx.fill()
    ctx.rectangle(0, 1450, W, 470)
    ctx.set_source_rgba(0.07, 0.08, 0.1, 1)
    ctx.fill()


def flashlight(ctx, t, cx, cy, ang, length=1500, spread=0.22, a=0.22):
    ctx.move_to(cx, cy)
    ctx.line_to(cx + math.cos(ang - spread) * length, cy + math.sin(ang - spread) * length)
    ctx.line_to(cx + math.cos(ang + spread) * length, cy + math.sin(ang + spread) * length)
    ctx.close_path()
    g = cairo.RadialGradient(cx, cy, 10, cx, cy, length)
    g.add_color_stop_rgba(0, 1, 0.97, 0.85, a)
    g.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
    ctx.set_source(g)
    ctx.fill()


def counter(ctx, x, y, v, k=1.0, size=118, sub=None, col='#7CFC8A'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    s = f'${v:,}'
    w = text_w(ctx, s, size) + 80
    rrect(ctx, -w / 2, -size * 0.8, w, size * 1.6 + (60 if sub else 0), 30)
    ctx.set_source_rgba(0, 0, 0, 0.82)
    ctx.fill()
    text(ctx, s, 0, 0, size, col, lw=12)
    if sub:
        text(ctx, sub, 0, size * 0.85, 50, '#ffffff', lw=8)
    ctx.restore()


def hook_text(ctx, lines, y, k=1.0):
    ctx.save()
    ctx.translate(540, y)
    ctx.scale(k, k)
    for i, (s, col, size) in enumerate(lines):
        text(ctx, s, 0, i * size * 1.08, size, col, lw=16, stroke='#0b0a10')
    ctx.restore()


def map_card(ctx, lab, x, y, size=60, bg='#111111', fg='#ffd23f', k=1.0):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    w = text_w(ctx, lab, size) + 60
    rrect(ctx, -w / 2, -size * 0.75, w, size * 1.5, 18)
    paint(ctx, bg, lw=0)
    text(ctx, lab, 0, 0, size, fg)
    ctx.restore()


def set_dark(ctx, c1='#0b0d14', c2='#1a1f2e'):
    vgrad(ctx, 0, 0, W, H, c1, c2)


# ---------------------------------------------------------------- Jensen (MAD AURA)
def jensen(ctx, x, y, s, t, look=(0, 0), mouth='smirk', pose='down', turn=0.0, rim=1.0):
    """black leather jacket, black tee, swept dark-grey hair, calm half smile, rim light"""
    if rim > 0:
        glow(ctx, x, y - 520 * s, 520 * s, '#76ff7a', 0.28 * rim)
        glow(ctx, x, y - 640 * s, 300 * s, '#ffffff', 0.18 * rim)
    hands = char(ctx, x, y, s, t, skin='#f1c79b', hair=None, shirt='#17171b',
                 pants='#141418', mouth=mouth, brow='neutral', look=look, pose=pose, seed=3, bob=False,
                 head_r=112, eye_open=0.62)
    ty = y - 150 * s
    hr0 = 112 * s
    hy0 = ty - 190 * s - hr0 * 0.82
    # confident half-lidded eyes: lids over the top of each eye
    for sx in (-1, 1):
        ex, ey = x + sx * hr0 * 0.34, hy0 - hr0 * 0.05
        ctx.save()
        ctx.translate(ex, ey)
        ctx.scale(1, 0.62)
        ctx.arc(0, 0, hr0 * 0.205, math.pi, 2 * math.pi)
        ctx.restore()
        ctx.close_path()
        paint(ctx, '#e9bb8c', lw=4 * s)
    # swept-back salt-and-pepper hair with volume
    r = hr0
    ctx.move_to(x - 0.98 * r, hy0 - 0.12 * r)
    ctx.curve_to(x - 1.08 * r, hy0 - 0.8 * r, x - 0.7 * r, hy0 - 1.32 * r, x - 0.05 * r, hy0 - 1.3 * r)
    ctx.curve_to(x + 0.6 * r, hy0 - 1.32 * r, x + 1.12 * r, hy0 - 0.9 * r, x + 0.99 * r, hy0 - 0.15 * r)
    ctx.curve_to(x + 0.85 * r, hy0 - 0.55 * r, x + 0.5 * r, hy0 - 0.72 * r, x + 0.05 * r, hy0 - 0.68 * r)
    ctx.curve_to(x - 0.4 * r, hy0 - 0.66 * r, x - 0.8 * r, hy0 - 0.5 * r, x - 0.98 * r, hy0 - 0.12 * r)
    paint(ctx, '#35353c', lw=6 * s)
    for k in range(4):
        ctx.move_to(x - 0.7 * r + k * 0.22 * r, hy0 - 0.75 * r)
        ctx.curve_to(x - 0.5 * r + k * 0.25 * r, hy0 - 1.15 * r, x + 0.1 * r + k * 0.2 * r, hy0 - 1.2 * r,
                     x + 0.5 * r + k * 0.12 * r, hy0 - 1.0 * r)
        ctx.set_source_rgba(0.75, 0.75, 0.8, 0.45)
        ctx.set_line_width(6 * s)
        ctx.stroke()
    # leather jacket over the torso: lapels, zipper, sheen
    ctx.save()
    rrect(ctx, x - 88 * s, ty - 190 * s, 176 * s, 200 * s, 60 * s)
    ctx.clip()
    ctx.move_to(x - 30 * s, ty - 190 * s)
    ctx.line_to(x, ty - 120 * s)
    ctx.line_to(x + 30 * s, ty - 190 * s)
    ctx.close_path()
    paint(ctx, '#2a2a30', lw=4 * s)
    for sx in (-1, 1):
        ctx.move_to(x + sx * 30 * s, ty - 190 * s)
        ctx.line_to(x + sx * 70 * s, ty - 130 * s)
        ctx.line_to(x + sx * 18 * s, ty - 40 * s)
        paint(ctx, None, stroke='#0a0a0c', lw=6 * s)
    ctx.move_to(x + 22 * s, ty - 100 * s)
    ctx.line_to(x + 22 * s, ty + 10 * s)
    paint(ctx, None, stroke='#9a9aa4', lw=4 * s)
    ctx.move_to(x - 70 * s, ty - 170 * s)
    ctx.curve_to(x - 80 * s, ty - 120 * s, x - 75 * s, ty - 60 * s, x - 60 * s, ty - 20 * s)
    ctx.set_source_rgba(1, 1, 1, 0.28)
    ctx.set_line_width(10 * s)
    ctx.stroke()
    ctx.restore()
    # rim light edge on the right shoulder + head
    if rim > 0:
        hr = hr0
        hy = hy0
        ctx.arc(x, hy, hr + 3 * s, -1.2, 0.7)
        ctx.set_source_rgba(0.6, 1, 0.65, 0.75 * rim)
        ctx.set_line_width(7 * s)
        ctx.stroke()
        ctx.arc(x, hy, hr + 3 * s, math.pi - 0.5, math.pi + 0.9)
        ctx.set_source_rgba(1, 1, 1, 0.45 * rim)
        ctx.set_line_width(5 * s)
        ctx.stroke()
    return hands


def stage(ctx, t, glow_amt=1.0):
    vgrad(ctx, 0, 0, W, H, '#020403', '#071209')
    # giant screen of glowing chips
    rrect(ctx, 60, 230, 960, 760, 20)
    ctx.set_source_rgba(0.02, 0.07, 0.03, 1)
    ctx.fill()
    for r_ in range(4):
        for c in range(5):
            cx, cy = 150 + c * 195, 330 + r_ * 180
            pulse = 0.5 + 0.5 * math.sin(t * 2.5 + r_ + c * 0.7)
            rrect(ctx, cx - 60, cy - 60, 120, 120, 10)
            ctx.set_source_rgba(0.46, 1, 0.48, (0.25 + 0.35 * pulse) * glow_amt)
            ctx.fill()
            rrect(ctx, cx - 34, cy - 34, 68, 68, 6)
            ctx.set_source_rgba(0.02, 0.1, 0.03, 0.9)
            ctx.fill()
            for k in range(4):
                ctx.rectangle(cx - 70, cy - 45 + k * 28, 12, 6)
                ctx.rectangle(cx + 58, cy - 45 + k * 28, 12, 6)
            ctx.set_source_rgba(0.46, 1, 0.48, 0.6 * glow_amt)
            ctx.fill()
    glow(ctx, 540, 600, 700, '#76ff7a', 0.22 * glow_amt)
    # haze + spotlight beams
    for i, bx in enumerate((150, 930)):
        ctx.move_to(bx, -50)
        ctx.line_to(540 - 260 + i * 520 - 200, 1800)
        ctx.line_to(540 - 260 + i * 520 + 200, 1800)
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, 0.05 + 0.02 * math.sin(t * 3 + i))
        ctx.fill()
    # stage floor
    vgrad(ctx, 0, 1480, W, 440, '#101511', '#030403')
    ctx.save()
    ctx.translate(540, 1500)
    ctx.scale(1, 0.12)
    ctx.arc(0, 0, 520, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(0.46, 1, 0.48, 0.18 * glow_amt)
    ctx.fill()
    for i in range(5):
        y = 1180 + ((t * 40 + i * 140) % 700)
        ctx.save()
        ctx.translate(540 + math.sin(t * 0.5 + i) * 300, y)
        ctx.scale(3, 0.6)
        glow(ctx, 0, 0, 120, '#ffffff', 0.05)
        ctx.restore()


def quote_card(ctx, x, y, k, lines, who='JENSEN HUANG, NVIDIA CEO'):
    if k <= 0:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(k, k)
    rrect(ctx, -470, -150, 940, 300, 30)
    ctx.set_source_rgba(0.02, 0.03, 0.02, 0.88)
    ctx.fill_preserve()
    ctx.set_source_rgba(0.46, 1, 0.48, 0.9)
    ctx.set_line_width(6)
    ctx.stroke()
    text(ctx, '“', -420, -95, 120, '#76ff7a', lw=0)
    for i, l in enumerate(lines):
        text(ctx, l, 20, -55 + i * 70, 56, '#ffffff', lw=0)
    text(ctx, '- ' + who, 0, 115, 32, '#9fe8a3', lw=0)
    ctx.restore()

def world(ctx, t):
    vgrad(ctx, 0, 0, W, H, '#0e2a47', '#0a1a2e')
    for i in range(12):
        ctx.move_to(0, 200 + i * 140)
        ctx.line_to(W, 200 + i * 140)
        ctx.set_source_rgba(1, 1, 1, 0.04)
        ctx.set_line_width(2)
        ctx.stroke()
    # stylised Asia landmass + Taiwan + SE Asia
    ctx.move_to(-20, 380)
    ctx.curve_to(300, 300, 700, 330, 1100, 420)
    ctx.line_to(1100, 900)
    ctx.curve_to(900, 960, 760, 1000, 640, 1080)
    ctx.curve_to(560, 1180, 470, 1160, 420, 1080)
    ctx.curve_to(330, 1000, 160, 1010, -20, 960)
    ctx.close_path()
    paint(ctx, '#3d6b4f', lw=6)
    text(ctx, 'CHINA', 420, 620, 90, '#ffffff', lw=10)
    ctx.move_to(560, 1180)
    ctx.curve_to(600, 1300, 560, 1420, 620, 1560)
    ctx.curve_to(640, 1620, 700, 1600, 690, 1520)
    ctx.curve_to(660, 1400, 690, 1300, 640, 1150)
    paint(ctx, '#3d6b4f', lw=6)
    ctx.save()
    ctx.translate(930, 1130)
    ctx.scale(0.55, 1)
    ctx.arc(0, 0, 50, 0, 2 * math.pi)
    ctx.restore()
    paint(ctx, '#3d6b4f', lw=5)
    text(ctx, 'TAIWAN', 930, 1230, 40, '#ffffff', lw=6)
    text(ctx, 'SOUTHEAST ASIA', 640, 1700, 54, '#ffffff', lw=8)

# ---------------------------------------------------------------- shots (v2: simpler, chronological story)
def chip(ctx, x, y, s, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in range(4):
        for sx in (-1, 1):
            ctx.rectangle(sx * 52 - (6 if sx > 0 else 6) + (0 if sx > 0 else 0), -36 + k * 22, 12, 8)
    ctx.set_source_rgba(0.75, 0.75, 0.6, a)
    ctx.fill()
    rrect(ctx, -46, -46, 92, 92, 10)
    ctx.set_source_rgba(0.12, 0.45, 0.16, a)
    ctx.fill_preserve()
    ctx.set_source_rgba(0.05, 0.05, 0.05, a)
    ctx.set_line_width(5)
    ctx.stroke()
    rrect(ctx, -24, -24, 48, 48, 6)
    ctx.set_source_rgba(0.46, 1, 0.48, a)
    ctx.fill()
    ctx.restore()


WALL_X = 720


def wall(ctx, t, t_drop):
    p = ease(clamp((t - t_drop) / 0.22))
    if p <= 0:
        return
    y0 = 260 - (1 - p) * 1100
    ctx.save()
    rrect(ctx, WALL_X - 45, y0, 90, 980, 14)
    ctx.clip_preserve()
    paint(ctx, '#e02424', lw=0)
    for i in range(14):
        ctx.move_to(WALL_X - 60, y0 + i * 80)
        ctx.line_to(WALL_X + 60, y0 + i * 80 + 60)
        ctx.set_source_rgba(1, 1, 1, 0.85)
        ctx.set_line_width(22)
        ctx.stroke()
    ctx.restore()
    rrect(ctx, WALL_X - 45, y0, 90, 980, 14)
    paint(ctx, None, stroke='#111111', lw=6)


@shot(0.0, 1.1, z0=1.06, z1=1.14, pan=(0, -10), punch=False)
def s_breakin(ctx, t, lt):
    warehouse(ctx, t)
    flashlight(ctx, t, 980, 120, 1.9 + math.sin(t * 5) * 0.35, a=0.3)
    flashlight(ctx, t, 80, 240, 0.9 + math.sin(t * 4 + 1) * 0.3, a=0.18)
    for i in range(3):
        server(ctx, 540, 1180 - i * 190, 1.25, t, serial=f'SN-44{71 + i}-H')
    hair_dryer(ctx, 210 + math.sin(t * 7) * 18, 1080 + math.cos(t * 6) * 10, 1.1, t, rot=0.25)
    glove(ctx, 170 + math.sin(t * 7) * 18, 1260, 1.0, rot=0.2)
    glove(ctx, 760, 1110 + math.sin(t * 9) * 8, 0.9, rot=-0.5)
    hook_text(ctx, [('$2.5 BILLION', '#7CFC8A', 120), ('OF NVIDIA CHIPS...', '#ffffff', 84)], 360)
    v = int(1_200_000_000 + 1_300_000_000 * ease(clamp(t / 2.6)))
    counter(ctx, 540, 640, v, size=86)


@shot(1.1, 3.2, z0=1.28, z1=1.05, pan=(0, 15))
def s_sticker(ctx, t, lt):
    warehouse(ctx, t)
    glow(ctx, 540, 1000, 600, '#ffd9a0', 0.2)
    server(ctx, 540, 1060, 1.9, t, serial='SN-4471-H', sticker=False)
    peel = clamp((lt - 0.2) / 1.2)
    ctx.save()
    ctx.translate(540 + 70 * 1.9, 1060 + 40 * 1.9)
    ctx.rotate(-0.6 * peel)
    ctx.translate(-70 * 1.9 * (1 - peel * 0.4), -120 * peel)
    rrect(ctx, -133, -50, 266, 100, 10)
    paint(ctx, '#f4f1e8', lw=4)
    text(ctx, 'SN-4471-H', 0, 0, 40, '#1d1d2b', lw=0)
    ctx.restore()
    hair_dryer(ctx, 120 + math.sin(t * 8) * 12, 1010, 1.25, t, rot=0.15)
    glove(ctx, 830, 1000 - 120 * peel, 1.1, rot=-0.3)
    hook_text(ctx, [('$2.5 BILLION', '#7CFC8A', 120), ('OF NVIDIA CHIPS...', '#ffffff', 84)], 360)
    v = int(1_200_000_000 + 1_300_000_000 * ease(clamp(t / 2.6)))
    counter(ctx, 540, 640, v, size=86)
    if t > W_at('chips.'):
        stamp(ctx, 'GONE', 800, 780, t - W_at('chips.'), col='#e02424', size=110, rot=0.12)


@shot(3.2, 5.1, z0=1.35, z1=1.05)
def s_dryer_hero(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#14060f', '#3a0d24')
    for i in range(18):
        a = i / 18 * 2 * math.pi + lt * 0.4
        ctx.move_to(540, 900)
        ctx.line_to(540 + math.cos(a) * 1500, 900 + math.sin(a) * 1500)
        ctx.line_to(540 + math.cos(a + 0.12) * 1500, 900 + math.sin(a + 0.12) * 1500)
        ctx.close_path()
        ctx.set_source_rgba(1, 0.4, 0.7, 0.07)
        ctx.fill()
    for r_ in range(6):
        for c in range(4 - (r_ % 2)):
            server(ctx, 150 + c * 260 + (r_ % 2) * 130, 1820 - r_ * 95, 0.48, t, label=False, sticker=False)
    k = pop(lt, 0.25)
    glow(ctx, 540, 820, 380, '#ff7ab8', 0.5)
    ctx.save()
    ctx.translate(540, 900)
    ctx.scale(k, k)
    hair_dryer(ctx, -80, 0, 1.55, t, rot=-0.12)
    ctx.restore()
    map_card(ctx, 'ONE HAIR DRYER', 540, 420, 96, '#ffffff', '#c2185b', pop(t - W_at('One') + 0.05, 0.2))


@shot(5.1, 8.95, z0=1.0, z1=1.1, pan=(0, -20))
def s_ban(ctx, t, lt):
    world(ctx, t)
    # America's top AI chips heading for China... a wall slams down
    map_card(ctx, 'FROM U.S.', 900, 1060, 38, '#ffffff', '#111111', pop(lt - 0.05, 0.25))
    t_wall = W_at('China') - 0.1
    for i in range(6):
        ph = clamp((t - 5.2 - i * 0.28) / 1.6)
        if ph <= 0:
            continue
        x = 1150 - (1150 - 430) * ease(ph)
        y = 900 - (900 - 700) * ease(ph)
        if t > t_wall + 0.05 and x < WALL_X + 120:
            x = WALL_X + 95 + (i % 3) * 70      # piled up against the wall
            y = 820 + (i // 3) * 110 - (i % 3) * 20
        chip(ctx, x, y, 0.9)
    wall(ctx, t, t_wall)
    map_card(ctx, "AMERICA'S TOP AI CHIPS", 540, 300, 62, '#7CFC8A', '#04140a', pop(t - W_at('America\'s'), 0.25))
    if t > W_at('banned.'):
        stamp(ctx, 'BANNED', 560, 1350, t - W_at('banned.'), col='#e02424', size=150, rot=-0.1)
    text(ctx, 'U.S. EXPORT RULES', 540, 1830, 40, '#cfd8e6', lw=6)


def courthouse(ctx):
    set_dark(ctx, '#0b1020', '#1d2748')
    ctx.move_to(140, 520)
    ctx.line_to(540, 300)
    ctx.line_to(940, 520)
    ctx.close_path()
    paint(ctx, '#d9d4c7', lw=8)
    for i in range(6):
        rrect(ctx, 170 + i * 140, 540, 60, 620, 8)
        paint(ctx, '#e8e3d6', lw=6)
    rrect(ctx, 120, 1160, 840, 60, 6)
    paint(ctx, '#c9c3b4', lw=6)
    text(ctx, 'U.S. DISTRICT COURT', 540, 450, 34, '#2b2b33', lw=0)


def indictment(ctx, lt, y=1050):
    p = ease(clamp(lt / 0.35))
    ctx.save()
    ctx.translate(540, y + (1 - p) * -900)
    ctx.rotate(-0.06)
    rrect(ctx, -330, -300, 660, 600, 14)
    paint(ctx, '#fbfaf5', lw=7)
    text(ctx, 'INDICTMENT', 0, -230, 64, '#1d1d2b', lw=0)
    text(ctx, 'UNITED STATES v. LIAW et al.', 0, -150, 34, '#444444', lw=0)
    for i in range(7):
        rrect(ctx, -270, -90 + i * 50, 540 - (i % 3) * 90, 16, 8)
        ctx.set_source_rgba(0.1, 0.1, 0.15, 0.3)
        ctx.fill()
    ctx.restore()


@shot(8.95, 11.55, z0=1.0, z1=1.12, pan=(0, -15))
def s_cofounder(ctx, t, lt):
    courthouse(ctx)
    indictment(ctx, lt)
    map_card(ctx, 'PROSECUTORS SAY...', 540, 290, 52, '#111111', '#ffd23f', pop(lt - 0.1, 0.25))
    if t > W_at('Super') - 0.05:
        map_card(ctx, 'SUPER MICRO CO-FOUNDER', 540, 1330, 58, '#ffd23f', '#111111', pop(t - W_at('Super') + 0.05, 0.25))


@shot(11.55, 14.85, z0=1.0, z1=1.1, pan=(0, -20))
def s_sneak(ctx, t, lt):
    world(ctx, t)
    wall(ctx, t, -10)
    # the detour: around the wall, through Southeast Asia, into China
    pts = [(1150, 1000), (980, 1380), (650, 1560), (430, 760)]
    times = [11.6, 12.1, 12.7]
    for i in range(3):
        a, b = pts[i], pts[i + 1]
        p = ease(clamp((t - times[i]) / 0.6))
        if p <= 0:
            continue
        ctx.set_dash([26, 16])
        ctx.move_to(*a)
        ctx.line_to(a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)
        ctx.set_source_rgba(*hx('#ffd23f' if i < 2 else '#ff3b3b'))
        ctx.set_line_width(12)
        ctx.stroke()
        ctx.set_dash([])
        server(ctx, a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p - 40, 0.34, t, label=False, sticker=False)
    if t > W_at('anyway,'):
        stamp(ctx, 'SNUCK IN', 430, 470, t - W_at('anyway,'), col='#ff3b3b', size=110, rot=0.06)
    if t > W_at('packed') - 0.05:
        # cutaway: a server packed with glowing chips
        k = pop(t - W_at('packed') + 0.05, 0.22)
        ctx.save()
        ctx.translate(560, 1180)
        ctx.scale(k, k)
        rrect(ctx, -330, -150, 660, 300, 20)
        paint(ctx, '#2b2f3a', lw=8)
        rrect(ctx, -300, -120, 600, 240, 12)
        paint(ctx, '#0d1410', lw=4)
        for r_ in range(2):
            for c in range(5):
                chip(ctx, -240 + c * 120, -55 + r_ * 110, 0.85)
        glow(ctx, 0, 0, 330, '#76ff7a', 0.25)
        ctx.restore()
        map_card(ctx, 'PACKED INSIDE SERVERS', 560, 1430, 52, '#7CFC8A', '#04140a', k)
    text(ctx, 'ACCORDING TO PROSECUTORS', 540, 1830, 34, '#cfd8e6', lw=6)


GUESS_A, GUESS_B = W_at('check.') + 0.1, W_at('Allegedly,') - 0.05


@shot(14.85, GUESS_B, z0=1.0, z1=1.12)
def s_audit(ctx, t, lt):
    warehouse(ctx, t, dark=False)
    p = ease(clamp(lt / 0.6))
    ctx.rectangle(240, 700, 600, 760 * p)
    ctx.set_source_rgba(1, 0.97, 0.85, 0.85)
    ctx.fill()
    glow(ctx, 540, 1100, 500, '#fff3c4', 0.45 * p)
    for i, xx in enumerate((400, 540, 680)):
        char(ctx, xx, 1460, 0.75, t, skin=['light', 'tan', 'brown'][i], shirt='#2b3a55', pants='#1c2333',
             detail='tie', tie_col='#7a1f2b', mouth='flat', brow='neutral', seed=11 + i, hair='short',
             hair_col='#2b2b2b', head_r=110)
    map_card(ctx, 'THE AUDIT', 540, 420, 80, '#ffd23f', '#111111', pop(lt - 0.1, 0.25))
    if t > GUESS_A:
        k = pop(t - GUESS_A, 0.15)
        ctx.save()
        ctx.translate(540, 620)
        ctx.scale(k, k)
        rrect(ctx, -460, -95, 920, 190, 30)
        paint(ctx, '#ffd23f', lw=8)
        text(ctx, 'WHAT DID THEY SEE?', 0, 0, 70, '#111111')
        ctx.restore()


@shot(GUESS_B, W_at('and') - 0.05, z0=1.25, z1=1.0, pan=(0, 25))
def s_dummies(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#2a2f3a', '#4a5160')
    for row in range(9):
        sc = 0.25 + row * 0.1
        y = 700 + row * row * 14 + row * 40
        n = int(W / (520 * sc)) + 2
        for c in range(n):
            x = (c * 520 * sc + (row % 2) * 260 * sc) - 40
            server(ctx, x, y, sc, t, label=False, dummy=True, lit=False, sticker=row > 5)
    tip = clamp((t - W_at('fake') + 0.1) / 0.5)
    ctx.save()
    ctx.translate(540, 1260)
    rrect(ctx, -270, -100, 540, 200, 14)
    paint(ctx, '#3a3d44', lw=7)
    rrect(ctx, -240, -75, 480, 150, 8)
    paint(ctx, '#111216', lw=4)
    if tip > 0.3:
        text(ctx, 'EMPTY', 0, 0, 60, '#ff6b6b', lw=0)
    ctx.rotate(-1.2 * tip)
    rrect(ctx, -270, -110, 540, 30, 8)
    paint(ctx, '#4a4d55', lw=6)
    ctx.restore()
    k = pop(t - W_at('thousands') + 0.1, 0.25)
    if k > 0:
        ctx.save()
        ctx.translate(540, 420)
        ctx.scale(k, k)
        text(ctx, 'THOUSANDS', 0, -40, 130, '#ffd23f', lw=16)
        text(ctx, 'OF FAKE SERVERS', 0, 80, 70, '#ffffff', lw=12)
        ctx.restore()
    if t > W_at('servers...'):
        stamp(ctx, 'FAKE', 820, 1180, t - W_at('servers...'), col='#e02424', size=110, rot=0.14)


@shot(W_at('and') - 0.05, W_at('Now') - 0.15, z0=1.0, z1=1.18, pan=(-20, 0))
def s_swap(ctx, t, lt):
    warehouse(ctx, t)
    glow(ctx, 540, 1000, 600, '#ffd9a0', 0.22)
    server(ctx, 300, 820, 1.0, t, sticker=False, serial='SN-4471-H')
    text(ctx, 'REAL', 300, 680, 44, '#7CFC8A', lw=8)
    server(ctx, 780, 1300, 1.0, t, dummy=True, lit=False, sticker=False)
    text(ctx, 'FAKE', 780, 1160, 44, '#ff6b6b', lw=8)
    p = ease(clamp((t - W_at('move') + 0.2) / 1.0))
    sx = 370 + (850 - 370) * p
    sy = 860 + (1340 - 860) * p - math.sin(p * math.pi) * 260
    ctx.save()
    ctx.translate(sx, sy)
    ctx.rotate(math.sin(p * math.pi) * 0.8)
    rrect(ctx, -70, -26, 140, 52, 6)
    paint(ctx, '#f4f1e8', lw=3)
    text(ctx, 'SN-4471-H', 0, 0, 20, '#1d1d2b', lw=0)
    ctx.restore()
    hair_dryer(ctx, 80 + 300 * p, 1000 + 120 * p, 0.95, t, rot=0.5)
    map_card(ctx, 'SERIAL STICKER', 540, 330, 56, '#ffffff', '#111111', pop(t - W_at('serial'), 0.25))
    if t > W_at('fakes.'):
        stamp(ctx, 'SWAPPED', 540, 520, t - W_at('fakes.'), col='#e02424', size=120, rot=-0.08)
    text(ctx, 'CAUGHT ON CAMERA, PROSECUTORS SAY', 540, 1700, 36, '#ffffff', lw=8)
    if int(t * 2) % 2 == 0:
        ctx.arc(820, 230, 16, 0, 2 * math.pi)
        ctx.set_source_rgba(*hx('#ff2d2d'))
        ctx.fill()
    text(ctx, 'REC', 890, 230, 36, '#ffffff', lw=0)


@shot(W_at('Now') - 0.15, W_at('Honestly?') - 0.25, z0=1.0, z1=1.12, pan=(0, -15))
def s_charged(ctx, t, lt):
    courthouse(ctx)
    indictment(ctx, lt, y=980)
    if t > W_at('charged.'):
        stamp(ctx, 'CHARGED', 540, 980, t - W_at('charged.'), col='#e02424', size=130, rot=-0.12)
    map_card(ctx, '3 MEN CHARGED', 540, 290, 60, '#111111', '#ffd23f', pop(t - W_at('three'), 0.25))
    if t > W_at('One', 2) - 0.05:
        map_card(ctx, '1 PLEADED GUILTY', 540, 1340, 64, '#ffd23f', '#111111', pop(t - W_at('One', 2) + 0.05, 0.25))
        text(ctx, 'The co-founder pleaded not guilty.', 540, 1450, 36, '#ffffff', lw=8)


@shot(W_at('Honestly?') - 0.25, W_at('And') - 0.1, z0=1.12, z1=1.0, pan=(0, 20))
def s_rules(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#1a1030', '#3a1d5c')
    ctx.save()
    ctx.translate(540, 1100)
    ctx.rotate(-0.05)
    rrect(ctx, -300, -380, 600, 760, 20)
    paint(ctx, '#b3262d', lw=8)
    rrect(ctx, -270, -350, 540, 700, 14)
    paint(ctx, '#f4efe2', lw=5)
    text(ctx, 'EXPORT', 0, -230, 84, '#1d1d2b', lw=0)
    text(ctx, 'RULES', 0, -140, 84, '#1d1d2b', lw=0)
    for i in range(6):
        rrect(ctx, -220, -40 + i * 50, 440 - (i % 2) * 80, 16, 8)
        ctx.set_source_rgba(0.1, 0.1, 0.15, 0.3)
        ctx.fill()
    ctx.restore()
    r = random.Random(5)
    for i in range(10):
        ph = (lt * 0.7 + i / 10) % 1
        x = 300 + ph * 900 + r.uniform(-50, 50)
        y = 1100 - ph * 700 + math.sin(ph * 6 + i) * 120
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(ph * 6 + i)
        rrect(ctx, -60, -80, 120, 160, 6)
        paint(ctx, '#fbfaf5', lw=4)
        ctx.restore()
    hair_dryer(ctx, 30, 1250, 0.9, t, rot=-0.35)
    map_card(ctx, 'OPINION', 540, 330, 60, '#ffffff', '#3a1d5c', pop(lt - 0.05, 0.25))
    if t > W_at('scandal.'):
        stamp(ctx, 'THE REAL SCANDAL?', 540, 560, t - W_at('scandal.'), col='#e02424', size=86, rot=-0.06)


J_A = W_at('And') - 0.1
J_B = W_at("Nvidia's") - 0.1


@shot(J_A, J_B, z0=1.0, z1=1.12, pan=(0, -25))
def s_jensen_walk(ctx, t, lt):
    stage(ctx, t)
    p = ease(clamp(lt / 1.2))
    x = 1300 - 760 * p
    jensen(ctx, x, 1820, 1.55, t * 0.4, look=(-1, 0), mouth='smile', rim=0.6 + 0.4 * p)
    map_card(ctx, 'THE YEAR BEFORE...', 540, 330, 74, '#ffffff', '#04140a', pop(lt - 0.05, 0.25))


@shot(J_B, W_at('Send') - 0.15, z0=1.16, z1=1.0, pan=(0, 15))
def s_jensen_quote(ctx, t, lt):
    stage(ctx, t, 1.2)
    turn = clamp(lt / 0.5)
    jensen(ctx, 540, 1980, 1.85, t * 0.4, look=(-1 + turn, 0.2 * turn), mouth='smirk', rim=1.0)
    map_card(ctx, 'JENSEN HUANG, NVIDIA CEO', 540, 1300, 50, '#76ff7a', '#04140a', pop(lt - 0.1, 0.25))
    quote_card(ctx, 540, 470, pop(lt - 0.05, 0.25), ["There's no evidence", 'of any AI chip diversion.'],
               who='JENSEN HUANG, MAY 2025')
    if t > W_at('"no'):
        e = t - W_at('"no')
        k = pop(e, 0.18)
        ctx.save()
        ctx.translate(540, 760)
        ctx.rotate(-0.05)
        ctx.scale(k * (1 + 0.6 * max(0, 1 - e / 0.18)), k * (1 + 0.6 * max(0, 1 - e / 0.18)))
        glow(ctx, 0, 0, 320, '#76ff7a', 0.45)
        text(ctx, 'NO EVIDENCE', 0, 0, 120, '#ffffff', lw=14, stroke='#062b0d')
        ctx.restore()
    if t > W_at('diverted.') - 0.1:
        # the timeline does the talking
        k = pop(t - W_at('diverted.') + 0.1, 0.22)
        ctx.save()
        ctx.translate(540, 980)
        ctx.scale(k, k)
        rrect(ctx, -470, -80, 940, 160, 24)
        ctx.set_source_rgba(0, 0, 0, 0.85)
        ctx.fill()
        text(ctx, 'MAY 2025: "no evidence"', 0, -30, 44, '#9fe8a3', lw=0)
        text(ctx, 'MAR 2026: 3 CHARGED', 0, 32, 50, '#ff6b6b', lw=0)
        ctx.restore()
    text(ctx, 'Nvidia and Huang are not accused of wrongdoing.', 540, 1840, 30, '#cfe8d0', lw=6)


@shot(W_at('Send') - 0.15, TEASE_A, z0=1.0, z1=1.08)
def s_share(ctx, t, lt):
    vgrad(ctx, 0, 0, W, H, '#10233f', '#1d3b63')
    char(ctx, 300, 1780, 1.05, t, skin='tan', hair='short', hair_col='#2b2b2b', shirt='#5b3fd1',
         pants='#2a2f45', mouth='grin', brow='up', look=(1, -0.3), pose='up', seed=8, label='AI')
    for i, w in enumerate(('AGI', 'GPUs', 'PROMPTS')):
        ph = (lt * 0.8 + i / 3) % 1
        text(ctx, w, 160 + i * 120, 900 - ph * 300, 40, '#c7b8ff', lw=6)
    k = pop(lt - 0.1, 0.25)
    ctx.save()
    ctx.translate(760, 980)
    ctx.rotate(0.06)
    ctx.scale(k, k)
    rrect(ctx, -230, -420, 460, 840, 50)
    paint(ctx, '#111111', lw=8)
    rrect(ctx, -205, -380, 410, 760, 30)
    paint(ctx, '#f1f3f8', lw=0)
    rrect(ctx, -185, -200, 370, 300, 26)
    paint(ctx, '#2f80ed', lw=0)
    text(ctx, 'Send this to', 0, -140, 44, '#ffffff', lw=0)
    text(ctx, 'your friend who', 0, -80, 44, '#ffffff', lw=0)
    text(ctx, "won't shut up", 0, -20, 44, '#ffffff', lw=0)
    text(ctx, 'about AI', 0, 40, 44, '#ffffff', lw=0)
    rrect(ctx, -185, 160, 370, 90, 45)
    paint(ctx, '#e3e6ee', lw=0)
    text(ctx, 'SEND', 0, 205, 44, '#2f80ed', lw=0)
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
    text(ctx, 'The bank that opened', 0, -60, 62, '#1d1d2b')
    text(ctx, 'millions of accounts', 0, 30, 62, '#1d1d2b')
    text(ctx, '...nobody asked for', 0, 160, 62, '#b3262d')
    ctx.restore()


# ---------------------------------------------------------------- captions
def build_chunks():
    chunks, cur = [], []
    for w, s, e in WORDS:
        cur.append((w, s, e))
        if len(cur) >= 3 or w.endswith(('.', ',', '?', '…', '."', ':', '.\"')) or len(''.join(x[0] for x in cur)) > 14:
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
CAP_Y = 1560


def cap_word(w):
    w = w.strip('"').upper()
    if w.endswith('...'):
        w = w[:-3]
    w = w.strip('"')
    if w in ('TWO',):
        return '$2'
    if w == 'POINT':
        return '.5'
    if w == 'FIVE':
        return 'BILLION'
    if w == 'BILLION':
        return ''
    return w


def draw_captions(ctx, t):
    if t >= TEASE_A or W_at('Send') - 0.15 <= t:   # the share line is on the phone instead
        return
    for a, b, c in CHUNKS:
        if a <= t < b:
            items = [(w, s, e, cap_word(w)) for w, s, e in c]
            items = [it for it in items if it[3]]
            if not items:
                return
            size = 92
            gap = 50
            # glue "$2" ".5" into one token
            merged = []
            for it in items:
                if merged and it[3] == '.5':
                    w0, s0, e0, c0 = merged[-1]
                    merged[-1] = (w0, s0, it[2], c0 + '.5')
                else:
                    merged.append(it)
            words = [m[3] for m in merged]
            widths = [text_w(ctx, w, size) for w in words]
            total = sum(widths) + gap * (len(words) - 1)
            while total > 940:
                size -= 6
                widths = [text_w(ctx, w, size) for w in words]
                total = sum(widths) + gap * (len(words) - 1)
            x = 540 - total / 2
            k = back_out(min(1, (t - a) / 0.12))
            for (w, s, e, _), word, wd in zip(merged, words, widths):
                active = s - 0.03 <= t
                col = '#ffd23f' if (w in KEY and active) else '#ffffff'
                if word.startswith('$') and active:
                    col = '#7CFC8A'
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
    text(ctx, 'CASE FILE #007', 215, 152, 32, '#ffffff', align='center')
    ctx.restore()


COVER_T = D - 0.6


def draw_cover(ctx):
    vgrad(ctx, 0, 0, W, H, '#03140a', '#14060f')
    for i in range(16):
        a = i / 16 * 2 * math.pi
        ctx.move_to(540, 1080)
        ctx.line_to(540 + math.cos(a) * 1600, 1080 + math.sin(a) * 1600)
        ctx.line_to(540 + math.cos(a + 0.16) * 1600, 1080 + math.sin(a + 0.16) * 1600)
        ctx.close_path()
        ctx.set_source_rgba(0.46, 1, 0.48, 0.06)
        ctx.fill()
    glow(ctx, 540, 1100, 650, '#76ff7a', 0.28)
    rrect(ctx, 190, 300, 700, 120, 30)
    paint(ctx, '#111111', lw=0)
    rrect(ctx, 230, 330, 90, 62, 8)
    paint(ctx, '#f2c94c', lw=4)
    rrect(ctx, 230, 320, 40, 20, 6)
    paint(ctx, '#f2c94c', lw=4)
    text(ctx, 'CASE FILE #007', 590, 360, 60, '#ffffff')
    text(ctx, 'THE $2.5 BILLION', 540, 560, 104, '#ffd23f', lw=16)
    text(ctx, 'NVIDIA CHIP', 540, 690, 120, '#ffffff', lw=16)
    text(ctx, 'SMUGGLING CASE', 540, 820, 100, '#ffffff', lw=16)
    for r_ in range(3):
        server(ctx, 600, 1380 - r_ * 170, 1.05, 0.5, serial=f'SN-44{71 + r_}-H')
    hair_dryer(ctx, 230, 1180, 1.3, 0.3, rot=0.2)
    stamp(ctx, 'CHARGED', 790, 1000, 1.0, size=100, rot=0.12)
    text(ctx, 'Allegedly hidden with a hair dryer.', 540, 1630, 52, '#ffffff', lw=10)


# ---------------------------------------------------------------- frame
def find_shot(t):
    for s in SHOTS:
        if s.a <= t < s.b:
            return s
    return SHOTS[-1]


HITS = [0.0, W_at('chips.'), W_at('One'), W_at('banned.'), W_at('anyway,'), GUESS_B, W_at('move'),
        W_at('charged.'), W_at('scandal.'), W_at('"no')]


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
    if t < 1.0:
        sh = max(sh, 5)   # handheld shake in the break-in opener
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

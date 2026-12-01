#!/usr/bin/env python3
# 英検準1級 単語のイメージ画像（絵にしやすい単語だけ）を作るスクリプト
#   使い方： python3 draw_img.py        → ../img/pre1/<単語>.svg を書き出します
#   絵は「部品」（人・太陽・お金・家など）を組み合わせて、単語ごとの関数 SCENES[...] でかきます。
#   すべてこのサイトのオリジナルの絵です。240×240 の正方形（角丸）。
import os, math, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "img", "pre1")

INK = "#1d1a33"; SKIN = "#ffd9b8"; SKIN2 = "#e8b48d"; HAIR = "#3a2a1f"; WHITE = "#fff"
BLUE = "#4f7cff"; ORANGE = "#ff8a3d"; GREEN = "#2fb36b"; RED = "#e5484d"; YELLOW = "#ffc83d"; PURPLE = "#8b6cff"; GRAY = "#94a3b8"; PINK = "#ff6fa3"; TEAL = "#2bb5a8"; BROWN = "#a8734a"

def f(v): return ("%.1f" % v).rstrip("0").rstrip(".")

# ---------- 全体のわく ----------
def frame(name, bg, body, ground=None, gy=200):
    g = '<rect x="0" y="%s" width="240" height="%s" fill="%s"/>' % (gy, 240 - gy, ground) if ground else ""
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240"><clipPath id="c_%s"><rect width="240" height="240" rx="36"/></clipPath>'
            '<g clip-path="url(#c_%s)"><rect width="240" height="240" fill="%s"/>%s%s</g></svg>') % (name, name, bg, g, body)

# ---------- 人 ----------
FACES = {}
def face(x, y, s, kind):
    k = 'stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"' % (INK, f(3 * s))
    ex, ey, my = 8 * s, -2 * s, 10 * s
    L, R = x - ex, x + ex
    out = ""
    if kind in ("smile", "happy", "neutral", "surprised", "worried", "sad", "angry", "smirk", "scared", "think", "love", "proud", "shock"):
        if kind in ("happy", "proud"):
            out += '<path d="M%s %s q%s %s %s 0 M%s %s q%s %s %s 0" %s/>' % (f(L - 4 * s), f(y + ey + 1 * s), f(4 * s), f(-5 * s), f(8 * s), f(R - 4 * s), f(y + ey + 1 * s), f(4 * s), f(-5 * s), f(8 * s), k)
        elif kind == "love":
            for cx in (L, R):
                out += '<path d="M%s %s c-5 -4 -5 -9 -1 -9 c1 0 1 1 1 2 c0 -1 0 -2 1 -2 c4 0 4 5 -1 9z" fill="%s" transform="translate(%s %s) scale(%s) translate(%s %s)"/>' % (0, 0, RED, f(cx), f(y + ey + 3 * s), f(s * 1.1), 0, 0)
        elif kind == "smirk":
            out += '<path d="M%s %s h%s M%s %s h%s" %s/>' % (f(L - 5 * s), f(y + ey), f(10 * s), f(R - 5 * s), f(y + ey), f(10 * s), k)
            out += '<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(L + 2 * s), f(y + ey + 3 * s), f(2.6 * s), INK, f(R + 2 * s), f(y + ey + 3 * s), f(2.6 * s), INK)
        else:
            r = {"surprised": 3.6, "shock": 2.2, "scared": 2.2}.get(kind, 3) * s
            dy = {"think": -3 * s, "sad": 2 * s}.get(kind, 0)
            dx = {"think": 2 * s}.get(kind, 0)
            out += '<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(L + dx), f(y + ey + dy), f(r), INK, f(R + dx), f(y + ey + dy), f(r), INK)
        if kind in ("worried", "sad", "scared"):
            out += '<path d="M%s %s l%s %s M%s %s l%s %s" %s/>' % (f(L - 5 * s), f(y - 8 * s), f(9 * s), f(-4 * s), f(R + 5 * s), f(y - 8 * s), f(-9 * s), f(-4 * s), k)
        if kind == "angry":
            out += '<path d="M%s %s l%s %s M%s %s l%s %s" %s/>' % (f(L - 5 * s), f(y - 12 * s), f(9 * s), f(4 * s), f(R + 5 * s), f(y - 12 * s), f(-9 * s), f(4 * s), k)
        if kind == "think":
            out += '<path d="M%s %s q%s %s %s 0" %s/>' % (f(R - 5 * s), f(y - 11 * s), f(5 * s), f(-4 * s), f(10 * s), k)
        # 口
        if kind in ("smile", "happy", "love", "proud"):
            out += '<path d="M%s %s q%s %s %s 0" %s/>' % (f(x - 7 * s), f(y + my - 1 * s), f(7 * s), f(7 * s), f(14 * s), k)
        elif kind in ("surprised", "shock", "scared"):
            out += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f(x), f(y + my + 1 * s), f(3.5 * s), f(5 * s), INK)
        elif kind in ("sad", "worried", "angry"):
            out += '<path d="M%s %s q%s %s %s 0" %s/>' % (f(x - 6 * s), f(y + my + 3 * s), f(6 * s), f(-5 * s), f(12 * s), k)
        elif kind == "smirk":
            out += '<path d="M%s %s q%s %s %s %s" %s/>' % (f(x - 6 * s), f(y + my + 1 * s), f(9 * s), f(5 * s), f(13 * s), f(-4 * s), k)
        else:
            out += '<path d="M%s %s h%s" %s/>' % (f(x - 5 * s), f(y + my), f(10 * s), k)
    elif kind in ("sleep", "tired", "calm"):
        out += '<path d="M%s %s q%s %s %s 0 M%s %s q%s %s %s 0" %s/>' % (f(L - 5 * s), f(y + ey), f(5 * s), f(4 * s), f(10 * s), f(R - 5 * s), f(y + ey), f(5 * s), f(4 * s), f(10 * s), k)
        if kind == "tired":
            out += '<path d="M%s %s q%s %s %s 0" %s/>' % (f(x - 6 * s), f(y + my + 3 * s), f(6 * s), f(-4 * s), f(12 * s), k)
        elif kind == "calm":
            out += '<path d="M%s %s q%s %s %s 0" %s/>' % (f(x - 5 * s), f(y + my - 1 * s), f(5 * s), f(4 * s), f(10 * s), k)
        else:
            out += '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f(x), f(y + my + 1 * s), f(2.5 * s), f(3 * s), INK)
    elif kind == "dizzy":
        for cx in (L, R):
            out += '<path d="M%s %s l%s %s M%s %s l%s %s" %s/>' % (f(cx - 4 * s), f(y + ey - 4 * s), f(8 * s), f(8 * s), f(cx + 4 * s), f(y + ey - 4 * s), f(-8 * s), f(8 * s), k)
        out += '<path d="M%s %s q%s %s %s 0 t%s 0" %s/>' % (f(x - 8 * s), f(y + my + 1 * s), f(4 * s), f(-4 * s), f(8 * s), f(8 * s), k)
    return out

def person(x, base, s=1.0, shirt=BLUE, face_kind="smile", hair=HAIR, skin=SKIN, arms=(), legs=False, hairstyle="short", body_h=60, pants=None):
    """base = 足もとの y。arms = [("L"/"R", 角度(度, 0=右, 90=下), 長さ)]"""
    hx, hy, hr = x, base - (body_h + 30) * s, 22 * s
    w = 30 * s
    out = ""
    # 腕（からだの後ろにかくので先にかく）
    hands = {}
    for side, ang, ln in arms:
        sx = x + (-1 if side == "L" else 1) * 22 * s; sy = base - (body_h - 8) * s
        a = math.radians(ang); ex_, ey_ = sx + math.cos(a) * ln * s, sy + math.sin(a) * ln * s
        out += '<path d="M%s %s L%s %s" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (f(sx), f(sy), f(ex_), f(ey_), shirt, f(12 * s))
        out += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(ex_), f(ey_), f(6.5 * s), skin)
        hands[side] = (ex_, ey_)
    if legs:
        pc = pants or "#3b4a7a"
        out += '<path d="M%s %s V%s M%s %s V%s" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (f(x - 10 * s), f(base - 20 * s), f(base), f(x + 10 * s), f(base - 20 * s), f(base), pc, f(11 * s))
        bb = base - 20 * s
    else:
        bb = base
    out += '<path d="M%s %s C%s %s %s %s %s %s C%s %s %s %s %s %s Z" fill="%s"/>' % (
        f(x - w), f(bb), f(x - w), f(base - (body_h - 16) * s), f(x - w * 0.6), f(base - body_h * s), f(x), f(base - body_h * s),
        f(x + w * 0.6), f(base - body_h * s), f(x + w), f(base - (body_h - 16) * s), f(x + w), f(bb), shirt)
    out += '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(hx), f(hy), f(hr), skin)
    if hairstyle == "short":
        out += '<path d="M%s %s C%s %s %s %s %s %s C%s %s %s %s %s %s Z" fill="%s"/>' % (f(hx - hr), f(hy - 2 * s), f(hx - hr), f(hy - hr * 1.3), f(hx + hr), f(hy - hr * 1.3), f(hx + hr), f(hy - 2 * s), f(hx + hr * 0.6), f(hy - hr * 0.55), f(hx - hr * 0.6), f(hy - hr * 0.55), f(hx - hr), f(hy - 2 * s), hair)
    elif hairstyle == "long":
        out += '<path d="M%s %s C%s %s %s %s %s %s V%s H%s V%s C%s %s %s %s %s %s V%s H%s Z" fill="%s"/>' % (
            f(hx - hr - 2 * s), f(hy + hr * 0.9), f(hx - hr - 2 * s), f(hy - hr * 1.4), f(hx + hr + 2 * s), f(hy - hr * 1.4), f(hx + hr + 2 * s), f(hy + hr * 0.9),
            f(hy + hr * 0.9), f(hx + hr - 4 * s), f(hy - 2 * s), f(hx + hr * 0.5), f(hy - hr * 0.6), f(hx - hr * 0.5), f(hy - hr * 0.6), f(hx - hr + 4 * s), f(hy - 2 * s), f(hy + hr * 0.9), f(hx - hr - 2 * s), hair)
    elif hairstyle == "bald":
        pass
    out += face(hx, hy, s, face_kind)
    return out, hands, (hx, hy, hr)

def P(*a, **k): return person(*a, **k)[0]

# ---------- 小物 ----------
def sun(x, y, r=20):
    rays = "".join('<path d="M%s %s L%s %s"/>' % (f(x + math.cos(math.radians(a)) * (r + 7)), f(y + math.sin(math.radians(a)) * (r + 7)), f(x + math.cos(math.radians(a)) * (r + 16)), f(y + math.sin(math.radians(a)) * (r + 16))) for a in range(0, 360, 45))
    return '<g stroke="#ffb300" stroke-width="6" stroke-linecap="round">%s</g><circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (rays, x, y, r, YELLOW)
def cloud(x, y, s=1, c=WHITE):
    return '<g transform="translate(%s %s) scale(%s)" fill="%s"><circle cx="-18" cy="4" r="14"/><circle cx="2" cy="-6" r="18"/><circle cx="22" cy="4" r="13"/><rect x="-30" y="4" width="62" height="14" rx="7"/></g>' % (x, y, s, c)
def heart(x, y, s=1, c=RED, broken=False):
    h = '<path d="M0 14 C-16 4 -14 -10 -6 -10 C-2 -10 0 -7 0 -4 C0 -7 2 -10 6 -10 C14 -10 16 4 0 14Z" fill="%s"/>' % c
    if broken: h += '<path d="M0 -4 L-3 2 L2 5 L-1 12" stroke="#fff" stroke-width="2.5" fill="none" stroke-linejoin="round"/>'
    return '<g transform="translate(%s %s) scale(%s)">%s</g>' % (x, y, s, h)
def coin(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="6" rx="20" ry="7" fill="#d99a00"/><rect x="-20" y="0" width="40" height="6" fill="#d99a00"/><ellipse cx="0" cy="0" rx="20" ry="7" fill="%s"/><ellipse cx="0" cy="0" rx="13" ry="4" fill="none" stroke="#e0a100" stroke-width="1.6"/></g>' % (x, y, s, YELLOW)
def bill(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-22" y="-12" width="44" height="24" rx="3" fill="#7fd99a" stroke="#2f9e57" stroke-width="2"/><circle cx="0" cy="0" r="7" fill="none" stroke="#2f9e57" stroke-width="2"/><text x="0" y="4.5" font-family="Arial,sans-serif" font-weight="900" font-size="11" text-anchor="middle" fill="#2f9e57">$</text></g>' % (x, y, rot, s)
def arrow(x1, y1, x2, y2, c=ORANGE, w=7):
    a = math.atan2(y2 - y1, x2 - x1); h = 14
    p1 = (x2 - h * math.cos(a - 0.5), y2 - h * math.sin(a - 0.5)); p2 = (x2 - h * math.cos(a + 0.5), y2 - h * math.sin(a + 0.5))
    return '<path d="M%s %s L%s %s M%s %s L%s %s L%s %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % (f(x1), f(y1), f(x2), f(y2), f(p1[0]), f(p1[1]), f(x2), f(y2), f(p2[0]), f(p2[1]), c, w)
def check(x, y, s=1, c=GREEN):
    return '<g transform="translate(%s %s) scale(%s)"><circle r="16" fill="%s"/><path d="M-8 0 L-2 6 L9 -6" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' % (x, y, s, c)
def cross(x, y, s=1, c=RED):
    return '<g transform="translate(%s %s) scale(%s)"><circle r="16" fill="%s"/><path d="M-7 -7 L7 7 M7 -7 L-7 7" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></g>' % (x, y, s, c)
def tree(x, base, s=1, c=GREEN):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-5" y="-40" width="10" height="40" fill="%s"/><circle cx="0" cy="-58" r="28" fill="%s"/><circle cx="-14" cy="-46" r="16" fill="%s"/><circle cx="16" cy="-46" r="16" fill="%s"/></g>' % (x, base, s, BROWN, c, c, c)
def sprout(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M0 0 V-26" stroke="#2f9e57" stroke-width="5" stroke-linecap="round"/><path d="M0 -20 C0 -34 -14 -40 -24 -38 C-24 -26 -14 -20 0 -20Z M0 -24 C0 -38 12 -44 24 -42 C24 -30 14 -24 0 -24Z" fill="#43c46b"/></g>' % (x, base, s)
def book(x, y, s=1, c=BLUE, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-20" y="-26" width="40" height="52" rx="4" fill="%s"/><rect x="-14" y="-26" width="4" height="52" fill="#000" opacity=".15"/><rect x="-6" y="-14" width="20" height="6" rx="2" fill="#fff" opacity=".8"/></g>' % (x, y, rot, s, c)
def box(x, y, w, h, c="#d6a56f", label=None):
    out = '<rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="%s"/><path d="M%s %s h%s" stroke="#a8734a" stroke-width="3"/>' % (f(x), f(y), f(w), f(h), c, f(x), f(y + 12), f(w))
    if label: out += '<text x="%s" y="%s" font-family="Arial,sans-serif" font-weight="900" font-size="12" text-anchor="middle" fill="#a8734a">%s</text>' % (f(x + w / 2), f(y + h / 2 + 10), label)
    return out
def car(x, y, s=1, c=RED, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return '<g transform="%s"><path d="M-34 8 V-4 L-24 -20 H18 L30 -4 H36 V8 Z" fill="%s"/><path d="M-20 -16 H-4 V-6 H-27 Z M0 -16 H16 L24 -6 H0 Z" fill="#dbeafe"/><circle cx="-20" cy="10" r="8" fill="%s"/><circle cx="20" cy="10" r="8" fill="%s"/><circle cx="-20" cy="10" r="3" fill="#94a3b8"/><circle cx="20" cy="10" r="3" fill="#94a3b8"/></g>' % (t, c, INK, INK)
def bubble(x, y, w, h, text="", tail="L", fs=14, c=WHITE, tc=INK):
    tx = x + 14 if tail == "L" else x + w - 14
    out = '<rect x="%s" y="%s" width="%s" height="%s" rx="12" fill="%s" stroke="#c7cbe0" stroke-width="2"/><path d="M%s %s l%s 12 l%s -12" fill="%s" stroke="#c7cbe0" stroke-width="2"/><rect x="%s" y="%s" width="18" height="4" fill="%s"/>' % (f(x), f(y), f(w), f(h), c, f(tx - 6), f(y + h - 1), 4, 8, c, f(tx - 8), f(y + h - 3), c)
    if text: out += '<text x="%s" y="%s" font-family="Arial,sans-serif" font-weight="800" font-size="%s" text-anchor="middle" fill="%s">%s</text>' % (f(x + w / 2), f(y + h / 2 + fs * 0.36), fs, tc, text)
    return out
def zzz(x, y, c=PURPLE):
    return '<g font-family="Arial,sans-serif" font-weight="900" fill="%s"><text x="%s" y="%s" font-size="20">Z</text><text x="%s" y="%s" font-size="14">z</text><text x="%s" y="%s" font-size="10">z</text></g>' % (c, x, y, x + 16, y - 14, x + 28, y - 26)
def sweat(x, y, s=1):
    return '<path d="M%s %s q-6 10 0 13 q6 -3 0 -13z" fill="#7cc4ff" transform="translate(0 0)"/>' % (x, y) if s == 1 else ""
def motion(x, y, n=3, c=GRAY, dx=-18, gap=10):
    return "".join('<path d="M%s %s h%s" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (x, y + i * gap, dx, c) for i in range(n))
def flame(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M0 0 C-22 0 -26 -22 -16 -36 C-14 -26 -8 -24 -6 -26 C-10 -40 -2 -56 10 -62 C8 -48 26 -40 22 -18 C20 -6 12 0 0 0Z" fill="#ff7a1a"/><path d="M0 -2 C-10 -2 -12 -12 -6 -20 C-4 -14 0 -14 0 -18 C0 -26 4 -30 8 -32 C8 -22 16 -18 12 -8 C10 -4 6 -2 0 -2Z" fill="#ffd23f"/></g>' % (x, y, s)
def text(x, y, t, fs=16, c=INK, w=800, anchor="middle"):
    return '<text x="%s" y="%s" font-family="Arial,sans-serif" font-weight="%s" font-size="%s" text-anchor="%s" fill="%s">%s</text>' % (f(x), f(y), w, fs, anchor, c, t)
def sign(x, y, w, h, t, bg=YELLOW, tc=INK, fs=14, pole=True):
    out = ('<rect x="%s" y="%s" width="6" height="%s" fill="#64748b"/>' % (f(x + w / 2 - 3), f(y + h), 200 - y - h)) if pole else ""
    return out + '<rect x="%s" y="%s" width="%s" height="%s" rx="6" fill="%s" stroke="#fff" stroke-width="3"/>' % (f(x), f(y), f(w), f(h), bg) + text(x + w / 2, y + h / 2 + fs * 0.36, t, fs, tc)
def plate(x, y, s=1):
    return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (x, y, 40 * s, 12 * s)
def calendar(x, y, s=1, mark=True):
    out = '<g transform="translate(%s %s) scale(%s)"><rect x="-26" y="-24" width="52" height="50" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-26" y="-24" width="52" height="14" rx="6" fill="%s"/><path d="M-14 -30 V-18 M14 -30 V-18" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (x, y, s, RED, INK)
    for r in range(3):
        for c in range(4):
            out += '<rect x="%s" y="%s" width="8" height="7" rx="1.5" fill="#e2e8f0"/>' % (-20 + c * 11, -4 + r * 10)
    if mark: out += '<path d="M2 12 l8 8 M10 12 l-8 8" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % RED
    return out + "</g>"
def house(x, base, s=1, c="#fff", roof=RED):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-40 0 V-50 L0 -84 L40 -50 V0 Z" fill="%s"/><path d="M-48 -46 L0 -90 L48 -46" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="-10" y="-30" width="20" height="30" fill="%s"/><rect x="16" y="-40" width="14" height="14" fill="#9fd3ff"/><rect x="-30" y="-40" width="14" height="14" fill="#9fd3ff"/></g>' % (x, base, s, c, roof, BROWN)
def chair(x, base, s=1, c=BROWN):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-20" y="-80" width="8" height="80" fill="%s"/><rect x="-20" y="-40" width="44" height="8" fill="%s"/><rect x="16" y="-40" width="8" height="40" fill="%s"/><rect x="-20" y="-80" width="8" height="44" fill="%s"/></g>' % (x, base, s, c, c, c, c)
def magnifier(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><circle r="14" fill="#dff3ff" stroke="%s" stroke-width="5"/><path d="M10 10 L24 24" stroke="%s" stroke-width="7" stroke-linecap="round"/></g>' % (x, y, s, INK, INK)

# ---------- 単語ごとの絵 ----------
S = {}
def scene(word):
    def deco(fn): S[word] = fn; return fn
    return deco

@scene("blaze")
def _():
    return frame("blaze", "#2b2140", house(120, 204, 1.05, "#cfc6e6", "#7a5c9e") + flame(92, 130, 1.0) + flame(140, 118, 1.25) + flame(118, 96, 0.8) +
                 '<g fill="#6b6380" opacity=".7"><circle cx="150" cy="46" r="16"/><circle cx="170" cy="30" r="12"/><circle cx="130" cy="34" r="10"/></g>', "#3b3155")

@scene("bystander")
def _():
    # 奥：風で飛んだ帽子を追いかける人（小さく）／手前：それを見ているだけの人（スマホで撮影）
    run, rh, _ = person(70, 176, 0.55, BLUE, "shock", arms=[("L", 200, 24), ("R", -30, 22)], legs=True)
    hat = '<g transform="translate(40 58) rotate(-20)"><ellipse cx="0" cy="6" rx="18" ry="5" fill="%s"/><rect x="-10" y="-8" width="20" height="14" rx="5" fill="%s"/></g>' % (YELLOW, YELLOW)
    wind = '<path d="M70 50 q14 -8 28 0 M78 66 q12 -6 24 0" stroke="#9fb3d9" stroke-width="3" fill="none" stroke-linecap="round"/>'
    by, h, _ = person(178, 214, 0.9, PURPLE, "smile", arms=[("L", 205, 36)])
    px, py = h["L"]
    phone = '<rect x="%s" y="%s" width="16" height="26" rx="3" fill="%s"/><rect x="%s" y="%s" width="12" height="18" rx="1.5" fill="#bfdbfe"/><circle cx="%s" cy="%s" r="2.5" fill="%s"/>' % (f(px - 8), f(py - 22), INK, f(px - 6), f(py - 19), f(px + 13), f(py - 16), RED)
    view = '<path d="M%s %s L96 120 M%s %s L96 176" stroke="#9fb3d9" stroke-width="2" stroke-dasharray="4 5"/>' % (f(px - 8), f(py - 12), f(px - 8), f(py - 6))
    return frame("bystander", "#e9eefc", wind + hat + run + view + by + phone, "#cfd8f2", 214)

@scene("clumsy")
def _():
    p, h, _ = person(110, 205, 0.95, ORANGE, "shock", arms=[("L", 220, 30), ("R", -40, 30)])
    cups = '<g transform="translate(60 70) rotate(-25)"><rect x="-10" y="-12" width="20" height="24" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g><g transform="translate(176 56) rotate(30)"><rect x="-10" y="-12" width="20" height="24" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g><g transform="translate(150 28) rotate(-60)"><rect x="-10" y="-12" width="20" height="24" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g>'
    splash = '<g fill="#7cc4ff"><circle cx="72" cy="92" r="4"/><circle cx="84" cy="80" r="3"/><circle cx="168" cy="78" r="4"/></g>'
    peel = '<path d="M150 204 q10 -14 24 -4 q-8 -2 -12 6 q-6 -6 -12 -2z" fill="#ffd23f"/>'
    return frame("clumsy", "#fff3dc", '<g transform="rotate(-12 110 200)">' + p + "</g>" + cups + splash + peel, "#f2d9ab", 204)

@scene("congestion")
def _():
    cars = ""
    cols = [RED, BLUE, YELLOW, GREEN, PURPLE, ORANGE, TEAL, PINK]
    for row, y in enumerate((120, 168)):
        for i in range(4):
            cars += car(36 + i * 58 + (row * 20), y, 0.72, cols[(i + row * 3) % 8])
    return frame("congestion", "#dfe6f2", '<rect x="0" y="92" width="240" height="108" fill="#5b6478"/><path d="M0 146 H240" stroke="#fff" stroke-width="4" stroke-dasharray="16 12"/>' + cars +
                 text(48, 60, "!!", 26, RED) + '<g fill="%s"><text x="176" y="64" font-family="Arial" font-weight="900" font-size="22">…</text></g>' % GRAY, "#9aa5bf", 200)

@scene("cultivate")
def _():
    p, h, _ = person(70, 196, 0.85, GREEN, "happy", arms=[("R", 40, 34)])
    hoe = '<path d="M%s %s L150 196" stroke="%s" stroke-width="6" stroke-linecap="round"/><path d="M144 190 l16 6 l-4 8" fill="%s"/>' % (f(h["R"][0]), f(h["R"][1]), BROWN, GRAY)
    rows = "".join('<path d="M%s 214 q20 -10 40 0" stroke="#8a5a34" stroke-width="5" fill="none"/>' % x for x in (20, 80, 140, 200))
    return frame("cultivate", "#e6f6ff", sun(200, 48, 18) + p + hoe + rows + sprout(110, 214, 0.7) + sprout(170, 214, 0.8) + sprout(220, 214, 0.6), "#b98657", 200)

@scene("discard")
def _():
    p, h, _ = person(78, 204, 0.9, BLUE, "neutral", arms=[("R", -30, 34)])
    can = '<path d="M150 204 L156 130 H212 L218 204 Z" fill="#94a3b8"/><rect x="146" y="120" width="76" height="12" rx="4" fill="#64748b"/><path d="M172 142 V194 M196 142 V194" stroke="#cbd5e1" stroke-width="4"/>'
    paper = '<g transform="translate(160 70)"><path d="M-12 -10 l10 -4 l12 6 l2 12 l-10 8 l-12 -4z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g>'
    traj = '<path d="M110 100 Q138 50 168 96" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="4 6"/>' % GRAY
    return frame("discard", "#eef5ff", can + traj + paper + p + arrow(184, 92, 184, 116, GRAY, 5), "#d5e1f2", 204)

@scene("edible")
def _():
    mush = '<g transform="translate(90 150)"><rect x="-10" y="-10" width="20" height="40" rx="8" fill="#fff4e0"/><path d="M-40 -6 C-40 -40 40 -40 40 -6 Z" fill="#d6874a"/><circle cx="-16" cy="-22" r="5" fill="#fff" opacity=".7"/><circle cx="10" cy="-28" r="4" fill="#fff" opacity=".7"/></g>'
    fork = '<g transform="translate(176 120) rotate(20)"><rect x="-3" y="-10" width="6" height="70" rx="3" fill="%s"/><path d="M-12 -40 V-14 Q0 -2 12 -14 V-40 M-4 -40 V-18 M4 -40 V-18" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/></g>' % (GRAY, GRAY)
    return frame("edible", "#effae9", plate(100, 186, 1.2) + mush + fork + check(196, 46, 1.2), "#d8efcf", 204)

@scene("eliminate")
def _():
    out = ""
    for i, (y, c) in enumerate(((60, BLUE), (110, ORANGE), (160, GREEN))):
        out += '<circle cx="70" cy="%s" r="16" fill="%s"/>' % (y, c) + '<rect x="96" y="%s" width="90" height="12" rx="6" fill="#cbd5e1"/>' % (y - 6)
    out += '<path d="M50 110 H200" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % RED + cross(212, 110, 0.9)
    return frame("eliminate", "#fff6f0", '<rect x="34" y="28" width="172" height="176" rx="12" fill="#fff" stroke="#f1d5c4" stroke-width="3"/>' + out)

@scene("heed")
def _():
    p, h, (hx, hy, hr) = person(80, 206, 0.95, TEAL, "worried", arms=[("R", -60, 26)])
    ear = '<path d="M%s %s c10 -2 12 14 2 16" stroke="%s" stroke-width="4" fill="%s"/>' % (f(hx + hr - 4), f(hy - 8), SKIN2, SKIN)
    tri = '<g transform="translate(176 100)"><path d="M0 -44 L42 30 H-42 Z" fill="%s" stroke="#fff" stroke-width="5" stroke-linejoin="round"/><path d="M0 -14 V10" stroke="%s" stroke-width="8" stroke-linecap="round"/><circle cx="0" cy="22" r="5" fill="%s"/></g>' % (YELLOW, INK, INK)
    waves = '<path d="M128 70 q8 8 0 16 M138 64 q14 14 0 28" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % ORANGE
    return frame("heed", "#fff8e6", tri + waves + p + ear, "#f0e1b8", 206)

@scene("overdue")
def _():
    return frame("overdue", "#f3efff", book(80, 120, 1.6, PURPLE, -8) + calendar(170, 104, 1.3) + '<g transform="translate(170 178)"><circle r="22" fill="#fff" stroke="%s" stroke-width="4"/><path d="M0 -12 V0 L9 6" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/></g>' % (RED, RED) + text(80, 212, "!!", 22, RED), None)

@scene("vulnerable")
def _():
    chick = '<g transform="translate(110 176)"><ellipse cx="0" cy="0" rx="26" ry="22" fill="#ffe066"/><circle cx="0" cy="-26" r="16" fill="#ffe066"/><circle cx="-6" cy="-28" r="2.6" fill="%s"/><circle cx="6" cy="-28" r="2.6" fill="%s"/><path d="M-4 -22 L4 -22 L0 -16Z" fill="%s"/><path d="M-30 6 L-20 -4 M30 6 L20 -4" stroke="#ffd23f" stroke-width="4"/></g>' % (INK, INK, ORANGE)
    shell = '<path d="M76 190 L86 176 L96 188 L108 174 L120 188 L132 174 L144 188 V206 H76Z" fill="#fff" stroke="#e2e8f0" stroke-width="2"/>'
    hawk = '<g transform="translate(176 56)"><path d="M-46 0 Q-24 -18 0 0 Q24 -18 46 0 Q24 -6 0 10 Q-24 -6 -46 0Z" fill="#475569"/><circle cx="0" cy="2" r="7" fill="#475569"/></g>'
    return frame("vulnerable", "#e7f3ff", hawk + chick + shell + '<path d="M140 132 l6 -8 M150 140 l8 -4" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % INK, "#cfe3f7", 206)

@scene("enforce")
def _():
    p, h, _ = person(80, 206, 1.0, "#2c4a8a", "angry", arms=[("R", -20, 30)])
    cap = '<path d="M56 98 Q80 76 104 98 Z" fill="#1e3366"/><rect x="54" y="96" width="54" height="6" rx="3" fill="#1e3366"/><circle cx="80" cy="88" r="4" fill="%s"/>' % YELLOW
    whistle = '<g transform="translate(%s %s)"><rect x="0" y="-8" width="22" height="14" rx="6" fill="%s"/></g>' % (f(h["R"][0]), f(h["R"][1]), GRAY)
    rule = sign(150, 60, 76, 52, "RULE", "#fff", RED, 16)
    return frame("enforce", "#eaf0ff", rule + p + cap + whistle + '<path d="M128 94 l10 -6 M130 104 l12 0" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % ORANGE, "#cdd8f5", 206)

@scene("evaluate")
def _():
    sheet = '<rect x="56" y="34" width="128" height="164" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>'
    lines = "".join('<rect x="72" y="%s" width="64" height="8" rx="4" fill="#e2e8f0"/>' % y for y in (90, 112, 134, 156))
    stars = "".join('<path d="M%s 64 l4 9 l10 1 l-7.5 6.5 l2.3 9.5 l-8.8 -5 l-8.8 5 l2.3 -9.5 l-7.5 -6.5 l10 -1z" fill="%s"/>' % (x, YELLOW if i < 3 else "#e2e8f0") for i, x in enumerate((84, 108, 132, 156)))
    return frame("evaluate", "#fff7e0", sheet + stars + lines + '<circle cx="160" cy="146" r="22" fill="none" stroke="%s" stroke-width="5"/>' % RED + text(160, 153, "B+", 18, RED) + '<g transform="translate(196 196) rotate(-40)"><rect x="-5" y="-40" width="10" height="44" rx="2" fill="%s"/><path d="M-5 4 L0 14 L5 4Z" fill="%s"/></g>' % (YELLOW, "#f5d0a9"))

@scene("fragile")
def _():
    b = box(50, 100, 140, 100, "#d6a56f")
    lab = '<rect x="70" y="128" width="100" height="44" rx="4" fill="#fff"/>' + text(120, 158, "FRAGILE", 18, RED)
    glass = '<g transform="translate(120 60)"><path d="M-22 -36 H22 L16 10 Q0 22 -16 10Z" fill="#dff3ff" stroke="#7cc4ff" stroke-width="3"/><path d="M0 22 V36 M-14 38 H14" stroke="#7cc4ff" stroke-width="4" stroke-linecap="round"/><path d="M-6 -30 L2 -16 L-4 -6 L4 4" stroke="#7cc4ff" stroke-width="2.5" fill="none"/></g>'
    return frame("fragile", "#fff1f1", glass + b + lab + '<path d="M44 96 l-8 -6 M196 96 l8 -6" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY, "#f3d4d4", 200)

@scene("reluctant")
def _():
    a, h1, _ = person(62, 204, 0.85, BLUE, "sad", arms=[("R", -10, 40)], legs=True)
    b, h2, _ = person(176, 204, 0.85, ORANGE, "happy", arms=[("L", 190, 40)], legs=True)
    rope = '<path d="M%s %s L%s %s" stroke="%s" stroke-width="5"/>' % (f(h1["R"][0]), f(h1["R"][1]), f(h2["L"][0]), f(h2["L"][1]), BROWN)
    return frame("reluctant", "#eef6ff", '<g transform="rotate(-14 62 204)">' + a + "</g>" + b + rope + arrow(150, 60, 196, 60, ORANGE, 6) + '<path d="M30 204 l-12 0 M36 196 l-14 0" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GRAY + text(56, 70, "…", 24, GRAY), "#d6e5f5", 204)

@scene("resume")
def _():
    screen = '<rect x="40" y="50" width="160" height="110" rx="12" fill="%s"/>' % INK
    play = '<path d="M104 80 L144 105 L104 130Z" fill="#fff"/>'
    bar = '<rect x="56" y="140" width="128" height="6" rx="3" fill="#475569"/><rect x="56" y="140" width="64" height="6" rx="3" fill="%s"/><circle cx="120" cy="143" r="7" fill="%s"/>' % (RED, RED)
    pause = '<g opacity=".35"><rect x="52" y="174" width="10" height="26" rx="2" fill="%s"/><rect x="68" y="174" width="10" height="26" rx="2" fill="%s"/></g>' % (INK, INK)
    return frame("resume", "#eafaf3", screen + play + bar + pause + arrow(92, 188, 150, 188, GREEN, 6) + '<path d="M160 176 L180 188 L160 200Z" fill="%s"/>' % GREEN)

@scene("tranquil")
def _():
    lake = '<rect x="0" y="130" width="240" height="110" fill="#8fd0ef"/><path d="M30 160 h40 M140 180 h50 M80 206 h36" stroke="#d9f1fb" stroke-width="4" stroke-linecap="round"/>'
    hills = '<path d="M0 132 Q60 70 120 132 Q170 90 240 132Z" fill="#9fd8a8"/>'
    moon = '<circle cx="182" cy="56" r="18" fill="#fff6c9"/>'
    boat = '<path d="M90 146 H150 L140 158 H100Z" fill="%s"/><path d="M120 146 V112 L140 140Z" fill="#fff"/>' % BROWN
    return frame("tranquil", "#dff2ff", moon + hills + lake + boat)

@scene("weary")
def _():
    p, h, _ = person(110, 206, 1.0, PURPLE, "tired", arms=[("L", 110, 34), ("R", 70, 34)], legs=True)
    return frame("weary", "#eeeaf7", '<g transform="rotate(8 110 206)">' + p + "</g>" + '<path d="M150 70 q6 10 0 14 q-6 -4 0 -14z" fill="#7cc4ff"/>' + '<g transform="translate(182 120)"><rect x="-18" y="-10" width="36" height="20" rx="4" fill="#fff" stroke="%s" stroke-width="3"/><rect x="18" y="-4" width="4" height="8" fill="%s"/><rect x="-14" y="-6" width="6" height="12" fill="%s"/></g>' % (INK, INK, RED) + '<path d="M60 70 q10 -6 20 0" stroke="%s" stroke-width="3" fill="none"/>' % GRAY, "#d8d0ea", 206)

@scene("accelerate")
def _():
    gauge = '<g transform="translate(120 150)"><path d="M-80 0 A80 80 0 0 1 80 0" stroke="#e2e8f0" stroke-width="16" fill="none"/><path d="M-80 0 A80 80 0 0 1 56.6 -56.6" stroke="url(#g_acc)" stroke-width="16" fill="none"/><path d="M0 0 L52 -46" stroke="%s" stroke-width="6" stroke-linecap="round"/><circle r="10" fill="%s"/></g>' % (INK, INK)
    defs = '<defs><linearGradient id="g_acc"><stop offset="0" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>' % (GREEN, RED)
    return frame("accelerate", "#fff4ec", defs + gauge + car(120, 196, 0.8, RED) + motion(76, 186, 3, GRAY, -26, 8) + arrow(160, 40, 210, 40, RED, 7))

@scene("compartment")
def _():
    out = '<rect x="40" y="40" width="160" height="160" rx="10" fill="%s"/>' % BROWN
    for r in range(3):
        for c in range(3):
            out += '<rect x="%s" y="%s" width="46" height="46" rx="6" fill="#f5e1c8"/>' % (48 + c * 50, 48 + r * 50)
    out += coin(73, 76, 0.5) + heart(123, 74, 0.9) + book(173, 72, 0.5, BLUE) + '<circle cx="73" cy="124" r="12" fill="%s"/>' % ORANGE + '<rect x="110" y="112" width="26" height="22" rx="3" fill="#6b3b1f"/>' + '<path d="M162 128 l10 -12 l10 12z" fill="%s"/>' % GREEN + '<rect x="58" y="164" width="30" height="18" rx="3" fill="#fff"/>' + '<circle cx="123" cy="174" r="10" fill="%s"/>' % PINK + '<rect x="160" y="160" width="26" height="26" rx="13" fill="%s"/>' % PURPLE
    return frame("compartment", "#f6efe6", out)

@scene("decay")
def _():
    apple1 = '<g transform="translate(64 140)"><circle r="26" fill="%s"/><path d="M0 -26 q4 -10 10 -12" stroke="%s" stroke-width="4" fill="none"/></g>' % (RED, BROWN)
    apple2 = '<g transform="translate(176 146)"><path d="M-22 -10 C-26 14 -10 26 0 24 C12 26 24 12 20 -10 C14 -22 -14 -24 -22 -10Z" fill="#8a6b3a"/><circle cx="-6" cy="2" r="6" fill="#5b4422"/><circle cx="8" cy="10" r="4" fill="#5b4422"/><path d="M0 -20 q2 -8 6 -10" stroke="%s" stroke-width="3" fill="none"/></g>' % BROWN
    fly = '<g fill="%s"><circle cx="196" cy="98" r="3"/><circle cx="170" cy="92" r="3"/></g><path d="M192 98 q-4 -6 0 -8 M200 98 q4 -6 0 -8" stroke="%s" stroke-width="1.5" fill="none"/>' % (INK, GRAY)
    stink = '<path d="M160 116 q-6 -8 0 -14 q6 -6 0 -14 M184 114 q-6 -8 0 -14" stroke="#8bbf5a" stroke-width="3" fill="none"/>'
    return frame("decay", "#f4f1e8", apple1 + arrow(100, 140, 140, 140, GRAY, 5) + apple2 + fly + stink, "#e1dccb", 176)

@scene("descendant")
def _():
    def mini(x, y, c, k="smile", hs="short", hair=HAIR, s=0.45):
        return P(x, y, s, c, k, hair=hair, hairstyle=hs)
    lines = '<path d="M120 76 V96 M70 96 H170 M70 96 V112 M170 96 V112 M70 140 V156 M40 156 H100 M40 156 V170 M100 156 V170" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    out = lines + mini(120, 80, GRAY, "smile", "short", "#e2e8f0", 0.5) + mini(70, 144, BLUE, "smile") + mini(170, 144, ORANGE, "smile", "long") + mini(40, 204, GREEN, "happy") + mini(100, 204, PINK, "happy", "long")
    return frame("descendant", "#f0f7ef", out + arrow(212, 60, 212, 196, GREEN, 6), "#dceedc", 206)

@scene("disguise")
def _():
    p, h, (hx, hy, hr) = person(120, 210, 1.2, "#5b6478", "neutral")
    glasses = '<g stroke="%s" stroke-width="4" fill="#22223a"><circle cx="%s" cy="%s" r="9"/><circle cx="%s" cy="%s" r="9"/></g><path d="M%s %s h6" stroke="%s" stroke-width="4"/>' % (INK, f(hx - 10), f(hy - 2), f(hx + 10), f(hy - 2), f(hx - 3), f(hy - 2), INK)
    must = '<path d="M%s %s q-10 -2 -16 6 q8 -2 16 -1 q8 -1 16 1 q-6 -8 -16 -6z" fill="%s"/>' % (f(hx), f(hy + 8), HAIR)
    hat = '<path d="M%s %s h68 l-8 -6 h-52z" fill="%s"/><rect x="%s" y="%s" width="40" height="22" rx="4" fill="%s"/>' % (f(hx - 34), f(hy - 18), INK, f(hx - 20), f(hy - 40), INK)
    collar = '<path d="M90 126 L120 150 L150 126 V140 L120 164 L90 140Z" fill="#475569"/>'
    return frame("disguise", "#ece8f7", p + collar + glasses + must + hat + text(198, 58, "?", 30, PURPLE), "#d7d0ec", 210)

@scene("petition")
def _():
    sheet = '<rect x="50" y="30" width="120" height="176" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>' + text(110, 56, "PLEASE!", 16, BLUE)
    sigs = "".join('<path d="M66 %s q8 -8 14 0 t14 0 t14 -4" stroke="%s" stroke-width="2.5" fill="none" stroke-linecap="round"/><rect x="122" y="%s" width="34" height="4" rx="2" fill="#e2e8f0"/>' % (y, c, y - 4) for y, c in ((84, INK), (108, BLUE), (132, RED), (156, GREEN), (180, PURPLE)))
    pen = '<g transform="translate(190 150) rotate(30)"><rect x="-5" y="-50" width="10" height="56" rx="3" fill="%s"/><path d="M-5 6 L0 16 L5 6Z" fill="%s"/></g>' % (BLUE, INK)
    return frame("petition", "#eef3ff", sheet + sigs + pen + P(200, 104, 0.4, ORANGE, "happy", hairstyle="long") + P(214, 120, 0.4, GREEN, "happy"))

@scene("surplus")
def _():
    basket = '<path d="M40 150 H200 L184 206 H56Z" fill="%s"/><path d="M50 166 H190 M56 184 H184" stroke="#8a5a34" stroke-width="3"/>' % BROWN
    fruit = ""
    import random
    rnd = random.Random(3)
    cols = [RED, ORANGE, YELLOW, GREEN, PURPLE]
    pts = [(60, 140), (84, 136), (108, 132), (132, 132), (156, 136), (180, 140), (72, 116), (96, 110), (120, 106), (144, 110), (168, 116), (86, 88), (110, 82), (134, 86), (156, 92), (120, 60)]
    for i, (x, y) in enumerate(pts): fruit += '<circle cx="%s" cy="%s" r="13" fill="%s"/>' % (x, y, cols[i % 5])
    fall = '<circle cx="28" cy="196" r="12" fill="%s"/><circle cx="212" cy="200" r="12" fill="%s"/><circle cx="206" cy="176" r="10" fill="%s"/>' % (RED, YELLOW, ORANGE)
    return frame("surplus", "#fff8e8", fruit + basket + fall + text(196, 52, "+", 34, GREEN), "#f3e3bf", 206)

@scene("thrive")
def _():
    pot = '<path d="M86 160 H154 L146 206 H94Z" fill="#c8693a"/><rect x="80" y="152" width="80" height="12" rx="4" fill="#d97a48"/>'
    plant = '<path d="M120 152 V60" stroke="#2f9e57" stroke-width="6"/>' + "".join('<path d="M120 %s C%s %s %s %s %s %s C%s %s %s %s 120 %s Z" fill="#43c46b"/>' % (y, 120 + d * 10, y - 10, 120 + d * 40, y - 20, 120 + d * 46, y - 14, 120 + d * 36, y + 2, 120 + d * 14, y + 4, y) for y, d in ((140, -1), (124, 1), (106, -1), (90, 1), (74, -1)))
    flower = '<g transform="translate(120 52)"><g fill="%s"><circle cx="0" cy="-12" r="9"/><circle cx="11" cy="-4" r="9"/><circle cx="7" cy="10" r="9"/><circle cx="-7" cy="10" r="9"/><circle cx="-11" cy="-4" r="9"/></g><circle r="7" fill="%s"/></g>' % (PINK, YELLOW)
    return frame("thrive", "#eafbe9", sun(196, 46, 16) + pot + plant + flower + arrow(40, 180, 40, 70, GREEN, 7), "#cfeccc", 206)

@scene("vacant")
def _():
    seats = chair(60, 196, 0.8, "#94a3b8") + chair(190, 196, 0.8, "#94a3b8")
    p1 = P(60, 196, 0.6, BLUE, "smile") ; p2 = P(190, 196, 0.6, ORANGE, "smile", hairstyle="long")
    mid = chair(124, 196, 0.95, GREEN) + sign(96, 40, 56, 30, "FREE", "#fff", GREEN, 13, pole=False) + '<path d="M124 70 V100" stroke="%s" stroke-width="3" stroke-dasharray="4 4"/>' % GRAY
    return frame("vacant", "#eef7f1", seats + p1 + p2 + mid, "#d4eadb", 196)

@scene("bribe")
def _():
    table = '<rect x="20" y="120" width="200" height="14" rx="4" fill="%s"/><rect x="34" y="134" width="10" height="70" fill="%s"/><rect x="196" y="134" width="10" height="70" fill="%s"/>' % (BROWN, BROWN, BROWN)
    a, h1, _ = person(50, 206, 0.8, "#475569", "smirk", arms=[("R", 30, 42)])
    b, h2, _ = person(190, 206, 0.8, "#2c4a8a", "smirk", arms=[("L", 150, 42)])
    money = bill(120, 160, 1.1, -8)
    return frame("bribe", "#efece6", a + b + table + money + text(120, 60, "shh…", 18, GRAY), "#dcd6ca", 206)

@scene("contemplate")
def _():
    p, h, (hx, hy, hr) = person(80, 206, 1.0, TEAL, "think", arms=[("R", -80, 30)])
    dots = '<circle cx="130" cy="92" r="5" fill="#fff"/><circle cx="144" cy="74" r="7" fill="#fff"/>'
    cl = cloud(180, 52, 1.25)
    ideas = text(180, 64, "?", 26, PURPLE)
    return frame("contemplate", "#e7f6f5", p + dots + cl + ideas, "#cbe9e6", 206)

@scene("faint")
def _():
    nose = P(64, 206, 0.95, ORANGE, "calm")
    bowl = '<path d="M150 170 h70 a35 30 0 0 1 -70 0z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="185" cy="170" rx="35" ry="8" fill="#c98a2c"/><ellipse cx="172" cy="168" rx="9" ry="4" fill="#fff"/>'
    smell = ''.join('<path d="M%s 156 q-10 -14 0 -28 t0 -28" stroke="#c98a2c" stroke-width="4" fill="none" stroke-linecap="round" opacity="%s" stroke-dasharray="2 8"/>' % (x, o) for x, o in ((172, .35), (190, .25), (206, .18)))
    drift = '<path d="M150 96 q-12 -8 -24 0 t-24 0" stroke="#c98a2c" stroke-width="3" fill="none" stroke-linecap="round" opacity=".22" stroke-dasharray="2 8"/>'
    return frame("faint", "#fbf6ee", smell + drift + bowl + nose, "#efe4d3", 206)

@scene("itinerary")
def _():
    paper = '<rect x="28" y="28" width="184" height="184" rx="10" fill="#fff8e6" stroke="#e8d6a8" stroke-width="3"/>'
    route = '<path d="M60 176 C80 120 120 160 140 110 C156 72 186 96 186 60" stroke="%s" stroke-width="5" fill="none" stroke-dasharray="10 8" stroke-linecap="round"/>' % RED
    pins = "".join('<g transform="translate(%s %s)"><path d="M0 0 C0 0 -12 -12 -12 -20 A12 12 0 0 1 12 -20 C12 -12 0 0 0 0Z" fill="%s"/><circle cx="0" cy="-20" r="4.5" fill="#fff"/></g>' % (x, y, c) for x, y, c in ((60, 180, BLUE), (140, 114, ORANGE), (186, 64, GREEN)))
    plane = '<g transform="translate(100 74) rotate(-20)"><path d="M-20 4 L20 -6 L16 0 L20 8 L12 6 L6 14 L6 4 L-8 6 Z" fill="%s"/></g>' % BLUE
    return frame("itinerary", "#eef6ff", paper + route + pins + plane + '<rect x="44" y="40" width="70" height="8" rx="4" fill="#e8d6a8"/>')

@scene("segment")
def _():
    out = ""
    for i in range(8):
        a0 = math.radians(i * 45 + 4); a1 = math.radians(i * 45 + 41)
        r = 70; cx, cy = 120, 120
        off = 12 if i == 1 else 0
        mx, my = math.cos((a0 + a1) / 2) * off, math.sin((a0 + a1) / 2) * off
        out += '<path d="M%s %s L%s %s A%s %s 0 0 1 %s %s Z" fill="#ffa63d" stroke="#fff3dc" stroke-width="3"/>' % (f(cx + mx), f(cy + my), f(cx + mx + r * math.cos(a0)), f(cy + my + r * math.sin(a0)), r, r, f(cx + mx + r * math.cos(a1)), f(cy + my + r * math.sin(a1)))
    return frame("segment", "#fff6e6", '<circle cx="120" cy="120" r="80" fill="#ff8a1f"/>' + out + '<circle cx="120" cy="120" r="8" fill="#fff3dc"/>')

@scene("swell")
def _():
    def bal(x, y, r, c): return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/><path d="M%s %s q-4 10 2 20" stroke="%s" stroke-width="2" fill="none"/>' % (x, y, r, r * 1.15, c, x, y + r * 1.15, GRAY)
    return frame("swell", "#f3f0ff", bal(46, 150, 14, PINK) + arrow(66, 150, 86, 150, GRAY, 4) + bal(118, 136, 26, PINK) + arrow(150, 136, 168, 136, GRAY, 4) + bal(200, 112, 40, PINK) + '<path d="M176 92 q4 -8 12 -10" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>' + '<path d="M196 60 l4 -10 M214 64 l8 -8 M180 62 l-4 -10" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % ORANGE)

@scene("uphold")
def _():
    p, h, _ = person(120, 206, 1.0, BLUE, "proud", arms=[("L", -120, 46), ("R", -60, 46)], legs=True)
    beam = '<rect x="40" y="%s" width="160" height="16" rx="4" fill="%s"/>' % (f(h["L"][1] - 18), GRAY)
    scale_ = '<g transform="translate(120 %s)"><path d="M0 -6 V-40 M-36 -36 H36" stroke="%s" stroke-width="4"/><path d="M-36 -36 l-12 22 h24z M36 -36 l-12 22 h24z" fill="%s"/></g>' % (f(h["L"][1] - 18), YELLOW, YELLOW)
    return frame("uphold", "#eaf1ff", p + beam + scale_, "#d2def5", 206)

@scene("barricade")
def _():
    bar = ""
    for x in (30, 130):
        bar += '<rect x="%s" y="120" width="84" height="22" fill="#fff"/>' % x + "".join('<path d="M%s 120 l16 0 l-16 22 l-16 0z" fill="%s"/>' % (x + 8 + i * 28, ORANGE) for i in range(3))
        bar += '<rect x="%s" y="142" width="8" height="62" fill="%s"/><rect x="%s" y="142" width="8" height="62" fill="%s"/>' % (x + 8, GRAY, x + 68, GRAY)
    cones = "".join('<path d="M%s 204 l12 -36 l12 36z" fill="%s"/><rect x="%s" y="184" width="16" height="5" fill="#fff"/>' % (x, ORANGE, x + 4) for x in (8, 108, 208))
    stop = cross(120, 64, 1.3)
    return frame("barricade", "#f1f5f9", stop + bar + cones, "#d5dde7", 204)

@scene("bulky")
def _():
    p, h, _ = person(64, 206, 0.8, ORANGE, "worried", arms=[("R", -10, 34)], legs=True)
    big = box(86, 64, 136, 140, "#d6a56f") + '<path d="M86 76 L154 64 L222 76" stroke="#a8734a" stroke-width="3" fill="none"/>'
    return frame("bulky", "#fff4e6", big + p + '<path d="M40 100 q-6 10 0 13 q6 -3 0 -13z" fill="#7cc4ff"/>' + '<path d="M70 218 h20 M66 226 h28" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY, "#f0dfc4", 206)

@scene("concede")
def _():
    p, h, _ = person(110, 206, 1.0, "#64748b", "sad", arms=[("R", -70, 40)])
    flag = '<path d="M%s %s V%s" stroke="%s" stroke-width="4"/><path d="M%s %s h44 q-8 12 0 24 h-44z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0]), f(h["R"][1] + 6), f(h["R"][1] - 70), BROWN, f(h["R"][0]), f(h["R"][1] - 70))
    king = '<g transform="translate(0 0)"><path d="M-12 24 h24 l-4 -30 a10 10 0 1 0 -16 0z" fill="#e2e8f0" stroke="%s" stroke-width="2"/><path d="M-8 -24 l4 -8 l4 6 l4 -6 l4 8z" fill="%s"/></g>' % (GRAY, YELLOW)
    return frame("concede", "#eef1f6", p + flag + '<g transform="translate(40 194) rotate(-90) scale(.8)">' + king + "</g>", "#d7dde8", 206)

@scene("reconcile")
def _():
    a, h1, _ = person(64, 206, 0.9, BLUE, "happy", arms=[("R", 10, 34)])
    b, h2, _ = person(176, 206, 0.9, ORANGE, "happy", hairstyle="long", arms=[("L", 170, 34)])
    hs = '<circle cx="120" cy="%s" r="10" fill="%s"/>' % (f((h1["R"][1] + h2["L"][1]) / 2), SKIN)
    return frame("reconcile", "#fff0f5", a + b + hs + heart(120, 66, 1.4, PINK) + '<path d="M30 60 l10 10 M40 60 l-10 10 M200 60 l10 10 M210 60 l-10 10" stroke="#c7cbe0" stroke-width="3" stroke-linecap="round" opacity=".7"/>', "#f6d6e2", 206)

@scene("reconstruct")
def _():
    h = house(120, 204, 1.2, "#fff", RED)
    scaff = '<g stroke="%s" stroke-width="4"><path d="M54 204 V60 M186 204 V60 M54 100 H186 M54 150 H186 M54 100 L186 150"/></g>' % YELLOW
    crane = '<path d="M210 204 V30 H120 M210 30 L190 50 M150 30 V60" stroke="%s" stroke-width="5" fill="none"/>' % ORANGE + '<rect x="140" y="60" width="20" height="14" fill="%s"/>' % BROWN
    return frame("reconstruct", "#eef5ff", h + scaff + crane + '<g transform="translate(40 200)"><rect x="-14" y="-16" width="28" height="16" rx="2" fill="%s"/></g>' % "#c8693a", "#d5e1f2", 204)

@scene("shrug")
def _():
    p, h, _ = person(120, 210, 1.15, BLUE, "neutral", arms=[("L", 200, 40), ("R", -20, 40)])
    palms = '<path d="M%s %s v-10 M%s %s v-10" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (f(h["L"][0]), f(h["L"][1]), f(h["R"][0]), f(h["R"][1]), SKIN)
    return frame("shrug", "#eef3ff", p + palms + text(60, 60, "?", 28, GRAY) + text(184, 60, "?", 22, GRAY) + '<path d="M84 128 l-6 -8 M156 128 l6 -8" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY, "#d6e0f5", 210)

@scene("stroll")
def _():
    p, h, _ = person(96, 206, 0.9, GREEN, "calm", arms=[("R", 40, 30)], legs=True)
    dog = '<g transform="translate(176 196)"><ellipse cx="0" cy="-10" rx="22" ry="12" fill="%s"/><circle cx="20" cy="-22" r="10" fill="%s"/><path d="M-16 0 v10 M-4 0 v10 M8 0 v10 M16 0 v10" stroke="%s" stroke-width="4"/><circle cx="23" cy="-24" r="2" fill="%s"/><path d="M-22 -14 q-8 -8 -4 -14" stroke="%s" stroke-width="4" fill="none"/></g>' % (BROWN, BROWN, BROWN, INK, BROWN)
    leash = '<path d="M%s %s Q150 200 186 176" stroke="%s" stroke-width="2.5" fill="none"/>' % (f(h["R"][0]), f(h["R"][1]), RED)
    return frame("stroll", "#e8f7ff", sun(40, 46, 14) + tree(206, 140, 0.7) + cloud(130, 50, 0.8) + p + dog + leash + '<path d="M40 214 q8 -6 16 0" stroke="#7ac27a" stroke-width="3" fill="none"/>', "#bfe5bf", 206)

# ---------- 61〜120語目 ----------
def star(x, y, r, c=YELLOW):
    pts = []
    for i in range(10):
        a = math.radians(-90 + i * 36); rr = r if i % 2 == 0 else r * 0.45
        pts.append("%s,%s" % (f(x + rr * math.cos(a)), f(y + rr * math.sin(a))))
    return '<polygon points="%s" fill="%s" stroke-linejoin="round"/>' % (" ".join(pts), c)
def clock(x, y, r=18, h1=(0, -0.55), h2=(0.5, 0.1)):
    return '<circle cx="%s" cy="%s" r="%s" fill="#fff" stroke="%s" stroke-width="4"/><path d="M%s %s l%s %s M%s %s l%s %s" stroke="%s" stroke-width="3.5" stroke-linecap="round"/>' % (
        x, y, r, INK, x, y, f(h1[0] * r), f(h1[1] * r), x, y, f(h2[0] * r), f(h2[1] * r), INK)
def cat(x, base, s=1, c="#f2a65a", eyes="open"):
    t = 'translate(%s %s) scale(%s)' % (x, base, s)
    e = '<circle cx="12" cy="-42" r="2.6" fill="%s"/><circle cx="24" cy="-42" r="2.6" fill="%s"/>' % (INK, INK) if eyes == "open" else '<circle cx="12" cy="-41" r="3" fill="%s"/><circle cx="24" cy="-41" r="3" fill="%s"/><path d="M7 -44 h10 M19 -44 h10" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (INK, INK, c) if eyes == "half" else '<path d="M9 -42 h6 M21 -42 h6" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % INK
    return ('<g transform="%s"><path d="M-22 -14 q-22 -6 -16 -30" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-16" rx="24" ry="16" fill="%s"/>'
            '<circle cx="18" cy="-40" r="16" fill="%s"/><path d="M5 -50 l2 -16 l10 10z M31 -50 l-2 -16 l-10 10z" fill="%s"/>%s<path d="M16 -35 q2 2 4 0" stroke="%s" stroke-width="2" fill="none"/></g>') % (t, c, c, c, c, e, INK)
def thought(x, y, w, h, inner=""):
    return ('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(x), f(y), f(w / 2), f(h / 2)) + inner)

@scene("conform")
def _():
    row = "".join(P(x, 206, 0.55, BLUE, "smile", arms=[("R", -60, 26)]) for x in (32, 82, 132, 182))
    rule = sign(150, 26, 76, 32, "RULE", "#fff", RED, 15, pole=False)
    marks = "".join(check(x, 92, 0.5) for x in (32, 82, 132, 182))
    return frame("conform", "#eef3ff", rule + row + marks, "#d5def5", 206)

@scene("hasty")
def _():
    p, h, _ = person(130, 206, 0.9, ORANGE, "shock", arms=[("L", 160, 30), ("R", 20, 30)], legs=True)
    lean = '<g transform="rotate(14 130 206)">' + p + "</g>"
    papers = '<g transform="translate(50 70) rotate(-25)"><rect x="-12" y="-15" width="24" height="30" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g><g transform="translate(34 118) rotate(20)"><rect x="-10" y="-13" width="20" height="26" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g>'
    return frame("hasty", "#fff5ec", motion(82, 120, 4, GRAY, -34, 16) + papers + lean + clock(196, 48, 20, (0, -0.6), (0.55, -0.2)) + text(196, 92, "!!", 18, RED), "#f3dcc7", 206)

@scene("hectic")
def _():
    p = P(120, 214, 0.85, PURPLE, "shock", arms=[("L", 210, 30), ("R", -30, 30)])
    items = (clock(44, 58, 17) + calendar(196, 58, 0.75, False) +
             '<g transform="translate(36 140)"><rect x="-18" y="-12" width="36" height="26" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-18 -12 l18 14 l18 -14" stroke="#c7cbe0" stroke-width="2" fill="none"/></g>' +
             '<g transform="translate(204 140) rotate(12)"><rect x="-10" y="-18" width="20" height="36" rx="4" fill="%s"/><rect x="-7" y="-13" width="14" height="22" fill="#bfdbfe"/></g><path d="M222 116 q6 6 0 12 M228 112 q10 10 0 20" stroke="%s" stroke-width="2.5" fill="none"/>' % (INK, RED) +
             '<path d="M120 30 q-6 10 0 14 q6 -4 0 -14z" fill="#7cc4ff"/><path d="M98 24 l-4 -10 M142 24 l4 -10 M120 18 v-10" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % RED)
    return frame("hectic", "#f4f0ff", items + p, "#e2dbf7", 214)

@scene("intact")
def _():
    egg = '<ellipse cx="120" cy="168" rx="30" ry="38" fill="#fffaf0" stroke="#e8d6a8" stroke-width="3"/><ellipse cx="108" cy="152" rx="7" ry="10" fill="#fff"/>'
    fall = '<path d="M120 40 v60" stroke="%s" stroke-width="4" stroke-dasharray="6 8" stroke-linecap="round"/>' % GRAY + arrow(120, 96, 120 , 118, GRAY, 4)
    bump = '<path d="M80 206 l-10 -8 M160 206 l10 -8 M76 192 l-12 -2 M164 192 l12 -2" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY
    return frame("intact", "#eefaf3", fall + bump + egg + check(186, 64, 1.1), "#cdebd8", 206)

@scene("revolve")
def _():
    bowl = '<path d="M90 120 h60 a30 26 0 0 1 -60 0z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="120" cy="120" rx="30" ry="7" fill="#c98a2c"/><ellipse cx="110" cy="118" rx="8" ry="3.5" fill="#fff"/>'
    orbit = '<ellipse cx="120" cy="128" rx="96" ry="50" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="8 8"/>' % PURPLE
    head = '<g transform="translate(196 166)"><circle r="16" fill="%s"/><path d="M-16 -2 C-16 -22 16 -22 16 -2 C10 -10 -10 -10 -16 -2z" fill="%s"/><circle cx="-5" cy="1" r="2.4" fill="%s"/><circle cx="5" cy="1" r="2.4" fill="%s"/><path d="M-4 7 q4 4 8 0" stroke="%s" stroke-width="2" fill="none"/></g>' % (SKIN, HAIR, INK, INK, INK)
    arr = arrow(70, 172, 40, 150, PURPLE, 5) + arrow(170, 84, 200, 104, PURPLE, 5)
    return frame("revolve", "#f3f0ff", orbit + arr + bowl + head + '<path d="M120 100 q-6 -8 0 -16 M132 100 q-6 -8 0 -16" stroke="#c98a2c" stroke-width="2.5" fill="none" opacity=".5"/>')

@scene("rotate")
def _():
    mp = '<g transform="rotate(-24 120 116)"><rect x="76" y="80" width="88" height="72" rx="6" fill="#fff8e6" stroke="#e8d6a8" stroke-width="3"/><path d="M86 136 C100 110 130 128 154 92" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="6 6"/><path d="M112 86 v14 M106 94 l6 -8 l6 8" stroke="%s" stroke-width="3" fill="none"/><text x="112" y="116" font-family="Arial" font-weight="900" font-size="10" text-anchor="middle" fill="%s">N</text></g>' % (RED, INK, INK)
    circ = '<path d="M60 70 A70 70 0 0 1 186 76" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M180 166 A70 70 0 0 1 54 160" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>' % (ORANGE, ORANGE)
    heads = '<path d="M186 76 l-2 -16 M186 76 l-15 -4" stroke="%s" stroke-width="6" stroke-linecap="round"/><path d="M54 160 l2 16 M54 160 l15 4" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (ORANGE, ORANGE)
    return frame("rotate", "#fff6ea", circ + heads + mp)

@scene("sway")
def _():
    p, h, _ = person(120, 214, 0.95, TEAL, "sleep")
    body = '<g transform="rotate(-14 120 214)">' + p + "</g>"
    arcs = '<path d="M50 86 q-14 20 0 40 M190 86 q14 20 0 40" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % GRAY
    return frame("sway", "#ecf8f6", body + arcs + arrow(70, 60, 44, 80, GRAY, 4) + arrow(170, 60, 196, 80, GRAY, 4) + zzz(176, 50), "#cbe9e4", 214)

@scene("vivid")
def _():
    p = P(70, 214, 0.85, BLUE, "happy")
    bub = '<circle cx="104" cy="104" r="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="116" cy="88" r="8" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    pic = '<rect x="118" y="20" width="106" height="86" rx="14" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    inner = ('<g clip-path="url(#vv)"><clipPath id="vv"><rect x="124" y="26" width="94" height="74" rx="10"/></clipPath><rect x="124" y="26" width="94" height="74" fill="#7fd0ff"/>'
             + "".join('<path d="M130 %s A44 44 0 0 1 212 %s" stroke="%s" stroke-width="6" fill="none"/>' % (100, 100, c) if False else "" for c in ())
             + "".join('<circle cx="171" cy="104" r="%s" fill="none" stroke="%s" stroke-width="6"/>' % (r, c) for r, c in ((52, RED), (46, ORANGE), (40, YELLOW), (34, GREEN), (28, BLUE), (22, PURPLE)))
             + '<circle cx="200" cy="42" r="9" fill="%s"/><rect x="124" y="88" width="94" height="12" fill="#43c46b"/></g>' % YELLOW)
    spark = star(218, 120, 8, YELLOW) + star(116, 126, 6, PINK)
    return frame("vivid", "#fffbea", bub + pic + inner + spark + p, "#f3e7b9", 214)

@scene("cherish")
def _():
    p, h, _ = person(120, 214, 1.0, PINK, "happy", arms=[("L", 40, 30), ("R", 140, 30)])
    pencil = '<g transform="translate(120 152) rotate(-35)"><rect x="-6" y="-34" width="12" height="56" fill="%s"/><path d="M-6 22 l6 12 l6 -12z" fill="#ffe0b3"/><path d="M-2 30 l2 4 l2 -4z" fill="%s"/><rect x="-6" y="-40" width="12" height="7" fill="%s"/></g>' % (YELLOW, INK, PINK)
    hs = heart(56, 70, 1.1, RED) + heart(186, 56, 0.9, PINK) + heart(200, 110, 0.7, RED)
    return frame("cherish", "#fff0f6", p + pencil + '<circle cx="%s" cy="%s" r="7" fill="%s"/><circle cx="%s" cy="%s" r="7" fill="%s"/>' % (f(h["L"][0]), f(h["L"][1]), SKIN, f(h["R"][0]), f(h["R"][1]), SKIN) + hs, "#f8d6e5", 214)

@scene("proclaim")
def _():
    p, h, _ = person(70, 214, 0.95, ORANGE, "happy", arms=[("R", -20, 30)])
    hx, hy = h["R"]
    mega = '<g transform="translate(%s %s) rotate(-20)"><path d="M0 -8 L40 -24 V24 L0 8z" fill="%s"/><rect x="-10" y="-9" width="12" height="18" rx="3" fill="%s"/><path d="M8 8 l4 16" stroke="%s" stroke-width="5" stroke-linecap="round"/></g>' % (f(hx + 4), f(hy - 6), RED, GRAY, GRAY)
    waves = '<path d="M150 60 q16 22 6 50 M168 48 q22 30 8 68 M188 36 q28 40 10 86" stroke="%s" stroke-width="4.5" fill="none" stroke-linecap="round"/>' % RED
    banner = '<path d="M120 170 h96 l-10 14 l10 14 h-96 l10 -14z" fill="%s"/>' % YELLOW + text(166, 190, "TODAY!", 15)
    return frame("proclaim", "#fff4ec", waves + p + mega + banner, "#f5dcc8", 214)

@scene("ransom")
def _():
    c = cat(84, 206, 1.4)
    glasses = '<g transform="translate(150 196) rotate(-8)"><circle cx="-12" cy="0" r="10" fill="#dff3ff" stroke="%s" stroke-width="3.5"/><circle cx="14" cy="0" r="10" fill="#dff3ff" stroke="%s" stroke-width="3.5"/><path d="M-2 0 h6" stroke="%s" stroke-width="3.5"/></g>' % (INK, INK, INK)
    note = '<g transform="translate(176 66) rotate(6)"><rect x="-46" y="-36" width="92" height="72" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="-6" cy="-6" rx="22" ry="12" fill="%s"/><path d="M14 -6 l14 -10 v20z" fill="%s"/><circle cx="-18" cy="-8" r="2.5" fill="#fff"/>%s</g>' % (BLUE, BLUE, text(0, 26, "× 10", 15))
    return frame("ransom", "#f1f5ff", note + c + glasses, "#d6def3", 206)

@scene("serene")
def _():
    p = P(120, 196, 1.0, TEAL, "calm")
    legs = '<ellipse cx="120" cy="198" rx="44" ry="12" fill="#1f8f85"/>'
    water = '<path d="M20 222 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0" stroke="#9cd9e6" stroke-width="3" fill="none"/>'
    glow = '<circle cx="120" cy="120" r="92" fill="#fff" opacity=".35"/><circle cx="120" cy="120" r="70" fill="#fff" opacity=".35"/>'
    return frame("serene", "#e3f4f7", glow + p + legs + water + '<path d="M40 60 q6 -6 12 0 q6 -6 12 0" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY, "#cdebef", 206)

@scene("spontaneous")
def _():
    p, h, _ = person(110, 210, 0.95, ORANGE, "happy", arms=[("L", 220, 34), ("R", -50, 34)], legs=True)
    dance = '<g transform="rotate(-10 110 210)">' + p + "</g>"
    desk = '<rect x="160" y="160" width="70" height="10" rx="3" fill="%s"/><rect x="168" y="170" width="6" height="40" fill="%s"/><rect x="216" y="170" width="6" height="40" fill="%s"/><rect x="176" y="146" width="34" height="14" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(-6 193 153)"/>' % (BROWN, BROWN, BROWN)
    notes = '<g fill="%s"><circle cx="42" cy="70" r="7"/><rect x="47" y="40" width="4" height="30"/><circle cx="186" cy="50" r="7"/><rect x="191" y="20" width="4" height="30"/><path d="M191 20 h14 v8 h-14z"/></g>' % PURPLE
    return frame("spontaneous", "#fff6e8", notes + desk + dance + star(60, 120, 7, YELLOW) + star(160, 96, 6, PINK), "#f2dfc4", 210)

@scene("stale")
def _():
    bread = '<path d="M50 176 V130 C50 100 76 92 120 92 C164 92 190 100 190 130 V176 Z" fill="#c9a77c"/><path d="M60 170 V132 C60 110 80 104 120 104 C160 104 180 110 180 132 V170 Z" fill="#e8dcc6"/>'
    cracks = '<path d="M90 110 l8 14 l-6 10 M150 112 l-6 12 l8 12 M120 140 l4 12" stroke="#a8906c" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    spots = '<g fill="#8fa37a" opacity=".8"><circle cx="78" cy="150" r="6"/><circle cx="88" cy="160" r="4"/><circle cx="160" cy="146" r="5"/></g>'
    fly = '<g transform="translate(176 56)"><ellipse cx="0" cy="0" rx="6" ry="4" fill="%s"/><ellipse cx="-3" cy="-6" rx="5" ry="3" fill="#dbeafe"/><ellipse cx="4" cy="-6" rx="5" ry="3" fill="#dbeafe"/></g><path d="M150 76 q-10 -14 6 -18 q12 -2 14 -2" stroke="%s" stroke-width="2" fill="none" stroke-dasharray="3 4"/>' % (INK, GRAY)
    return frame("stale", "#f4f1ea", bread + cracks + spots + fly + '<path d="M70 70 q4 -10 0 -18 M100 64 q4 -10 0 -18" stroke="%s" stroke-width="3" fill="none" opacity=".6"/>' % "#8fa37a", "#e2ddd0", 176)

@scene("summon")
def _():
    door = '<rect x="144" y="64" width="72" height="142" rx="4" fill="%s"/><circle cx="204" cy="140" r="5" fill="%s"/>' % (BROWN, YELLOW) + sign(148, 76, 64, 24, "OFFICE", "#fff", INK, 12, pole=False)
    spk = '<g transform="translate(60 40)"><path d="M-10 -8 h8 l12 -10 v36 l-12 -10 h-8z" fill="%s"/><path d="M16 -6 q6 6 0 12 M22 -12 q12 12 0 24" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/></g>' % (GRAY, RED)
    p = P(80, 206, 0.85, BLUE, "worried", legs=True)
    return frame("summon", "#eef2fb", door + spk + bubble(86, 18, 52, 30, "!", "L", 20, WHITE, RED) + p + arrow(116, 170, 140, 170, ORANGE, 5), "#d5dcef", 206)

@scene("thaw")
def _():
    puddle = '<ellipse cx="120" cy="196" rx="80" ry="14" fill="#9fd3ff"/>'
    ice = '<path d="M80 190 V130 q0 -10 10 -10 h60 q10 0 10 10 V190 q-10 6 -20 0 q-10 8 -20 0 q-10 8 -20 0 q-10 6 -20 0z" fill="#dff3ff" stroke="#9fd3ff" stroke-width="3"/><path d="M92 134 h18" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    drops = '<path d="M90 200 q-4 8 0 10 q4 -2 0 -10z M150 198 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>'
    return frame("thaw", "#fff8e8", sun(190, 50, 20) + puddle + ice + drops + '<path d="M60 110 q8 -8 0 -16 M178 110 q8 -8 0 -16" stroke="%s" stroke-width="3" fill="none" opacity=".6"/>' % ORANGE, "#f1e6c8", 206)

@scene("halt")
def _():
    pts = " ".join("%s,%s" % (f(160 + 42 * math.cos(math.radians(22.5 + 45 * i))), f(80 + 42 * math.sin(math.radians(22.5 + 45 * i)))) for i in range(8))
    stop = '<rect x="157" y="120" width="6" height="86" fill="#64748b"/><polygon points="%s" fill="%s" stroke="#fff" stroke-width="4"/>' % (pts, RED) + text(160, 88, "STOP", 20, WHITE, 900)
    p = P(70, 206, 0.9, BLUE, "surprised", arms=[("L", 190, 26), ("R", -10, 26)], legs=True)
    skid = '<path d="M28 210 h30 M20 218 h40" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY
    return frame("halt", "#fff1f1", stop + p + skid, "#f3d4d4", 206)

@scene("nutritious")
def _():
    pl = '<ellipse cx="120" cy="160" rx="86" ry="30" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>'
    broc = '<g transform="translate(82 140)"><rect x="-4" y="0" width="8" height="18" fill="#7cc47c"/><circle cx="-10" cy="-4" r="11" fill="%s"/><circle cx="8" cy="-6" r="12" fill="%s"/><circle cx="0" cy="-14" r="11" fill="%s"/></g>' % (GREEN, GREEN, "#28a05f")
    carrot = '<g transform="translate(124 146) rotate(30)"><path d="M-7 -20 h14 l-7 40z" fill="%s"/><path d="M0 -20 l-6 -12 M0 -20 l0 -14 M0 -20 l6 -12" stroke="%s" stroke-width="3" stroke-linecap="round"/></g>' % (ORANGE, GREEN)
    fish = '<g transform="translate(164 152)"><ellipse cx="0" cy="0" rx="20" ry="10" fill="#ff9a8a"/><path d="M18 0 l12 -9 v18z" fill="#ff9a8a"/><circle cx="-10" cy="-2" r="2" fill="%s"/></g>' % INK
    egg = '<ellipse cx="120" cy="172" rx="14" ry="10" fill="#fff" stroke="#eee" stroke-width="1"/><circle cx="120" cy="172" r="6" fill="%s"/>' % YELLOW
    return frame("nutritious", "#effaf1", pl + broc + carrot + fish + egg + star(50, 70, 10) + star(190, 60, 12) + star(120, 46, 8), "#d4eed9", 200)

@scene("obstacle")
def _():
    road = '<path d="M0 206 H240" stroke="#d1c7b8" stroke-width="0"/>'
    rock = '<path d="M120 206 C110 150 140 120 170 126 C200 132 214 170 206 206Z" fill="#9aa3b5"/><path d="M146 150 q10 -8 22 -2" stroke="#c7ccd9" stroke-width="4" fill="none" stroke-linecap="round"/>'
    p = P(60, 206, 0.85, ORANGE, "surprised", legs=True)
    goal = '<rect x="226" y="120" width="4" height="86" fill="#64748b"/><path d="M230 120 h-28 l8 10 l-8 10 h28z" fill="%s"/>' % GREEN
    return frame("obstacle", "#f3f6ff", road + goal + rock + p + '<path d="M96 120 q24 -40 60 -20" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="5 6"/>' % GRAY + text(120, 70, "?", 22, GRAY), "#e0d8c8", 206)

@scene("optimistic")
def _():
    p = P(120, 214, 1.0, YELLOW, "happy", arms=[("L", 220, 30), ("R", -40, 30)])
    sky = cloud(70, 56, 1.0, "#c3ccdc") + sun(160, 52, 20) + cloud(176, 72, 0.7, WHITE)
    rain = '<path d="M54 90 l-4 10 M74 92 l-4 10 M94 90 l-4 10" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>'
    return frame("optimistic", "#eaf6ff", sky + rain + p + star(40, 150, 8) + star(204, 140, 9), "#cde6f7", 214)

@scene("perspective")
def _():
    a = P(40, 206, 0.75, BLUE, "think")
    b = P(200, 206, 0.75, ORANGE, "think")
    num = '<g transform="rotate(90 120 160)">' + text(120, 188, "6", 80, PURPLE, 900) + "</g>"
    mat = '<ellipse cx="120" cy="204" rx="54" ry="10" fill="#e4dcff"/>'
    eyes = '<path d="M60 116 L96 170 M180 116 L144 170" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5"/>' % GRAY
    return frame("perspective", "#f6f2ff", mat + eyes + num + a + b + bubble(10, 30, 56, 40, "6", "R", 26, WHITE, PURPLE) + bubble(174, 30, 56, 40, "9", "L", 26, WHITE, PURPLE), "#e2dbf7", 206)

@scene("tackle")
def _():
    pile = "".join('<rect x="%s" y="%s" width="80" height="14" rx="2" fill="%s" stroke="#c7cbe0" stroke-width="2"/>' % (140 + (i % 2) * 4, 192 - i * 15, "#fff" if i % 3 else "#e8eefc") for i in range(10))
    p = P(70, 206, 0.95, RED, "angry", arms=[("L", 200, 28), ("R", -40, 28)])
    sleeve = '<path d="M100 132 l10 -6 M38 124 l-8 -8" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    return frame("tackle", "#fff3ef", pile + p + sleeve + '<path d="M120 60 l6 10 l-8 4 l8 10" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % YELLOW, "#f3d9d0", 206)

@scene("abundant")
def _():
    t = tree(110, 206, 1.7)
    apples = "".join('<circle cx="%s" cy="%s" r="7" fill="%s"/>' % (x, y, RED) for x, y in ((80, 80), (100, 62), (126, 70), (146, 92), (70, 110), (96, 104), (124, 104), (150, 120), (112, 86), (138, 60), (84, 132), (118, 128)))
    basket = '<path d="M164 180 h64 l-8 26 h-48z" fill="%s"/>' % BROWN + "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, RED) for x, y in ((176, 176), (192, 172), (208, 176), (184, 162), (200, 160), (216, 168)))
    return frame("abundant", "#eefaf0", t + apples + basket + '<circle cx="60" cy="200" r="7" fill="%s"/>' % RED, "#cfeccf", 206)

@scene("altitude")
def _():
    mt = '<path d="M10 206 L110 60 L210 206Z" fill="#8aa0c8"/><path d="M110 60 L90 90 L104 86 L114 96 L130 88Z" fill="#fff"/><path d="M150 206 L196 130 L240 206Z" fill="#a9bde0"/>'
    ruler = '<path d="M226 206 V60" stroke="%s" stroke-width="3"/>' % INK + "".join('<path d="M220 %s h12" stroke="%s" stroke-width="3"/>' % (y, INK) for y in (60, 97, 134, 171)) + '<path d="M110 60 H220" stroke="%s" stroke-width="2.5" stroke-dasharray="5 5"/>' % RED
    lab = sign(140, 28, 76, 26, "3000 m", "#fff", RED, 13, pole=False)
    return frame("altitude", "#e9f2ff", mt + ruler + lab + cloud(40, 50, 0.6), "#b7c9a6", 206)

@scene("assess")
def _():
    gem = '<g transform="translate(90 140)"><path d="M-36 -14 L-22 -34 H22 L36 -14 L0 30Z" fill="#9fd8ff"/><path d="M-36 -14 H36 M-22 -34 L-8 -14 L0 30 M22 -34 L8 -14 L0 30 M-8 -14 L0 -34 L8 -14" stroke="#fff" stroke-width="2" fill="none"/></g>'
    clip = '<rect x="150" y="70" width="70" height="92" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="172" y="64" width="26" height="10" rx="3" fill="%s"/>' % GRAY + star(166, 98, 7) + star(182, 98, 7) + star(198, 98, 7) + star(214, 98, 7, "#dde3ee") + '<path d="M162 122 h46 M162 136 h36 M162 150 h42" stroke="#dde3ee" stroke-width="4" stroke-linecap="round"/>'
    return frame("assess", "#f0f6ff", gem + magnifier(104, 124, 1.8) + clip, "#d9e3f3", 200)

@scene("bankrupt")
def _():
    wallet = '<path d="M50 120 h120 a10 10 0 0 1 10 10 v60 a10 10 0 0 1 -10 10 h-120 a10 10 0 0 1 -10 -10 v-60 a10 10 0 0 1 10 -10z" fill="%s"/><path d="M40 136 C80 100 140 100 180 136" fill="#6d4a2f"/><rect x="150" y="150" width="34" height="22" rx="8" fill="#6d4a2f"/>' % BROWN
    moth = '<g transform="translate(120 70)"><ellipse cx="-10" cy="0" rx="12" ry="8" fill="#d8d2c4"/><ellipse cx="10" cy="0" rx="12" ry="8" fill="#d8d2c4"/><ellipse cx="0" cy="2" rx="3" ry="9" fill="%s"/></g><path d="M120 112 q-14 -16 0 -30" stroke="%s" stroke-width="2" fill="none" stroke-dasharray="3 4"/>' % (GRAY, GRAY)
    chart = arrow(176, 30, 222, 92, RED, 6)
    return frame("bankrupt", "#f6f3ee", wallet + moth + chart + text(70, 60, "0", 30, GRAY, 900), "#e3ddd2", 206)

@scene("discontent")
def _():
    p = P(120, 214, 1.0, GRAY, "angry", arms=[("L", 120, 22), ("R", 60, 22)])
    storm = cloud(120, 46, 1.2, "#7c8799") + '<path d="M118 70 l-8 16 h10 l-6 16" stroke="%s" stroke-width="4" fill="none" stroke-linejoin="round"/>' % YELLOW
    grumble = '<path d="M46 110 q8 -8 16 0 t16 0 M162 110 q8 -8 16 0 t16 0" stroke="%s" stroke-width="3" fill="none"/>' % INK
    return frame("discontent", "#eef0f4", storm + grumble + p + text(44, 150, "ブー", 16, GRAY) + text(196, 150, "ブー", 16, GRAY), "#d6dae3", 214)

@scene("exceptional")
def _():
    small = "".join(star(x, y, 16, "#cfd6e3") for x, y in ((40, 180), (90, 196), (150, 196), (200, 180), (40, 120), (200, 120)))
    glow = '<circle cx="120" cy="96" r="70" fill="%s" opacity=".18"/><circle cx="120" cy="96" r="52" fill="%s" opacity=".2"/>' % (YELLOW, YELLOW)
    rays = "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (f(120 + 60 * math.cos(math.radians(a))), f(96 + 60 * math.sin(math.radians(a))), f(120 + 76 * math.cos(math.radians(a))), f(96 + 76 * math.sin(math.radians(a))), "#ffb300") for a in range(-90, 270, 30))
    return frame("exceptional", "#f7f5ff", small + glow + rays + star(120, 96, 50, YELLOW) + '<path d="M106 84 q4 -12 14 -14" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".8"/>')

def piece(x, y, c, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-30 -30 H-8 a8 8 0 1 1 16 0 H30 V-8 a8 8 0 1 1 0 16 V30 H-30Z" fill="%s"/></g>' % (x, y, s, c)
@scene("integrate")
def _():
    grid = piece(84, 104, BLUE) + piece(144, 104, ORANGE) + piece(84, 164, GREEN)
    moving = '<g transform="translate(26 18)">' + piece(162, 160, PURPLE) + "</g>" + motion(232, 178, 3, GRAY, -12, 10)
    return frame("integrate", "#f3f5ff", '<rect x="54" y="74" width="120" height="120" rx="6" fill="none" stroke="#c7cbe0" stroke-width="3" stroke-dasharray="8 6"/>' + grid + moving + arrow(190, 156, 172, 168, GRAY, 4))

@scene("offset")
def _():
    base = '<path d="M120 80 V196 M90 200 h60" stroke="%s" stroke-width="7" stroke-linecap="round"/><path d="M40 80 H200" stroke="%s" stroke-width="6" stroke-linecap="round"/><path d="M40 80 l-20 50 h40z M200 80 l-20 50 h40z" fill="none" stroke="%s" stroke-width="2.5"/><circle cx="120" cy="76" r="8" fill="%s"/>' % (GRAY, INK, GRAY, YELLOW)
    pans = '<path d="M14 130 h52 q-4 14 -26 14 q-22 0 -26 -14z M174 130 h52 q-4 14 -26 14 q-22 0 -26 -14z" fill="#cfd6e3"/>'
    dumb = '<g transform="translate(40 118)"><rect x="-20" y="-3" width="40" height="6" fill="%s"/><rect x="-24" y="-11" width="8" height="22" rx="2" fill="%s"/><rect x="16" y="-11" width="8" height="22" rx="2" fill="%s"/></g>' % (GRAY, INK, INK)
    don = "".join('<g transform="translate(%s %s)"><circle r="11" fill="#e8a96a"/><circle r="10" fill="%s" opacity=".9"/><circle r="4" fill="#cfd6e3"/></g>' % (x, y, PINK) for x, y in ((188, 118), (212, 118), (200, 100)))
    return frame("offset", "#f5f7fb", base + pans + dumb + don + text(120, 46, "=", 34, GREEN, 900), "#e1e6ef", 200)

@scene("raid")
def _():
    fridge = '<rect x="120" y="40" width="90" height="166" rx="8" fill="#dfe6f0"/><path d="M120 100 h90" stroke="#b9c3d3" stroke-width="3"/><path d="M120 104 L78 120 V200 L120 206" fill="#fff6c8"/><rect x="128" y="108" width="74" height="92" fill="#fffbe0"/><path d="M128 140 h74 M128 172 h74" stroke="#e8dca0" stroke-width="3"/><rect x="138" y="120" width="16" height="20" rx="3" fill="%s"/><circle cx="180" cy="128" r="10" fill="%s"/><rect x="146" y="152" width="40" height="18" rx="4" fill="%s"/>' % (BLUE, RED, YELLOW)
    light = '<path d="M128 108 L20 206 H128Z" fill="#fff6a8" opacity=".35"/>'
    p = P(70, 206, 0.85, PURPLE, "surprised", arms=[("R", -10, 34)])
    moon = '<circle cx="40" cy="40" r="16" fill="#ffe9a8"/><circle cx="48" cy="34" r="14" fill="#2c3157"/>'
    return frame("raid", "#2c3157", moon + light + fridge + p + '<g transform="translate(210 0)">' + cat(0, 206, 0.6, "#f2a65a") + "</g>", "#3b416b", 206)

@scene("unanimously")
def _():
    xs = (30, 75, 120, 165, 210)
    cols = (BLUE, ORANGE, GREEN, PINK, PURPLE)
    ppl = "".join(P(x, 214, 0.55, c, "happy", arms=[("R", -80, 34)]) for x, c in zip(xs, cols))
    return frame("unanimously", "#eef9f2", ppl + check(120, 46, 1.4) + text(120, 96, "5 / 5", 16, GREEN, 900), "#cfeed9", 214)

@scene("complication")
def _():
    tangle = ('<path d="M24 190 C60 190 50 120 90 120 C140 120 70 60 120 60 C170 60 100 150 150 150 C200 150 150 90 180 80 C220 70 200 140 160 130 C110 118 160 40 210 40" '
              'stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>' % RED +
              '<path d="M60 150 C100 170 140 100 100 90 C60 80 120 180 170 170 C210 160 180 110 150 110" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>' % BLUE)
    return frame("complication", "#fff6f0", tangle + text(206, 206, "?!", 22, GRAY))

@scene("dehydration")
def _():
    p, h, _ = person(110, 214, 0.95, ORANGE, "tired", arms=[("L", 110, 30)])
    droop = '<g transform="rotate(10 110 214)">' + p + "</g>"
    bottle = '<g transform="translate(176 190) rotate(80)"><rect x="-12" y="-30" width="24" height="44" rx="6" fill="#e0f2ff" stroke="#9fd3ff" stroke-width="2"/><rect x="-6" y="-38" width="12" height="9" rx="2" fill="%s"/></g>' % BLUE
    drop = '<g transform="translate(184 116)"><path d="M0 -24 C-14 -4 -16 8 0 14 C16 8 14 -4 0 -24z" fill="#9fd3ff"/></g>' + cross(200, 132, 0.6)
    return frame("dehydration", "#fff6e5", sun(48, 46, 18) + droop + bottle + drop + '<path d="M66 100 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>', "#f1e2be", 214)

@scene("detour")
def _():
    roads = '<path d="M0 170 H240" stroke="#a9b3c4" stroke-width="36"/><path d="M8 170 H232" stroke="#fff" stroke-width="3" stroke-dasharray="12 10"/>'
    block = '<rect x="104" y="146" width="32" height="48" rx="4" fill="#fff"/><path d="M104 160 h32 M104 178 h32" stroke="%s" stroke-width="8"/>' % ORANGE
    path = '<path d="M36 160 C60 60 180 60 204 160" stroke="%s" stroke-width="6" fill="none" stroke-dasharray="12 9" stroke-linecap="round"/>' % GREEN + arrow(196, 132, 204, 160, GREEN, 6)
    bakery = '<g transform="translate(120 74)"><rect x="-26" y="-14" width="52" height="34" rx="4" fill="#ffe2b8"/><path d="M-30 -14 h60 l-6 -12 h-48z" fill="%s"/><ellipse cx="0" cy="6" rx="12" ry="7" fill="#d99a52"/></g>' % RED
    return frame("detour", "#eefaf3", roads + block + path + bakery + car(30, 176, 0.55, BLUE))

@scene("milestone")
def _():
    road = '<path d="M0 206 Q120 150 240 160" stroke="#d9cfbd" stroke-width="22" fill="none"/>'
    stone = '<path d="M90 206 V110 a30 30 0 0 1 60 0 V206z" fill="#b7bfcc"/><rect x="100" y="120" width="40" height="30" rx="4" fill="#fff"/>' + text(120, 142, "100", 16, INK, 900)
    flag = '<rect x="150" y="40" width="4" height="70" fill="%s"/><path d="M154 40 h40 l-10 12 l10 12 h-40z" fill="%s"/>' % (INK, RED)
    return frame("milestone", "#eef6ff", road + stone + flag + star(60, 70, 12) + star(206, 100, 9) + star(42, 130, 7, PINK), "#cfe3c7", 206)

@scene("portray")
def _():
    easel = '<path d="M150 206 L170 60 L190 206 M160 160 h40" stroke="%s" stroke-width="5" stroke-linecap="round" fill="none"/><rect x="130" y="58" width="84" height="98" rx="4" fill="#fff" stroke="#e2d8c6" stroke-width="3"/>' % BROWN
    face_ = '<circle cx="172" cy="100" r="22" fill="%s"/><path d="M150 98 C150 72 194 72 194 98 C186 86 158 86 150 98z" fill="%s"/>' % (SKIN, HAIR) + face(172, 102, 0.9, "smile") + '<path d="M146 156 C146 130 198 130 198 156" fill="%s"/>' % BLUE
    p, h, _ = person(64, 206, 0.9, ORANGE, "think", arms=[("R", -20, 40)])
    brush = '<path d="M%s %s l22 -14" stroke="%s" stroke-width="4" stroke-linecap="round"/><circle cx="%s" cy="%s" r="4" fill="%s"/>' % (f(h["R"][0]), f(h["R"][1]), BROWN, f(h["R"][0] + 22), f(h["R"][1] - 14), RED)
    return frame("portray", "#fbf7ef", easel + face_ + p + brush, "#eee3cf", 206)

@scene("prestigious")
def _():
    cup = '<path d="M84 50 h72 v30 a36 36 0 0 1 -72 0z" fill="%s"/><path d="M84 60 h-16 a16 16 0 0 0 16 30 M156 60 h16 a16 16 0 0 1 -16 30" stroke="%s" stroke-width="6" fill="none"/><rect x="112" y="114" width="16" height="30" fill="%s"/><rect x="92" y="142" width="56" height="16" rx="3" fill="%s"/><rect x="84" y="156" width="72" height="22" rx="3" fill="%s"/>' % (YELLOW, YELLOW, "#e0a100", "#e0a100", BROWN)
    laurel = "".join('<ellipse cx="%s" cy="%s" rx="10" ry="5" fill="%s" transform="rotate(%s %s %s)"/>' % (f(120 + sx * 80 * math.cos(math.radians(a))), f(110 + 70 * math.sin(math.radians(a))), GREEN, f(sx * (a + 90)), f(120 + sx * 80 * math.cos(math.radians(a))), f(110 + 70 * math.sin(math.radians(a)))) for sx in (-1, 1) for a in range(-40, 80, 20))
    return frame("prestigious", "#fffbea", laurel + cup + star(120, 76, 14, "#fff3c4") + star(40, 40, 8) + star(204, 34, 10), "#f3e7b9", 200)

@scene("relic")
def _():
    case = '<rect x="64" y="60" width="112" height="100" rx="6" fill="#e9f6ff" stroke="#b9d8ee" stroke-width="3" opacity=".9"/><rect x="56" y="160" width="128" height="46" rx="4" fill="%s"/>' % BROWN
    phone = '<g transform="translate(120 120)"><rect x="-16" y="-34" width="32" height="30" rx="5" fill="#8a94a8"/><rect x="-11" y="-29" width="22" height="18" rx="2" fill="#cde7ff"/><rect x="-16" y="-2" width="32" height="36" rx="5" fill="#9aa3b5"/>' + "".join('<circle cx="%s" cy="%s" r="2.4" fill="#e2e8f0"/>' % (x, y) for x in (-8, 0, 8) for y in (6, 14, 22)) + "</g>"
    light = '<path d="M120 0 L70 60 H170Z" fill="#fff6c8" opacity=".6"/>'
    tag = '<rect x="150" y="174" width="56" height="20" rx="3" fill="#fff"/><path d="M158 184 h40" stroke="#c7cbe0" stroke-width="3"/>'
    return frame("relic", "#f2efe8", light + case + phone + tag + '<path d="M72 70 l20 20 M152 70 l16 16" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".8"/>', "#ddd6c8", 206)

@scene("tempting")
def _():
    bread = '<g transform="translate(172 168)"><path d="M-40 18 V-6 C-40 -26 -20 -30 0 -30 C20 -30 40 -26 40 -6 V18Z" fill="#d99a52"/><path d="M-22 -18 l8 10 M0 -22 l8 10 M18 -18 l8 10" stroke="#f3c98a" stroke-width="4" stroke-linecap="round"/></g>'
    smell = '<path d="M160 128 C150 100 120 120 110 90 M184 126 C176 96 150 110 134 76" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".55"/>' % ORANGE
    p = P(62, 214, 0.9, GREEN, "love")
    drool = '<path d="M68 152 q-3 8 0 10 q3 -2 0 -10z" fill="#7cc4ff"/>'
    return frame("tempting", "#fff6ea", smell + bread + p + drool + heart(118, 52, 0.9, RED), "#f3dcc4", 214)

# ---------- 121〜180語目 ----------
def bird(x, y, s=1, c=YELLOW, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return ('<g transform="%s"><ellipse cx="0" cy="0" rx="16" ry="12" fill="%s"/><circle cx="12" cy="-8" r="9" fill="%s"/><path d="M20 -9 l9 3 l-9 3z" fill="%s"/><circle cx="14" cy="-10" r="2" fill="%s"/>'
            '<path d="M-4 -4 C-14 -24 -26 -16 -22 -4z" fill="%s" opacity=".8"/></g>') % (t, c, c, ORANGE, INK, c)
def pot(x, base, s=1, c="#c96a3c"):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-24 -30 h48 l-6 30 h-36z" fill="%s"/><rect x="-28" y="-36" width="56" height="10" rx="3" fill="%s"/></g>' % (x, base, s, c, c)
def flower_(x, base, s=1, c=PINK, droop=0):
    head = "".join('<circle cx="%s" cy="%s" r="7" fill="%s"/>' % (f(math.cos(math.radians(a)) * 9), f(math.sin(math.radians(a)) * 9), c) for a in range(0, 360, 72)) + '<circle r="6" fill="%s"/>' % YELLOW
    stem = '<path d="M0 0 C0 -30 %s -50 %s -62" stroke="#3a9d57" stroke-width="5" fill="none" stroke-linecap="round"/>' % (f(droop * 0.5), f(droop))
    return '<g transform="translate(%s %s) scale(%s)">%s<g transform="translate(%s -62) rotate(%s)">%s</g></g>' % (x, base, s, stem, f(droop), f(droop * 2), head)
def envelope(x, y, s=1, rot=0, c=WHITE):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-22" y="-15" width="44" height="30" rx="3" fill="%s" stroke="#c7cbe0" stroke-width="2"/><path d="M-22 -15 l22 16 l22 -16" stroke="#c7cbe0" stroke-width="2" fill="none"/></g>' % (x, y, rot, s, c)
def handshake(x, y, s=1, c1=BLUE, c2=ORANGE):
    return ('<g transform="translate(%s %s) scale(%s)"><path d="M-70 10 L-20 0" stroke="%s" stroke-width="16" stroke-linecap="round"/><path d="M70 10 L20 0" stroke="%s" stroke-width="16" stroke-linecap="round"/>'
            '<rect x="-22" y="-12" width="44" height="22" rx="11" fill="%s"/><path d="M-8 -12 v22 M2 -12 v22 M12 -12 v20" stroke="%s" stroke-width="2"/></g>') % (x, y, s, c1, c2, SKIN, SKIN2)
def bear(x, base, s=1):
    return ('<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-40" rx="34" ry="40" fill="#8a5a3b"/><circle cx="0" cy="-92" r="26" fill="#8a5a3b"/><circle cx="-20" cy="-112" r="9" fill="#8a5a3b"/><circle cx="20" cy="-112" r="9" fill="#8a5a3b"/>'
            '<ellipse cx="0" cy="-84" rx="11" ry="8" fill="#d9b38c"/><circle cx="0" cy="-88" r="3.5" fill="%s"/><circle cx="-9" cy="-98" r="3" fill="%s"/><circle cx="9" cy="-98" r="3" fill="%s"/><ellipse cx="0" cy="-34" rx="18" ry="22" fill="#a8774f"/></g>') % (x, base, s, INK, INK, INK)

@scene("accord")
def _():
    sofa = '<rect x="50" y="150" width="140" height="40" rx="10" fill="%s"/><rect x="60" y="120" width="120" height="36" rx="10" fill="#9b84ff"/><rect x="40" y="140" width="22" height="50" rx="8" fill="%s"/><rect x="178" y="140" width="22" height="50" rx="8" fill="%s"/>' % (PURPLE, PURPLE, PURPLE)
    line = '<path d="M120 124 V188" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/>'
    return frame("accord", "#f3f0ff", sofa + line + handshake(120, 70, 1.0, BLUE, "#f2a65a") + check(120, 30, 0.8) + text(84, 176, "A", 16, WHITE) + text(156, 176, "B", 16, WHITE), "#ddd6f3", 196)

@scene("filthy")
def _():
    mug = '<path d="M70 96 h80 v80 a14 14 0 0 1 -14 14 h-52 a14 14 0 0 1 -14 -14z" fill="#e9e3d4"/><path d="M150 112 h14 a18 18 0 0 1 0 36 h-14" stroke="#e9e3d4" stroke-width="10" fill="none"/><ellipse cx="110" cy="98" rx="40" ry="8" fill="#5b4a33"/>'
    dirt = '<g fill="#8b7a52" opacity=".85"><circle cx="86" cy="130" r="8"/><circle cx="124" cy="150" r="11"/><circle cx="100" cy="170" r="6"/><circle cx="136" cy="118" r="5"/><path d="M76 108 q8 20 0 34" stroke="#8b7a52" stroke-width="4" fill="none"/></g>'
    stink = '<path d="M92 80 q-10 -14 0 -28 t0 -28 M118 80 q-10 -14 0 -28 t0 -28" stroke="#8fa37a" stroke-width="4" fill="none" stroke-linecap="round"/>'
    flies = "".join('<g transform="translate(%s %s)"><ellipse rx="5" ry="3.5" fill="%s"/><ellipse cx="-3" cy="-5" rx="4" ry="2.5" fill="#dbeafe"/><ellipse cx="3" cy="-5" rx="4" ry="2.5" fill="#dbeafe"/></g>' % (x, y, INK) for x, y in ((170, 60), (196, 92), (50, 70)))
    return frame("filthy", "#f2efe6", stink + mug + dirt + flies, "#ddd6c4", 196)

@scene("intruder")
def _():
    win = '<rect x="20" y="40" width="96" height="110" rx="4" fill="#2c3157" stroke="#c7cbe0" stroke-width="6"/><path d="M68 40 v110 M20 95 h96" stroke="#c7cbe0" stroke-width="4"/>' + '<circle cx="50" cy="66" r="10" fill="#ffe9a8"/>'
    p, h, (hx, hy, hr) = person(150, 210, 0.95, "#3b3f55", "smirk", arms=[("L", 200, 30), ("R", -20, 26)], legs=True)
    mask = '<rect x="%s" y="%s" width="%s" height="%s" rx="6" fill="%s"/>' % (f(hx - hr), f(hy - 10), f(hr * 2), 12, INK) + '<circle cx="%s" cy="%s" r="3" fill="#fff"/><circle cx="%s" cy="%s" r="3" fill="#fff"/>' % (f(hx - 8), f(hy - 4), f(hx + 8), f(hy - 4))
    alarm = '<g transform="translate(206 36)"><path d="M-14 10 a14 14 0 0 1 28 0z" fill="%s"/><rect x="-16" y="10" width="32" height="6" rx="2" fill="%s"/><path d="M-26 -6 l-8 -6 M26 -6 l8 -6 M0 -14 v-10" stroke="%s" stroke-width="4" stroke-linecap="round"/></g>' % (RED, GRAY, RED)
    return frame("intruder", "#e8ebf6", win + p + mask + alarm + text(206, 80, "!", 18, RED), "#cfd5ea", 210)

@scene("invalid")
def _():
    tk = '<g transform="rotate(-8 120 120)"><rect x="40" y="70" width="160" height="96" rx="10" fill="#fff4d6" stroke="#e8c96a" stroke-width="3"/><path d="M150 70 v96" stroke="#e8c96a" stroke-width="3" stroke-dasharray="6 5"/>%s%s<path d="M56 140 h70" stroke="#e8d6a8" stroke-width="5" stroke-linecap="round"/></g>' % (text(72, 98, "FREE", 16, ORANGE, 900), text(176, 126, "1998", 13, GRAY))
    stamp = '<g transform="rotate(-18 112 134)"><rect x="56" y="112" width="112" height="44" rx="6" fill="#fff4d6" fill-opacity=".6" stroke="%s" stroke-width="5"/>%s</g>' % (RED, text(112, 144, "VOID", 28, RED, 900))
    return frame("invalid", "#fff8ee", tk + stamp + cross(196, 196, 0.9))

@scene("liberate")
def _():
    cage = '<path d="M40 200 V110 a50 50 0 0 1 100 0 V200" fill="none" stroke="%s" stroke-width="5"/>' % GRAY + "".join('<path d="M%s 200 V%s" stroke="%s" stroke-width="3"/>' % (x, 96 if 60 < x < 120 else 110, GRAY) for x in (56, 72, 88, 104, 120)) + '<path d="M36 200 h108" stroke="%s" stroke-width="6"/>' % GRAY
    door = '<path d="M140 120 L184 100 V170 L140 190" fill="none" stroke="%s" stroke-width="5"/>' % GRAY
    return frame("liberate", "#eef7ff", cage + door + bird(192, 60, 1.3, YELLOW) + '<path d="M150 110 q20 -30 30 -40" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="5 6"/>' % GRAY + sun(36, 40, 12), "#d6e6f5", 200)

@scene("perilous")
def _():
    cliffs = '<path d="M0 120 H60 L70 240 H0Z M180 120 H240 V240 H170Z" fill="#8a7a66"/>'
    bridge = '<path d="M60 122 Q120 160 180 122" stroke="%s" stroke-width="4" fill="none"/>' % BROWN + "".join('<rect x="%s" y="%s" width="8" height="5" fill="#c9a77c"/>' % (f(64 + i * 12), f(122 + 38 * (1 - ((64 + i * 12 + 4 - 120) / 60) ** 2) * 0.95)) for i in range(10))
    p = '<g transform="rotate(8 112 156)">' + P(112, 158, 0.6, ORANGE, "scared", arms=[("L", 200, 26), ("R", -20, 26)], legs=True) + "</g>"
    return frame("perilous", "#e6efff", '<rect y="170" width="240" height="70" fill="#5aa0d8"/>' + cliffs + bridge + p + '<path d="M100 220 l10 -8 l10 8 l10 -8 l10 8" stroke="#fff" stroke-width="3" fill="none"/>')

@scene("stunned")
def _():
    p = P(120, 214, 1.05, BLUE, "shock")
    bolt = '<path d="M40 50 l20 20 l-12 4 l18 20" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M200 50 l-20 20 l12 4 l-18 20" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/>' % (YELLOW, YELLOW)
    return frame("stunned", "#eef3ff", bolt + p + text(120, 40, "!!", 30, RED, 900) + '<path d="M70 120 l-14 -4 M170 120 l14 -4 M74 140 l-14 4 M166 140 l14 4" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY, "#d6def3", 214)

@scene("tedious")
def _():
    p, h, _ = person(80, 214, 0.95, GRAY, "tired", arms=[("R", -60, 20)])
    scroll = '<rect x="140" y="20" width="76" height="200" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M150 %s h%s" stroke="#dde3ee" stroke-width="4" stroke-linecap="round"/>' % (34 + i * 12, 56 if i % 3 else 40) for i in range(15))
    return frame("tedious", "#f2f2f6", scroll + clock(44, 46, 18) + p + zzz(96, 90, GRAY), "#dedfe7", 214)

@scene("unveil")
def _():
    ped = '<rect x="70" y="160" width="80" height="46" rx="4" fill="#cfd6e3"/>'
    thing = '<g transform="translate(110 130)"><rect x="-26" y="-30" width="52" height="60" rx="10" fill="%s"/><circle cx="0" cy="-4" r="14" fill="#fff"/><path d="M-6 -4 l5 5 l9 -9" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/></g>' % (BLUE, BLUE)
    cloth = '<path d="M150 50 C190 60 200 130 214 196 L176 196 C176 150 168 100 150 84z" fill="%s"/>' % RED
    p, h, _ = person(206, 206, 0.6, ORANGE, "happy", arms=[("L", 230, 30)])
    return frame("unveil", "#fff8ec", ped + thing + cloth + star(60, 70, 10) + star(110, 48, 12) + star(60, 128, 7, PINK) + motion(170, 70, 3, GRAY, 20, 10), "#f2e2c9", 206)

@scene("clarify")
def _():
    blur = '<g filter="url(#bl)">%s</g><filter id="bl"><feGaussianBlur stdDeviation="3"/></filter>' % (text(60, 132, "?#%", 28, GRAY, 900))
    lens = magnifier(170, 116, 2.2)
    clear = text(170, 126, "A=B", 20, BLUE, 900)
    return frame("clarify", "#f0f6ff", blur + arrow(96, 120, 124, 120, GRAY, 4) + lens + clear + '<path d="M150 56 l-6 -10 M170 50 v-12 M190 56 l6 -10" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % YELLOW)

@scene("commend")
def _():
    a, h1, _ = person(70, 214, 0.9, PURPLE, "happy", arms=[("R", -30, 34)])
    b = P(170, 214, 0.85, ORANGE, "proud")
    thumb = '<g transform="translate(%s %s)"><rect x="-8" y="-6" width="16" height="16" rx="4" fill="%s"/><rect x="-4" y="-20" width="7" height="16" rx="3.5" fill="%s"/></g>' % (f(h1["R"][0]), f(h1["R"][1]), SKIN, SKIN)
    return frame("commend", "#fbf3ff", a + thumb + b + bubble(16, 20, 90, 36, "Great!", "R", 18, WHITE, PURPLE) + star(176, 46, 14) + star(206, 74, 9) + star(146, 66, 8), "#ead9f5", 214)

@scene("correlation")
def _():
    axes = '<path d="M40 30 V200 H214" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % INK
    import random
    rnd = random.Random(7)
    dots = "".join('<circle cx="%s" cy="%s" r="6" fill="%s"/>' % (f(x), f(196 - (x - 40) * 0.82 + rnd.uniform(-16, 16)), BLUE) for x in range(58, 206, 14))
    line = '<path d="M50 186 L210 54" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % ORANGE
    return frame("correlation", "#f4f7ff", axes + dots + line)

@scene("escort")
def _():
    g1 = P(54, 210, 0.8, "#2f4a8a", "smile", legs=True)
    g2 = P(186, 210, 0.8, "#2f4a8a", "smile", legs=True)
    mid = P(120, 210, 0.75, ORANGE, "worried", legs=True)
    hats = '<path d="M34 124 h40 l-6 -12 h-28z M166 124 h40 l-6 -12 h-28z" fill="%s"/>' % INK
    return frame("escort", "#eef2fb", g1 + g2 + mid + hats + arrow(90, 50, 150, 50, GRAY, 5), "#d5dcef", 210)

@scene("gulp")
def _():
    p, h, (hx, hy, hr) = person(90, 214, 1.0, GREEN, "sleep", arms=[("R", -60, 34)])
    carton = '<g transform="translate(%s %s) rotate(-60)"><rect x="-14" y="-30" width="28" height="48" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-14 -30 l14 -12 l14 12" fill="#e8eefc" stroke="#c7cbe0" stroke-width="2"/><rect x="-14" y="-8" width="28" height="12" fill="%s"/></g>' % (f(hx + 30), f(hy - 8), BLUE)
    gl = text(178, 86, "GULP", 22, BLUE, 900)
    return frame("gulp", "#eefaf3", p + carton + gl + '<path d="M150 120 h40 M156 134 h30" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY, "#cfeed9", 214)

@scene("interrogate")
def _():
    lamp = '<path d="M120 0 V40" stroke="%s" stroke-width="3"/><path d="M96 54 a24 18 0 0 1 48 0z" fill="%s"/><path d="M98 56 L40 206 H200 L142 56z" fill="#fff6a8" opacity=".45"/>' % (INK, GRAY)
    desk = '<rect x="30" y="170" width="180" height="12" rx="3" fill="%s"/>' % BROWN
    p = P(120, 172, 0.8, GRAY, "scared")
    q = text(40, 90, "?", 30, RED, 900) + text(200, 80, "?", 26, RED, 900) + text(186, 130, "?", 20, RED, 900)
    return frame("interrogate", "#2c3157", lamp + p + desk + q + '<path d="M140 110 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>', "#3b416b", 206)

@scene("intrigued")
def _():
    door = '<rect x="132" y="50" width="80" height="156" rx="4" fill="%s"/><circle cx="144" cy="134" r="5" fill="%s"/>' % (BROWN, YELLOW) + sign(136, 62, 72, 44, "", WHITE, RED, 12, pole=False) + text(172, 80, "DO NOT", 12, RED, 900) + text(172, 97, "OPEN", 12, RED, 900)
    p = P(70, 206, 0.95, BLUE, "think", arms=[("R", -70, 22)])
    return frame("intrigued", "#f5f3ff", door + p + text(110, 60, "?", 30, PURPLE, 900) + star(98, 90, 7, YELLOW), "#e2dbf7", 206)

@scene("precision")
def _():
    t = "".join('<circle cx="110" cy="118" r="%s" fill="%s"/>' % (r, c) for r, c in ((80, RED), (62, WHITE), (44, RED), (26, WHITE), (10, RED)))
    dart = '<path d="M110 118 L196 46" stroke="%s" stroke-width="5" stroke-linecap="round"/><path d="M196 46 l14 -2 l-4 -10 l-10 -2z" fill="%s"/>' % (INK, BLUE)
    return frame("precision", "#f4f6fb", t + dart + '<circle cx="110" cy="118" r="4" fill="%s"/>' % INK + text(120, 228, "100", 16, GREEN, 900))

@scene("scarcity")
def _():
    shelf = '<rect x="24" y="40" width="192" height="166" rx="6" fill="#f0e2c8"/>' + "".join('<rect x="24" y="%s" width="192" height="8" fill="%s"/>' % (y, BROWN) for y in (90, 140, 190))
    bread = '<g transform="translate(176 180)"><path d="M-20 8 C-24 -14 24 -14 20 8z" fill="#e8b85a"/><path d="M-12 -2 l24 0 M-8 -8 l16 0" stroke="#f6d48e" stroke-width="2"/></g>'
    tags = "".join('<rect x="%s" y="%s" width="20" height="10" rx="2" fill="#fff"/>' % (x, y) for x, y in ((50, 98), (110, 148), (50, 198), (140, 98)))
    return frame("scarcity", "#fff9ef", shelf + tags + bread + text(80, 70, "...", 20, GRAY) + text(120, 128, "SOLD OUT", 14, RED, 900))

@scene("wither")
def _():
    return frame("wither", "#f6f1e6", pot(120, 206, 1.3) + flower_(120, 160, 1.1, "#c9a3a3", 40) + '<path d="M120 120 C104 112 98 120 94 128 M120 140 C138 134 144 142 148 150" stroke="#9aa26a" stroke-width="5" fill="none" stroke-linecap="round"/>' + '<ellipse cx="190" cy="200" rx="9" ry="4" fill="#c9a3a3"/><ellipse cx="70" cy="204" rx="8" ry="3.5" fill="#c9a3a3"/>', "#e2dbc8", 206)

@scene("correspondence")
def _():
    a = P(40, 214, 0.65, BLUE, "happy")
    b = '<g transform="translate(200 214)"><ellipse cx="0" cy="-24" rx="20" ry="28" fill="%s"/><ellipse cx="0" cy="-20" rx="12" ry="20" fill="#fff"/><circle cx="0" cy="-60" r="16" fill="%s"/><circle cx="-5" cy="-62" r="2.5" fill="#fff"/><circle cx="5" cy="-62" r="2.5" fill="#fff"/><path d="M-4 -54 l4 5 l4 -5z" fill="%s"/></g>' % (INK, INK, ORANGE)
    return frame("correspondence", "#eef6ff", a + b + envelope(120, 60, 1.0, -10) + arrow(70, 84, 170, 40, GRAY, 4) + envelope(120, 150, 1.0, 8, "#fff4d6") + arrow(170, 130, 70, 170, GRAY, 4), "#d6e6f5", 214)

@scene("encounter")
def _():
    trees = tree(30, 206, 0.9, "#2a8f5a") + tree(214, 206, 0.9, "#2a8f5a")
    p = P(70, 206, 0.85, ORANGE, "surprised")
    return frame("encounter", "#e8f6ec", trees + p + bear(160, 206, 0.8) + text(116, 60, "!", 28, RED, 900) + text(150, 50, "!", 24, RED, 900), "#bfe3c8", 206)

@scene("expire")
def _():
    carton = '<g transform="translate(90 130)"><rect x="-34" y="-50" width="68" height="110" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M-34 -50 l34 -26 l34 26" fill="#e8eefc" stroke="#c7cbe0" stroke-width="3"/><rect x="-34" y="-10" width="68" height="26" fill="%s"/>%s</g>' % (BLUE, text(0, 8, "MILK", 15, WHITE, 900))
    cal = calendar(176, 110, 1.2, True)
    return frame("expire", "#f3f6fb", carton + cal + text(176, 176, "EXP", 16, RED, 900) + '<path d="M76 50 q-6 -10 0 -18" stroke="#8fa37a" stroke-width="3" fill="none"/>', "#dbe2ee", 196)

@scene("obsolete")
def _():
    player = '<rect x="40" y="90" width="150" height="96" rx="10" fill="#8a94a8"/><circle cx="78" cy="138" r="24" fill="#5b6478"/><circle cx="152" cy="138" r="24" fill="#5b6478"/><circle cx="78" cy="138" r="8" fill="#cfd6e3"/><circle cx="152" cy="138" r="8" fill="#cfd6e3"/><rect x="60" y="72" width="110" height="18" rx="4" fill="#6b7489"/>'
    web = '<path d="M190 90 L230 60 M190 90 L232 98 M190 90 L208 50 M200 82 Q212 72 222 76 Q218 90 212 94 M206 66 Q218 64 226 70" stroke="#c7cbe0" stroke-width="2" fill="none"/>'
    dust = '<g fill="#c7cbe0"><circle cx="60" cy="84" r="3"/><circle cx="120" cy="80" r="2.5"/><circle cx="160" cy="84" r="3"/></g>'
    return frame("obsolete", "#f2efe8", player + web + dust + text(60, 50, "OLD", 18, GRAY, 900), "#ddd6c8", 196)

@scene("perish")
def _():
    puddle = '<path d="M40 204 C30 186 80 180 110 184 C150 176 196 186 188 204 Z" fill="#ffd1e0"/>'
    cone = '<g transform="translate(150 192) rotate(-100)"><path d="M0 -40 L-14 0 H14Z" fill="#e8b85a" transform="rotate(180 0 -20)"/></g>'
    cone = '<path d="M140 196 L190 186 L188 204 Z" fill="#e8b85a"/><path d="M150 194 l8 8 M164 192 l8 10 M176 190 l6 10" stroke="#c98a2c" stroke-width="2"/>'
    blob = '<path d="M108 196 C100 176 140 168 146 186 C150 196 130 200 108 196Z" fill="%s"/>' % PINK
    sad = '<circle cx="118" cy="186" r="2.5" fill="%s"/><circle cx="132" cy="184" r="2.5" fill="%s"/><path d="M120 194 q5 -4 10 0" stroke="%s" stroke-width="2" fill="none"/>' % (INK, INK, INK)
    return frame("perish", "#fff6ea", sun(190, 50, 22) + puddle + blob + sad + cone + '<path d="M90 150 q6 -8 0 -16 M114 140 q6 -8 0 -16 M138 150 q6 -8 0 -16" stroke="%s" stroke-width="3" fill="none" opacity=".6"/>' % ORANGE, "#f2dfc4", 206)

@scene("skeptical")
def _():
    tub = '<path d="M120 150 h100 v30 a14 14 0 0 1 -14 14 h-72 a14 14 0 0 1 -14 -14z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M126 150 h88" stroke="#9fd3ff" stroke-width="6"/>' + "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/>' % (x, y, r) for x, y, r in ((140, 140, 8), (160, 134, 10), (186, 138, 7), (204, 142, 6)))
    c = cat(60, 206, 1.4, "#f2a65a", eyes="half")
    brow = '<path d="M68 136 l10 -4 M84 132 l10 4" stroke="%s" stroke-width="2.5" stroke-linecap="round"/>' % INK
    return frame("skeptical", "#eef6ff", tub + c + text(110, 70, "?", 32, PURPLE, 900) + text(130, 98, "...", 18, GRAY), "#d6e6f5", 206)

@scene("spacious")
def _():
    room = '<path d="M20 30 H220 V206 H20Z" fill="#fff"/><path d="M20 206 L60 170 H180 L220 206" fill="#efe4d3"/><path d="M60 170 V60 H180 V170" fill="none" stroke="#e2d8c6" stroke-width="3"/><path d="M20 30 L60 60 M220 30 L180 60" stroke="#e2d8c6" stroke-width="3"/>'
    ch = chair(120, 186, 0.35)
    arr = arrow(100, 120, 34, 120, BLUE, 5) + arrow(140, 120, 206, 120, BLUE, 5)
    return frame("spacious", "#f7f2ea", room + ch + arr + '<rect x="90" y="70" width="60" height="40" rx="4" fill="#bfe3ff"/>')

@scene("transmit")
def _():
    tower = '<path d="M60 206 L80 80 L100 206 M66 170 H94 M70 130 H90" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/><circle cx="80" cy="76" r="7" fill="%s"/>' % (GRAY, RED)
    waves = "".join('<path d="M%s %s a%s %s 0 0 1 0 %s" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (90 + i * 16, 50 - i * 6, 10 + i * 4, 18 + i * 8, 52 + i * 12, BLUE) for i in range(3))
    phone = '<g transform="translate(180 150)"><rect x="-18" y="-32" width="36" height="64" rx="6" fill="%s"/><rect x="-14" y="-25" width="28" height="44" fill="#bfdbfe"/>%s</g>' % (INK, envelope(0, -3, 0.45))
    return frame("transmit", "#eef4ff", tower + waves + phone + '<path d="M130 120 L160 140" stroke="%s" stroke-width="3" stroke-dasharray="4 6"/>' % BLUE, "#d6e0f3", 206)

@scene("certify")
def _():
    paper = '<rect x="30" y="40" width="180" height="140" rx="8" fill="#fffaf0" stroke="%s" stroke-width="4"/><rect x="40" y="50" width="160" height="120" rx="4" fill="none" stroke="#ead7a6" stroke-width="2"/>' % "#e0a100"
    lines = text(120, 82, "CERTIFICATE", 15, "#a87a00", 900) + '<path d="M60 106 h120 M70 124 h100" stroke="#e8d6a8" stroke-width="5" stroke-linecap="round"/>'
    seal = '<g transform="translate(168 168)"><path d="M-10 10 l-8 34 l12 -8 l8 10 l4 -36z M10 10 l8 34 l-12 -8 l-8 10 l-4 -36z" fill="%s"/><circle r="22" fill="%s"/><circle r="14" fill="none" stroke="#fff" stroke-width="2"/></g>' % (RED, RED)
    return frame("certify", "#f7f4ea", paper + lines + seal + check(168, 168, 0.6, RED))

@scene("division")
def _():
    pz = '<circle cx="120" cy="120" r="84" fill="#e8b85a"/><circle cx="120" cy="120" r="72" fill="#ffcf6b"/>' + "".join('<circle cx="%s" cy="%s" r="9" fill="%s"/>' % (x, y, RED) for x, y in ((90, 90), (150, 92), (100, 150), (150, 146), (124, 66), (70, 124), (170, 122)))
    cuts = "".join('<path d="M120 120 L%s %s" stroke="#fff6e0" stroke-width="5"/>' % (f(120 + 86 * math.cos(math.radians(a))), f(120 + 86 * math.sin(math.radians(a)))) for a in range(-90, 270, 60))
    return frame("division", "#fff3ea", pz + cuts + '<g transform="translate(14 -10) rotate(8 120 120)"></g>')

@scene("lease")
def _():
    h = house(76, 190, 0.9, "#fff", BLUE)
    doc = '<rect x="140" y="56" width="76" height="100" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(178, 80, "LEASE", 13, BLUE, 900) + '<path d="M152 96 h52 M152 110 h44 M152 124 h52" stroke="#dde3ee" stroke-width="4" stroke-linecap="round"/><path d="M154 142 q10 -10 20 0 t20 -4" stroke="%s" stroke-width="2.5" fill="none"/>' % INK
    key = '<g transform="translate(170 184) rotate(-20)"><circle r="10" fill="none" stroke="%s" stroke-width="6"/><path d="M10 0 h32 M32 0 v8 M40 0 v8" stroke="%s" stroke-width="6" stroke-linecap="round"/></g>' % (YELLOW, YELLOW)
    return frame("lease", "#eef6ff", h + doc + key + calendar(36, 44, 0.6, False) + text(36, 50, "2", 12, INK, 900), "#d6e6f5", 196)

@scene("notify")
def _():
    bell = '<g transform="translate(110 120)"><path d="M-44 30 C-36 20 -36 -10 -30 -24 C-22 -44 22 -44 30 -24 C36 -10 36 20 44 30Z" fill="%s"/><circle cx="0" cy="38" r="10" fill="%s"/><rect x="-4" y="-50" width="8" height="10" rx="3" fill="%s"/></g>' % (YELLOW, ORANGE, YELLOW)
    badge = '<circle cx="160" cy="70" r="20" fill="%s"/>' % RED + text(160, 78, "1", 22, WHITE, 900)
    ring = '<path d="M50 70 q-12 20 0 40 M36 60 q-18 30 0 60 M174 120 q12 20 0 40 M190 112 q18 30 0 60" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % GRAY
    return frame("notify", "#fff9ea", ring + bell + badge)

@scene("retreat")
def _():
    p, h, _ = person(80, 206, 0.9, BLUE, "scared", arms=[("L", 200, 26), ("R", -20, 26)], legs=True)
    lean = '<g transform="rotate(-12 80 206)">' + p + "</g>"
    crowd = "".join(P(x, 206, 0.5, c, "happy", arms=[("L", 230, 22)]) for x, c in ((176, ORANGE), (206, GREEN), (196, PINK)))
    return frame("retreat", "#f2f6ff", motion(130, 120, 3, GRAY, 22, 14) + arrow(70, 50, 20, 50, RED, 6) + lean + crowd + bubble(150, 40, 70, 34, "???", "L", 16), "#d9e1f2", 206)

@scene("strain")
def _():
    p, h, _ = person(120, 214, 1.0, RED, "angry", arms=[("L", 240, 46), ("R", -60, 46)])
    bar = '<path d="M%s %s H%s" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (f(h["L"][0] - 40), f(h["L"][1]), f(h["R"][0] + 40), INK)
    plates = '<rect x="%s" y="%s" width="18" height="56" rx="4" fill="%s"/><rect x="%s" y="%s" width="18" height="56" rx="4" fill="%s"/>' % (f(h["L"][0] - 40), f(h["L"][1] - 28), INK, f(h["R"][0] + 22), f(h["R"][1] - 28), INK)
    shake = '<path d="M30 160 l-10 4 M30 176 l-10 -2 M210 160 l10 4 M210 176 l10 -2" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY + '<path d="M150 96 q-5 10 0 13 q5 -3 0 -13z" fill="#7cc4ff"/>'
    return frame("strain", "#fff2f0", p + bar + plates + shake, "#f3d4d0", 214)

@scene("transplant")
def _():
    a = pot(60, 206, 1.0, "#c9a3a3") + '<ellipse cx="60" cy="172" rx="22" ry="5" fill="#6d4a2f"/>'
    b = pot(184, 206, 1.4) + '<ellipse cx="184" cy="160" rx="32" ry="6" fill="#6d4a2f"/>'
    plant = '<g transform="translate(120 110)">' + sprout(0, 0, 1.3) + '<path d="M-8 0 q8 14 0 22 M2 0 q-2 12 6 20 M8 0 q4 10 -2 18" stroke="#a8734a" stroke-width="2.5" fill="none"/></g>'
    return frame("transplant", "#effaf1", a + b + plant + '<path d="M70 150 C80 90 160 70 180 140" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="6 7"/>' % GRAY + arrow(176, 124, 182, 144, GRAY, 4), "#d4eed9", 206)

@scene("barren")
def _():
    ground = '<rect x="0" y="150" width="240" height="90" fill="#d9b98a"/>' + '<path d="M20 180 l30 10 l20 -14 l30 16 M120 170 l20 20 l30 -8 l40 14 M40 214 l40 -6 l30 14 M150 216 l30 -10" stroke="#b08a5a" stroke-width="3" fill="none"/>'
    dead = '<path d="M150 152 V90 M150 110 l-18 -16 M150 100 l16 -20 M150 124 l14 -8" stroke="#8a6a4a" stroke-width="6" stroke-linecap="round" fill="none"/>'
    return frame("barren", "#fbefdc", sun(54, 54, 22) + ground + dead + '<path d="M90 120 q6 -8 0 -16 M110 110 q6 -8 0 -16" stroke="%s" stroke-width="3" fill="none" opacity=".5"/>' % ORANGE)

@scene("biased")
def _():
    base = '<path d="M120 70 V196 M88 200 h64" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % GRAY
    beam = '<g transform="rotate(-18 120 70)"><path d="M40 70 H200" stroke="%s" stroke-width="6" stroke-linecap="round"/><path d="M40 70 l-20 46 h40z M200 70 l-20 46 h40z" fill="none" stroke="%s" stroke-width="2.5"/></g>' % (INK, GRAY)
    lp = math.radians(-18)
    lx, ly = 120 + (-80) * math.cos(lp), 70 + (-80) * math.sin(lp)
    rx_, ry_ = 120 + 80 * math.cos(lp), 70 + 80 * math.sin(lp)
    pans = '<path d="M%s %s h52 q-4 14 -26 14 q-22 0 -26 -14z M%s %s h52 q-4 14 -26 14 q-22 0 -26 -14z" fill="#cfd6e3"/>' % (f(lx - 26), f(ly + 46), f(rx_ - 26), f(ry_ + 46))
    pud = '<g transform="translate(%s %s)"><path d="M-14 0 l4 -18 h20 l4 18z" fill="#ffd36b"/><path d="M-10 -18 h20 l-2 -6 h-16z" fill="#8a5a2b"/></g>' % (f(lx), f(ly + 46))
    star_ = star(rx_, ry_ + 34, 12, "#cfd6e3")
    return frame("biased", "#f6f4fb", base + beam + '<circle cx="120" cy="66" r="8" fill="%s"/>' % YELLOW + pans + pud + star_, "#e2deee", 200)

@scene("divine")
def _():
    rays = "".join('<path d="M120 40 L%s 240 L%s 240Z" fill="#fff6c8" opacity=".55"/>' % (x, x + 30) for x in (10, 80, 150, 210))
    clouds = cloud(70, 50, 1.3) + cloud(170, 44, 1.2)
    halo = '<ellipse cx="120" cy="150" rx="30" ry="8" fill="none" stroke="%s" stroke-width="5"/>' % YELLOW
    chicken = '<g transform="translate(120 190)"><path d="M-26 0 C-34 -30 -6 -40 8 -30 C24 -44 40 -24 26 -6 C22 4 -20 8 -26 0Z" fill="#c9782c"/><rect x="18" y="-14" width="22" height="8" rx="4" fill="#fff"/></g>'
    return frame("divine", "#e8efff", rays + clouds + halo + chicken + star(40, 120, 8) + star(200, 110, 10), "#d6e0f3", 210)

@scene("exclusive")
def _():
    posts = '<rect x="40" y="120" width="10" height="86" fill="%s"/><rect x="190" y="120" width="10" height="86" fill="%s"/><circle cx="45" cy="118" r="9" fill="%s"/><circle cx="195" cy="118" r="9" fill="%s"/>' % (YELLOW, YELLOW, YELLOW, YELLOW)
    rope = '<path d="M50 130 Q120 176 190 130" stroke="%s" stroke-width="7" fill="none"/>' % RED
    sign_ = sign(70, 36, 100, 40, "VIP ONLY", PURPLE, WHITE, 16, pole=False)
    carpet = '<path d="M90 240 L106 140 H134 L150 240Z" fill="%s" opacity=".7"/>' % RED
    return frame("exclusive", "#f6f2ff", carpet + posts + rope + sign_ + star(30, 60, 8) + star(212, 60, 8), "#e2dbf7", 206)

@scene("mimic")
def _():
    p = P(56, 214, 0.85, BLUE, "tired")
    parrot = '<g transform="translate(176 150)"><ellipse cx="0" cy="0" rx="20" ry="30" fill="%s"/><circle cx="0" cy="-34" r="16" fill="%s"/><path d="M-10 -34 q-14 4 -8 16 q4 -8 10 -8z" fill="%s"/><circle cx="4" cy="-38" r="3" fill="%s"/><path d="M-4 26 l-8 22 M8 26 l8 20" stroke="%s" stroke-width="10" stroke-linecap="round"/></g>' % (GREEN, GREEN, YELLOW, INK, BLUE)
    perch = '<path d="M140 190 H220" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % BROWN
    return frame("mimic", "#effaf3", p + bubble(10, 30, 82, 40, "Haa...", "R", 16) + perch + parrot + bubble(140, 30, 90, 40, "Haa...", "L", 16, "#fff8d6"), "#d4eed9", 214)

@scene("seize")
def _():
    rb = '<g transform="translate(120 150)"><path d="M-34 24 L0 -34 L34 24Z" fill="#fff" stroke="#dde3ee" stroke-width="3" stroke-linejoin="round"/><rect x="-20" y="4" width="40" height="22" fill="%s"/></g>' % INK
    hand = '<g transform="translate(120 90)"><rect x="-30" y="-50" width="60" height="44" rx="18" fill="%s"/>' % SKIN + "".join('<rect x="%s" y="-14" width="13" height="34" rx="6.5" fill="%s"/>' % (x, SKIN) for x in (-30, -15, 0, 15)) + '<path d="M-14 -62 h28 v-40 h-28z" fill="%s"/></g>' % BLUE
    return frame("seize", "#fff6ea", plate(120, 184, 1.6) + rb + hand + motion(70, 40, 3, GRAY, -20, 12) + motion(190, 40, 3, GRAY, 20, 12), "#f2dfc4", 200)

@scene("surpass")
def _():
    bars = "".join('<rect x="%s" y="%s" width="30" height="%s" rx="4" fill="%s"/>' % (40 + i * 44, 200 - hgt, hgt, c) for i, (hgt, c) in enumerate(((60, "#cfd6e3"), (90, "#cfd6e3"), (110, "#cfd6e3"), (166, ORANGE))))
    line = '<path d="M24 76 H220" stroke="%s" stroke-width="3" stroke-dasharray="8 6"/>' % RED + text(56, 68, "100", 14, RED, 900)
    return frame("surpass", "#fff7ee", line + bars + arrow(196, 60, 196, 24, GREEN, 5), "#f2e2cf", 200)

# ---------- 181〜240語目 ----------
def dog(x, base, s=1, c=BROWN, sit=False):
    t = 'translate(%s %s) scale(%s)' % (x, base, s)
    if sit:
        body = '<path d="M-20 0 C-26 -30 -10 -46 4 -46 C18 -46 22 -20 20 0Z" fill="%s"/><path d="M-20 0 q-14 -4 -16 -14" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>' % (c, c)
        head = '<circle cx="8" cy="-56" r="16" fill="%s"/><ellipse cx="-4" cy="-56" rx="6" ry="12" fill="#7a4f2f"/><circle cx="12" cy="-60" r="2.5" fill="%s"/><circle cx="22" cy="-54" r="3.5" fill="%s"/>' % (c, INK, INK)
        return '<g transform="%s">%s%s</g>' % (t, body, head)
    return ('<g transform="%s"><ellipse cx="0" cy="-22" rx="28" ry="14" fill="%s"/><path d="M-18 -10 v10 M-6 -10 v10 M8 -10 v10 M18 -10 v10" stroke="%s" stroke-width="6" stroke-linecap="round"/>'
            '<circle cx="26" cy="-36" r="14" fill="%s"/><ellipse cx="18" cy="-36" rx="5" ry="10" fill="#7a4f2f"/><circle cx="30" cy="-40" r="2.4" fill="%s"/><circle cx="39" cy="-34" r="3" fill="%s"/><path d="M-28 -24 q-10 -10 -6 -18" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/></g>') % (t, c, c, c, INK, INK, c)
def duck(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-12" rx="16" ry="11" fill="%s"/><circle cx="12" cy="-28" r="9" fill="%s"/><path d="M20 -28 l9 2 l-9 4z" fill="%s"/><circle cx="14" cy="-30" r="1.8" fill="%s"/><path d="M-4 -2 v4 M4 -2 v4" stroke="%s" stroke-width="3"/></g>' % (x, base, s, YELLOW, YELLOW, ORANGE, INK, ORANGE)
def gear(x, y, r, c=GRAY):
    teeth = "".join('<rect x="-5" y="%s" width="10" height="10" rx="2" fill="%s" transform="rotate(%s)"/>' % (f(-r - 6), c, a) for a in range(0, 360, 45))
    return '<g transform="translate(%s %s)">%s<circle r="%s" fill="%s"/><circle r="%s" fill="#fff"/></g>' % (x, y, teeth, r, c, f(r * 0.38))
def bulb(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><circle cx="0" cy="0" r="18" fill="%s"/><rect x="-8" y="14" width="16" height="12" rx="3" fill="%s"/><path d="M-6 4 l6 -6 l6 6" stroke="#fff" stroke-width="2.5" fill="none"/><path d="M-30 -10 l-8 -4 M30 -10 l8 -4 M0 -26 v-10 M-20 -24 l-6 -8 M20 -24 l6 -8" stroke="%s" stroke-width="3" stroke-linecap="round"/></g>' % (x, y, s, YELLOW, GRAY, "#ffb300")

@scene("blockade")
def _():
    fridge = '<rect x="140" y="40" width="80" height="166" rx="8" fill="#dfe6f0"/><path d="M140 100 h80" stroke="#b9c3d3" stroke-width="3"/><rect x="150" y="62" width="6" height="26" rx="3" fill="#b9c3d3"/><rect x="150" y="112" width="6" height="34" rx="3" fill="#b9c3d3"/>'
    boxes = box(96, 160, 44, 46) + box(104, 116, 36, 44) + box(60, 170, 36, 36, "#c99a62") + '<rect x="70" y="140" width="80" height="12" rx="3" fill="%s" transform="rotate(-6 110 146)"/>' % BROWN
    p = P(40, 206, 0.6, ORANGE, "surprised")
    return frame("blockade", "#eef3fb", fridge + boxes + p + cross(110, 60, 0.9), "#d6deee", 206)

@scene("clutch")
def _():
    tk = '<rect x="88" y="54" width="64" height="40" rx="4" fill="#fff4d6" stroke="#e8c96a" stroke-width="3"/>' + text(120, 80, "No. 7", 12, ORANGE, 900)
    hands = ('<g transform="translate(120 120)"><rect x="-44" y="-28" width="88" height="56" rx="24" fill="%s"/>' % SKIN +
             "".join('<rect x="%s" y="-34" width="14" height="30" rx="7" fill="%s" stroke="%s" stroke-width="2"/>' % (x, SKIN, SKIN2) for x in (-36, -20, -4, 12)) + "</g>")
    arms = '<path d="M60 240 L84 136 M180 240 L156 136" stroke="%s" stroke-width="24" stroke-linecap="round"/>' % BLUE
    return frame("clutch", "#fff8ea", arms + tk + hands + '<path d="M50 110 l-12 -6 M50 126 h-14 M190 110 l12 -6 M190 126 h14" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY + text(120, 40, "!", 22, RED, 900))

@scene("contemporary")
def _():
    wall = '<rect x="0" y="0" width="240" height="200" fill="#fafafa"/>'
    art = '<rect x="50" y="34" width="140" height="110" fill="#fff" stroke="%s" stroke-width="6"/><circle cx="90" cy="80" r="22" fill="%s"/><rect x="112" y="60" width="54" height="30" fill="%s"/><path d="M60 130 C90 100 120 140 180 110" stroke="%s" stroke-width="8" fill="none"/><path d="M130 100 l20 34 l-40 0z" fill="%s"/>' % (INK, RED, BLUE, YELLOW, GREEN)
    p = P(120, 214, 0.55, GRAY, "think")
    tag = '<rect x="196" y="100" width="28" height="18" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(210, 113, "NEW", 8, RED, 900)
    return frame("contemporary", "#fafafa", wall + art + tag + p, "#e5e7ec", 200)

@scene("demote")
def _():
    steps = '<path d="M20 206 V170 H80 V130 H140 V90 H220 V206Z" fill="#dfe6f0"/>'
    crown = '<g transform="translate(180 50)"><path d="M-20 10 l-4 -24 l12 10 l12 -18 l12 18 l12 -10 l-4 24z" fill="%s"/></g>' % YELLOW
    p = P(56, 170, 0.6, BLUE, "sad")
    tamb = '<g transform="translate(92 150)"><circle r="12" fill="none" stroke="%s" stroke-width="5"/><circle cx="0" cy="-12" r="3" fill="%s"/><circle cx="12" cy="0" r="3" fill="%s"/></g>' % (YELLOW, GRAY, GRAY)
    return frame("demote", "#f2f5fb", steps + crown + arrow(176, 80, 80, 96, RED, 6) + p + tamb, "#dfe6f0", 206)

@scene("formulate")
def _():
    board = '<rect x="96" y="28" width="128" height="112" rx="6" fill="#2f6fb0"/>' + "".join('<path d="M106 %s h108" stroke="#5f93c9" stroke-width="1.5"/>' % y for y in range(44, 140, 16))
    plan = '<path d="M110 120 L140 80 L170 100 L206 50" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="6 4"/>' + "".join('<circle cx="%s" cy="%s" r="6" fill="#fff"/>' % (x, y) for x, y in ((110, 120), (140, 80), (170, 100))) + star(206, 50, 9)
    p, h, _ = person(60, 206, 0.9, ORANGE, "think", arms=[("R", -40, 34)])
    return frame("formulate", "#f4f7ff", board + plan + p + bulb(40, 50, 0.8), "#dbe2f1", 206)

@scene("fragrant")
def _():
    fl = flower_(60, 206, 1.1, PINK) + flower_(92, 206, 0.9, "#ff9ac6") + flower_(40, 206, 0.8, PURPLE)
    scent = '<path d="M80 110 C110 90 120 130 150 104 M84 132 C114 116 126 150 156 128" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round" opacity=".6"/>' % PINK
    p = P(186, 214, 0.85, TEAL, "calm")
    return frame("fragrant", "#fff3f8", scent + fl + p + heart(200, 60, 0.8, PINK) + star(150, 60, 6, PINK), "#f8d6e5", 206)

@scene("mingle")
def _():
    ppl = (P(40, 214, 0.6, BLUE, "happy") + P(96, 214, 0.6, ORANGE, "smile", hairstyle="long") +
           P(150, 214, 0.6, GREEN, "happy") + P(204, 214, 0.6, PINK, "smile", hairstyle="long"))
    bubbles = bubble(48, 40, 44, 26, "Hi!", "R", 12) + bubble(150, 34, 52, 26, "Hello", "L", 12) + bubble(96, 80, 40, 24, "♪", "L", 12)
    lights = "".join('<circle cx="%s" cy="18" r="5" fill="%s"/>' % (x, c) for x, c in zip(range(16, 240, 26), (RED, YELLOW, BLUE, GREEN, PINK, ORANGE, PURPLE, RED, YELLOW)))
    return frame("mingle", "#fff8ec", '<path d="M0 14 Q120 34 240 14" stroke="%s" stroke-width="2" fill="none"/>' % GRAY + lights + bubbles + ppl, "#f2e2c9", 214)

@scene("refuge")
def _():
    rain = "".join('<path d="M%s %s l-6 14" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % (x, y) for x in range(14, 240, 22) for y in (40, 90) if not (60 < x < 190 and y > 60))
    shelter = '<path d="M50 96 L120 50 L190 96Z" fill="%s"/><rect x="62" y="96" width="10" height="110" fill="%s"/><rect x="168" y="96" width="10" height="110" fill="%s"/>' % (RED, BROWN, BROWN)
    p = P(120, 206, 0.85, ORANGE, "happy")
    return frame("refuge", "#e4ebf5", cloud(60, 26, 1.0, "#9aa5b8") + cloud(180, 24, 1.1, "#9aa5b8") + rain + shelter + p, "#c9d3e2", 206)

@scene("stubborn")
def _():
    p, h, _ = person(80, 214, 1.0, RED, "angry", arms=[("L", 20, 26), ("R", 160, 26)])
    gps = '<g transform="translate(184 130)"><rect x="-30" y="-42" width="60" height="84" rx="8" fill="%s"/><rect x="-24" y="-34" width="48" height="58" fill="#bfe3ff"/><path d="M-10 10 l10 -26 l10 26 l-10 -6z" fill="%s"/></g>' % (INK, RED)
    return frame("stubborn", "#fff1ee", p + gps + bubble(20, 30, 70, 34, "NO!", "R", 18, WHITE, RED) + bubble(150, 46, 72, 28, "Turn left", "L", 11), "#f3d4d0", 214)

@scene("unfold")
def _():
    folded = '<g transform="translate(46 120)"><rect x="-20" y="-26" width="40" height="52" rx="3" fill="#fff8e6" stroke="#e8d6a8" stroke-width="3"/></g>'
    big = '<g transform="translate(160 120)"><path d="M-56 -60 L-18 -50 L18 -60 L56 -50 V60 L18 50 L-18 60 L-56 50Z" fill="#fff8e6" stroke="#e8d6a8" stroke-width="3"/><path d="M-18 -50 V60 M18 -60 V50" stroke="#e8d6a8" stroke-width="2"/><path d="M-40 30 C-20 0 10 30 40 -30" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="6 5"/></g>' % RED
    return frame("unfold", "#eef6ff", folded + arrow(74, 120, 96, 120, ORANGE, 6) + big + star(206, 40, 8))

@scene("affluent")
def _():
    p = P(80, 214, 0.95, PURPLE, "proud")
    coins = coin(160, 200, 1.0) + coin(160, 190, 1.0) + coin(160, 180, 1.0) + coin(200, 200, 0.9) + coin(200, 190, 0.9) + bill(180, 150, 1.1, -10) + bill(196, 128, 1.0, 12)
    bag = '<g transform="translate(150 106)"><path d="M-22 30 C-34 10 -24 -10 -8 -14 H8 C24 -10 34 10 22 30Z" fill="#d6a56f"/><path d="M-10 -14 l-6 -10 h32 l-6 10" fill="#c99a62"/></g>' + text(150, 140, "$", 18, "#8a5a2b", 900)
    return frame("affluent", "#fffaea", bag + coins + p + star(40, 60, 8) + star(120, 40, 10), "#f3e7b9", 214)

@scene("guardian")
def _():
    door = '<rect x="20" y="40" width="96" height="166" rx="4" fill="%s"/><circle cx="100" cy="126" r="5" fill="%s"/>' % ("#dfe6f0", GRAY) + sign(30, 56, 76, 26, "KITCHEN", "#fff", INK, 11, pole=False)
    shield = '<path d="M196 50 l26 10 v20 c0 20 -14 30 -26 36 c-12 -6 -26 -16 -26 -36 v-20z" fill="%s"/><path d="M186 82 l8 8 l14 -16" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>' % BLUE
    return frame("guardian", "#f3f6fb", door + dog(150, 206, 1.3, "#c98a4b", sit=True) + shield, "#dbe2ee", 206)

@scene("obedient")
def _():
    p, h, _ = person(64, 214, 0.95, GREEN, "happy", arms=[("R", -10, 34)])
    return frame("obedient", "#effaf3", p + dog(170, 206, 1.25, "#c98a4b", sit=True) + bubble(70, 28, 64, 30, "Sit!", "L", 15) + check(206, 60, 0.8) + heart(130, 112, 0.6, RED), "#d4eed9", 206)

@scene("obstruct")
def _():
    door = '<rect x="64" y="34" width="112" height="172" rx="4" fill="#fff"/><path d="M64 34 h112 v172 h-112z" fill="none" stroke="%s" stroke-width="8"/>' % BROWN + sign(84, 50, 72, 24, "CLASS", "#fff", INK, 11, pole=False)
    sleeper = '<g transform="translate(120 196)"><ellipse cx="0" cy="0" rx="70" ry="14" fill="%s"/><circle cx="66" cy="-8" r="16" fill="%s"/><path d="M52 -14 C52 -32 82 -30 80 -12z" fill="%s"/></g>' % (BLUE, SKIN, HAIR) + face(184, 190, 0.6, "sleep")
    p = P(214, 206, 0.45, ORANGE, "surprised")
    return frame("obstruct", "#f2f5fb", door + sleeper + zzz(176, 150) + p + cross(30, 60, 0.8), "#d8dfee", 206)

@scene("sacred")
def _():
    glow = "".join('<circle cx="120" cy="140" r="%s" fill="#fff3b0" opacity=".35"/>' % r for r in (96, 76, 56))
    pillow = '<path d="M64 150 C60 120 180 120 176 150 C180 176 60 176 64 150Z" fill="#fff" stroke="#e8d6a8" stroke-width="3"/><path d="M90 140 q30 12 60 0" stroke="#e8d6a8" stroke-width="2" fill="none"/>'
    rays = "".join('<path d="M%s %s L%s %s" stroke="#ffcf3d" stroke-width="4" stroke-linecap="round"/>' % (f(120 + 80 * math.cos(math.radians(a))), f(140 + 80 * math.sin(math.radians(a))), f(120 + 98 * math.cos(math.radians(a))), f(140 + 98 * math.sin(math.radians(a)))) for a in range(-160, 0, 25))
    return frame("sacred", "#fbf5ff", glow + rays + pillow + zzz(140, 100) + sign(70, 190, 100, 28, "DO NOT DISTURB", "#fff", RED, 10, pole=False))

@scene("testify")
def _():
    stand = '<path d="M40 150 h110 v56 h-110z" fill="%s"/><rect x="34" y="142" width="122" height="12" rx="3" fill="#8a5a3b"/>' % BROWN
    p, h, _ = person(95, 160, 0.9, BLUE, "worried", arms=[("R", -80, 34)])
    mic = '<path d="M140 142 v-30" stroke="%s" stroke-width="4"/><ellipse cx="140" cy="106" rx="6" ry="9" fill="%s"/>' % (GRAY, INK)
    return frame("testify", "#f3f0ea", p + stand + mic + bubble(150, 40, 80, 46, "3 a.m.!", "L", 15), "#ddd6c8", 206)

@scene("token")
def _():
    box_ = '<rect x="64" y="110" width="112" height="90" rx="6" fill="%s"/><rect x="56" y="94" width="128" height="26" rx="5" fill="#ff8db6"/><rect x="112" y="94" width="16" height="106" fill="%s"/>' % (PINK, YELLOW)
    bow = '<path d="M120 94 C96 64 80 86 100 94 Z M120 94 C144 64 160 86 140 94 Z" fill="%s"/>' % YELLOW
    tag = '<g transform="translate(176 70) rotate(14)"><rect x="-26" y="-16" width="52" height="32" rx="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>%s</g>' % text(0, 6, "Thanks!", 11, PINK)
    return frame("token", "#fff2f7", box_ + bow + tag + heart(50, 60, 1.0, RED) + heart(70, 36, 0.6, PINK), "#f8d6e5", 200)

@scene("transparent")
def _():
    glass = '<rect x="50" y="60" width="140" height="130" rx="8" fill="#e6f6ff" fill-opacity=".5" stroke="#9fd3ff" stroke-width="5"/>'
    inside = '<circle cx="96" cy="150" r="22" fill="%s"/><rect x="128" y="120" width="40" height="52" rx="4" fill="%s"/>' % (RED, BLUE) + star(110, 100, 12)
    shine = '<path d="M62 80 l20 -10 M62 100 l36 -18" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
    return frame("transparent", "#f2f8fc", inside + glass + shine + magnifier(196, 54, 0.9), "#d9e8f2", 196)

@scene("affiliate")
def _():
    def link(x, y, c, rot):
        return '<g transform="translate(%s %s) rotate(%s)"><rect x="-34" y="-18" width="68" height="36" rx="18" fill="none" stroke="%s" stroke-width="10"/></g>' % (x, y, rot, c)
    return frame("affiliate", "#f4f7ff", link(70, 120, BLUE, -20) + link(120, 120, ORANGE, 20) + link(170, 120, GREEN, -20) + star(120, 50, 10) + text(120, 200, "+ + +", 16, GRAY))

@scene("cozy")
def _():
    fire = '<rect x="150" y="80" width="76" height="126" rx="4" fill="#c97b5a"/><rect x="160" y="130" width="56" height="70" rx="28" fill="#3b2a24"/>' + flame(188, 196, 0.7)
    chairs = '<path d="M30 206 V130 a20 20 0 0 1 20 -20 h50 a20 20 0 0 1 20 20 V206" fill="%s"/><rect x="24" y="150" width="104" height="40" rx="12" fill="#9b84ff"/>' % PURPLE
    mug = '<rect x="132" y="186" width="16" height="18" rx="3" fill="#fff"/><path d="M134 180 q-3 -6 0 -10 M142 180 q-3 -6 0 -10" stroke="%s" stroke-width="2" fill="none" opacity=".6"/>' % GRAY
    return frame("cozy", "#fff3e6", fire + chairs + '<g transform="translate(76 150)">' + cat(0, 0, 0.8, "#f2a65a", eyes="closed") + "</g>" + mug + '<rect x="40" y="20" width="60" height="50" rx="4" fill="#dbeaff"/><path d="M70 20 v50 M40 45 h60" stroke="#fff" stroke-width="3"/>' + '<circle cx="56" cy="34" r="2" fill="#fff"/><circle cx="84" cy="54" r="2" fill="#fff"/>', "#ead8c2", 206)

@scene("deceive")
def _():
    desk = '<rect x="40" y="160" width="120" height="10" rx="3" fill="%s"/><rect x="50" y="170" width="8" height="36" fill="%s"/><rect x="142" y="170" width="8" height="36" fill="%s"/>' % (BROWN, BROWN, BROWN)
    pump = '<g transform="translate(100 130)"><ellipse cx="0" cy="0" rx="34" ry="28" fill="%s"/><path d="M-12 -26 C-16 0 -16 10 -10 26 M12 -26 C16 0 16 10 10 26" stroke="#e07a1a" stroke-width="3" fill="none"/><path d="M-36 -6 C-40 -40 40 -40 36 -6 C30 -24 -30 -24 -36 -6Z" fill="%s"/><circle cx="-11" cy="-2" r="3.5" fill="%s"/><circle cx="11" cy="-2" r="3.5" fill="%s"/><path d="M-8 12 q8 6 16 0" stroke="%s" stroke-width="3" fill="none"/></g>' % (ORANGE, HAIR, INK, INK, INK)
    p = P(200, 214, 0.6, BLUE, "smirk")
    return frame("deceive", "#f6f2ec", pump + desk + p + bubble(150, 40, 60, 30, "Shh", "R", 13) + text(40, 60, "?", 24, GRAY, 900), "#e2dbcf", 206)

@scene("inventive")
def _():
    return frame("inventive", "#fffbea", gear(70, 150, 26) + gear(116, 178, 18, ORANGE) + gear(170, 150, 24, BLUE) + bulb(120, 76, 1.5) + star(40, 50, 8) + star(200, 50, 8), "#f3e7b9", 210)

@scene("procession")
def _():
    p = P(206, 206, 0.6, ORANGE, "happy", legs=True)
    ducks = "".join(duck(x, 206, 0.9 - i * 0.08) for i, x in enumerate((160, 124, 92, 64, 40, 20)))
    return frame("procession", "#eef8ff", p + ducks + '<path d="M10 180 H160" stroke="%s" stroke-width="2" stroke-dasharray="4 6"/>' % GRAY + text(80, 60, "→ → →", 18, GRAY), "#cfe6c8", 206)

@scene("trespass")
def _():
    fence = "".join('<path d="M%s 206 V120 l8 -10 l8 10 V206" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % x for x in range(0, 240, 22)) + '<rect x="0" y="136" width="240" height="10" fill="#e8e8e8"/><rect x="0" y="176" width="240" height="10" fill="#e8e8e8"/>'
    sg = sign(20, 40, 92, 36, "KEEP OUT", RED, WHITE, 14)
    p = '<g transform="rotate(-10 160 110)">' + P(160, 130, 0.65, BLUE, "surprised", arms=[("L", 120, 24), ("R", 60, 24)], legs=True) + "</g>"
    hat = '<g transform="translate(206 40) rotate(-20)"><ellipse cx="0" cy="6" rx="16" ry="5" fill="%s"/><rect x="-9" y="-8" width="18" height="14" rx="5" fill="%s"/></g>' % (YELLOW, YELLOW)
    return frame("trespass", "#eaf6e8", sg + fence + p + hat, "#bfe3b5", 206)

@scene("conspire")
def _():
    a, h, _ = person(80, 214, 0.9, "#3b3f55", "smirk", arms=[("R", -40, 26)])
    b = P(150, 214, 0.9, "#4a4f68", "smirk", hairstyle="long")
    clk = '<g transform="translate(196 50)">' + clock(0, 0, 18, (0.2, -0.6), (0.6, 0.2)) + "</g>" + arrow(170, 30, 182, 26, RED, 3)
    return frame("conspire", "#2f3350", '<circle cx="115" cy="140" r="80" fill="#fff6a8" opacity=".12"/>' + a + b + clk + bubble(70, 26, 70, 30, "Psst…", "R", 13), "#3b416b", 214)

@scene("deduct")
def _():
    paper = '<rect x="40" y="30" width="130" height="176" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M56 %s h80" stroke="#dde3ee" stroke-width="5" stroke-linecap="round"/>' % y for y in (110, 130, 150, 170))
    score = text(105, 82, "100", 34, GRAY, 900) + '<path d="M70 72 L140 72" stroke="%s" stroke-width="4"/>' % RED + text(196, 70, "−1", 30, RED, 900) + text(196, 110, "99", 24, RED, 900)
    return frame("deduct", "#f6f7fb", paper + score + arrow(196, 78, 196, 90, RED, 3))

@scene("entrust")
def _():
    a, h1, _ = person(56, 214, 0.9, BLUE, "smile", arms=[("R", -10, 40)])
    b, h2, _ = person(184, 214, 0.9, ORANGE, "proud", arms=[("L", 190, 40)])
    key = '<g transform="translate(120 128) rotate(-10)"><circle r="12" fill="none" stroke="%s" stroke-width="7"/><path d="M12 0 h30 M32 0 v9 M40 0 v9" stroke="%s" stroke-width="7" stroke-linecap="round"/></g>' % (YELLOW, YELLOW)
    return frame("entrust", "#f3f7ff", a + b + '<g transform="translate(-14 0)">' + key + "</g>" + heart(120, 70, 0.8, RED), "#d9e1f2", 214)

@scene("exert")
def _():
    p, h, _ = person(110, 214, 1.0, ORANGE, "angry", arms=[("L", 40, 30), ("R", 140, 30)])
    jar = '<g transform="translate(110 186)"><rect x="-22" y="-26" width="44" height="50" rx="8" fill="#ffd1e0"/><rect x="-24" y="-34" width="48" height="12" rx="3" fill="%s"/></g>' % RED
    lines = '<path d="M40 120 l-10 -6 M40 140 h-14 M180 120 l10 -6 M180 140 h14" stroke="%s" stroke-width="4" stroke-linecap="round"/><path d="M146 56 q-5 10 0 13 q5 -3 0 -13z" fill="#7cc4ff"/>' % RED
    arcs = '<path d="M76 130 a40 40 0 0 1 20 -30 M144 130 a40 40 0 0 0 -20 -30" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("exert", "#fff4ec", p + jar + lines + arcs, "#f3dcc7", 214)

@scene("mercy")
def _():
    teacher = P(180, 214, 1.0, GRAY, "angry")
    kneel = '<g transform="translate(70 214)"><ellipse cx="0" cy="-12" rx="34" ry="14" fill="%s"/><path d="M-26 -16 C-26 -50 26 -50 26 -16Z" fill="%s"/><circle cx="6" cy="-66" r="18" fill="%s"/><path d="M-12 -68 C-12 -88 24 -88 24 -68 C18 -78 -6 -78 -12 -68z" fill="%s"/></g>' % (BLUE, BLUE, SKIN, HAIR) + face(76, 150, 0.8, "sad")
    hands = '<g transform="translate(104 140)"><rect x="-6" y="-14" width="12" height="26" rx="6" fill="%s"/><rect x="4" y="-14" width="12" height="26" rx="6" fill="%s"/></g><path d="M60 178 L100 150" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % (SKIN, SKIN, BLUE)
    tear = '<path d="M62 150 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>'
    return frame("mercy", "#f3f5fb", teacher + kneel + hands + tear + bubble(20, 40, 92, 34, "Please!", "R", 15), "#d9dfec", 214)

@scene("overhaul")
def _():
    c = car(120, 150, 2.0, BLUE)
    hood = '<path d="M150 112 L196 70" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % "#3c63d6"
    wrench = '<g transform="translate(60 60) rotate(-40)"><rect x="-4" y="-26" width="8" height="40" rx="3" fill="%s"/><path d="M-12 -30 a12 12 0 1 1 24 0 l-6 0 l0 -8 l-12 0 l0 8z" fill="%s"/></g>' % (GRAY, GRAY)
    return frame("overhaul", "#f2f5fb", c + hood + wrench + gear(196, 40, 14, ORANGE), "#d9dfec", 186)

@scene("prolong")
def _():
    clk = '<g transform="translate(120 120) scale(1.9 1)">' + clock(0, 0, 30, (0, -0.6), (0.5, 0.1)) + "</g>"
    return frame("prolong", "#f4f7ff", clk + arrow(54, 120, 14, 120, ORANGE, 6) + arrow(186, 120, 226, 120, ORANGE, 6) + text(120, 200, "+ 30 min", 18, ORANGE, 900))

@scene("sturdy")
def _():
    ch = '<rect x="70" y="140" width="100" height="16" rx="4" fill="%s"/><rect x="74" y="156" width="16" height="50" fill="%s"/><rect x="150" y="156" width="16" height="50" fill="%s"/><rect x="74" y="70" width="16" height="74" fill="%s"/>' % (BROWN, BROWN, BROWN, BROWN)
    weight = '<path d="M96 140 l8 -40 h52 l8 40z" fill="%s"/>' % INK + text(130, 128, "100kg", 13, WHITE, 900)
    return frame("sturdy", "#f6f3ee", ch + weight + check(196, 60, 1.0) + '<path d="M60 206 l-8 -10 M180 206 l8 -10" stroke="%s" stroke-width="3"/>' % GRAY, "#e3ddd2", 206)

@scene("boost")
def _():
    rocket = '<g transform="translate(120 110) rotate(30)"><path d="M0 -60 C24 -36 24 10 18 30 H-18 C-24 10 -24 -36 0 -60Z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><circle cx="0" cy="-18" r="10" fill="%s"/><path d="M-18 10 l-16 24 l16 -4z M18 10 l16 24 l-16 -4z" fill="%s"/>%s</g>' % (BLUE, RED, flame(0, 66, 0.6).replace("translate(0 66) scale(0.6)", "translate(0 30) scale(0.6) rotate(180)"))
    return frame("boost", "#eef2ff", arrow(40, 210, 40, 60, GREEN, 8) + rocket + star(200, 40, 8) + star(186, 190, 6), "#dbe2f6", 220)

@scene("capacity")
def _():
    el = '<rect x="50" y="30" width="140" height="176" rx="6" fill="#dfe6f0"/><rect x="60" y="50" width="120" height="156" fill="#fff"/>'
    ppl = "".join(P(x, 206, 0.42, c, "worried") for x, c in ((80, BLUE), (110, ORANGE), (140, GREEN), (160, PINK)))
    meter = '<rect x="200" y="50" width="20" height="120" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="202" y="56" width="16" height="112" rx="4" fill="%s"/>' % RED + text(210, 190, "MAX", 11, RED, 900)
    return frame("capacity", "#f2f5fb", el + ppl + meter + text(120, 46, "10", 12, GRAY, 900), "#d9dfec", 206)

@scene("delegate")
def _():
    a, h1, _ = person(60, 214, 0.95, PURPLE, "smirk", arms=[("R", 0, 36)])
    b, h2, _ = person(184, 214, 0.75, GREEN, "worried", arms=[("L", 200, 30)])
    papers = "".join('<rect x="%s" y="%s" width="36" height="44" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(%s %s %s)"/>' % (118 + i * 4, 104 - i * 6, -8 + i * 6, 136, 126) for i in range(3))
    return frame("delegate", "#f6f2ff", a + b + papers + arrow(100, 70, 150, 70, GRAY, 5), "#e2dbf7", 214)

@scene("donate")
def _():
    bx = '<rect x="70" y="120" width="100" height="86" rx="6" fill="%s"/><rect x="96" y="120" width="48" height="8" rx="3" fill="%s"/>' % (TEAL, INK) + heart(120, 166, 1.2, WHITE)
    hand = '<g transform="translate(120 66)"><rect x="-20" y="-16" width="40" height="28" rx="12" fill="%s"/><path d="M-20 -6 L-60 -30" stroke="%s" stroke-width="16" stroke-linecap="round"/></g>' % (SKIN, BLUE)
    return frame("donate", "#effaf8", bx + hand + coin(120, 100, 0.6) + arrow(120, 104, 120, 118, GRAY, 3) + heart(190, 60, 0.8, PINK) + heart(46, 90, 0.6, RED), "#cfebe6", 206)

@scene("evolve")
def _():
    egg = '<ellipse cx="34" cy="186" rx="14" ry="18" fill="#fffaf0" stroke="#e8d6a8" stroke-width="2"/>'
    chick = '<g transform="translate(94 196)"><circle cx="0" cy="-12" r="14" fill="%s"/><path d="M10 -14 l8 2 l-8 3z" fill="%s"/><circle cx="4" cy="-16" r="2" fill="%s"/></g>' % (YELLOW, ORANGE, INK)
    return frame("evolve", "#f2f8ff", egg + chick + bird(176, 150, 1.6, "#4fb3ff") + arrow(52, 180, 72, 180, GRAY, 4) + arrow(114, 176, 138, 166, GRAY, 4), "#d6e6f5", 206)

@scene("generate")
def _():
    tower = '<path d="M112 206 L118 100 H122 L128 206Z" fill="#e2e8f0"/>'
    blades = "".join('<path d="M120 96 L%s %s" stroke="#fff" stroke-width="12" stroke-linecap="round"/>' % (f(120 + 70 * math.cos(math.radians(a))), f(96 + 70 * math.sin(math.radians(a)))) for a in (-90, 30, 150))
    hub = '<circle cx="120" cy="96" r="9" fill="%s"/>' % GRAY
    bolt = '<path d="M190 130 l-14 26 h14 l-10 26" stroke="%s" stroke-width="6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' % YELLOW
    wind = '<path d="M14 70 q20 -10 40 0 M10 100 q24 -10 48 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return frame("generate", "#9fd3ff", wind + tower + blades + hub + bolt + '<path d="M196 196 h30 v-20 h-30z" fill="%s"/>' % YELLOW, "#7cc47c", 206)

@scene("interact")
def _():
    a = P(60, 214, 0.9, BLUE, "happy")
    b = P(180, 214, 0.9, ORANGE, "happy", hairstyle="long")
    return frame("interact", "#f3f7ff", a + b + bubble(20, 30, 76, 34, "Hi!", "R", 15) + bubble(144, 60, 76, 34, "Hello!", "L", 14) + arrow(100, 120, 140, 120, GRAY, 4) + arrow(140, 140, 100, 140, GRAY, 4), "#d9e1f2", 214)

@scene("predator")
def _():
    grass = "".join('<path d="M%s 206 l6 -20 l6 20" fill="#7cc47c"/>' % x for x in range(0, 240, 14))
    lion = ('<g transform="translate(80 200)"><ellipse cx="0" cy="-22" rx="40" ry="16" fill="#e0a04a"/><circle cx="38" cy="-36" r="24" fill="#a0612a"/><circle cx="40" cy="-34" r="16" fill="#e0a04a"/>'
            '<path d="M32 -40 l8 3 M44 -40 l8 -3" stroke="%s" stroke-width="3" stroke-linecap="round"/><path d="M-36 -10 v10 M-16 -8 v8 M14 -8 v8 M30 -10 v10" stroke="#e0a04a" stroke-width="8" stroke-linecap="round"/><path d="M-40 -26 q-16 -6 -20 -20" stroke="#e0a04a" stroke-width="5" fill="none"/></g>') % INK
    mouse = '<g transform="translate(196 200)"><ellipse cx="0" cy="-8" rx="14" ry="9" fill="#b8bfcc"/><circle cx="-12" cy="-16" r="6" fill="#b8bfcc"/><circle cx="-14" cy="-10" r="1.8" fill="%s"/><path d="M14 -8 q14 0 16 -12" stroke="#b8bfcc" stroke-width="2.5" fill="none"/></g>' % INK
    return frame("predator", "#fff6e0", lion + mouse + grass + text(196, 150, "!", 24, RED, 900) + '<path d="M130 160 L180 180" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5"/>' % RED, "#e8d9a8", 206)

@scene("threaten")
def _():
    clouds = cloud(80, 50, 1.6, "#5b6478") + cloud(170, 60, 1.4, "#6b7489")
    p = P(120, 214, 0.85, ORANGE, "scared")
    bolt = '<path d="M180 90 l-12 22 h12 l-10 22" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/>' % YELLOW
    return frame("threaten", "#c9d0de", clouds + bolt + p + '<path d="M60 100 l-4 10 M90 104 l-4 10" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>', "#a9b2c4", 214)

@scene("tremble")
def _():
    hands = '<g transform="translate(120 140)"><rect x="-50" y="-20" width="36" height="46" rx="16" fill="%s"/><rect x="14" y="-20" width="36" height="46" rx="16" fill="%s"/></g>' % (SKIN, SKIN)
    shake = '<path d="M54 110 l-10 -4 M54 130 l-12 0 M54 150 l-10 4 M186 110 l10 -4 M186 130 l12 0 M186 150 l10 4" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GRAY
    zig = '<path d="M70 196 l6 -8 l6 8 l6 -8 l6 8 M146 196 l6 -8 l6 8 l6 -8 l6 8" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    arms = '<path d="M80 240 L86 160 M160 240 L154 160" stroke="%s" stroke-width="22" stroke-linecap="round"/>' % BLUE
    return frame("tremble", "#f2f5ff", arms + hands + shake + text(120, 70, "!!", 28, RED, 900))

# ---------- 241〜300語目 ----------
def fish(x, y, s=1, c=ORANGE, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return '<g transform="%s"><ellipse cx="0" cy="0" rx="14" ry="8" fill="%s"/><path d="M-12 0 l-10 -8 v16z" fill="%s"/><circle cx="7" cy="-2" r="1.8" fill="%s"/></g>' % (t, c, c, INK)
def cow(x, base, s=1):
    return ('<g transform="translate(%s %s) scale(%s)"><rect x="-40" y="-56" width="70" height="36" rx="14" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="-20" cy="-44" r="8" fill="%s"/><circle cx="10" cy="-34" r="7" fill="%s"/>'
            '<path d="M-32 -22 v22 M-14 -22 v22 M10 -22 v22 M24 -22 v22" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M-32 -22 v22 M-14 -22 v22 M10 -22 v22 M24 -22 v22" stroke="#c7cbe0" stroke-width="1"/>'
            '<g transform="translate(38 -20) rotate(30)"><ellipse cx="0" cy="0" rx="12" ry="16" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="0" cy="10" rx="9" ry="6" fill="#ffc2d1"/><circle cx="-4" cy="-4" r="2" fill="%s"/><circle cx="5" cy="-4" r="2" fill="%s"/><path d="M-10 -14 l-6 -6 M10 -14 l6 -6" stroke="%s" stroke-width="3"/></g></g>') % (x, base, s, INK, INK, INK, INK, GRAY)

@scene("accommodate")
def _():
    lb = '<rect x="30" y="80" width="180" height="120" rx="14" fill="%s"/><rect x="40" y="90" width="160" height="100" rx="8" fill="#fff"/>' % BLUE
    lid = '<g transform="rotate(-14 40 80)"><rect x="30" y="50" width="180" height="26" rx="10" fill="#3c63d6"/></g>'
    pz = '<circle cx="120" cy="140" r="46" fill="#e8b85a"/><circle cx="120" cy="140" r="38" fill="#ffcf6b"/>' + "".join('<circle cx="%s" cy="%s" r="6" fill="%s"/>' % (x, y, RED) for x, y in ((104, 126), (136, 128), (110, 156), (138, 154), (122, 112)))
    return frame("accommodate", "#eef3ff", lb + pz + lid + check(200, 40, 0.8), "#d6def3", 200)

@scene("alternate")
def _():
    tiles = "".join('<rect x="%s" y="96" width="34" height="48" rx="6" fill="%s"/>' % (20 + i * 40, BLUE if i % 2 == 0 else ORANGE) for i in range(5))
    arcs = "".join('<path d="M%s 90 q20 -26 40 0" stroke="%s" stroke-width="3" fill="none"/>' % (37 + i * 40, GRAY) for i in range(4))
    return frame("alternate", "#f6f7fb", tiles + arcs + text(37, 178, "A", 18, BLUE, 900) + text(77, 178, "B", 18, ORANGE, 900) + text(117, 178, "A", 18, BLUE, 900) + text(157, 178, "B", 18, ORANGE, 900) + text(197, 178, "A", 18, BLUE, 900))

@scene("classify")
def _():
    bins = '<rect x="20" y="140" width="90" height="66" rx="6" fill="%s"/><rect x="130" y="140" width="90" height="66" rx="6" fill="%s"/>' % (BLUE, ORANGE)
    lab = text(65, 180, "●", 22, WHITE) + text(175, 180, "■", 22, WHITE)
    items = '<circle cx="60" cy="120" r="12" fill="%s"/><circle cx="80" cy="96" r="10" fill="%s"/><rect x="164" y="104" width="22" height="22" fill="%s"/><rect x="186" y="80" width="18" height="18" fill="%s"/>' % (BLUE, BLUE, ORANGE, ORANGE)
    mid = '<circle cx="120" cy="40" r="10" fill="%s"/><rect x="134" y="30" width="20" height="20" fill="%s"/>' % (BLUE, ORANGE) + arrow(112, 56, 80, 80, GRAY, 4) + arrow(146, 56, 180, 72, GRAY, 4)
    return frame("classify", "#f6f7fb", bins + lab + items + mid, "#e3e6ee", 206)

@scene("erupt")
def _():
    v = '<path d="M20 206 L92 92 H148 L220 206Z" fill="#8a6a5a"/><path d="M92 92 H148 L136 112 L120 100 L104 114Z" fill="%s"/>' % RED
    lava = flame(120, 92, 1.1) + flame(96, 80, 0.7) + flame(146, 78, 0.6)
    smoke = '<g fill="#9aa3b5" opacity=".8"><circle cx="100" cy="30" r="16"/><circle cx="124" cy="22" r="20"/><circle cx="150" cy="34" r="14"/></g>'
    rocks = '<circle cx="60" cy="60" r="6" fill="%s"/><circle cx="186" cy="56" r="7" fill="%s"/><circle cx="200" cy="96" r="5" fill="%s"/>' % (ORANGE, ORANGE, RED)
    return frame("erupt", "#ffe9d6", smoke + rocks + lava + v, "#c9a68a", 206)

@scene("fascination")
def _():
    wm = '<rect x="120" y="70" width="96" height="136" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><circle cx="168" cy="140" r="34" fill="#bfe3ff" stroke="#9aa3b5" stroke-width="6"/><path d="M148 140 a20 20 0 0 1 40 0" stroke="#fff" stroke-width="4" fill="none"/><rect x="132" y="80" width="40" height="10" rx="3" fill="#dde3ee"/>'
    swirl = '<path d="M196 100 a40 40 0 0 1 12 30" stroke="%s" stroke-width="3" fill="none"/>' % BLUE + arrow(204, 124, 208, 134, BLUE, 3)
    p, h, (hx, hy, hr) = person(60, 214, 0.9, ORANGE, "smile")
    eyes = star(hx - 7, hy - 2, 6, YELLOW) + star(hx + 7, hy - 2, 6, YELLOW)
    return frame("fascination", "#f4f6fb", wm + swirl + p + eyes + '<circle cx="%s" cy="%s" r="5" fill="%s"/><circle cx="%s" cy="%s" r="5" fill="%s"/>' % (f(hx - 7), f(hy - 2), SKIN, f(hx + 7), f(hy - 2), SKIN) + star(hx - 7, hy - 2, 6, YELLOW) + star(hx + 7, hy - 2, 6, YELLOW) + star(96, 70, 7) + star(110, 100, 5, PINK), "#dde3ee", 206)

@scene("fundamental")
def _():
    h = house(120, 150, 1.0, "#fff", RED)
    found = "".join('<rect x="%s" y="%s" width="38" height="20" rx="3" fill="%s"/>' % (64 + (i % 3) * 40 - (20 if (i // 3) % 2 else 0) + (20 if (i // 3) % 2 else 0), 152 + (i // 3) * 22, "#9aa3b5" if i % 2 else "#b8bfcc") for i in range(6))
    return frame("fundamental", "#eef4ff", '<rect x="0" y="150" width="240" height="90" fill="#c9a68a"/>' + found + h + arrow(40, 130, 60, 170, ORANGE, 4) + '<circle cx="40" cy="120" r="1" fill="none"/>')

@scene("graze")
def _():
    grass = "".join('<path d="M%s 206 l5 -16 l5 16" fill="#43b866"/>' % x for x in range(0, 240, 12))
    return frame("graze", "#e8f6ff", sun(200, 46, 18) + cloud(70, 50, 0.8) + cow(110, 206, 1.3) + grass + '<path d="M160 196 l4 -12 l4 12" fill="#2f9e57"/>', "#9fd98f", 206)

@scene("mainstream")
def _():
    river = '<path d="M0 90 C80 70 160 110 240 90 V170 C160 190 80 150 0 170Z" fill="#7fc4f0"/>'
    fl = "".join(fish(x, y, 0.9, ORANGE) for x, y in ((40, 120), (80, 136), (110, 112), (150, 130), (190, 120), (60, 150), (170, 150)))
    odd = fish(120, 200, 0.9, PURPLE, flip=True)
    return frame("mainstream", "#eaf6ff", river + fl + arrow(180, 60, 226, 60, BLUE, 5) + odd + text(70, 214, "?", 16, PURPLE, 900), "#dff0e0", 190)

@scene("venue")
def _():
    hall = '<path d="M30 200 V100 L120 50 L210 100 V200Z" fill="#fff"/><path d="M20 104 L120 44 L220 104" stroke="%s" stroke-width="10" fill="none" stroke-linejoin="round"/>' % PURPLE + "".join('<rect x="%s" y="110" width="12" height="90" fill="#e2dbf7"/>' % x for x in (52, 82, 146, 176)) + '<rect x="104" y="140" width="32" height="60" rx="4" fill="%s"/>' % PURPLE
    pin = '<g transform="translate(120 34)"><path d="M0 22 C0 22 -18 4 -18 -6 A18 18 0 0 1 18 -6 C18 4 0 22 0 22Z" fill="%s"/><circle cx="0" cy="-6" r="7" fill="#fff"/></g>' % RED
    return frame("venue", "#f5f1ff", hall + pin + '<g fill="%s"><circle cx="40" cy="60" r="4"/><rect x="43" y="38" width="3" height="22"/><circle cx="200" cy="58" r="4"/><rect x="203" y="36" width="3" height="22"/></g>' % PURPLE, "#e2dbf7", 200)

@scene("withstand")
def _():
    wind = "".join('<path d="M%s %s q30 -10 60 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>' % (x, y) for x, y in ((10, 40), (30, 70), (140, 50), (150, 150)))
    rain = "".join('<path d="M%s %s l-14 10" stroke="#9fd3ff" stroke-width="3" stroke-linecap="round"/>' % (x, y) for x in range(20, 240, 30) for y in (100, 180) if not 80 < x < 170)
    p, h, _ = person(120, 214, 0.9, YELLOW, "angry", arms=[("L", -60, 34)])
    umb = '<path d="M%s %s V%s" stroke="%s" stroke-width="4"/><path d="M%s %s a54 40 0 0 1 108 0 q-9 -8 -18 0 q-9 -8 -18 0 q-9 -8 -18 0 q-9 -8 -18 0 q-9 -8 -18 0 q-9 -8 -18 0z" fill="%s" transform="rotate(-20 %s %s)"/>' % (f(h["L"][0]), f(h["L"][1]), f(h["L"][1] - 70), INK, f(h["L"][0] - 54), f(h["L"][1] - 70), RED, f(h["L"][0]), f(h["L"][1] - 70))
    return frame("withstand", "#7c8aa8", wind + rain + p + umb + '<path d="M196 90 l-12 20 h12 l-8 18" stroke="%s" stroke-width="4" fill="none"/>' % YELLOW, "#5d6a86", 214)

@scene("dock")
def _():
    sea = '<rect x="0" y="150" width="240" height="90" fill="#6fb8e8"/><path d="M10 190 q10 -6 20 0 t20 0 M150 210 q10 -6 20 0 t20 0" stroke="#fff" stroke-width="3" fill="none"/>'
    pier = '<rect x="0" y="136" width="130" height="14" fill="%s"/>' % BROWN + "".join('<rect x="%s" y="150" width="10" height="70" fill="#7a4f2f"/>' % x for x in (14, 60, 106))
    boat = '<g transform="translate(180 160)"><path d="M-44 -10 H44 L32 14 H-32Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-14" y="-34" width="34" height="24" rx="3" fill="%s"/><rect x="-8" y="-28" width="10" height="10" fill="#bfe3ff"/></g>' % RED
    p = P(60, 136, 0.6, ORANGE, "worried")
    return frame("dock", "#e6f4ff", sea + pier + boat + p + sun(40, 40, 14))

@scene("leak")
def _():
    pipe = '<path d="M0 80 H130 V120" stroke="%s" stroke-width="22" fill="none"/><rect x="118" y="114" width="24" height="10" fill="%s"/>' % (GRAY, "#7c8799")
    crack = '<path d="M80 72 l6 6 l-6 6 l6 6" stroke="%s" stroke-width="3" fill="none"/>' % INK
    drops = "".join('<path d="M%s %s q-6 10 0 13 q6 -3 0 -13z" fill="#4fa3ff"/>' % (x, y) for x, y in ((86, 100), (92, 130), (84, 160), (130, 140), (130, 170)))
    puddle = '<ellipse cx="110" cy="200" rx="60" ry="10" fill="#9fd3ff"/>'
    return frame("leak", "#f3f6fb", pipe + crack + drops + puddle + text(190, 60, "!", 26, RED, 900), "#dde3ee", 200)

@scene("outweigh")
def _():
    base = '<path d="M120 70 V196 M88 200 h64" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % GRAY
    lp = math.radians(18)
    lx, ly = 120 - 80 * math.cos(lp), 70 - 80 * math.sin(lp)
    rx_, ry_ = 120 + 80 * math.cos(lp), 70 + 80 * math.sin(lp)
    beam = '<path d="M%s %s L%s %s" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (f(lx), f(ly), f(rx_), f(ry_), INK)
    strings = '<path d="M%s %s l-20 46 M%s %s l20 46 M%s %s l-20 46 M%s %s l20 46" stroke="%s" stroke-width="2.5"/>' % (f(lx), f(ly), f(lx), f(ly), f(rx_), f(ry_), f(rx_), f(ry_), GRAY)
    pans = '<path d="M%s %s h52 q-4 14 -26 14 q-22 0 -26 -14z M%s %s h52 q-4 14 -26 14 q-22 0 -26 -14z" fill="#cfd6e3"/>' % (f(lx - 26), f(ly + 46), f(rx_ - 26), f(ry_ + 46))
    tooth = '<g transform="translate(%s %s)"><path d="M-10 0 C-14 -20 14 -20 10 0 L6 12 L2 4 L-2 4 L-6 12Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/></g>' % (f(lx), f(ly + 34))
    pud = '<g transform="translate(%s %s) scale(1.4)"><path d="M-14 0 l4 -18 h20 l4 18z" fill="#ffd36b"/><path d="M-10 -18 h20 l-2 -6 h-16z" fill="#8a5a2b"/></g>' % (f(rx_), f(ry_ + 46))
    return frame("outweigh", "#fff8ee", base + beam + strings + pans + tooth + pud + '<circle cx="120" cy="66" r="8" fill="%s"/>' % YELLOW + heart(200, 40, 0.8, RED), "#f2e2cf", 200)

@scene("recruitment")
def _():
    poster = '<rect x="40" y="24" width="160" height="150" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 60, "JOIN US!", 24, RED, 900) + '<path d="M60 76 h120" stroke="%s" stroke-width="3"/>' % YELLOW
    ppl = P(86, 160, 0.5, BLUE, "happy", arms=[("R", -60, 26)]) + P(154, 160, 0.5, ORANGE, "happy", arms=[("L", 240, 26)])
    return frame("recruitment", "#fff4ec", poster + ppl + text(120, 128, "+", 28, GREEN, 900) + P(40, 214, 0.45, GREEN, "smile") + P(200, 214, 0.45, PURPLE, "smile"), "#f3dcc7", 206)

@scene("wholesale")
def _():
    stack = "".join(box(28 + c * 46, 160 - r * 40, 42, 38) for r in range(4) for c in range(4) if not (r == 3 and c == 3))
    return frame("wholesale", "#f6f2ea", stack + sign(176, 34, 56, 30, "×1000", "#fff", RED, 13, pole=False), "#e2dbcf", 200)

@scene("artifact")
def _():
    ground = '<rect x="0" y="120" width="240" height="120" fill="#c9a68a"/><path d="M0 120 H240" stroke="#a8826a" stroke-width="4"/>'
    vase = '<g transform="translate(120 170)"><path d="M-14 -30 h28 l-4 10 c18 10 22 34 6 46 h-28 c-16 -12 -12 -36 6 -46z" fill="#d9773a"/><path d="M-20 0 h40 M-18 12 h36" stroke="#f3c09a" stroke-width="3"/></g>'
    hole = '<ellipse cx="120" cy="178" rx="56" ry="36" fill="#a8826a" opacity=".6"/>'
    brush = '<g transform="translate(184 130) rotate(40)"><rect x="-4" y="-30" width="8" height="34" fill="%s"/><rect x="-7" y="4" width="14" height="14" rx="3" fill="%s"/></g>' % (BROWN, YELLOW)
    return frame("artifact", "#eaf2ff", ground + hole + vase + brush + star(90, 140, 6, YELLOW) + star(160, 150, 5, YELLOW) + cloud(60, 50, 0.7))

@scene("devoted")
def _():
    p, h, _ = person(70, 214, 0.9, PINK, "happy", arms=[("R", -10, 30)])
    knit = '<g transform="translate(%s %s)"><path d="M-6 -20 L18 10 M6 -24 L26 4" stroke="%s" stroke-width="3"/><circle cx="10" cy="10" r="8" fill="%s"/></g>' % (f(h["R"][0]), f(h["R"][1]), GRAY, RED)
    c = cat(170, 206, 1.2, "#f2a65a")
    sweater = '<path d="M150 182 h46 v16 h-46z" fill="%s"/><path d="M150 186 h46 M150 192 h46" stroke="#fff" stroke-width="2"/>' % RED
    return frame("devoted", "#fff2f7", p + knit + c + sweater + heart(150, 60, 1.0, RED) + heart(196, 80, 0.6, PINK), "#f8d6e5", 206)

@scene("diploma")
def _():
    roll = '<g transform="rotate(-20 120 130)"><rect x="40" y="110" width="160" height="40" rx="20" fill="#fffaf0" stroke="#e8d6a8" stroke-width="3"/><ellipse cx="200" cy="130" rx="10" ry="20" fill="#f3e7c8" stroke="#e8d6a8" stroke-width="3"/><rect x="112" y="108" width="18" height="44" fill="%s"/></g>' % RED
    cap = '<g transform="translate(120 52)"><path d="M-46 0 L0 -20 L46 0 L0 20Z" fill="%s"/><path d="M-26 8 v16 c0 8 52 8 52 0 v-16" fill="%s"/><path d="M40 2 v24" stroke="%s" stroke-width="3"/><circle cx="40" cy="28" r="4" fill="%s"/></g>' % (INK, INK, YELLOW, YELLOW)
    return frame("diploma", "#f3f5fb", cap + roll + star(40, 190, 8) + star(200, 190, 9))

@scene("heap")
def _():
    socks = ""
    import random
    rnd = random.Random(3)
    cols = (BLUE, RED, GREEN, ORANGE, PURPLE, PINK, YELLOW, GRAY)
    for i in range(26):
        row = 0 if i < 10 else 1 if i < 18 else 2 if i < 24 else 3
        n = (10, 8, 6, 2)[row]; k = (i - (0, 10, 18, 24)[row])
        x = 120 + (k - (n - 1) / 2) * (150 / max(n, 1)) * 1.0 + rnd.uniform(-6, 6); y = 190 - row * 28 + rnd.uniform(-4, 4)
        socks += '<g transform="translate(%s %s) rotate(%s)"><path d="M-6 -16 h12 v16 h8 a6 6 0 0 1 0 12 h-20z" fill="%s"/></g>' % (f(x), f(y), rnd.randint(-80, 80), cols[i % len(cols)])
    stink = '<path d="M100 70 q-8 -12 0 -24 M130 66 q-8 -12 0 -24" stroke="#8fa37a" stroke-width="3" fill="none" opacity=".7"/>'
    return frame("heap", "#f4f1ea", stink + socks, "#e2ddd0", 206)

@scene("objective")
def _():
    mt = '<path d="M0 206 L120 60 L240 206Z" fill="#8aa0c8"/>'
    path = '<path d="M40 200 C80 180 60 150 100 140 C140 130 110 100 120 70" stroke="#fff" stroke-width="4" fill="none" stroke-dasharray="7 6"/>'
    flag = '<rect x="118" y="20" width="4" height="44" fill="%s"/><path d="M122 20 h34 l-8 10 l8 10 h-34z" fill="%s"/>' % (INK, RED) + star(170, 40, 8)
    p = P(40, 210, 0.45, ORANGE, "happy", legs=True)
    return frame("objective", "#eaf2ff", mt + path + flag + p, "#b7c9a6", 206)

@scene("sneak")
def _():
    p, h, _ = person(110, 206, 0.95, "#3b3f55", "worried", arms=[("L", 200, 26), ("R", -30, 26)], legs=True)
    tip = '<g transform="rotate(3 110 206)">' + p + "</g>"
    steps = '<path d="M30 216 q6 -4 12 0 M60 216 q6 -4 12 0" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("sneak", "#eceef6", '<rect x="170" y="60" width="60" height="146" rx="4" fill="%s"/>' % BROWN + tip + steps + text(54, 70, "…", 22, GRAY, 900), "#d6dae6", 206)

@scene("applaud")
def _():
    hands = ('<g transform="translate(120 120)"><g transform="rotate(-20)"><rect x="-40" y="-28" width="34" height="56" rx="16" fill="%s"/></g><g transform="rotate(20)"><rect x="6" y="-28" width="34" height="56" rx="16" fill="%s"/></g></g>' % (SKIN, SKIN))
    burst = "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (f(120 + 64 * math.cos(math.radians(a))), f(90 + 64 * math.sin(math.radians(a))), f(120 + 82 * math.cos(math.radians(a))), f(90 + 82 * math.sin(math.radians(a))), YELLOW) for a in (-150, -120, -90, -60, -30))
    arms = '<path d="M70 240 L90 160 M170 240 L150 160" stroke="%s" stroke-width="22" stroke-linecap="round"/>' % BLUE
    return frame("applaud", "#fff8ea", arms + hands + burst + text(40, 200, "♪", 22, PINK) + star(206, 170, 8))

@scene("defendant")
def _():
    bench = '<rect x="120" y="70" width="110" height="136" fill="%s"/><rect x="114" y="64" width="122" height="14" rx="3" fill="#7a4f2f"/>' % BROWN
    judge = P(176, 72, 0.6, INK, "angry")
    gavel = '<g transform="translate(140 50) rotate(-30)"><rect x="-14" y="-8" width="28" height="16" rx="3" fill="#7a4f2f"/><rect x="-3" y="8" width="6" height="26" fill="#7a4f2f"/></g>'
    hw = '<rect x="60" y="180" width="30" height="22" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(-15 75 191)"/>'
    return frame("defendant", "#f3f0ea", bench + judge + gavel + dog(54, 206, 1.0, "#c98a4b", sit=True) + hw + text(36, 70, "?", 22, GRAY, 900), "#ddd6c8", 206)

@scene("deficit")
def _():
    axis = '<path d="M30 110 H220" stroke="%s" stroke-width="3"/><path d="M30 30 V200" stroke="%s" stroke-width="3"/>' % (INK, INK)
    bars = '<rect x="50" y="70" width="30" height="40" rx="3" fill="%s"/><rect x="100" y="110" width="30" height="40" rx="3" fill="%s"/><rect x="150" y="110" width="30" height="80" rx="3" fill="%s"/>' % (GREEN, RED, RED)
    return frame("deficit", "#fff4f4", axis + bars + text(194, 180, "−", 34, RED, 900) + text(40, 60, "+", 20, GREEN, 900))

@scene("stain")
def _():
    shirt = '<path d="M60 40 L96 30 Q120 46 144 30 L180 40 L216 80 L190 104 L176 92 V214 H64 V92 L50 104 L24 80Z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>'
    tie = '<path d="M112 40 h16 l-4 12 l12 100 l-16 18 l-16 -18 l12 -100z" fill="%s"/>' % BLUE
    blot = '<path d="M112 116 C100 110 104 96 116 100 C122 90 136 96 132 106 C144 110 140 124 128 122 C124 132 110 130 112 116Z" fill="#c98a2c"/><circle cx="104" cy="132" r="3.5" fill="#c98a2c"/><circle cx="140" cy="96" r="2.5" fill="#c98a2c"/>'
    return frame("stain", "#f2f5fb", shirt + tie + blot + magnifier(190, 160, 0.9))

@scene("trigger")
def _():
    dom = "".join('<rect x="%s" y="130" width="12" height="60" rx="2" fill="%s" transform="rotate(%s %s 190)"/>' % (40 + i * 30, INK if i else RED, (-60 + i * 12) if i < 4 else 0, 46 + i * 30) for i in range(6))
    finger = '<g transform="translate(26 116)"><rect x="-30" y="-8" width="34" height="16" rx="8" fill="%s"/></g>' % SKIN
    return frame("trigger", "#f4f6fb", '<g transform="translate(16 0)">' + dom + finger + "</g>" + motion(52, 100, 2, GRAY, -14, 10) + arrow(80, 90, 200, 90, ORANGE, 5), "#dde3ee", 190)

@scene("consecutive")
def _():
    days = "".join('<g transform="translate(%s 120)"><rect x="-20" y="-30" width="40" height="56" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-20" y="-30" width="40" height="14" rx="6" fill="%s"/>%s</g>' % (32 + i * 44, RED, text(0, 10, str(i + 1), 18, INK, 900)) for i in range(5))
    marks = "".join(cross(32 + i * 44, 170, 0.6) for i in range(5))
    rain = "".join('<path d="M%s 40 l-4 10" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % x for x in range(30, 220, 24))
    return frame("consecutive", "#f3f6fb", rain + days + marks + '<path d="M30 200 H210" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % ORANGE + arrow(190, 200, 214, 200, ORANGE, 4))

@scene("dejected")
def _():
    p, h, _ = person(120, 214, 1.0, GRAY, "sad", arms=[("L", 100, 30), ("R", 80, 30)])
    slump = '<g transform="translate(0 8)">' + p + "</g>"
    rain = "".join('<path d="M%s %s l-4 10" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % (x, y) for x in (84, 104, 124, 144, 164) for y in (70, 96))
    return frame("dejected", "#eceff5", cloud(124, 40, 1.4, "#9aa3b5") + rain + slump, "#d5d9e3", 214)

@scene("distort")
def _():
    mirror = '<rect x="60" y="20" width="120" height="186" rx="56" fill="#dff3ff" stroke="%s" stroke-width="8"/>' % PURPLE
    wavy = '<g transform="translate(120 110) scale(1.5 0.7)"><circle r="30" fill="%s"/><path d="M-30 -4 C-30 -40 30 -40 30 -4 C20 -16 -20 -16 -30 -4z" fill="%s"/>%s</g>' % (SKIN, HAIR, face(0, 2, 1.2, "surprised"))
    body = '<path d="M90 206 C80 160 160 160 150 206Z" fill="%s"/>' % BLUE
    return frame("distort", "#f5f1ff", mirror + body + wavy + '<path d="M70 60 q8 -10 16 -6" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>' + dog(214, 214, 0.5, "#c98a4b", sit=True), "#e2dbf7", 206)

@scene("elevate")
def _():
    plat = '<rect x="70" y="120" width="100" height="12" rx="3" fill="%s"/><path d="M90 132 L150 200 M150 132 L90 200" stroke="%s" stroke-width="6"/>' % (GRAY, "#7c8799")
    bowl = '<path d="M90 100 h60 a30 22 0 0 1 -60 0z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M96 100 q6 -10 12 0 q6 -10 12 0 q6 -10 12 0 q6 -10 12 0" stroke="#f3c98a" stroke-width="3" fill="none"/><path d="M124 92 c6 -14 20 -12 22 -4 c-8 0 -14 2 -22 4z" fill="%s"/>' % GREEN
    return frame("elevate", "#f4f6fb", plat + bowl + '<path d="M120 116 V120" stroke="%s"/>' % GRAY + arrow(200, 180, 200, 60, GREEN, 6) + star(40, 60, 8) + star(56, 90, 6, PINK), "#dde3ee", 200)

@scene("fragment")
def _():
    pieces = ('<path d="M60 150 L100 130 L110 160 L70 172Z" fill="#fff" stroke="#9fd3ff" stroke-width="4"/><path d="M120 120 L160 116 L150 150 L116 146Z" fill="#fff" stroke="#9fd3ff" stroke-width="4"/>'
              '<path d="M150 170 L190 160 L196 186 L160 190Z" fill="#fff" stroke="#9fd3ff" stroke-width="4"/><path d="M84 186 L110 180 L104 200Z" fill="#fff" stroke="#9fd3ff" stroke-width="4"/><path d="M180 130 l12 -4 l-2 12z" fill="#fff" stroke="#9fd3ff" stroke-width="3"/>')
    lines = '<path d="M120 60 v30 M90 70 l10 20 M150 70 l-10 20" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GRAY
    return frame("fragment", "#f4f6fb", lines + pieces, "#dde3ee", 200)

@scene("invoice")
def _():
    paper = '<rect x="50" y="24" width="140" height="190" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 56, "INVOICE", 18, INK, 900)
    rows = "".join('<path d="M66 %s h70" stroke="#dde3ee" stroke-width="5" stroke-linecap="round"/><path d="M150 %s h24" stroke="#dde3ee" stroke-width="5" stroke-linecap="round"/>' % (y, y) for y in (84, 104, 124))
    total = '<path d="M66 148 h108" stroke="%s" stroke-width="2"/>' % INK + text(90, 176, "TOTAL", 12, GRAY, 900) + text(150, 178, "$50", 18, RED, 900)
    return frame("invoice", "#f6f7fb", paper + rows + total + '<g transform="translate(206 200)">' + cat(0, 0, 0.6, "#f2a65a") + "</g>")

@scene("irrigate")
def _():
    field = "".join('<rect x="0" y="%s" width="240" height="18" fill="%s"/>' % (130 + i * 28, "#a8826a") for i in range(4))
    canal = '<path d="M0 120 H240" stroke="#6fb8e8" stroke-width="12"/>' + "".join('<path d="M%s 120 V220" stroke="#6fb8e8" stroke-width="6"/>' % x for x in (60, 120, 180))
    crops = "".join(sprout(x, y, 0.5) for x in (30, 90, 150, 210) for y in (156, 184, 212))
    return frame("irrigate", "#eaf6ff", '<rect x="0" y="110" width="240" height="130" fill="#c9a68a"/>' + field + canal + crops + sun(200, 50, 16) + arrow(20, 104, 70, 104, BLUE, 4))

@scene("nuisance")
def _():
    alarm = '<g transform="translate(120 120)"><circle r="40" fill="%s"/><circle r="32" fill="#fff"/><path d="M0 0 v-20 M0 0 l14 8" stroke="%s" stroke-width="4" stroke-linecap="round"/><circle cx="-30" cy="-34" r="12" fill="%s"/><circle cx="30" cy="-34" r="12" fill="%s"/><path d="M-26 34 l-8 12 M26 34 l8 12" stroke="%s" stroke-width="5" stroke-linecap="round"/></g>' % (RED, INK, RED, RED, INK)
    ring = '<path d="M60 90 l-14 -8 M56 120 h-16 M60 150 l-14 8 M180 90 l14 -8 M184 120 h16 M180 150 l14 8" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % RED
    a, h, (hx, hy, hr) = person(34, 220, 0.5, BLUE, "angry", arms=[("L", -90, 20), ("R", -90, 20)])
    b, h2, _ = person(206, 220, 0.5, ORANGE, "angry", arms=[("L", -90, 20), ("R", -90, 20)])
    return frame("nuisance", "#fff1f1", alarm + ring + a + b + text(120, 40, "RRRING!", 18, RED, 900), "#f3d4d4", 206)

@scene("punctuality")
def _():
    clk = '<g transform="translate(110 120)"><circle r="70" fill="#fff" stroke="%s" stroke-width="8"/>' % INK + "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="4"/>' % (f(60 * math.cos(math.radians(a))), f(60 * math.sin(math.radians(a))), f(68 * math.cos(math.radians(a))), f(68 * math.sin(math.radians(a))), INK) for a in range(0, 360, 30)) + '<path d="M0 0 V-50 M0 0 H-38" stroke="%s" stroke-width="7" stroke-linecap="round"/><circle r="6" fill="%s"/></g>' % (INK, RED)
    return frame("punctuality", "#f2f8f4", clk + check(196, 196, 1.1) + text(200, 50, "9:00", 18, GREEN, 900))

@scene("sentimental")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.95, PINK, "sad", arms=[("R", -30, 30)])
    tears = '<path d="M%s %s q-5 10 0 13 q5 -3 0 -13z M%s %s q-5 10 0 13 q5 -3 0 -13z" fill="#7cc4ff"/>' % (f(hx - 9), f(hy + 2), f(hx + 9), f(hy + 2))
    photo = '<g transform="translate(176 100) rotate(8)"><rect x="-34" y="-30" width="68" height="60" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-28" y="-24" width="56" height="40" fill="#ffe2b8"/><path d="M-20 8 h40 l-4 -16 h-32z" fill="%s"/><path d="M-6 -12 q-3 -6 0 -10 M4 -12 q-3 -6 0 -10" stroke="%s" stroke-width="2" fill="none"/></g>' % (RED, GRAY)
    return frame("sentimental", "#fff2f7", p + tears + photo + heart(196, 40, 0.8, PINK), "#f8d6e5", 214)

# ---------- 301〜360語目 ----------
def chips(x, y, s=1, c=RED):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-22 -34 h44 l-4 8 l4 8 v40 l-4 8 h-36 l-4 -8 v-40 l4 -8z" fill="%s"/><ellipse cx="0" cy="4" rx="12" ry="9" fill="%s"/></g>' % (x, y, s, c, YELLOW)
def pigeon(x, base, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, base, -s if flip else s, s)
    return '<g transform="%s"><ellipse cx="0" cy="-16" rx="18" ry="12" fill="#9aa3b5"/><circle cx="14" cy="-30" r="9" fill="#9aa3b5"/><path d="M22 -30 l7 2 l-7 3z" fill="%s"/><circle cx="16" cy="-32" r="2" fill="%s"/><path d="M6 -22 q6 4 10 -2" stroke="#7fd0b8" stroke-width="3" fill="none"/><path d="M-2 -4 v4 M6 -4 v4" stroke="%s" stroke-width="2.5"/></g>' % (t, ORANGE, INK, ORANGE)
def podium(x, base, w=70, h=60, c=BROWN):
    return '<path d="M%s %s h%s l-8 %s h-%s z" fill="%s"/>' % (f(x - w / 2), f(base - h), w, h, w - 16, c)

@scene("consolidate")
def _():
    small = chips(36, 90, 0.6, RED) + chips(36, 150, 0.6, BLUE) + chips(80, 120, 0.6, GREEN)
    big = chips(176, 130, 1.4, PURPLE)
    return frame("consolidate", "#fff8ee", small + arrow(104, 120, 132, 120, GRAY, 6) + big + star(206, 50, 8), "#f2e2cf", 210)

@scene("courtesy")
def _():
    p, h, _ = person(80, 214, 0.95, BLUE, "calm")
    bow = '<g transform="rotate(28 80 200)">' + p + "</g>"
    q = P(184, 214, 0.85, ORANGE, "happy")
    return frame("courtesy", "#f3f7ff", bow + q + heart(140, 60, 0.8, PINK) + text(60, 50, "Excuse me", 14, BLUE, 800), "#d9e1f2", 214)

@scene("crooked")
def _():
    frames = ('<g transform="rotate(-12 70 80)"><rect x="40" y="50" width="60" height="50" fill="#fff" stroke="%s" stroke-width="5"/><path d="M50 90 l14 -18 l10 10 l10 -14 l10 22z" fill="%s"/></g>' % (BROWN, GREEN) +
              '<g transform="rotate(10 170 80)"><rect x="140" y="50" width="60" height="50" fill="#fff" stroke="%s" stroke-width="5"/><circle cx="170" cy="75" r="12" fill="%s"/></g>' % (BROWN, YELLOW))
    tie = '<g transform="rotate(16 120 120)"><path d="M112 110 h16 l-4 12 l10 60 l-14 14 l-14 -14 l10 -60z" fill="%s"/></g>' % RED
    return frame("crooked", "#f7f2ea", frames + '<path d="M70 40 v10 M170 40 v10" stroke="%s" stroke-width="3"/>' % GRAY + tie, "#e7dccb", 210)

@scene("famine")
def _():
    ground = '<path d="M20 214 l30 -8 l20 12 l40 -10 l30 10 l30 -6 l40 8" stroke="#b08a5a" stroke-width="3" fill="none"/>'
    bowl = '<path d="M130 160 h80 a40 30 0 0 1 -80 0z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><ellipse cx="170" cy="160" rx="40" ry="8" fill="#f1ede4"/>'
    p = P(70, 206, 0.9, GRAY, "sad", arms=[("R", 10, 30)])
    return frame("famine", "#fbefdc", sun(200, 46, 18) + ground + bowl + p + text(170, 120, "…", 24, GRAY, 900), "#d9b98a", 206)

@scene("foe")
def _():
    p = P(56, 214, 0.9, BLUE, "angry")
    printer = '<g transform="translate(176 176)"><rect x="-44" y="-36" width="88" height="56" rx="8" fill="#9aa3b5"/><rect x="-30" y="-52" width="60" height="18" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-30" y="10" width="60" height="22" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-20 -20 l10 6 M20 -20 l-10 6" stroke="%s" stroke-width="4" stroke-linecap="round"/><circle cx="-14" cy="-10" r="3" fill="%s"/><circle cx="14" cy="-10" r="3" fill="%s"/></g>' % (INK, INK, INK)
    bolt = '<path d="M112 90 l12 14 l-10 6 l14 16" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/>' % RED
    return frame("foe", "#fff1ee", p + printer + bolt + '<path d="M96 70 l40 0" stroke="%s" stroke-width="4" stroke-dasharray="4 6"/>' % RED, "#f3d4d0", 214)

@scene("foresight")
def _():
    p, h, _ = person(60, 214, 0.9, TEAL, "smile", arms=[("R", -20, 26)])
    scope = '<g transform="translate(%s %s) rotate(-20)"><rect x="0" y="-8" width="56" height="16" rx="4" fill="%s"/><rect x="50" y="-11" width="16" height="22" rx="3" fill="%s"/></g>' % (f(h["R"][0] - 6), f(h["R"][1] - 4), BROWN, "#7a4f2f")
    future = '<path d="M140 60 h80 v60 h-80z" fill="#fff" stroke="#c7cbe0" stroke-width="2" stroke-dasharray="6 5"/>' + cloud(180, 84, 0.6, "#9aa5b8") + '<path d="M170 100 l-4 10 M186 100 l-4 10" stroke="#7cc4ff" stroke-width="3"/>'
    umb = '<path d="M60 64 a30 22 0 0 1 60 0z" fill="%s"/><path d="M90 64 v20" stroke="%s" stroke-width="3"/>' % (RED, INK)
    return frame("foresight", "#eef7f6", future + p + scope + '<path d="M120 100 L140 90" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % GRAY + umb, "#cbe9e4", 214)

@scene("indifferent")
def _():
    p, h, _ = person(60, 214, 0.9, BLUE, "happy", arms=[("R", -40, 30)])
    c = '<g transform="translate(176 206) scale(-1 1)">' + cat(0, 0, 1.3, "#f2a65a", eyes="half") + "</g>"
    return frame("indifferent", "#f2f5fb", p + bubble(70, 28, 100, 40, "F = ma!", "L", 16) + c + text(206, 120, "…", 22, GRAY, 900), "#d9dfec", 206)

@scene("refrain")
def _():
    ck = '<circle cx="120" cy="110" r="38" fill="#d99a52"/><circle cx="108" cy="98" r="5" fill="#7a4f2f"/><circle cx="132" cy="104" r="5" fill="#7a4f2f"/><circle cx="118" cy="126" r="5" fill="#7a4f2f"/>'
    no = '<circle cx="120" cy="110" r="64" fill="none" stroke="%s" stroke-width="12"/><path d="M75 65 L165 155" stroke="%s" stroke-width="12"/>' % (RED, RED)
    return frame("refrain", "#fff6f0", ck + no + text(120, 210, "PLEASE DON'T", 16, RED, 900))

@scene("archive")
def _():
    shelf = '<rect x="20" y="30" width="200" height="176" rx="4" fill="#e9dcc4"/>' + "".join('<rect x="20" y="%s" width="200" height="8" fill="%s"/>' % (y, BROWN) for y in (86, 142, 198))
    boxes = "".join('<rect x="%s" y="%s" width="40" height="44" rx="3" fill="%s"/><rect x="%s" y="%s" width="20" height="8" rx="2" fill="#fff"/>' % (28 + c * 48, 42 + r * 56, ("#d6a56f", "#c99a62")[(r + c) % 2], 38 + c * 48, 56 + r * 56) for r in range(3) for c in range(4))
    return frame("archive", "#f6f2ea", shelf + boxes)

@scene("ascent")
def _():
    stairs = "".join('<rect x="%s" y="%s" width="40" height="%s" fill="#dfe6f0"/>' % (20 + i * 40, 206 - (i + 1) * 30, (i + 1) * 30) for i in range(5))
    p = P(108, 146, 0.55, ORANGE, "tired", legs=True)
    return frame("ascent", "#f2f6ff", stairs + p + arrow(40, 150, 200, 40, GREEN, 6) + '<path d="M130 70 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>', "#dfe6f0", 206)

@scene("axis")
def _():
    globe = '<circle cx="120" cy="120" r="70" fill="#6fb8e8"/><path d="M80 80 C100 70 110 90 100 110 C90 130 70 120 70 100Z M130 130 C150 120 170 140 160 160 C140 176 120 160 130 130Z M140 66 C160 62 176 80 166 96 C154 100 140 90 140 66Z" fill="#7cc47c"/>'
    ax = '<g transform="rotate(23 120 120)"><path d="M120 24 V216" stroke="%s" stroke-width="5" stroke-dasharray="10 6"/></g>' % RED
    spin = '<path d="M60 40 a70 18 0 0 1 120 0" stroke="%s" stroke-width="4" fill="none"/>' % ORANGE + arrow(170, 34, 182, 42, ORANGE, 4)
    return frame("axis", "#eef2fb", globe + ax + spin)

@scene("botanical")
def _():
    gh = '<path d="M30 206 V110 a90 70 0 0 1 180 0 V206Z" fill="#e6f6ff" stroke="#9fd3ff" stroke-width="5"/><path d="M120 40 V206 M30 140 H210 M60 72 V206 M180 72 V206" stroke="#9fd3ff" stroke-width="3"/>'
    plants = tree(70, 206, 0.7, GREEN) + flower_(120, 206, 1.0, PINK) + flower_(140, 206, 0.8, YELLOW) + tree(180, 206, 0.6, "#2a8f5a") + sprout(100, 206, 0.8)
    return frame("botanical", "#effaf1", gh + plants, "#cfeccf", 206)

@scene("dispense")
def _():
    vm = '<rect x="60" y="20" width="120" height="190" rx="10" fill="%s"/><rect x="74" y="36" width="92" height="70" rx="4" fill="#bfe3ff"/><rect x="74" y="140" width="92" height="56" rx="6" fill="#2c3157"/>' % RED + "".join('<circle cx="%s" cy="124" r="5" fill="#fff"/>' % x for x in (90, 110, 130, 150))
    cup = '<path d="M104 152 h32 l-4 36 h-24z" fill="#fff"/><path d="M110 148 q-3 -6 0 -10 M126 148 q-3 -6 0 -10" stroke="#fff" stroke-width="2" fill="none"/>'
    return frame("dispense", "#f6f2ff", vm + cup + '<path d="M120 106 V140" stroke="#7a4f2f" stroke-width="4" stroke-dasharray="4 4"/>' + arrow(200, 120, 200, 170, GRAY, 4), "#e2dbf7", 210)

@scene("eloquent")
def _():
    p, h, _ = person(70, 190, 0.9, PURPLE, "happy", arms=[("R", -30, 32)])
    pod = podium(70, 214, 76, 64, BROWN)
    words = '<path d="M120 90 C150 70 170 110 200 90 M126 120 C156 100 176 140 214 116" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>' % YELLOW
    return frame("eloquent", "#f6f2ff", p + pod + words + star(196, 60, 9) + star(214, 150, 7, PINK) + text(170, 180, "♪", 22, PURPLE), "#e2dbf7", 214)

@scene("inscription")
def _():
    stone = '<path d="M50 206 V80 a70 50 0 0 1 140 0 V206Z" fill="#b7bfcc"/><path d="M60 206 V84 a60 42 0 0 1 120 0 V206Z" fill="#c7ccd9"/>'
    letters = "".join('<path d="M78 %s h84" stroke="#8a94a8" stroke-width="5" stroke-linecap="round" stroke-dasharray="%s"/>' % (y, d) for y, d in ((96, "12 6"), (118, "8 6 16 6"), (140, "14 6"), (162, "10 6 6 6")))
    chisel = '<g transform="translate(190 60) rotate(40)"><rect x="-4" y="-30" width="8" height="40" fill="%s"/><path d="M-4 10 h8 l-4 10z" fill="%s"/></g>' % (BROWN, GRAY)
    return frame("inscription", "#eef3ec", stone + letters + chisel, "#bfd8b5", 206)

@scene("mediocre")
def _():
    stars = "".join(star(48 + i * 36, 70, 16, YELLOW if i < 3 else "#dde3ee") for i in range(5))
    plate_ = plate(120, 176, 1.4) + '<ellipse cx="120" cy="168" rx="30" ry="12" fill="#e8d6a8"/>'
    p = P(206, 214, 0.5, GRAY, "neutral")
    return frame("mediocre", "#f6f6f6", stars + plate_ + text(120, 130, "so-so", 18, GRAY, 900) + p, "#e3e3e3", 200)

@scene("minute")
def _():
    big = '<circle cx="120" cy="120" r="70" fill="#dff3ff" stroke="%s" stroke-width="8"/><path d="M170 170 L214 214" stroke="%s" stroke-width="14" stroke-linecap="round"/>' % (INK, INK)
    dot = '<circle cx="120" cy="120" r="5" fill="%s"/>' % RED + arrow(150, 80, 128, 112, RED, 3)
    return frame("minute", "#f4f6fb", big + dot + '<circle cx="40" cy="200" r="1.5" fill="%s"/>' % RED + text(56, 50, "tiny!", 16, RED, 900))

@scene("vandalize")
def _():
    poster = '<rect x="50" y="40" width="140" height="160" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    face_ = '<circle cx="120" cy="124" r="36" fill="%s"/><path d="M84 120 C84 80 156 80 156 120 C146 100 94 100 84 120z" fill="%s"/>' % (SKIN, HAIR) + face(120, 128, 1.4, "smile")
    graffiti = '<path d="M98 76 l8 -18 l10 12 l10 -14 l10 14 l10 -12 l8 18z" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round"/><path d="M100 148 q8 8 16 0 q8 8 16 0 q8 8 16 0" stroke="%s" stroke-width="3" fill="none"/>' % (YELLOW, INK)
    can = '<g transform="translate(206 160) rotate(20)"><rect x="-10" y="-24" width="20" height="44" rx="4" fill="%s"/><rect x="-5" y="-32" width="10" height="9" fill="%s"/></g>' % (RED, GRAY)
    return frame("vandalize", "#eef0f4", poster + face_ + graffiti + can + '<g fill="%s" opacity=".7"><circle cx="190" cy="120" r="2"/><circle cx="184" cy="112" r="2"/><circle cx="194" cy="108" r="2"/></g>' % RED)

@scene("bewilder")
def _():
    m = '<rect x="120" y="40" width="90" height="166" rx="8" fill="#5b8ad6"/><rect x="132" y="56" width="66" height="44" rx="4" fill="#bfe3ff"/>' + "".join('<rect x="%s" y="%s" width="14" height="12" rx="2" fill="#fff"/>' % (134 + c * 22, 112 + r * 18) for c in range(3) for r in range(3))
    tickets = "".join('<rect x="%s" y="%s" width="26" height="14" rx="2" fill="#fff4d6" stroke="#e8c96a" stroke-width="2" transform="rotate(%s %s %s)"/>' % (x, y, r, x + 13, y + 7) for x, y, r in ((96, 150, -20), (80, 120, 15), (110, 96, -35), (90, 180, 25), (60, 90, 10)))
    p = P(50, 214, 0.75, ORANGE, "dizzy")
    return frame("bewilder", "#eef3ff", m + tickets + p + text(40, 60, "?", 24, PURPLE, 900) + text(80, 50, "?", 18, PURPLE, 900), "#d6def3", 206)

@scene("hinder")
def _():
    snow = '<path d="M0 206 C40 150 100 140 130 170 C160 130 220 150 240 180 V240 H0Z" fill="#fff"/>'
    c = car(170, 170, 1.0, BLUE)
    flakes = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % (x, y) for x, y in ((30, 40), (70, 70), (110, 30), (150, 60), (200, 40), (220, 90), (50, 110), (130, 100)))
    p = P(60, 186, 0.6, RED, "worried")
    drift = '<ellipse cx="170" cy="190" rx="60" ry="22" fill="#fff"/><ellipse cx="200" cy="150" rx="26" ry="10" fill="#fff"/>'
    return frame("hinder", "#c9d8ea", flakes + snow + car(170, 160, 1.1, BLUE) + drift + p)

@scene("insistent")
def _():
    c = cat(100, 206, 1.5, "#f2a65a")
    clk = clock(196, 60, 22, (0, -0.6), (0.55, 0.3))
    mouth = '<ellipse cx="127" cy="146" rx="4" ry="5" fill="%s"/>' % INK
    return frame("insistent", "#2c3157", clk + text(196, 104, "4:00", 14, YELLOW, 900) + c + bubble(130, 120, 92, 36, "MEOW!!", "L", 16, WHITE, RED) + '<circle cx="40" cy="40" r="14" fill="#ffe9a8"/><circle cx="46" cy="34" r="12" fill="#2c3157"/>', "#3b416b", 206)

@scene("outgoing")
def _():
    p, h, _ = person(120, 214, 1.0, ORANGE, "happy", arms=[("L", 210, 34), ("R", -30, 34)])
    others = P(30, 214, 0.5, BLUE, "happy") + P(210, 214, 0.5, GREEN, "happy") + P(60, 120, 0.4, PINK, "happy") + P(184, 116, 0.4, PURPLE, "happy")
    return frame("outgoing", "#fff6e8", others + p + bubble(80, 20, 80, 34, "Hi all!", "R", 15) + star(30, 50, 8) + star(214, 40, 8), "#f2dfc4", 214)

@scene("outsmart")
def _():
    crow = '<g transform="translate(170 70)"><ellipse cx="0" cy="0" rx="24" ry="14" fill="%s"/><circle cx="20" cy="-10" r="12" fill="%s"/><path d="M30 -10 l14 4 l-14 4z" fill="%s"/><circle cx="23" cy="-12" r="2.5" fill="#fff"/><path d="M-6 -4 C-20 -40 -40 -30 -30 -6z" fill="%s"/></g>' % (INK, INK, GRAY, "#3b3f55")
    sand = '<g transform="translate(212 78) rotate(10)"><path d="M-16 8 L0 -16 L16 8Z" fill="#fff6d0" stroke="#e8c96a" stroke-width="2"/><path d="M-12 4 h24" stroke="%s" stroke-width="3"/></g>' % GREEN
    p = P(70, 214, 0.9, BLUE, "shock", arms=[("R", -50, 30)])
    return frame("outsmart", "#eaf4ff", crow + sand + p + text(120, 150, "?!", 22, RED, 900) + motion(140, 60, 3, GRAY, -24, 10), "#cfe3c7", 214)

@scene("plunge")
def _():
    pool = '<rect x="0" y="150" width="240" height="90" fill="#6fb8e8"/><path d="M0 150 H240" stroke="#fff" stroke-width="4"/>'
    board = '<rect x="0" y="80" width="90" height="10" rx="3" fill="#fff"/><rect x="10" y="90" width="12" height="60" fill="#c7cbe0"/>'
    p = '<g transform="rotate(130 140 110)">' + P(140, 150, 0.7, ORANGE, "happy", arms=[("L", 270, 30), ("R", 270, 30)]) + "</g>"
    splash = '<path d="M120 150 q10 -20 20 0 q10 -20 20 0" stroke="#fff" stroke-width="4" fill="none"/>'
    return frame("plunge", "#e8f4ff", pool + board + '<path d="M90 80 C110 40 150 50 150 120" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="5 6"/>' % GRAY + p + splash)

@scene("stern")
def _():
    p, h, _ = person(120, 214, 1.1, "#3b3f55", "angry", arms=[("L", 20, 26), ("R", 160, 26)])
    glasses = '<g transform="translate(120 112)"><rect x="-26" y="-8" width="20" height="14" rx="3" fill="none" stroke="%s" stroke-width="3"/><rect x="6" y="-8" width="20" height="14" rx="3" fill="none" stroke="%s" stroke-width="3"/><path d="M-6 -2 h12" stroke="%s" stroke-width="3"/></g>' % (INK, INK, INK)
    return frame("stern", "#eef0f4", p + glasses + '<path d="M40 60 l14 10 M200 60 l-14 10" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % RED, "#d6dae3", 214)

@scene("autograph")
def _():
    nap = '<rect x="40" y="60" width="140" height="120" rx="4" fill="#fff" stroke="#e2e8f0" stroke-width="2" transform="rotate(-6 110 120)"/>'
    sig = '<path d="M60 130 C70 90 90 150 100 110 C108 84 116 140 130 116 C140 100 150 130 170 112" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % BLUE
    pen = '<g transform="translate(184 100) rotate(40)"><rect x="-6" y="-44" width="12" height="54" rx="3" fill="%s"/><path d="M-6 10 l6 12 l6 -12z" fill="%s"/></g>' % (INK, GRAY)
    return frame("autograph", "#fff8ee", nap + sig + pen + star(60, 40, 9) + star(200, 190, 8))

@scene("elaborate")
def _():
    cake = ('<rect x="50" y="160" width="140" height="40" rx="6" fill="#ffd1e0"/><rect x="70" y="120" width="100" height="40" rx="6" fill="#ffe2b8"/><rect x="90" y="84" width="60" height="36" rx="6" fill="#d6c8ff"/>'
            + "".join('<circle cx="%s" cy="160" r="5" fill="#fff"/>' % x for x in range(58, 190, 14)) + "".join('<circle cx="%s" cy="120" r="4.5" fill="#fff"/>' % x for x in range(76, 170, 12))
            + "".join('<path d="M%s 200 q7 -10 14 0" stroke="%s" stroke-width="3" fill="none"/>' % (x, PINK) for x in range(52, 186, 14)) + star(120, 66, 14))
    return frame("elaborate", "#fff8f0", cake + star(40, 60, 7, PINK) + star(200, 70, 8) + heart(100, 140, 0.4, RED) + heart(140, 140, 0.4, RED), "#f2e2cf", 200)

@scene("envelop")
def _():
    school = '<rect x="60" y="100" width="120" height="100" fill="#f3e0c8"/><path d="M50 104 L120 66 L190 104" fill="%s"/><rect x="110" y="160" width="20" height="40" fill="%s"/>' % (RED, BROWN) + clock(120, 120, 12)
    fog = "".join('<ellipse cx="%s" cy="%s" rx="%s" ry="22" fill="#fff" opacity=".75"/>' % (x, y, r) for x, y, r in ((40, 160, 70), (180, 150, 80), (110, 190, 90), (60, 110, 50), (200, 100, 50), (120, 80, 60)))
    return frame("envelop", "#c9d3e2", school + fog, "#b0bbd0", 210)

@scene("gratuity")
def _():
    tray = '<ellipse cx="120" cy="170" rx="90" ry="22" fill="#cfd6e3"/><ellipse cx="120" cy="164" rx="80" ry="18" fill="#e2e8f0"/>'
    receipt = '<rect x="70" y="120" width="50" height="50" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(-8 95 145)"/>' + '<path d="M80 134 h28 M80 146 h22" stroke="#dde3ee" stroke-width="3" transform="rotate(-8 95 145)"/>'
    return frame("gratuity", "#f6f3ee", tray + receipt + coin(150, 160, 0.8) + coin(160, 150, 0.8) + coin(166, 140, 0.8) + heart(190, 80, 0.9, PINK) + text(150, 110, "Thanks!", 14, PINK, 900))

@scene("phobia")
def _():
    p, h, _ = person(70, 214, 0.95, BLUE, "scared", arms=[("L", 220, 26), ("R", -40, 26)])
    back = '<g transform="rotate(-10 70 214)">' + p + "</g>"
    return frame("phobia", "#f2f5fb", back + pigeon(180, 206, 1.4, flip=True) + text(120, 60, "!!", 26, RED, 900) + '<path d="M196 214 q6 -4 12 0 M218 214 q6 -4 12 0" stroke="%s" stroke-width="2" fill="none"/>' % GRAY + motion(230, 180, 2, GRAY, 0, 10), "#d9dfec", 206)

@scene("resolute")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 1.0, RED, "angry", arms=[("R", -70, 34)])
    band = '<rect x="%s" y="%s" width="%s" height="8" fill="#fff"/><path d="M%s %s l18 -6 l-4 12z" fill="#fff"/>' % (f(hx - hr), f(hy - 14), f(hr * 2), f(hx + hr - 2), f(hy - 12))
    fist = '<rect x="%s" y="%s" width="18" height="16" rx="5" fill="%s"/>' % (f(h["R"][0] - 9), f(h["R"][1] - 10), SKIN)
    return frame("resolute", "#fff1ee", sun(200, 50, 18) + p + band + fist + star(46, 70, 9) + '<path d="M40 120 l-14 -4 M40 140 h-16" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % ORANGE, "#f3d4d0", 214)

@scene("sibling")
def _():
    a = P(44, 214, 0.75, BLUE, "think")
    b = P(196, 214, 0.75, PINK, "think", hairstyle="long")
    cake = '<path d="M80 180 h80 v-30 h-80z" fill="#ffe2b8"/><path d="M80 150 h80" stroke="#fff" stroke-width="6"/><circle cx="120" cy="142" r="6" fill="%s"/>' % RED
    ruler = '<rect x="114" y="110" width="12" height="90" fill="%s" opacity=".9"/>' % YELLOW + "".join('<path d="M114 %s h6" stroke="%s" stroke-width="2"/>' % (y, INK) for y in range(116, 200, 10))
    return frame("sibling", "#fff6ea", a + b + cake + ruler + text(120, 70, "50 : 50", 18, ORANGE, 900), "#f2dfc4", 214)

@scene("stagger")
def _():
    p = P(120, 214, 1.0, GREEN, "dizzy", arms=[("L", 200, 30), ("R", -20, 30)])
    wob = '<g transform="rotate(-12 120 214)">' + p + "</g>"
    spiral = '<path d="M120 40 a10 10 0 1 1 10 10 a16 16 0 1 1 -18 -16" stroke="%s" stroke-width="3" fill="none"/>' % PURPLE
    return frame("stagger", "#effaf3", wob + spiral + '<path d="M40 150 q-10 10 0 20 M200 150 q10 10 0 20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY + star(80, 50, 7) + star(170, 44, 7), "#cfeed9", 214)

@scene("startle")
def _():
    p = '<g transform="translate(0 -24)">' + P(120, 214, 0.95, ORANGE, "shock", arms=[("L", 220, 30), ("R", -40, 30)]) + "</g>"
    burst = "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (f(120 + 72 * math.cos(math.radians(a))), f(100 + 72 * math.sin(math.radians(a))), f(120 + 92 * math.cos(math.radians(a))), f(100 + 92 * math.sin(math.radians(a))), YELLOW) for a in range(-160, 0, 30))
    return frame("startle", "#fff8e8", burst + p + text(120, 40, "!!", 24, RED, 900) + '<path d="M90 206 h60" stroke="%s" stroke-width="4" stroke-linecap="round" opacity=".5"/>' % GRAY + bubble(170, 150, 60, 30, "ACHOO", "L", 11), "#f2e2c4", 206)

@scene("buzz")
def _():
    bee = ('<g transform="translate(120 110)"><ellipse cx="-12" cy="-26" rx="16" ry="12" fill="#dff3ff" opacity=".9"/><ellipse cx="12" cy="-26" rx="16" ry="12" fill="#dff3ff" opacity=".9"/><ellipse cx="0" cy="0" rx="34" ry="24" fill="%s"/>'
           '<path d="M-14 -22 v44 M4 -24 v48" stroke="%s" stroke-width="8"/><circle cx="34" cy="-4" r="14" fill="%s"/><circle cx="38" cy="-8" r="2.5" fill="#fff"/><path d="M-34 0 l-12 4 l12 4z" fill="%s"/></g>') % (YELLOW, INK, INK, INK)
    lines = '<path d="M50 70 q-10 10 0 20 M40 60 q-16 20 0 40 M190 140 q10 10 0 20 M200 130 q16 20 0 40" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("buzz", "#fffbea", bee + lines + text(160, 50, "bzzz", 20, ORANGE, 900) + '<path d="M60 160 C90 190 140 150 180 180" stroke="%s" stroke-width="2.5" fill="none" stroke-dasharray="4 5"/>' % GRAY)

@scene("chatter")
def _():
    ppl = P(50, 214, 0.6, BLUE, "happy") + P(120, 214, 0.6, ORANGE, "happy", hairstyle="long") + P(190, 214, 0.6, GREEN, "happy")
    bubbles = bubble(16, 40, 50, 26, "blah", "R", 11) + bubble(90, 24, 60, 26, "haha", "L", 11) + bubble(160, 44, 60, 26, "and…", "L", 11) + bubble(60, 86, 40, 24, "!", "L", 12) + bubble(150, 90, 40, 24, "?", "L", 12)
    return frame("chatter", "#fff6ea", bubbles + ppl, "#f2dfc4", 214)

@scene("compression")
def _():
    case = '<rect x="50" y="110" width="140" height="70" rx="8" fill="%s"/><rect x="50" y="104" width="140" height="14" rx="5" fill="#7a4f2f"/>' % BROWN
    clothes = "".join('<path d="M%s 110 q8 -18 16 0" fill="%s"/>' % (56 + i * 16, c) for i, c in enumerate((RED, BLUE, GREEN, YELLOW, PINK, PURPLE, ORANGE, TEAL)))
    press = '<rect x="40" y="40" width="160" height="16" rx="4" fill="%s"/>' % GRAY + arrow(80, 60, 80, 96, RED, 6) + arrow(160, 60, 160, 96, RED, 6)
    return frame("compression", "#f4f6fb", clothes + case + press + '<path d="M36 140 l-10 -6 M36 156 l-10 6 M204 140 l10 -6 M204 156 l10 6" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY, "#dde3ee", 190)

@scene("contagious")
def _():
    ppl = P(40, 214, 0.6, BLUE, "happy") + P(120, 214, 0.6, ORANGE, "happy") + P(200, 214, 0.6, GREEN, "happy")
    ha = text(40, 100, "HA!", 16, BLUE, 900) + text(120, 90, "HA HA!", 16, ORANGE, 900) + text(200, 100, "HA!", 16, GREEN, 900)
    return frame("contagious", "#fff8ea", ppl + ha + arrow(60, 60, 100, 60, GRAY, 4) + arrow(140, 60, 180, 60, GRAY, 4), "#f2e2c4", 214)

@scene("dodge")
def _():
    p = '<g transform="rotate(-24 100 214)">' + P(100, 214, 0.95, TEAL, "surprised", arms=[("L", 200, 30), ("R", 20, 26)], legs=True) + "</g>"
    ball = '<circle cx="170" cy="80" r="16" fill="%s"/><path d="M156 74 q14 6 28 0 M160 92 q10 -6 20 0" stroke="#fff" stroke-width="2" fill="none"/>' % RED
    return frame("dodge", "#eef7f6", p + ball + motion(214, 72, 3, GRAY, 22, 10) + '<path d="M150 82 C110 84 80 76 40 70" stroke="%s" stroke-width="2.5" stroke-dasharray="4 6" fill="none"/>' % GRAY, "#cbe9e4", 214)

@scene("dread")
def _():
    scale = '<rect x="120" y="180" width="90" height="20" rx="6" fill="#e2e8f0"/><rect x="146" y="184" width="38" height="12" rx="2" fill="#fff"/>' + text(165, 194, "??", 10, RED, 900)
    p = P(70, 214, 0.95, BLUE, "scared", arms=[("L", 120, 22), ("R", 60, 22)])
    return frame("dread", "#eef0f6", scale + p + cloud(70, 40, 0.8, "#9aa3b5") + '<path d="M100 96 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>' + text(165, 160, "!", 22, RED, 900), "#d6dae6", 206)

@scene("tickle")
def _():
    p, h, (hx, hy, hr) = person(100, 214, 1.05, ORANGE, "happy")
    feather = '<g transform="translate(%s %s) rotate(-30)"><path d="M0 0 C10 -30 40 -40 60 -40 C50 -20 30 0 0 0Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M0 0 L54 -36" stroke="%s" stroke-width="2"/></g>' % (f(hx + 16), f(hy + 8), GRAY)
    return frame("tickle", "#fff6ea", p + feather + text(40, 60, "hee", 16, ORANGE, 900) + text(56, 84, "hee", 13, ORANGE, 900) + '<path d="M%s %s l6 4 M%s %s l6 -2" stroke="%s" stroke-width="2"/>' % (f(hx + 6), f(hy + 2), f(hx + 6), f(hy + 8), INK), "#f2dfc4", 214)

# ---------- 361〜420語目 ----------
def chef_hat(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-14" y="-6" width="28" height="12" fill="#fff" stroke="#e2e8f0" stroke-width="1.5"/><circle cx="-10" cy="-12" r="9" fill="#fff"/><circle cx="0" cy="-17" r="11" fill="#fff"/><circle cx="10" cy="-12" r="9" fill="#fff"/></g>' % (x, y, s)
def palm(x, base, s=1):
    leaves = "".join('<path d="M0 -90 C%s %s %s %s %s %s" stroke="#2fb36b" stroke-width="10" fill="none" stroke-linecap="round"/>' % (f(dx * 0.5), -110, f(dx), -100, f(dx * 1.2), f(-80 + abs(dx) * 0.2)) for dx in (-50, -30, 30, 50))
    return '<g transform="translate(%s %s) scale(%s)"><path d="M0 0 C-6 -40 6 -60 0 -90" stroke="%s" stroke-width="9" fill="none"/>%s</g>' % (x, base, s, BROWN, leaves)

@scene("apprentice")
def _():
    m, h1, (mx, my, mr) = person(70, 214, 1.0, WHITE, "smile", arms=[("R", 10, 30)])
    a, h2, (ax, ay, ar) = person(170, 214, 0.7, "#ffe2b8", "think", arms=[("L", 190, 26)])
    bread = '<g transform="translate(120 160)"><path d="M-24 8 C-26 -14 26 -14 24 8z" fill="#e8b85a"/><path d="M-10 -4 l6 6 M2 -6 l6 6" stroke="#f6d48e" stroke-width="3"/></g>'
    return frame("apprentice", "#fff8ee", '<rect x="0" y="180" width="240" height="60" fill="#e8d6c0"/>' + m + chef_hat(mx, my - mr - 4, 1.4) + a + chef_hat(ax, ay - ar - 2, 0.9) + bread + '<rect x="70" y="170" width="100" height="10" fill="%s"/>' % BROWN + text(170, 60, "?", 22, GRAY, 900), "#e8d6c0", 214)

@scene("exile")
def _():
    door = '<rect x="20" y="40" width="90" height="166" rx="4" fill="#fff"/><path d="M20 40 h90 v166 h-90z" fill="none" stroke="%s" stroke-width="6"/>' % BROWN + sign(30, 60, 70, 24, "KARAOKE", "#fff", PURPLE, 11, pole=False) + '<rect x="0" y="40" width="20" height="166" fill="#e2dbf7"/>'
    p = P(166, 206, 0.8, BLUE, "sad", legs=True)
    suit = '<rect x="190" y="160" width="36" height="30" rx="5" fill="%s"/><rect x="200" y="152" width="16" height="10" rx="3" fill="none" stroke="%s" stroke-width="3"/>' % (ORANGE, INK)
    return frame("exile", "#f6f2ff", door + arrow(116, 160, 140, 160, RED, 5) + p + suit + cross(64, 140, 0.8), "#e2dbf7", 206)

@scene("finite")
def _():
    hg = '<path d="M80 30 h80 M80 210 h80" stroke="%s" stroke-width="8" stroke-linecap="round"/><path d="M88 34 C88 90 116 100 116 120 C116 140 88 150 88 206 H152 C152 150 124 140 124 120 C124 100 152 90 152 34Z" fill="#e6f6ff" stroke="#9fd3ff" stroke-width="4"/>' % BROWN
    sand = '<path d="M100 84 C106 100 116 106 120 116 C124 106 134 100 140 84Z" fill="%s"/><path d="M96 204 C100 176 112 170 120 170 C128 170 140 176 144 204Z" fill="%s"/><path d="M120 120 V170" stroke="%s" stroke-width="2"/>' % (YELLOW, YELLOW, YELLOW)
    return frame("finite", "#f6f4ee", hg + sand + text(196, 60, "END", 16, RED, 900))

@scene("fusion")
def _():
    a = '<circle cx="76" cy="100" r="40" fill="%s" opacity=".85"/>' % ORANGE
    b = '<circle cx="164" cy="100" r="40" fill="%s" opacity=".85"/>' % BLUE
    merge = '<circle cx="120" cy="100" r="22" fill="%s" opacity=".9"/>' % PURPLE
    return frame("fusion", "#f6f4fb", a + b + merge + arrow(76, 150, 108, 180, GRAY, 4) + arrow(164, 150, 132, 180, GRAY, 4) + '<circle cx="120" cy="200" r="16" fill="%s"/>' % PURPLE + star(120, 40, 10))

@scene("humidity")
def _():
    p, h, (hx, hy, hr) = person(84, 214, 1.0, TEAL, "tired", hairstyle="bald")
    fluff = "".join('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(hx + dx), f(hy + dy), r, HAIR) for dx, dy, r in ((-22, -16, 12), (-8, -28, 14), (10, -28, 13), (24, -14, 11), (-28, 0, 8), (30, 2, 8)))
    drops = "".join('<path d="M%s %s q-5 9 0 12 q5 -3 0 -12z" fill="#7cc4ff" opacity=".8"/>' % (x, y) for x, y in ((150, 40), (180, 70), (210, 40), (160, 110), (200, 120), (40, 40), (130, 70)))
    meter = '<rect x="168" y="150" width="56" height="34" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(196, 174, "90%", 16, BLUE, 900)
    return frame("humidity", "#e6f2fa", drops + p + fluff + face(hx, hy, 1.0, "tired") + meter, "#cfe0ee", 214)

@scene("nurture")
def _():
    p, h, _ = person(64, 214, 0.9, GREEN, "happy", arms=[("R", -10, 34)])
    can = '<g transform="translate(%s %s) rotate(20)"><rect x="0" y="-14" width="34" height="28" rx="5" fill="%s"/><path d="M34 -6 L56 -18" stroke="%s" stroke-width="5"/><path d="M0 -8 q-12 0 -10 12" stroke="%s" stroke-width="4" fill="none"/></g>' % (f(h["R"][0]), f(h["R"][1]), BLUE, BLUE, BLUE)
    water = "".join('<path d="M%s %s q-3 6 0 8 q3 -2 0 -8z" fill="#7cc4ff"/>' % (x, y) for x, y in ((168, 120), (176, 134), (160, 140)))
    return frame("nurture", "#effaf1", p + can + water + pot(170, 206, 0.9) + sprout(170, 176, 1.0) + '<circle cx="176" cy="150" r="5" fill="%s"/>' % RED + heart(200, 80, 0.7, PINK), "#d4eed9", 206)

@scene("simultaneous")
def _():
    a = P(60, 214, 0.85, BLUE, "happy", arms=[("R", -80, 34)])
    b = P(180, 214, 0.85, ORANGE, "happy", arms=[("L", -100, 34)])
    clk = clock(120, 50, 20, (0, -0.65), (0.5, 0))
    return frame("simultaneous", "#f3f7ff", a + b + clk + text(120, 100, "= =", 16, GRAY, 900) + bubble(10, 20, 60, 30, "A!", "R", 15) + bubble(170, 20, 60, 30, "A!", "L", 15), "#d9e1f2", 214)

@scene("strive")
def _():
    hill = '<path d="M0 220 L240 100 V240 H0Z" fill="#b7c9a6"/>'
    rock = '<circle cx="150" cy="118" r="32" fill="#9aa3b5"/>'
    p = '<g transform="rotate(-30 100 168)">' + P(100, 176, 0.75, RED, "angry", arms=[("R", -20, 34)], legs=True) + "</g>"
    flag = '<rect x="214" y="40" width="4" height="56" fill="%s"/><path d="M218 40 h20 l-6 8 l6 8 h-20z" fill="%s"/>' % (INK, YELLOW)
    return frame("strive", "#eef4ff", hill + rock + p + flag + '<path d="M80 110 q-4 8 0 10 q4 -2 0 -10z" fill="#7cc4ff"/>')

@scene("convince")
def _():
    a, h, _ = person(64, 214, 0.9, PURPLE, "happy", arms=[("R", -30, 32)])
    b = P(180, 214, 0.9, ORANGE, "smile")
    return frame("convince", "#f6f2ff", a + b + bubble(16, 26, 92, 36, "Because…", "R", 14) + bulb(180, 66, 0.7) + check(214, 130, 0.6), "#e2dbf7", 214)

@scene("detach")
def _():
    door = '<rect x="40" y="30" width="110" height="180" rx="4" fill="%s"/>' % BROWN
    plate_ = '<rect x="126" y="110" width="12" height="30" rx="3" fill="#7a4f2f"/>'
    handle = '<g transform="translate(186 150) rotate(30)"><rect x="-26" y="-6" width="52" height="12" rx="6" fill="%s"/><rect x="-30" y="-10" width="12" height="20" rx="3" fill="%s"/></g>' % (YELLOW, "#e0a100")
    return frame("detach", "#f6f2ea", door + plate_ + handle + arrow(146, 124, 168, 136, RED, 4) + text(200, 80, "oops", 14, RED, 900), "#e2dbcf", 210)

@scene("eccentric")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.95, WHITE, "smirk", hairstyle="bald")
    hair = "".join('<path d="M%s %s l%s %s" stroke="#cfd6e3" stroke-width="6" stroke-linecap="round"/>' % (f(hx), f(hy - 10), f(dx), f(dy)) for dx, dy in ((-30, -20), (-20, -34), (0, -38), (20, -34), (30, -20), (-34, 0), (34, 0)))
    goggles = '<rect x="%s" y="%s" width="44" height="14" rx="7" fill="%s"/>' % (f(hx - 22), f(hy - 8), "#9fd3ff")
    robot = '<g transform="translate(176 160)"><rect x="-26" y="-30" width="52" height="50" rx="8" fill="%s"/><rect x="-16" y="-60" width="32" height="28" rx="6" fill="%s"/><circle cx="-6" cy="-46" r="4" fill="%s"/><circle cx="8" cy="-46" r="6" fill="%s"/><path d="M0 -60 v-10" stroke="%s" stroke-width="3"/><circle cx="0" cy="-72" r="4" fill="%s"/><rect x="-24" y="20" width="10" height="26" fill="%s"/><rect x="14" y="20" width="10" height="26" fill="%s"/><path d="M26 -10 l20 -20 M-26 -10 l-16 18" stroke="%s" stroke-width="6" stroke-linecap="round"/></g>' % (GRAY, GRAY, YELLOW, RED, INK, RED, GRAY, GRAY, GRAY)
    sock = '<g transform="translate(222 120)"><path d="M-6 -16 h12 v16 h8 a6 6 0 0 1 0 12 h-20z" fill="%s"/></g>' % PINK
    return frame("eccentric", "#f4f6fb", hair + p + goggles + robot + sock + star(130, 50, 8), "#dde3ee", 206)

@scene("entangle")
def _():
    p = P(120, 214, 1.0, BLUE, "dizzy")
    cord = '<path d="M60 120 C120 90 180 140 120 160 C60 180 60 110 120 110 C190 110 170 190 110 180 C50 170 90 90 160 100" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>' % INK
    buds = '<circle cx="60" cy="120" r="7" fill="#fff" stroke="%s" stroke-width="3"/><circle cx="160" cy="100" r="7" fill="#fff" stroke="%s" stroke-width="3"/>' % (INK, INK)
    return frame("entangle", "#f2f5fb", p + cord + buds + text(196, 60, "?!", 22, RED, 900), "#d9dfec", 214)

@scene("growl")
def _():
    d = dog(110, 206, 1.6, "#a8774f")
    teeth = '<path d="M152 148 l4 6 l4 -6 l4 6 l4 -6" stroke="#fff" stroke-width="3" fill="none"/><path d="M144 132 l12 4 M160 128 l-8 6" stroke="%s" stroke-width="3"/>' % INK
    return frame("growl", "#fff3ea", d + teeth + text(190, 90, "GRRR", 20, RED, 900) + '<path d="M176 110 q10 -6 20 0" stroke="%s" stroke-width="3" fill="none"/>' % RED, "#f2dcc6", 206)

@scene("scrub")
def _():
    cloth = '<rect x="40" y="110" width="160" height="90" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M90 160 C80 150 90 136 104 142 C112 132 128 140 122 152 C134 158 128 172 114 168 C106 178 90 172 90 160Z" fill="#c98a2c" opacity=".8"/>'
    brush = '<g transform="translate(140 120) rotate(-20)"><rect x="-30" y="-14" width="60" height="18" rx="6" fill="%s"/>' % BLUE + "".join('<path d="M%s 4 v10" stroke="%s" stroke-width="3"/>' % (x, YELLOW) for x in range(-24, 28, 8)) + "</g>"
    bubbles_ = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" stroke="#9fd3ff" stroke-width="2"/>' % (x, y, r) for x, y, r in ((70, 96, 8), (90, 80, 10), (180, 90, 7), (196, 110, 9), (160, 70, 6)))
    return frame("scrub", "#eef6ff", cloth + bubbles_ + brush + motion(200, 140, 3, GRAY, 20, 10), "#d6e6f5", 200)

@scene("shatter")
def _():
    burst = '<path d="M120 120 L60 80 M120 120 L180 70 M120 120 L200 150 M120 120 L70 180 M120 120 L150 200 M120 120 L40 130" stroke="%s" stroke-width="3"/>' % "#9fd3ff"
    pieces = "".join('<path d="M%s %s l14 -6 l-2 16z" fill="#e6f6ff" stroke="#9fd3ff" stroke-width="3" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((50, 60, 20), (190, 50, -30), (210, 160, 40), (50, 190, -10), (160, 210, 60), (30, 120, 0), (120, 40, 15)))
    ball = '<circle cx="120" cy="120" r="16" fill="%s"/>' % RED
    return frame("shatter", "#f4f6fb", burst + pieces + ball)

@scene("treacherous")
def _():
    slope = '<path d="M0 120 L240 200 V240 H0Z" fill="#dff3ff"/><path d="M0 120 L240 200" stroke="#9fd3ff" stroke-width="6"/>'
    p = '<g transform="rotate(-30 110 150)">' + P(110, 156, 0.7, ORANGE, "scared", arms=[("L", 200, 26), ("R", -20, 26)], legs=True) + "</g>"
    sign_ = '<rect x="196" y="80" width="4" height="100" fill="#64748b"/><path d="M198 40 L226 86 H170Z" fill="%s" stroke="#fff" stroke-width="3"/>' % YELLOW + text(198, 78, "!", 22, INK, 900)
    return frame("treacherous", "#e8f0fa", slope + p + sign_ + motion(150, 150, 3, GRAY, 24, 8) + "".join('<circle cx="%s" cy="%s" r="2.5" fill="#fff"/>' % (x, y) for x, y in ((30, 40), (80, 30), (140, 50), (60, 70))))

@scene("abandon")
def _():
    um = '<g transform="translate(60 196)"><path d="M0 0 V-40" stroke="%s" stroke-width="3"/><path d="M-30 -40 a30 22 0 0 1 60 0z" fill="%s"/></g>' % (INK, PURPLE)
    p = P(180, 206, 0.8, BLUE, "smile", legs=True)
    return frame("abandon", "#eef0f6", um + '<path d="M90 200 C120 190 140 196 160 190" stroke="%s" stroke-width="3" stroke-dasharray="4 6" fill="none"/>' % GRAY + p + arrow(196, 60, 226, 60, GRAY, 5) + text(60, 120, "…", 22, GRAY, 900), "#d6dae6", 206)

@scene("emission")
def _():
    fac = '<rect x="20" y="120" width="140" height="86" fill="#9aa3b5"/><path d="M20 120 l30 -24 v24 l30 -24 v24 l30 -24 v24" fill="#9aa3b5"/><rect x="130" y="40" width="22" height="90" fill="#7c8799"/>'
    smoke = "".join('<circle cx="%s" cy="%s" r="%s" fill="#6b7489" opacity=".7"/>' % (x, y, r) for x, y, r in ((146, 28, 14), (166, 18, 16), (192, 24, 18), (214, 40, 16)))
    co2 = text(190, 30, "CO₂", 14, WHITE, 900)
    return frame("emission", "#e9ecf2", fac + smoke + co2 + "".join('<rect x="%s" y="150" width="20" height="20" fill="#dff3ff"/>' % x for x in (36, 70, 104)), "#c9ced8", 206)

@scene("endangered")
def _():
    sea = '<rect x="0" y="150" width="240" height="90" fill="#6fb8e8"/>'
    ice = '<path d="M70 150 h100 l-10 20 h-80z" fill="#fff"/>'
    bear_ = '<g transform="translate(120 150)"><ellipse cx="0" cy="-20" rx="30" ry="18" fill="#fff" stroke="#dfe6f0" stroke-width="2"/><circle cx="28" cy="-32" r="14" fill="#fff" stroke="#dfe6f0" stroke-width="2"/><circle cx="32" cy="-34" r="2.2" fill="%s"/><circle cx="40" cy="-30" r="2.5" fill="%s"/><circle cx="20" cy="-44" r="4" fill="#fff" stroke="#dfe6f0" stroke-width="2"/></g>' % (INK, INK)
    sign_ = '<path d="M200 30 L230 80 H170Z" fill="%s" stroke="#fff" stroke-width="3"/>' % RED + text(200, 74, "!", 22, WHITE, 900)
    return frame("endangered", "#e8f4ff", sea + ice + bear_ + sign_ + '<path d="M20 190 q10 -6 20 0 M180 210 q10 -6 20 0" stroke="#fff" stroke-width="3" fill="none"/>')

@scene("excessive")
def _():
    cup = '<path d="M80 150 h80 l-10 56 h-60z" fill="%s"/>' % BLUE
    cream = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" stroke="#e2e8f0" stroke-width="2"/>' % (x, y, r) for x, y, r in ((90, 140, 18), (120, 134, 22), (150, 140, 18), (100, 112, 18), (136, 108, 20), (118, 84, 20), (104, 60, 16), (130, 40, 14), (120, 22, 10)))
    drip = '<path d="M76 150 q-4 20 4 26 M164 150 q4 16 -2 22" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
    return frame("excessive", "#fff4f8", cup + drip + cream + '<circle cx="120" cy="14" r="6" fill="%s"/>' % RED + text(200, 70, "!!", 24, RED, 900), "#f8d6e5", 206)

@scene("habitat")
def _():
    pond = '<ellipse cx="120" cy="190" rx="100" ry="30" fill="#6fb8e8"/>'
    lily = '<ellipse cx="90" cy="186" rx="26" ry="9" fill="%s"/><ellipse cx="170" cy="196" rx="18" ry="7" fill="%s"/>' % (GREEN, GREEN)
    frog = '<g transform="translate(90 176)"><ellipse cx="0" cy="0" rx="18" ry="12" fill="#7cc47c"/><circle cx="-8" cy="-12" r="6" fill="#7cc47c"/><circle cx="8" cy="-12" r="6" fill="#7cc47c"/><circle cx="-8" cy="-12" r="2.5" fill="%s"/><circle cx="8" cy="-12" r="2.5" fill="%s"/><path d="M-6 2 q6 4 12 0" stroke="%s" stroke-width="2" fill="none"/></g>' % (INK, INK, INK)
    reeds = "".join('<path d="M%s 180 V%s" stroke="#3a9d57" stroke-width="4"/><ellipse cx="%s" cy="%s" rx="4" ry="10" fill="#8a5a3b"/>' % (x, y, x, y) for x, y in ((30, 110), (44, 120), (206, 116), (220, 124)))
    house_ = '<g transform="translate(194 70)"><path d="M-20 10 V-6 L0 -20 L20 -6 V10Z" fill="#fff"/><path d="M-24 -4 L0 -24 L24 -4" stroke="%s" stroke-width="4" fill="none"/></g>' % RED
    return frame("habitat", "#eaf6ee", reeds + pond + lily + frog + house_ + arrow(176, 90, 106, 160, GRAY, 3) + sun(40, 40, 12), "#bfe3c8", 200)

@scene("ingredient")
def _():
    board = '<rect x="20" y="150" width="200" height="40" rx="8" fill="#e8c98a"/>'
    carrot = '<g transform="translate(60 160) rotate(-70)"><path d="M-7 -20 h14 l-7 40z" fill="%s"/><path d="M0 -20 l-6 -10 M0 -20 l6 -10" stroke="%s" stroke-width="3"/></g>' % (ORANGE, GREEN)
    onion = '<ellipse cx="110" cy="150" rx="18" ry="20" fill="#f2e2c4"/><path d="M110 130 v-10" stroke="%s" stroke-width="3"/>' % GREEN
    potato = '<ellipse cx="156" cy="156" rx="22" ry="14" fill="#c9a77c"/><circle cx="150" cy="152" r="2" fill="#8a6a4a"/><circle cx="162" cy="160" r="2" fill="#8a6a4a"/>'
    spice = '<rect x="186" y="120" width="22" height="36" rx="4" fill="%s"/><rect x="186" y="114" width="22" height="8" rx="2" fill="%s"/>' % (RED, GRAY)
    pot_ = '<path d="M80 70 h80 v30 a20 20 0 0 1 -20 20 h-40 a20 20 0 0 1 -20 -20z" fill="%s"/><path d="M70 72 h100" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (GRAY, "#7c8799")
    return frame("ingredient", "#fff8ee", pot_ + '<path d="M100 60 q-6 -10 0 -18 M130 60 q-6 -10 0 -18" stroke="%s" stroke-width="3" fill="none" opacity=".5"/>' % GRAY + board + carrot + onion + potato + spice + text(120, 216, "+ + +", 16, GRAY), "#f2e2cf", 200)

@scene("inquiry")
def _():
    desk = '<rect x="110" y="140" width="130" height="66" fill="%s"/>' % BLUE + sign(140, 110, 80, 24, "INFO", "#fff", BLUE, 13, pole=False)
    staff = P(180, 140, 0.55, ORANGE, "smile")
    p = P(60, 214, 0.9, GREEN, "think", arms=[("R", -60, 26)])
    return frame("inquiry", "#eef6ff", staff + desk + p + bubble(70, 26, 50, 40, "?", "R", 26, WHITE, PURPLE), "#d6e6f5", 206)

@scene("remote")
def _():
    sea = '<rect x="0" y="120" width="240" height="120" fill="#6fb8e8"/>'
    island = '<ellipse cx="170" cy="150" rx="44" ry="14" fill="#e8d6a8"/>'
    h = house(166, 146, 0.4, "#fff", RED)
    town = '<g opacity=".5">' + "".join('<rect x="%s" y="%s" width="10" height="%s" fill="#9aa3b5"/>' % (x, 120 - hh, hh) for x, hh in ((6, 20), (18, 30), (30, 14), (42, 24))) + "</g>"
    return frame("remote", "#e6f2ff", sea + town + island + palm(196, 150, 0.4) + h + '<path d="M60 130 C100 150 120 140 150 150" stroke="#fff" stroke-width="2.5" stroke-dasharray="5 6" fill="none"/>' + '<path d="M20 170 q10 -6 20 0 M90 200 q10 -6 20 0" stroke="#fff" stroke-width="3" fill="none"/>' + sun(60, 50, 14))

@scene("brochure")
def _():
    br = ('<path d="M40 50 L100 40 L140 50 L200 40 V190 L140 200 L100 190 L40 200Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M100 40 V190 M140 50 V200" stroke="#c7cbe0" stroke-width="2"/>'
          '<path d="M44 120 L98 112 V188 L44 196Z" fill="#6fb8e8"/><path d="M104 118 L136 124 V196 L104 188Z" fill="#6fb8e8"/><path d="M144 124 L196 116 V186 L144 196Z" fill="#6fb8e8"/>')
    txt = text(70, 80, "TRAVEL", 11, BLUE, 900) + '<circle cx="170" cy="80" r="14" fill="%s"/>' % YELLOW
    return frame("brochure", "#eef6ff", br + txt + palm(70, 160, 0.4) + '<path d="M104 160 q8 -6 16 0 t16 0" stroke="#fff" stroke-width="2" fill="none"/>')

@scene("conservation")
def _():
    globe = '<circle cx="120" cy="106" r="54" fill="#6fb8e8"/><path d="M90 80 C104 70 112 90 104 104 C96 118 80 110 82 96Z M130 120 C146 112 160 128 150 142 C136 150 124 140 130 120Z M134 64 C150 62 160 76 152 88 C142 90 134 80 134 64Z" fill="#7cc47c"/>'
    hands = '<path d="M40 150 C50 190 100 200 120 190 C140 200 190 190 200 150 C190 170 150 180 120 170 C90 180 50 170 40 150Z" fill="%s"/>' % SKIN
    return frame("conservation", "#effaf1", globe + hands + sprout(120, 56, 0.6) + heart(200, 50, 0.8, RED), "#d4eed9", 210)

@scene("controversial")
def _():
    def thumb(x, y, up=True, c=GREEN):
        r = 0 if up else 180
        return '<g transform="translate(%s %s) rotate(%s)"><rect x="-10" y="-6" width="20" height="18" rx="5" fill="%s"/><rect x="-6" y="-22" width="9" height="18" rx="4.5" fill="%s"/></g>' % (x, y, r, SKIN, SKIN)
    left = P(50, 214, 0.6, GREEN, "happy") + P(90, 214, 0.55, GREEN, "happy") + thumb(50, 90) + thumb(90, 100)
    right = P(150, 214, 0.55, RED, "angry") + P(190, 214, 0.6, RED, "angry") + thumb(150, 100, False) + thumb(190, 90, False)
    pud = '<g transform="translate(120 50)"><path d="M-16 0 l4 -20 h24 l4 20z" fill="#ffd36b"/><path d="M-12 -20 h24 l-2 -6 h-20z" fill="#8a5a2b"/></g>'
    return frame("controversial", "#f6f4fb", '<path d="M120 70 V220" stroke="%s" stroke-width="3" stroke-dasharray="6 6"/>' % GRAY + left + right + pud + '<path d="M106 28 l-6 -6 M134 28 l6 -6" stroke="%s" stroke-width="3"/>' % RED, "#e2deee", 214)

@scene("hazardous")
def _():
    barrel = '<rect x="70" y="80" width="100" height="126" rx="10" fill="%s"/><path d="M70 110 h100 M70 176 h100" stroke="#e0a100" stroke-width="5"/>' % YELLOW
    sym = '<path d="M120 116 L148 166 H92Z" fill="%s"/>' % INK + text(120, 160, "!", 26, YELLOW, 900)
    goo = '<path d="M60 206 C60 190 90 196 100 206 C110 196 140 192 150 206Z" fill="#9fe07a"/>'
    return frame("hazardous", "#f4f6ee", barrel + sym + goo + cross(196, 50, 0.8) + '<path d="M90 70 q-6 -10 0 -18 M140 70 q-6 -10 0 -18" stroke="#9fe07a" stroke-width="3" fill="none"/>', "#dfe3d2", 206)

@scene("hostile")
def _():
    c = '<g transform="translate(120 206)"><path d="M-50 0 C-60 -50 -20 -70 0 -60 C20 -70 50 -50 40 0Z" fill="#f2a65a"/><path d="M40 -20 q30 -10 20 -50" stroke="#f2a65a" stroke-width="9" fill="none" stroke-linecap="round"/>' + "".join('<path d="M%s %s l%s -10" stroke="#f2a65a" stroke-width="5"/>' % (x, y, d) for x, y, d in ((-40, -40, -6), (-30, -56, -4), (20, -60, 4), (34, -46, 6))) + '</g>'
    head = '<g transform="translate(120 120)"><circle r="28" fill="#f2a65a"/><path d="M-22 -16 l2 -24 l14 14z M22 -16 l-2 -24 l-14 14z" fill="#f2a65a"/><path d="M-16 -4 l10 4 M16 -4 l-10 4" stroke="%s" stroke-width="3" stroke-linecap="round"/><circle cx="-10" cy="4" r="3" fill="%s"/><circle cx="10" cy="4" r="3" fill="%s"/><path d="M-6 16 l3 -4 l3 4 l3 -4 l3 4" stroke="%s" stroke-width="2" fill="none"/></g>' % (INK, INK, INK, INK)
    return frame("hostile", "#fff1ee", c + head + text(60, 60, "HISS", 18, RED, 900) + '<path d="M170 80 l12 -10 M176 96 l16 -4" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % RED, "#f3d4d0", 206)

@scene("inaccurate")
def _():
    t = "".join('<circle cx="100" cy="118" r="%s" fill="%s"/>' % (r, c) for r, c in ((60, RED), (46, WHITE), (32, RED), (18, WHITE), (7, RED)))
    darts = "".join('<g transform="translate(%s %s) rotate(-40)"><path d="M0 0 h30" stroke="%s" stroke-width="4"/><path d="M30 -6 l8 6 l-8 6z" fill="%s"/></g>' % (x, y, INK, BLUE) for x, y in ((196, 40), (30, 200), (190, 190)))
    return frame("inaccurate", "#f4f6fb", t + darts + cross(206, 110, 0.8) + text(50, 50, "miss", 16, GRAY, 900))

@scene("resistant")
def _():
    watch = '<rect x="96" y="20" width="48" height="200" rx="14" fill="%s"/><circle cx="120" cy="120" r="44" fill="%s"/><circle cx="120" cy="120" r="36" fill="#fff"/><path d="M120 120 V96 M120 120 L138 128" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (GRAY, INK, INK)
    drops = "".join('<path d="M%s %s q-6 10 0 13 q6 -3 0 -13z" fill="#4fa3ff"/>' % (x, y) for x, y in ((40, 70), (60, 120), (190, 80), (200, 140), (50, 180)))
    bounce = '<path d="M64 76 l14 -6 M76 126 l14 0 M178 86 l-14 -6 M188 146 l-14 0" stroke="#9fd3ff" stroke-width="3" stroke-linecap="round"/>'
    shield = '<path d="M196 180 l20 8 v14 c0 14 -10 22 -20 26 c-10 -4 -20 -12 -20 -26 v-14z" fill="%s"/>' % GREEN
    return frame("resistant", "#eef6ff", watch + drops + bounce + shield)

@scene("resort")
def _():
    sea = '<rect x="0" y="110" width="240" height="50" fill="#5ab8e0"/>'
    sand = '<rect x="0" y="160" width="240" height="80" fill="#f3dca8"/>'
    umb = '<path d="M150 200 V120" stroke="%s" stroke-width="4"/><path d="M110 124 a40 26 0 0 1 80 0z" fill="%s"/><path d="M130 124 a20 26 0 0 1 20 -26 a20 26 0 0 1 20 26" fill="#fff"/>' % (INK, RED)
    chair_ = '<path d="M90 200 L120 180 L170 186" stroke="%s" stroke-width="6" fill="none"/>' % BLUE
    return frame("resort", "#bfe6ff", sun(200, 46, 18) + sea + sand + palm(50, 200, 0.9) + umb + chair_ + '<path d="M20 130 q10 -6 20 0 M180 140 q10 -6 20 0" stroke="#fff" stroke-width="3" fill="none"/>')

@scene("subscription")
def _():
    box_ = '<rect x="40" y="90" width="90" height="70" rx="10" fill="%s"/><rect x="80" y="160" width="10" height="46" fill="#64748b"/><rect x="50" y="114" width="70" height="10" fill="#2c3157"/>' % BLUE
    mags = "".join('<rect x="%s" y="%s" width="44" height="56" rx="3" fill="%s" stroke="#fff" stroke-width="2" transform="rotate(%s %s %s)"/>' % (150 + i * 14, 40 + i * 36, c, -10 + i * 8, 172 + i * 14, 68 + i * 36) for i, c in enumerate((ORANGE, PINK, GREEN)))
    cal = calendar(60, 50, 0.7, False)
    return frame("subscription", "#f3f6fb", box_ + mags + cal + arrow(150, 120, 136, 120, GRAY, 3), "#dbe2ee", 206)

@scene("transform")
def _():
    cat_ = "".join('<circle cx="%s" cy="%s" r="9" fill="#7cc47c"/>' % (30 + i * 12, 170 - (i % 2) * 4) for i in range(5)) + '<circle cx="90" cy="164" r="10" fill="#5aa85a"/><circle cx="94" cy="160" r="2" fill="%s"/>' % INK
    bfly = '<g transform="translate(176 100)"><ellipse cx="-24" cy="-14" rx="24" ry="20" fill="%s"/><ellipse cx="24" cy="-14" rx="24" ry="20" fill="%s"/><ellipse cx="-18" cy="18" rx="16" ry="14" fill="%s"/><ellipse cx="18" cy="18" rx="16" ry="14" fill="%s"/><rect x="-4" y="-26" width="8" height="54" rx="4" fill="%s"/><path d="M-2 -26 l-8 -14 M2 -26 l8 -14" stroke="%s" stroke-width="2"/></g>' % (PURPLE, PURPLE, PINK, PINK, INK, INK)
    return frame("transform", "#f2faf0", cat_ + arrow(108, 150, 138, 130, GRAY, 5) + bfly + star(120, 60, 8), "#cfeccf", 186)

@scene("admission")
def _():
    gate = '<rect x="120" y="100" width="20" height="106" fill="%s"/><path d="M140 140 h70" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (GRAY, YELLOW)
    p, h, _ = person(66, 206, 0.85, BLUE, "happy", arms=[("R", 0, 30)], legs=True)
    tk = '<rect x="%s" y="%s" width="30" height="18" rx="3" fill="#fff4d6" stroke="#e8c96a" stroke-width="2"/>' % (f(h["R"][0]), f(h["R"][1] - 9))
    return frame("admission", "#f4f6fb", sign(70, 30, 100, 32, "ENTRANCE", GREEN, WHITE, 14, pole=False) + gate + p + tk + check(196, 90, 0.8), "#dbe2ee", 206)

@scene("browse")
def _():
    shelf = '<rect x="110" y="20" width="120" height="186" fill="#e9dcc4"/>' + "".join('<rect x="110" y="%s" width="120" height="6" fill="%s"/>' % (y, BROWN) for y in (76, 134, 192))
    books = "".join('<rect x="%s" y="%s" width="12" height="%s" fill="%s"/>' % (116 + i * 14, y - hh, hh, c) for y in (76, 134, 192) for i, (hh, c) in enumerate(((44, RED), (38, BLUE), (48, GREEN), (40, YELLOW), (44, PURPLE), (36, ORANGE), (46, TEAL), (40, PINK))))
    p = P(56, 214, 0.9, ORANGE, "smile", arms=[("R", -30, 34)])
    return frame("browse", "#fbf7ef", shelf + books + p + '<path d="M90 110 C110 90 130 100 150 80" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5" fill="none"/>' % GRAY, "#eee3cf", 206)

@scene("circulation")
def _():
    hrt = heart(120, 116, 3.0, RED)
    loop = '<ellipse cx="120" cy="120" rx="96" ry="80" fill="none" stroke="%s" stroke-width="6" stroke-dasharray="14 10"/>' % "#ff9a9a"
    return frame("circulation", "#fff2f2", loop + hrt + arrow(196, 70, 210, 96, RED, 5) + arrow(44, 170, 30, 144, BLUE, 5))

@scene("digestion")
def _():
    stomach = '<path d="M100 40 C100 70 70 80 70 120 C70 170 110 200 150 190 C190 180 196 140 176 110 C160 86 130 90 130 60 V40Z" fill="#ffb3c1"/>'
    food = '<circle cx="120" cy="140" r="9" fill="%s"/><circle cx="144" cy="150" r="7" fill="%s"/><rect x="104" y="160" width="16" height="10" rx="3" fill="%s"/>' % (ORANGE, GREEN, YELLOW)
    swirl = '<path d="M110 120 a20 20 0 1 1 30 18" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>'
    return frame("digestion", "#fff6f4", stomach + swirl + food + arrow(150, 196, 150, 224, GRAY, 4) + zzz(190, 60, PURPLE))

@scene("distract")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.95, BLUE, "smile")
    book_ = book(80, 176, 0.9, RED, -10)
    bf = '<g transform="translate(180 70) scale(.6)"><ellipse cx="-24" cy="-14" rx="24" ry="20" fill="%s"/><ellipse cx="24" cy="-14" rx="24" ry="20" fill="%s"/><ellipse cx="-18" cy="18" rx="16" ry="14" fill="%s"/><ellipse cx="18" cy="18" rx="16" ry="14" fill="%s"/><rect x="-4" y="-26" width="8" height="54" rx="4" fill="%s"/></g>' % (YELLOW, YELLOW, ORANGE, ORANGE, INK)
    gaze = '<path d="M%s %s L160 76" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5"/>' % (f(hx + 14), f(hy - 4), GRAY)
    return frame("distract", "#f2f6ff", p + book_ + gaze + bf + '<path d="M200 90 C220 110 196 130 214 150" stroke="%s" stroke-width="2" stroke-dasharray="3 5" fill="none"/>' % GRAY, "#d9e1f2", 214)

@scene("frustrated")
def _():
    door = '<rect x="130" y="30" width="96" height="176" rx="4" fill="#dfe6f0"/><rect x="140" y="110" width="8" height="30" rx="3" fill="%s"/>' % GRAY + sign(150, 52, 66, 26, "PULL", "#fff", RED, 13, pole=False)
    p, h, _ = person(80, 214, 0.95, ORANGE, "angry", arms=[("R", 0, 40)])
    steam = '<path d="M60 70 q-6 -10 0 -18 M100 70 q-6 -10 0 -18" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("frustrated", "#fff3ee", door + p + steam + arrow(126, 150, 150, 150, RED, 4) + text(40, 50, "#!", 18, RED, 900), "#f3dcc7", 206)

@scene("merge")
def _():
    roads = '<path d="M0 60 C80 60 100 120 140 120 H240" stroke="#9aa3b5" stroke-width="34" fill="none"/><path d="M0 180 C80 180 100 120 140 120" stroke="#9aa3b5" stroke-width="34" fill="none"/><path d="M150 120 H240" stroke="#fff" stroke-width="3" stroke-dasharray="12 10"/>'
    return frame("merge", "#eaf4e8", roads + car(40, 62, 0.5, RED) + car(40, 182, 0.5, BLUE) + car(196, 122, 0.55, PURPLE) + arrow(120, 160, 150, 140, GREEN, 4) + arrow(120, 82, 150, 102, GREEN, 4))

@scene("suspend")
def _():
    field = '<rect x="0" y="120" width="240" height="120" fill="#7cc47c"/><path d="M120 120 V240" stroke="#fff" stroke-width="3"/><circle cx="120" cy="180" r="30" fill="none" stroke="#fff" stroke-width="3"/>'
    pause = '<rect x="80" y="30" width="80" height="70" rx="12" fill="#fff"/><rect x="100" y="44" width="14" height="42" rx="3" fill="%s"/><rect x="126" y="44" width="14" height="42" rx="3" fill="%s"/>' % (INK, INK)
    return frame("suspend", "#e8f4ff", field + pause + '<g transform="translate(150 206)">' + cat(0, 0, 0.9, "#f2a65a") + "</g>" + '<circle cx="80" cy="190" r="9" fill="#fff" stroke="%s" stroke-width="2"/>' % INK)

@scene("transaction")
def _():
    a, h1, _ = person(50, 214, 0.85, BLUE, "smile", arms=[("R", -10, 34)])
    b, h2, _ = person(190, 214, 0.85, ORANGE, "smile", arms=[("L", 190, 34)])
    return frame("transaction", "#f3f7ff", a + b + bill(110, 100, 1.0, -10) + arrow(96, 120, 140, 120, GREEN, 4) + box(116, 140, 40, 34) + arrow(150, 186, 100, 186, ORANGE, 4), "#d9e1f2", 214)

@scene("violation")
def _():
    p, h, _ = person(80, 214, 0.95, "#3b3f55", "angry", arms=[("R", -60, 36)])
    card = '<rect x="%s" y="%s" width="30" height="42" rx="4" fill="%s" transform="rotate(10 %s %s)"/>' % (f(h["R"][0] - 6), f(h["R"][1] - 40), RED, f(h["R"][0]), f(h["R"][1] - 20))
    pud = '<g transform="translate(180 190)"><path d="M-16 0 l4 -20 h24 l4 20z" fill="#ffd36b"/><path d="M-12 -20 h24 l-2 -6 h-20z" fill="#8a5a2b"/></g>' + '<rect x="160" y="196" width="40" height="12" rx="3" fill="#fff"/>' + text(180, 206, "YOSHI", 8, INK, 900)
    return frame("violation", "#fff1f1", p + card + pud + text(180, 140, "!", 26, RED, 900) + cross(206, 60, 0.8), "#f3d4d4", 214)

# ---------- 421〜480語目 ----------
def crown(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-20 10 l-4 -24 l12 10 l12 -18 l12 18 l12 -10 l-4 24z" fill="%s"/><circle cx="0" cy="-12" r="3" fill="%s"/></g>' % (x, y, s, YELLOW, RED)
def pill_bottle(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-16" y="-20" width="32" height="44" rx="5" fill="#ffb84d"/><rect x="-18" y="-30" width="36" height="12" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-12" y="-6" width="24" height="16" fill="#fff"/></g>' % (x, y, s)

@scene("accusation")
def _():
    a, h, _ = person(56, 214, 0.9, GRAY, "angry", arms=[("R", -10, 44)])
    b, h2, (bx, by, br) = person(180, 214, 0.9, ORANGE, "worried")
    choc = '<circle cx="%s" cy="%s" r="5" fill="#7a4f2f"/><circle cx="%s" cy="%s" r="3" fill="#7a4f2f"/>' % (f(bx - 10), f(by + 10), f(bx + 8), f(by + 12))
    return frame("accusation", "#fff4ee", a + b + choc + text(120, 70, "YOU!", 22, RED, 900) + '<path d="M%s %s l8 -4 M%s %s l8 4" stroke="%s" stroke-width="3"/>' % (f(h["R"][0] + 10), f(h["R"][1] - 6), f(h["R"][0] + 10), f(h["R"][1] + 6), RED), "#f3dcc7", 214)

@scene("breakthrough")
def _():
    wall = "".join('<rect x="%s" y="%s" width="40" height="22" fill="#c97b5a" stroke="#a8604a" stroke-width="2"/>' % (110 + (r % 2) * 20 + c * 40 - 20, 20 + r * 24, ) for r in range(8) for c in range(3))
    hole = '<path d="M120 80 L150 70 L170 100 L180 150 L150 170 L120 160 L110 120Z" fill="#fff8d6"/>'
    bricks = "".join('<rect x="%s" y="%s" width="20" height="12" fill="#c97b5a" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((196, 60, 30), (210, 120, -20), (190, 170, 50)))
    p = '<g transform="rotate(-12 110 206)">' + P(110, 206, 0.8, BLUE, "happy", arms=[("R", -20, 40)], legs=True) + "</g>"
    return frame("breakthrough", "#fff8e8", wall + hole + bricks + p + star(150, 110, 12) + bulb(50, 50, 0.8), "#efe3c8", 206)

@scene("coverage")
def _():
    p = P(120, 214, 0.85, BLUE, "surprised")
    cam = '<g transform="translate(40 120)"><rect x="-20" y="-14" width="40" height="28" rx="4" fill="%s"/><circle cx="0" cy="0" r="9" fill="#9fd3ff"/><rect x="-8" y="-20" width="16" height="7" rx="2" fill="%s"/></g>' % (INK, INK)
    mics = "".join('<g transform="translate(%s %s) rotate(%s)"><rect x="-4" y="0" width="8" height="34" rx="3" fill="%s"/><ellipse cx="0" cy="0" rx="9" ry="11" fill="%s"/></g>' % (x, y, r, GRAY, INK) for x, y, r in ((80, 140, -40), (170, 140, 40), (200, 120, 60)))
    flash = '<path d="M30 70 l10 10 M50 60 v14 M60 74 l-8 8" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % YELLOW
    return frame("coverage", "#f2f5fb", p + cam + mics + flash + text(170, 60, "NEWS", 18, RED, 900), "#d9dfec", 214)

@scene("diagnose")
def _():
    doc, h, (hx, hy, hr) = person(70, 214, 0.95, WHITE, "think", arms=[("R", -10, 34)])
    steth = '<path d="M%s %s C%s %s %s %s %s %s" stroke="%s" stroke-width="3" fill="none"/><circle cx="%s" cy="%s" r="6" fill="%s"/>' % (f(hx - 12), f(hy + 26), f(hx - 14), f(hy + 60), f(h["R"][0]), f(h["R"][1] + 20), f(h["R"][0]), f(h["R"][1]), GRAY, f(h["R"][0] + 6), f(h["R"][1]), GRAY)
    chart = '<rect x="140" y="50" width="80" height="100" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M150 110 l14 0 l8 -20 l10 36 l8 -16 h22" stroke="%s" stroke-width="3" fill="none"/>' % RED + '<path d="M152 70 h56" stroke="#dde3ee" stroke-width="4"/>'
    return frame("diagnose", "#effaf8", doc + steth + chart + '<path d="M66 150 v20 M56 160 h20" stroke="%s" stroke-width="5"/>' % RED, "#cfebe6", 214)

@scene("downturn")
def _():
    axes = '<path d="M30 30 V200 H220" stroke="%s" stroke-width="4" fill="none"/>' % INK
    line = '<path d="M40 80 L80 60 L110 90 L150 120 L180 160 L210 186" stroke="%s" stroke-width="6" fill="none" stroke-linejoin="round"/>' % RED + arrow(180, 160, 212, 188, RED, 6)
    return frame("downturn", "#fff4f4", axes + line + cloud(170, 50, 0.7, "#c3ccdc"))

@scene("epidemic")
def _():
    def germ(x, y, s=1):
        sp = "".join('<path d="M0 0 L%s %s" stroke="%s" stroke-width="3"/><circle cx="%s" cy="%s" r="3" fill="%s"/>' % (f(16 * math.cos(math.radians(a))), f(16 * math.sin(math.radians(a))), GREEN, f(16 * math.cos(math.radians(a))), f(16 * math.sin(math.radians(a))), GREEN) for a in range(0, 360, 45))
        return '<g transform="translate(%s %s) scale(%s)">%s<circle r="10" fill="#7cc47c"/></g>' % (x, y, s, sp)
    ppl = "".join(P(x, 214, 0.5, c, "sleep") for x, c in ((30, BLUE), (80, ORANGE), (130, PINK), (180, PURPLE), (222, GREEN)))
    germs = germ(60, 60, 1) + germ(130, 40, 0.8) + germ(190, 70, 1.1) + germ(100, 100, 0.6)
    return frame("epidemic", "#f2faf2", germs + ppl + '<path d="M50 80 C80 120 150 60 200 100" stroke="%s" stroke-width="2" stroke-dasharray="4 6" fill="none"/>' % GRAY, "#d4eed9", 214)

@scene("evacuate")
def _():
    bld = '<rect x="20" y="40" width="110" height="166" fill="#dfe6f0"/>' + "".join('<rect x="%s" y="%s" width="20" height="20" fill="#fff"/>' % (34 + c * 32, 56 + r * 34) for c in range(3) for r in range(3)) + '<rect x="56" y="160" width="38" height="46" fill="#9aa3b5"/>'
    smoke = '<g fill="#9aa3b5" opacity=".7"><circle cx="60" cy="30" r="14"/><circle cx="84" cy="22" r="16"/></g>'
    exit_ = '<rect x="160" y="50" width="70" height="30" rx="4" fill="%s"/>' % GREEN + text(195, 71, "EXIT", 15, WHITE, 900)
    ppl = P(150, 206, 0.5, BLUE, "scared", legs=True) + P(186, 206, 0.5, ORANGE, "scared", legs=True) + P(218, 206, 0.5, PINK, "scared", legs=True)
    return frame("evacuate", "#f2f5fb", smoke + bld + exit_ + ppl + arrow(150, 120, 220, 120, GREEN, 5), "#d9dfec", 206)

@scene("hesitant")
def _():
    p, h, _ = person(70, 214, 0.95, BLUE, "worried", arms=[("R", -10, 22)])
    ice = '<g transform="translate(176 150)"><path d="M-14 10 L0 50 L14 10Z" fill="#e8b85a"/><circle cx="0" cy="0" r="18" fill="#7cd67c"/><circle cx="-6" cy="-4" r="3" fill="#3a8a3a"/><circle cx="6" cy="4" r="2.5" fill="#3a8a3a"/></g>'
    return frame("hesitant", "#f2fbf2", p + ice + text(130, 100, "…?", 22, GRAY, 900) + '<path d="M120 140 h20" stroke="%s" stroke-width="3" stroke-dasharray="3 4"/>' % GRAY, "#d4eed9", 214)

@scene("hygiene")
def _():
    hands = '<g transform="translate(120 130)"><rect x="-40" y="-20" width="36" height="46" rx="16" fill="%s"/><rect x="4" y="-20" width="36" height="46" rx="16" fill="%s"/></g>' % (SKIN, SKIN)
    bub = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" stroke="#9fd3ff" stroke-width="2"/>' % (x, y, r) for x, y, r in ((90, 110, 10), (110, 100, 8), (140, 104, 12), (160, 120, 8), (120, 160, 9), (80, 150, 7), (170, 150, 10)))
    water = '<path d="M120 20 V60" stroke="#7cc4ff" stroke-width="10" stroke-linecap="round"/><path d="M100 20 h40" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % GRAY
    soap = '<rect x="180" y="186" width="40" height="22" rx="8" fill="%s"/>' % PINK
    return frame("hygiene", "#eef8ff", water + hands + bub + soap + star(40, 60, 8, "#9fd3ff"), "#d6e8f5", 210)

@scene("incentive")
def _():
    p = P(70, 214, 0.9, ORANGE, "love", legs=True)
    stick = '<path d="M90 120 L200 60" stroke="%s" stroke-width="5" stroke-linecap="round"/><path d="M200 60 V110" stroke="%s" stroke-width="2"/>' % (BROWN, INK)
    pud = '<g transform="translate(200 132)"><path d="M-16 0 l4 -20 h24 l4 20z" fill="#ffd36b"/><path d="M-12 -20 h24 l-2 -6 h-20z" fill="#8a5a2b"/></g>'
    return frame("incentive", "#fff6ea", stick + pud + p + motion(30, 160, 3, GRAY, -18, 10) + text(200, 40, "FREE", 13, RED, 900), "#f2dfc4", 206)

@scene("immigrate")
def _():
    plane = '<g transform="translate(70 50) rotate(-10)"><path d="M-30 4 L30 -6 L24 0 L30 8 L18 6 L8 18 L8 4 L-12 6 Z" fill="%s"/></g>' % BLUE
    path = '<path d="M20 80 C60 40 120 60 160 100" stroke="%s" stroke-width="3" stroke-dasharray="6 6" fill="none"/>' % GRAY
    p = P(170, 206, 0.8, GREEN, "happy", legs=True)
    suit = '<rect x="196" y="170" width="34" height="28" rx="5" fill="%s"/><rect x="205" y="162" width="16" height="10" rx="3" fill="none" stroke="%s" stroke-width="3"/>' % (ORANGE, INK)
    newhome = house(60, 206, 0.7, "#fff", RED) + '<rect x="90" y="90" width="4" height="60" fill="%s"/><path d="M94 90 h24 l-6 8 l6 8 h-24z" fill="%s"/>' % (INK, YELLOW)
    return frame("immigrate", "#eef6ff", plane + path + newhome + p + suit, "#d6e6f5", 206)

@scene("neglect")
def _():
    pile = "".join('<rect x="%s" y="%s" width="90" height="14" rx="2" fill="%s" stroke="#c7cbe0" stroke-width="2"/>' % (60 + (i % 2) * 6, 190 - i * 15, "#fff" if i % 2 else "#f1ede4") for i in range(8))
    web = '<path d="M60 70 L110 110 M60 70 L80 120 M60 70 L120 80 M70 84 Q86 90 96 98 Q90 104 80 104 M78 76 Q96 80 106 92" stroke="#c7cbe0" stroke-width="2" fill="none"/>'
    dust = '<g fill="#c7cbe0"><circle cx="90" cy="68" r="3"/><circle cx="130" cy="74" r="2.5"/></g>'
    p = '<g transform="translate(190 206)"><ellipse cx="0" cy="-10" rx="34" ry="12" fill="%s"/><circle cx="-30" cy="-18" r="12" fill="%s"/></g>' % (BLUE, SKIN) + zzz(190, 160)
    return frame("neglect", "#f4f1ea", pile + web + dust + p, "#e2ddd0", 206)

@scene("prescribe")
def _():
    pad = '<rect x="40" y="40" width="110" height="150" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(66, 76, "Rx", 24, BLUE, 900) + '<path d="M58 100 h74 M58 120 h60 M58 140 h70" stroke="#dde3ee" stroke-width="5" stroke-linecap="round"/>'
    pen = '<g transform="translate(150 150) rotate(30)"><rect x="-5" y="-40" width="10" height="46" rx="3" fill="%s"/><path d="M-5 6 l5 10 l5 -10z" fill="%s"/></g>' % (INK, GRAY)
    pills = '<g transform="translate(190 186)"><rect x="-14" y="-6" width="28" height="12" rx="6" fill="%s"/><rect x="0" y="-6" width="14" height="12" rx="6" fill="#fff"/></g>' % RED
    return frame("prescribe", "#eef8f6", pad + pen + pill_bottle(196, 100, 1.2) + pills, "#cfebe6", 210)

@scene("unearth")
def _():
    ground = '<rect x="0" y="130" width="240" height="110" fill="#a8826a"/><path d="M60 130 C80 160 160 160 180 130" fill="#7a5c48"/>'
    chest = '<g transform="translate(120 130)"><rect x="-30" y="-24" width="60" height="34" rx="4" fill="%s"/><path d="M-30 -24 a30 14 0 0 1 60 0" fill="#7a4f2f"/><rect x="-6" y="-16" width="12" height="12" rx="2" fill="%s"/></g>' % (BROWN, YELLOW)
    shovel = '<g transform="translate(196 100) rotate(30)"><rect x="-3" y="-60" width="6" height="70" fill="%s"/><path d="M-12 10 h24 l-4 24 h-16z" fill="%s"/></g>' % (BROWN, GRAY)
    return frame("unearth", "#eaf4ff", ground + chest + shovel + star(90, 90, 10) + star(150, 80, 8) + '<circle cx="40" cy="120" r="6" fill="#7a5c48"/><circle cx="210" cy="126" r="5" fill="#7a5c48"/>')

@scene("alliance")
def _():
    hands = "".join('<rect x="%s" y="%s" width="64" height="24" rx="12" fill="%s"/>' % (88 + dx, 92 + i * 22, c) for i, (dx, c) in enumerate(((-6, SKIN), (6, "#e8b48d"), (-4, "#f6c9a4"), (8, SKIN))))
    arms = '<path d="M20 110 L90 104 M220 130 L150 126 M20 150 L90 148 M220 170 L152 170" stroke-width="16" stroke-linecap="round" stroke="%s"/>' % BLUE
    return frame("alliance", "#f3f7ff", arms + hands + star(120, 56, 14) + text(120, 220, "TEAM", 16, BLUE, 900))

@scene("dilemma")
def _():
    path = '<path d="M120 240 V150 L40 60 M120 150 L200 60" stroke="#e2d8c6" stroke-width="28" fill="none" stroke-linejoin="round"/>'
    dump = '<g transform="translate(40 50)"><path d="M-20 6 C-20 -16 20 -16 20 6Z" fill="#fff" stroke="#e2e8f0" stroke-width="2"/><path d="M-10 -6 q4 4 8 0 q4 4 8 0" stroke="#e2e8f0" stroke-width="2" fill="none"/></g>'
    friend = P(200, 70, 0.4, ORANGE, "happy")
    p = P(120, 214, 0.7, BLUE, "worried")
    return frame("dilemma", "#f6f4ee", path + dump + friend + p + text(80, 130, "?", 26, PURPLE, 900) + text(160, 130, "?", 26, PURPLE, 900))

@scene("overstate")
def _():
    p, h, _ = person(120, 214, 0.9, TEAL, "proud", arms=[("L", 180, 60), ("R", 0, 60)])
    fish_ = '<g transform="translate(120 70)"><ellipse cx="0" cy="0" rx="8" ry="4" fill="%s"/><path d="M-7 0 l-5 -4 v8z" fill="%s"/></g>' % (ORANGE, ORANGE)
    dash = '<path d="M%s %s V60 M%s %s V60" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % (f(h["L"][0]), f(h["L"][1]), f(h["R"][0]), f(h["R"][1]), GRAY)
    return frame("overstate", "#eef7f6", p + dash + fish_ + arrow(120, 90, 120, 76, GRAY, 3) + text(60, 50, "BIG!", 16, RED, 900) + text(184, 50, "tiny", 13, GRAY), "#cbe9e4", 214)

@scene("prosper")
def _():
    shop = '<rect x="30" y="80" width="130" height="126" fill="#ffe2b8"/><path d="M24 80 h142 l-10 -30 h-122z" fill="%s"/><path d="M34 80 q12 12 24 0 q12 12 24 0 q12 12 24 0 q12 12 24 0 q12 12 24 0" fill="#fff"/><rect x="60" y="130" width="70" height="50" fill="#bfe3ff"/>' % RED
    ppl = P(180, 214, 0.45, BLUE, "happy") + P(206, 214, 0.45, GREEN, "happy") + P(230, 214, 0.45, PINK, "happy")
    coins = coin(184, 90, 0.6) + coin(206, 60, 0.6) + coin(222, 100, 0.5)
    return frame("prosper", "#fffaea", shop + ppl + coins + arrow(184, 150, 214, 40, GREEN, 5) + star(100, 30, 9), "#f3e7b9", 206)

@scene("reign")
def _():
    throne = '<rect x="70" y="60" width="100" height="146" rx="12" fill="%s"/><rect x="60" y="140" width="120" height="30" rx="8" fill="#b02f3f"/><rect x="60" y="170" width="20" height="36" fill="#b02f3f"/><rect x="160" y="170" width="20" height="36" fill="#b02f3f"/>' % RED
    c = cat(110, 146, 1.4, "#f2a65a")
    return frame("reign", "#fbf3ff", throne + c + crown(136, 74, 0.9) + star(40, 50, 9) + star(206, 50, 9), "#ead9f5", 206)

@scene("residential")
def _():
    hs = house(50, 206, 0.6, "#fff", RED) + house(120, 206, 0.7, "#fff8e6", BLUE) + house(192, 206, 0.6, "#fff", GREEN)
    return frame("residential", "#eef7ff", tree(14, 206, 0.5) + tree(226, 206, 0.5) + hs + sun(200, 40, 14) + cloud(70, 40, 0.7), "#cfe6c8", 206)

@scene("distinguish")
def _():
    j1 = '<g transform="translate(70 150)"><rect x="-30" y="-50" width="60" height="80" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="-26" y="-60" width="52" height="14" rx="4" fill="%s"/><path d="M-24 0 h48 v26 h-48z" fill="#f1f1f1"/></g>' % BLUE + text(70, 140, "?", 18, GRAY, 900)
    j2 = '<g transform="translate(170 150)"><rect x="-30" y="-50" width="60" height="80" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="-26" y="-60" width="52" height="14" rx="4" fill="%s"/><path d="M-24 0 h48 v26 h-48z" fill="#f1f1f1"/></g>' % PINK + text(170, 140, "?", 18, GRAY, 900)
    return frame("distinguish", "#f4f6fb", j1 + j2 + magnifier(124, 60, 1.3) + text(70, 214, "SALT", 12, BLUE, 900) + text(170, 214, "SUGAR", 12, PINK, 900), "#dde3ee", 200)

@scene("exotic")
def _():
    fruit = '<g transform="translate(110 130)"><ellipse cx="0" cy="0" rx="50" ry="60" fill="#ff5fa0"/>' + "".join('<path d="M%s %s q10 -14 22 -14 q-10 6 -14 18z" fill="#7cd67c"/>' % (f(46 * math.cos(math.radians(a)) - 6), f(56 * math.sin(math.radians(a)))) for a in range(-150, 210, 45)) + "</g>"
    p = P(206, 214, 0.5, ORANGE, "surprised")
    return frame("exotic", "#fff3f8", palm(30, 200, 0.6) + fruit + p + text(196, 60, "?!", 20, PURPLE, 900), "#f8d6e5", 206)

@scene("modify")
def _():
    bike = '<g transform="translate(110 160)"><circle cx="-46" cy="20" r="26" fill="none" stroke="%s" stroke-width="5"/><circle cx="46" cy="20" r="26" fill="none" stroke="%s" stroke-width="5"/><path d="M-46 20 L-10 -14 H30 L46 20 M-10 -14 L0 20 L30 -14 M30 -14 L24 -34 h14" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/><path d="M-14 -20 h14" stroke="%s" stroke-width="6" stroke-linecap="round"/></g>' % (INK, INK, BLUE, INK)
    holder = '<g transform="translate(150 110)"><rect x="-10" y="-14" width="20" height="18" rx="3" fill="none" stroke="%s" stroke-width="3"/><path d="M-12 -12 l4 -16 h16 l4 16" fill="#ffd36b"/></g>' % RED
    wrench = '<g transform="translate(50 60) rotate(-40)"><rect x="-4" y="-26" width="8" height="40" rx="3" fill="%s"/><path d="M-12 -30 a12 12 0 1 1 24 0 l-6 0 l0 -8 l-12 0 l0 8z" fill="%s"/></g>' % (GRAY, GRAY)
    return frame("modify", "#f4f6fb", bike + holder + wrench + text(160, 72, "+", 26, GREEN, 900) + star(196, 90, 8), "#dde3ee", 206)

@scene("oversee")
def _():
    fridge = '<rect x="150" y="80" width="80" height="126" rx="6" fill="#dfe6f0"/><path d="M150 130 h80" stroke="#b9c3d3" stroke-width="3"/>'
    c = '<g transform="translate(184 80) scale(-1 1)">' + cat(0, 0, 0.9, "#f2a65a") + "</g>"
    p = P(70, 214, 0.9, ORANGE, "worried", arms=[("R", 10, 30)])
    pan = '<g transform="translate(112 170)"><ellipse cx="0" cy="0" rx="22" ry="6" fill="%s"/><path d="M20 0 h20" stroke="%s" stroke-width="5"/></g>' % (INK, INK)
    gaze = '<path d="M160 50 L110 150" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5"/>' % GRAY
    return frame("oversee", "#f6f3ee", fridge + c + gaze + p + pan, "#e3ddd2", 206)

@scene("substitute")
def _():
    a = P(60, 206, 0.8, BLUE, "sad", legs=True)
    b = P(180, 206, 0.8, ORANGE, "happy", legs=True)
    board = '<rect x="90" y="30" width="60" height="40" rx="6" fill="%s"/>' % INK + text(120, 48, "OUT 7", 10, RED, 900) + text(120, 63, "IN 12", 10, GREEN, 900)
    return frame("substitute", "#effaf1", board + a + b + arrow(90, 110, 30, 110, RED, 5) + arrow(150, 110, 210, 110, GREEN, 5) + '<path d="M120 80 V200" stroke="#fff" stroke-width="4"/>', "#a8dca0", 206)

@scene("migration")
def _():
    birds = "".join('<path d="M%s %s q8 -8 16 0 q8 -8 16 0" stroke="%s" stroke-width="3.5" fill="none" stroke-linecap="round"/>' % (x, y, INK) for x, y in ((150, 60), (128, 76), (106, 92), (84, 108), (172, 76), (194, 92), (216, 108)))
    return frame("migration", "#fde9d2", sun(60, 170, 30) + '<rect x="0" y="190" width="240" height="50" fill="#e9b97a"/>' + birds + arrow(100, 40, 200, 30, GRAY, 4))

@scene("misleading")
def _():
    sign1 = '<rect x="114" y="60" width="8" height="146" fill="#64748b"/><path d="M40 60 h90 l14 14 l-14 14 h-90z" fill="%s"/>' % YELLOW + text(88, 80, "CAKE", 15, INK, 900)
    cake = '<g transform="translate(200 170)"><rect x="-24" y="-20" width="48" height="30" rx="4" fill="#ffd1e0"/><path d="M-24 -20 h48" stroke="#fff" stroke-width="5"/><circle cx="0" cy="-26" r="5" fill="%s"/></g>' % RED
    wall = '<rect x="10" y="120" width="50" height="86" fill="#c7ccd9"/>'
    return frame("misleading", "#f6f3ee", wall + sign1 + cake + arrow(170, 60, 200, 130, GREEN, 4) + cross(30, 100, 0.8), "#e3ddd2", 206)

@scene("passionate")
def _():
    p, h, _ = person(110, 214, 1.0, RED, "happy", arms=[("L", 220, 34), ("R", -40, 34)])
    fire = flame(40, 214, 1.0) + flame(200, 214, 1.1)
    return frame("passionate", "#fff1ea", fire + p + heart(110, 40, 1.2, RED) + text(190, 80, "!!", 24, RED, 900), "#f6d3c6", 214)

@scene("patent")
def _():
    doc = '<rect x="40" y="40" width="130" height="170" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(105, 72, "PATENT", 18, BLUE, 900) + '<path d="M58 130 h94 M58 150 h80 M58 170 h90" stroke="#dde3ee" stroke-width="5" stroke-linecap="round"/>'
    seal = '<circle cx="150" cy="190" r="20" fill="%s"/><circle cx="150" cy="190" r="12" fill="none" stroke="#fff" stroke-width="2"/>' % RED
    return frame("patent", "#f4f6fb", doc + bulb(105, 104, 0.7) + seal + '<rect x="186" y="60" width="40" height="22" rx="10" fill="#d6c8ff"/>' + text(206, 110, "No.1", 13, GRAY, 900))

@scene("perch")
def _():
    branch = '<path d="M0 150 C60 140 120 150 240 130" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="60" cy="134" rx="14" ry="7" fill="%s"/><ellipse cx="190" cy="124" rx="14" ry="7" fill="%s"/>' % (BROWN, GREEN, GREEN)
    return frame("perch", "#eaf6ff", branch + bird(120, 128, 1.6, "#4fb3ff") + '<path d="M112 144 v8 M122 144 v8" stroke="%s" stroke-width="3"/>' % ORANGE + sun(200, 40, 14))

# ---------- 481〜540語目 ----------
def cone(x, y, s=1, c=PINK):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-12 6 L0 40 L12 6Z" fill="#e8b85a"/><circle cx="0" cy="0" r="14" fill="%s"/></g>' % (x, y, s, c)

@scene("array")
def _():
    cols = (PINK, "#7cd67c", YELLOW, "#c9a3ff", "#ffb07c", "#9fd3ff", RED, "#f2e2c4")
    ices = "".join(cone(36 + c * 34, 70 + r * 62, 0.75, cols[(r * 6 + c) % len(cols)]) for r in range(3) for c in range(6))
    p = P(206, 232, 0.4, ORANGE, "surprised")
    return frame("array", "#fff8f0", ices + p)

@scene("aspire")
def _():
    ladder = '<path d="M90 206 L130 40 M130 206 L170 40" stroke="%s" stroke-width="6"/>' % BROWN + "".join('<path d="M%s %s h40" stroke="%s" stroke-width="5"/>' % (f(90 + (206 - y) * 40 / 166), y, BROWN) for y in range(190, 50, -26))
    p = P(112, 170, 0.5, BLUE, "happy", arms=[("R", -70, 26)])
    return frame("aspire", "#1f2a50", '<circle cx="40" cy="40" r="2" fill="#fff"/><circle cx="210" cy="80" r="2" fill="#fff"/><circle cx="60" cy="120" r="2" fill="#fff"/>' + ladder + p + star(180, 30, 22, YELLOW) + '<circle cx="180" cy="30" r="34" fill="%s" opacity=".15"/>' % YELLOW, "#2c3a6a", 206)

@scene("boast")
def _():
    p, h, (hx, hy, hr) = person(84, 214, 1.0, ORANGE, "proud", arms=[("R", -20, 30), ("L", 120, 20)])
    bowl = '<path d="M150 150 h76 a38 30 0 0 1 -76 0z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><ellipse cx="188" cy="150" rx="38" ry="7" fill="#f1ede4"/>'
    return frame("boast", "#fff6ea", p + bowl + bubble(120, 30, 104, 40, "I did it!", "L", 16) + star(150, 112, 8) + star(220, 120, 7) + text(188, 196, "EMPTY", 11, GRAY, 900), "#f2dfc4", 214)

@scene("furnished")
def _():
    sofa = '<rect x="20" y="150" width="110" height="34" rx="10" fill="%s"/><rect x="28" y="124" width="94" height="30" rx="10" fill="#9b84ff"/><rect x="14" y="140" width="18" height="44" rx="8" fill="%s"/><rect x="118" y="140" width="18" height="44" rx="8" fill="%s"/>' % (PURPLE, PURPLE, PURPLE)
    lamp = '<path d="M180 190 V100" stroke="%s" stroke-width="4"/><path d="M160 100 h40 l-8 -26 h-24z" fill="%s"/><ellipse cx="180" cy="192" rx="16" ry="5" fill="%s"/>' % (INK, YELLOW, INK)
    table = '<rect x="150" y="160" width="60" height="8" rx="3" fill="%s"/><rect x="156" y="168" width="6" height="22" fill="%s"/><rect x="198" y="168" width="6" height="22" fill="%s"/>' % (BROWN, BROWN, BROWN)
    pic = '<rect x="40" y="40" width="70" height="50" fill="#fff" stroke="%s" stroke-width="4"/><path d="M48 84 l20 -24 l14 14 l10 -10 l14 20z" fill="%s"/>' % (BROWN, GREEN)
    return frame("furnished", "#fbf6ee", pic + sofa + table + lamp + '<rect x="0" y="190" width="240" height="50" fill="#e8d6c0"/>' + '<ellipse cx="90" cy="214" rx="70" ry="12" fill="%s"/>' % "#d4bfa4")

@scene("probability")
def _():
    def die(x, y, r, n):
        pips = {1: [(0, 0)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
        return '<g transform="translate(%s %s) rotate(%s)"><rect x="-30" y="-30" width="60" height="60" rx="12" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>%s</g>' % (x, y, r, "".join('<circle cx="%s" cy="%s" r="5.5" fill="%s"/>' % (dx * 16, dy * 16, INK if n != 1 else RED) for dx, dy in pips))
    return frame("probability", "#f4f6fb", die(80, 120, -12, 5) + die(160, 140, 10, 3) + text(120, 60, "1 / 6", 26, BLUE, 900) + text(120, 210, "%", 30, ORANGE, 900))

@scene("collaborate")
def _():
    a, h1, _ = person(50, 214, 0.85, BLUE, "happy", arms=[("R", -20, 40)])
    b, h2, _ = person(190, 214, 0.85, ORANGE, "happy", arms=[("L", 200, 40)])
    board = '<rect x="78" y="108" width="84" height="12" rx="4" fill="%s"/>' % BROWN
    cake = '<rect x="92" y="78" width="56" height="30" rx="4" fill="#ffd1e0"/><path d="M92 78 h56" stroke="#fff" stroke-width="5"/><circle cx="120" cy="70" r="6" fill="%s"/>' % RED
    return frame("collaborate", "#fff4f8", a + b + board + cake + heart(120, 40, 0.7, PINK) + text(120, 160, "+", 22, GREEN, 900), "#f8d6e5", 214)

@scene("dent")
def _():
    c = '<g transform="translate(120 150) scale(2.6)"><path d="M-34 8 V-4 L-24 -20 H18 L30 -4 H36 V8 Z" fill="%s"/><path d="M-20 -16 H-4 V-6 H-27 Z M0 -16 H16 L24 -6 H0 Z" fill="#dbeafe"/><circle cx="-20" cy="10" r="8" fill="%s"/><circle cx="20" cy="10" r="8" fill="%s"/></g>' % (BLUE, INK, INK)
    dent_ = '<path d="M120 150 C110 150 106 160 114 166 C120 170 130 166 130 158 C130 152 126 150 120 150Z" fill="#3c63d6"/><path d="M110 152 l-8 -6 M132 152 l8 -6 M110 168 l-6 6 M130 168 l6 6" stroke="#fff" stroke-width="2"/>'
    return frame("dent", "#f2f5fb", c + dent_ + magnifier(190, 80, 1.0) + text(60, 70, "?", 26, GRAY, 900), "#d9dfec", 186)

@scene("erode")
def _():
    sand = '<rect x="0" y="150" width="240" height="90" fill="#f3dca8"/>'
    castle = '<path d="M60 150 V110 h14 v-10 h10 v10 h12 v-10 h10 v10 h14 V150Z" fill="#e8c98a"/><path d="M110 150 V126 h10 v8 h10 v-8 h10 V150Z" fill="#e8c98a"/><path d="M108 150 C114 140 124 146 130 150" fill="#f3dca8"/>'
    wave = '<path d="M140 150 C160 120 200 120 240 130 V160 H140Z" fill="#6fb8e8"/><path d="M150 140 q10 -10 20 0 q10 -10 20 0" stroke="#fff" stroke-width="3" fill="none"/>'
    return frame("erode", "#e6f4ff", sand + castle + wave + arrow(200, 100, 160, 120, BLUE, 4) + '<g fill="#e8c98a"><circle cx="134" cy="156" r="4"/><circle cx="146" cy="162" r="3"/></g>' + sun(40, 40, 14))

@scene("faulty")
def _():
    alarm = '<g transform="translate(110 130) rotate(-8)"><circle r="54" fill="%s"/><circle r="44" fill="#fff"/><path d="M0 0 v-26 M0 0 l-20 14" stroke="%s" stroke-width="5" stroke-linecap="round"/><circle cx="-38" cy="-46" r="14" fill="%s"/><path d="M-34 48 l-8 14 M34 48 l8 14" stroke="%s" stroke-width="6" stroke-linecap="round"/></g>' % (RED, INK, RED, INK)
    spring = '<path d="M150 80 l10 -10 l-10 -6 l10 -10 l-10 -6 l10 -10" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    bell = '<circle cx="186" cy="150" r="14" fill="%s"/>' % RED
    return frame("faulty", "#f6f6f6", alarm + spring + bell + text(70, 210, "??:??", 16, GRAY, 900) + cross(200, 50, 0.7), "#e3e3e3", 200)

@scene("likeness")
def _():
    pot = '<g transform="translate(70 130)"><ellipse cx="0" cy="0" rx="40" ry="46" fill="#c9a77c"/><circle cx="-12" cy="-6" r="4" fill="%s"/><circle cx="12" cy="-6" r="4" fill="%s"/><path d="M-10 14 q10 8 20 0" stroke="%s" stroke-width="3" fill="none"/><circle cx="-24" cy="20" r="2" fill="#8a6a4a"/><circle cx="22" cy="-26" r="2" fill="#8a6a4a"/></g>' % (INK, INK, INK)
    p = P(176, 214, 1.0, BLUE, "smile")
    return frame("likeness", "#fbf6ee", pot + p + text(122, 120, "=", 30, ORANGE, 900), "#ead8c2", 214)

@scene("memoir")
def _():
    bk = '<rect x="50" y="40" width="130" height="170" rx="6" fill="%s"/><rect x="58" y="40" width="8" height="170" fill="#000" opacity=".15"/><rect x="80" y="60" width="80" height="70" rx="4" fill="#fff"/>' % PURPLE
    face_ = '<circle cx="120" cy="96" r="20" fill="%s"/><path d="M100 94 C100 70 140 70 140 94 C132 82 108 82 100 94z" fill="%s"/>' % (SKIN, HAIR) + face(120, 98, 0.85, "smile")
    title = text(120, 156, "MY LIFE", 14, WHITE, 900) + '<path d="M90 170 h60 M96 182 h48" stroke="#d6c8ff" stroke-width="4" stroke-linecap="round"/>'
    pen = '<g transform="translate(200 160) rotate(30)"><rect x="-5" y="-40" width="10" height="46" rx="3" fill="%s"/><path d="M-5 6 l5 10 l5 -10z" fill="%s"/></g>' % (YELLOW, INK)
    return frame("memoir", "#f6f2ff", bk + face_ + title + pen)

@scene("uproot")
def _():
    t = '<g transform="rotate(-40 120 180)">' + tree(120, 180, 1.2) + '<path d="M110 180 l-14 22 M120 180 v26 M130 180 l14 22 M114 190 l-20 6 M126 190 l20 6" stroke="%s" stroke-width="5" stroke-linecap="round"/></g>' % BROWN
    wind = "".join('<path d="M%s %s q30 -10 60 0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>' % (x, y) for x, y in ((10, 40), (20, 90), (150, 60)))
    hole = '<ellipse cx="140" cy="204" rx="40" ry="8" fill="#7a5c48"/>'
    return frame("uproot", "#9aa8c2", wind + hole + t, "#a8b48a", 206)

@scene("commemorate")
def _():
    ped = '<rect x="80" y="150" width="80" height="56" rx="4" fill="#c7ccd9"/><rect x="92" y="164" width="56" height="24" rx="3" fill="#fff"/>' + text(120, 182, "2026", 13, INK, 900)
    statue = '<g fill="#b7bfcc">' + '<circle cx="120" cy="80" r="20"/><path d="M92 150 C92 110 148 110 148 150Z"/><path d="M144 118 l20 -30" stroke="#b7bfcc" stroke-width="10" stroke-linecap="round"/></g>'
    ribbon = '<path d="M40 40 C80 60 160 20 200 40" stroke="%s" stroke-width="8" fill="none"/>' % RED
    return frame("commemorate", "#fff8ea", ribbon + statue + ped + star(40, 110, 9) + star(200, 110, 9) + '<path d="M60 70 l-6 -8 M180 70 l6 -8" stroke="%s" stroke-width="3"/>' % YELLOW, "#f3e7b9", 206)

@scene("duration")
def _():
    bar = '<rect x="30" y="110" width="180" height="24" rx="12" fill="#dfe6f0"/><rect x="30" y="110" width="180" height="24" rx="12" fill="%s" opacity=".6"/>' % BLUE
    ends = '<path d="M30 96 V150 M210 96 V150" stroke="%s" stroke-width="4"/>' % INK + arrow(110, 170, 36, 170, ORANGE, 4) + arrow(130, 170, 204, 170, ORANGE, 4)
    return frame("duration", "#f4f6fb", bar + ends + clock(40, 60, 18, (0, -0.65), (0.45, 0)) + clock(200, 60, 18, (0.5, 0), (0, -0.6)) + text(120, 206, "3 h", 20, ORANGE, 900))

@scene("odor")
def _():
    lb = '<rect x="40" y="140" width="100" height="60" rx="8" fill="%s"/><rect x="34" y="128" width="112" height="16" rx="6" fill="#3c63d6"/>' % BLUE
    fumes = '<path d="M60 120 q-10 -16 0 -32 t0 -32 M90 120 q-10 -16 0 -32 t0 -32 M120 120 q-10 -16 0 -32 t0 -32" stroke="#8fa37a" stroke-width="5" fill="none" stroke-linecap="round"/>'
    p, h, (hx, hy, hr) = person(190, 214, 0.75, ORANGE, "angry", arms=[("L", -100, 26)])
    pinch = '<circle cx="%s" cy="%s" r="5" fill="%s"/>' % (f(hx), f(hy + 4), SKIN)
    return frame("odor", "#f4f1ea", fumes + lb + p + text(206, 60, "EW!", 18, GREEN, 900), "#e2ddd0", 206)

@scene("quote")
def _():
    q = text(56, 110, "“", 110, BLUE, 900) + text(190, 200, "”", 110, BLUE, 900)
    bk = book(120, 130, 1.3, ORANGE, 0)
    return frame("quote", "#f2f6ff", q + bk + '<path d="M90 70 h60" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GRAY + text(120, 60, "E = mc²", 16, INK, 900))

@scene("reinforce")
def _():
    bridge = '<rect x="20" y="110" width="200" height="16" rx="3" fill="%s"/>' % BROWN
    supports = '<path d="M40 126 L80 200 M120 126 L80 200 M120 126 L160 200 M200 126 L160 200" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % GRAY
    weight = '<rect x="96" y="70" width="48" height="40" rx="4" fill="%s"/>' % INK + text(120, 96, "100", 13, WHITE, 900)
    return frame("reinforce", "#eef4ff", bridge + supports + weight + check(204, 50, 0.9) + '<path d="M30 200 h180" stroke="%s" stroke-width="6"/>' % "#9aa3b5", "#c9d3e2", 206)

@scene("rusty")
def _():
    nail = '<g transform="translate(120 120) rotate(30)"><rect x="-8" y="-70" width="16" height="130" fill="#b07a4a"/><rect x="-24" y="-80" width="48" height="12" rx="3" fill="#a06a3a"/><path d="M-8 60 l8 20 l8 -20z" fill="#b07a4a"/></g>'
    spots = "".join('<circle cx="%s" cy="%s" r="%s" fill="#8a4a24" opacity=".8"/>' % (x, y, r) for x, y, r in ((110, 80, 5), (128, 120, 6), (100, 140, 4), (140, 160, 5), (116, 104, 3)))
    flakes = '<g fill="#c98a5a"><rect x="170" y="190" width="6" height="4"/><rect x="186" y="198" width="5" height="4"/><rect x="60" y="196" width="6" height="4"/></g>'
    return frame("rusty", "#f4efe8", nail + spots + flakes, "#e2d8c8", 206)

@scene("submission")
def _():
    bx = '<rect x="120" y="120" width="100" height="86" rx="6" fill="%s"/><rect x="140" y="130" width="60" height="8" rx="3" fill="%s"/>' % (BLUE, INK) + text(170, 180, "SUBMIT", 13, WHITE, 900)
    p, h, _ = person(56, 214, 0.9, ORANGE, "worried", arms=[("R", -20, 40)])
    paper = '<rect x="%s" y="%s" width="30" height="38" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(-10 %s %s)"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 30), f(h["R"][0]), f(h["R"][1]))
    return frame("submission", "#f3f6fb", bx + p + paper + clock(190, 50, 20, (-0.33, -0.57), (-0.05, -0.45)) + text(190, 92, "11:55", 13, RED, 900), "#dbe2ee", 206)

@scene("chronological")
def _():
    line = '<path d="M20 130 H220" stroke="%s" stroke-width="5"/>' % INK + arrow(200, 130, 226, 130, INK, 5)
    evs = "".join('<circle cx="%s" cy="130" r="12" fill="%s"/>' % (x, c) + text(x, 136, str(i + 1), 13, WHITE, 900) + '<rect x="%s" y="%s" width="36" height="30" rx="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (x - 18, 70 if i % 2 == 0 else 160) for i, (x, c) in enumerate(((44, BLUE), (96, GREEN), (148, ORANGE), (196, PINK))))
    icons = '<circle cx="44" cy="85" r="6" fill="%s"/><rect x="88" y="168" width="16" height="12" fill="%s"/><path d="M140 92 l8 -12 l8 12z" fill="%s"/><circle cx="196" cy="175" r="6" fill="%s"/>' % (YELLOW, BROWN, GREEN, RED)
    return frame("chronological", "#f6f7fb", line + evs + icons)

@scene("clutter")
def _():
    desk = '<rect x="10" y="170" width="220" height="12" rx="3" fill="%s"/>' % BROWN
    stuff = (book(50, 150, 0.6, RED, -20) + book(80, 146, 0.6, BLUE, 15) + '<rect x="100" y="120" width="40" height="50" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(10 120 145)"/>' +
             '<rect x="140" y="140" width="16" height="30" rx="3" fill="%s"/>' % ORANGE + '<circle cx="180" cy="158" r="12" fill="%s"/>' % YELLOW + '<rect x="190" y="130" width="30" height="40" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(-14 205 150)"/>' +
             '<path d="M30 120 l20 -10 M150 110 l30 -16" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GRAY + '<rect x="120" y="96" width="20" height="30" rx="4" fill="%s" transform="rotate(20 130 110)"/>' % INK)
    ring = '<path d="M150 90 q6 6 0 12 M158 84 q10 10 0 22" stroke="%s" stroke-width="2.5" fill="none"/>' % RED
    return frame("clutter", "#f6f2ea", desk + stuff + ring + text(60, 60, "?", 24, GRAY, 900), "#e2dbcf", 182)

@scene("coincidence")
def _():
    a = P(60, 214, 0.9, "#ff6fa3", "surprised")
    b = P(180, 214, 0.9, "#ff6fa3", "surprised", hairstyle="long")
    stars = '<circle cx="60" cy="176" r="8" fill="#fff"/><circle cx="180" cy="176" r="8" fill="#fff"/>'
    return frame("coincidence", "#fff4f8", a + b + stars + text(120, 70, "!", 30, PURPLE, 900) + text(120, 110, "=", 26, PURPLE, 900), "#f8d6e5", 214)

@scene("collide")
def _():
    a = car(70, 150, 1.0, RED)
    b = car(170, 150, 1.0, BLUE, flip=True)
    burst = star(120, 130, 26, YELLOW) + star(120, 130, 14, ORANGE)
    return frame("collide", "#f4f6fb", motion(30, 140, 3, GRAY, -20, 10) + motion(210, 140, 3, GRAY, 20, 10) + a + b + burst + text(120, 70, "BANG!", 22, RED, 900), "#dde3ee", 170)

@scene("inventory")
def _():
    shelf = '<rect x="20" y="30" width="130" height="176" fill="#e9dcc4"/>' + "".join('<rect x="20" y="%s" width="130" height="6" fill="%s"/>' % (y, BROWN) for y in (86, 144, 200))
    items = "".join(box(26 + c * 40, y - 40, 34, 40, ("#d6a56f", "#c99a62")[(c + i) % 2]) for i, y in enumerate((86, 144, 200)) for c in range(3))
    clip = '<rect x="160" y="70" width="64" height="90" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="178" y="64" width="28" height="10" rx="3" fill="%s"/>' % GRAY + "".join('<path d="M170 %s l4 4 l8 -8" stroke="%s" stroke-width="3" fill="none"/><path d="M188 %s h26" stroke="#dde3ee" stroke-width="4"/>' % (y + 2, GREEN, y) for y in (90, 110, 130, 150))
    return frame("inventory", "#f6f2ea", shelf + items + clip, "#e2dbcf", 206)

@scene("spotless")
def _():
    pl = '<ellipse cx="120" cy="140" rx="84" ry="32" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><ellipse cx="120" cy="136" rx="58" ry="20" fill="none" stroke="#e2e8f0" stroke-width="3"/>'
    shine = "".join(star(x, y, r, "#9fd3ff") for x, y, r in ((70, 120, 10), (170, 112, 12), (130, 160, 7), (200, 70, 9), (40, 70, 7)))
    return frame("spotless", "#f2f8fc", pl + shine + '<path d="M84 128 q10 -10 22 -6" stroke="#fff" stroke-width="4" fill="none"/>' + check(196, 196, 0.9), "#d9e8f2", 200)

@scene("converge")
def _():
    arrows = "".join(arrow(120 + 100 * math.cos(math.radians(a)), 120 + 100 * math.sin(math.radians(a)), 120 + 36 * math.cos(math.radians(a)), 120 + 36 * math.sin(math.radians(a)), c, 5) for a, c in ((0, BLUE), (60, ORANGE), (120, GREEN), (180, PINK), (240, PURPLE), (300, RED)))
    return frame("converge", "#f4f6fb", arrows + '<circle cx="120" cy="120" r="20" fill="%s"/>' % YELLOW)

@scene("knot")
def _():
    rope = ('<path d="M10 140 C60 140 80 90 120 100 C160 110 150 160 120 160 C90 160 80 110 120 110 C160 110 170 140 230 130" stroke="%s" stroke-width="14" fill="none" stroke-linecap="round"/>'
            '<path d="M10 140 C60 140 80 90 120 100 C160 110 150 160 120 160 C90 160 80 110 120 110 C160 110 170 140 230 130" stroke="#e0b878" stroke-width="3" fill="none" stroke-dasharray="6 8"/>') % "#c99a52"
    return frame("knot", "#fbf6ee", rope)

@scene("overcast")
def _():
    clouds = cloud(50, 60, 1.6, "#9aa5b8") + cloud(140, 50, 1.8, "#8a94a8") + cloud(210, 70, 1.4, "#a8b2c4") + cloud(100, 100, 1.4, "#b7bfcc") + cloud(190, 110, 1.2, "#b7bfcc")
    town = "".join('<rect x="%s" y="%s" width="30" height="%s" fill="#7c8799"/>' % (x, 206 - hh, hh) for x, hh in ((10, 50), (46, 70), (82, 40), (118, 60), (154, 80), (190, 50)))
    return frame("overcast", "#c9d0de", clouds + town, "#9aa3b5", 206)

@scene("remainder")
def _():
    pz = '<path d="M120 120 L120 40 A80 80 0 0 0 120 200 Z" fill="#e8b85a"/><path d="M120 120 L120 50 A70 70 0 0 0 120 190 Z" fill="#ffcf6b"/>' + "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, RED) for x, y in ((90, 90), (80, 140), (104, 170), (100, 120)))
    ghost = '<path d="M120 40 A80 80 0 0 1 120 200" fill="none" stroke="#c7cbe0" stroke-width="3" stroke-dasharray="6 6"/>'
    return frame("remainder", "#fff3ea", pz + ghost + text(176, 126, "1/2", 22, GRAY, 900))

@scene("kinship")
def _():
    branch = '<path d="M0 60 H240" stroke="%s" stroke-width="10"/>' % BROWN
    sloth = '<g transform="translate(150 90)"><ellipse cx="0" cy="10" rx="26" ry="30" fill="#a8906c"/><circle cx="0" cy="-26" r="18" fill="#a8906c"/><ellipse cx="0" cy="-24" rx="13" ry="10" fill="#e8d6b8"/><path d="M-9 -26 q4 -4 8 0 M2 -26 q4 -4 8 0" stroke="%s" stroke-width="2.5" fill="none"/><path d="M-4 -18 q4 3 8 0" stroke="%s" stroke-width="2" fill="none"/><path d="M-20 -10 L-26 -32 M20 -10 L26 -32" stroke="#a8906c" stroke-width="9" stroke-linecap="round"/></g>' % (INK, INK)
    p = P(70, 214, 0.9, GREEN, "calm", arms=[("R", -30, 30)])
    return frame("kinship", "#eef7ec", branch + sloth + p + heart(110, 120, 1.0, RED) + zzz(190, 150, GRAY), "#cfe6c8", 214)

# ---------- 541〜600語目 ----------
def burger(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-22 -4 C-22 -24 22 -24 22 -4Z" fill="#e8a64a"/><rect x="-24" y="-4" width="48" height="6" rx="3" fill="#7cd67c"/><rect x="-22" y="2" width="44" height="8" rx="3" fill="#8a4a24"/><rect x="-22" y="10" width="44" height="8" rx="4" fill="#e8a64a"/></g>' % (x, y, s)
def mosquito(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="0" rx="7" ry="3" fill="%s"/><ellipse cx="-2" cy="-5" rx="5" ry="3" fill="#dbeafe"/><ellipse cx="3" cy="-5" rx="5" ry="3" fill="#dbeafe"/><path d="M6 0 l8 2 M-4 2 l-4 6 M2 2 l2 7" stroke="%s" stroke-width="1.5"/></g>' % (x, y, s, INK, INK)
def vacuum(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-30" y="-36" width="50" height="36" rx="12" fill="%s"/><circle cx="-20" cy="0" r="6" fill="%s"/><circle cx="10" cy="0" r="6" fill="%s"/><path d="M20 -24 C50 -30 50 -80 40 -100" stroke="%s" stroke-width="6" fill="none"/></g>' % (x, base, s, RED, INK, INK, GRAY)

@scene("burglary")
def _():
    h = house(70, 206, 0.9, "#dfe6f0", "#7c8799")
    p, hh, (hx, hy, hr) = person(176, 206, 0.8, "#3b3f55", "smirk", arms=[("L", 200, 24)], legs=True)
    mask = '<rect x="%s" y="%s" width="%s" height="10" rx="5" fill="%s"/>' % (f(hx - hr), f(hy - 8), f(hr * 2), INK) + '<circle cx="%s" cy="%s" r="2.5" fill="#fff"/><circle cx="%s" cy="%s" r="2.5" fill="#fff"/>' % (f(hx - 7), f(hy - 3), f(hx + 7), f(hy - 3))
    bag = '<path d="M196 110 C230 110 236 150 210 160 C190 164 180 140 196 110Z" fill="#c7ccd9"/>' + text(210, 144, "$", 16, INK, 900)
    return frame("burglary", "#2c3157", '<circle cx="200" cy="40" r="14" fill="#ffe9a8"/>' + h + bag + p + mask, "#3b416b", 206)

@scene("censor")
def _():
    paper = '<rect x="40" y="30" width="160" height="180" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    lines = "".join('<path d="M56 %s h%s" stroke="#dde3ee" stroke-width="6" stroke-linecap="round"/>' % (y, w) for y, w in ((56, 120), (80, 110), (104, 128), (128, 100), (152, 120), (176, 90)))
    bars = '<rect x="80" y="72" width="80" height="16" fill="%s"/><rect x="56" y="120" width="70" height="16" fill="%s"/><rect x="110" y="168" width="70" height="16" fill="%s"/>' % (INK, INK, INK)
    return frame("censor", "#f4f6fb", paper + lines + bars + '<g transform="translate(206 200) rotate(-30)"><rect x="-6" y="-40" width="12" height="40" rx="3" fill="%s"/></g>' % INK)

@scene("disclose")
def _():
    flap = '<path d="M40 100 L120 40 L200 100" fill="#ffeab0" stroke="#e8c96a" stroke-width="3"/>'
    env = '<rect x="40" y="100" width="160" height="100" rx="6" fill="#fff4d6" stroke="#e8c96a" stroke-width="3"/><path d="M40 100 L120 150 L200 100" fill="none" stroke="#e8c96a" stroke-width="2"/>'
    mp = '<rect x="70" y="60" width="100" height="70" rx="4" fill="#fff8e6" stroke="#e8d6a8" stroke-width="2"/><path d="M80 120 C100 90 130 110 150 80" stroke="%s" stroke-width="3" stroke-dasharray="5 4" fill="none"/>' % RED + '<path d="M146 76 l8 8 M154 76 l-8 8" stroke="%s" stroke-width="3"/>' % RED
    return frame("disclose", "#f6f2ff", flap + '<g transform="translate(0 -30)">' + mp + "</g>" + env + sign(80, 160, 80, 24, "SECRET", RED, WHITE, 12, pole=False) + arrow(214, 90, 214, 40, GREEN, 4) + star(40, 50, 8) + star(200, 40, 8))

@scene("hospitality")
def _():
    host, h, _ = person(70, 214, 0.9, PINK, "happy", arms=[("R", -10, 34)])
    guest = P(186, 214, 0.85, BLUE, "smile")
    tray = '<rect x="%s" y="%s" width="40" height="6" rx="3" fill="%s"/><rect x="%s" y="%s" width="14" height="16" rx="3" fill="#fff"/><path d="M%s %s q-3 -6 0 -10" stroke="%s" stroke-width="2" fill="none"/>' % (f(h["R"][0] - 6), f(h["R"][1] - 4), GRAY, f(h["R"][0] + 6), f(h["R"][1] - 20), f(h["R"][0] + 13), f(h["R"][1] - 24), GRAY)
    cushion = '<ellipse cx="186" cy="214" rx="36" ry="8" fill="%s"/>' % ORANGE
    return frame("hospitality", "#fff4f8", host + tray + cushion + guest + bubble(10, 26, 100, 34, "Welcome!", "R", 14) + heart(150, 70, 0.7, PINK), "#f8d6e5", 214)

@scene("intervene")
def _():
    a = P(36, 214, 0.75, BLUE, "angry")
    b = P(204, 214, 0.75, ORANGE, "angry")
    m, h, _ = person(120, 214, 0.85, GREEN, "worried", arms=[("L", 180, 40), ("R", 0, 40)])
    return frame("intervene", "#f2f8f2", a + b + m + '<path d="M60 70 l10 10 M180 70 l-10 10" stroke="%s" stroke-width="4"/>' % RED + text(120, 60, "STOP!", 18, GREEN, 900), "#d4eed9", 214)

@scene("sizzle")
def _():
    pan = '<ellipse cx="110" cy="150" rx="80" ry="24" fill="%s"/><ellipse cx="110" cy="146" rx="70" ry="18" fill="#3b3f55"/><path d="M188 150 h46" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % (INK, INK)
    bacon = "".join('<path d="M%s 140 q10 -8 20 0 t20 0 t20 0" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M%s 140 q10 -8 20 0 t20 0 t20 0" stroke="#ffd1c4" stroke-width="3" fill="none"/>' % (x, "#d9573a", x) for x in (56, 96))
    pops = "".join('<path d="M%s %s l%s %s" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (x, y, dx, dy, ORANGE) for x, y, dx, dy in ((70, 110, -6, -10), (110, 100, 0, -12), (150, 110, 6, -10), (90, 96, -4, -8), (130, 94, 4, -8)))
    return frame("sizzle", "#fff6ea", pan + bacon + pops + text(120, 60, "JUU!", 22, RED, 900), "#f2dfc4", 200)

@scene("synchronize")
def _():
    a = P(70, 214, 0.9, BLUE, "happy", arms=[("L", 220, 34), ("R", -40, 34)])
    b = P(170, 214, 0.9, ORANGE, "happy", arms=[("L", 220, 34), ("R", -40, 34)])
    return frame("synchronize", "#f3f7ff", a + b + clock(120, 40, 16, (0, -0.65), (0.45, 0)) + '<path d="M70 70 h100" stroke="%s" stroke-width="2" stroke-dasharray="4 5"/>' % GRAY, "#d9e1f2", 214)

@scene("timid")
def _():
    p = P(130, 214, 1.0, GREEN, "worried")
    pup = '<g transform="translate(70 214)"><ellipse cx="0" cy="-18" rx="22" ry="14" fill="#f2d2a4"/><circle cx="18" cy="-34" r="13" fill="#f2d2a4"/><ellipse cx="10" cy="-36" rx="5" ry="9" fill="#c99a62"/><circle cx="22" cy="-36" r="2" fill="%s"/><circle cx="30" cy="-32" r="2.5" fill="%s"/></g>' % (INK, INK)
    shake = '<path d="M44 170 l-8 -4 M44 184 l-10 0" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % GRAY
    pup = pup.replace("translate(70 214)", "translate(152 214)")
    return frame("timid", "#effaf1", pup + p + '<g transform="translate(150 0)">' + shake + "</g>" + text(200, 150, "…", 20, GRAY, 900), "#d4eed9", 214)

@scene("uplifting")
def _():
    balloons = "".join('<path d="M120 140 L%s %s" stroke="%s" stroke-width="1.5"/><ellipse cx="%s" cy="%s" rx="16" ry="20" fill="%s"/>' % (x, y + 20, GRAY, x, y, c) for x, y, c in ((90, 50, RED), (120, 36, YELLOW), (150, 52, BLUE), (104, 80, GREEN), (138, 82, PINK)))
    p = P(120, 200, 0.75, ORANGE, "happy", arms=[("R", -80, 30)])
    return frame("uplifting", "#eaf6ff", balloons + p + arrow(200, 190, 200, 120, GREEN, 5) + sun(40, 50, 14) + '<path d="M90 214 q30 -10 60 0" stroke="%s" stroke-width="3" fill="none"/>' % GRAY)

@scene("devour")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 1.0, ORANGE, "happy", arms=[("R", -30, 30)])
    mouth = '<ellipse cx="%s" cy="%s" rx="8" ry="9" fill="%s"/>' % (f(hx), f(hy + 10), INK)
    return frame("devour", "#fff6ea", p + mouth + burger(f(h["R"][0] + 12), f(h["R"][1] - 6), 0.9) + burger(170, 190, 0.9) + '<g opacity=".4">' + burger(200, 160, 0.7) + "</g>" + '<g fill="#e8a64a"><circle cx="120" cy="150" r="3"/><circle cx="130" cy="170" r="2.5"/></g>' + text(190, 60, "3!", 22, RED, 900), "#f2dfc4", 214)

@scene("gush")
def _():
    pipe = '<rect x="0" y="60" width="110" height="26" fill="%s"/><rect x="100" y="54" width="16" height="38" rx="3" fill="#7c8799"/>' % GRAY
    water = '<path d="M116 64 C170 50 210 90 220 200 L180 200 C176 120 150 96 116 86Z" fill="#4fa3ff"/><path d="M130 72 C170 66 196 100 206 180" stroke="#bfe3ff" stroke-width="4" fill="none"/>'
    splash = "".join('<circle cx="%s" cy="%s" r="%s" fill="#4fa3ff"/>' % (x, y, r) for x, y, r in ((170, 40, 5), (200, 60, 4), (226, 120, 5), (160, 200, 6), (230, 190, 5)))
    p = P(56, 214, 0.75, BLUE, "shock")
    return frame("gush", "#eef6ff", pipe + water + splash + p + '<ellipse cx="190" cy="210" rx="50" ry="8" fill="#9fd3ff"/>', "#d6e6f5", 206)

@scene("incomprehensible")
def _():
    board = '<rect x="20" y="30" width="200" height="130" rx="6" fill="#2f5a46" stroke="%s" stroke-width="6"/>' % BROWN
    scrib = '<path d="M40 70 c10 -20 20 20 30 0 s20 -20 30 0 s14 20 26 -6 M40 110 c8 -14 16 14 24 -2 s18 -18 26 4 s20 10 40 -10 M150 70 c6 10 14 -14 22 0 s10 10 24 -4" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/>'
    ppl = P(60, 230, 0.5, BLUE, "dizzy") + P(120, 230, 0.5, ORANGE, "dizzy") + P(180, 230, 0.5, GREEN, "dizzy")
    return frame("incomprehensible", "#f2f5fb", board + scrib + ppl + text(200, 190, "???", 16, PURPLE, 900))

@scene("plague")
def _():
    p = P(120, 214, 0.95, ORANGE, "scared", arms=[("L", 220, 30), ("R", -40, 30)])
    bugs = "".join(mosquito(x, y, 1.3) for x, y in ((40, 50), (80, 30), (160, 40), (200, 70), (30, 110), (210, 130), (60, 150), (180, 170), (120, 30), (100, 70)))
    return frame("plague", "#eef7ec", p + bugs + '<path d="M150 110 q-4 8 0 10 q4 -2 0 -10z" fill="%s"/>' % RED, "#cfe6c8", 214)

@scene("allocate")
def _():
    def wedge(a0, a1, c):
        x0, y0 = 120 + 80 * math.cos(math.radians(a0)), 120 + 80 * math.sin(math.radians(a0))
        x1, y1 = 120 + 80 * math.cos(math.radians(a1)), 120 + 80 * math.sin(math.radians(a1))
        return '<path d="M120 120 L%s %s A80 80 0 %s 1 %s %s Z" fill="%s" stroke="#fff" stroke-width="3"/>' % (f(x0), f(y0), 1 if a1 - a0 > 180 else 0, f(x1), f(y1), c)
    pie = wedge(-90, 0, BLUE) + wedge(0, 150, ORANGE) + wedge(150, 270, GREEN)
    return frame("allocate", "#f6f7fb", pie + text(150, 90, "A", 18, WHITE, 900) + text(150, 160, "B", 18, WHITE, 900) + text(84, 120, "C", 18, WHITE, 900))

@scene("amenity")
def _():
    bld = '<rect x="20" y="40" width="90" height="166" fill="#dfe6f0"/>' + "".join('<rect x="%s" y="%s" width="16" height="16" fill="#fff"/>' % (32 + c * 26, 54 + r * 28) for c in range(3) for r in range(5)) + sign(28, 18, 74, 22, "HOTEL", PURPLE, WHITE, 11, pole=False)
    wifi = '<g transform="translate(170 60)"><path d="M-24 -4 a34 34 0 0 1 48 0 M-16 6 a22 22 0 0 1 32 0 M-8 16 a10 10 0 0 1 16 0" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="0" cy="24" r="4" fill="%s"/></g>' % (BLUE, BLUE)
    pool = '<rect x="130" y="110" width="84" height="40" rx="10" fill="#6fb8e8"/><path d="M140 130 q10 -6 20 0 t20 0 t20 0" stroke="#fff" stroke-width="3" fill="none"/>'
    cup = '<path d="M150 170 h30 v20 a10 10 0 0 1 -10 10 h-10 a10 10 0 0 1 -10 -10z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M180 176 h6 a6 6 0 0 1 0 12 h-6" stroke="#c7cbe0" stroke-width="3" fill="none"/>'
    return frame("amenity", "#f6f2ff", bld + wifi + pool + cup + text(206, 196, "FREE", 10, RED, 900), "#e2dbf7", 206)

@scene("crave")
def _():
    p = '<g transform="translate(70 214)"><ellipse cx="0" cy="-10" rx="44" ry="12" fill="%s"/><circle cx="-36" cy="-20" r="14" fill="%s"/></g>' % (BLUE, SKIN)
    th = '<circle cx="70" cy="160" r="5" fill="#fff"/><circle cx="90" cy="140" r="8" fill="#fff"/>' + thought(150, 90, 120, 90) + '<g transform="translate(150 100) scale(1.5)"><path d="M-14 0 l4 -18 h20 l4 18z" fill="#ffd36b"/><path d="M-10 -18 h20 l-2 -6 h-16z" fill="#8a5a2b"/></g>' + heart(190, 60, 0.6, RED)
    return frame("crave", "#2c3157", '<circle cx="40" cy="40" r="12" fill="#ffe9a8"/><circle cx="46" cy="35" r="10" fill="#2c3157"/>' + th + p, "#3b416b", 206)

@scene("dip")
def _():
    cup = '<path d="M70 120 h100 v50 a30 30 0 0 1 -30 30 h-40 a30 30 0 0 1 -30 -30z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><ellipse cx="120" cy="122" rx="48" ry="9" fill="#c98a4a"/>'
    cookie = '<g transform="translate(130 96) rotate(20)"><rect x="-18" y="-40" width="36" height="56" rx="16" fill="#d99a52"/><circle cx="-6" cy="-24" r="3.5" fill="#7a4f2f"/><circle cx="6" cy="-6" r="3.5" fill="#7a4f2f"/></g>'
    return frame("dip", "#fff6ea", cookie + cup + arrow(170, 50, 150, 76, GRAY, 4) + '<path d="M110 136 q4 6 8 0" stroke="#a8703a" stroke-width="2" fill="none"/>', "#f2dfc4", 206)

@scene("miscellaneous")
def _():
    bag = '<path d="M40 120 h100 l-10 86 h-80z" fill="%s"/><path d="M60 120 v-16 a30 30 0 0 1 60 0 v16" stroke="%s" stroke-width="5" fill="none"/>' % (BROWN, "#7a4f2f")
    items = (book(170, 150, 0.6, BLUE, 20) + '<circle cx="196" cy="196" r="10" fill="%s"/>' % ORANGE + '<rect x="150" y="190" width="30" height="10" rx="5" fill="%s" transform="rotate(-20 165 195)"/>' % PINK +
             '<path d="M160 90 l20 -20" stroke="%s" stroke-width="4" stroke-linecap="round"/><circle cx="160" cy="90" r="6" fill="%s"/>' % (GRAY, GRAY) + '<g transform="translate(206 110) rotate(30)"><rect x="-4" y="-18" width="8" height="30" fill="%s"/></g>' % YELLOW + star(110, 90, 9))
    return frame("miscellaneous", "#f6f2ea", bag + items, "#e2dbcf", 206)

@scene("reap")
def _():
    wheat = "".join('<path d="M%s 206 V120" stroke="#d9b94a" stroke-width="3"/><ellipse cx="%s" cy="114" rx="5" ry="12" fill="#e8c94a"/>' % (x, x) for x in range(110, 240, 12))
    p, h, _ = person(60, 214, 0.9, GREEN, "happy", arms=[("R", -20, 30)])
    sickle = '<path d="M%s %s L%s %s" stroke="%s" stroke-width="5"/><path d="M%s %s a18 18 0 1 1 18 18" stroke="%s" stroke-width="5" fill="none"/>' % (f(h["R"][0]), f(h["R"][1]), f(h["R"][0] + 12), f(h["R"][1] - 16), BROWN, f(h["R"][0] + 12), f(h["R"][1] - 16), GRAY)
    basket = '<path d="M20 190 h60 l-8 20 h-44z" fill="%s"/><ellipse cx="50" cy="190" rx="30" ry="6" fill="#e8c94a"/>' % BROWN
    return frame("reap", "#fff8e0", sun(200, 40, 16) + wheat + p + sickle + basket, "#e8d9a8", 206)

@scene("wag")
def _():
    d = dog(110, 206, 1.6, "#c98a4b")
    tails = '<path d="M64 170 q-20 -20 -14 -40" stroke="#c98a4b" stroke-width="5" fill="none" opacity=".4" stroke-linecap="round"/><path d="M64 170 q-26 -6 -36 -26" stroke="#c98a4b" stroke-width="5" fill="none" opacity=".4" stroke-linecap="round"/>'
    return frame("wag", "#fff6ea", tails + d + '<path d="M28 120 a20 20 0 0 1 30 -16" stroke="%s" stroke-width="3" fill="none"/>' % GRAY + heart(190, 60, 0.9, RED), "#f2dfc4", 206)

@scene("ballot")
def _():
    bx = '<rect x="60" y="110" width="120" height="96" rx="6" fill="#fff" stroke="%s" stroke-width="4"/><rect x="96" y="108" width="48" height="8" rx="3" fill="%s"/>' % (BLUE, INK) + text(120, 170, "VOTE", 18, BLUE, 900)
    paper = '<g transform="translate(120 70) rotate(-8)"><rect x="-20" y="-28" width="40" height="50" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-10 -6 l6 6 l12 -14" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/></g>' % GREEN
    return frame("ballot", "#f2f6ff", bx + paper + arrow(170, 60, 146, 96, GRAY, 3), "#d9e1f2", 206)

@scene("fury")
def _():
    c = cat(80, 206, 1.5, "#f2a65a")
    brows = '<path d="M92 132 l12 6 M122 132 l-12 6" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % INK
    bowl = '<path d="M150 190 h70 a35 18 0 0 1 -70 0z" fill="%s"/><ellipse cx="185" cy="190" rx="35" ry="6" fill="#ff9a9a"/>' % RED
    steam = '<path d="M80 100 q-8 -10 0 -20 M110 96 q-8 -10 0 -20" stroke="%s" stroke-width="4" fill="none"/>' % RED
    return frame("fury", "#fff1ee", c + brows + bowl + steam + text(185, 170, "EMPTY", 10, WHITE, 900) + text(190, 80, "!!", 26, RED, 900), "#f3d4d0", 206)

@scene("installment")
def _():
    cals = "".join('<g transform="translate(%s 96)">' % (40 + i * 54) + calendar(0, 0, 0.8, False) + "</g>" + coin(40 + i * 54, 160, 0.7) for i in range(4))
    tv = '<rect x="150" y="186" width="70" height="40" rx="4" fill="%s"/>' % INK
    return frame("installment", "#f4f6fb", cals + text(120, 216, "1/48 · 2/48 · 3/48 …", 13, GRAY, 900))

@scene("herald")
def _():
    p, h, _ = person(70, 214, 0.9, PURPLE, "happy", arms=[("R", -20, 30)])
    tr = '<g transform="translate(%s %s) rotate(-20)"><path d="M0 -3 h50 l20 -14 v34 l-20 -14 h-50z" fill="%s"/></g>' % (f(h["R"][0] - 4), f(h["R"][1] - 4), YELLOW)
    notes = '<g fill="%s"><circle cx="190" cy="60" r="6"/><rect x="195" y="32" width="3" height="28"/><circle cx="212" cy="90" r="6"/><rect x="217" y="62" width="3" height="28"/></g>' % PURPLE
    return frame("herald", "#f6f2ff", p + tr + notes + '<path d="M170 100 q10 -14 0 -28 M184 110 q16 -22 0 -46" stroke="%s" stroke-width="3" fill="none"/>' % YELLOW + sign(140, 150, 90, 30, "COMING!", "#fff", PURPLE, 13, pole=False), "#e2dbf7", 214)

@scene("loathe")
def _():
    c = cat(60, 206, 1.3, "#f2a65a")
    hiss = text(90, 90, "HISS!", 18, RED, 900)
    return frame("loathe", "#f4f6fb", c + hiss + vacuum(176, 206, 1.1) + '<path d="M120 150 l14 -6 M120 166 h16" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % RED + cross(200, 40, 0.8), "#dde3ee", 206)

@scene("secluded")
def _():
    forest = "".join(tree(x, 206, s, c) for x, s, c in ((20, 1.0, "#2a8f5a"), (70, 1.2, GREEN), (180, 1.1, "#2a8f5a"), (226, 1.0, GREEN), (130, 1.3, "#2a8f5a")))
    cabin = '<g transform="translate(120 206)"><rect x="-26" y="-36" width="52" height="36" fill="%s"/><path d="M-32 -34 L0 -56 L32 -34z" fill="#7a4f2f"/><rect x="-6" y="-20" width="12" height="20" fill="#5a3a24"/></g>' % BROWN
    return frame("secluded", "#e8f4ec", forest + cabin + '<path d="M120 236 C110 226 130 218 120 206" stroke="#d9c7a4" stroke-width="5" fill="none"/>' + text(206, 40, "shh", 14, GRAY, 900), "#bfe3c8", 206)

@scene("supernatural")
def _():
    ghost = '<path d="M80 190 V100 a40 40 0 0 1 80 0 V190 l-13 -12 l-13 12 l-14 -12 l-14 12 l-13 -12z" fill="#fff" opacity=".95"/><circle cx="106" cy="110" r="6" fill="%s"/><circle cx="134" cy="110" r="6" fill="%s"/><ellipse cx="120" cy="134" rx="6" ry="8" fill="%s"/>' % (INK, INK, INK)
    sock = '<g transform="translate(190 80) rotate(-20)"><path d="M-6 -16 h12 v16 h8 a6 6 0 0 1 0 12 h-20z" fill="%s"/></g>' % PINK
    sparkle = star(50, 60, 8, "#c9b8ff") + star(200, 150, 9, "#c9b8ff") + star(40, 170, 6, "#c9b8ff")
    return frame("supernatural", "#2c2550", sparkle + ghost + sock + '<path d="M164 110 C176 100 180 90 186 92" stroke="#c9b8ff" stroke-width="2" stroke-dasharray="3 4" fill="none"/>', "#3b3168", 206)

@scene("authorize")
def _():
    doc = '<rect x="40" y="30" width="130" height="170" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + '<path d="M58 60 h94 M58 80 h80 M58 100 h90" stroke="#dde3ee" stroke-width="5" stroke-linecap="round"/>'
    stamp = '<g transform="rotate(-14 110 150)"><rect x="60" y="126" width="100" height="40" rx="6" fill="none" stroke="%s" stroke-width="5"/>%s</g>' % (GREEN, text(110, 154, "OK", 24, GREEN, 900))
    st = '<g transform="translate(200 120) rotate(20)"><rect x="-14" y="-40" width="28" height="30" rx="6" fill="%s"/><rect x="-22" y="-12" width="44" height="14" rx="3" fill="%s"/></g>' % (BROWN, RED)
    return frame("authorize", "#f2f8f2", doc + stamp + st)

@scene("prominence")
def _():
    stage = '<rect x="0" y="180" width="240" height="60" fill="#7a4f2f"/>'
    light = '<path d="M120 0 L60 190 H180Z" fill="#fff6a8" opacity=".5"/>'
    p = P(120, 186, 0.9, RED, "proud", arms=[("L", 220, 30), ("R", -40, 30)])
    return frame("prominence", "#2c2550", light + stage + p + star(40, 60, 9) + star(200, 50, 10) + star(60, 130, 6, PINK) + star(186, 120, 7, PINK))

# ---------- 601〜660語目 ----------
def crow(x, y, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return '<g transform="%s"><ellipse cx="0" cy="0" rx="22" ry="13" fill="%s"/><circle cx="18" cy="-10" r="11" fill="%s"/><path d="M27 -10 l12 4 l-12 4z" fill="%s"/><circle cx="21" cy="-12" r="2.2" fill="#fff"/><path d="M-4 -4 C-18 -34 -36 -26 -28 -6z" fill="#3b3f55"/><path d="M-4 12 v8 M6 12 v8" stroke="%s" stroke-width="3"/></g>' % (t, INK, INK, GRAY, GRAY)

@scene("arc")
def _():
    path = '<path d="M40 180 Q120 -10 200 150" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="8 7"/>' % ORANGE
    ball = '<circle cx="40" cy="180" r="12" fill="%s"/>' % ORANGE
    basket = '<path d="M180 150 h44 l-6 40 h-32z" fill="none" stroke="%s" stroke-width="4"/><path d="M184 160 h36 M186 172 h32" stroke="%s" stroke-width="2"/>' % (RED, GRAY)
    return frame("arc", "#f2f6ff", path + ball + basket + '<circle cx="196" cy="138" r="10" fill="%s" opacity=".5"/>' % ORANGE + arrow(186, 120, 198, 134, ORANGE, 3), "#d9e1f2", 200)

@scene("crumble")
def _():
    ck = '<circle cx="96" cy="104" r="48" fill="#d99a52"/>' + "".join('<circle cx="%s" cy="%s" r="5" fill="#7a4f2f"/>' % (x, y) for x, y in ((76, 84), (104, 74), (70, 116), (98, 104), (118, 126))) + '<path d="M150 104 L134 112 L140 122 L126 128 L130 140 L114 144 L112 160 L160 170 Z" fill="#fff6ea"/>'
    crumbs = "".join('<path d="M%s %s l%s %s l%s %s z" fill="#d99a52"/>' % (x, y, 10, 2, -4, 8) for x, y in ((130, 130), (150, 150), (110, 160), (170, 176), (90, 180), (140, 190), (120, 200), (160, 200), (70, 196)))
    return frame("crumble", "#fff6ea", ck + crumbs + arrow(170, 90, 170, 130, GRAY, 4) + text(190, 60, "oh no", 14, GRAY, 900), "#f2dfc4", 206)

@scene("defy")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 1.0, BLUE, "proud", hairstyle="bald")
    spikes = "".join('<path d="M%s %s l%s %s" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (f(hx + dx), f(hy - 14), f(dx * 0.4), -34, HAIR) for dx in (-16, -8, 0, 8, 16))
    grav = "".join(arrow(x, 40, x, 90, GRAY, 4) for x in (30, 210))
    return frame("defy", "#f2f5ff", grav + p + spikes + text(30, 110, "g", 18, GRAY, 900) + text(210, 110, "g", 18, GRAY, 900) + star(176, 50, 8), "#d9e1f2", 214)

@scene("embark")
def _():
    sea = '<rect x="0" y="160" width="240" height="80" fill="#6fb8e8"/>'
    ship = '<g transform="translate(150 150)"><path d="M-70 0 H70 L54 30 H-54Z" fill="%s"/><rect x="-40" y="-30" width="70" height="30" rx="4" fill="#fff"/><rect x="0" y="-60" width="16" height="30" fill="%s"/>' % (BLUE, RED) + "".join('<circle cx="%s" cy="-15" r="5" fill="#9fd3ff"/>' % x for x in (-28, -12, 4, 20)) + "</g>"
    plank = '<path d="M30 176 L86 150" stroke="%s" stroke-width="6"/>' % BROWN
    p = P(60, 168, 0.55, ORANGE, "happy", arms=[("R", -60, 24)], legs=True)
    return frame("embark", "#e6f2ff", sea + ship + plank + p + '<path d="M20 200 q10 -6 20 0 M100 214 q10 -6 20 0" stroke="#fff" stroke-width="3" fill="none"/>' + sun(40, 40, 14))

@scene("disposable")
def _():
    cup = '<path d="M50 80 h54 l-8 90 h-38z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M52 100 h50" stroke="%s" stroke-width="6"/>' % RED
    chop = '<path d="M120 80 L160 160 M130 76 L168 156" stroke="#e8c98a" stroke-width="6" stroke-linecap="round"/>'
    bin_ = '<path d="M160 130 h60 l-6 76 h-48z" fill="%s"/><rect x="156" y="122" width="68" height="10" rx="3" fill="%s"/>' % (GREEN, "#28a05f")
    return frame("disposable", "#f2f8f2", cup + chop + bin_ + arrow(110, 70, 176, 112, GRAY, 3) + text(60, 50, "1×", 20, GRAY, 900), "#d4eed9", 206)

@scene("entrepreneur")
def _():
    stall = '<rect x="110" y="110" width="110" height="96" fill="#ffe2b8"/><path d="M104 110 h122 l-10 -26 h-102z" fill="%s"/><path d="M114 110 q10 10 20 0 q10 10 20 0 q10 10 20 0 q10 10 20 0 q10 10 20 0" fill="#fff"/>' % ORANGE
    umbs = "".join('<g transform="translate(%s 170)"><path d="M0 0 V-34" stroke="%s" stroke-width="3"/><path d="M-14 -34 a14 10 0 0 1 28 0z" fill="%s"/></g>' % (x, INK, c) for x, c in ((134, BLUE), (164, PINK), (194, GREEN)))
    p = P(56, 214, 0.9, PURPLE, "proud")
    return frame("entrepreneur", "#fff8ee", stall + umbs + sign(130, 186, 70, 20, "100 yen", "#fff", RED, 11, pole=False) + p + bulb(56, 50, 0.7) + coin(100, 196, 0.5), "#f2e2cf", 206)

@scene("intricate")
def _():
    maze = ('<rect x="30" y="30" width="180" height="180" rx="8" fill="#fff" stroke="%s" stroke-width="6"/>' % INK +
            '<path d="M30 70 H170 M70 70 V130 H130 M210 110 H110 V170 H190 M70 170 V210 M150 30 V50 M30 130 H50 M170 130 V150 M110 110 V90 H150" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>' % INK)
    route = '<path d="M50 50 H190 V90 H90 V150 H150 V190" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="5 5"/>' % RED
    return frame("intricate", "#f4f6fb", maze + route + star(150, 190, 9))

@scene("mobilize")
def _():
    ppl = "".join(P(x, y, 0.42, c, "smile", legs=True) for x, y, c in ((40, 214, BLUE), (76, 214, ORANGE), (112, 214, GREEN), (58, 180, PINK), (94, 180, PURPLE), (130, 180, TEAL)))
    flag = '<rect x="170" y="70" width="4" height="140" fill="%s"/><path d="M174 70 h44 l-10 12 l10 12 h-44z" fill="%s"/>' % (INK, RED)
    return frame("mobilize", "#f2f6ff", ppl + flag + arrow(30, 120, 150, 120, GREEN, 6) + text(196, 60, "GO!", 16, RED, 900), "#d9e1f2", 214)

@scene("superstition")
def _():
    ladder = '<path d="M150 206 L180 50 M190 206 L220 50" stroke="%s" stroke-width="5"/>' % BROWN + "".join('<path d="M%s %s h40" stroke="%s" stroke-width="4"/>' % (f(150 + (206 - y) * 30 / 156), y, BROWN) for y in range(186, 60, -24))
    c = cat(70, 206, 1.4, "#2c2c3a")
    eyes = '<circle cx="87" cy="147" r="3.5" fill="%s"/><circle cx="104" cy="147" r="3.5" fill="%s"/>' % (YELLOW, YELLOW)
    return frame("superstition", "#f2eef8", ladder + c + eyes + '<rect x="12" y="20" width="44" height="40" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(34, 50, "13", 18, RED, 900) + text(130, 60, "!?", 22, PURPLE, 900), "#ddd6ea", 206)

@scene("uproar")
def _():
    ppl = "".join(P(x, 214, 0.55, c, k, arms=[("L", 220, 22), ("R", -40, 22)]) for x, c, k in ((34, BLUE, "angry"), (86, ORANGE, "shock"), (138, GREEN, "angry"), (190, PINK, "shock")))
    shouts = text(40, 70, "!!", 22, RED, 900) + text(110, 50, "WHY?!", 18, RED, 900) + text(190, 80, "NO!", 18, RED, 900)
    return frame("uproar", "#fff1ee", shouts + ppl, "#f3d4d0", 214)

@scene("assorted")
def _():
    bx = '<rect x="30" y="60" width="180" height="140" rx="10" fill="%s"/><rect x="40" y="70" width="160" height="120" rx="6" fill="#fff4d6"/>' % RED
    chocs = ""
    shapes = ("circle", "rect", "heart", "circle", "rect", "heart")
    cols = ("#7a4f2f", "#a8703a", "#5a3a24", "#d99a52", "#8a5a3b", "#f2e2c4")
    for i in range(6):
        cx, cy = 66 + (i % 3) * 54, 100 + (i // 3) * 58
        sh, c = shapes[i], cols[i]
        if sh == "circle": chocs += '<circle cx="%s" cy="%s" r="16" fill="%s"/>' % (cx, cy, c)
        elif sh == "rect": chocs += '<rect x="%s" y="%s" width="30" height="30" rx="5" fill="%s"/>' % (cx - 15, cy - 15, c)
        else: chocs += heart(cx, cy, 1.2, c)
    return frame("assorted", "#fff4f8", bx + chocs + '<path d="M30 60 l90 -30 l90 30" stroke="%s" stroke-width="4" fill="none"/>' % PINK, "#f8d6e5", 206)

@scene("compatible")
def _():
    plug = '<g transform="translate(70 120)"><rect x="-30" y="-24" width="50" height="48" rx="8" fill="%s"/><rect x="20" y="-14" width="22" height="6" fill="%s"/><rect x="20" y="8" width="22" height="6" fill="%s"/><path d="M-30 0 H-70" stroke="%s" stroke-width="6"/></g>' % (BLUE, GRAY, GRAY, INK)
    sock = '<g transform="translate(176 120)"><rect x="-36" y="-40" width="72" height="80" rx="12" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="-14" y="-14" width="6" height="12" rx="2" fill="%s"/><rect x="-14" y="2" width="6" height="12" rx="2" fill="%s"/></g>' % (INK, INK)
    return frame("compatible", "#f2f6ff", plug + sock + arrow(116, 160, 140, 160, GREEN, 4) + check(176, 196, 0.8))

@scene("condensation")
def _():
    win = '<rect x="30" y="30" width="180" height="170" rx="6" fill="#cfe3f5" stroke="%s" stroke-width="8"/><path d="M120 30 V200 M30 115 H210" stroke="%s" stroke-width="5"/>' % (BROWN, BROWN)
    drops = "".join('<path d="M%s %s q-4 8 0 10 q4 -2 0 -10z" fill="#fff" opacity=".9"/>' % (x, y) for x, y in ((50, 50), (70, 80), (90, 54), (150, 60), (180, 90), (196, 50), (60, 140), (90, 170), (160, 150), (190, 176), (140, 186)))
    write = text(165, 100, "help", 18, WHITE, 900)
    return frame("condensation", "#eef4fa", win + drops + write, "#d6e0ea", 206)

@scene("glare")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 1.0, PURPLE, "angry", hairstyle="long")
    glasses = '<rect x="%s" y="%s" width="16" height="11" rx="3" fill="none" stroke="%s" stroke-width="2.5"/><rect x="%s" y="%s" width="16" height="11" rx="3" fill="none" stroke="%s" stroke-width="2.5"/>' % (f(hx - 20), f(hy - 8), INK, f(hx + 4), f(hy - 8), INK)
    beams = '<path d="M%s %s L170 150 M%s %s L172 160" stroke="%s" stroke-width="3" stroke-dasharray="6 4"/>' % (f(hx + 12), f(hy - 2), f(hx + 12), f(hy + 2), RED)
    chips_ = chips(190, 170, 0.6, YELLOW)
    return frame("glare", "#f6f2ff", p + glasses + beams + chips_ + text(190, 110, "shh!", 14, PURPLE, 900) + book(30, 60, 0.6, GREEN, -10), "#e2dbf7", 214)

@scene("yardstick")
def _():
    ruler = '<rect x="20" y="40" width="200" height="30" rx="3" fill="%s"/>' % YELLOW + "".join('<path d="M%s 40 v%s" stroke="%s" stroke-width="2"/>' % (x, 14 if (x - 20) % 40 == 0 else 8, INK) for x in range(20, 222, 10))
    bowls = "".join('<path d="M%s 180 h%s a%s %s 0 0 1 -%s 0z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (x - w / 2, w, w / 2, w / 3, w) for x, w in ((50, 40), (120, 60), (196, 76)))
    return frame("yardstick", "#fff8ea", ruler + bowls + check(196, 120, 0.8) + '<path d="M50 80 V150 M120 80 V150 M196 80 V150" stroke="%s" stroke-width="2" stroke-dasharray="4 5"/>' % GRAY, "#f3e7b9", 200)

@scene("bid")
def _():
    paddles = "".join('<g transform="translate(%s %s) rotate(%s)"><rect x="-3" y="0" width="6" height="40" fill="%s"/><circle cx="0" cy="-8" r="20" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>%s</g>' % (x, y, r, BROWN, text(0, -2, n, 14, INK, 900)) for x, y, r, n in ((60, 110, -10, "12"), (120, 90, 0, "27"), (180, 120, 12, "5")))
    gavel = '<g transform="translate(200 50) rotate(-30)"><rect x="-14" y="-8" width="28" height="16" rx="3" fill="#7a4f2f"/><rect x="-3" y="8" width="6" height="26" fill="#7a4f2f"/></g>'
    ppl = P(60, 214, 0.5, BLUE, "happy") + P(120, 214, 0.5, ORANGE, "proud") + P(180, 214, 0.5, GREEN, "smile")
    return frame("bid", "#f6f2ea", paddles + gavel + ppl + text(40, 40, "$$$", 16, GREEN, 900), "#e2dbcf", 214)

@scene("cease")
def _():
    sky = cloud(60, 60, 1.0, "#c3ccdc") + sun(180, 60, 22)
    rain = "".join('<path d="M%s %s l-3 8" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round" opacity=".5"/>' % (x, y) for x, y in ((40, 90), (60, 96), (80, 90)))
    p, h, _ = person(120, 214, 0.9, BLUE, "worried", arms=[("R", 60, 30)])
    umb = '<path d="M%s %s l30 30" stroke="%s" stroke-width="4"/><path d="M%s %s l40 -6 l-6 12z" fill="%s"/>' % (f(h["R"][0]), f(h["R"][1]), INK, f(h["R"][0] + 26), f(h["R"][1] + 26), RED)
    return frame("cease", "#e8f4ff", sky + rain + p + umb + text(30, 140, "STOP", 14, GRAY, 900), "#cfe3c7", 214)

@scene("confront")
def _():
    shirt_ = lambda x, y, c, r: '<g transform="translate(%s %s) rotate(%s)"><path d="M-14 -10 l8 -6 h12 l8 6 l-5 8 l-4 -3 v19 h-18 v-19 l-4 3z" fill="%s"/></g>' % (x, y, r, c)
    pile = '<path d="M110 206 C110 120 150 60 180 60 C210 60 240 120 240 206Z" fill="#cfd6e3"/>' + "".join(shirt_(x, y, c, r) for x, y, c, r in ((140, 182, BLUE, -10), (186, 150, PINK, 12), (152, 122, GREEN, -6), (200, 104, YELLOW, 8), (176, 80, ORANGE, -4), (214, 184, RED, 6), (166, 196, PURPLE, 0)))
    p = P(60, 214, 0.9, ORANGE, "angry", arms=[("L", 120, 22), ("R", -30, 30)])
    return frame("confront", "#f4f6fb", pile + p + text(100, 60, "!", 26, RED, 900), "#dde3ee", 214)

@scene("deserted")
def _():
    street = '<rect x="0" y="170" width="240" height="70" fill="#d9c7a4"/>'
    blds = "".join('<rect x="%s" y="%s" width="44" height="%s" fill="#c9b89a"/><rect x="%s" y="%s" width="14" height="20" fill="#7a6a4a"/>' % (x, 170 - hh, hh, x + 15, 150) for x, hh in ((10, 80), (60, 60), (150, 90), (200, 70)))
    tumble = '<circle cx="120" cy="190" r="16" fill="none" stroke="#a8826a" stroke-width="3"/><path d="M108 184 q12 12 24 0 M110 196 q10 -10 20 0" stroke="#a8826a" stroke-width="2" fill="none"/>'
    return frame("deserted", "#fbeedb", sun(200, 40, 18) + blds + street + tumble + motion(100, 186, 2, GRAY, -14, 8) + text(120, 70, "…", 22, GRAY, 900))

@scene("mischievous")
def _():
    p, h, _ = person(80, 214, 0.95, ORANGE, "smirk", arms=[("R", -20, 30)])
    sign_ = '<g transform="translate(%s %s) rotate(-8)"><rect x="0" y="-20" width="60" height="36" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>%s</g>' % (f(h["R"][0] + 2), f(h["R"][1] - 6), text(30, 4, "KICK ME", 9, RED, 900))
    tape = '<rect x="%s" y="%s" width="12" height="6" fill="#ffe9a8" transform="rotate(-30 %s %s)"/>' % (f(h["R"][0] + 2), f(h["R"][1] - 28), f(h["R"][0]), f(h["R"][1] - 28))
    return frame("mischievous", "#fff6ea", p + sign_ + tape + star(40, 60, 8) + text(200, 60, "hehe", 14, ORANGE, 900), "#f2dfc4", 214)

@scene("persistent")
def _():
    p = P(70, 206, 0.85, ORANGE, "worried", legs=True)
    bag = '<path d="M90 160 h26 l-4 30 h-18z" fill="#e8c98a"/>'
    c1 = crow(170, 70, 0.9, True)
    c2 = '<g opacity=".25">' + crow(210, 50, 0.7, True) + "</g>"
    dots = '<path d="M150 80 C120 100 110 120 100 150" stroke="%s" stroke-width="2.5" stroke-dasharray="4 6" fill="none"/>' % GRAY
    return frame("persistent", "#f2f6ff", p + bag + dots + c2 + c1 + text(196, 130, "again…", 12, GRAY, 900), "#d9e1f2", 206)

@scene("reckless")
def _():
    ramp = '<path d="M0 206 L100 150 L100 206Z" fill="%s"/>' % GRAY
    board = '<g transform="translate(150 80) rotate(-20)"><rect x="-26" y="10" width="52" height="7" rx="3" fill="%s"/><circle cx="-16" cy="20" r="4" fill="%s"/><circle cx="16" cy="20" r="4" fill="%s"/></g>' % (RED, INK, INK)
    p = '<g transform="translate(150 86) rotate(-20)">' + P(0, 0, 0.55, BLUE, "happy", arms=[("L", 200, 24), ("R", -30, 24)], legs=True) + "</g>"
    hole = '<rect x="170" y="200" width="70" height="40" fill="#2c3157"/>'
    return frame("reckless", "#eef4ff", ramp + hole + board + p + '<path d="M100 150 C120 110 140 90 150 96" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5" fill="none"/>' % GRAY + text(206, 180, "!!", 22, RED, 900), "#d9e1f2", 206)

@scene("shriek")
def _():
    p = P(80, 214, 1.0, BLUE, "shock", arms=[("L", 230, 30), ("R", -50, 30)])
    moth = '<g transform="translate(180 120)"><ellipse cx="-10" cy="0" rx="14" ry="10" fill="#d8d2c4"/><ellipse cx="10" cy="0" rx="14" ry="10" fill="#d8d2c4"/><ellipse cx="0" cy="2" rx="3" ry="11" fill="%s"/></g>' % GRAY
    waves = '<path d="M120 60 q10 10 0 20 M132 52 q16 18 0 36" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("shriek", "#f2f6ff", p + moth + waves + text(170, 60, "EEEK!", 22, RED, 900) + book(190, 190, 0.7, ORANGE, 0), "#d9e1f2", 214)

@scene("archaic")
def _():
    floppy = '<rect x="60" y="50" width="120" height="120" rx="6" fill="%s"/><rect x="86" y="50" width="68" height="40" fill="#cfd6e3"/><rect x="132" y="56" width="14" height="28" fill="%s"/><rect x="76" y="110" width="88" height="60" rx="3" fill="#fff"/><path d="M86 126 h68 M86 142 h56" stroke="#dde3ee" stroke-width="4"/>' % ("#3b3f55", "#3b3f55")
    dust = '<g fill="#c7cbe0"><circle cx="70" cy="40" r="3"/><circle cx="180" cy="44" r="2.5"/><circle cx="196" cy="160" r="3"/></g>'
    return frame("archaic", "#f2efe8", floppy + dust + text(120, 206, "1990", 18, GRAY, 900) + '<path d="M180 50 L220 20 M180 50 L222 60 M196 40 Q206 34 214 38" stroke="#c7cbe0" stroke-width="2" fill="none"/>')

@scene("contaminate")
def _():
    beaker = '<path d="M80 60 V160 a20 20 0 0 0 20 20 h40 a20 20 0 0 0 20 -20 V60" fill="none" stroke="#9fd3ff" stroke-width="5"/><path d="M82 110 h76 V160 a18 18 0 0 1 -18 18 h-40 a18 18 0 0 1 -18 -18z" fill="#8a9a5a"/>'
    swirl = '<path d="M96 130 q12 -10 24 0 t24 0" stroke="#5a6a3a" stroke-width="4" fill="none"/>'
    crumb = '<path d="M130 40 l10 4 l-4 8z" fill="#d99a52"/>' + arrow(134, 56, 128, 96, GRAY, 3)
    return frame("contaminate", "#f4f6f0", beaker + swirl + crumb + cross(196, 60, 0.8) + '<g fill="#8a9a5a"><circle cx="100" cy="100" r="4"/><circle cx="140" cy="96" r="3"/></g>', "#dfe3d2", 200)

@scene("foil")
def _():
    wrap = '<path d="M50 140 L80 90 L170 80 L200 120 L180 170 L80 180Z" fill="#d6dde8"/><path d="M80 90 L110 130 L170 80 M110 130 L80 180 M110 130 L180 170 M110 130 L200 120" stroke="#fff" stroke-width="3" fill="none"/><path d="M50 140 L62 120 L80 128 L72 150Z" fill="#f3d9a6"/><path d="M58 132 L74 138" stroke="#7bc96f" stroke-width="5"/>'
    shine = star(160, 110, 8, "#fff") + star(90, 150, 6, "#fff")
    roll = '<rect x="160" y="190" width="70" height="20" rx="10" fill="#cfd6e3"/><circle cx="160" cy="200" r="10" fill="#b7bfcc"/>'
    return frame("foil", "#f4f6fb", wrap + shine + roll + text(70, 60, "?", 24, GRAY, 900), "#dde3ee", 210)

@scene("ranger")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 1.0, "#6b7a3a", "smile")
    hat = '<ellipse cx="%s" cy="%s" rx="34" ry="7" fill="#c9a26a"/><path d="M%s %s C%s %s %s %s %s %s" fill="#c9a26a"/>' % (f(hx), f(hy - 14), f(hx - 18), f(hy - 14), f(hx - 18), f(hy - 40), f(hx + 18), f(hy - 40), f(hx + 18), f(hy - 14))
    badge = '<path d="M%s %s l6 -6 l6 6 l-6 8z" fill="%s"/>' % (f(hx - 20), f(hy + 50), YELLOW)
    return frame("ranger", "#eaf6ee", tree(30, 214, 1.0, "#2a8f5a") + tree(210, 214, 1.0, GREEN) + p + hat + badge, "#bfe3c8", 214)

@scene("stingy")
def _():
    a, h, _ = person(70, 214, 0.9, BLUE, "smirk", arms=[("L", 220, 34)])
    fries = '<g transform="translate(%s %s)"><path d="M-14 0 h28 l-4 24 h-20z" fill="%s"/>' % (f(h["L"][0]), f(h["L"][1] - 10), RED) + "".join('<rect x="%s" y="-16" width="4" height="20" fill="%s"/>' % (x, YELLOW) for x in (-10, -4, 2, 8)) + "</g>"
    b, h2, _ = person(180, 214, 0.85, ORANGE, "sad", arms=[("L", 200, 30)])
    return frame("stingy", "#fff6ea", a + fries + b + cross(130, 70, 0.7) + text(176, 60, "one?", 14, GRAY, 900), "#f2dfc4", 214)

@scene("observant")
def _():
    eye = '<g transform="translate(80 90)"><path d="M-50 0 Q0 -40 50 0 Q0 40 -50 0Z" fill="#fff" stroke="%s" stroke-width="4"/><circle r="18" fill="%s"/><circle r="8" fill="%s"/><circle cx="5" cy="-5" r="3" fill="#fff"/></g>' % (INK, BLUE, INK)
    socks = '<g transform="translate(160 180)"><path d="M-30 -30 h16 v26 h12 a8 8 0 0 1 0 16 h-28z" fill="%s"/><path d="M14 -30 h16 v26 h12 a8 8 0 0 1 0 16 h-28z" fill="%s"/></g>' % (RED, BLUE)
    return frame("observant", "#f4f6fb", eye + '<path d="M120 110 L150 150" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5"/>' % GRAY + socks + text(200, 120, "!", 24, RED, 900) + text(160, 220, "≠", 20, RED, 900))

@scene("pending")
def _():
    spinner = "".join('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="%s"/>' % (f(120 + 50 * math.cos(math.radians(a))), f(100 + 50 * math.sin(math.radians(a))), 10, BLUE, f(0.2 + i * 0.1)) for i, a in enumerate(range(-90, 270, 45)))
    return frame("pending", "#f2f6ff", spinner + sign(60, 180, 120, 30, "PENDING…", "#fff", GRAY, 14, pole=False) + clock(120, 100, 20, (0, -0.65), (0.45, 0)))


def goose(x, base, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, base, -s if flip else s, s)
    return ('<g transform="%s"><path d="M-8 -2 v10 M8 -2 v10" stroke="%s" stroke-width="4"/><ellipse cx="0" cy="-24" rx="32" ry="20" fill="#fff" stroke="#c7cbe0" stroke-width="2.5"/>'
            '<path d="M-26 -30 l-14 -6 l8 14z" fill="#fff" stroke="#c7cbe0" stroke-width="2.5"/>'
            '<path d="M18 -34 C32 -54 18 -70 30 -84" stroke="#c7cbe0" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M18 -34 C32 -54 18 -70 30 -84" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round"/>'
            '<circle cx="32" cy="-86" r="11" fill="#fff" stroke="#c7cbe0" stroke-width="2.5"/><path d="M41 -92 l18 -4 l-15 8 l15 6 l-18 -2z" fill="%s"/><circle cx="34" cy="-90" r="2.4" fill="%s"/><path d="M28 -96 l10 3" stroke="%s" stroke-width="2.5" stroke-linecap="round"/></g>') % (t, ORANGE, ORANGE, INK, INK)
def snail(x, base, s=1):
    return ('<g transform="translate(%s %s) scale(%s)"><rect x="-30" y="-10" width="66" height="10" rx="5" fill="#d8c3a5"/><path d="M30 -8 l4 -16 M24 -8 l-2 -14" stroke="#d8c3a5" stroke-width="3.5" stroke-linecap="round"/><circle cx="34" cy="-25" r="3" fill="%s"/><circle cx="22" cy="-23" r="3" fill="%s"/>'
            '<circle cx="0" cy="-24" r="20" fill="#e8a64a"/><path d="M0 -24 m-11 0 a11 11 0 1 1 11 11 a6 6 0 1 1 -5 -7" stroke="#a8734a" stroke-width="3" fill="none"/></g>') % (x, base, s, INK, INK)
def umbrella(x, y, s=1, c=BLUE, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><path d="M-26 0 A26 22 0 0 1 26 0 q-6.5 -6 -13 0 q-6.5 -6 -13 0 q-6.5 -6 -13 0 q-6.5 -6 -13 0Z" fill="%s"/><path d="M0 -2 V28 q0 6 -6 6" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/></g>' % (x, y, rot, s, c, INK)
def vend(x, y, w=70, h=130):
    cans = "".join('<rect x="%s" y="%s" width="9" height="14" rx="2" fill="%s"/>' % (f(x + 9 + i * 13), f(y + 14 + r * 22), c) for r in range(3) for i, c in enumerate((BLUE, ORANGE, GREEN, PINK)))
    return ('<rect x="%s" y="%s" width="%s" height="%s" rx="6" fill="%s"/><rect x="%s" y="%s" width="%s" height="70" rx="3" fill="#e8f4ff"/>' % (x, y, w, h, RED, x + 6, y + 8, w - 12) + cans +
            '<rect x="%s" y="%s" width="%s" height="16" rx="3" fill="#2c3157"/>' % (x + 10, y + h - 28, w - 20))
def cookie(x, y, r=12):
    return '<circle cx="%s" cy="%s" r="%s" fill="#d99a52"/><circle cx="%s" cy="%s" r="2.2" fill="#7a4f2f"/><circle cx="%s" cy="%s" r="2.2" fill="#7a4f2f"/><circle cx="%s" cy="%s" r="2.2" fill="#7a4f2f"/>' % (x, y, r, f(x - r * 0.4), f(y - r * 0.3), f(x + r * 0.35), f(y - r * 0.1), f(x - r * 0.05), f(y + r * 0.45))
def hotdog(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-26" y="-6" width="52" height="16" rx="8" fill="#e8b85a"/><rect x="-30" y="-8" width="60" height="10" rx="5" fill="#c4553a"/><path d="M-22 -3 q5 -4 10 0 t10 0 t10 0 t10 0" stroke="%s" stroke-width="2.5" fill="none"/></g>' % (x, y, s, YELLOW)


@scene("audible")
def _():
    wall = '<rect x="112" y="20" width="16" height="190" fill="#c9b89a"/>'
    p1 = P(58, 214, 0.85, BLUE, "calm")
    waves = "".join('<path d="M%s 96 q12 18 0 36" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (x, PURPLE) for x in (92, 102, 142, 152))
    p2 = P(190, 214, 0.85, ORANGE, "surprised", arms=[("L", -100, 30)])
    return frame("audible", "#f6f2ec", wall + p1 + waves + p2 + text(58, 70, "phew…", 16, PURPLE, 900) + text(196, 60, "!", 24, RED, 900), "#e7dccb", 210)

@scene("cramp")
def _():
    p, h, _ = person(110, 214, 0.9, GREEN, "worried", arms=[("L", 70, 46), ("R", 110, 46)], legs=True)
    bolt = '<path d="M136 160 l14 8 l-8 4 l14 10" stroke="%s" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' % RED
    return frame("cramp", "#eef8f1", p + bolt + text(170, 70, "OUCH!", 18, RED, 900) + sweat(140, 104), "#d4ecdd", 214)

@scene("curfew")
def _():
    bld = '<rect x="110" y="40" width="120" height="170" fill="#d9cbb5"/><rect x="140" y="120" width="56" height="90" rx="4" fill="%s"/><rect x="176" y="160" width="10" height="14" rx="2" fill="%s"/><path d="M181 160 v-6 a4 4 0 0 0 -8 0" stroke="%s" stroke-width="3" fill="none"/>' % (BROWN, YELLOW, YELLOW)
    clk = clock(168, 82, 22, (-0.5, -0.3), (0.08, -0.72))
    moon = '<path d="M50 30 a20 20 0 1 0 18 28 a16 16 0 1 1 -18 -28z" fill="#ffe7a3"/>'
    p = P(62, 214, 0.85, ORANGE, "sad")
    return frame("curfew", "#2c3157", moon + bld + clk + p + text(168, 30, "22:02", 16, "#fff", 900), "#3b4270", 210)

@scene("nominate")
def _():
    sleeper = P(120, 214, 0.85, BLUE, "sleep") + zzz(146, 110)
    p1 = P(30, 214, 0.8, ORANGE, "happy", arms=[("R", -20, 40)])
    p2 = P(210, 214, 0.8, GREEN, "happy", arms=[("L", -160, 40)])
    award = '<rect x="64" y="22" width="112" height="30" rx="6" fill="%s"/>' % YELLOW + text(120, 42, "BEST SLEEPER", 13, INK, 900) + star(120, 72, 10)
    return frame("nominate", "#f2f6ff", award + sleeper + p1 + p2, "#dbe4f5", 210)

@scene("potent")
def _():
    bottle = '<rect x="104" y="44" width="32" height="26" rx="4" fill="%s"/><path d="M96 70 h48 l10 26 v100 a10 10 0 0 1 -10 10 h-48 a10 10 0 0 1 -10 -10 v-100z" fill="%s"/>' % (INK, RED)
    warn = '<path d="M120 112 l28 48 h-56z" fill="%s" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>' % YELLOW + text(120, 154, "!", 26, INK, 900)
    return frame("potent", "#fff1ea", flame(48, 200, 0.9) + flame(192, 200, 0.9) + bottle + warn + text(120, 192, "HOT", 16, "#fff", 900), "#f6d7c6", 206)

@scene("standstill")
def _():
    road = '<rect x="0" y="130" width="240" height="80" fill="#8892a6"/><path d="M0 170 H240" stroke="#fff" stroke-width="4" stroke-dasharray="16 12"/>'
    cars = car(46, 150, 1, RED) + car(198, 194, 1, BLUE, flip=True)
    ducks = duck(104, 196, 1.2) + duck(132, 190, 0.7) + duck(150, 190, 0.7) + duck(168, 190, 0.7)
    return frame("standstill", "#eaf2e6", road + cars + ducks + text(46, 112, "…", 22, GRAY, 900) + text(198, 112, "…", 22, GRAY, 900), "#cfe3c4", 210)

@scene("anecdote")
def _():
    p = P(60, 214, 0.85, PURPLE, "happy", arms=[("R", -40, 34)])
    b = bubble(96, 26, 132, 104, "", "L")
    vm = vend(116, 38, 44, 80)
    angry = '<circle cx="196" cy="74" r="20" fill="%s"/>' % SKIN + face(196, 74, 0.8, "angry") + text(178, 46, "!", 16, RED, 900)
    kids = P(150, 230, 0.55, BLUE, "smile") + P(200, 230, 0.55, ORANGE, "surprised")
    return frame("anecdote", "#f5f1ff", p + b + vm + angry + kids, "#e2dcf5", 214)

@scene("catastrophe")
def _():
    smoke = cloud(80, 50, 1.3, "#6b7280") + cloud(150, 36, 1.1, "#4b5563") + cloud(190, 70, 0.9, "#6b7280")
    oven = '<rect x="110" y="100" width="110" height="104" rx="8" fill="#cfd6e3"/><rect x="122" y="124" width="86" height="56" rx="6" fill="#2c3157"/>'
    cake = '<path d="M140 168 v-14 h50 v14z" fill="#3b2a1f"/>' + flame(150, 156, 0.4) + flame(178, 156, 0.45)
    p = P(56, 214, 0.85, ORANGE, "shock", arms=[("L", -130, 30), ("R", -50, 30)])
    return frame("catastrophe", "#fff0ea", smoke + oven + cake + p + text(56, 104, "!!", 20, RED, 900), "#f3d6c9", 204)

@scene("insoluble")
def _():
    p, h, _ = person(80, 214, 0.9, BLUE, "dizzy", arms=[("R", -10, 40), ("L", 160, 26)])
    sheet = '<path d="M120 120 C140 90 190 96 200 120 C222 130 214 170 190 176 C170 196 130 186 122 166 C100 156 104 130 120 120Z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M134 132 q20 10 40 -6 M136 156 q24 -12 50 6 M160 120 q-4 30 10 50" stroke="#c7cbe0" stroke-width="3" fill="none"/>'
    return frame("insoluble", "#f4f6fb", sheet + p + text(150, 70, "?", 26, PURPLE, 900) + text(184, 56, "?", 20, PURPLE, 900) + text(210, 86, "?", 22, PURPLE, 900), "#dde3ee", 214)

@scene("intimidate")
def _():
    g = goose(70, 200, 1.15)
    p = P(190, 214, 0.75, BLUE, "scared", arms=[("L", -130, 26), ("R", -50, 26)])
    return frame("intimidate", "#eaf5e4", g + motion(186, 90, 3, GRAY, -14, 8) + p + text(130, 52, "HONK!", 20, ORANGE, 900) + sweat(214, 120), "#cfe6c2", 200)

@scene("mediator")
def _():
    win = '<rect x="80" y="26" width="80" height="60" rx="4" fill="#cfe3f5" stroke="%s" stroke-width="5"/>' % BROWN + chair(118, 200, 0.8)
    pl = P(34, 214, 0.75, ORANGE, "angry")
    pr = P(206, 214, 0.75, GREEN, "angry")
    pm = P(120, 214, 0.85, PURPLE, "calm", arms=[("L", -170, 40), ("R", -10, 40)])
    return frame("mediator", "#f4f2ec", win + pl + pr + pm + text(34, 110, "#", 20, RED, 900) + text(206, 110, "#", 20, RED, 900), "#e3ddd0", 210)

@scene("poach")
def _():
    t = tree(190, 210, 1.2) + bird(188, 120, 0.9, PINK) + star(214, 104, 6)
    thief, h, _ = person(110, 214, 0.75, "#3b3f55", "smirk", arms=[("R", -40, 34)])
    net = '<path d="M%s %s L%s %s" stroke="%s" stroke-width="4"/><circle cx="%s" cy="%s" r="14" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="3 3"/>' % (f(h["R"][0]), f(h["R"][1]), f(h["R"][0] + 22), f(h["R"][1] - 26), BROWN, f(h["R"][0] + 30), f(h["R"][1] - 36), GRAY)
    ranger, h2, (hx, hy, hr) = person(34, 214, 0.75, "#6b7a3a", "angry", arms=[("R", -30, 30)])
    hat = '<ellipse cx="%s" cy="%s" rx="26" ry="6" fill="#c9a26b"/><rect x="%s" y="%s" width="26" height="12" rx="5" fill="#c9a26b"/>' % (f(hx), f(hy - hr + 4), f(hx - 13), f(hy - hr - 8))
    return frame("poach", "#eef6ea", t + thief + net + ranger + hat + text(46, 64, "STOP!", 16, RED, 900), "#cfe3c4", 210)

@scene("precaution")
def _():
    p, h, _ = person(120, 214, 0.9, TEAL, "calm", arms=[("L", -120, 36), ("R", -60, 36)])
    u = umbrella(h["L"][0], h["L"][1] - 30, 1, BLUE) + umbrella(h["R"][0], h["R"][1] - 30, 1, RED) + umbrella(150, 150, 0.8, YELLOW, 30)
    return frame("precaution", "#f0f6fb", sun(206, 40, 16) + cloud(48, 40, 0.9) + p + u, "#d8e6f0", 214)

@scene("remnant")
def _():
    confetti = "".join('<rect x="%s" y="%s" width="7" height="4" rx="1" fill="%s" transform="rotate(%s %s %s)"/>' % (x, y, c, r, x, y) for x, y, c, r in ((30, 206, PINK, 20), (60, 220, YELLOW, -30), (100, 212, BLUE, 40), (150, 222, GREEN, -10), (190, 208, PURPLE, 60), (214, 226, ORANGE, 0), (80, 230, RED, 30)))
    balloon = '<ellipse cx="190" cy="70" rx="22" ry="28" fill="%s"/><path d="M190 98 q-8 30 6 60 q-10 20 0 50" stroke="%s" stroke-width="2" fill="none"/>' % (RED, GRAY)
    sleeper = '<g transform="translate(96 196) rotate(-90)">' + P(0, 0, 0.7, BLUE, "sleep") + '</g>'
    return frame("remnant", "#f6f0ff", balloon + sleeper + zzz(70, 140) + confetti, "#e4dbf5", 200)

@scene("shrewd")
def _():
    pl, hl, _ = person(50, 214, 0.85, ORANGE, "smirk", arms=[("R", -10, 34)])
    pr, hr_, _ = person(190, 214, 0.85, BLUE, "smile", arms=[("L", -170, 34)])
    carrot = '<g transform="translate(%s %s) rotate(30)"><path d="M0 -14 L6 14 L-6 14Z" fill="%s" transform="rotate(180)"/><path d="M-4 -16 l4 -10 l4 10" stroke="%s" stroke-width="3" fill="none"/></g>' % (f(hl["R"][0] + 10), f(hl["R"][1] - 4), ORANGE, GREEN)
    cookies = cookie(hr_["L"][0] - 8, hr_["L"][1] - 14, 11) + cookie(hr_["L"][0] - 22, hr_["L"][1] - 4, 11)
    arrows = arrow(100, 60, 140, 60, ORANGE, 5) + arrow(140, 84, 100, 84, "#a8734a", 5)
    return frame("shrewd", "#fff8ee", arrows + pl + pr + carrot + cookies + text(120, 40, "1 → 2", 14, GRAY, 900), "#f1e2c9", 210)

@scene("sluggish")
def _():
    p = P(70, 214, 0.85, BLUE, "tired")
    cal = '<rect x="160" y="30" width="56" height="50" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="160" y="30" width="56" height="16" rx="6" fill="%s"/>' % RED + text(188, 70, "MON", 15, INK, 900)
    cups = "".join('<path d="M%s 140 h18 l-3 22 h-12z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % x for x in (130, 156))
    return frame("sluggish", "#f2f4f8", cal + p + cups + snail(178, 206, 0.9) + text(124, 96, "…", 22, GRAY, 900), "#dfe3ea", 206)

@scene("diligent")
def _():
    board = '<rect x="110" y="30" width="116" height="140" rx="8" fill="#2f4a3a"/>' + text(168, 56, "MENU", 16, "#fff", 900) + "".join('<path d="M124 %s h60" stroke="#fff" stroke-width="3" opacity=".7"/><circle cx="208" cy="%s" r="4" fill="%s"/>' % (y, y, YELLOW) for y in (80, 102, 124, 146))
    p, h, _ = person(64, 214, 0.85, ORANGE, "think", arms=[("R", -30, 40)])
    note = book(36, 186, 0.6, BLUE)
    return frame("diligent", "#fbf6ee", board + p + magnifier(h["R"][0] + 10, h["R"][1] - 14, 1.1) + note, "#efe3cc", 210)

@scene("forge")
def _():
    paper = '<rect x="40" y="30" width="140" height="170" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M56 %s h108" stroke="#dde3ee" stroke-width="5"/>' % y for y in (56, 74, 92, 110))
    sig = '<path d="M60 160 c10 -30 18 10 26 -12 c6 -16 12 18 20 0 c8 -14 14 10 30 -4" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % BLUE + text(110, 186, "Smiht", 14, BLUE, 700)
    circ = '<ellipse cx="110" cy="181" rx="34" ry="13" fill="none" stroke="%s" stroke-width="3"/>' % RED
    pen = '<g transform="translate(196 150) rotate(30)"><rect x="-5" y="-40" width="10" height="50" rx="3" fill="%s"/><path d="M-5 10 l5 10 l5 -10z" fill="%s"/></g>' % (INK, YELLOW)
    return frame("forge", "#f4f6fb", paper + sig + circ + pen + text(200, 60, "?!", 20, RED, 900))

@scene("idle")
def _():
    tm = '<path d="M40 190 L190 170 L200 186 L50 206Z" fill="#3b3f55"/><path d="M180 172 V90 M200 186 V98" stroke="#64748b" stroke-width="7" stroke-linecap="round"/><rect x="170" y="78" width="44" height="22" rx="4" fill="#64748b"/>'
    shirt = '<path d="M186 104 l8 -6 h14 l8 6 l-5 8 l-4 -3 v26 h-20 v-26 l-4 3z" fill="%s"/>' % PINK
    web = '<path d="M214 100 l20 -20 M214 100 l24 0 M214 100 l14 18 M222 92 q6 8 10 8 M226 104 q4 -6 2 -14" stroke="%s" stroke-width="1.5" fill="none"/>' % GRAY
    dust = "".join('<circle cx="%s" cy="%s" r="%s" fill="#c7cbe0"/>' % (x, y, r) for x, y, r in ((80, 186, 3), (110, 182, 2.5), (140, 178, 3), (96, 196, 2)))
    return frame("idle", "#f2f2f5", tm + shirt + web + dust + zzz(60, 90, GRAY), "#e0e0e8", 206)

@scene("industrialize")
def _():
    smoke = cloud(70, 40, 0.8, "#cfd6e3") + cloud(150, 30, 0.7, "#cfd6e3")
    fac = '<path d="M20 170 V110 l40 24 V110 l40 24 V110 l40 24 V170Z" fill="#8892a6"/><rect x="60" y="60" width="16" height="60" fill="#64748b"/><rect x="140" y="50" width="16" height="70" fill="#64748b"/><rect x="170" y="100" width="50" height="70" fill="#a3acbd"/>'
    rail = '<path d="M0 200 H240 M0 212 H240" stroke="#5b4636" stroke-width="3"/>' + "".join('<rect x="%s" y="198" width="5" height="16" fill="#7a5a44"/>' % x for x in range(6, 240, 18))
    train = '<g transform="translate(70 186)"><rect x="0" y="-26" width="60" height="26" rx="4" fill="%s"/><rect x="40" y="-42" width="20" height="18" fill="%s"/><rect x="6" y="-36" width="10" height="12" fill="%s"/><circle cx="12" cy="2" r="7" fill="%s"/><circle cx="46" cy="2" r="7" fill="%s"/></g>' % (RED, RED, INK, INK, INK)
    return frame("industrialize", "#eef2f7", smoke + fac + gear(196, 130, 12, YELLOW) + rail + train, "#d8dde6", 190)

@scene("inhospitable")
def _():
    dust = "".join('<circle cx="%s" cy="%s" r="%s" fill="#b7bfcc" opacity=".8"/>' % (x, y, r) for x, y, r in ((50, 200, 10), (66, 204, 7), (170, 210, 9), (184, 206, 6), (120, 216, 8)))
    socks = "".join('<g transform="translate(%s %s) rotate(%s)"><path d="M-6 -16 h12 v14 h8 a6 6 0 0 1 0 12 h-20z" fill="%s"/></g>' % (x, y, r, c) for x, y, r, c in ((96, 196, -20, RED), (146, 200, 30, BLUE), (210, 190, 70, GREEN), (40, 170, 10, PURPLE)))
    plant = pot(120, 150, 0.8) + flower_(120, 122, 0.8, GRAY, 26)
    return frame("inhospitable", "#efece6", '<rect x="150" y="40" width="70" height="56" fill="#d9d3c7"/>' + plant + dust + socks + cross(196, 60, 0.8), "#ddd6c9", 180)

@scene("intermittently")
def _():
    screen = '<rect x="30" y="20" width="180" height="96" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="38" y="28" width="164" height="80" fill="#fff6c2"/>'
    proj = '<rect x="96" y="132" width="48" height="24" rx="5" fill="#64748b"/><circle cx="120" cy="144" r="7" fill="%s"/>' % YELLOW
    wave = '<path d="M20 214 H50 V186 H80 V214 H130 V186 H150 V214 H200 V186 H220" stroke="%s" stroke-width="4" fill="none" stroke-linejoin="round"/>' % ORANGE
    return frame("intermittently", "#f2f4f8", screen + proj + wave + text(65, 180, "ON", 11, ORANGE, 900) + text(140, 180, "ON", 11, ORANGE, 900) + text(105, 228, "OFF", 11, GRAY, 900) + text(175, 228, "OFF", 11, GRAY, 900))

@scene("lure")
def _():
    bed = '<rect x="110" y="120" width="130" height="34" rx="6" fill="%s"/><rect x="110" y="154" width="130" height="10" fill="#7a4f2f"/><rect x="116" y="164" width="10" height="46" fill="#7a4f2f"/><rect x="110" y="164" width="130" height="46" fill="#3b2a1f" opacity=".85"/>' % PINK
    eyes = '<circle cx="160" cy="190" r="5" fill="%s"/><circle cx="178" cy="190" r="5" fill="%s"/>' % (YELLOW, YELLOW)
    p, h, _ = person(46, 214, 0.85, BLUE, "smile", arms=[("R", 10, 40)])
    string = '<path d="M%s %s L%s %s" stroke="%s" stroke-width="2"/>' % (f(h["R"][0]), f(h["R"][1]), f(h["R"][0] + 20), 186, GRAY)
    tuna = fish(h["R"][0] + 22, 196, 0.9, "#e86a7a")
    return frame("lure", "#f6f2ec", bed + eyes + p + string + tuna + text(200, 100, "?", 20, GRAY, 900), "#e7dccb", 210)

@scene("traumatic")
def _():
    pizza = '<ellipse cx="150" cy="200" rx="50" ry="12" fill="#e8b85a"/>' + "".join('<circle cx="%s" cy="%s" r="5" fill="%s"/>' % (x, y, RED) for x, y in ((96, 204), (204, 198), (110, 192), (190, 210)))
    boxx = '<path d="M140 180 l30 -60 h60 l-30 60z" fill="#d6a56f"/>'
    p = P(60, 214, 0.85, ORANGE, "shock", arms=[("L", -120, 28), ("R", -60, 28)])
    return frame("traumatic", "#fff3ec", boxx + p + pizza + heart(60, 50, 1.2, RED, True) + text(170, 80, "NO…", 18, RED, 900), "#f2dccd", 210)

@scene("yearn")
def _():
    desk = '<rect x="20" y="170" width="140" height="10" fill="%s"/><rect x="40" y="160" width="40" height="12" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % BROWN
    p = P(90, 176, 0.75, BLUE, "worried")
    th = thought(176, 70, 110, 80) + '<circle cx="128" cy="120" r="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="118" cy="136" r="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    bed = '<rect x="132" y="60" width="44" height="16" rx="4" fill="%s"/><rect x="132" y="54" width="14" height="8" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/><rect x="132" y="76" width="44" height="6" fill="#7a4f2f"/>' % PINK
    bowl = '<path d="M186 64 h40 a20 18 0 0 1 -40 0z" fill="%s"/><path d="M192 58 q4 -10 8 0 q4 -10 8 0 q4 -10 8 0" stroke="%s" stroke-width="2.5" fill="none"/>' % (RED, GRAY)
    return frame("yearn", "#f2f6ff", th + bed + bowl + desk + p + text(60, 154, "TEST", 10, INK, 900), "#dbe4f5", 180)

@scene("acute")
def _():
    p = P(80, 214, 0.9, RED, "worried", arms=[("L", 30, 26), ("R", 150, 26)])
    bolt = '<path d="M80 150 l-8 10 h10 l-8 12" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round" stroke-linecap="round"/>' % "#fff"
    dogs = plate(180, 190, 0.9) + hotdog(180, 180, 0.8) + hotdog(176, 168, 0.8) + hotdog(182, 156, 0.8)
    return frame("acute", "#fff0ee", p + bolt + dogs + text(140, 70, "!!", 22, RED, 900) + sweat(110, 100), "#f6d5d1", 210)

@scene("autobiography")
def _():
    bk = '<rect x="60" y="30" width="120" height="170" rx="8" fill="%s"/><rect x="60" y="30" width="14" height="170" fill="#000" opacity=".15"/>' % PURPLE
    pic = '<circle cx="127" cy="100" r="34" fill="#fff"/><circle cx="127" cy="100" r="24" fill="%s"/>' % SKIN + face(127, 100, 0.9, "proud") + '<path d="M103 94 C103 70 151 70 151 94 C140 84 114 84 103 94Z" fill="%s"/>' % HAIR
    title = text(127, 160, "MY LIFE", 16, "#fff", 900) + '<path d="M96 174 h62" stroke="#fff" stroke-width="3" opacity=".6"/>'
    pen = '<g transform="translate(200 160) rotate(30)"><rect x="-5" y="-40" width="10" height="50" rx="3" fill="%s"/><path d="M-5 10 l5 10 l5 -10z" fill="%s"/></g>' % (ORANGE, INK)
    return frame("autobiography", "#f5f1ff", bk + pic + title + pen)

@scene("bashful")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.95, PINK, "happy", arms=[("R", -110, 30)], hairstyle="long")
    blush = '<ellipse cx="%s" cy="%s" rx="7" ry="4" fill="#ff8fb1" opacity=".8"/><ellipse cx="%s" cy="%s" rx="7" ry="4" fill="#ff8fb1" opacity=".8"/>' % (f(hx - 13), f(hy + 7), f(hx + 13), f(hy + 7))
    b = bubble(130, 40, 100, 40, "Great job!", "R", 13)
    p2 = P(200, 214, 0.7, BLUE, "smile", arms=[("L", -60, 24)])
    return frame("bashful", "#fff2f6", p + blush + b + p2 + '<path d="M120 100 q4 -6 8 0 q4 -6 8 0" stroke="%s" stroke-width="2.5" fill="none"/>' % PINK, "#f6d9e3", 214)

@scene("contradictory")
def _():
    p = P(120, 214, 0.85, ORANGE, "smirk")
    b1 = bubble(10, 30, 100, 64, "", "R")
    b2 = bubble(130, 30, 100, 64, "", "L")
    bus = lambda x, y: '<g transform="translate(%s %s)"><rect x="-26" y="-14" width="52" height="26" rx="5" fill="%s"/><rect x="-20" y="-8" width="10" height="8" fill="#e8f4ff"/><rect x="-6" y="-8" width="10" height="8" fill="#e8f4ff"/><rect x="8" y="-8" width="10" height="8" fill="#e8f4ff"/><circle cx="-14" cy="12" r="5" fill="%s"/><circle cx="14" cy="12" r="5" fill="%s"/></g>' % (x, y, YELLOW, INK, INK)
    c1 = bus(48, 60) + clock(90, 50, 10, (0, -0.6), (0.5, 0))
    c2 = '<g opacity=".35">' + bus(170, 60) + '</g>' + cross(176, 58, 0.9)
    return frame("contradictory", "#fff8ee", b1 + b2 + c1 + c2 + p + text(120, 112, "≠", 26, RED, 900), "#f1e2c9", 214)

@scene("exaggeration")
def _():
    p, h, (hx, hy, hr) = person(50, 214, 0.85, BLUE, "love")
    sniff = "".join('<path d="M%s %s q10 -6 20 0 t20 0" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round" opacity="%s"/>' % (x, y, YELLOW, o) for x, y, o in ((84, 120, 1), (124, 112, .7), (164, 104, .5)))
    curry = '<path d="M180 150 h52 a26 20 0 0 1 -52 0z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M186 152 h40 a20 12 0 0 1 -40 0z" fill="#c9862c"/><circle cx="196" cy="154" r="4" fill="%s"/><path d="M196 132 q4 -8 0 -14 M210 132 q4 -8 0 -14" stroke="%s" stroke-width="2.5" fill="none"/>' % (ORANGE, GRAY)
    dist = '<path d="M60 186 H220" stroke="%s" stroke-width="2.5" stroke-dasharray="6 5"/>' % GRAY + text(140, 200, "1 km", 16, INK, 900)
    return frame("exaggeration", "#fff8ea", p + sniff + curry + dist, "#f1e4c6", 214)

@scene("nauseous")
def _():
    cup = lambda x, y, c: '<g transform="translate(%s %s)"><path d="M-30 -24 h60 l-8 30 h-44z" fill="%s"/><ellipse cx="0" cy="-24" rx="30" ry="6" fill="#fff" opacity=".6"/><rect x="-14" y="6" width="28" height="6" rx="3" fill="%s"/></g>' % (x, y, c, c)
    spin = '<path d="M40 210 a80 20 0 1 0 160 0" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="6 5"/>' % GRAY
    p, h, (hx, hy, hr) = person(120, 174, 0.75, ORANGE, "dizzy", skin="#c9e8b0")
    return frame("nauseous", "#f3f9f0", spin + cup(50, 196, PINK) + cup(196, 196, BLUE) + p + cup(120, 196, YELLOW) + arrow(30, 120, 30, 80, GRAY, 4) + arrow(210, 80, 210, 120, GRAY, 4) + text(170, 60, "@_@", 16, GREEN, 900), "#d8ecd0", 216)

@scene("quest")
def _():
    path = '<path d="M40 200 C80 160 40 120 100 110 C160 100 120 60 190 56" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="8 7"/>' % RED
    bread = '<path d="M170 60 C170 28 222 28 222 60Z" fill="#f3d27a"/><rect x="168" y="58" width="56" height="8" rx="4" fill="#e0b453"/><path d="M182 36 l24 22 M196 32 l20 20 M180 50 l12 10 M210 34 l-26 24 M220 46 l-14 12 M190 32 l-12 12" stroke="#d9a520" stroke-width="2" fill="none"/>' + star(222, 24, 8)
    p, h, _ = person(40, 220, 0.6, GREEN, "think", arms=[("R", -30, 30)])
    return frame("quest", "#f7f1df", '<rect x="0" y="0" width="240" height="240" fill="#f7f1df"/>' + tree(160, 200, 0.6) + tree(220, 220, 0.5) + '<path d="M90 160 l20 -30 l20 30z" fill="#b7a88a"/>' + path + bread + p + magnifier(h["R"][0] + 8, h["R"][1] - 10, 0.8))

@scene("ridicule")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.85, BLUE, "worried")
    hat = '<rect x="%s" y="%s" width="36" height="70" rx="4" fill="%s"/><rect x="%s" y="%s" width="60" height="8" rx="4" fill="%s"/><circle cx="%s" cy="%s" r="7" fill="%s"/>' % (f(hx - 18), f(hy - hr - 72), PURPLE, f(hx - 30), f(hy - hr - 6), PURPLE, f(hx), f(hy - hr - 78), YELLOW)
    l = P(36, 214, 0.7, ORANGE, "happy", arms=[("R", -20, 30)])
    r = P(204, 214, 0.7, GREEN, "happy", arms=[("L", -160, 30)])
    return frame("ridicule", "#f2f6ff", p + hat + l + r + text(36, 100, "haha", 14, ORANGE, 900) + text(204, 100, "haha", 14, GREEN, 900), "#dbe4f5", 210)

@scene("appreciative")
def _():
    bx = '<path d="M110 150 h100 v54 h-100z" fill="#d6a56f"/><path d="M110 150 l-16 -18 M210 150 l16 -18" stroke="#c4925a" stroke-width="8" stroke-linecap="round"/>'
    c = cat(150, 166, 1.1, "#f2a65a", "half")
    toy = '<g transform="translate(56 176)"><circle r="16" fill="%s"/><path d="M-16 0 h32 M0 -16 v32" stroke="#fff" stroke-width="3"/><path d="M14 -10 l16 -14" stroke="%s" stroke-width="2"/><rect x="26" y="-34" width="28" height="14" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/></g>' % (PINK, GRAY) + text(96, 154, "$$$", 10, GREEN, 900)
    return frame("appreciative", "#fbf4ea", toy + c + bx + heart(206, 70, 1.1, RED), "#efe0c8", 204)

@scene("avail")
def _():
    vm = vend(120, 50, 80, 150)
    p = P(60, 214, 0.85, ORANGE, "angry", arms=[("R", -10, 36)])
    shake = '<path d="M206 70 q8 10 0 20 q-8 10 0 20 M216 80 q6 8 0 16" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % GRAY
    return frame("avail", "#f2f4f8", vm + shake + p + text(160, 186, "…", 18, "#fff", 900) + clock(40, 50, 18, (0, -0.6), (0.6, 0)) + text(80, 54, "10 min", 12, GRAY, 900), "#dfe3ea", 204)

@scene("batch")
def _():
    oven = '<rect x="140" y="70" width="90" height="130" rx="8" fill="#cfd6e3"/><rect x="150" y="96" width="70" height="60" rx="6" fill="#2c3157"/><path d="M160 130 q8 -6 16 0 q8 -6 16 0 q8 -6 16 0" stroke="%s" stroke-width="3" fill="none"/>' % ORANGE
    tray = '<rect x="14" y="150" width="120" height="10" rx="3" fill="#94a3b8"/>' + "".join(cookie(30 + i * 22, 140, 10) for i in range(5)) + "".join(cookie(41 + i * 22, 120, 10) for i in range(4))
    mitt = '<path d="M134 150 q14 -6 18 6 q-4 10 -18 6z" fill="%s"/>' % RED
    return frame("batch", "#fff7ea", oven + tray + mitt + text(74, 84, "1st", 18, ORANGE, 900) + '<path d="M60 96 q10 -8 20 0" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY, "#f1e2c9", 200)

@scene("conceal")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.95, BLUE, "sleep", arms=[("L", -60, 30), ("R", -120, 30)])
    yawn = '<ellipse cx="%s" cy="%s" rx="7" ry="9" fill="%s"/>' % (f(hx), f(hy + 10), INK)
    bk = '<rect x="80" y="%s" width="80" height="54" rx="4" fill="%s"/><path d="M120 %s v54" stroke="#fff" stroke-width="3"/>' % (f(hy + 2), GREEN, f(hy + 2))
    return frame("conceal", "#eef8f1", p + yawn + bk + text(184, 72, "fuaa…", 14, GRAY, 900), "#d4ecdd", 214)

@scene("immerse")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.85, ORANGE, "love", arms=[("L", -40, 30), ("R", -140, 30)])
    comic = '<rect x="%s" y="%s" width="60" height="44" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M%s %s v44 M%s %s h60" stroke="#c7cbe0" stroke-width="2"/>' % (f(hx - 30), f(hy + 22), f(hx), f(hy + 22), f(hx - 30), f(hy + 44)) + star(hx - 14, hy + 34, 6, RED)
    stop = sign(14, 70, 32, 22, "BUS", "#fff", BLUE, 10)
    bus = '<g transform="translate(176 170)"><rect x="-44" y="-40" width="88" height="44" rx="8" fill="%s"/>' % YELLOW + "".join('<rect x="%s" y="-32" width="14" height="14" rx="2" fill="#e8f4ff"/>' % x for x in (-36, -16, 4, 24)) + '<circle cx="-24" cy="6" r="8" fill="%s"/><circle cx="24" cy="6" r="8" fill="%s"/></g>' % (INK, INK)
    return frame("immerse", "#f2f6ff", stop + bus + motion(128, 140, 3, GRAY, -14, 12) + p + comic, "#dbe4f5", 214)

@scene("prone")
def _():
    p = P(186, 214, 0.8, TEAL, "smile", legs=True)
    trail = umbrella(120, 186, 0.7, BLUE, 80) + '<path d="M74 196 h20 v8 h-20z" fill="%s"/>' % ORANGE + '<path d="M40 190 l16 -4 l4 16 l-16 4z" fill="%s"/>' % PINK + umbrella(30, 140, 0.6, RED, -60)
    return frame("prone", "#f0f6fb", motion(150, 150, 3, GRAY, -14, 10) + trail + p + text(96, 80, "?", 22, GRAY, 900) + text(46, 100, "?", 18, GRAY, 900), "#d8e6f0", 214)

@scene("verge")
def _():
    cliff = '<path d="M0 120 H130 L140 240 H0Z" fill="#a8906a"/><path d="M0 120 H130" stroke="#6bbf59" stroke-width="10"/>'
    p = P(108, 120, 0.7, ORANGE, "scared", arms=[("L", -150, 30), ("R", -30, 30)])
    return frame("verge", "#e6f1fb", '<rect x="130" y="180" width="110" height="60" fill="#6fb8e8"/>' + cloud(190, 60, 0.8) + cliff + p + text(150, 80, "!", 24, RED, 900))

@scene("depiction")
def _():
    easel = '<path d="M70 210 L100 60 M170 210 L140 60 M120 60 V210" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % BROWN
    canvas = '<rect x="56" y="34" width="128" height="140" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M80 160 L120 96 L160 160Z" fill="%s"/>' % RED
    hero, h, _ = person(120, 160, 0.55, BLUE, "proud", arms=[("L", -140, 26), ("R", -40, 26)])
    return frame("depiction", "#f6f2ec", easel + canvas + hero + star(120, 136, 7) + star(76, 54, 6) + star(164, 60, 6), "#e7dccb", 210)

@scene("familiarize")
def _():
    v = vacuum(170, 206, 1)
    c = cat(60, 206, 1, "#f2a65a")
    p = P(126, 206, 0.7, PURPLE, "smile", arms=[("L", -170, 26)])
    return frame("familiarize", "#f6f2ff", v + p + c + text(110, 60, "hello?", 14, PURPLE, 900) + text(40, 130, "?", 20, GRAY, 900), "#e4dcf5", 206)

@scene("indicative")
def _():
    paper = lambda x, y, r: '<g transform="translate(%s %s) rotate(%s)"><rect x="-40" y="-50" width="80" height="100" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-28 -30 h56 M-28 -14 h40 M-28 2 h50" stroke="#dde3ee" stroke-width="4"/><circle cx="12" cy="26" r="16" fill="none" stroke="#a8734a" stroke-width="4" opacity=".6"/></g>' % (x, y, r)
    mug = '<path d="M180 140 h40 v50 a8 8 0 0 1 -8 8 h-24 a8 8 0 0 1 -8 -8z" fill="%s"/><path d="M220 150 q14 0 14 14 q0 14 -14 14" stroke="%s" stroke-width="5" fill="none"/>' % (RED, RED)
    return frame("indicative", "#f6f2ec", paper(60, 110, -8) + paper(120, 120, 6) + mug + text(140, 40, "again…", 14, GRAY, 900), "#e7dccb", 200)


def seagull(x, y, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return ('<g transform="%s"><ellipse cx="0" cy="0" rx="18" ry="10" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="14" cy="-8" r="8" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M21 -8 l10 2 l-10 3z" fill="%s"/><circle cx="16" cy="-10" r="1.8" fill="%s"/>'
            '<path d="M-4 -4 C-14 -30 -34 -30 -40 -20 C-30 -18 -18 -10 -8 0z" fill="#cfd6e3"/></g>') % (t, YELLOW, INK)
def ship(x, y, s=1, c=BROWN, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><path d="M-50 0 H50 L38 24 H-38Z" fill="%s"/><path d="M0 0 V-50" stroke="%s" stroke-width="4"/><path d="M2 -48 L30 -10 H2Z" fill="#f4efe2"/></g>' % (x, y, rot, s, c, c)


@scene("boundary")
def _():
    bed = '<rect x="20" y="120" width="200" height="70" rx="10" fill="#cfe3f5"/><rect x="20" y="190" width="200" height="12" fill="#7a4f2f"/><path d="M120 110 V194" stroke="%s" stroke-width="4" stroke-dasharray="8 6"/>' % RED
    c = cat(110, 156, 1, "#f2a65a")
    p = P(184, 150, 0.6, BLUE, "worried")
    return frame("boundary", "#f2f6ff", bed + p + c + text(120, 100, "←|→", 16, RED, 900), "#dbe4f5", 202)

@scene("feeble")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.9, ORANGE, "tired", arms=[("R", -70, 30), ("L", 90, 30)])
    bib = '<rect x="96" y="160" width="28" height="22" rx="3" fill="#fff"/>' + text(110, 176, "42", 11, INK, 900)
    crowd = "".join('<circle cx="%s" cy="60" r="10" fill="%s"/>' % (x, c) for x, c in ((20, PINK), (46, BLUE), (196, GREEN), (222, YELLOW)))
    return frame("feeble", "#f2f6ff", crowd + p + bib + sweat(140, 100) + text(160, 90, "…hi", 14, GRAY, 900) + '<path d="M%s %s q4 -6 0 -12" stroke="%s" stroke-width="2" fill="none"/>' % (f(h["R"][0] + 10), f(h["R"][1]), GRAY), "#dbe4f5", 214)

@scene("harass")
def _():
    sea = '<rect x="0" y="150" width="240" height="20" fill="#6fb8e8"/>'
    p, h, _ = person(80, 214, 0.85, BLUE, "worried", arms=[("R", -60, 30)], legs=True)
    fry = '<rect x="%s" y="%s" width="5" height="20" fill="%s" transform="rotate(10 %s %s)"/>' % (f(h["R"][0] - 2), f(h["R"][1] - 22), YELLOW, f(h["R"][0]), f(h["R"][1]))
    gull = seagull(160, 80, 1.2, flip=True)
    return frame("harass", "#eef6fb", sea + p + fry + gull + motion(196, 70, 3, GRAY, 14, 8) + motion(40, 150, 3, GRAY, -14, 10) + text(150, 40, "SQUAWK!", 14, GRAY, 900), "#f1e4c6", 170)

@scene("magnify")
def _():
    menu = '<rect x="30" y="50" width="120" height="150" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(90, 74, "DESSERT", 13, PINK, 900) + "".join('<path d="M44 %s h70" stroke="#dde3ee" stroke-width="3"/>' % y for y in (94, 110, 126, 142, 158, 174))
    lens = '<circle cx="140" cy="130" r="44" fill="#fff" stroke="%s" stroke-width="8"/>' % INK + text(140, 124, "cake", 20, INK, 900) + text(140, 148, "¥300", 16, PINK, 900) + '<path d="M172 162 L212 202" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % BROWN
    return frame("magnify", "#fff4f8", menu + lens)

@scene("scatter")
def _():
    p = P(90, 214, 0.8, ORANGE, "shock", arms=[("L", -150, 30), ("R", -30, 30)], legs=True)
    papers = "".join('<rect x="%s" y="%s" width="22" height="28" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="1.5" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((20, 40, -20), (60, 20, 15), (120, 30, -10), (160, 60, 30), (200, 30, -30), (180, 110, 10), (30, 100, 40), (140, 150, -25), (200, 170, 20), (20, 170, -40)))
    return frame("scatter", "#f4f6fb", p + papers, "#dde3ee", 214)

@scene("soak")
def _():
    sink = '<rect x="30" y="110" width="180" height="90" rx="8" fill="#cfd6e3"/><rect x="40" y="120" width="160" height="70" rx="6" fill="#a7d8f5"/><path d="M180 110 V70 h-30" stroke="#94a3b8" stroke-width="8" fill="none" stroke-linecap="round"/>'
    pan = '<ellipse cx="110" cy="160" rx="44" ry="16" fill="#3b3f55"/><ellipse cx="110" cy="156" rx="36" ry="10" fill="#1f2233"/><path d="M154 158 H200" stroke="#3b3f55" stroke-width="8" stroke-linecap="round"/>'
    bubbles = "".join('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#fff" stroke-width="2"/>' % (x, y, r) for x, y, r in ((70, 140, 5), (90, 132, 3), (140, 136, 4), (160, 146, 3)))
    cal = calendar(60, 60, 0.9, False) + text(60, 92, "7 days", 12, GRAY, 900)
    return frame("soak", "#eef6fb", sink + pan + bubbles + cal, "#d8e6f0", 200)

@scene("tender")
def _():
    steak = plate(120, 170, 1.4) + '<path d="M80 166 C80 140 160 136 166 160 C170 176 90 186 80 166Z" fill="#a0522d"/><path d="M96 156 l50 -4 M100 166 l50 -4" stroke="#7a3a1f" stroke-width="3" fill="none"/>'
    fork = '<path d="M180 70 V140 M172 70 V90 M188 70 V90 M172 90 h16" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % GRAY
    p = P(34, 200, 0.62, ORANGE, "love")
    return frame("tender", "#fff6ee", p + steak + fork + heart(110, 60, 0.9) + text(140, 52, "soft…", 14, PINK, 900), "#f3e3d0", 196)

@scene("tragic")
def _():
    screen = '<rect x="20" y="20" width="200" height="90" rx="4" fill="#2c3157"/>' + heart(120, 66, 1.6, RED, True) + text(120, 102, "THE END", 11, "#fff", 900)
    p, h, (hx, hy, hr) = person(120, 230, 0.8, BLUE, "sad", arms=[("R", 120, 20)])
    tears = '<path d="M%s %s v18 M%s %s v18" stroke="#7cc4ff" stroke-width="4" stroke-linecap="round"/>' % (f(hx - 8), f(hy + 2), f(hx + 8), f(hy + 2))
    pop = '<path d="M150 190 h34 l-5 40 h-24z" fill="#fff"/><path d="M156 190 v40 M168 190 v40 M178 190 v40" stroke="%s" stroke-width="4"/>' % RED + "".join('<circle cx="%s" cy="%s" r="6" fill="#fff6c2"/>' % (x, y) for x, y in ((156, 186), (168, 182), (180, 186), (162, 178)))
    return frame("tragic", "#1f2233", screen + p + tears + pop)

@scene("arrogant")
def _():
    board = '<rect x="80" y="160" width="80" height="40" fill="#fff"/>' + "".join('<rect x="%s" y="%s" width="20" height="20" fill="#3b3f55"/>' % (80 + i * 20, 160 + ((i % 2) * 20)) for i in range(4))
    p, h, (hx, hy, hr) = person(56, 214, 0.85, PURPLE, "smirk", arms=[("L", 120, 24), ("R", 60, 24)])
    nose = '<path d="M%s %s l14 -10" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (f(hx + 4), f(hy + 4), INK)
    trophy = '<path d="M30 60 h30 v10 a15 15 0 0 1 -30 0z" fill="%s"/><rect x="40" y="84" width="10" height="8" fill="%s"/>' % (YELLOW, YELLOW)
    gm = P(186, 214, 0.75, PINK, "calm", hair="#cfd6e3", hairstyle="long")
    return frame("arrogant", "#f5f1ff", trophy + p + gm + board + text(96, 50, "Hmph!", 16, PURPLE, 900), "#e2dcf5", 210)

@scene("awkward")
def _():
    p1 = P(70, 214, 0.85, ORANGE, "worried", arms=[("R", -70, 34)])
    p2 = P(180, 214, 0.85, GREEN, "neutral")
    return frame("awkward", "#f6f6f2", p1 + p2 + text(120, 70, "…", 30, GRAY, 900) + sweat(98, 104) + text(180, 82, "?", 22, GRAY, 900), "#e4e4dc", 214)

@scene("dispatch")
def _():
    truck = '<g transform="translate(130 170)"><rect x="-70" y="-60" width="100" height="60" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M30 -40 h26 l16 20 v20 h-42z" fill="%s"/><rect x="38" y="-34" width="16" height="12" fill="#e8f4ff"/><circle cx="-40" cy="4" r="11" fill="%s"/><circle cx="46" cy="4" r="11" fill="%s"/></g>' % (BLUE, INK, INK)
    boxes = box(72, 128, 34, 30) + box(112, 128, 34, 30) + box(92, 120, 30, 10)
    return frame("dispatch", "#eef4fb", truck + boxes + motion(50, 140, 3, GRAY, -24, 12) + arrow(150, 50, 220, 50, ORANGE, 6), "#d8e2ee", 186)

@scene("litter")
def _():
    trash = '<path d="M40 200 l10 -10 l12 6z" fill="#94a3b8"/><rect x="150" y="196" width="18" height="10" rx="2" fill="%s" transform="rotate(20 150 196)"/><circle cx="200" cy="204" r="6" fill="#cfd6e3"/>' % RED
    p, h, _ = person(100, 214, 0.85, GREEN, "smile", arms=[("R", 60, 40)])
    bag = '<path d="M50 140 h34 l-4 60 h-26z" fill="#3b3f55"/>'
    return frame("litter", "#eef7ea", tree(210, 196, 0.8) + bag + p + trash + coin(h["R"][0] + 10, 200, 0.6) + star(h["R"][0] + 24, 180, 7), "#cfe3c4", 206)

@scene("overload")
def _():
    shelf = '<path d="M40 60 V210 M200 60 V210" stroke="%s" stroke-width="8"/><path d="M40 120 Q120 150 200 120" stroke="%s" stroke-width="8" fill="none"/>' % (BROWN, BROWN)
    bks = "".join(book(x, y, 0.55, c, r) for x, y, c, r in ((60, 108, RED, 0), (80, 116, BLUE, 0), (100, 120, GREEN, 0), (120, 122, ORANGE, 0), (140, 120, PURPLE, 0), (160, 116, PINK, 0), (180, 108, TEAL, 0), (90, 86, YELLOW, 90), (130, 90, RED, 90), (150, 66, BLUE, -90), (110, 62, GREEN, 90)))
    crack = '<path d="M116 136 l6 8 l-6 6" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("overload", "#f6f2ec", shelf + bks + crack + text(120, 186, "!!", 22, RED, 900), "#e7dccb", 210)

@scene("penetrate")
def _():
    walls = "".join('<rect x="%s" y="40" width="10" height="160" fill="#c9b89a"/>' % x for x in (70, 150))
    bowl = '<path d="M14 150 h44 a22 18 0 0 1 -44 0z" fill="%s"/>' % ORANGE
    smell = '<path d="M30 130 C60 100 90 140 120 110 S180 120 220 90" stroke="#b8a04a" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M30 145 C60 120 100 160 130 130 S190 140 220 120" stroke="#b8a04a" stroke-width="3" fill="none" stroke-linecap="round" opacity=".6"/>'
    p1 = P(110, 214, 0.55, BLUE, "worried")
    p2 = P(196, 214, 0.55, GREEN, "shock")
    return frame("penetrate", "#f6f2ec", walls + bowl + smell + p1 + p2, "#e7dccb", 210)

@scene("restrain")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, ORANGE, "happy", arms=[("R", -110, 40)])
    hand = '<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (f(hx), f(hy + 10), SKIN)
    ch = '<g transform="translate(180 200)">' + chair(0, 0, 0.8, GRAY) + '<circle cx="-12" cy="4" r="5" fill="%s"/><circle cx="16" cy="4" r="5" fill="%s"/></g>' % (INK, INK)
    return frame("restrain", "#fff8ee", p + hand + ch + motion(150, 160, 3, GRAY, -16, 10) + text(110, 66, "pfft", 14, ORANGE, 900), "#f1e2c9", 206)

@scene("tame")
def _():
    lunch = '<rect x="70" y="150" width="100" height="40" rx="8" fill="%s"/><rect x="70" y="146" width="100" height="10" rx="5" fill="#2c7fc0"/>' % BLUE
    birds = pigeon(96, 148, 0.9) + pigeon(146, 148, 0.9, flip=True) + pigeon(198, 206, 0.8, flip=True)
    return frame("tame", "#f2f6ff", lunch + birds + heart(120, 80, 0.9, PINK) + text(60, 80, "coo", 14, GRAY, 900), "#dbe4f5", 200)

@scene("abolish")
def _():
    cal = '<rect x="40" y="40" width="160" height="140" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="40" y="40" width="160" height="34" rx="10" fill="%s"/>' % RED + text(120, 140, "MON", 44, INK, 900)
    x = '<path d="M60 100 L180 160 M180 100 L60 160" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % RED
    return frame("abolish", "#fff2f2", cal + x + text(120, 214, "NO MORE", 16, RED, 900))

@scene("blunt")
def _():
    cake = '<rect x="50" y="130" width="120" height="60" rx="6" fill="#ffe2b8"/><path d="M50 140 Q110 120 170 140 V128 Q110 110 50 128Z" fill="#fff"/><circle cx="110" cy="116" r="7" fill="%s"/>' % RED
    squash = '<path d="M100 130 q10 20 20 0" stroke="#ffd0a0" stroke-width="6" fill="none"/>'
    knife = '<g transform="translate(150 70) rotate(40)"><rect x="-6" y="-50" width="12" height="40" rx="4" fill="%s"/><path d="M-8 -10 h16 v54 a8 8 0 0 1 -16 0z" fill="#cfd6e3"/></g>' % INK
    return frame("blunt", "#fff6ee", plate(110, 196, 1.6) + cake + squash + knife + text(200, 120, "?", 22, GRAY, 900) + text(60, 80, "squish", 13, ORANGE, 900), "#f3e3d0", 210)

@scene("coarse")
def _():
    towel = '<rect x="40" y="60" width="160" height="120" rx="6" fill="#ffe7a3"/>' + "".join('<circle cx="%s" cy="%s" r="2" fill="#c9a23d"/>' % (50 + (i * 37) % 150, 70 + (i * 23) % 100) for i in range(40))
    p, h, _ = person(110, 230, 0.6, BLUE, "worried", arms=[("R", -60, 26)])
    return frame("coarse", "#f6f4ec", towel + p + text(196, 50, "ouch", 13, RED, 900) + '<path d="M180 70 l6 -6 l6 6 l6 -6" stroke="%s" stroke-width="2.5" fill="none"/>' % RED)

@scene("cowardly")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.9, "#e8a64a", "scared", arms=[("L", -130, 26), ("R", -50, 26)])
    mane = "".join('<circle cx="%s" cy="%s" r="10" fill="#b4691f"/>' % (f(hx + math.cos(math.radians(a)) * (hr + 4)), f(hy + math.sin(math.radians(a)) * (hr + 4))) for a in range(0, 360, 30))
    mouse = '<g transform="translate(200 206)"><ellipse cx="0" cy="-8" rx="14" ry="9" fill="#9aa3b5"/><circle cx="12" cy="-14" r="6" fill="#9aa3b5"/><circle cx="10" cy="-20" r="4" fill="#ffc2d1"/><path d="M-14 -6 q-12 0 -12 -10" stroke="#9aa3b5" stroke-width="2" fill="none"/></g>'
    return frame("cowardly", "#fff8ea", mane + p + mouse + sweat(150, 110) + text(80, 66, "eek!", 16, ORANGE, 900), "#f1e4c6", 210)

@scene("friction")
def _():
    p = P(120, 196, 0.85, BLUE, "happy", arms=[("L", -170, 36), ("R", -10, 36)], legs=True)
    socks = '<rect x="98" y="192" width="18" height="10" rx="4" fill="#fff"/><rect x="124" y="192" width="18" height="10" rx="4" fill="#fff"/>'
    heat = '<path d="M60 200 h30 M50 210 h40" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % ORANGE
    return frame("friction", "#f6f2ec", motion(90, 120, 3, GRAY, -24, 12) + p + socks + heat + arrow(200, 214, 160, 214, RED, 5) + text(206, 194, "f", 18, RED, 900), "#d9c7a4", 200)

@scene("pierce")
def _():
    juice = '<rect x="80" y="100" width="70" height="100" rx="4" fill="%s"/><rect x="80" y="100" width="70" height="16" fill="#e8a64a"/>' % ORANGE + text(115, 160, "JUICE", 13, "#fff", 900)
    straw = '<path d="M110 100 L130 40" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % PINK
    spray = "".join('<circle cx="%s" cy="%s" r="%s" fill="#ffb84d"/>' % (x, y, r) for x, y, r in ((150, 40, 5), (170, 60, 4), (100, 30, 4), (180, 90, 6), (60, 70, 5), (40, 110, 4), (190, 130, 4)))
    return frame("pierce", "#fff8ee", juice + straw + spray + text(60, 40, "!", 22, RED, 900), "#f1e2c9", 200)

@scene("revolt")
def _():
    sign_ = sign(70, 30, 100, 34, "NO TEST!", RED, "#fff", 15, False) + '<rect x="117" y="64" width="6" height="40" fill="#64748b"/>'
    crowd = P(50, 214, 0.75, ORANGE, "angry", arms=[("R", -80, 34)]) + P(120, 214, 0.8, BLUE, "angry", arms=[("L", -100, 34), ("R", -80, 30)]) + P(190, 214, 0.75, GREEN, "angry", arms=[("L", -100, 34)])
    return frame("revolt", "#fff0ee", sign_ + crowd, "#f6d5d1", 210)

@scene("shelter")
def _():
    rain = "".join('<path d="M%s %s l-4 10" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % (x, y) for x in range(10, 240, 26) for y in (20, 60, 100) if not (40 < x < 200 and y > 50))
    t = tree(120, 210, 1.7)
    p = P(96, 210, 0.6, BLUE, "worried")
    birds = pigeon(150, 210, 0.7, flip=True) + pigeon(176, 210, 0.7, flip=True) + pigeon(200, 210, 0.7, flip=True)
    return frame("shelter", "#dfe7ef", cloud(60, 20, 1, "#94a3b8") + cloud(180, 20, 1, "#94a3b8") + rain + t + p + birds, "#c3d3bd", 210)

@scene("twist")
def _():
    jar = '<rect x="70" y="90" width="100" height="110" rx="14" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="3"/><rect x="64" y="70" width="112" height="26" rx="6" fill="%s"/>' % RED
    tab = '<path d="M176 80 h26 a8 8 0 0 1 0 16 h-26z" fill="%s"/>' % YELLOW + text(214, 76, "PULL", 11, INK, 900)
    rot = '<path d="M60 60 A70 30 0 0 1 180 60" stroke="%s" stroke-width="4" fill="none"/>' % ORANGE + '<path d="M180 60 l-12 -2 l6 10z" fill="%s"/>' % ORANGE
    jam = '<rect x="80" y="130" width="80" height="60" rx="8" fill="#c0396b"/>'
    return frame("twist", "#f6f2ec", jar + jam + tab + rot + text(40, 140, "?!", 18, RED, 900), "#e7dccb", 200)

@scene("vigorous")
def _():
    p, h, _ = person(120, 214, 0.9, RED, "angry", arms=[("L", -120, 40), ("R", -60, 40)], legs=True)
    db = lambda x, y: '<g transform="translate(%s %s)"><path d="M-16 0 h32" stroke="%s" stroke-width="6"/><rect x="-22" y="-12" width="10" height="24" rx="3" fill="%s"/><rect x="12" y="-12" width="10" height="24" rx="3" fill="%s"/></g>' % (f(x), f(y), INK, INK, INK)
    return frame("vigorous", "#fff0ea", p + db(*h["L"]) + db(*h["R"]) + sweat(156, 110) + sweat(84, 120) + motion(30, 160, 3, ORANGE, 14, 10) + motion(210, 160, 3, ORANGE, -14, 10), "#f3d6c9", 214)

@scene("appliance")
def _():
    mw = '<rect x="30" y="80" width="150" height="100" rx="10" fill="#cfd6e3"/><rect x="42" y="92" width="100" height="76" rx="6" fill="#2c3157"/><rect x="150" y="96" width="20" height="10" rx="2" fill="#7fd99a"/>' + "".join('<circle cx="160" cy="%s" r="4" fill="#94a3b8"/>' % y for y in (124, 140, 156))
    food = '<ellipse cx="92" cy="152" rx="30" ry="8" fill="#fff6c2"/>'
    fridge = '<rect x="192" y="40" width="44" height="160" rx="6" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="2"/><path d="M192 96 h44" stroke="#c7cbe0" stroke-width="2"/>'
    return frame("appliance", "#f4f6fb", mw + food + fridge + text(70, 60, "beep!", 14, GRAY, 900), "#dde3ee", 200)

@scene("collapse")
def _():
    sink = '<rect x="20" y="170" width="200" height="40" fill="#cfd6e3"/>'
    plates = "".join('<ellipse cx="%s" cy="%s" rx="30" ry="7" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((80, 166, 0), (82, 156, 3), (90, 144, 8), (104, 130, 16), (124, 112, 26), (150, 100, 40), (176, 96, 60)))
    return frame("collapse", "#f2f4f8", sink + plates + arrow(200, 60, 214, 130, RED, 5) + text(60, 80, "CRASH!", 18, RED, 900), "#dfe3ea", 210)

@scene("exceed")
def _():
    meter = '<rect x="40" y="40" width="40" height="160" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="46" y="20" width="28" height="174" rx="4" fill="%s"/><path d="M30 80 H90" stroke="%s" stroke-width="4" stroke-dasharray="6 4"/>' % (RED, INK)
    spk = '<rect x="130" y="80" width="60" height="100" rx="6" fill="#3b3f55"/><circle cx="160" cy="110" r="14" fill="#64748b"/><circle cx="160" cy="154" r="18" fill="#64748b"/>'
    waves = "".join('<path d="M%s 110 q14 30 0 60" stroke="%s" stroke-width="4" fill="none"/>' % (x, ORANGE) for x in (200, 214))
    return frame("exceed", "#fff4ec", meter + text(110, 76, "LIMIT", 11, INK, 900) + spk + waves, "#f3e1d3", 200)

@scene("imitate")
def _():
    bellx = '<g transform="translate(180 70)"><path d="M-24 20 C-24 -20 24 -20 24 20 h6 v8 h-60 v-8z" fill="%s"/><circle cx="0" cy="34" r="6" fill="%s"/></g>' % (YELLOW, BROWN)
    p = P(70, 214, 0.9, ORANGE, "surprised", arms=[("R", -60, 26)])
    b = bubble(110, 120, 120, 40, "DING-DONG!", "L", 14)
    eq = text(140, 80, "=", 26, GRAY, 900)
    return frame("imitate", "#fff8ee", bellx + eq + p + b, "#f1e2c9", 214)

@scene("remodel")
def _():
    cl = '<rect x="70" y="40" width="130" height="160" rx="4" fill="#d6a56f"/><rect x="80" y="50" width="110" height="140" fill="#fff6e6"/>'
    mat = '<rect x="88" y="150" width="96" height="30" rx="8" fill="%s"/><rect x="92" y="140" width="30" height="16" rx="6" fill="#fff" stroke="#c7cbe0"/>' % PINK + zzz(150, 120)
    lamp = '<circle cx="170" cy="70" r="8" fill="%s"/>' % YELLOW
    hammer = '<g transform="translate(40 150) rotate(-30)"><rect x="-3" y="-10" width="6" height="50" fill="%s"/><rect x="-14" y="-18" width="28" height="12" rx="3" fill="%s"/></g>' % (BROWN, GRAY)
    return frame("remodel", "#f6f2ec", cl + mat + lamp + hammer, "#e7dccb", 200)

@scene("riot")
def _():
    sign_ = sign(130, 24, 100, 34, "50% OFF", RED, "#fff", 15, False)
    bread = '<path d="M140 118 C140 90 190 90 190 118Z" fill="#f3d27a"/><path d="M150 100 l20 16 M164 96 l16 16 M178 98 l-20 18" stroke="#d9a520" stroke-width="2" fill="none"/>'
    crowd = "".join(P(x, 214 + dy, 0.6, c, k, arms=[("R", -50, 30)]) for x, dy, c, k in ((30, 0, ORANGE, "shock"), (70, 6, BLUE, "angry"), (110, 0, GREEN, "surprised"), (60, 20, PINK, "angry"), (100, 24, PURPLE, "shock")))
    return frame("riot", "#fff0ee", sign_ + bread + crowd + text(40, 60, "!!", 22, RED, 900) + text(196, 150, "!!", 22, RED, 900), "#f6d5d1", 214)

@scene("yield")
def _():
    water = '<rect x="0" y="120" width="240" height="120" fill="#6fb8e8"/>'
    p, h, _ = person(50, 120, 0.7, GREEN, "worried", arms=[("R", -40, 30)])
    rod = '<path d="M%s %s L190 40 L190 150" stroke="%s" stroke-width="3" fill="none"/>' % (f(h["R"][0]), f(h["R"][1]), BROWN)
    boot = '<path d="M176 150 h24 v30 h16 a8 8 0 0 1 0 16 h-40z" fill="#7a4f2f"/>'
    crab = '<g transform="translate(120 206)"><ellipse rx="12" ry="8" fill="%s"/><path d="M-12 -2 l-8 -8 M12 -2 l8 -8 M-8 6 l-6 6 M8 6 l6 6" stroke="%s" stroke-width="2.5"/><circle cx="-4" cy="-8" r="2" fill="%s"/><circle cx="4" cy="-8" r="2" fill="%s"/></g>' % (RED, RED, INK, INK)
    return frame("yield", "#eaf4fb", water + p + rod + boot + crab + text(120, 50, "3 hours…", 14, GRAY, 900) + clock(40, 30, 14, (0, -0.6), (0.6, 0)))

@scene("diminish")
def _():
    hill = '<path d="M0 220 L240 80 V240 H0Z" fill="#a9d18e"/>'
    p = P(110, 166, 0.6, ORANGE, "tired")
    bars = "".join('<rect x="%s" y="%s" width="14" height="%s" rx="3" fill="%s"/>' % (20 + i * 20, 70 - hh, hh, c) for i, (hh, c) in enumerate(((50, GREEN), (36, YELLOW), (22, ORANGE), (8, RED))))
    return frame("diminish", "#eef6fb", hill + bars + p + sweat(130, 90) + arrow(150, 150, 200, 120, GRAY, 4))

@scene("fierce")
def _():
    heater = '<rect x="98" y="120" width="44" height="80" rx="6" fill="%s"/>' % ORANGE + "".join('<path d="M106 %s h28" stroke="#ffd23f" stroke-width="4"/>' % y for y in (136, 150, 164, 178))
    ch = chair(160, 206, 0.8, BLUE)
    p1 = P(50, 214, 0.8, GREEN, "angry", arms=[("R", -10, 50)])
    p2 = P(210, 214, 0.8, PINK, "angry", arms=[("L", -170, 30)])
    return frame("fierce", "#eef2fb", heater + ch + p1 + p2 + '<path d="M110 70 l10 -16 l10 16 l10 -16" stroke="%s" stroke-width="4" fill="none"/>' % RED, "#d8deef", 206)

@scene("herd")
def _():
    road = '<rect x="0" y="160" width="240" height="50" fill="#a3acbd"/>'
    cows = cow(70, 196, 0.7) + cow(130, 190, 0.7) + cow(190, 200, 0.7)
    small = car(36, 206, 0.6, YELLOW)
    return frame("herd", "#eaf4e4", road + cows + small + text(120, 80, "moo", 16, GRAY, 900) + text(36, 170, "…", 16, GRAY, 900), "#c9e2b9", 210)

@scene("offensive")
def _():
    c = cat(80, 206, 1.2, "#f2a65a", "half")
    socks = '<g transform="translate(180 190)"><path d="M-14 -36 h16 v26 h12 a8 8 0 0 1 0 16 h-28z" fill="#9aa37a"/></g>'
    stink = "".join('<path d="M%s 140 q8 -10 0 -20 q-8 -10 0 -20" stroke="#8a9a3a" stroke-width="3" fill="none"/>' % x for x in (164, 180, 196))
    return frame("offensive", "#f5f4ec", c + socks + stink + text(80, 80, "!!", 20, RED, 900), "#e4e2d0", 206)

@scene("outdated")
def _():
    old = '<g transform="translate(80 120)"><rect x="-26" y="-60" width="52" height="120" rx="8" fill="#94a3b8"/><rect x="-18" y="-50" width="36" height="30" fill="#c8e6a0"/>' + "".join('<rect x="%s" y="%s" width="9" height="7" rx="2" fill="#e2e8f0"/>' % (-16 + c * 12, -6 + r * 12) for r in range(4) for c in range(3)) + '<path d="M18 -60 V-80" stroke="#64748b" stroke-width="5" stroke-linecap="round"/></g>'
    cob = '<path d="M30 40 l20 10 M30 40 l6 20 M30 40 l24 -2" stroke="%s" stroke-width="1.5" fill="none"/>' % GRAY
    cal = text(170, 110, "1999", 26, GRAY, 900)
    return frame("outdated", "#f2f2f5", old + cob + cal + text(170, 140, "call only", 13, GRAY, 800), "#e0e0e8", 200)

@scene("suspicious")
def _():
    door = '<rect x="170" y="60" width="56" height="140" rx="4" fill="%s"/><circle cx="180" cy="134" r="4" fill="%s"/>' % (BROWN, YELLOW)
    crumbs = "".join('<circle cx="%s" cy="%s" r="3.5" fill="#d99a52"/>' % (30 + i * 15, 192 - (i % 2) * 5) for i in range(10))
    plate_ = plate(36, 160, 0.6)
    eye = magnifier(100, 120, 1.4)
    return frame("suspicious", "#f6f2ec", door + plate_ + crumbs + eye + text(110, 60, "?", 26, PURPLE, 900), "#e7dccb", 200)

@scene("wreck")
def _():
    sea = '<rect x="0" y="0" width="240" height="240" fill="#2b6b99"/>'
    sand = '<path d="M0 200 Q120 180 240 200 V240 H0Z" fill="#d8c08a"/>'
    shp = ship(120, 186, 1.4, "#6b4a2f", -18) + '<path d="M90 170 l10 20 l-14 0z" fill="#2b6b99"/>'
    fishes = fish(40, 80, 1, YELLOW) + fish(200, 60, 0.8, ORANGE, True)
    bubbles = "".join('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#9fd3ff" stroke-width="2"/>' % (x, y, r) for x, y, r in ((150, 120, 5), (156, 100, 4), (150, 80, 3)))
    return frame("wreck", "#2b6b99", sea + sand + shp + fishes + bubbles)


def mouse_(x, base, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, base, -s if flip else s, s)
    return '<g transform="%s"><ellipse cx="0" cy="-10" rx="18" ry="11" fill="#9aa3b5"/><circle cx="16" cy="-16" r="8" fill="#9aa3b5"/><circle cx="12" cy="-24" r="5" fill="#ffc2d1"/><circle cx="20" cy="-17" r="1.8" fill="%s"/><path d="M-18 -8 q-14 0 -14 -12" stroke="#9aa3b5" stroke-width="2.5" fill="none"/></g>' % (t, INK)
def pizza_slice(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><path d="M0 30 L-22 -20 Q0 -30 22 -20Z" fill="#ffd27a"/><path d="M-22 -20 Q0 -30 22 -20" stroke="#d99a52" stroke-width="6" fill="none"/><circle cx="-6" cy="-6" r="4" fill="%s"/><circle cx="6" cy="6" r="4" fill="%s"/><circle cx="8" cy="-12" r="3.5" fill="%s"/></g>' % (x, y, rot, s, RED, RED, RED)
def doc_(x, y, w=70, h=90, rot=0, lines=4):
    return '<g transform="translate(%s %s) rotate(%s)"><rect x="%s" y="%s" width="%s" height="%s" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>%s</g>' % (x, y, rot, f(-w / 2), f(-h / 2), w, h, "".join('<path d="M%s %s h%s" stroke="#dde3ee" stroke-width="4"/>' % (f(-w / 2 + 10), f(-h / 2 + 16 + i * 14), f(w - 20)) for i in range(lines)))


@scene("bait")
def _():
    trap = '<rect x="90" y="180" width="110" height="16" rx="3" fill="#c9a26b"/><path d="M100 180 V150 H160" stroke="%s" stroke-width="4" fill="none"/>' % GRAY
    cheese = '<path d="M150 180 l30 -24 v24z" fill="%s"/><circle cx="168" cy="172" r="3" fill="#e0a100"/>' % YELLOW
    return frame("bait", "#f6f2ec", trap + cheese + mouse_(56, 200, 1.1) + '<path d="M80 170 q8 -8 16 0" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY + text(60, 140, "sniff", 13, GRAY, 900), "#e7dccb", 200)

@scene("defective")
def _():
    p, h, _ = person(80, 214, 0.85, BLUE, "shock", arms=[("R", -50, 34)])
    um = '<g transform="translate(%s %s)"><path d="M0 0 V-40" stroke="%s" stroke-width="3"/><path d="M0 -40 L-30 -80 Q-20 -60 -6 -70 L0 -40 L6 -70 Q20 -60 30 -80Z" fill="%s"/></g>' % (f(h["R"][0]), f(h["R"][1]), INK, RED)
    rain = "".join('<path d="M%s %s l-4 10" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % (x, y) for x in range(14, 240, 30) for y in (30, 80))
    return frame("defective", "#e8eef5", rain + p + um + text(200, 150, "!?", 20, RED, 900), "#cfd8e3", 214)

@scene("diagram")
def _():
    board = '<rect x="20" y="20" width="200" height="150" rx="6" fill="#2f4a3a"/>'
    orbits = "".join('<ellipse cx="120" cy="96" rx="%s" ry="%s" fill="none" stroke="#fff" stroke-width="1.5" opacity=".5"/>' % (r, r * 0.55) for r in (40, 64, 88))
    balls = '<circle cx="120" cy="96" r="16" fill="%s"/>' % YELLOW + "".join('<circle cx="%s" cy="%s" r="%s" fill="#a0522d"/>' % (x, y, r) for x, y, r in ((160, 96, 7), (68, 110, 9), (196, 84, 10)))
    p = P(200, 230, 0.6, ORANGE, "proud", arms=[("L", -150, 30)])
    return frame("diagram", "#f2f2f5", board + orbits + balls + p, "#e0e0e8", 200)

@scene("distress")
def _():
    shop = '<rect x="110" y="60" width="120" height="140" fill="#ffe2b8"/><path d="M104 60 h132 l-10 -26 h-112z" fill="%s"/><rect x="140" y="110" width="60" height="90" fill="%s"/>' % (ORANGE, BROWN)
    closed = sign(130, 120, 80, 26, "CLOSED", RED, "#fff", 13, False)
    p = P(56, 214, 0.85, BLUE, "sad", arms=[("L", -130, 26), ("R", -60, 26)])
    return frame("distress", "#eef0f5", shop + closed + p + cloud(56, 50, 0.7, "#94a3b8"), "#d8dce6", 210)

@scene("expel")
def _():
    lib = '<rect x="120" y="30" width="120" height="180" fill="#d9cbb5"/>' + text(180, 54, "LIBRARY", 13, BROWN, 900) + '<rect x="150" y="80" width="56" height="130" fill="#2c3157"/>'
    p = '<g transform="translate(90 214) rotate(-12)">' + P(0, 0, 0.8, ORANGE, "sleep") + '</g>'
    hand = '<path d="M150 150 H120" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % PURPLE
    return frame("expel", "#f2f2f5", lib + hand + p + zzz(40, 90) + motion(60, 170, 3, GRAY, -16, 10) + arrow(110, 196, 40, 196, RED, 5), "#e0e0e8", 210)

@scene("mutual")
def _():
    p = P(60, 214, 0.85, BLUE, "angry")
    d = dog(180, 210, 1.2, BROWN, sit=True)
    zap = '<path d="M100 120 l20 -10 l-6 14 l24 -10" stroke="%s" stroke-width="4" fill="none" stroke-linejoin="round"/>' % RED
    return frame("mutual", "#f6f2ec", p + d + zap + text(120, 70, "⇄", 26, RED, 900), "#e7dccb", 210)

@scene("prompt")
def _():
    smoke = cloud(180, 60, 1, "#94a3b8") + cloud(200, 30, 0.8, "#6b7280") + '<path d="M180 200 C170 160 200 140 180 90" stroke="#94a3b8" stroke-width="10" fill="none" stroke-linecap="round"/>'
    pan = '<path d="M150 190 h50 v10 h-50z" fill="#3b3f55"/>' + flame(176, 192, 0.5)
    p = P(70, 214, 0.85, ORANGE, "shock", arms=[("R", -20, 40)], legs=True)
    return frame("prompt", "#fff3ec", smoke + pan + p + text(60, 70, "!!", 22, RED, 900) + motion(36, 150, 3, GRAY, -14, 10), "#f2dccd", 214)

@scene("rotten")
def _():
    ban = '<path d="M50 130 Q120 220 200 120 Q190 140 196 118 Q120 180 56 120Z" fill="#a07a2a"/><path d="M50 130 Q120 220 200 120 Q120 196 50 130Z" fill="#8a6420"/><path d="M196 120 l10 -12" stroke="#3b2a1f" stroke-width="7" stroke-linecap="round"/><path d="M50 128 l-6 -4" stroke="#3b2a1f" stroke-width="6" stroke-linecap="round"/>' + "".join('<circle cx="%s" cy="%s" r="5" fill="#3b2a1f"/>' % (x, y) for x, y in ((90, 158), (124, 166), (160, 152), (110, 150)))
    flies = "".join('<g transform="translate(%s %s)"><circle r="4" fill="%s"/><ellipse cx="-4" cy="-5" rx="4" ry="2.5" fill="#dbeafe"/><ellipse cx="4" cy="-5" rx="4" ry="2.5" fill="#dbeafe"/></g>' % (x, y, INK) for x, y in ((90, 110), (140, 90), (170, 116)))
    stink = "".join('<path d="M%s 140 q8 -10 0 -20 q-8 -10 0 -20" stroke="#8a9a3a" stroke-width="3" fill="none"/>' % x for x in (110, 130, 150))
    return frame("rotten", "#f5f4ec", stink + ban + flies + text(60, 60, "APR", 14, GRAY, 900), "#e4e2d0", 196)

@scene("sanctuary")
def _():
    t = tree(80, 210, 1.5) + tree(190, 210, 1.2)
    nests = '<path d="M60 120 q20 14 40 0z" fill="#a8734a"/>' + bird(80, 112, 0.6, YELLOW) + bird(188, 130, 0.7, PINK)
    s = sign(130, 150, 96, 28, "BIRDS ONLY", GREEN, "#fff", 11)
    return frame("sanctuary", "#eef7ea", t + nests + s + text(150, 60, "shh…", 14, GRAY, 900), "#cfe3c4", 200)

@scene("tentative")
def _():
    cal = calendar(150, 100, 2, False) + '<rect x="158" y="118" width="24" height="18" rx="3" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="4 3"/>' % RED + text(170, 112, "?", 16, RED, 900)
    pencil = '<g transform="translate(60 130) rotate(30)"><rect x="-6" y="-50" width="12" height="60" fill="%s"/><path d="M-6 10 l6 12 l6 -12z" fill="#ffd9b8"/><rect x="-6" y="-58" width="12" height="8" fill="%s"/></g>' % (YELLOW, PINK)
    return frame("tentative", "#f2f6ff", cal + pencil + text(120, 214, "maybe…", 16, GRAY, 900))

@scene("decode")
def _():
    memo = '<rect x="50" y="60" width="140" height="100" rx="4" fill="#fffbe6" stroke="#e5d9a8" stroke-width="2"/><path d="M62 90 c10 -14 14 10 24 -4 s12 12 22 -6 s14 16 24 -2 s10 8 20 -6 M62 120 c8 -10 16 14 26 -2 s14 6 20 -8 s10 16 24 0 s10 -6 18 4" stroke="%s" stroke-width="3" fill="none"/>' % INK
    heads = "".join(P(x, 240, 0.5, c, "think") for x, c in ((50, BLUE), (120, GREEN), (190, ORANGE)))
    return frame("decode", "#f4f6fb", memo + heads + magnifier(160, 104, 1) + text(110, 40, "???", 16, PURPLE, 900))

@scene("encase")
def _():
    case = pizza_slice(120, 120, 3.2, 180)
    phone = '<rect x="100" y="70" width="40" height="70" rx="6" fill="%s"/><rect x="104" y="76" width="32" height="56" rx="3" fill="#cfe3f5"/>' % INK
    return frame("encase", "#fff8ee", case + phone, "#f1e2c9", 216)

@scene("evade")
def _():
    lockers = "".join('<rect x="%s" y="40" width="44" height="160" rx="3" fill="%s" stroke="#64748b" stroke-width="2"/><path d="M%s 60 h24 M%s 66 h24 M%s 72 h24" stroke="#64748b" stroke-width="2"/>' % (x, "#9fb3c8", x + 10, x + 10, x + 10) for x in (90, 136, 182))
    eyes = '<rect x="146" y="56" width="24" height="20" fill="#2c3157"/><circle cx="152" cy="66" r="3" fill="#fff"/><circle cx="164" cy="66" r="3" fill="#fff"/>'
    broom = '<path d="M40 60 L60 190" stroke="%s" stroke-width="6"/><path d="M48 186 h28 l6 20 h-40z" fill="%s"/>' % (BROWN, YELLOW)
    return frame("evade", "#f2f4f8", lockers + eyes + broom + text(60, 40, "CLEANING", 11, GRAY, 900), "#dfe3ea", 200)

@scene("glossary")
def _():
    bk = '<rect x="30" y="40" width="180" height="150" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M120 40 V190" stroke="#c7cbe0" stroke-width="3"/>' + text(75, 62, "GLOSSARY", 11, BLUE, 900)
    rows = "".join(text(46, 86 + i * 20, ch, 12, BLUE, 900, "start") + '<path d="M62 %s h46" stroke="#dde3ee" stroke-width="4"/>' % (82 + i * 20) for i, ch in enumerate("ABCDE")) + "".join(text(136, 66 + i * 20, ch, 12, BLUE, 900, "start") + '<path d="M152 %s h46" stroke="#dde3ee" stroke-width="4"/>' % (62 + i * 20) for i, ch in enumerate("FGHIJK"))
    return frame("glossary", "#f2f6ff", bk + rows, "#dbe4f5", 206)

@scene("grasp")
def _():
    sl = pizza_slice(120, 110, 1.8, 180)
    hands = '<path d="M20 130 L90 120" stroke="%s" stroke-width="16" stroke-linecap="round"/><path d="M220 130 L150 120" stroke="%s" stroke-width="16" stroke-linecap="round"/><circle cx="92" cy="118" r="14" fill="%s"/><circle cx="148" cy="118" r="14" fill="%s"/>' % (ORANGE, ORANGE, SKIN, SKIN)
    box_ = '<rect x="40" y="170" width="160" height="30" fill="#d6a56f"/>'
    return frame("grasp", "#fff8ee", box_ + sl + hands + text(120, 40, "MINE!", 16, ORANGE, 900), "#f1e2c9", 200)

@scene("hover")
def _():
    drone = '<g transform="translate(120 70)"><rect x="-22" y="-8" width="44" height="16" rx="5" fill="%s"/><path d="M-22 -4 H-44 M22 -4 H44" stroke="%s" stroke-width="4"/><ellipse cx="-44" cy="-10" rx="16" ry="3" fill="#94a3b8"/><ellipse cx="44" cy="-10" rx="16" ry="3" fill="#94a3b8"/><circle cx="0" cy="12" r="5" fill="%s"/></g>' % (INK, INK, RED)
    beam = '<path d="M120 82 L80 190 H160Z" fill="#fff" opacity=".35"/>'
    p = '<g transform="translate(126 206) rotate(80)">' + P(0, 0, 0.55, ORANGE, "dizzy") + '</g>'
    return frame("hover", "#eaf4fb", beam + drone + p + '<path d="M60 70 q-8 0 -8 -8 M180 70 q8 0 8 -8" stroke="%s" stroke-width="2" fill="none"/>' % GRAY + motion(40, 110, 2, GRAY, -10, 8), "#a9d18e", 200)

@scene("junction")
def _():
    roads = '<rect x="90" y="0" width="60" height="240" fill="#8892a6"/><rect x="0" y="90" width="240" height="60" fill="#8892a6"/><path d="M120 0 V80 M120 160 V240 M0 120 H80 M160 120 H240" stroke="#fff" stroke-width="3" stroke-dasharray="10 8"/>'
    c = '<g transform="translate(130 196) rotate(-90)">' + car(0, 0, 0.7, BLUE) + '</g>'
    nav = arrow(110, 170, 110, 120, GREEN, 5) + arrow(110, 120, 60, 120, GREEN, 5)
    real = arrow(140, 170, 140, 130, RED, 5) + arrow(140, 130, 200, 130, RED, 5)
    return frame("junction", "#eaf2e6", roads + c + nav + real + text(44, 60, "LEFT", 14, GREEN, 900) + text(200, 60, "RIGHT", 14, RED, 900))

@scene("legible")
def _():
    board = '<rect x="20" y="20" width="200" height="110" rx="6" fill="#2f4a3a"/>' + text(120, 70, "F = ma", 30, "#fff", 900) + text(120, 108, "v = at", 22, "#fff", 900)
    clap = "".join(P(x, 240, 0.5, c, "happy", arms=[("L", -60, 16), ("R", -120, 16)]) for x, c in ((50, BLUE), (120, GREEN), (190, ORANGE)))
    return frame("legible", "#f2f2f5", board + clap + check(210, 30, 0.8) + text(30, 160, "clap", 11, GRAY, 900))

@scene("pluck")
def _():
    plant = '<path d="M120 210 V80" stroke="#2f9e57" stroke-width="6"/><path d="M120 120 l-30 -10 M120 150 l30 -10 M120 100 l26 -14" stroke="#43c46b" stroke-width="8" stroke-linecap="round"/>'
    toms = '<circle cx="96" cy="140" r="12" fill="%s"/><circle cx="150" cy="170" r="12" fill="%s"/>' % (RED, "#7fd99a")
    hand = '<path d="M240 80 L170 100" stroke="%s" stroke-width="14" stroke-linecap="round"/><circle cx="166" cy="102" r="10" fill="%s"/><circle cx="154" cy="98" r="13" fill="%s"/><path d="M154 86 l-4 -6 M154 86 l5 -5" stroke="#2f9e57" stroke-width="3"/>' % (ORANGE, SKIN, RED)
    return frame("pluck", "#eef7ea", plant + toms + hand + '<path d="M140 100 l-10 -4" stroke="%s" stroke-width="2"/>' % GRAY, "#c9a26b", 210)

@scene("propel")
def _():
    wind = "".join('<path d="M%s %s q20 -10 40 0 t40 0" stroke="#9fd3ff" stroke-width="4" fill="none" stroke-linecap="round"/>' % (x, y) for x, y in ((10, 60), (20, 120), (0, 170)))
    p, h, _ = person(140, 200, 0.75, BLUE, "shock", arms=[("R", -60, 36)], legs=True)
    um = '<g transform="translate(%s %s) rotate(30)"><path d="M-30 0 A30 26 0 0 1 30 0Z" fill="%s"/><path d="M0 0 V40" stroke="%s" stroke-width="3"/></g>' % (f(h["R"][0] + 16), f(h["R"][1] - 30), RED, INK)
    return frame("propel", "#eef5fb", wind + p + um + arrow(130, 222, 210, 222, ORANGE, 5), "#d8e6f0", 210)

@scene("righteous")
def _():
    line = P(160, 214, 0.65, GREEN, "neutral") + P(200, 214, 0.65, PINK, "neutral")
    cutter = P(118, 214, 0.65, "#3b3f55", "smirk")
    p = P(50, 214, 0.85, ORANGE, "angry", arms=[("R", -30, 34)])
    return frame("righteous", "#fff0ee", flame(50, 70, 0.6) + line + cutter + p + arrow(118, 80, 118, 110, RED, 5) + text(196, 120, "LUNCH →", 11, GRAY, 900), "#f6d5d1", 210)

@scene("slack")
def _():
    pole = '<rect x="200" y="60" width="10" height="150" fill="%s"/>' % BROWN
    rope = '<path d="M60 150 Q130 220 200 90" stroke="#c9a26b" stroke-width="6" fill="none"/>'
    p = P(50, 214, 0.85, BLUE, "happy", arms=[("L", -120, 34), ("R", 60, 20)])
    return frame("slack", "#f6f2ec", pole + rope + p + text(80, 60, "hi!", 16, BLUE, 900), "#e7dccb", 210)

@scene("declaration")
def _():
    pod = podium(120, 214, 80, 50, BROWN)
    p = P(120, 170, 0.75, ORANGE, "proud", arms=[("R", -60, 34)])
    clk = '<g transform="translate(196 70)"><circle r="24" fill="%s"/>' % RED + clock(0, 0, 18, (0, 0.6), (0, -0.75)) + '<path d="M-20 -24 l-6 -6 M20 -24 l6 -6" stroke="%s" stroke-width="4"/></g>' % INK
    return frame("declaration", "#fff8ee", p + pod + clk + text(60, 50, "6:00!", 20, RED, 900), "#f1e2c9", 214)

@scene("deflate")
def _():
    castle = '<path d="M30 200 C30 150 50 140 40 100 L70 120 L90 96 L120 116 L150 96 L170 120 L200 100 C190 140 210 150 210 200Z" fill="%s"/>' % PINK + '<path d="M60 200 C60 170 90 160 120 170 C150 160 180 170 180 200Z" fill="%s"/>' % YELLOW
    p = P(130, 196, 0.5, BLUE, "worried")
    return frame("deflate", "#eef6fb", castle + p + arrow(200, 60, 200, 96, GRAY, 4) + text(60, 60, "pssss…", 14, GRAY, 900), "#a9d18e", 200)

@scene("drowsy")
def _():
    kids = P(50, 214, 0.65, BLUE, "sleep") + P(110, 214, 0.65, GREEN, "tired") + zzz(64, 120)
    t = P(190, 214, 0.8, PURPLE, "sleep") + zzz(206, 90)
    heater = '<rect x="140" y="160" width="20" height="40" rx="4" fill="%s"/>' % ORANGE
    return frame("drowsy", "#fff6ea", sun(30, 30, 14) + kids + heater + t, "#f1e4c6", 214)

@scene("dubious")
def _():
    screen = '<rect x="30" y="30" width="180" height="130" rx="8" fill="#3b3f55"/><rect x="40" y="40" width="160" height="110" fill="#fff"/>' + text(120, 64, "REAL!!", 16, RED, 900)
    gem = '<path d="M100 82 h40 l12 14 l-32 34 l-32 -34z" fill="#9fd3ff"/><path d="M88 96 h64 M108 82 l12 48 M132 82 l-12 48" stroke="#fff" stroke-width="1.5"/>'
    price = text(120, 146, "¥300", 14, INK, 900)
    p = P(200, 240, 0.5, ORANGE, "think")
    return frame("dubious", "#f4f6fb", screen + gem + price + p + text(220, 160, "?", 18, PURPLE, 900), "#dde3ee", 200)

@scene("esteem")
def _():
    t = P(120, 150, 0.8, PURPLE, "proud") + crown(120, 40, 1) + star(70, 50, 8) + star(170, 50, 8)
    kids = "".join(P(x, 240, 0.5, c, "love") for x, c in ((40, BLUE), (100, ORANGE), (160, GREEN), (210, PINK)))
    return frame("esteem", "#f5f1ff", t + kids)

@scene("tease")
def _():
    shelf = '<rect x="120" y="120" width="110" height="8" fill="%s"/>' % BROWN + "".join('<path d="M%s 118 h20 l-3 -18 h-14z" fill="#ffe08a"/><path d="M%s 100 h14 v4 h-14z" fill="#a8734a"/>' % (x, x + 3) for x in (126, 152, 178, 204))
    p = P(70, 214, 0.85, BLUE, "worried")
    kids = P(180, 214, 0.55, ORANGE, "happy") + P(214, 214, 0.55, GREEN, "happy")
    return frame("tease", "#fff8ee", shelf + p + kids + text(196, 152, "hehe", 13, ORANGE, 900) + sweat(100, 104), "#f1e2c9", 214)

@scene("tenant")
def _():
    floors = '<rect x="20" y="20" width="200" height="190" fill="#d9cbb5"/><path d="M20 110 H220" stroke="#a8906a" stroke-width="6"/>'
    drum = '<g transform="translate(150 90)"><ellipse cx="0" cy="0" rx="24" ry="8" fill="%s"/><rect x="-24" y="0" width="48" height="16" fill="%s"/><path d="M-30 -24 l20 18 M30 -24 l-20 18" stroke="%s" stroke-width="3"/></g>' % (RED, RED, BROWN)
    up = P(90, 106, 0.55, PURPLE, "happy")
    down = P(110, 210, 0.7, BLUE, "shock", arms=[("L", -120, 24), ("R", -60, 24)])
    notes = text(190, 60, "♪", 20, INK, 900) + text(60, 60, "♪", 18, INK, 900)
    return frame("tenant", "#efe9df", floors + up + drum + notes + down + text(170, 150, "BOOM", 14, RED, 900))

@scene("texture")
def _():
    bread = '<path d="M50 150 C50 90 190 90 190 150 V170 H50Z" fill="#e8b85a"/><path d="M90 116 q30 -16 60 0" stroke="#c9862c" stroke-width="3" fill="none"/>'
    finger = '<path d="M120 40 V120" stroke="%s" stroke-width="16" stroke-linecap="round"/><path d="M110 126 q10 10 20 0" stroke="#c9862c" stroke-width="3" fill="none"/>' % SKIN
    return frame("texture", "#fff8ee", bread + finger + text(190, 70, "boing", 14, ORANGE, 900) + '<path d="M150 120 q6 -4 12 0 M80 120 q-6 -4 -12 0" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY, "#f1e2c9", 180)

@scene("victorious")
def _():
    copier = '<g transform="translate(170 200) rotate(-8)"><rect x="-44" y="-70" width="88" height="70" rx="6" fill="#cfd6e3"/><rect x="-36" y="-82" width="72" height="14" rx="3" fill="#94a3b8"/><path d="M-20 -40 l10 10 M-10 -40 l-10 10 M10 -40 l10 10 M20 -40 l-10 10" stroke="%s" stroke-width="3"/></g>' % INK
    p = P(60, 214, 0.9, GREEN, "proud", arms=[("R", -80, 40), ("L", -100, 40)])
    paper = '<path d="M200 120 l20 -10 l6 14 l-20 10z" fill="#fff"/>'
    return frame("victorious", "#eef8f1", copier + paper + p + star(30, 40, 10) + star(110, 40, 8) + text(60, 40, "WIN!", 16, GREEN, 900), "#d4ecdd", 206)

@scene("concise")
def _():
    paper = '<rect x="50" y="30" width="140" height="180" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 70, "REPORT", 14, BLUE, 900) + text(120, 110, "It was good.", 14, INK, 800) + text(120, 134, "The end.", 14, INK, 800)
    return frame("concise", "#f2f6ff", paper + check(176, 186, 0.9))

@scene("conquest")
def _():
    sofa = '<rect x="30" y="130" width="180" height="60" rx="14" fill="%s"/><rect x="20" y="110" width="30" height="80" rx="10" fill="%s"/><rect x="190" y="110" width="30" height="80" rx="10" fill="%s"/>' % (BLUE, "#3d63d6", "#3d63d6")
    c = cat(110, 136, 1.1, "#f2a65a", "half")
    flag = '<path d="M160 130 V60" stroke="%s" stroke-width="4"/><path d="M162 62 h36 l-8 10 l8 10 h-36z" fill="%s"/>' % (INK, RED)
    return frame("conquest", "#f6f2ec", sofa + c + flag + crown(128, 80, 0.7), "#e7dccb", 200)

@scene("contract")
def _():
    paper = doc_(100, 110, 120, 160, -4, 7) + '<path d="M60 176 c10 -14 20 10 30 -4 s14 8 24 -4" stroke="%s" stroke-width="3" fill="none"/>' % BLUE
    fine = '<g transform="translate(186 150)"><circle r="30" fill="#fff" stroke="%s" stroke-width="5"/>' % INK + text(0, -4, "3 years", 12, RED, 900) + text(0, 12, "plan", 11, RED, 900) + '<path d="M22 22 L40 40" stroke="%s" stroke-width="8" stroke-linecap="round"/></g>' % INK
    return frame("contract", "#f4f6fb", paper + fine + text(196, 50, "!", 24, RED, 900))

@scene("convert")
def _():
    gar = '<g transform="translate(60 120)"><path d="M-44 70 V-10 L0 -40 L44 -10 V70Z" fill="#cfd6e3"/><rect x="-32" y="0" width="64" height="70" fill="#94a3b8"/><path d="M-32 14 h64 M-32 28 h64 M-32 42 h64 M-32 56 h64" stroke="#7b8799" stroke-width="2"/></g>'
    kar = '<g transform="translate(184 120)"><path d="M-44 70 V-10 L0 -40 L44 -10 V70Z" fill="%s"/><rect x="-32" y="0" width="64" height="70" fill="#2c3157"/><path d="M0 20 v26" stroke="%s" stroke-width="4"/><circle cx="0" cy="16" r="7" fill="%s"/>' % (PURPLE, GRAY, INK) + text(-16, 30, "♪", 16, YELLOW, 900) + text(18, 40, "♪", 14, PINK, 900) + '</g>'
    return frame("convert", "#f2f2f5", gar + kar + arrow(100, 120, 140, 120, ORANGE, 6), "#e0e0e8", 190)

@scene("denial")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.95, ORANGE, "smirk", arms=[("L", -150, 30), ("R", -30, 30)])
    choc = '<ellipse cx="%s" cy="%s" rx="7" ry="5" fill="#5a3a1f"/>' % (f(hx + 6), f(hy + 18))
    b = bubble(150, 40, 80, 36, "Not me!", "L", 13)
    wrap = '<rect x="30" y="196" width="30" height="12" rx="2" fill="#7a4f2f" transform="rotate(-10 30 196)"/>'
    return frame("denial", "#fff8ee", p + choc + b + wrap + magnifier(70, 70, 0.9), "#f1e2c9", 214)

@scene("disarm")
def _():
    robber = P(70, 214, 0.8, "#3b3f55", "shock", arms=[("L", -130, 26), ("R", -50, 26)])
    mask = '<rect x="48" y="128" width="44" height="12" rx="4" fill="%s"/>' % INK
    police, h, (hx, hy, hr) = person(180, 214, 0.8, BLUE, "proud", arms=[("L", -160, 30)])
    cap = '<path d="M%s %s h44 l-6 -14 h-32z" fill="%s"/>' % (f(hx - 22), f(hy - hr + 6), "#2c3e7a")
    ban = '<path d="M%s %s C%s %s %s %s %s %s" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round"/>' % (f(h["L"][0] - 4), f(h["L"][1] - 6), f(h["L"][0] - 10), f(h["L"][1] - 34), f(h["L"][0] + 10), f(h["L"][1] - 40), f(h["L"][0] + 14), f(h["L"][1] - 30), YELLOW)
    return frame("disarm", "#eef2fb", robber + police + cap + ban + text(120, 50, "?!", 18, RED, 900), "#d8deef", 210)

@scene("gloomy")
def _():
    c = cloud(120, 50, 1.4, "#64748b") + "".join('<path d="M%s 86 l-4 12" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % x for x in (90, 110, 130, 150))
    p = P(120, 214, 0.9, "#64748b", "sad")
    return frame("gloomy", "#d9dde6", c + p + text(196, 150, "…", 24, GRAY, 900), "#c3c9d6", 214)

@scene("sequel")
def _():
    b1 = book(80, 120, 1.8, BLUE, -4) + text(80, 136, "1", 28, "#fff", 900)
    b2 = book(160, 120, 1.8, ORANGE, 4) + text(160, 136, "2", 28, "#fff", 900)
    return frame("sequel", "#f2f6ff", b1 + b2 + arrow(108, 200, 136, 200, GRAY, 5), "#dbe4f5", 210)

@scene("stumble")
def _():
    p = '<g transform="translate(120 200) rotate(30)">' + P(0, 0, 0.8, BLUE, "shock", arms=[("L", -150, 30), ("R", -30, 30)], legs=True) + '</g>'
    c = cat(90, 206, 0.8, INK)
    return frame("stumble", "#2c3157", '<path d="M200 30 a16 16 0 1 0 14 22 a12 12 0 1 1 -14 -22z" fill="#ffe7a3"/>' + c + p + text(180, 120, "!!", 22, YELLOW, 900), "#3b4270", 206)

@scene("assign")
def _():
    stack = "".join('<rect x="%s" y="%s" width="80" height="12" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/>' % (130 + (i % 2) * 4, 196 - i * 12) for i in range(12))
    p = P(60, 214, 0.85, PURPLE, "happy", arms=[("R", 10, 40)])
    return frame("assign", "#f5f1ff", stack + p + text(170, 44, "40 pages", 14, RED, 900), "#e2dcf5", 210)

@scene("barely")
def _():
    door = '<rect x="150" y="40" width="80" height="170" fill="#d9cbb5"/><rect x="190" y="50" width="34" height="160" fill="%s"/>' % BROWN
    p, h, (hx, hy, hr) = person(150, 210, 0.8, ORANGE, "worried", arms=[("L", -170, 30)], legs=True)
    toast = '<rect x="%s" y="%s" width="20" height="16" rx="5" fill="#e8b85a"/>' % (f(hx - 10), f(hy + 10))
    bell = text(80, 60, "RIIING!", 16, RED, 900)
    return frame("barely", "#f2f6ff", door + bell + motion(110, 150, 3, GRAY, -24, 12) + p + toast, "#dbe4f5", 210)

@scene("boom")
def _():
    axes = '<path d="M30 30 V200 H220" stroke="%s" stroke-width="4" fill="none"/>' % INK
    bars = "".join('<rect x="%s" y="%s" width="26" height="%s" rx="3" fill="%s"/>' % (44 + i * 34, 200 - hh, hh, YELLOW) for i, hh in enumerate((16, 22, 34, 70, 120, 160)))
    pud = '<path d="M60 80 h40 l-6 -30 h-28z" fill="#ffe08a"/><path d="M66 50 h28 v8 h-28z" fill="#a8734a"/>'
    return frame("boom", "#fff8ee", axes + bars + arrow(60, 180, 210, 50, RED, 5) + pud)

@scene("counter")
def _():
    cnt = '<rect x="0" y="150" width="240" height="60" fill="%s"/><rect x="0" y="144" width="240" height="10" fill="#7a4f2f"/>' % BROWN
    cook, h, (hx, hy, hr) = person(170, 150, 0.75, "#fff", "smile")
    hat = chef_hat(hx, hy - hr - 4, 1)
    p, h2, (px, py, pr) = person(60, 236, 0.8, ORANGE, "surprised", arms=[("R", -30, 30)])
    return frame("counter", "#fff6ea", cook + hat + cnt + p + '<path d="M%s %s q-6 -6 -12 0 M%s %s q6 -6 12 0" stroke="%s" stroke-width="3" fill="none"/>' % (f(px - 4), f(py - 14), f(px + 4), f(py - 14), INK) + '<path d="M200 140 h20 a10 6 0 0 1 -20 0z" fill="#94a3b8"/>')

@scene("relieve")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, GREEN, "calm", arms=[("R", -60, 34)])
    cup = '<path d="M%s %s h26 v22 a6 6 0 0 1 -6 6 h-14 a6 6 0 0 1 -6 -6z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M%s %s q4 -8 0 -14 M%s %s q4 -8 0 -14" stroke="%s" stroke-width="2.5" fill="none"/>' % (f(h["R"][0] - 6), f(h["R"][1] - 22), f(h["R"][0] + 2), f(h["R"][1] - 26), f(h["R"][0] + 12), f(h["R"][1] - 26), GRAY)
    scarf = '<path d="M%s %s h40" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % (f(hx - 20), f(hy + hr + 2), RED)
    return frame("relieve", "#eef8f1", p + scarf + cup + text(180, 70, "ahh…", 18, GREEN, 900) + heart(180, 110, 0.8, PINK), "#d4ecdd", 214)

@scene("superior")
def _():
    cold = pizza_slice(60, 110, 1.4, 180) + '<path d="M40 60 l6 6 M60 56 v8 M80 60 l-6 6" stroke="#7cc4ff" stroke-width="3"/>' + crown(60, 50, 0.8)
    hot = pizza_slice(180, 110, 1.4, 180) + '<path d="M170 64 q4 -8 0 -14 M190 64 q4 -8 0 -14" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY
    return frame("superior", "#fff8ee", cold + hot + text(120, 120, ">", 40, RED, 900) + text(60, 190, "COLD", 14, BLUE, 900) + text(180, 190, "HOT", 14, ORANGE, 900))

@scene("supplement")
def _():
    pb = pill_bottle(80, 120, 1.6) + text(80, 128, "VIT", 12, ORANGE, 900)
    pills = '<ellipse cx="140" cy="180" rx="10" ry="6" fill="%s"/><ellipse cx="160" cy="186" rx="10" ry="6" fill="%s"/>' % (YELLOW, ORANGE)
    pud = '<path d="M170 140 h40 l-6 -30 h-28z" fill="#ffe08a"/><path d="M176 110 h28 v8 h-28z" fill="#a8734a"/>'
    return frame("supplement", "#f6fbef", pb + pills + pud + text(160, 60, "+", 28, GREEN, 900), "#e1efd2", 200)

@scene("procedure")
def _():
    clocks = "".join('<g transform="translate(%s 60)">' % x + '<circle r="22" fill="%s"/>' % c + clock(0, 0, 16, (0, -0.6), (0.6, 0)) + '</g>' + text(x, 100, n, 14, INK, 900) for x, c, n in ((44, RED, "1"), (104, BLUE, "2"), (164, GREEN, "3")))
    pan = '<g transform="translate(200 150) rotate(-30)"><ellipse rx="26" ry="10" fill="#3b3f55"/><path d="M24 0 h30" stroke="#3b3f55" stroke-width="7" stroke-linecap="round"/></g>' + text(214, 112, "4", 14, INK, 900)
    p = '<g transform="translate(90 200) rotate(-90)">' + P(0, 0, 0.6, ORANGE, "sleep") + '</g>'
    return frame("procedure", "#f4f6fb", clocks + pan + p + zzz(110, 150), "#dde3ee", 200)


def laptop(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-40" y="-56" width="80" height="54" rx="4" fill="#3b3f55"/><rect x="-34" y="-50" width="68" height="42" fill="#cfe3f5"/><path d="M-50 0 H50 L44 -6 H-44Z" fill="#94a3b8"/></g>' % (x, y, s)
def ant(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><circle cx="-6" cy="0" r="3" fill="%s"/><circle cx="0" cy="0" r="2.4" fill="%s"/><circle cx="6" cy="0" r="3.6" fill="%s"/><path d="M-2 -4 l-3 -4 M2 -4 l3 -4 M-2 4 l-3 4 M2 4 l3 4" stroke="%s" stroke-width="1.2"/></g>' % (x, y, rot, s, INK, INK, INK, INK)
def cake_(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-20 10 L20 10 L20 -6 L-20 -14Z" fill="#ffe2b8"/><path d="M-20 -14 L20 -6 L20 -10 L-20 -18Z" fill="#fff"/><circle cx="0" cy="-18" r="5" fill="%s"/></g>' % (x, y, s, RED)


@scene("dispute")
def _():
    dump = '<path d="M100 130 q20 -30 40 0 z" fill="#f6e7c8"/><path d="M106 128 q4 -8 8 0 q4 -8 8 0 q4 -8 8 0" stroke="#d6c39b" stroke-width="2" fill="none"/>' + plate(120, 134, 0.8)
    chop = '<path d="M30 110 L112 124 M30 120 L112 128" stroke="%s" stroke-width="4" stroke-linecap="round"/><path d="M210 110 L128 124 M210 120 L128 128" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (BROWN, RED)
    p1 = P(36, 214, 0.75, ORANGE, "angry")
    p2 = P(204, 214, 0.75, BLUE, "angry")
    return frame("dispute", "#fff8ee", p1 + p2 + dump + chop + text(120, 70, "MINE!!", 16, RED, 900), "#f1e2c9", 210)

@scene("immediate")
def _():
    alarm = '<circle cx="190" cy="50" r="20" fill="%s"/><path d="M162 30 l-10 -6 M162 50 h-12 M218 30 l10 -6 M218 50 h12" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (RED, RED)
    door = '<rect x="10" y="80" width="50" height="130" fill="%s"/>' % GREEN + text(35, 74, "EXIT", 12, GREEN, 900)
    run = "".join(P(x, 214, 0.6, c, "shock", legs=True) for x, c in ((90, BLUE), (130, PINK), (170, ORANGE)))
    return frame("immediate", "#f2f6ff", alarm + door + run + motion(208, 150, 3, GRAY, 14, 10) + arrow(110, 100, 70, 100, RED, 5), "#dbe4f5", 214)

@scene("interfere")
def _():
    lt = laptop(110, 190, 1.6)
    c = cat(110, 186, 0.9, "#f2a65a")
    p = P(210, 214, 0.65, BLUE, "worried")
    keys = text(60, 100, "jjjjjjjjj", 14, INK, 900)
    return frame("interfere", "#f6f2ec", lt + keys + c + p, "#e7dccb", 196)

@scene("interrupt")
def _():
    desks = "".join('<rect x="%s" y="170" width="56" height="8" fill="%s"/>' % (x, BROWN) for x in (14, 92, 170))
    kids = P(42, 176, 0.55, BLUE, "think") + P(120, 176, 0.6, ORANGE, "shock") + P(198, 176, 0.55, GREEN, "surprised")
    growl = text(120, 60, "GRRRR…", 18, ORANGE, 900) + '<path d="M100 150 q6 -6 12 0 t12 0" stroke="%s" stroke-width="3" fill="none"/>' % ORANGE
    return frame("interrupt", "#f2f4f8", kids + desks + growl + text(36, 60, "shh", 12, GRAY, 900), "#dfe3ea", 200)

@scene("invasion")
def _():
    desk = '<rect x="120" y="100" width="110" height="10" fill="%s"/><rect x="130" y="110" width="8" height="90" fill="%s"/><rect x="212" y="110" width="8" height="90" fill="%s"/>' % (BROWN, BROWN, BROWN)
    crumbs = "".join('<circle cx="%s" cy="%s" r="2.5" fill="#d99a52"/>' % (x, 96) for x in (150, 170, 190))
    ants = "".join(ant(x, y, 1, r) for x, y, r in ((20, 200, 0), (40, 196, 0), (60, 200, 0), (80, 196, 0), (100, 196, -20), (120, 190, -60), (128, 170, -80), (132, 150, -90), (134, 130, -90), (140, 104, -10), (160, 100, 0)))
    return frame("invasion", "#f6f2ec", desk + crumbs + ants, "#e7dccb", 204)

@scene("launch")
def _():
    rocket = '<g transform="translate(120 100)"><path d="M0 -60 C20 -40 20 0 16 30 H-16 C-20 0 -20 -40 0 -60Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="0" cy="-16" r="9" fill="%s"/><path d="M-16 10 l-14 26 h14z M16 10 l14 26 h-14z" fill="%s"/></g>' % (BLUE, RED)
    fire = flame(120, 190, 1.1)
    smoke = cloud(60, 200, 1, "#e2e8f0") + cloud(180, 200, 1, "#e2e8f0")
    return frame("launch", "#e6f0fb", star(30, 40, 6) + star(200, 30, 5) + fire + rocket + smoke)

@scene("preference")
def _():
    exit_ = '<rect x="180" y="50" width="56" height="150" fill="%s"/>' % GREEN + sign(176, 20, 60, 24, "EXIT", GREEN, "#fff", 12, False)
    chairs = "".join(chair(x, 200, 0.6, GRAY) for x in (30, 70, 110))
    p = P(150, 206, 0.6, ORANGE, "happy")
    return frame("preference", "#f2f6ff", exit_ + chairs + chair(150, 200, 0.6, RED) + p + heart(150, 60, 0.9), "#dbe4f5", 200)

@scene("recall")
def _():
    cars = "".join(car(x, y, 0.6, c) for x, y, c in ((40, 150, RED), (100, 150, BLUE), (160, 150, GREEN), (40, 200, GRAY), (100, 200, YELLOW), (160, 200, RED)))
    p = P(210, 206, 0.6, PURPLE, "think")
    th = thought(130, 50, 90, 50) + text(130, 58, "where?", 14, PURPLE, 900)
    return frame("recall", "#eef0f5", cars + p + th, "#b7bfcc", 120)

@scene("sacrifice")
def _():
    pl = plate(120, 150, 1) + cake_(110, 140, 1.4)
    knife = '<path d="M124 100 V150" stroke="%s" stroke-width="3" stroke-dasharray="6 4"/>' % GRAY
    p1 = P(40, 214, 0.8, ORANGE, "sad", arms=[("R", -20, 30)])
    p2 = P(200, 214, 0.8, BLUE, "happy")
    return frame("sacrifice", "#fff8ee", pl + knife + p1 + p2 + arrow(150, 120, 176, 120, GREEN, 4) + text(36, 70, "…ok", 14, GRAY, 900), "#f1e2c9", 210)

@scene("treaty")
def _():
    paper = doc_(120, 80, 110, 80, 0, 3) + text(120, 60, "PEACE", 13, GREEN, 900)
    heater = '<rect x="100" y="150" width="40" height="56" rx="6" fill="%s"/>' % ORANGE
    p, h, _ = person(50, 214, 0.75, BLUE, "smile", arms=[("R", -50, 30)])
    c = cat(184, 210, 0.9, "#f2a65a")
    paw = '<circle cx="150" cy="110" r="6" fill="%s"/><circle cx="144" cy="104" r="2.5" fill="%s"/><circle cx="150" cy="102" r="2.5" fill="%s"/><circle cx="156" cy="104" r="2.5" fill="%s"/>' % (RED, RED, RED, RED)
    return frame("treaty", "#f2f8ef", paper + '<path d="M84 110 c8 -10 14 6 22 -4" stroke="%s" stroke-width="2.5" fill="none"/>' % BLUE + paw + heater + p + c + handshake(120, 26, 0.5), "#d8ecd0", 210)

@scene("carve")
def _():
    wood = '<rect x="60" y="80" width="80" height="120" rx="10" fill="#c9a26b"/><path d="M70 100 q30 -20 60 0 M70 140 q30 10 60 -4" stroke="#a8734a" stroke-width="3" fill="none"/>'
    face_ = '<circle cx="84" cy="94" r="8" fill="#c9a26b" stroke="#a8734a" stroke-width="3"/><circle cx="116" cy="94" r="8" fill="#c9a26b" stroke="#a8734a" stroke-width="3"/><circle cx="92" cy="114" r="3" fill="#7a4f2f"/><circle cx="108" cy="114" r="3" fill="#7a4f2f"/><ellipse cx="100" cy="124" rx="8" ry="5" fill="#7a4f2f"/>'
    knife = '<g transform="translate(176 110) rotate(-30)"><rect x="-5" y="0" width="10" height="34" rx="3" fill="%s"/><path d="M-4 0 V-30 L6 -20 V0Z" fill="#cfd6e3"/></g>' % BROWN
    chips_ = "".join('<path d="M%s %s l8 -4 l-2 8z" fill="#c9a26b"/>' % (x, y) for x, y in ((150, 190), (170, 200), (40, 196), (180, 180)))
    return frame("carve", "#f6f0e6", wood + face_ + knife + chips_ + text(180, 60, "bear?", 14, GRAY, 900), "#e7d8c3", 200)

@scene("compound")
def _():
    flask = '<path d="M100 40 h40 v50 l40 90 a10 10 0 0 1 -10 14 h-100 a10 10 0 0 1 -10 -14 l40 -90z" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="3"/><path d="M70 150 h100 l12 26 a8 8 0 0 1 -8 12 h-108 a8 8 0 0 1 -8 -12z" fill="%s"/>' % YELLOW
    bub = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity=".7"/>' % (x, y, r) for x, y, r in ((110, 166, 5), (130, 158, 4), (150, 170, 3)))
    cheese = '<path d="M186 60 l40 -16 v26z" fill="%s"/><circle cx="206" cy="60" r="3" fill="#e0a100"/>' % YELLOW
    smell = '<path d="M120 36 q8 -10 0 -20 M136 36 q8 -10 0 -20" stroke="#b8a04a" stroke-width="3" fill="none"/>'
    return frame("compound", "#f2f6ff", flask + bub + smell + cheese + text(190, 100, "=?", 16, GRAY, 900), "#dbe4f5", 200)

@scene("decent")
def _():
    broken = '<g transform="translate(50 200) rotate(-10)">' + chair(0, 0, 0.7, GRAY) + '</g>' + '<g transform="translate(200 200) rotate(14)">' + chair(0, 0, 0.7, GRAY) + '</g>'
    good = '<rect x="98" y="140" width="50" height="10" rx="3" fill="%s"/><rect x="98" y="96" width="10" height="54" rx="3" fill="%s"/><rect x="100" y="150" width="6" height="50" fill="%s"/><rect x="140" y="150" width="6" height="50" fill="%s"/>' % (BLUE, BLUE, INK, INK)
    return frame("decent", "#f2f4f8", broken + good + star(124, 76, 10) + cross(50, 110, 0.6) + cross(200, 110, 0.6), "#dfe3ea", 200)

@scene("illustrate")
def _():
    board = '<rect x="140" y="30" width="90" height="70" rx="4" fill="#2f4a3a"/>' + text(185, 74, "g ↓", 22, "#fff", 900)
    p, h, _ = person(70, 214, 0.85, PURPLE, "proud", arms=[("R", -10, 40)])
    ck = cake_(130, 150, 1.4) + arrow(130, 100, 130, 136, RED, 4)
    return frame("illustrate", "#f5f1ff", board + p + '<circle cx="%s" cy="%s" r="2" fill="none"/>' % (f(h["R"][0]), f(h["R"][1])) + ck + '<path d="M106 200 q24 -14 48 0" stroke="#ffe2b8" stroke-width="10" fill="none"/>', "#e2dcf5", 210)

@scene("outsource")
def _():
    p1 = P(60, 214, 0.9, ORANGE, "smirk", arms=[("R", -20, 40)])
    p2 = P(190, 214, 0.6, GREEN, "worried", arms=[("L", -160, 24)])
    hw = '<rect x="112" y="90" width="44" height="54" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(134, 112, "HW", 12, BLUE, 900)
    return frame("outsource", "#fff8ee", p1 + p2 + hw + arrow(110, 160, 160, 160, ORANGE, 4) + sun(210, 30, 14), "#f1e2c9", 214)

@scene("primitive")
def _():
    cave = '<path d="M0 60 C60 20 180 20 240 60 V240 H0Z" fill="#8a7a6a"/><path d="M30 240 C30 120 210 120 210 240Z" fill="#3b3330"/>'
    fire = '<path d="M100 210 l40 -10 M100 200 l40 10" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % BROWN + flame(120, 204, 0.7)
    tool = '<path d="M180 200 L200 150" stroke="%s" stroke-width="5"/><path d="M194 150 l12 -14 l4 18z" fill="#94a3b8"/>' % BROWN
    return frame("primitive", "#c9d6e3", cave + fire + tool + '<path d="M50 120 l14 -10 l6 14 M60 150 c10 -6 20 0 30 -6" stroke="#5a4e44" stroke-width="3" fill="none"/>')

@scene("ruin")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.95, PINK, "shock", hairstyle="bald")
    hair = '<path d="M%s %s C%s %s %s %s %s %s" stroke="%s" stroke-width="10" fill="none"/>' % (f(hx - hr), f(hy), f(hx - hr), f(hy - hr * 1.2), f(hx + hr), f(hy - hr * 1.2), f(hx + hr), f(hy), HAIR) + '<path d="M%s %s q-4 20 -10 26 M%s %s q4 20 10 26" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>' % (f(hx - hr + 2), f(hy - 4), f(hx + hr - 2), f(hy - 4), HAIR)
    drop = '<path d="M%s %s q-8 12 0 16 q8 -4 0 -16z" fill="#7cc4ff"/>' % (f(hx), f(hy - hr - 40))
    return frame("ruin", "#f2f6ff", cloud(120, 30, 0.8, "#94a3b8") + drop + p + hair + text(196, 120, "NO!", 18, RED, 900), "#dbe4f5", 214)

@scene("starve")
def _():
    pl = plate(150, 180, 1.1) + '<path d="M130 176 h40" stroke="#f3e3d0" stroke-width="3"/>'
    p, h, (hx, hy, hr) = person(70, 214, 0.9, ORANGE, "tired", arms=[("L", 40, 26), ("R", 140, 26)])
    growl = text(70, 70, "grrr…", 16, ORANGE, 900)
    clk = clock(196, 60, 18, (0, -0.6), (0.6, 0)) + text(196, 100, "+10 min", 11, GRAY, 900)
    return frame("starve", "#fff8ee", pl + p + growl + clk, "#f1e2c9", 214)

@scene("chore")
def _():
    p, h, _ = person(80, 214, 0.85, BLUE, "tired", arms=[("R", 30, 34)])
    bag = '<path d="M%s %s h50 l-6 54 h-38z" fill="#3b3f55"/><path d="M%s %s l10 -10 l10 10" stroke="#3b3f55" stroke-width="4" fill="none"/>' % (f(h["R"][0] - 4), f(h["R"][1] + 4), f(h["R"][0] + 10), f(h["R"][1] + 4))
    bin_ = '<rect x="180" y="140" width="46" height="66" rx="4" fill="%s"/><rect x="176" y="132" width="54" height="10" rx="3" fill="#28a05f"/>' % GREEN
    stink = '<path d="M140 120 q6 -8 0 -16 q-6 -8 0 -16" stroke="#8a9a3a" stroke-width="3" fill="none"/>'
    return frame("chore", "#f2f4f8", bin_ + p + bag + stink + text(60, 70, "ugh…", 16, GRAY, 900), "#dfe3ea", 210)

@scene("consent")
def _():
    c, = (cat(110, 200, 1.4, "#f2a65a", "half"),)
    hat = '<path d="M122 106 l14 -34 l14 34z" fill="%s"/><circle cx="136" cy="70" r="5" fill="%s"/>' % (PINK, YELLOW)
    cam = '<rect x="170" y="60" width="54" height="40" rx="6" fill="%s"/><circle cx="197" cy="80" r="12" fill="#cfe3f5" stroke="#fff" stroke-width="3"/><rect x="180" y="54" width="14" height="8" fill="%s"/>' % (INK, INK)
    return frame("consent", "#f6f2ff", c + hat + cam + text(60, 60, "…ok", 16, GRAY, 900) + text(198, 124, "click", 12, GRAY, 900), "#e4dcf5", 200)

@scene("degrade")
def _():
    s_ = sun(40, 40, 18)
    rays = "".join('<path d="M%s %s L%s %s" stroke="#ffd23f" stroke-width="3" stroke-dasharray="6 6"/>' % (60, 60, x, 130) for x in (110, 150, 190))
    ch = '<g opacity=".55">' + chair(150, 200, 1, "#f2a0a0") + '</g>' + '<path d="M140 160 l6 10 l-4 8 M170 170 l-6 8" stroke="#64748b" stroke-width="2.5" fill="none"/>'
    return frame("degrade", "#fff8ea", s_ + rays + ch + text(180, 60, "crack", 13, GRAY, 900), "#f1e4c6", 200)

@scene("displace")
def _():
    ch = '<rect x="80" y="120" width="100" height="70" rx="14" fill="%s"/><rect x="70" y="100" width="20" height="90" rx="8" fill="#7a5ac8"/><rect x="170" y="100" width="20" height="90" rx="8" fill="#7a5ac8"/>' % PURPLE
    c = cat(126, 130, 1.1, "#f2a65a", "half")
    p = P(36, 214, 0.65, BLUE, "sad")
    return frame("displace", "#f6f2ec", ch + c + p + arrow(80, 160, 60, 180, GRAY, 4), "#e7dccb", 200)

@scene("embrace")
def _():
    p1, h1, _ = person(96, 214, 0.9, ORANGE, "happy", arms=[("R", -10, 34)])
    p2, h2, _ = person(146, 214, 0.9, BLUE, "happy", arms=[("L", -170, 34)])
    return frame("embrace", "#fff2f6", p1 + p2 + heart(120, 50, 1.3) + heart(70, 80, 0.6, PINK) + heart(176, 76, 0.6, PINK), "#f6d9e3", 214)

@scene("identical")
def _():
    rack = '<path d="M14 60 H226" stroke="%s" stroke-width="5"/>' % GRAY
    suits = "".join('<g transform="translate(%s 60)"><path d="M0 0 v6 M-12 10 l12 -4 l12 4 v76 h-24z" stroke="#64748b" stroke-width="2" fill="#94a3b8"/><path d="M-4 12 l4 10 l4 -10" fill="#fff"/></g>' % (26 + i * 31) for i in range(7))
    days = "".join(text(26 + i * 31, 170, d, 11, GRAY, 900) for i, d in enumerate(("M", "T", "W", "T", "F", "S", "S")))
    return frame("identical", "#f2f4f8", rack + suits + days, "#dfe3ea", 200)

@scene("medieval")
def _():
    castle = '<rect x="40" y="70" width="160" height="140" fill="#b7aea0"/>' + "".join('<rect x="%s" y="56" width="16" height="16" fill="#b7aea0"/>' % x for x in range(40, 200, 28)) + '<rect x="20" y="40" width="40" height="170" fill="#a39a8c"/><rect x="180" y="40" width="40" height="170" fill="#a39a8c"/><path d="M14 40 l26 -30 l26 30z M174 40 l26 -30 l26 30z" fill="%s"/><path d="M96 210 V150 a24 24 0 0 1 48 0 V210z" fill="#5a3a1f"/>' % RED
    flags = '<path d="M40 10 V-4 M200 10 V-4" stroke="%s" stroke-width="2"/>' % INK
    return frame("medieval", "#e6f0fb", castle + flags + '<rect x="30" y="100" width="10" height="16" fill="#3b3f55"/><rect x="196" y="100" width="10" height="16" fill="#3b3f55"/>', "#a9d18e", 210)

@scene("rebellion")
def _():
    p, h, (hx, hy, hr) = person(120, 200, 0.9, "#2c3e7a", "smirk", legs=True, pants="#2c3e7a")
    socks = "".join('<rect x="%s" y="194" width="18" height="14" rx="3" fill="#ffd27a"/><circle cx="%s" cy="200" r="2.5" fill="%s"/><circle cx="%s" cy="204" r="2" fill="%s"/>' % (x - 9, x - 3, RED, x + 4, RED) for x in (111, 129))
    tie = '<path d="M%s %s l-5 6 l5 30 l5 -30z" fill="%s"/>' % (f(hx), f(hy + hr + 2), RED)
    return frame("rebellion", "#f2f6ff", p + tie + socks + text(190, 190, "!", 22, RED, 900) + arrow(180, 160, 146, 196, ORANGE, 4), "#dbe4f5", 208)

@scene("steep")
def _():
    hill = '<path d="M0 230 L200 40 L240 40 V240 H0Z" fill="#a9d18e"/>'
    school = '<rect x="196" y="10" width="40" height="32" fill="#fff"/><path d="M192 12 l24 -14 l24 14z" fill="%s"/>' % RED
    p = '<g transform="translate(100 150) rotate(-20)">' + P(0, 0, 0.5, ORANGE, "tired") + '</g>'
    return frame("steep", "#eef6fb", hill + school + p + sweat(110, 90) + '<path d="M40 200 l8 -40 M48 160 l10 4" stroke="%s" stroke-width="3" fill="none"/>' % RED)

@scene("bachelor")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.95, "#2c3157", "proud", arms=[("R", -50, 36)])
    cap = '<path d="M%s %s l40 -14 l40 14 l-40 14z" fill="%s"/><rect x="%s" y="%s" width="36" height="12" fill="%s"/><path d="M%s %s v20" stroke="%s" stroke-width="2.5"/>' % (f(hx - 40), f(hy - hr), INK, f(hx - 18), f(hy - hr + 2), INK, f(hx + 34), f(hy - hr), YELLOW)
    dip = '<g transform="translate(%s %s) rotate(-30)"><rect x="-6" y="-24" width="12" height="40" rx="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-6 -2 h12" stroke="%s" stroke-width="4"/></g>' % (f(h["R"][0]), f(h["R"][1] - 8), RED)
    return frame("bachelor", "#f5f1ff", p + cap + dip + star(40, 50, 8) + star(200, 40, 6), "#e2dcf5", 214)

@scene("bump")
def _():
    door = '<rect x="150" y="30" width="20" height="180" fill="%s"/>' % BROWN
    p, h, (hx, hy, hr) = person(124, 214, 0.85, ORANGE, "dizzy", arms=[("L", -150, 24)])
    bumpx = '<circle cx="%s" cy="%s" r="7" fill="#ffb3a0"/>' % (f(hx + 6), f(hy - hr + 2)) + star(hx + 22, hy - hr - 10, 8) + star(hx - 20, hy - hr - 16, 6)
    food = '<rect x="40" y="196" width="24" height="10" rx="4" fill="#e8b85a"/>'
    return frame("bump", "#f6f2ec", p + door + bumpx + food + text(196, 60, "BONK", 16, RED, 900), "#e7dccb", 210)

@scene("crucial")
def _():
    mach = '<rect x="30" y="60" width="120" height="110" rx="8" fill="#cfd6e3"/><circle cx="90" cy="110" r="24" fill="#2c3157"/>'
    plug = '<path d="M150 150 C180 150 180 200 200 200" stroke="%s" stroke-width="5" fill="none"/><rect x="196" y="190" width="20" height="18" rx="3" fill="%s"/><rect x="216" y="160" width="22" height="40" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (INK, INK)
    sw = '<rect x="110" y="140" width="28" height="18" rx="4" fill="#fff"/><rect x="112" y="142" width="12" height="14" rx="3" fill="%s"/>' % RED + text(124, 180, "OFF", 12, RED, 900)
    return frame("crucial", "#f2f4f8", mach + plug + sw + text(170, 60, "!!", 24, RED, 900), "#dfe3ea", 210)

@scene("draft")
def _():
    paper = '<rect x="40" y="30" width="160" height="180" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 56, "DRAFT", 13, GRAY, 900) + '<path d="M58 78 h110" stroke="%s" stroke-width="4"/>' % INK
    doodle = '<circle cx="120" cy="140" r="30" fill="none" stroke="%s" stroke-width="3"/><circle cx="110" cy="134" r="3" fill="%s"/><circle cx="130" cy="134" r="3" fill="%s"/><path d="M108 150 q12 10 24 0" stroke="%s" stroke-width="3" fill="none"/>' % (BLUE, BLUE, BLUE, BLUE)
    pencil = '<g transform="translate(200 170) rotate(30)"><rect x="-5" y="-40" width="10" height="44" fill="%s"/><path d="M-5 4 l5 10 l5 -10z" fill="%s"/></g>' % (YELLOW, SKIN)
    return frame("draft", "#f4f6fb", paper + doodle + pencil)

@scene("enclose")
def _():
    env = '<rect x="40" y="110" width="160" height="96" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M40 110 l80 50 l80 -50" stroke="#c7cbe0" stroke-width="2" fill="none"/>'
    photo = '<g transform="translate(120 90) rotate(-6)"><rect x="-40" y="-50" width="80" height="80" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="-34" y="-44" width="68" height="60" fill="#e8f4ff"/>' + cat(-8, 14, 0.7, "#f2a65a") + '</g>'
    return frame("enclose", "#f6f2ec", photo + env + arrow(200, 40, 160, 80, ORANGE, 4) + '<path d="M40 110 h160" stroke="#c7cbe0" stroke-width="2"/>', "#e7dccb", 214)

@scene("retrieve")
def _():
    t = tree(110, 214, 2)
    p = P(110, 130, 0.55, BLUE, "worried", arms=[("R", -40, 30)])
    hat = '<path d="M150 74 h30 l-4 -14 h-22z" fill="%s"/><rect x="144" y="72" width="42" height="6" rx="3" fill="%s"/>' % (RED, RED)
    ladder = '<path d="M196 210 L200 120 M216 210 L220 120" stroke="%s" stroke-width="4"/>' % BROWN + "".join('<path d="M%s %s h20" stroke="%s" stroke-width="3"/>' % (f(197 + (210 - y) * 0.04), y, BROWN) for y in (200, 180, 160, 140))
    return frame("retrieve", "#eef6fb", t + hat + p + text(40, 60, "help…", 14, GRAY, 900), "#a9d18e", 210)

@scene("shield")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.85, BLUE, "scared", arms=[("R", -30, 30)])
    bk = '<rect x="%s" y="%s" width="18" height="70" rx="3" fill="%s"/>' % (f(h["R"][0] + 4), f(hy - 40), GREEN)
    erasers = "".join('<g transform="translate(%s %s) rotate(%s)"><rect x="-10" y="-6" width="20" height="12" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/><rect x="-10" y="-6" width="8" height="12" fill="%s"/></g>' % (x, y, r, PINK) for x, y, r in ((160, 90, 20), (196, 130, -10), (180, 60, 40)))
    return frame("shield", "#f2f6ff", p + bk + erasers + motion(220, 90, 2, GRAY, 12, 8) + motion(228, 130, 2, GRAY, 10, 8), "#dbe4f5", 214)

@scene("stray")
def _():
    p = P(70, 214, 0.85, ORANGE, "surprised", legs=True)
    d = dog(170, 212, 1.1, "#c9a26b")
    prints = "".join('<circle cx="%s" cy="222" r="3" fill="#a8906a"/>' % x for x in (200, 214, 228))
    return frame("stray", "#f6f2ec", house(200, 120, 0.6) + p + d + prints + heart(176, 140, 0.7) + text(110, 60, "?", 20, GRAY, 900), "#e7dccb", 214)

@scene("surrender")
def _():
    p, h, _ = person(110, 214, 0.9, GREEN, "sleep", arms=[("R", -70, 40)])
    flag = '<path d="M%s %s V%s" stroke="%s" stroke-width="4"/><path d="M%s %s h40 v26 h-40z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0]), f(h["R"][1]), f(h["R"][1] - 50), BROWN, f(h["R"][0]), f(h["R"][1] - 50))
    return frame("surrender", "#eef8f1", sun(40, 40, 14) + p + flag + zzz(150, 110), "#d4ecdd", 214)

@scene("fraud")
def _():
    mail = '<rect x="30" y="30" width="180" height="140" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="30" y="30" width="180" height="26" rx="8" fill="#e2e8f0"/>' + text(120, 50, "FREE CASTLE!!", 13, RED, 900)
    castle = '<g transform="translate(120 130) scale(0.5)"><rect x="-50" y="-40" width="100" height="80" fill="#b7aea0"/><rect x="-60" y="-70" width="30" height="110" fill="#a39a8c"/><rect x="30" y="-70" width="30" height="110" fill="#a39a8c"/></g>'
    stamp = '<g transform="translate(160 150) rotate(-14)"><rect x="-42" y="-16" width="84" height="32" rx="4" fill="none" stroke="%s" stroke-width="4"/>' % RED + text(0, 7, "FAKE", 18, RED, 900) + '</g>'
    return frame("fraud", "#f4f6fb", mail + castle + stamp, "#dde3ee", 200)

@scene("hurdle")
def _():
    hd = '<path d="M140 210 V150 M200 210 V150" stroke="%s" stroke-width="5"/><rect x="134" y="146" width="72" height="12" fill="%s"/><path d="M134 152 h72" stroke="#fff" stroke-width="4" stroke-dasharray="8 8"/>' % (INK, RED)
    p = '<g transform="translate(150 140) rotate(-10)">' + P(0, 0, 0.6, BLUE, "worried", arms=[("L", -150, 24), ("R", -30, 24)], legs=True) + '</g>'
    return frame("hurdle", "#eef4fb", '<path d="M0 216 H240" stroke="#fff" stroke-width="3"/>' + hd + p + motion(110, 90, 3, GRAY, -16, 10), "#e8a87c", 210)

@scene("pioneer")
def _():
    land = '<path d="M0 180 C60 150 180 150 240 180 V240 H0Z" fill="#a9d18e"/>'
    p, h, _ = person(110, 170, 0.75, ORANGE, "proud", arms=[("R", -60, 30)])
    flag = '<path d="M%s %s V%s" stroke="%s" stroke-width="4"/><path d="M%s %s h34 l-8 10 l8 10 h-34z" fill="%s"/>' % (f(h["R"][0]), f(h["R"][1] + 10), f(h["R"][1] - 60), INK, f(h["R"][0]), f(h["R"][1] - 60), RED)
    path_ = '<path d="M20 230 C60 200 80 190 100 176" stroke="#c9a26b" stroke-width="4" stroke-dasharray="6 6" fill="none"/>'
    return frame("pioneer", "#eaf4fb", sun(200, 40, 16) + land + path_ + p + flag + text(40, 60, "NEW!", 16, ORANGE, 900))

@scene("ritual")
def _():
    clk = '<g transform="translate(150 140)"><circle r="40" fill="%s"/>' % RED + clock(0, 0, 32, (0, -0.55), (0.55, 0)) + '<rect x="-14" y="-56" width="28" height="12" rx="4" fill="%s"/></g>' % INK
    hand = '<path d="M30 40 L140 80" stroke="%s" stroke-width="14" stroke-linecap="round"/><circle cx="142" cy="82" r="11" fill="%s"/>' % (BLUE, SKIN)
    tally = text(60, 200, "×7", 30, ORANGE, 900)
    return frame("ritual", "#f2f6ff", clk + hand + tally + text(196, 60, "snooze", 12, GRAY, 900), "#dbe4f5", 210)

@scene("seal")
def _():
    env = envelope(100, 120, 3, -4)
    sticker = '<circle cx="100" cy="132" r="16" fill="%s"/>' % RED + heart(100, 132, 0.7, "#fff")
    letter = '<rect x="180" y="150" width="44" height="56" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M188 166 h28 M188 178 h28 M188 190 h20" stroke="#dde3ee" stroke-width="3"/>'
    return frame("seal", "#fff4f8", env + sticker + letter + text(200, 130, "oops!", 13, RED, 900), "#f6dbe5", 210)

@scene("steer")
def _():
    cans = "".join('<rect x="%s" y="%s" width="20" height="24" rx="3" fill="%s"/>' % (150 + c * 22 - r * 11, 176 - r * 26, RED) for r in range(4) for c in range(4 - r))
    falling = '<rect x="214" y="60" width="20" height="24" rx="3" fill="%s" transform="rotate(30 224 72)"/>' % RED
    cart = '<path d="M30 140 h20 l14 50 h60 l10 -40 h-80" stroke="%s" stroke-width="4" fill="none"/><circle cx="72" cy="202" r="7" fill="%s"/><circle cx="118" cy="202" r="7" fill="%s"/>' % (INK, INK, INK)
    return frame("steer", "#fff6ee", cans + falling + cart + motion(28, 170, 3, GRAY, -16, 10) + text(150, 60, "CRASH!", 16, RED, 900), "#f3e3d0", 210)

@scene("suite")
def _():
    room = '<rect x="20" y="30" width="200" height="170" fill="#fdf3dc"/><path d="M60 30 v60 M180 30 v60" stroke="%s" stroke-width="4"/>' % YELLOW
    chand = '<path d="M120 30 v20" stroke="%s" stroke-width="2"/><path d="M96 50 h48 l-10 20 h-28z" fill="%s"/>' % (GRAY, YELLOW) + star(120, 80, 5)
    bed = '<rect x="50" y="140" width="140" height="50" rx="8" fill="%s"/><rect x="50" y="120" width="140" height="24" rx="8" fill="#a50e3e"/><rect x="66" y="128" width="40" height="18" rx="6" fill="#fff"/><rect x="134" y="128" width="40" height="18" rx="6" fill="#fff"/>' % "#d6336c"
    return frame("suite", "#f3e7c9", room + chand + bed + star(30, 120, 8) + star(210, 120, 8), "#c9a26b", 200)

@scene("trace")
def _():
    pl = plate(70, 150, 1.1) + '<path d="M50 146 q10 -8 20 0" stroke="#fff" stroke-width="4" fill="none"/>'
    prints = "".join('<ellipse cx="%s" cy="%s" rx="6" ry="9" fill="#fff" stroke="#e0d0b8" stroke-width="1.5" transform="rotate(70 %s %s)"/>' % (x, y, x, y) for x, y in ((110, 180), (134, 170), (158, 184), (182, 172), (206, 186)))
    return frame("trace", "#f6f2ec", pl + prints + magnifier(170, 100, 1.2) + text(60, 80, "gone?", 14, GRAY, 900), "#e7dccb", 160)

@scene("vanish")
def _():
    table = '<rect x="20" y="150" width="140" height="10" fill="%s"/><rect x="30" y="160" width="8" height="50" fill="%s"/><rect x="142" y="160" width="8" height="50" fill="%s"/>' % (BROWN, BROWN, BROWN)
    bill_ = '<rect x="70" y="130" width="40" height="22" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(90, 146, "¥¥¥", 10, INK, 900)
    ghost = '<g opacity=".25">' + P(190, 214, 0.75, ORANGE, "smile") + '</g>' + '<path d="M150 80 C170 60 210 60 230 80" stroke="%s" stroke-width="2" stroke-dasharray="4 4" fill="none"/>' % GRAY
    puff = cloud(190, 110, 0.6, "#e2e8f0")
    return frame("vanish", "#f6f2ec", table + bill_ + ghost + puff + text(200, 50, "poof!", 14, GRAY, 900), "#e7dccb", 210)


def banana(x, y, s=1, c=YELLOW, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><path d="M-26 -8 Q0 30 26 -10 Q0 16 -26 -8Z" fill="%s"/><path d="M26 -10 l4 -6" stroke="#5a4a2a" stroke-width="4" stroke-linecap="round"/></g>' % (x, y, rot, s, c)
def goat(x, base, s=1):
    return ('<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-30" rx="30" ry="18" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-20 -14 v14 M-6 -14 v14 M8 -14 v14 M20 -14 v14" stroke="#9aa3b5" stroke-width="5" stroke-linecap="round"/>'
            '<ellipse cx="34" cy="-46" rx="12" ry="14" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M28 -58 q-4 -14 -12 -14 M38 -58 q4 -14 12 -14" stroke="#a8906a" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="38" cy="-48" r="2.2" fill="%s"/><path d="M34 -34 v8" stroke="#c7cbe0" stroke-width="4"/></g>') % (x, base, s, INK)


@scene("brisk")
def _():
    p = P(120, 214, 0.85, TEAL, "happy", arms=[("L", 60, 30), ("R", 120, 30)], legs=True)
    return frame("brisk", "#eef7f5", sun(200, 40, 14) + motion(84, 130, 3, GRAY, -24, 12) + p + '<path d="M60 80 q10 -8 20 0" stroke="#9fd3ff" stroke-width="3" fill="none"/>', "#d3ebe6", 214)

@scene("depart")
def _():
    train = '<rect x="110" y="80" width="140" height="90" rx="12" fill="%s"/>' % BLUE + "".join('<rect x="%s" y="94" width="26" height="26" rx="3" fill="#e8f4ff"/>' % x for x in (122, 158, 194)) + '<rect x="160" y="100" width="14" height="14" rx="2" fill="%s"/>' % BROWN
    plat = '<rect x="0" y="176" width="240" height="10" fill="#94a3b8"/>'
    p = P(54, 176, 0.75, ORANGE, "shock", arms=[("R", -20, 34)])
    return frame("depart", "#eef0f5", train + plat + p + text(54, 50, "MY BAG!", 14, RED, 900) + arrow(140, 196, 210, 196, BLUE, 5), "#cfd6e3", 186)

@scene("furious")
def _():
    c = cat(110, 200, 1.6, "#f2a65a")
    brows = '<path d="M122 120 l12 6 M152 126 l12 -6" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % INK
    anger = '<path d="M180 50 l10 10 m0 -10 l-10 10 M196 66 l10 10 m0 -10 l-10 10" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % RED
    fur = '<path d="M80 160 l-6 -12 l10 4 l0 -14 l8 10 l4 -14 l6 14" stroke="#e08a3a" stroke-width="4" fill="none"/>'
    return frame("furious", "#fff0ea", c + brows + anger + fur + text(60, 60, "HISS!", 18, RED, 900), "#f3d6c9", 200)

@scene("impede")
def _():
    shop = '<rect x="170" y="70" width="70" height="140" fill="#ffe2b8"/><path d="M166 70 h80 l-8 -20 h-64z" fill="%s"/>' % ORANGE + text(205, 100, "BAKERY", 10, BROWN, 900)
    line = "".join(P(x, 214, 0.5, c, "neutral") for x, c in ((150, BLUE), (122, PINK), (94, GREEN), (66, PURPLE)))
    p = P(30, 214, 0.55, ORANGE, "worried")
    return frame("impede", "#f2f6ff", shop + line + p + clock(40, 60, 16, (0, -0.6), (0.6, 0)) + text(80, 64, "late!", 13, RED, 900), "#dbe4f5", 214)

@scene("insult")
def _():
    sushi = plate(120, 170, 1) + '<rect x="92" y="150" width="24" height="14" rx="6" fill="#fff"/><rect x="92" y="146" width="24" height="8" rx="3" fill="#ff8a65"/><rect x="124" y="150" width="24" height="14" rx="6" fill="#fff"/><rect x="124" y="146" width="24" height="8" rx="3" fill="#ffd27a"/>'
    ket = '<g transform="translate(150 110) rotate(30)"><rect x="-10" y="-30" width="20" height="40" rx="6" fill="%s"/><path d="M-4 -30 h8 v-8 h-8z" fill="#fff"/></g>' % RED
    chef, h, (hx, hy, hr) = person(60, 214, 0.8, "#fff", "angry")
    return frame("insult", "#f6f2ec", chef + chef_hat(hx, hy - hr - 4, 1) + sushi + ket + text(196, 70, "?!", 22, RED, 900), "#e7dccb", 210)

@scene("nourish")
def _():
    pl = plate(70, 170, 0.9) + '<circle cx="62" cy="164" r="10" fill="#fff"/><circle cx="62" cy="164" r="5" fill="%s"/>' % YELLOW + plate(170, 170, 0.9) + '<circle cx="162" cy="164" r="10" fill="#fff"/><circle cx="162" cy="164" r="5" fill="%s"/>' % YELLOW
    p = P(120, 130, 0.6, GREEN, "happy", arms=[("L", -140, 26), ("R", -40, 26)])
    return frame("nourish", "#f6fbef", p + pl + text(120, 210, "×2", 18, ORANGE, 900) + heart(200, 60, 0.8), "#e1efd2", 196)

@scene("ripen")
def _():
    b = banana(50, 120, 1.2, "#8fcf6a", -20) + banana(120, 120, 1.2, YELLOW, -20) + banana(190, 120, 1.2, "#8a6420", -20)
    return frame("ripen", "#fff8ea", b + arrow(76, 160, 96, 160, GRAY, 4) + arrow(146, 160, 166, 160, GRAY, 4) + text(190, 70, "oops", 13, GRAY, 900), "#f1e4c6", 200)

@scene("slump")
def _():
    axes = '<path d="M20 30 V110 H120" stroke="%s" stroke-width="3" fill="none"/>' % INK + '<path d="M24 50 L50 60 L76 90 L110 104" stroke="%s" stroke-width="4" fill="none"/>' % RED
    ch = chair(170, 206, 1, BROWN)
    p = '<g transform="translate(174 172) rotate(10)">' + P(0, 0, 0.6, BLUE, "tired") + '</g>'
    return frame("slump", "#f2f4f8", axes + ch + p + text(70, 140, "…", 22, GRAY, 900), "#dfe3ea", 206)

@scene("anthem")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, PURPLE, "surprised", arms=[("R", -60, 30)])
    mic = '<g transform="translate(%s %s) rotate(-20)"><rect x="-4" y="0" width="8" height="26" fill="%s"/><circle cx="0" cy="-4" r="8" fill="%s"/></g>' % (f(h["R"][0]), f(h["R"][1] - 6), INK, GRAY)
    notes = text(150, 60, "♪", 30, PURPLE, 900) + text(190, 90, "♫", 34, PURPLE, 900) + text(200, 40, "♪", 22, PURPLE, 900)
    spk = '<rect x="170" y="130" width="40" height="64" rx="4" fill="#3b3f55"/><path d="M176 140 l10 14 l-6 6 l14 18" stroke="%s" stroke-width="3" fill="none"/>' % YELLOW
    return frame("anthem", "#f5f1ff", p + mic + notes + spk, "#e2dcf5", 214)

@scene("blurry")
def _():
    photo = '<rect x="30" y="40" width="180" height="140" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="40" y="50" width="160" height="110" fill="#e8f4ff"/>'
    bld = "".join('<rect x="%s" y="80" width="40" height="80" fill="#94a3b8" opacity=".35"/>' % (x + dx) for x in (70, 130) for dx in (0, 8, -6))
    cam = '<rect x="150" y="186" width="56" height="34" rx="6" fill="%s"/><circle cx="178" cy="203" r="10" fill="#cfe3f5"/>' % INK
    return frame("blurry", "#f4f6fb", photo + bld + cam + text(70, 210, "?", 22, GRAY, 900))

@scene("flaw")
def _():
    ck = cake_(70, 140, 2.4)
    tooth = '<path d="M150 80 C150 60 200 60 200 80 C200 110 192 140 186 140 C182 140 180 118 175 118 C170 118 168 140 164 140 C158 140 150 110 150 80Z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><circle cx="184" cy="86" r="7" fill="#5a4a2a"/>'
    return frame("flaw", "#fff6f0", ck + tooth + text(120, 120, "+", 22, GRAY, 900) + text(176, 180, "dentist!", 14, RED, 900), "#f3e1d3", 200)

@scene("insane")
def _():
    snow = "".join('<circle cx="%s" cy="%s" r="3.5" fill="#fff"/>' % ((x * 37) % 240, (x * 53) % 200) for x in range(40))
    c = car(70, 170, 1, RED) + '<path d="M30 160 h80" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
    hs = house(180, 200, 0.7) + '<rect x="170" y="150" width="20" height="16" fill="%s"/>' % YELLOW
    return frame("insane", "#b8c4d6", snow + c + hs + cross(70, 110, 0.8) + check(180, 100, 0.8), "#ffffff", 196)

@scene("maternity")
def _():
    phone = '<rect x="70" y="30" width="100" height="180" rx="14" fill="%s"/><rect x="78" y="44" width="84" height="150" rx="4" fill="#fff6ea"/>' % INK
    baby = '<circle cx="120" cy="110" r="30" fill="%s"/>' % SKIN + face(120, 110, 1.1, "sleep") + '<path d="M120 80 q6 -10 0 -10" stroke="%s" stroke-width="3" fill="none"/>' % HAIR + '<path d="M90 150 q30 30 60 0z" fill="#ffc2d1"/>'
    return frame("maternity", "#fff2f6", phone + baby + heart(196, 60, 0.8, PINK) + heart(40, 120, 0.7, PINK) + text(200, 190, "×24", 14, PINK, 900))

@scene("parallel")
def _():
    fence = '<path d="M20 110 H220 M20 150 H220" stroke="%s" stroke-width="6"/>' % BROWN + "".join('<rect x="%s" y="90" width="10" height="80" fill="%s"/>' % (x, BROWN) for x in (30, 80, 130, 180))
    bike = '<g transform="translate(120 196)"><circle cx="-30" cy="0" r="18" fill="none" stroke="%s" stroke-width="5"/><circle cx="30" cy="0" r="18" fill="none" stroke="%s" stroke-width="5"/><path d="M-30 0 L-6 -26 H20 L30 0 M-6 -26 L0 0 L20 -26 M16 -36 h12" stroke="%s" stroke-width="4" fill="none"/></g>' % (INK, INK, BLUE)
    return frame("parallel", "#eef7ea", fence + bike + '<path d="M10 226 H230" stroke="%s" stroke-width="3" stroke-dasharray="8 6"/><path d="M10 60 H230" stroke="%s" stroke-width="3" stroke-dasharray="8 6"/>' % (ORANGE, ORANGE) + text(212, 50, "//", 16, ORANGE, 900), "#cfe3c4", 200)

@scene("successor")
def _():
    p1, h1, _ = person(60, 214, 0.9, PURPLE, "smile", arms=[("R", -20, 34)])
    p2, h2, _ = person(180, 214, 0.75, GREEN, "surprised", arms=[("L", -160, 30)])
    mic = '<g transform="translate(120 120) rotate(90)"><rect x="-4" y="0" width="8" height="22" fill="%s"/><circle cx="0" cy="-4" r="8" fill="%s"/></g>' % (INK, GRAY)
    return frame("successor", "#f5f1ff", p1 + p2 + mic + arrow(90, 90, 150, 90, ORANGE, 4) + star(120, 50, 8), "#e2dcf5", 214)

@scene("disgust")
def _():
    pl = plate(150, 170, 1.1) + '<circle cx="134" cy="160" r="9" fill="#7fbf6a"/><circle cx="152" cy="164" r="8" fill="%s"/><rect x="160" y="154" width="18" height="8" rx="3" fill="#d8e8b0"/>' % ORANGE
    p, h, (hx, hy, hr) = person(60, 214, 0.9, ORANGE, "sad")
    tongue = '<ellipse cx="%s" cy="%s" rx="4" ry="5" fill="#ff8fb1"/>' % (f(hx), f(hy + 14))
    return frame("disgust", "#f6f6f0", pl + p + tongue + text(160, 90, "bleh…", 16, GREEN, 900), "#e4e4d6", 214)

@scene("exclaim")
def _():
    p = P(80, 196, 0.85, ORANGE, "happy", arms=[("L", -130, 34), ("R", -50, 34)], legs=True)
    ch = chair(80, 214, 0.6, GRAY)
    d = plate(180, 170, 0.7) + cake_(172, 160, 1) + plate(190, 196, 0.7) + cake_(182, 186, 1)
    return frame("exclaim", "#fff8ee", ch + p + d + text(150, 60, "2nd!!", 22, RED, 900), "#f1e2c9", 214)

@scene("inhale")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.95, BLUE, "surprised")
    air = '<path d="M200 90 Q150 80 %s %s M200 120 Q150 120 %s %s" stroke="#9fd3ff" stroke-width="4" fill="none" stroke-linecap="round"/>' % (f(hx + 16), f(hy + 10), f(hx + 16), f(hy + 12))
    fly = '<g transform="translate(150 96)"><circle r="4" fill="%s"/><ellipse cx="-3" cy="-5" rx="4" ry="2.5" fill="#dbeafe"/><ellipse cx="3" cy="-5" rx="4" ry="2.5" fill="#dbeafe"/></g>' % INK
    return frame("inhale", "#eef5fb", air + fly + p + arrow(210, 105, 180, 105, GRAY, 3) + text(190, 60, "!", 22, RED, 900), "#d8e6f0", 214)

@scene("lump")
def _():
    bowl = '<path d="M50 140 h140 a70 50 0 0 1 -140 0z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>'
    lp = '<path d="M90 140 C90 100 150 100 150 140Z" fill="#f3e0a8"/><path d="M104 120 q10 -6 20 0" stroke="#e0c27a" stroke-width="3" fill="none"/>'
    spoon = '<g transform="translate(160 100) rotate(30)"><rect x="-3" y="-50" width="6" height="50" fill="%s"/><ellipse cx="0" cy="4" rx="9" ry="12" fill="%s"/></g>' % (GRAY, GRAY)
    return frame("lump", "#fff8ea", lp + bowl + spoon + text(120, 60, "clonk", 16, GRAY, 900), "#f1e4c6", 200)

@scene("muddy")
def _():
    d = dog(70, 206, 1.2, "#8a6a4a") + motion(30, 160, 3, "#8a6a4a", -12, 8)
    p, h, (hx, hy, hr) = person(170, 214, 0.9, "#fff", "shock")
    spl = "".join('<circle cx="%s" cy="%s" r="%s" fill="#8a6a4a"/>' % (x, y, r) for x, y, r in ((154, 176, 6), (176, 166, 5), (186, 190, 7), (164, 196, 4), (120, 150, 4), (130, 170, 3)))
    return frame("muddy", "#f6f2ec", d + p + spl + text(120, 60, "shake!", 14, BROWN, 900), "#a8906a", 214)

@scene("plentiful")
def _():
    table = '<rect x="10" y="150" width="220" height="12" fill="%s"/>' % BROWN
    snacks = chips(40, 120, 0.7) + chips(80, 116, 0.7, BLUE) + cookie(126, 136, 12) + cookie(146, 130, 12) + burger(186, 128, 0.9) + cake_(120, 112, 1) + '<circle cx="210" cy="96" r="8" fill="%s"/><circle cx="198" cy="100" r="8" fill="%s"/>' % (RED, PINK)
    return frame("plentiful", "#fff8ee", snacks + table + star(30, 40, 8) + star(210, 40, 8) + star(120, 30, 6), "#f1e2c9", 200)

@scene("scratch")
def _():
    sofa = '<rect x="30" y="110" width="180" height="80" rx="14" fill="%s"/><rect x="20" y="90" width="30" height="100" rx="10" fill="#1a8f86"/>' % TEAL
    marks = '<path d="M60 120 l20 50 M72 118 l20 50 M84 116 l20 50" stroke="#e8f4ff" stroke-width="4" stroke-linecap="round"/>'
    c = cat(150, 200, 1.1, "#f2a65a", "half")
    paw = '<path d="M120 150 l-16 -10" stroke="#f2a65a" stroke-width="8" stroke-linecap="round"/>'
    return frame("scratch", "#f6f2ec", sofa + marks + paw + c + text(100, 60, "scritch", 14, GRAY, 900), "#e7dccb", 200)

@scene("sprain")
def _():
    curb = '<rect x="130" y="196" width="110" height="14" fill="#cfd6e3"/>'
    p = '<g transform="translate(110 210) rotate(-8)">' + P(0, 0, 0.8, ORANGE, "worried", legs=True) + '</g>'
    ankle = '<circle cx="114" cy="206" r="10" fill="none" stroke="%s" stroke-width="3"/>' % RED + text(150, 180, "ouch", 13, RED, 900)
    return frame("sprain", "#f2f4f8", curb + p + ankle + arrow(170, 150, 140, 190, GRAY, 3) + text(190, 140, "2 cm", 12, GRAY, 900), "#dfe3ea", 210)

@scene("summit")
def _():
    mt = '<path d="M0 220 L120 60 L240 220Z" fill="#8fa3b8"/><path d="M96 92 L120 60 L144 92 L132 86 L120 96 L108 86Z" fill="#fff"/>'
    p = P(120, 74, 0.45, ORANGE, "shock")
    box_ = '<rect x="140" y="50" width="26" height="16" rx="3" fill="%s"/>' % BLUE + text(156, 36, "empty!", 11, RED, 900)
    flag = '<path d="M96 76 V40" stroke="%s" stroke-width="3"/><path d="M96 40 h18 l-4 6 l4 6 h-18z" fill="%s"/>' % (INK, RED)
    return frame("summit", "#e6f0fb", mt + flag + p + box_ + cloud(40, 70, 0.6) + cloud(200, 100, 0.6))

@scene("vibrant")
def _():
    stalls = "".join('<rect x="%s" y="110" width="66" height="90" fill="#fff6ea"/><path d="M%s 110 h70 l-8 -22 h-54z" fill="%s"/>' % (x, x - 2, c) for x, c in ((10, RED), (88, GREEN), (166, ORANGE)))
    goods = "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, c) for x, y, c in ((26, 150, RED), (44, 150, YELLOW), (36, 136, ORANGE), (104, 150, GREEN), (122, 150, "#7fd99a"), (114, 136, PURPLE), (182, 150, PINK), (200, 150, YELLOW), (190, 136, BLUE)))
    flags = '<path d="M0 50 Q120 80 240 50" stroke="%s" stroke-width="2" fill="none"/>' % INK + "".join('<path d="M%s %s l8 14 l8 -14z" fill="%s"/>' % (x, 52 + (8 if 60 < x < 180 else 2), c) for x, c in ((20, RED), (60, YELLOW), (100, BLUE), (140, GREEN), (180, PINK), (210, ORANGE)))
    return frame("vibrant", "#fff8ee", flags + stalls + goods, "#f1e2c9", 200)

@scene("attentive")
def _():
    board = '<rect x="20" y="16" width="200" height="60" rx="4" fill="#2f4a3a"/>' + text(120, 54, "ON THE TEST!", 18, YELLOW, 900)
    kids = "".join(P(x, 214, 0.6, c, "surprised") for x, c in ((40, BLUE), (100, ORANGE), (160, GREEN), (215, PINK)))
    pens = "".join('<path d="M%s 150 l10 -20" stroke="%s" stroke-width="3"/>' % (x + 16, INK) for x in (40, 100, 160))
    return frame("attentive", "#f2f2f5", board + kids + pens + star(30, 100, 6) + star(210, 100, 6), "#e0e0e8", 214)

@scene("confession")
def _():
    p = P(70, 214, 0.9, ORANGE, "worried")
    bag = '<path d="M140 120 h80 l-6 80 h-68z" fill="#c9a26b"/><path d="M160 120 q20 -24 40 0" stroke="#a8734a" stroke-width="5" fill="none"/>'
    box_ = '<rect x="150" y="100" width="50" height="30" rx="3" fill="#ffc2d1"/>' + text(175, 120, "CAKE", 10, RED, 900)
    return frame("confession", "#fff8ee", p + box_ + bag + magnifier(196, 70, 0.8) + text(110, 70, "…I did it", 13, GRAY, 900) + sweat(100, 100), "#f1e2c9", 214)

@scene("damp")
def _():
    line = '<path d="M10 50 Q120 70 230 50" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    shirt = '<path d="M90 60 l18 -10 h24 l18 10 l-10 18 l-8 -6 v60 h-40 v-60 l-8 6z" fill="#9fb3c8"/>'
    shorts = '<path d="M164 62 h44 v40 h-18 l-4 -14 l-4 14 h-18z" fill="%s"/>' % BLUE
    drips = "".join('<path d="M%s %s q-5 8 0 11 q5 -3 0 -11z" fill="#7cc4ff"/>' % (x, y) for x, y in ((104, 150), (120, 160), (136, 148), (178, 116), (196, 126)))
    return frame("damp", "#eef0f5", line + shirt + shorts + drips + cloud(50, 110, 0.7, "#cfd6e3"), "#d8dce6", 200)

@scene("erect")
def _():
    base_ = '<rect x="80" y="160" width="80" height="40" fill="#b7aea0"/>'
    st = '<g opacity=".95">' + dog(120, 160, 1.3, "#a39a8c", sit=True) + '</g>'
    crane = '<path d="M200 200 V40 H120" stroke="%s" stroke-width="6" fill="none"/><path d="M130 40 V70" stroke="%s" stroke-width="2"/>' % (YELLOW, INK)
    return frame("erect", "#eef4fb", crane + base_ + st + text(50, 70, "NEW!", 14, ORANGE, 900), "#d8e2ee", 200)

@scene("impassable")
def _():
    hall = '<rect x="0" y="150" width="240" height="70" fill="#d9cbb5"/>'
    p = '<g transform="translate(120 206) rotate(-90)">' + P(0, 0, 0.75, ORANGE, "sleep", legs=True) + '</g>'
    kids = P(30, 214, 0.55, BLUE, "surprised") + P(214, 214, 0.55, GREEN, "surprised")
    return frame("impassable", "#f2f2f5", hall + kids + p + zzz(150, 150) + cross(120, 70, 0.9), "#d9cbb5", 214)

@scene("nosy")
def _():
    fence = '<rect x="0" y="120" width="240" height="90" fill="#d6a56f"/>' + "".join('<path d="M%s 120 V210" stroke="#a8734a" stroke-width="2"/>' % x for x in range(20, 240, 30))
    nb, h, (hx, hy, hr) = person(70, 168, 0.85, PINK, "think", hairstyle="long", arms=[("R", -60, 30)])
    bags = '<rect x="160" y="140" width="50" height="50" rx="4" fill="#fff"/>' + "".join('<path d="M%s 150 h12 l-2 -10 h-8z" fill="#ffe08a"/>' % x for x in (166, 182, 196))
    return frame("nosy", "#eef6fb", nb + fence + bags + magnifier(110, 90, 1.1) + text(140, 50, "why?", 16, PINK, 900), "#a9d18e", 210)

@scene("spectacle")
def _():
    bus = '<g transform="translate(176 150)"><rect x="-50" y="-50" width="100" height="56" rx="8" fill="%s"/>' % YELLOW + "".join('<rect x="%s" y="-40" width="16" height="16" rx="2" fill="#e8f4ff"/>' % x for x in (-40, -18, 4, 26)) + '<circle cx="-28" cy="8" r="9" fill="%s"/><circle cx="28" cy="8" r="9" fill="%s"/></g>' % (INK, INK)
    p = P(70, 200, 0.75, ORANGE, "shock", arms=[("R", -20, 34)], legs=True)
    slip = '<path d="M50 200 h18 v6 h-18z M70 210 h18 v6 h-18z" fill="%s"/>' % PINK
    crowd = '<circle cx="20" cy="110" r="10" fill="%s"/><circle cx="36" cy="100" r="10" fill="%s"/>' % (GREEN, PURPLE) + text(28, 80, "wow", 11, GRAY, 900)
    return frame("spectacle", "#f2f6ff", bus + motion(250, 120, 3, GRAY, -12, 10) + crowd + p + slip, "#dbe4f5", 214)

@scene("vacuum")
def _():
    jar = '<path d="M60 200 V90 a60 60 0 0 1 120 0 V200" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="4"/><rect x="40" y="200" width="160" height="12" fill="#94a3b8"/>'
    bell = '<g transform="translate(120 130)"><path d="M-22 18 C-22 -18 22 -18 22 18 h6 v8 h-56 v-8z" fill="%s"/><circle cx="0" cy="30" r="5" fill="%s"/></g>' % (YELLOW, BROWN)
    nosound = '<path d="M196 110 q14 20 0 40" stroke="%s" stroke-width="4" fill="none"/>' % GRAY + cross(210, 70, 0.7)
    pipe = '<path d="M200 206 H236" stroke="%s" stroke-width="6"/>' % GRAY
    return frame("vacuum", "#f4f6fb", jar + bell + nosound + pipe + text(120, 60, "…", 22, GRAY, 900))

@scene("comrade")
def _():
    shop = '<rect x="180" y="60" width="60" height="150" fill="#ffe2b8"/>' + '<circle cx="210" cy="100" r="16" fill="#f2a0b8"/><circle cx="210" cy="100" r="6" fill="#ffe2b8"/>'
    p1 = P(130, 214, 0.75, ORANGE, "happy", arms=[("L", -150, 26)])
    p2 = P(80, 214, 0.75, BLUE, "happy", arms=[("R", -30, 26)])
    line = "".join('<circle cx="%s" cy="190" r="9" fill="#c7cbe0"/>' % x for x in (20, 40))
    return frame("comrade", "#fff8ee", shop + line + p2 + p1 + clock(40, 50, 16, (0, -0.6), (0.6, 0)) + text(80, 54, "3h", 14, GRAY, 900), "#f1e2c9", 214)

@scene("diagonally")
def _():
    field = '<rect x="20" y="20" width="200" height="200" fill="#a9d18e" stroke="#fff" stroke-width="4"/>'
    paths = '<path d="M30 210 H210 V30" stroke="#fff" stroke-width="4" stroke-dasharray="8 8" fill="none"/><path d="M30 210 L210 30" stroke="%s" stroke-width="6" stroke-dasharray="12 8"/>' % ORANGE
    p = P(120, 130, 0.45, BLUE, "smirk")
    return frame("diagonally", "#eef7ea", field + paths + p + text(70, 60, "-11 steps", 13, ORANGE, 900))

@scene("fussy")
def _():
    bowls = "".join('<path d="M%s 196 h40 a20 12 0 0 1 -40 0z" fill="%s"/>' % (x, c) for x, c in ((20, BLUE), (180, GREEN))) + cross(40, 160, 0.6) + cross(200, 160, 0.6)
    good = '<path d="M100 196 h40 a20 12 0 0 1 -40 0z" fill="%s"/>' % RED + fish(120, 190, 0.8, "#e86a7a") + check(120, 150, 0.6)
    c = cat(110, 120, 1, "#f2a65a", "half")
    return frame("fussy", "#fff6f0", c + bowls + good, "#f3e1d3", 206)

@scene("partition")
def _():
    wall = '<rect x="112" y="60" width="12" height="150" fill="#c7cbe0"/>'
    desk = '<rect x="20" y="150" width="86" height="10" fill="%s"/>' % BROWN
    p = P(60, 156, 0.6, PURPLE, "worried")
    machine = '<rect x="150" y="100" width="60" height="100" rx="6" fill="#3b3f55"/><rect x="164" y="150" width="30" height="30" fill="#cfd6e3"/><path d="M170 154 h18 v20 a4 4 0 0 1 -4 4 h-10 a4 4 0 0 1 -4 -4z" fill="#fff"/>' + '<path d="M172 140 q4 -8 0 -14 M184 140 q4 -8 0 -14" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY
    return frame("partition", "#f6f2ec", wall + desk + p + machine + text(118, 46, "so close…", 12, GRAY, 900), "#e7dccb", 210)

@scene("rally")
def _():
    crowd = "".join(P(x, 230 + (i % 2) * 6, 0.5, c, "happy", arms=[("R", -70, 30)]) for i, (x, c) in enumerate(((24, RED), (60, BLUE), (96, GREEN), (132, ORANGE), (168, PURPLE), (204, PINK))))
    banner = '<rect x="40" y="40" width="160" height="40" rx="4" fill="%s"/>' % YELLOW + text(120, 66, "YES!!", 18, INK, 900) + '<path d="M50 80 V130 M190 80 V130" stroke="%s" stroke-width="4"/>' % BROWN
    return frame("rally", "#f2f6ff", banner + crowd)

@scene("recollect")
def _():
    g = goat(140, 206, 1.1)
    hw = '<g transform="translate(186 152) rotate(10)"><rect x="-14" y="-10" width="30" height="22" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/>' + text(1, 6, "HW", 9, BLUE, 900) + '</g>'
    th = thought(130, 60, 140, 80) + '<circle cx="60" cy="120" r="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    p = P(40, 214, 0.6, ORANGE, "think")
    return frame("recollect", "#eef7ea", th + p + g + hw + text(130, 68, "I think…", 14, PURPLE, 900), "#cfe3c4", 210)

@scene("salute")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, ORANGE, "proud", arms=[("R", -80, 22)])
    hand = '<path d="M%s %s L%s %s" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % (f(h["R"][0]), f(h["R"][1]), f(hx + 8), f(hy - 14), SKIN)
    staff = "".join(P(x, 214, 0.65, "#fff", "happy") for x in (160, 210))
    hats = '<rect x="148" y="104" width="24" height="10" rx="4" fill="%s"/><rect x="198" y="104" width="24" height="10" rx="4" fill="%s"/>' % (PINK, PINK)
    return frame("salute", "#fff8ee", p + hand + staff + hats + text(120, 50, "THANK YOU!", 14, ORANGE, 900), "#f1e2c9", 214)

@scene("slant")
def _():
    paper = '<rect x="20" y="40" width="200" height="140" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    words = '<g transform="skewX(-35) translate(90 0)">' + text(120, 100, "Hello", 30, BLUE, 900) + text(110, 150, "class", 30, BLUE, 900) + '</g>'
    return frame("slant", "#f2f6ff", paper + words + '<path d="M40 200 L80 150" stroke="%s" stroke-width="3" stroke-dasharray="6 4"/>' % RED, "#dbe4f5", 200)

@scene("snatch")
def _():
    p, h, _ = person(70, 214, 0.85, BLUE, "shock", arms=[("R", -40, 30)])
    gull = seagull(170, 80, 1.3, flip=False)
    sand = '<g transform="translate(196 104) rotate(10)"><path d="M-16 -10 h32 l-16 24z" fill="#f3d9a6"/><path d="M-12 -6 h24" stroke="#7bc96f" stroke-width="4"/></g>'
    return frame("snatch", "#eef6fb", '<rect x="0" y="150" width="240" height="20" fill="#6fb8e8"/>' + p + gull + sand + motion(140, 70, 3, GRAY, -16, 8) + text(60, 50, "HEY!", 16, RED, 900), "#f1e4c6", 170)

@scene("torch")
def _():
    runner, h, _ = person(80, 210, 0.85, "#fff", "happy", arms=[("R", -70, 40)], legs=True)
    t = '<path d="M%s %s l-6 30 h12z" fill="%s"/>' % (f(h["R"][0]), f(h["R"][1] - 4), YELLOW) + flame(h["R"][0], h["R"][1] - 6, 0.6)
    p2 = P(170, 210, 0.75, ORANGE, "happy", legs=True)
    sandals = '<path d="M158 208 h14 M176 208 h14" stroke="%s" stroke-width="4"/>' % BROWN
    return frame("torch", "#f2f6ff", runner + t + p2 + sandals + motion(140, 150, 3, GRAY, -14, 10), "#dbe4f5", 210)


def donut(x, y, r=14, c="#f2a0b8"):
    return '<circle cx="%s" cy="%s" r="%s" fill="#e8b85a"/><circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%s" cy="%s" r="%s" fill="#fff8ee"/>' % (x, y, r, x, f(y - 1), f(r * 0.85), c, x, y, f(r * 0.35))
def pancake_stack(x, base, n=6):
    return "".join('<ellipse cx="%s" cy="%s" rx="40" ry="9" fill="#e8b85a" stroke="#c9862c" stroke-width="2"/>' % (x, base - i * 11) for i in range(n)) + '<rect x="%s" y="%s" width="16" height="10" rx="2" fill="%s"/>' % (x - 8, base - n * 11 - 8, YELLOW)
def guitar(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><circle cx="0" cy="14" r="18" fill="#c96a3c"/><circle cx="0" cy="-6" r="13" fill="#c96a3c"/><circle cx="0" cy="8" r="5" fill="#3b2a1f"/><rect x="-3" y="-50" width="6" height="44" fill="#7a4f2f"/></g>' % (x, y, rot, s)


@scene("adorable")
def _():
    d = dog(110, 206, 1.4, "#e8c08a", sit=True)
    return frame("adorable", "#fff2f6", d + heart(50, 60, 1.1) + heart(196, 50, 0.9, PINK) + heart(200, 110, 0.6, PINK) + star(40, 130, 7), "#f6d9e3", 206)

@scene("agitate")
def _():
    v = vacuum(170, 206, 1.1)
    c = '<g transform="translate(70 170)">' + cat(0, 30, 1, "#f2a65a") + '</g>'
    fur = '<path d="M46 160 l-6 -10 l8 2 l0 -12 l8 8 l4 -12 l6 12" stroke="#e08a3a" stroke-width="3" fill="none"/>'
    return frame("agitate", "#f6f2ec", v + c + fur + text(180, 60, "VRRRR", 16, GRAY, 900) + text(60, 90, "!!", 22, RED, 900) + motion(40, 120, 3, GRAY, -10, 8), "#e7dccb", 206)

@scene("crisp")
def _():
    toast = '<rect x="60" y="70" width="120" height="110" rx="24" fill="#c9862c"/><rect x="72" y="84" width="96" height="84" rx="16" fill="#e8b85a"/>'
    bite = '<circle cx="180" cy="90" r="22" fill="#fff8ee"/>'
    crumbs = "".join('<path d="M%s %s l6 -2 l-2 6z" fill="#c9862c"/>' % (x, y) for x, y in ((196, 120), (206, 140), (190, 150), (210, 100)))
    return frame("crisp", "#fff8ee", toast + bite + crumbs + text(120, 50, "CRUNCH!", 18, ORANGE, 900), "#f1e2c9", 200)

@scene("crouch")
def _():
    sofa = '<rect x="20" y="120" width="130" height="80" rx="14" fill="%s"/><rect x="10" y="100" width="26" height="100" rx="10" fill="#3d63d6"/>' % BLUE
    p = '<g transform="translate(180 210)"><ellipse cx="0" cy="-20" rx="26" ry="22" fill="%s"/></g>' % ORANGE + '<circle cx="176" cy="160" r="18" fill="%s"/>' % SKIN + face(176, 160, 0.8, "worried") + '<path d="M158 158 C158 136 194 136 194 158 C186 150 166 150 158 158Z" fill="%s"/>' % HAIR
    sink = '<rect x="190" y="60" width="50" height="40" fill="#cfd6e3"/>' + "".join('<ellipse cx="214" cy="%s" rx="18" ry="4" fill="#fff" stroke="#c7cbe0"/>' % y for y in (56, 50, 44))
    return frame("crouch", "#f6f2ec", sink + sofa + p + text(90, 60, "shh…", 14, GRAY, 900), "#e7dccb", 206)

@scene("curb")
def _():
    puds = "".join('<g transform="translate(%s 150)"><path d="M-16 0 h32 l-5 -24 h-22z" fill="#ffe08a"/><path d="M-11 -24 h22 v5 h-22z" fill="#a8734a"/></g>' % x for x in (40, 80, 120, 160, 200))
    x_ = '<path d="M60 110 L220 190" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % RED
    return frame("curb", "#fff8ee", puds + x_ + text(120, 60, "1 a day!", 22, RED, 900) + '<circle cx="40" cy="150" r="26" fill="none" stroke="%s" stroke-width="4"/>' % GREEN, "#f1e2c9", 160)

@scene("frantic")
def _():
    door = '<rect x="170" y="40" width="60" height="170" fill="%s"/><circle cx="182" cy="130" r="5" fill="%s"/>' % (BROWN, YELLOW)
    keys = '<path d="M182 134 v14" stroke="%s" stroke-width="2"/><circle cx="182" cy="154" r="6" fill="none" stroke="%s" stroke-width="3"/>' % (GRAY, YELLOW)
    p = P(80, 214, 0.85, ORANGE, "shock", arms=[("L", -150, 34), ("R", -30, 34)])
    items = '<rect x="20" y="196" width="20" height="10" fill="%s"/><rect x="120" y="200" width="16" height="8" fill="%s"/>' % (PINK, BLUE) + text(60, 40, "where?!", 16, RED, 900)
    return frame("frantic", "#f6f2ec", door + keys + p + items + sweat(110, 100) + '<circle cx="182" cy="150" r="16" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="4 3"/>' % RED, "#e7dccb", 210)

@scene("immeasurable")
def _():
    table = '<rect x="10" y="150" width="220" height="10" fill="%s"/>' % BROWN
    foods = burger(40, 130, 0.8) + cake_(90, 136, 1) + pizza_slice(140, 130, 0.8, 180) + cookie(190, 136, 12) + cookie(210, 130, 10)
    tape = '<rect x="30" y="40" width="180" height="22" rx="3" fill="%s"/>' % YELLOW + "".join('<path d="M%s 40 v8" stroke="%s" stroke-width="2"/>' % (x, INK) for x in range(36, 210, 12)) + text(120, 90, "∞", 34, ORANGE, 900)
    return frame("immeasurable", "#fff8ee", tape + table + foods, "#f1e2c9", 160)

@scene("pinpoint")
def _():
    mapx = '<rect x="20" y="30" width="200" height="170" rx="6" fill="#e8f4e0"/><path d="M20 110 H220 M100 30 V200" stroke="#fff" stroke-width="10"/><path d="M20 160 C80 140 140 180 220 150" stroke="#9fd3ff" stroke-width="10" fill="none"/>'
    pin = '<path d="M150 90 C150 66 180 66 180 90 C180 104 165 118 165 118 C165 118 150 104 150 90Z" fill="%s"/><circle cx="165" cy="88" r="5" fill="#fff"/>' % RED
    return frame("pinpoint", "#f4f6fb", mapx + pin + '<circle cx="165" cy="118" r="10" fill="none" stroke="%s" stroke-width="2"/><circle cx="165" cy="118" r="18" fill="none" stroke="%s" stroke-width="1.5"/>' % (RED, RED))

@scene("recede")
def _():
    road = '<path d="M60 240 L116 120 H124 L180 240Z" fill="#8892a6"/><path d="M120 240 V130" stroke="#fff" stroke-width="3" stroke-dasharray="10 8"/>'
    bus = '<rect x="110" y="120" width="20" height="12" rx="2" fill="%s"/>' % YELLOW
    p = P(40, 214, 0.75, ORANGE, "shock", arms=[("R", -30, 30)])
    return frame("recede", "#eef0f5", '<rect x="0" y="120" width="240" height="120" fill="#a9d18e"/>' + road + bus + p + text(160, 80, "wait!", 16, RED, 900))

@scene("console")
def _():
    kid = P(170, 214, 0.65, PINK, "sad")
    tears = '<path d="M162 140 v12 M178 140 v12" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>'
    p, h, _ = person(70, 214, 0.85, ORANGE, "smile", arms=[("R", -10, 40)])
    half = '<path d="M%s %s a14 14 0 0 1 0 28z" fill="#e8b85a"/><path d="M%s %s a12 12 0 0 1 0 24z" fill="#f2a0b8"/>' % (f(h["R"][0] + 6), f(h["R"][1] - 14), f(h["R"][0] + 6), f(h["R"][1] - 12))
    return frame("console", "#fff2f6", kid + tears + p + half + heart(120, 60, 0.9), "#f6d9e3", 214)

@scene("crude")
def _():
    napkin = '<rect x="40" y="40" width="160" height="160" rx="4" fill="#fff" stroke="#e2e8f0" stroke-width="2"/><path d="M40 40 L200 200" stroke="#f1f5f9" stroke-width="2"/>'
    scrib = '<path d="M60 170 C80 120 90 160 120 110 S170 90 180 70" stroke="%s" stroke-width="3" fill="none"/><path d="M70 90 h20 v20 h-20z M140 150 l14 -14" stroke="%s" stroke-width="3" fill="none"/>' % (BLUE, BLUE) + cross(180, 66, 0.5)
    return frame("crude", "#f4f2ee", napkin + scrib + text(120, 225, "?", 18, GRAY, 900))

@scene("dazed")
def _():
    p = P(110, 214, 0.9, BLUE, "dizzy")
    orbit = "".join(star(110 + 40 * math.cos(math.radians(a)), 74 + 10 * math.sin(math.radians(a)), 7) for a in (0, 120, 240))
    door = '<rect x="170" y="40" width="60" height="170" fill="#d9cbb5"/>' + text(200, 70, "MATH", 12, BROWN, 900)
    return frame("dazed", "#f2f6ff", door + p + orbit + text(40, 60, "3h…", 16, GRAY, 900), "#dbe4f5", 214)

@scene("deflect")
def _():
    goal = '<path d="M10 200 V60 H90" stroke="#fff" stroke-width="6" fill="none"/>'
    keeper = P(50, 210, 0.7, GREEN, "surprised", arms=[("R", -30, 34)])
    ball = '<circle cx="110" cy="80" r="12" fill="#fff" stroke="%s" stroke-width="2"/><path d="M104 76 l6 -4 l6 4 l-2 6 h-8z" fill="%s"/>' % (INK, INK)
    path_ = '<path d="M90 100 L110 80 L180 110" stroke="%s" stroke-width="3" stroke-dasharray="6 4" fill="none"/>' % GRAY
    p2 = P(196, 214, 0.65, ORANGE, "dizzy")
    return frame("deflect", "#eaf4e4", goal + keeper + path_ + ball + p2 + star(196, 114, 7), "#a9d18e", 210)

@scene("ditch")
def _():
    gnd = '<path d="M0 160 H90 L110 210 H150 L170 160 H240 V240 H0Z" fill="#a9d18e"/><path d="M110 210 H150" stroke="#6b8f4a" stroke-width="10"/>'
    bike = '<g transform="translate(130 196) rotate(30)"><circle cx="-20" cy="0" r="13" fill="none" stroke="%s" stroke-width="4"/><circle cx="20" cy="0" r="13" fill="none" stroke="%s" stroke-width="4"/><path d="M-20 0 L-4 -18 H14 L20 0" stroke="%s" stroke-width="4" fill="none"/></g>' % (INK, INK, BLUE)
    g = goose(200, 160, 0.6)
    return frame("ditch", "#eaf4fb", gnd + bike + g + text(60, 80, "oops", 16, GRAY, 900) + text(196, 70, "HONK", 13, ORANGE, 900))

@scene("influx")
def _():
    shop = '<rect x="150" y="60" width="90" height="150" fill="#ffe2b8"/><path d="M146 60 h98 l-8 -22 h-82z" fill="%s"/><rect x="170" y="120" width="40" height="90" fill="%s"/>' % (ORANGE, BROWN)
    crowd = "".join(P(x, 214 + (i % 2) * 8, 0.5, c, "happy") for i, (x, c) in enumerate(((20, BLUE), (44, PINK), (68, GREEN), (92, PURPLE), (116, RED), (140, TEAL))))
    return frame("influx", "#fff8ee", shop + crowd + arrow(40, 110, 150, 110, ORANGE, 6) + star(196, 30, 8), "#f1e2c9", 214)

@scene("intersect")
def _():
    floor = '<rect x="90" y="0" width="60" height="240" fill="#e2d6c2"/><rect x="0" y="90" width="240" height="60" fill="#e2d6c2"/>'
    trays = "".join('<rect x="%s" y="%s" width="20" height="12" rx="2" fill="%s"/>' % (x, y, ORANGE) for x, y in ((110, 20), (110, 200), (20, 114), (200, 114)))
    arrows_ = arrow(120, 40, 120, 80, GRAY, 3) + arrow(120, 196, 120, 160, GRAY, 3) + arrow(40, 120, 80, 120, GRAY, 3) + arrow(196, 120, 160, 120, GRAY, 3)
    p = '<circle cx="120" cy="120" r="16" fill="%s"/>' % SKIN + face(120, 120, 0.7, "smirk")
    return frame("intersect", "#f4f0e8", floor + arrows_ + trays + p)

@scene("relay")
def _():
    p1, h1, _ = person(70, 200, 0.8, BLUE, "happy", arms=[("R", -10, 40)], legs=True)
    p2, h2, _ = person(180, 200, 0.8, RED, "happy", arms=[("L", -170, 30)], legs=True)
    baton = '<rect x="%s" y="%s" width="30" height="10" rx="4" fill="%s"/>' % (f(h1["R"][0] - 4), f(h1["R"][1] - 5), YELLOW)
    return frame("relay", "#fff0ea", '<path d="M0 220 H240" stroke="#fff" stroke-width="3"/>' + motion(36, 140, 3, GRAY, -14, 10) + p1 + p2 + baton, "#e8a87c", 210)

@scene("scrap")
def _():
    sc = '<path d="M50 60 L180 50 L190 90 L170 120 L196 150 L60 170 L70 130 L40 100Z" fill="#fffbe6" stroke="#e5d9a8" stroke-width="2"/>' + text(116, 96, "Q1. ?", 14, INK, 800) + text(110, 132, "Q2. ?", 14, INK, 800)
    bits = '<path d="M190 190 l14 -6 l4 12z M30 200 l12 4 l-6 10z" fill="#fffbe6" stroke="#e5d9a8" stroke-width="2"/>'
    return frame("scrap", "#f2f2f5", sc + bits)

@scene("spiteful")
def _():
    cr = crow(140, 60, 1.2, flip=True)
    nut = '<circle cx="110" cy="120" r="9" fill="#a8734a"/><path d="M104 120 h12" stroke="#7a4f2f" stroke-width="2"/>'
    p = P(100, 214, 0.85, ORANGE, "dizzy")
    return frame("spiteful", "#eef4fb", cr + nut + arrow(110, 94, 110, 108, GRAY, 3) + p + text(196, 120, "heh", 14, INK, 900) + star(130, 140, 6), "#d8e2ee", 214)

@scene("analogy")
def _():
    pipe = '<path d="M20 70 H100" stroke="#9fd3ff" stroke-width="20"/><path d="M20 70 H100" stroke="%s" stroke-width="3" stroke-dasharray="8 8"/>' % BLUE + text(60, 110, "water", 14, BLUE, 900)
    wire = '<path d="M140 70 H220" stroke="%s" stroke-width="6"/>' % ORANGE + '<path d="M170 56 l-8 14 h10 l-8 14" stroke="%s" stroke-width="3" fill="none"/>' % YELLOW + text(180, 110, "electricity", 13, ORANGE, 900)
    p = P(120, 230, 0.6, PURPLE, "proud", arms=[("L", -140, 26), ("R", -40, 26)])
    return frame("analogy", "#f5f1ff", pipe + wire + text(120, 78, "≈", 26, INK, 900) + p)

@scene("bearable")
def _():
    s_ = sun(40, 40, 18)
    fan = '<g transform="translate(170 120)"><circle r="40" fill="#e8f4ff" stroke="%s" stroke-width="4"/>' % GRAY + "".join('<ellipse cx="0" cy="-20" rx="10" ry="20" fill="%s" transform="rotate(%s)"/>' % (TEAL, a) for a in (0, 120, 240)) + '<circle r="6" fill="%s"/><path d="M0 40 V80 M-20 80 h40" stroke="%s" stroke-width="6"/></g>' % (INK, GRAY)
    p = P(70, 214, 0.8, ORANGE, "calm")
    wind = '<path d="M120 110 q-10 -6 -20 0 M120 130 q-10 -6 -20 0" stroke="#9fd3ff" stroke-width="3" fill="none"/>'
    return frame("bearable", "#fff6e6", s_ + fan + p + wind + sweat(96, 100), "#f1e2c9", 210)

@scene("charm")
def _():
    win = '<rect x="40" y="40" width="160" height="110" rx="6" fill="#cfe3f5" stroke="%s" stroke-width="8"/><path d="M120 40 V150" stroke="%s" stroke-width="5"/>' % (BROWN, BROWN)
    sill = '<rect x="30" y="150" width="180" height="12" fill="#7a4f2f"/>'
    c = cat(150, 150, 0.8, "#f2a65a", "half") + zzz(170, 90)
    cup = '<path d="M60 136 h20 v14 h-20z" fill="#fff"/><path d="M64 130 q4 -6 0 -10" stroke="%s" stroke-width="2" fill="none"/>' % GRAY
    return frame("charm", "#f7efe2", win + sill + c + cup + heart(60, 190, 0.7, PINK) + star(196, 190, 7), "#e7d8c3", 200)

@scene("gradation")
def _():
    bands = "".join('<rect x="0" y="%s" width="240" height="30" fill="%s"/>' % (i * 30, c) for i, c in enumerate(("#5b3e9a", "#8b4fb3", "#c75a9e", "#ef7a6a", "#ff9b4a", "#ffc65a")))
    sea = '<rect x="0" y="180" width="240" height="60" fill="#2b4b7a"/><circle cx="120" cy="180" r="30" fill="#ffdf7a"/><rect x="0" y="180" width="240" height="60" fill="#2b4b7a" opacity=".9"/>'
    return frame("gradation", "#ffc65a", bands + sea)

@scene("hinge")
def _():
    frame_ = '<rect x="40" y="30" width="110" height="180" fill="none" stroke="%s" stroke-width="8"/>' % BROWN
    door = '<g transform="translate(160 210) rotate(20)"><rect x="-10" y="-170" width="90" height="170" fill="%s"/><circle cx="66" cy="-80" r="5" fill="%s"/></g>' % ("#c9a26b", YELLOW)
    hinges = '<rect x="40" y="60" width="10" height="16" fill="%s"/><rect x="40" y="160" width="10" height="16" fill="%s"/>' % (GRAY, GRAY)
    p = P(80, 214, 0.65, BLUE, "shock", arms=[("R", -20, 24)])
    return frame("hinge", "#f6f2ec", frame_ + hinges + p + door + text(196, 40, "CRASH", 13, RED, 900), "#e7dccb", 210)

@scene("lean")
def _():
    wall = '<rect x="140" y="30" width="100" height="180" fill="%s"/>' % GREEN + sign(150, 50, 80, 24, "WET PAINT", "#fff", RED, 10, False)
    p = '<g transform="translate(110 214) rotate(14)">' + P(0, 0, 0.85, "#fff", "calm") + '</g>'
    stripe = '<path d="M130 140 l10 -4 v30 l-10 4z" fill="%s"/>' % GREEN
    return frame("lean", "#f2f4f8", wall + p + stripe + text(60, 60, "uh-oh", 14, GRAY, 900), "#dfe3ea", 210)

@scene("sinister")
def _():
    bowl = '<path d="M130 120 h80 a40 40 0 0 1 -80 0z" fill="#cfe3f5"/><ellipse cx="170" cy="120" rx="40" ry="6" fill="#9fd3ff"/>' + fish(170, 140, 0.9, ORANGE)
    c = cat(70, 206, 1.3, "#3b3f55", "half")
    eyes = '<circle cx="86" cy="152" r="4" fill="%s"/><circle cx="102" cy="152" r="4" fill="%s"/>' % (YELLOW, YELLOW)
    return frame("sinister", "#e6e2f0", '<rect x="120" y="160" width="100" height="10" fill="%s"/>' % BROWN + bowl + c + text(200, 60, "!", 22, RED, 900) + sweat(196, 100), "#cfc8de", 206)

@scene("spark")
def _():
    s_ = "".join('<path d="M120 120 L%s %s" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (f(120 + 40 * math.cos(math.radians(a))), f(120 + 40 * math.sin(math.radians(a))), YELLOW) for a in range(0, 360, 30)) + star(120, 120, 18, "#fff3a0")
    wires = '<path d="M20 160 C60 160 80 130 106 126 M220 160 C180 160 160 130 134 126" stroke="%s" stroke-width="5" fill="none"/>' % INK
    return frame("spark", "#2c3157", wires + s_ + text(120, 210, "ZAP!", 18, YELLOW, 900))

@scene("supreme")
def _():
    p, h, (hx, hy, hr) = person(100, 214, 0.9, RED, "angry", arms=[("L", -50, 30), ("R", -130, 30)])
    jar = '<rect x="%s" y="%s" width="44" height="50" rx="8" fill="#b8d88a"/><rect x="%s" y="%s" width="50" height="14" rx="4" fill="%s"/>' % (f(hx - 22), f(hy - hr - 62), f(hx - 25), f(hy - hr - 70), YELLOW)
    rot = '<path d="M%s %s a30 12 0 0 1 60 0" stroke="%s" stroke-width="3" fill="none"/>' % (f(hx - 30), f(hy - hr - 76), ORANGE)
    return frame("supreme", "#fff0ea", p + jar + rot + sweat(140, 110) + sweat(60, 110) + text(196, 120, "POP!", 18, GREEN, 900), "#f3d6c9", 214)

@scene("aimlessly")
def _():
    path_ = '<path d="M30 200 C60 120 140 220 160 140 S80 60 140 50 S210 120 200 190" stroke="%s" stroke-width="3" stroke-dasharray="6 6" fill="none"/>' % GRAY
    p = P(200, 214, 0.55, ORANGE, "calm")
    cart = "".join('<path d="M%s 214 h14 l-3 -12 h-8z" fill="#ffe08a"/>' % x for x in range(130, 176, 15))
    return frame("aimlessly", "#f2f6ff", path_ + p + cart + text(60, 60, "?", 22, GRAY, 900) + text(120, 100, "?", 18, GRAY, 900) + text(146, 196, "×9", 12, ORANGE, 900), "#dbe4f5", 214)

@scene("breadth")
def _():
    door = '<rect x="70" y="40" width="100" height="170" fill="#e2d6c2" stroke="%s" stroke-width="8"/>' % BROWN
    sofa = '<rect x="66" y="140" width="108" height="50" rx="10" fill="%s"/>' % BLUE
    meas = '<path d="M66 116 H174" stroke="%s" stroke-width="3"/><path d="M66 108 v16 M174 108 v16" stroke="%s" stroke-width="3"/>' % (RED, RED) + text(120, 106, "+1 cm", 13, RED, 900)
    return frame("breadth", "#f6f2ec", door + sofa + meas + sweat(196, 130), "#e7dccb", 210)

@scene("chaotic")
def _():
    clocks = "".join('<g transform="translate(%s %s) rotate(%s)"><circle r="18" fill="%s"/>' % (x, y, r, c) + clock(0, 0, 13, (0, -0.6), (0.6, 0)) + '</g>' for x, y, r, c in ((40, 50, -20, RED), (120, 36, 10, BLUE), (200, 56, 25, GREEN)))
    ppl = P(60, 214, 0.65, ORANGE, "shock", legs=True) + P(120, 214, 0.65, BLUE, "angry", legs=True) + P(180, 214, 0.65, PINK, "worried", legs=True)
    door = '<rect x="200" y="110" width="40" height="100" fill="%s"/>' % BROWN + text(220, 104, "WC", 11, INK, 900)
    return frame("chaotic", "#fff6ea", door + clocks + ppl + text(40, 100, "!!", 18, RED, 900) + text(200, 100, "!!", 18, RED, 900), "#f1e4c6", 214)

@scene("dimension")
def _():
    door = '<rect x="150" y="60" width="80" height="150" fill="#e2d6c2" stroke="%s" stroke-width="6"/>' % BROWN
    fridge = '<rect x="40" y="20" width="100" height="190" rx="8" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="3"/><path d="M40 90 h100" stroke="#c7cbe0" stroke-width="3"/>'
    meas = '<path d="M30 20 V210" stroke="%s" stroke-width="3"/><path d="M24 20 h12 M24 210 h12 M150 60 h-6" stroke="%s" stroke-width="3"/>' % (RED, RED) + text(190, 40, "too big!", 13, RED, 900)
    return frame("dimension", "#f2f4f8", door + fridge + meas + cross(90, 150, 0.7), "#dfe3ea", 210)

@scene("dutiful")
def _():
    d = dog(110, 206, 1.4, BROWN)
    paper = '<g transform="translate(160 160) rotate(-20)"><rect x="-18" y="-8" width="36" height="16" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-12 -2 h24 M-12 3 h18" stroke="#c7cbe0" stroke-width="2"/></g>'
    return frame("dutiful", "#f6f2ec", house(50, 200, 0.6) + d + paper + sun(200, 40, 14) + check(196, 100, 0.6), "#e7dccb", 206)

@scene("rejoice")
def _():
    kids = "".join(P(x, 214, 0.65, c, "happy", arms=[("L", -120, 30), ("R", -60, 30)]) for x, c in ((40, BLUE), (120, ORANGE), (200, GREEN)))
    conf = "".join('<rect x="%s" y="%s" width="8" height="4" fill="%s" transform="rotate(%s %s %s)"/>' % (x, y, c, r, x, y) for x, y, c, r in ((30, 30, PINK, 20), (80, 50, YELLOW, -30), (150, 30, BLUE, 40), (200, 50, PURPLE, 10), (110, 80, GREEN, -10)))
    return frame("rejoice", "#fff8ee", conf + kids + text(120, 40, "YAY!", 20, ORANGE, 900), "#f1e2c9", 214)

@scene("restless")
def _():
    clk = clock(180, 50, 24, (0.2, -0.6), (-0.3, -0.6)) + text(180, 96, "11:50", 13, GRAY, 900)
    ch = chair(90, 206, 0.8, BROWN)
    p = P(96, 176, 0.65, ORANGE, "worried", legs=True)
    fid = motion(56, 150, 3, GRAY, -12, 8) + motion(140, 150, 3, GRAY, 12, 8)
    return frame("restless", "#fff8ee", clk + ch + p + fid + '<path d="M90 206 q6 -6 12 0 q6 6 12 0" stroke="%s" stroke-width="3" fill="none"/>' % GRAY, "#f1e2c9", 206)

@scene("shred")
def _():
    sh = '<rect x="50" y="90" width="140" height="50" rx="6" fill="#3b3f55"/><rect x="60" y="86" width="120" height="8" fill="%s"/><rect x="60" y="140" width="120" height="70" fill="#cfd6e3"/>' % INK
    paper = '<rect x="80" y="30" width="80" height="60" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 64, "ANSWERS", 11, RED, 900)
    strips = "".join('<rect x="%s" y="140" width="5" height="%s" fill="#fff"/>' % (x, 20 + (x * 7) % 30) for x in range(74, 170, 9))
    return frame("shred", "#f2f2f5", paper + sh + strips + text(210, 60, "!?", 18, RED, 900), "#e0e0e8", 210)

@scene("stack")
def _():
    st = pancake_stack(110, 196, 9)
    syrup = '<rect x="180" y="140" width="26" height="56" rx="6" fill="#a0522d"/><rect x="186" y="130" width="14" height="12" fill="%s"/>' % RED
    syr = '<path d="M90 98 q4 30 0 40 M126 98 q4 20 0 30" stroke="#a0522d" stroke-width="5" fill="none"/>'
    return frame("stack", "#fff8ee", plate(110, 204, 1.2) + st + syr + syrup + '<path d="M150 90 h50" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % GRAY, "#f1e2c9", 210)

@scene("wrinkle")
def _():
    shirt = '<path d="M50 60 l40 -24 h60 l40 24 l-20 36 l-16 -10 v124 h-88 v-124 l-16 10z" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="2"/>'
    lines = '<path d="M80 100 l20 10 l-10 14 l24 6 M130 90 l14 18 l-18 10 l20 14 M90 160 l20 -8 l10 16 l20 -10 M130 180 l20 6" stroke="#9fb3c8" stroke-width="3" fill="none"/>'
    mt = '<path d="M170 210 l20 -30 l10 14 l10 -20 l20 36z" fill="#cfd6e3"/>'
    return frame("wrinkle", "#f4f6fb", shirt + lines + mt + text(200, 160, "≈", 18, GRAY, 900))

@scene("blast")
def _():
    boom = '<path d="M120 40 l14 36 l38 -16 l-20 34 l40 14 l-40 12 l18 36 l-36 -18 l-14 38 l-14 -38 l-36 18 l18 -36 l-40 -12 l40 -14 l-20 -34 l38 16z" fill="%s"/>' % ORANGE + star(120, 112, 26, YELLOW)
    p, h, (hx, hy, hr) = person(200, 230, 0.55, BLUE, "shock", hairstyle="bald")
    hair = "".join('<path d="M%s %s l%s %s" stroke="%s" stroke-width="3"/>' % (f(hx + dx), f(hy - hr + 2), f(dx * 0.6), -10, HAIR) for dx in (-8, 0, 8))
    return frame("blast", "#fff0e6", boom + p + hair + text(120, 120, "BOOM", 16, RED, 900))

@scene("brace")
def _():
    kids = "".join(P(x, 214, 0.6, c, "scared", arms=[("L", -110, 22), ("R", -70, 22)]) for x, c in ((40, BLUE), (110, ORANGE), (180, GREEN)))
    paper = '<rect x="80" y="20" width="80" height="50" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 52, "RESULT", 12, RED, 900)
    return frame("brace", "#f2f4f8", paper + kids + sweat(64, 130) + sweat(204, 130), "#dfe3ea", 214)

@scene("choke")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, ORANGE, "shock", arms=[("R", -110, 30)])
    ball = '<path d="M150 150 l24 -36 l24 36z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="160" y="136" width="28" height="14" fill="%s"/>' % INK
    paper = '<rect x="150" y="40" width="70" height="60" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(185, 80, "12", 26, RED, 900)
    return frame("choke", "#fff8ee", p + ball + paper + text(60, 60, "!!", 20, RED, 900) + sweat(112, 100), "#f1e2c9", 214)

@scene("despise")
def _():
    c = cat(80, 206, 1.4, "#f2a65a", "half")
    g = guitar(186, 150, 1, 20)
    notes = text(200, 70, "♪", 22, INK, 900)
    return frame("despise", "#f6f2ec", c + g + notes + '<path d="M120 120 l14 -4 l-6 10 l14 -4" stroke="%s" stroke-width="3" fill="none"/>' % RED + cross(150, 60, 0.6), "#e7dccb", 206)

@scene("exterminate")
def _():
    spray = '<g transform="translate(70 120) rotate(-20)"><rect x="-16" y="-30" width="32" height="70" rx="6" fill="%s"/><rect x="-6" y="-42" width="12" height="12" fill="%s"/></g>' % (GREEN, INK)
    mist = '<path d="M96 90 L200 60 L200 140 Z" fill="#dff3e6" opacity=".8"/>'
    ants = "".join(ant(x, y, 1.1, r) for x, y, r in ((150, 190, 0), (170, 196, 20), (190, 186, -10), (210, 200, 40)))
    xs = "".join('<path d="M%s %s l6 6 m0 -6 l-6 6" stroke="%s" stroke-width="2"/>' % (x - 3, y - 14, RED) for x, y in ((150, 190), (170, 196), (190, 186)))
    return frame("exterminate", "#f2f8ef", mist + spray + ants + xs, "#d8ecd0", 206)

@scene("glossy")
def _():
    menu = '<rect x="20" y="30" width="110" height="140" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + burger(75, 100, 1.6) + star(110, 60, 8) + star(40, 140, 6)
    real = plate(180, 170, 0.8) + '<g transform="translate(180 160) scale(0.9,0.6)">' + burger(0, 0, 1) + '</g>'
    return frame("glossy", "#fff8ee", menu + real + text(155, 120, "≠", 26, RED, 900) + text(190, 70, "…", 22, GRAY, 900), "#f1e2c9", 200)

@scene("splinter")
def _():
    hand = '<path d="M40 200 L100 140" stroke="%s" stroke-width="22" stroke-linecap="round"/><circle cx="110" cy="128" r="22" fill="%s"/><path d="M120 110 l24 -30" stroke="%s" stroke-width="12" stroke-linecap="round"/>' % (ORANGE, SKIN, SKIN)
    sp = '<path d="M140 86 l14 -18" stroke="#a8734a" stroke-width="3"/>'
    tw = '<path d="M200 30 L160 70 M210 40 L166 74" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % GRAY
    return frame("splinter", "#f6f2ec", '<rect x="0" y="200" width="240" height="40" fill="#c9a26b"/>' + hand + sp + tw + text(60, 60, "ouch", 16, RED, 900))


def bus_(x, y, s=1, c=YELLOW):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-50" y="-50" width="100" height="56" rx="8" fill="%s"/>' % (x, y, s, c) + "".join('<rect x="%s" y="-40" width="16" height="16" rx="2" fill="#e8f4ff"/>' % xx for xx in (-40, -18, 4, 26)) + '<circle cx="-28" cy="8" r="9" fill="%s"/><circle cx="28" cy="8" r="9" fill="%s"/></g>' % (INK, INK)
def cactus(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-10" y="-60" width="20" height="60" rx="10" fill="%s"/><path d="M-10 -30 h-12 v-16" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M10 -40 h12 v-14" stroke="%s" stroke-width="10" fill="none" stroke-linecap="round"/></g>' % (x, base, s, GREEN, GREEN, GREEN)
def pot_curry(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-40 -20 h80 v30 a10 10 0 0 1 -10 10 h-60 a10 10 0 0 1 -10 -10z" fill="#64748b"/><rect x="-44" y="-26" width="88" height="8" rx="4" fill="#475569"/><path d="M-30 -30 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0 q4 -6 8 0" stroke="#c9862c" stroke-width="4" fill="none"/></g>' % (x, y, s)


@scene("depot")
def _():
    garage = '<rect x="0" y="40" width="240" height="170" fill="#cfd6e3"/><path d="M0 40 H240" stroke="#94a3b8" stroke-width="8"/>'
    b = bus_(130, 170, 1.4, BLUE)
    p = '<circle cx="110" cy="122" r="10" fill="%s"/>' % SKIN + face(110, 122, 0.45, "sleep")
    return frame("depot", "#2c3157", garage + b + p + zzz(130, 100) + text(40, 30, "DEPOT", 14, "#fff", 900), "#8892a6", 210)

@scene("entitle")
def _():
    cp = '<rect x="30" y="70" width="180" height="90" rx="8" fill="#fff6c2" stroke="%s" stroke-width="3" stroke-dasharray="8 5"/>' % ORANGE + text(110, 108, "1 FREE", 24, ORANGE, 900) + text(110, 136, "REFILL", 16, INK, 900)
    cup = '<path d="M176 92 h22 l-3 40 h-16z" fill="%s"/><path d="M188 92 v-14" stroke="%s" stroke-width="3"/>' % (RED, INK)
    return frame("entitle", "#fff8ee", cp + cup + check(60, 50, 0.8) + text(150, 200, "×7 ✗", 16, RED, 900))

@scene("hardy")
def _():
    snow = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % ((i * 97 + 13) % 233, (i * i * 7 + i * 31) % 181) for i in range(30))
    cac = pot(120, 200, 1) + cactus(120, 166, 1)
    wilted = pot(40, 200, 0.7) + flower_(40, 176, 0.7, GRAY, 30) + pot(200, 200, 0.7) + flower_(200, 176, 0.7, GRAY, -30)
    return frame("hardy", "#c9d6e3", snow + wilted + cac + star(150, 90, 8), "#e8eef5", 200)

@scene("ornament")
def _():
    t = '<path d="M80 200 L120 40 L160 200Z" fill="%s"/>' % GREEN + star(120, 40, 12)
    balls = "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, c) for x, y, c in ((110, 110, RED), (130, 150, BLUE)))
    falling = "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, c) for x, y, c in ((180, 120, YELLOW), (200, 170, PINK), (60, 200, PURPLE), (40, 150, RED)))
    c = cat(170, 80, 0.7, "#f2a65a")
    return frame("ornament", "#f2f6ff", t + balls + falling + c + motion(200, 130, 2, GRAY, 10, 8) + text(50, 60, "!!", 18, RED, 900), "#dbe4f5", 206)

@scene("plural")
def _():
    g1 = goose(50, 130, 0.6)
    gs = goose(140, 130, 0.5) + goose(190, 130, 0.5)
    words = text(56, 170, "goose", 18, INK, 900) + text(166, 170, "geese", 18, GREEN, 900) + text(166, 200, "gooses ✗", 13, RED, 900)
    return frame("plural", "#f2f8ef", g1 + gs + arrow(84, 100, 112, 100, GRAY, 4) + words)

@scene("retrace")
def _():
    steps = "".join('<ellipse cx="%s" cy="%s" rx="6" ry="10" fill="#c9b89a" transform="rotate(80 %s %s)"/>' % (x, y, x, y) for x, y in ((40, 200), (70, 190), (100, 200), (130, 186), (160, 196)))
    p = P(200, 214, 0.65, PURPLE, "think")
    back = arrow(170, 150, 50, 150, ORANGE, 5)
    return frame("retrace", "#f6f2ec", steps + back + p + text(110, 70, "where?", 16, PURPLE, 900), "#e7dccb", 214)

@scene("smash")
def _():
    pig = '<g transform="translate(110 150)"><path d="M-50 0 C-50 -50 40 -50 40 0 C40 20 -50 20 -50 0Z" fill="#ffb3c6"/><path d="M-10 -40 l-10 -20 l26 14" fill="#ffb3c6"/><circle cx="44" cy="-6" r="10" fill="#ff8fb1"/><path d="M-30 -30 l20 30 l-10 20 M10 -36 l-6 26 l14 10" stroke="#fff" stroke-width="3" fill="none"/></g>'
    shards = '<path d="M30 200 l14 -10 l6 12z M190 196 l10 -14 l8 14z" fill="#ffb3c6"/>'
    note = '<g transform="translate(170 90) rotate(10)"><rect x="-26" y="-18" width="52" height="36" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(0, 6, "IOU", 14, INK, 900) + '</g>'
    hammer = '<g transform="translate(60 60) rotate(-40)"><rect x="-3" y="0" width="6" height="40" fill="%s"/><rect x="-14" y="-10" width="28" height="12" rx="3" fill="%s"/></g>' % (BROWN, GRAY)
    return frame("smash", "#fff4f8", pig + shards + note + hammer + text(200, 40, "SMASH", 13, RED, 900), "#f6dbe5", 206)

@scene("uptight")
def _():
    board = '<rect x="20" y="30" width="200" height="100" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="40" y="130" width="160" height="8" fill="#94a3b8"/>' + "".join('<rect x="%s" y="120" width="20" height="8" rx="3" fill="%s"/>' % (x, c) for x, c in ((60, RED), (90, BLUE), (120, GREEN)))
    p = P(60, 214, 0.75, PURPLE, "angry", arms=[("R", -30, 30)])
    hand = P(190, 214, 0.6, ORANGE, "surprised", arms=[("L", -130, 30)])
    return frame("uptight", "#f2f2f5", board + p + hand + text(124, 170, "DON'T!", 14, RED, 900), "#e0e0e8", 214)

@scene("complement")
def _():
    fr = '<g transform="translate(80 150)"><path d="M-26 0 h52 l-8 50 h-36z" fill="%s"/>' % RED + "".join('<rect x="%s" y="-26" width="6" height="34" fill="%s" transform="rotate(%s %s 0)"/>' % (x, YELLOW, r, x) for x, r in ((-18, -8), (-8, 4), (2, -4), (12, 8))) + '</g>'
    shake = '<g transform="translate(170 150)"><path d="M-22 -40 h44 l-6 90 h-32z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-20 -30 h40 l-4 70 h-32z" fill="#ffc2d1"/><path d="M8 -40 l10 -24" stroke="%s" stroke-width="4"/></g>' % RED
    return frame("complement", "#fff8ee", fr + shake + text(124, 120, "+", 30, GREEN, 900) + heart(124, 60, 1), "#f1e2c9", 206)

@scene("contempt")
def _():
    c = cat(80, 206, 1.4, "#f2a65a", "half")
    bowl = '<path d="M150 196 h56 a28 14 0 0 1 -56 0z" fill="#cfd6e3"/>' + "".join('<circle cx="%s" cy="194" r="5" fill="#a8906a"/>' % x for x in (164, 178, 192))
    can = '<rect x="190" y="120" width="34" height="40" rx="4" fill="#cfd6e3"/>' + text(207, 146, "¥50", 11, GRAY, 900)
    return frame("contempt", "#f6f2ec", c + bowl + can + text(70, 60, "hmph.", 16, INK, 900), "#e7dccb", 206)

@scene("dislocate")
def _():
    shelf = '<rect x="120" y="30" width="110" height="10" fill="%s"/>' % BROWN + '<rect x="190" y="0" width="30" height="30" rx="3" fill="%s"/>' % RED
    p, h, (hx, hy, hr) = person(110, 214, 0.9, BLUE, "worried", arms=[("R", -60, 70)])
    bolt = '<path d="M140 120 l-8 10 h10 l-8 12" stroke="%s" stroke-width="4" fill="none"/>' % RED
    return frame("dislocate", "#f2f4f8", shelf + p + bolt + text(60, 70, "OW!", 18, RED, 900), "#dfe3ea", 214)

@scene("gargle")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.95, ORANGE, "calm", arms=[("R", -60, 30)])
    tilt = '<ellipse cx="%s" cy="%s" rx="6" ry="4" fill="%s"/>' % (f(hx), f(hy + 12), INK)
    bub = "".join('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="#7cc4ff" stroke-width="2.5"/>' % (x, y, r) for x, y, r in ((hx - 6, hy - 30, 5), (hx + 6, hy - 40, 4), (hx, hy - 52, 6), (hx + 12, hy - 62, 3)))
    cup = '<path d="M%s %s h22 l-3 26 h-16z" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 26))
    return frame("gargle", "#eef5fb", p + tilt + bub + cup + text(190, 120, "gara-gara", 13, BLUE, 900), "#d8e6f0", 214)

@scene("pledge")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, GREEN, "proud", arms=[("R", -80, 40)])
    mw = '<rect x="140" y="110" width="90" height="64" rx="8" fill="#cfd6e3"/><rect x="150" y="120" width="60" height="44" rx="4" fill="#2c3157"/><ellipse cx="180" cy="148" rx="10" ry="13" fill="#fff"/>' + cross(180, 90, 0.8)
    return frame("pledge", "#eef8f1", p + mw + text(150, 50, "NEVER AGAIN!", 14, GREEN, 900), "#d4ecdd", 214)

@scene("striking")
def _():
    base_ = '<rect x="140" y="170" width="70" height="40" fill="#b7aea0"/>'
    statue = person(175, 170, 0.7, "#a39a8c", "proud", skin="#c9c2b6", hair="#8a8275")[0]
    p = P(70, 214, 0.75, ORANGE, "proud")
    return frame("striking", "#f2f4f8", base_ + statue + p + text(120, 60, "=", 30, RED, 900) + text(120, 90, "!?", 18, GRAY, 900), "#dfe3ea", 210)

@scene("taint")
def _():
    cone_ = cone(120, 110, 2.2, "#fff8e1")
    drop = '<path d="M120 30 q-8 12 0 16 q8 -4 0 -16z" fill="#3b2a1f"/><ellipse cx="118" cy="96" rx="12" ry="6" fill="#6b4a2f"/>'
    soy = '<g transform="translate(180 40) rotate(40)"><rect x="-10" y="-24" width="20" height="40" rx="5" fill="#3b2a1f"/><rect x="-5" y="-32" width="10" height="10" fill="%s"/></g>' % RED
    return frame("taint", "#fff8ee", cone_ + drop + soy + text(60, 60, "NO!", 18, RED, 900), "#f1e2c9", 210)

@scene("wield")
def _():
    throne = '<rect x="70" y="60" width="100" height="140" rx="10" fill="%s"/><rect x="60" y="130" width="120" height="30" rx="6" fill="#a50e3e"/>' % RED
    c = cat(110, 136, 1, "#f2a65a", "half") + crown(128, 80, 0.7)
    scep = '<path d="M150 130 L176 80" stroke="%s" stroke-width="5"/><circle cx="178" cy="76" r="8" fill="%s"/>' % (YELLOW, YELLOW)
    p = P(30, 214, 0.5, BLUE, "worried")
    return frame("wield", "#f5f1ff", throne + c + scep + p, "#e2dcf5", 200)

@scene("aggravate")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.9, ORANGE, "angry", arms=[("R", 150, 20), ("L", 30, 20)])
    bites = "".join('<circle cx="%s" cy="%s" r="%s" fill="#ff8a8a"/>' % (x, y, r) for x, y, r in ((96, 170, 6), (124, 186, 8), (110, 156, 5)))
    m = mosquito(190, 80, 1.6)
    return frame("aggravate", "#fff0ee", p + bites + m + text(170, 140, "itch!", 14, RED, 900) + motion(80, 172, 3, RED, -10, 6), "#f6d5d1", 214)

@scene("blueprint")
def _():
    bp = '<rect x="20" y="20" width="200" height="200" rx="6" fill="#2b5ea8"/>' + "".join('<path d="M20 %s H220 M%s 20 V220" stroke="#5a8ad0" stroke-width="1"/>' % (v, v) for v in range(40, 220, 20))
    layers = "".join('<rect x="60" y="%s" width="100" height="12" rx="5" fill="none" stroke="#fff" stroke-width="2.5"/>' % y for y in range(70, 170, 14))
    dims = '<path d="M180 70 V168 M174 70 h12 M174 168 h12" stroke="#fff" stroke-width="2"/>' + text(196, 124, "7", 16, "#fff", 900)
    return frame("blueprint", "#2b5ea8", bp + layers + dims + text(110, 200, "SANDWICH", 13, "#fff", 900))

@scene("circuit")
def _():
    wire = '<path d="M50 160 V80 H190 V160 H150 M90 160 H50" stroke="%s" stroke-width="5" fill="none"/>' % INK
    bat = '<rect x="90" y="148" width="60" height="24" rx="4" fill="%s"/><rect x="150" y="154" width="6" height="12" fill="%s"/>' % (ORANGE, GRAY) + text(108, 166, "+", 14, INK, 900)
    bl = bulb(120, 66, 1)
    return frame("circuit", "#f4f6fb", wire + bat + bl + text(200, 220, "…blackout?", 11, GRAY, 900))

@scene("dismayed")
def _():
    s_ = sign(40, 40, 160, 60, "", "#fff", INK, 14, False) + text(120, 66, "ALL-DAY BREAKFAST", 13, ORANGE, 900) + text(120, 88, "until 11:00", 12, RED, 900)
    clk = clock(196, 140, 18, (0.1, -0.6), (0.6, 0.1))
    p = P(80, 214, 0.85, BLUE, "shock")
    return frame("dismayed", "#fff8ee", s_ + clk + p + text(196, 180, "11:15", 12, GRAY, 900), "#f1e2c9", 214)

@scene("drift")
def _():
    win = '<rect x="120" y="30" width="100" height="90" rx="4" fill="#cfe3f5" stroke="%s" stroke-width="6"/>' % BROWN + cloud(170, 70, 0.7) + bird(150, 50, 0.4)
    desk = '<rect x="20" y="170" width="120" height="10" fill="%s"/>' % BROWN
    p = P(80, 176, 0.75, ORANGE, "calm")
    dots = '<path d="M100 100 C120 90 130 80 150 70" stroke="%s" stroke-width="2.5" stroke-dasharray="4 5" fill="none"/>' % GRAY
    return frame("drift", "#f2f6ff", win + dots + desk + p, "#dbe4f5", 180)

@scene("horrify")
def _():
    fac = '<rect x="110" y="80" width="120" height="120" fill="#ffe8b0"/><rect x="190" y="40" width="20" height="40" fill="%s"/>' % GRAY + '<path d="M174 80 h-60 l20 -30z" fill="#ffd27a"/>'
    pud = '<path d="M140 140 h30 l-5 -24 h-20z" fill="#ffe08a"/><path d="M145 116 h20 v5 h-20z" fill="#a8734a"/>'
    closed = sign(120, 160, 100, 26, "CLOSED", RED, "#fff", 13, False)
    p = P(56, 214, 0.85, PURPLE, "scared", arms=[("L", -130, 26), ("R", -50, 26)])
    return frame("horrify", "#f2f2f5", fac + pud + closed + p + text(56, 70, "NO…", 16, RED, 900), "#e0e0e8", 210)

@scene("ignition")
def _():
    dash = '<rect x="0" y="120" width="240" height="120" fill="#3b3f55"/><circle cx="70" cy="170" r="40" fill="none" stroke="#64748b" stroke-width="10"/>'
    key = '<g transform="translate(150 170) rotate(30)"><rect x="-4" y="-20" width="8" height="24" fill="%s"/><circle cx="0" cy="-26" r="10" fill="%s"/></g>' % (GRAY, GRAY)
    radio = '<rect x="170" y="130" width="60" height="30" rx="4" fill="#2c3157"/>' + text(200, 150, "MAX", 11, RED, 900)
    notes = text(190, 100, "♫", 30, ORANGE, 900) + text(220, 80, "♪", 22, ORANGE, 900) + text(160, 70, "♪", 26, ORANGE, 900)
    return frame("ignition", "#eef0f5", dash + key + radio + notes + text(60, 60, "!!", 22, RED, 900))

@scene("ratio")
def _():
    lb = '<rect x="30" y="70" width="180" height="110" rx="12" fill="%s"/><rect x="40" y="80" width="160" height="90" rx="8" fill="#fff6ea"/>' % BLUE
    meat = '<rect x="46" y="86" width="130" height="78" rx="6" fill="#a0522d"/>' + "".join('<path d="M56 %s h110" stroke="#7a3a1f" stroke-width="3"/>' % y for y in (104, 124, 144))
    veg = '<rect x="180" y="86" width="14" height="78" rx="4" fill="%s"/>' % GREEN
    return frame("ratio", "#fff8ee", lb + meat + veg + text(120, 50, "10 : 1", 24, INK, 900), "#f1e2c9", 196)

@scene("trim")
def _():
    hedge = '<path d="M40 200 V120 C40 90 80 80 100 100 C110 60 150 60 160 100 C180 80 210 100 200 130 V200Z" fill="#43a35a"/>'
    shears = '<g transform="translate(190 80) rotate(-30)"><path d="M0 0 L-30 -6 M0 0 L-30 6" stroke="%s" stroke-width="5"/><circle cx="8" cy="-6" r="6" fill="none" stroke="%s" stroke-width="3"/><circle cx="8" cy="6" r="6" fill="none" stroke="%s" stroke-width="3"/></g>' % (GRAY, RED, RED)
    leaves = "".join('<ellipse cx="%s" cy="%s" rx="5" ry="3" fill="#43a35a"/>' % (x, y) for x, y in ((180, 150), (200, 180), (170, 200)))
    return frame("trim", "#eef7ea", hedge + shears + leaves + text(80, 50, "snip", 14, GRAY, 900), "#cfe3c4", 200)

@scene("vault")
def _():
    door = '<circle cx="120" cy="120" r="90" fill="#94a3b8"/><circle cx="120" cy="120" r="72" fill="#cfd6e3"/><circle cx="120" cy="120" r="20" fill="%s"/>' % GRAY + "".join('<path d="M120 120 L%s %s" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (f(120 + 40 * math.cos(math.radians(a))), f(120 + 40 * math.sin(math.radians(a))), INK) for a in (0, 120, 240))
    bolts = "".join('<circle cx="%s" cy="%s" r="5" fill="#64748b"/>' % (f(120 + 82 * math.cos(math.radians(a))), f(120 + 82 * math.sin(math.radians(a)))) for a in range(0, 360, 45))
    gold = '<path d="M180 210 h40 l-6 -14 h-28z" fill="%s"/>' % YELLOW
    return frame("vault", "#3b3f55", door + bolts + gold)

@scene("chunk")
def _():
    ch = '<path d="M30 160 L120 80 L210 120 L210 190 L30 190Z" fill="%s"/><path d="M30 160 L210 160" stroke="#e0a100" stroke-width="2"/>' % YELLOW + "".join('<circle cx="%s" cy="%s" r="%s" fill="#e0a100"/>' % (x, y, r) for x, y, r in ((70, 176, 7), (130, 172, 9), (180, 180, 6), (160, 130, 6)))
    dict_ = book(200, 70, 1, BLUE, 10)
    return frame("chunk", "#fff8ee", ch + dict_ + text(150, 50, "=", 24, GRAY, 900), "#f1e2c9", 200)

@scene("cunning")
def _():
    pl = plate(180, 170, 0.8) + fish(180, 162, 1.2, "#e86a7a")
    c = cat(70, 206, 1.3, "#f2a65a", "closed")
    peek = '<circle cx="104" cy="152" r="3" fill="%s"/>' % INK
    return frame("cunning", "#f6f2ec", '<rect x="130" y="176" width="100" height="10" fill="%s"/>' % BROWN + pl + c + peek + zzz(60, 120, GRAY) + text(180, 90, "…", 22, GRAY, 900), "#e7dccb", 206)

@scene("deteriorate")
def _():
    paper = '<rect x="20" y="30" width="200" height="180" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    l1 = text(120, 70, "Good morning", 20, BLUE, 800)
    l2 = '<path d="M50 110 c10 -10 20 10 30 0 s16 -14 26 2 s20 8 30 -6 s16 6 30 -4" stroke="%s" stroke-width="3" fill="none"/>' % BLUE
    l3 = '<path d="M50 160 c6 -20 14 26 22 -10 s10 30 20 -16 s14 20 22 -12 s12 30 22 -20 s10 20 20 -6" stroke="%s" stroke-width="3" fill="none"/>' % BLUE
    return frame("deteriorate", "#f2f6ff", paper + l1 + l2 + l3 + arrow(200, 70, 200, 170, RED, 4))

@scene("dismantle")
def _():
    gears = gear(60, 80, 14, YELLOW) + gear(110, 60, 10, GRAY) + gear(170, 90, 16, ORANGE) + gear(80, 160, 9, GRAY) + gear(190, 170, 12, YELLOW)
    face_ = '<circle cx="130" cy="150" r="30" fill="#fff" stroke="%s" stroke-width="4"/>' % INK
    screws = "".join('<rect x="%s" y="%s" width="4" height="12" rx="1" fill="#64748b" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((40, 200, 30), (60, 210, -20), (210, 120, 60), (150, 210, 10)))
    return frame("dismantle", "#f2f4f8", gears + face_ + screws + '<g transform="translate(40 120) rotate(30)"><rect x="-3" y="-30" width="6" height="40" fill="%s"/><path d="M-3 10 h6 l-1 14 h-4z" fill="%s"/></g>' % (RED, GRAY), "#dfe3ea", 206)

@scene("pathetic")
def _():
    boxx = '<rect x="40" y="130" width="160" height="70" fill="#d6a56f"/>' + text(120, 176, "PIZZA", 16, RED, 900)
    napkin = '<path d="M100 120 l40 -6 l10 30 l-40 6z" fill="#fff" stroke="#e2e8f0" stroke-width="2"/>'
    p = P(206, 214, 0.55, ORANGE, "smirk")
    return frame("pathetic", "#f6f2ec", boxx + napkin + p + text(80, 80, "…hidden?", 14, GRAY, 900), "#e7dccb", 206)

@scene("perimeter")
def _():
    lot = '<rect x="30" y="30" width="180" height="180" rx="6" fill="#a3acbd"/>' + "".join(car(x, y, 0.5, c) for x, y, c in ((80, 90, RED), (150, 90, BLUE), (80, 160, GREEN), (150, 160, YELLOW)))
    loop = '<rect x="18" y="18" width="204" height="204" rx="12" fill="none" stroke="%s" stroke-width="4" stroke-dasharray="10 8"/>' % ORANGE
    p = '<circle cx="222" cy="120" r="10" fill="%s"/>' % SKIN + face(222, 120, 0.45, "worried")
    return frame("perimeter", "#eef0f5", lot + loop + p + text(120, 130, "×3", 22, "#fff", 900))

@scene("scrape")
def _():
    toast = '<rect x="50" y="60" width="120" height="120" rx="24" fill="#3b2a1f"/><rect x="60" y="120" width="100" height="50" rx="10" fill="#e8b85a"/>'
    knife = '<g transform="translate(160 110) rotate(-20)"><rect x="0" y="-5" width="40" height="10" rx="4" fill="%s"/><path d="M0 -6 h-50 l6 12 h44z" fill="#cfd6e3"/></g>' % INK
    flakes = "".join('<path d="M%s %s l6 -2 l-2 6z" fill="#3b2a1f"/>' % (x, y) for x, y in ((190, 150), (200, 170), (180, 190), (210, 140)))
    return frame("scrape", "#fff8ee", toast + knife + flakes + text(120, 40, "scrape scrape", 13, GRAY, 900), "#f1e2c9", 200)

@scene("dreary")
def _():
    rain = "".join('<path d="M%s %s l-4 10" stroke="#9aa6b8" stroke-width="2.5" stroke-linecap="round"/>' % (x, y) for x in range(10, 240, 24) for y in (60, 110, 160))
    cal = calendar(60, 60, 1.1, False) + text(60, 74, "MON", 11, INK, 900)
    curry = '<path d="M150 180 h60 a30 20 0 0 1 -60 0z" fill="#fff"/><path d="M156 182 h48 a24 12 0 0 1 -48 0z" fill="#c9862c"/>' + star(180, 150, 9)
    return frame("dreary", "#aeb6c4", cloud(150, 30, 1.2, "#7b8799") + rain + cal + curry, "#8f98a8", 204)

@scene("eject")
def _():
    ref, h, _ = person(70, 214, 0.8, "#222", "angry", arms=[("R", -60, 34)])
    card = '<rect x="%s" y="%s" width="16" height="22" rx="2" fill="%s"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 26), RED)
    p = P(180, 214, 0.75, BLUE, "sad", legs=True)
    return frame("eject", "#eaf4e4", ref + card + p + arrow(200, 120, 236, 120, GRAY, 5) + text(120, 50, "OUT!", 18, RED, 900), "#a9d18e", 214)

@scene("fluent")
def _():
    p = P(60, 214, 0.85, ORANGE, "happy")
    b = bubble(100, 30, 130, 100, "", "L")
    words = text(165, 60, "¡Hola!", 18, RED, 900) + text(165, 84, "¿Qué tal?", 14, INK, 800) + text(165, 106, "Muy bien…", 14, INK, 800)
    return frame("fluent", "#fff8ee", b + words + p + '<path d="M120 150 q20 -10 40 0 t40 0" stroke="%s" stroke-width="3" fill="none"/>' % GRAY, "#f1e2c9", 214)

@scene("infinite")
def _():
    inf = '<path d="M120 120 C90 70 30 70 30 120 C30 170 90 170 120 120 C150 70 210 70 210 120 C210 170 150 170 120 120Z" stroke="%s" stroke-width="14" fill="none"/>' % PURPLE
    return frame("infinite", "#f5f1ff", inf + star(40, 40, 8) + star(200, 200, 8) + star(200, 40, 6))

@scene("maze")
def _():
    corn = "".join('<rect x="%s" y="%s" width="%s" height="%s" fill="#d9a520"/>' % r for r in ((20, 20, 200, 14), (20, 20, 14, 200), (206, 20, 14, 200), (20, 206, 120, 14), (60, 60, 14, 110), (60, 60, 110, 14), (110, 100, 14, 110), (156, 60, 14, 110)))
    p = '<circle cx="90" cy="140" r="12" fill="%s"/>' % SKIN + face(90, 140, 0.5, "worried")
    kids = "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, SKIN) + face(x, y, 0.35, "happy") for x, y in ((186, 130), (186, 150), (186, 170)))
    return frame("maze", "#f6efd8", corn + p + kids + text(90, 112, "?", 16, PURPLE, 900) + arrow(176, 150, 130, 150, GREEN, 3))

@scene("monotonous")
def _():
    cal = '<rect x="20" y="30" width="200" height="180" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="20" y="30" width="200" height="26" rx="8" fill="%s"/>' % RED
    curries = "".join('<path d="M%s %s h30 a15 10 0 0 1 -30 0z" fill="#c9862c"/>' % (30 + c * 40, 82 + r * 40) for r in range(3) for c in range(5))
    return frame("monotonous", "#fff8ee", cal + curries + text(120, 48, "CURRY", 13, "#fff", 900))

@scene("simmer")
def _():
    pot_ = pot_curry(120, 140, 1.4)
    stove = '<rect x="40" y="170" width="160" height="20" rx="4" fill="#3b3f55"/>' + "".join('<path d="M%s 170 q4 -10 8 0" fill="#4f7cff"/>' % x for x in (90, 110, 130, 150))
    steam = '<path d="M100 80 q8 -10 0 -20 q-8 -10 0 -20 M140 80 q8 -10 0 -20 q-8 -10 0 -20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("simmer", "#fff6ea", steam + pot_ + stove + clock(200, 50, 16, (0, -0.6), (0.6, 0)) + text(200, 86, "2h", 12, GRAY, 900), "#f1e4c6", 190)

@scene("sterile")
def _():
    lab = '<rect x="0" y="0" width="240" height="240" fill="#f0fbff"/><rect x="20" y="150" width="200" height="10" fill="#cfd6e3"/>' + '<path d="M60 150 v-40 h20 v40 M64 110 v-20 h12 v20" fill="#e8f4ff" stroke="#9fd3ff" stroke-width="2"/>'
    p, h, (hx, hy, hr) = person(150, 214, 0.75, "#fff", "neutral", arms=[("L", -170, 40)])
    mask = '<rect x="%s" y="%s" width="24" height="12" rx="4" fill="#9fd3ff"/>' % (f(hx - 12), f(hy + 4))
    sand = '<g transform="translate(50 196)"><path d="M-20 -10 h40 l-20 24z" fill="#f3d9a6"/><path d="M-16 -6 h32" stroke="#7bc96f" stroke-width="4"/></g>' + cross(80, 180, 0.6)
    return frame("sterile", "#f0fbff", lab + p + mask + sand + text(200, 50, "CLEAN", 13, TEAL, 900), "#dceff5", 214)

@scene("swift")
def _():
    pl = plate(160, 180, 0.9)
    c = '<g transform="translate(70 160) rotate(-10)">' + cat(0, 30, 1, "#f2a65a") + '</g>'
    f_ = fish(128, 116, 1.2, "#e86a7a")
    return frame("swift", "#f6f2ec", '<rect x="110" y="186" width="120" height="10" fill="%s"/>' % BROWN + pl + motion(40, 130, 3, GRAY, -20, 10) + c + f_ + '<path d="M140 130 C160 150 160 170 160 176" stroke="%s" stroke-width="3" stroke-dasharray="4 4" fill="none"/>' % GRAY + text(200, 120, "?!", 18, RED, 900), "#e7dccb", 206)


def swan(x, base, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, base, -s if flip else s, s)
    return ('<g transform="%s"><path d="M-30 -10 C-30 -34 20 -34 26 -14 C30 0 -24 4 -30 -10Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M16 -20 C30 -40 6 -54 18 -66" stroke="#c7cbe0" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M16 -20 C30 -40 6 -54 18 -66" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>'
            '<circle cx="20" cy="-68" r="8" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M26 -70 l12 4 l-12 4z" fill="%s"/><path d="M14 -74 l8 3" stroke="%s" stroke-width="2.5"/><circle cx="20" cy="-70" r="2" fill="%s"/></g>') % (t, ORANGE, INK, INK)
def sheep(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-14 -10 v12 M10 -10 v12" stroke="%s" stroke-width="5"/>' % (x, base, s, INK) + "".join('<circle cx="%s" cy="%s" r="11" fill="#fff" stroke="#e2e8f0"/>' % (cx, cy) for cx, cy in ((-16, -22), (0, -28), (14, -22), (-6, -16), (8, -14))) + '<ellipse cx="26" cy="-26" rx="8" ry="10" fill="%s"/></g>' % INK
def safe_(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-40" y="-40" width="80" height="80" rx="6" fill="#64748b"/><rect x="-32" y="-32" width="64" height="64" rx="4" fill="#94a3b8"/><circle cx="6" cy="0" r="14" fill="#cfd6e3"/><path d="M6 -14 v6 M6 8 v6 M-8 0 h6 M14 0 h6" stroke="%s" stroke-width="2"/><rect x="-28" y="-8" width="8" height="16" rx="2" fill="%s"/></g>' % (x, y, s, INK, INK)


@scene("attendant")
def _():
    lot = '<rect x="0" y="150" width="240" height="60" fill="#a3acbd"/><path d="M60 150 V210 M140 150 V210" stroke="#fff" stroke-width="3"/>'
    c = '<g transform="translate(100 186) rotate(-20)">' + car(0, 0, 0.8, RED) + '</g>'
    att, h, (hx, hy, hr) = person(196, 214, 0.75, ORANGE, "smile", arms=[("L", -150, 30)])
    cap = '<path d="M%s %s h40 l-6 -12 h-28z" fill="%s"/>' % (f(hx - 20), f(hy - hr + 6), BLUE)
    vest = '<path d="M%s %s h12 v30 h-12z" fill="%s"/>' % (f(hx - 6), f(hy + hr + 6), YELLOW)
    return frame("attendant", "#eef0f5", lot + c + att + cap + vest + text(80, 80, "10 min…", 14, GRAY, 900), "#8892a6", 210)

@scene("candid")
def _():
    bowl = '<path d="M130 160 h80 a40 26 0 0 1 -80 0z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M136 162 h68 a34 16 0 0 1 -68 0z" fill="#9fd3ff"/>'
    p, h, (hx, hy, hr) = person(70, 214, 0.9, BLUE, "sad", arms=[("R", -20, 34)])
    tongue = '<ellipse cx="%s" cy="%s" rx="4" ry="5" fill="#ff8fb1"/>' % (f(hx), f(hy + 14))
    return frame("candid", "#f2f6ff", bowl + p + tongue + bubble(120, 40, 110, 40, "Too salty!", "L", 13), "#dbe4f5", 214)

@scene("decline")
def _():
    axes = '<path d="M30 30 V200 H220" stroke="%s" stroke-width="4" fill="none"/>' % INK
    bars = "".join('<rect x="%s" y="%s" width="26" height="%s" rx="3" fill="%s"/>' % (44 + i * 34, 200 - hh, hh, BLUE) for i, hh in enumerate((150, 120, 90, 56, 30, 12)))
    tk = '<g transform="translate(190 60) rotate(10)"><rect x="-26" y="-14" width="52" height="28" rx="3" fill="%s"/>' % YELLOW + text(0, 5, "TICKET", 9, INK, 900) + '</g>'
    return frame("decline", "#f2f6ff", axes + bars + arrow(60, 60, 210, 180, RED, 5) + tk)

@scene("enchant")
def _():
    stage = '<rect x="40" y="40" width="160" height="100" fill="%s"/><path d="M40 40 h160 v20 q-80 20 -160 0z" fill="#a50e3e"/>' % RED + '<rect x="50" y="60" width="140" height="80" fill="#fff6ea"/>'
    puppet = '<circle cx="100" cy="100" r="14" fill="%s"/><path d="M86 140 h28 v-26 h-28z" fill="%s"/><circle cx="146" cy="100" r="14" fill="%s"/><path d="M132 140 h28 v-26 h-28z" fill="%s"/>' % (SKIN, BLUE, "#c9a26b", GREEN) + face(100, 100, 0.5, "happy") + face(146, 100, 0.5, "surprised")
    kids = "".join(P(x, 240, 0.5, c, "love") for x, c in ((40, ORANGE), (100, PINK), (160, TEAL), (210, PURPLE)))
    return frame("enchant", "#2c3157", stage + puppet + kids + star(20, 30, 7) + star(220, 30, 7))

@scene("jumble")
def _():
    drawer = '<rect x="20" y="80" width="200" height="120" rx="6" fill="#c9a26b"/><rect x="30" y="90" width="180" height="100" rx="4" fill="#7a5a44"/>'
    stuff = "".join('<rect x="%s" y="%s" width="%s" height="%s" rx="2" fill="%s" transform="rotate(%s %s %s)"/>' % (x, y, w, hh, c, r, x, y) for x, y, w, hh, c, r in ((50, 110, 50, 6, BLUE, 20), (90, 130, 50, 6, RED, -30), (130, 100, 30, 40, "#fff", 10), (60, 150, 30, 36, "#fff", -20), (160, 140, 26, 14, PINK, 30), (110, 160, 26, 14, YELLOW, -10), (170, 110, 40, 6, GREEN, 60)))
    return frame("jumble", "#f6f2ec", drawer + stuff + text(120, 50, "?!", 22, RED, 900) + '<rect x="100" y="196" width="40" height="8" rx="4" fill="%s"/>' % GRAY, "#e7dccb", 214)

@scene("miniature")
def _():
    track = '<ellipse cx="120" cy="160" rx="100" ry="40" fill="none" stroke="#7a5a44" stroke-width="6"/>'
    train = '<g transform="translate(70 186) scale(0.6)"><rect x="0" y="-26" width="60" height="26" rx="4" fill="%s"/><rect x="40" y="-42" width="20" height="18" fill="%s"/><circle cx="12" cy="2" r="7" fill="%s"/><circle cx="46" cy="2" r="7" fill="%s"/></g>' % (RED, RED, INK, INK)
    trees = tree(120, 150, 0.4) + tree(150, 154, 0.35) + house(100, 160, 0.25)
    c = cat(190, 120, 1.1, "#f2a65a")
    return frame("miniature", "#eef7ea", track + trees + train + c + text(40, 50, "tiny!", 16, ORANGE, 900), "#cfe3c4", 220)

@scene("reveal")
def _():
    diary = '<rect x="30" y="50" width="180" height="130" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M120 50 V180" stroke="#c7cbe0" stroke-width="3"/>' + text(75, 80, "DIET", 14, GREEN, 900) + text(75, 108, "9:00", 13, INK, 800) + text(165, 80, "1:00", 13, INK, 800) + '<g transform="translate(165 130)"><path d="M-18 0 h36 l-6 -26 h-24z" fill="#ffe08a"/></g>'
    lock = '<rect x="20" y="190" width="30" height="24" rx="4" fill="%s"/><path d="M26 190 v-8 a9 9 0 0 1 18 0" stroke="%s" stroke-width="4" fill="none"/>' % (YELLOW, YELLOW)
    return frame("reveal", "#f5f1ff", diary + lock + text(190, 210, "4 hours!", 14, RED, 900) + magnifier(200, 40, 0.8))

@scene("vigilant")
def _():
    c = cat(110, 200, 1.5, "#f2a65a", "half")
    eye = '<circle cx="137" cy="139" r="6" fill="#fff"/><circle cx="137" cy="139" r="3.4" fill="%s"/>' % INK
    can = '<rect x="190" y="150" width="34" height="40" rx="4" fill="#cfd6e3"/><ellipse cx="207" cy="150" rx="17" ry="5" fill="#94a3b8"/>' + text(207, 140, "click", 11, GRAY, 900)
    return frame("vigilant", "#f6f2ec", c + eye + can + zzz(70, 120, GRAY) + '<path d="M170 110 q10 -10 20 0" stroke="%s" stroke-width="3" fill="none"/>' % GRAY, "#e7dccb", 200)

@scene("confirm")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, PURPLE, "think", arms=[("R", -100, 30)])
    phone = '<rect x="%s" y="%s" width="16" height="28" rx="4" fill="%s"/>' % (f(hx + 16), f(hy - 12), INK)
    checks = check(170, 60, 0.7) + check(170, 110, 0.7) + check(170, 160, 0.7)
    return frame("confirm", "#f5f1ff", p + phone + checks + text(206, 66, "1", 16, GREEN, 900) + text(206, 116, "2", 16, GREEN, 900) + text(206, 166, "3", 16, GREEN, 900), "#e2dcf5", 214)

@scene("emphasize")
def _():
    board = '<rect x="20" y="30" width="200" height="90" rx="4" fill="#2f4a3a"/>' + text(120, 84, "BE ON TIME", 22, "#fff", 900) + '<path d="M44 96 H196 M44 104 H196" stroke="%s" stroke-width="4"/>' % YELLOW
    p = P(70, 214, 0.75, PURPLE, "proud", arms=[("R", -50, 40)])
    clk = clock(190, 170, 18, (0.3, -0.5), (0.2, 0.65)) + text(190, 206, "+20 min", 11, RED, 900)
    return frame("emphasize", "#f2f2f5", board + p + clk + text(214, 26, "!!", 16, RED, 900), "#e0e0e8", 214)

@scene("identify")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, ORANGE, "calm", arms=[("R", -20, 30)])
    blind = '<rect x="%s" y="%s" width="%s" height="10" fill="%s"/>' % (f(hx - hr - 2), f(hy - 8), f(hr * 2 + 4), INK)
    bags = chips(150, 130, 0.7, RED) + chips(196, 130, 0.7, BLUE) + check(150, 66, 0.6)
    return frame("identify", "#fff8ee", p + blind + bags + text(170, 200, "brand A!", 14, ORANGE, 900), "#f1e2c9", 214)

@scene("imply")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 1.1, PURPLE, "neutral")
    brow = '<path d="M%s %s q8 -12 16 -4" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (f(hx + 4), f(hy - 14), INK)
    return frame("imply", "#f5f1ff", p + brow + text(190, 70, "hmm?", 18, PURPLE, 900) + text(50, 80, "…", 26, GRAY, 900), "#e2dcf5", 214)

@scene("predict")
def _():
    ball = '<circle cx="120" cy="110" r="56" fill="#cdb8ff" opacity=".9"/><circle cx="100" cy="90" r="14" fill="#fff" opacity=".5"/><path d="M80 170 h80 l-10 20 h-60z" fill="%s"/>' % BROWN
    inside = text(120, 120, "?", 30, "#fff", 900) + star(150, 96, 7, "#fff")
    hands = '<circle cx="54" cy="130" r="12" fill="%s"/><circle cx="186" cy="130" r="12" fill="%s"/>' % (SKIN, SKIN)
    return frame("predict", "#2c3157", ball + inside + hands + star(30, 40, 6) + star(210, 30, 5))

@scene("renew")
def _():
    card = '<rect x="30" y="60" width="180" height="110" rx="10" fill="%s"/>' % BLUE + text(120, 100, "GYM", 22, "#fff", 900) + text(120, 130, "2025", 14, "#fff", 800)
    stamp = '<g transform="translate(150 150) rotate(-12)"><rect x="-46" y="-16" width="92" height="32" rx="4" fill="#fff" stroke="%s" stroke-width="4"/>' % RED + text(0, 7, "EXPIRED", 15, RED, 900) + '</g>'
    return frame("renew", "#f2f6ff", card + stamp + '<path d="M60 210 a20 20 0 1 1 20 0" stroke="%s" stroke-width="4" fill="none"/>' % GREEN + '<path d="M78 202 l4 10 l-10 0z" fill="%s"/>' % GREEN)

@scene("restrict")
def _():
    sign_ = sign(20, 20, 110, 30, "1 / DAY", RED, "#fff", 15, False)
    cake = '<g transform="translate(140 150) scale(3.4)"><path d="M-20 10 L20 10 L20 -6 L-20 -14Z" fill="#ffe2b8"/><path d="M-20 -14 L20 -6 L20 -10 L-20 -18Z" fill="#fff"/><circle cx="0" cy="-18" r="4" fill="%s"/></g>' % RED
    return frame("restrict", "#fff8ee", sign_ + cake + plate(140, 196, 2), "#f1e2c9", 210)

@scene("symptom")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, BLUE, "worried", arms=[("L", -120, 30), ("R", -60, 30)])
    ache = '<path d="M%s %s l6 -10 l6 10 l6 -10" stroke="%s" stroke-width="3" fill="none"/>' % (f(hx - 10), f(hy - hr - 6), RED)
    paper = '<rect x="160" y="60" width="64" height="80" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(192, 88, "MATH", 12, BLUE, 900) + text(192, 112, "TEST", 12, BLUE, 900)
    return frame("symptom", "#f2f6ff", p + ache + paper + arrow(150, 100, 120, 100, GRAY, 3), "#dbe4f5", 214)

@scene("adapt")
def _():
    sofa = '<rect x="30" y="120" width="180" height="70" rx="14" fill="%s"/><rect x="20" y="100" width="30" height="90" rx="10" fill="#e07a2f"/><rect x="190" y="100" width="30" height="90" rx="10" fill="#e07a2f"/>' % ORANGE
    c = cat(120, 128, 1.1, "#9aa3b5", "half") + zzz(150, 70)
    tag = '<rect x="160" y="150" width="40" height="18" rx="3" fill="#fff"/>' + text(180, 163, "NEW", 10, RED, 900)
    return frame("adapt", "#f6f2ec", sofa + c + tag + text(50, 60, "4 sec", 14, GRAY, 900), "#e7dccb", 200)

@scene("appropriate")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.85, "#a7c7ff", "worried")
    dots = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % (x, y) for x, y in ((60, 180), (80, 170), (70, 196), (50, 200)))
    cap = '<path d="M%s %s q%s -30 %s 0z" fill="#a7c7ff"/><circle cx="%s" cy="%s" r="5" fill="#fff"/>' % (f(hx - hr), f(hy - 8), f(hr), f(hr * 2), f(hx + hr), f(hy - 30))
    desk = '<rect x="140" y="150" width="100" height="10" fill="%s"/>' % BROWN
    iv = P(190, 156, 0.6, "#3b3f55", "surprised")
    return frame("appropriate", "#f2f2f5", p + dots + cap + iv + desk + cross(120, 60, 0.8), "#e0e0e8", 214)

@scene("breed")
def _():
    tank = '<rect x="30" y="60" width="180" height="130" rx="8" fill="#cfe9fb" stroke="#9fd3ff" stroke-width="4"/>'
    fishes = "".join(fish(x, y, 0.9, c, fl) for x, y, c, fl in ((70, 100, ORANGE, False), (130, 90, RED, True), (170, 130, YELLOW, False), (90, 150, ORANGE, True), (140, 160, "#ffb84d", False)))
    weed = '<path d="M50 186 q-6 -20 4 -40 M190 186 q6 -20 -4 -40" stroke="%s" stroke-width="4" fill="none"/>' % GREEN
    return frame("breed", "#f2f6ff", tank + weed + fishes + heart(200, 40, 0.7, PINK), "#dbe4f5", 206)

@scene("contrast")
def _():
    l = '<rect x="10" y="120" width="100" height="10" fill="%s"/>' % BROWN + book(40, 104, 0.5, BLUE) + book(60, 104, 0.5, GREEN) + check(90, 70, 0.6)
    r = '<rect x="130" y="120" width="100" height="10" fill="%s"/>' % BROWN + "".join('<rect x="%s" y="%s" width="20" height="26" fill="#fff" stroke="#c7cbe0" transform="rotate(%s %s %s)"/>' % (x, y, rr, x, y) for x, y, rr in ((140, 80, -20), (160, 70, 15), (180, 86, -40), (200, 64, 30), (150, 50, 10), (190, 40, -10)))
    return frame("contrast", "#f6f2ec", '<path d="M120 20 V210" stroke="#c7cbe0" stroke-width="3" stroke-dasharray="6 6"/>' + l + r + text(60, 170, "tidy", 14, GREEN, 900) + text(180, 170, "messy", 14, RED, 900), "#e7dccb", 200)

@scene("genetic")
def _():
    dna = "".join('<circle cx="%s" cy="%s" r="6" fill="%s"/><circle cx="%s" cy="%s" r="6" fill="%s"/><path d="M%s %s H%s" stroke="#c7cbe0" stroke-width="3"/>' % (f(120 + 30 * math.sin(i * 0.6)), 30 + i * 14, BLUE, f(120 - 30 * math.sin(i * 0.6)), 30 + i * 14, PINK, f(120 + 30 * math.sin(i * 0.6)), 30 + i * 14, f(120 - 30 * math.sin(i * 0.6))) for i in range(13))
    candy = '<g transform="translate(196 120)"><ellipse rx="16" ry="12" fill="%s"/><path d="M-16 0 l-10 -8 v16z M16 0 l10 -8 v16z" fill="%s"/></g>' % (PINK, PINK)
    return frame("genetic", "#f5f1ff", dna + candy + text(40, 120, "=", 26, GRAY, 900) + heart(40, 80, 0.7))

@scene("inspire")
def _():
    p = P(120, 150, 0.7, PURPLE, "proud", arms=[("R", -60, 34)]) + podium(120, 160, 60, 30)
    kids = "".join(P(x, 240, 0.5, c, "surprised") + bulb(x, 160, 0.6) for x, c in ((40, BLUE), (120, ORANGE), (200, GREEN)))
    return frame("inspire", "#fff8ee", p + kids)

@scene("livestock")
def _():
    fence = '<path d="M0 150 H240 M0 170 H240" stroke="%s" stroke-width="5"/>' % BROWN + "".join('<rect x="%s" y="140" width="8" height="50" fill="%s"/>' % (x, BROWN) for x in range(10, 240, 50))
    animals = cow(60, 206, 0.6) + sheep(140, 206, 1) + goat(196, 206, 0.6)
    return frame("livestock", "#eaf4e4", sun(200, 40, 14) + fence + animals + '<path d="M60 40 h40 l-20 -20z" fill="%s"/><rect x="62" y="40" width="36" height="30" fill="%s"/>' % (RED, "#c94a3a"), "#a9d18e", 200)

@scene("monitor")
def _():
    scr = '<rect x="30" y="40" width="180" height="120" rx="8" fill="#1f2233"/><path d="M40 110 H80 l10 -40 l10 70 l10 -30 H140 l10 -50 l10 80 l10 -30 H200" stroke="%s" stroke-width="3" fill="none"/>' % GREEN
    lunch = '<g transform="translate(196 196)"><rect x="-20" y="-12" width="40" height="24" rx="4" fill="%s"/></g>' % BLUE + text(196, 176, "LUNCH", 10, BLUE, 900)
    return frame("monitor", "#eef0f5", scr + heart(60, 196, 0.8) + text(100, 200, "♥ ↑", 14, RED, 900) + lunch, "#d8dce6", 220)

@scene("update")
def _():
    pc = '<rect x="30" y="40" width="180" height="120" rx="8" fill="%s"/><rect x="40" y="50" width="160" height="100" fill="#2b5ea8"/><rect x="100" y="160" width="40" height="20" fill="%s"/><rect x="80" y="180" width="80" height="8" rx="3" fill="%s"/>' % (INK, INK, INK)
    bar = '<rect x="60" y="110" width="120" height="12" rx="6" fill="#5a8ad0"/><rect x="60" y="110" width="12" height="12" rx="6" fill="#fff"/>' + text(120, 90, "UPDATING… 1%", 13, "#fff", 900)
    return frame("update", "#f2f4f8", pc + bar + P(214, 236, 0.4, ORANGE, "tired"), "#dfe3ea", 200)

@scene("upgrade")
def _():
    seat1 = '<rect x="40" y="140" width="50" height="50" rx="8" fill="#94a3b8"/><rect x="40" y="110" width="12" height="80" rx="6" fill="#64748b"/>'
    seat2 = '<rect x="140" y="80" width="80" height="70" rx="14" fill="%s"/><rect x="136" y="40" width="20" height="110" rx="10" fill="#7a5ac8"/>' % PURPLE + star(200, 50, 10)
    return frame("upgrade", "#eef4fb", seat1 + seat2 + arrow(96, 160, 130, 110, GREEN, 6) + text(180, 200, "BUSINESS", 13, PURPLE, 900) + text(66, 210, "ECONOMY", 11, GRAY, 900))

@scene("aggressive")
def _():
    water = '<rect x="0" y="150" width="240" height="90" fill="#6fb8e8"/>'
    s1 = swan(70, 186, 1.2) + swan(130, 196, 0.9)
    p, h, _ = person(200, 150, 0.6, BLUE, "scared", arms=[("L", -150, 24)])
    bag = '<rect x="%s" y="%s" width="16" height="20" rx="2" fill="#e8b85a"/>' % (f(h["L"][0] - 8), f(h["L"][1] - 8))
    return frame("aggressive", "#eef6fb", water + s1 + p + bag + text(110, 60, "HISS!", 16, RED, 900), "#a9d18e", 150)

@scene("commute")
def _():
    train = '<rect x="10" y="40" width="220" height="150" rx="16" fill="#e8f4ff" stroke="#9fb3c8" stroke-width="4"/>' + "".join('<rect x="%s" y="56" width="50" height="40" rx="4" fill="#cfe3f5"/>' % x for x in (24, 94, 164))
    p, h, _ = person(110, 190, 0.75, ORANGE, "calm", arms=[("L", -40, 26), ("R", -140, 26)])
    bk = book(110, 128, 0.6, RED)
    stack = "".join(book(190, 176 - i * 10, 0.4, c, 90) for i, c in enumerate((BLUE, GREEN, PURPLE, YELLOW)))
    return frame("commute", "#eef0f5", train + p + bk + stack + clock(40, 150, 14, (0, -0.6), (0.6, 0)) + text(40, 180, "2h", 11, GRAY, 900), "#cfd6e3", 190)

@scene("emerge")
def _():
    door = '<rect x="20" y="40" width="90" height="170" fill="#2c3157"/>'
    p = P(120, 214, 0.9, "#fff", "surprised", skin="#fff6ea", hair="#e2e8f0")
    flour = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" opacity=".9"/>' % (x, y, r) for x, y, r in ((160, 120, 10), (176, 100, 7), (90, 110, 8), (186, 140, 6), (150, 80, 6)))
    return frame("emerge", "#f6f2ec", door + p + flour + text(190, 60, "poof", 14, GRAY, 900), "#e7dccb", 210)

@scene("exposure")
def _():
    s_ = sun(200, 40, 22)
    p, h, (hx, hy, hr) = person(90, 214, 0.95, YELLOW, "tired", skin="#ff9a7a")
    rays = "".join('<path d="M180 60 L%s %s" stroke="#ffd23f" stroke-width="3" stroke-dasharray="6 6"/>' % (x, y) for x, y in ((120, 120), (140, 150), (110, 90)))
    return frame("exposure", "#fff6e6", s_ + rays + p + text(40, 60, "hot!", 16, RED, 900) + sweat(120, 100), "#f1e2c9", 214)

@scene("revenue")
def _():
    reg = '<rect x="40" y="100" width="160" height="90" rx="8" fill="%s"/><rect x="60" y="60" width="90" height="40" rx="4" fill="#3b3f55"/>' % GRAY + text(105, 88, "¥¥¥", 18, GREEN, 900) + '<rect x="50" y="160" width="140" height="22" fill="#64748b"/>'
    coins = coin(70, 210, 0.7) + coin(110, 214, 0.7) + coin(160, 210, 0.7) + bill(196, 60, 1, 20)
    return frame("revenue", "#f2f8ef", reg + coins + arrow(200, 160, 200, 110, GREEN, 4), "#d8ecd0", 216)

@scene("secure")
def _():
    s_ = safe_(120, 120, 1.6)
    choc = '<g transform="translate(120 210)"><rect x="-26" y="-12" width="52" height="24" rx="3" fill="#5a3a1f"/><path d="M-10 -12 v24 M6 -12 v24" stroke="#3b2a1f" stroke-width="2"/></g>'
    return frame("secure", "#f2f4f8", s_ + choc + arrow(170, 214, 186, 190, GREEN, 4) + '<rect x="166" y="70" width="20" height="24" rx="3" fill="%s"/><path d="M170 70 v-6 a6 6 0 0 1 12 0 v6" stroke="%s" stroke-width="3" fill="none"/>' % (YELLOW, YELLOW))

@scene("sufficient")
def _():
    piz = '<circle cx="120" cy="110" r="70" fill="#ffd27a" stroke="#d99a52" stroke-width="8"/><path d="M120 40 V180 M50 110 H190" stroke="#d99a52" stroke-width="3"/>' + "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (x, y, RED) for x, y in ((90, 80), (150, 80), (90, 140), (150, 140), (120, 110)))
    ppl = "".join('<circle cx="%s" cy="216" r="12" fill="%s"/>' % (x, SKIN) + face(x, 216, 0.5, "happy") for x in (60, 100, 140, 180))
    return frame("sufficient", "#fff8ee", piz + ppl + text(214, 40, "×4", 16, GREEN, 900), "#f1e2c9", 200)

@scene("surrounding")
def _():
    rooms = "".join('<rect x="%s" y="%s" width="70" height="70" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>' % (x, y) for x in (10, 85, 160) for y in (30, 120))
    curry = '<path d="M100 150 h40 a20 14 0 0 1 -40 0z" fill="#c9862c"/>'
    smell = "".join('<path d="M120 140 Q%s %s %s %s" stroke="#b8a04a" stroke-width="3" fill="none" stroke-dasharray="5 5"/>' % (f((120 + x) / 2), f(y - 10), x, y) for x, y in ((40, 60), (120, 60), (200, 60), (40, 160), (200, 160)))
    faces = "".join('<circle cx="%s" cy="%s" r="10" fill="%s"/>' % (x, y, SKIN) + face(x, y, 0.4, "surprised") for x, y in ((40, 70), (120, 70), (200, 70), (40, 170), (200, 170)))
    return frame("surrounding", "#f6f2ec", rooms + curry + smell + faces)

@scene("undergo")
def _():
    bed = '<rect x="20" y="140" width="200" height="30" rx="6" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="2"/><rect x="30" y="170" width="10" height="40" fill="%s"/><rect x="200" y="170" width="10" height="40" fill="%s"/>' % (GRAY, GRAY)
    p = '<circle cx="60" cy="126" r="18" fill="%s"/>' % SKIN + face(60, 126, 0.8, "sleep") + '<rect x="70" y="120" width="140" height="24" rx="10" fill="#9fd3ff"/>'
    lamp = '<path d="M90 20 h60 l-10 30 h-40z" fill="#cfd6e3"/>' + '<path d="M100 54 L80 110 M140 54 L160 110" stroke="#fff6c2" stroke-width="3" opacity=".8"/>'
    clk = clock(200, 50, 16, (0, -0.6), (0.6, 0)) + text(200, 86, "3h", 12, GRAY, 900)
    return frame("undergo", "#e6f5f2", lamp + bed + p + clk + bubble(80, 70, 60, 30, "lunch?", "L", 11), "#cde8e2", 210)

@scene("dump")
def _():
    school = '<rect x="120" y="40" width="120" height="160" fill="#f3e7c9"/><path d="M116 40 h128 l-10 -16 h-108z" fill="%s"/>' % RED + "".join('<rect x="%s" y="60" width="20" height="20" fill="#cfe3f5"/>' % x for x in (134, 168, 202))
    sofa = '<g transform="translate(80 190) rotate(-8)"><rect x="-50" y="-30" width="100" height="40" rx="10" fill="#7a8a5a"/><rect x="-56" y="-46" width="18" height="56" rx="8" fill="#5a6a3a"/><path d="M-20 -20 l10 10 M20 -26 l-8 12" stroke="#3b4a2a" stroke-width="3"/></g>'
    return frame("dump", "#eef0f5", school + sofa + text(60, 100, "?!", 22, RED, 900) + cross(196, 130, 0.6), "#c9c2b6", 210)

@scene("inhabitant")
def _():
    sea = '<rect x="0" y="0" width="240" height="240" fill="#6fb8e8"/>'
    isl = '<ellipse cx="120" cy="150" rx="100" ry="50" fill="#d8c08a"/><ellipse cx="120" cy="140" rx="84" ry="38" fill="#a9d18e"/>'
    hs = house(90, 140, 0.3) + house(120, 130, 0.3)
    cats = "".join(cat(x, y, 0.4, c) for x, y, c in ((60, 160, "#f2a65a"), (150, 150, INK), (170, 170, "#9aa3b5"), (80, 176, "#f2a65a"), (130, 176, "#fff"), (190, 150, "#f2a65a")))
    return frame("inhabitant", "#6fb8e8", sea + isl + hs + cats + text(60, 50, "30 : 200", 16, "#fff", 900))

@scene("likelihood")
def _():
    meter = '<path d="M40 170 A80 80 0 0 1 200 170" stroke="#e2e8f0" stroke-width="20" fill="none"/><path d="M40 170 A80 80 0 0 1 46 140" stroke="%s" stroke-width="20" fill="none"/>' % RED
    needle = '<path d="M120 170 L48 160" stroke="%s" stroke-width="5" stroke-linecap="round"/><circle cx="120" cy="170" r="8" fill="%s"/>' % (INK, INK)
    return frame("likelihood", "#fff8ee", meter + needle + text(120, 210, "0%", 22, RED, 900) + cookie(190, 60, 18) + text(150, 64, "share?", 12, GRAY, 900))

@scene("negotiate")
def _():
    cal = calendar(120, 60, 1.2, False) + '<path d="M106 62 l10 10 M116 62 l-10 10" stroke="%s" stroke-width="3"/>' % RED + arrow(120, 66, 140, 66, GREEN, 3)
    p1 = P(50, 214, 0.8, ORANGE, "smile")
    p2 = P(190, 214, 0.8, PURPLE, "think")
    return frame("negotiate", "#f5f1ff", cal + p1 + p2 + handshake(120, 150, 0.8) + text(120, 110, "+1 week?", 13, GRAY, 900), "#e2dcf5", 214)

@scene("prohibit")
def _():
    sign_ = '<circle cx="120" cy="110" r="70" fill="#fff" stroke="%s" stroke-width="14"/>' % RED + burger(120, 110, 1.6) + '<path d="M70 60 L170 160" stroke="%s" stroke-width="14"/>' % RED
    return frame("prohibit", "#f2f2f5", sign_ + text(120, 215, "LIBRARY", 14, GRAY, 900))

@scene("refund")
def _():
    bg = burger(70, 110, 1.6) + text(70, 160, "“GIANT”", 13, GRAY, 900)
    rec = '<rect x="140" y="50" width="70" height="100" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M150 %s h50" stroke="#dde3ee" stroke-width="3"/>' % y for y in (70, 84, 98))
    money = bill(176, 186, 1.2) + arrow(176, 152, 176, 170, GREEN, 3)
    return frame("refund", "#fff8ee", bg + rec + money + text(176, 132, "¥", 16, INK, 900), "#f1e2c9", 216)

@scene("witness")
def _():
    d = dog(80, 206, 1.4, BROWN, sit=True)
    plate_ = plate(180, 180, 0.9) + '<path d="M150 176 h60" stroke="#e2e8f0" stroke-width="3"/>'
    q = '<circle cx="190" cy="80" r="24" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(190, 88, "?", 22, PURPLE, 900)
    return frame("witness", "#f6f2ec", d + plate_ + q + magnifier(150, 110, 0.8) + text(40, 60, "…", 22, GRAY, 900), "#e7dccb", 206)


def penguin(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-30" rx="22" ry="30" fill="%s"/><ellipse cx="0" cy="-26" rx="15" ry="24" fill="#fff"/><circle cx="-6" cy="-46" r="3" fill="%s"/><circle cx="6" cy="-46" r="3" fill="%s"/><path d="M-5 -40 l5 6 l5 -6z" fill="%s"/><path d="M-10 0 h8 M2 0 h8" stroke="%s" stroke-width="4"/></g>' % (x, base, s, INK, INK, INK, ORANGE, ORANGE)
def syringe(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-30" y="-8" width="50" height="16" rx="3" fill="#e8f4ff" stroke="%s" stroke-width="2.5"/><rect x="-26" y="-5" width="26" height="10" fill="#9fd3ff"/><path d="M20 0 h22" stroke="%s" stroke-width="2"/><path d="M-30 0 h-14 M-44 -8 v16" stroke="%s" stroke-width="4"/></g>' % (x, y, rot, s, GRAY, GRAY, GRAY)
def thermos(x, y, s=1, c=RED):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-16" y="-40" width="32" height="80" rx="10" fill="%s"/><rect x="-12" y="-52" width="24" height="14" rx="4" fill="%s"/></g>' % (x, y, s, c, INK)


@scene("council")
def _():
    table = '<rect x="30" y="150" width="180" height="14" rx="4" fill="%s"/>' % BROWN
    ppl = "".join(P(x, 160, 0.55, c, "happy", arms=[("R", -80, 30)]) for x, c in ((50, BLUE), (95, ORANGE), (145, GREEN), (190, PINK)))
    banner = '<rect x="50" y="20" width="140" height="30" rx="4" fill="%s"/>' % YELLOW + text(120, 41, "LONGER LUNCH", 12, INK, 900)
    return frame("council", "#f2f6ff", banner + ppl + table + check(210, 190, 0.6), "#dbe4f5", 200)

@scene("extract")
def _():
    tooth = '<path d="M90 110 C90 80 150 80 150 110 C150 150 140 190 132 190 C126 190 124 160 120 160 C116 160 114 190 108 190 C100 190 90 150 90 110Z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>'
    pliers = '<path d="M100 96 L70 30 M140 96 L170 30" stroke="%s" stroke-width="8" stroke-linecap="round"/><circle cx="120" cy="70" r="6" fill="%s"/>' % (GRAY, INK)
    return frame("extract", "#eef5fb", tooth + pliers + arrow(200, 120, 200, 60, RED, 5) + text(46, 160, "pop!", 16, RED, 900))

@scene("infrastructure")
def _():
    river = '<rect x="0" y="150" width="240" height="40" fill="#6fb8e8"/>'
    bridge = '<path d="M0 150 H240" stroke="%s" stroke-width="10"/><path d="M40 150 Q120 90 200 150" stroke="%s" stroke-width="6" fill="none"/>' % (GRAY, GRAY) + "".join('<path d="M%s 150 V%s" stroke="%s" stroke-width="2"/>' % (x, f(150 - 60 * (1 - ((x - 120) / 80.0) ** 2)), GRAY) for x in range(60, 200, 20))
    poles = '<path d="M30 140 V40 M210 140 V40 M20 50 h20 M200 50 h20" stroke="%s" stroke-width="4"/><path d="M30 50 Q120 80 210 50" stroke="%s" stroke-width="2" fill="none"/>' % (BROWN, INK)
    pipe = '<rect x="0" y="200" width="240" height="10" fill="#94a3b8"/>'
    return frame("infrastructure", "#eef4fb", poles + river + bridge + car(120, 136, 0.5, RED) + pipe, "#c9b89a", 190)

@scene("inject")
def _():
    arm = '<path d="M20 160 L200 140" stroke="%s" stroke-width="40" stroke-linecap="round"/>' % SKIN
    syr = syringe(130, 90, 1.4, 60)
    return frame("inject", "#f2f6ff", arm + syr + text(60, 60, "!", 22, RED, 900) + '<circle cx="146" cy="128" r="4" fill="%s"/>' % RED, "#dbe4f5", 210)

@scene("lobby")
def _():
    desk = '<rect x="140" y="130" width="100" height="70" fill="%s"/><rect x="134" y="124" width="112" height="10" fill="#7a4f2f"/>' % BROWN
    chand = '<path d="M120 0 v20" stroke="%s" stroke-width="2"/><path d="M96 20 h48 l-10 20 h-28z" fill="%s"/>' % (GRAY, YELLOW)
    sofa = '<rect x="20" y="160" width="100" height="40" rx="10" fill="%s"/>' % RED
    p = P(70, 180, 0.6, BLUE, "tired")
    return frame("lobby", "#f7efe2", chand + desk + sofa + p + clock(190, 70, 20, (0, -0.6), (0.6, 0)) + text(190, 106, "1h", 12, GRAY, 900), "#c9a26b", 200)

@scene("massive")
def _():
    sw = "".join('<path d="M120 110 m%s 0 a%s %s 0 1 1 0 0.1" stroke="#cfd6e3" stroke-width="10" fill="none" opacity="%s"/>' % (-r, r, r, o) for r, o in ((90, .4), (64, .6), (40, .8)))
    spiral = '<path d="M120 110 C120 60 190 70 190 110 C190 170 80 180 70 110 C60 40 170 20 200 70" stroke="#94a3b8" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="120" cy="110" r="10" fill="#e6f0fb"/>'
    blanket = '<path d="M150 230 C150 190 230 190 230 230Z" fill="%s"/><circle cx="190" cy="200" r="12" fill="%s"/>' % (PINK, SKIN) + face(190, 200, 0.5, "happy")
    return frame("massive", "#e6f0fb", sw + spiral + blanket)

@scene("scan")
def _():
    menu = '<rect x="110" y="30" width="110" height="170" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(165, 54, "MENU", 14, RED, 900) + "".join('<path d="M124 %s h80" stroke="#dde3ee" stroke-width="5"/>' % y for y in range(74, 190, 18))
    p, h, (hx, hy, hr) = person(50, 214, 0.8, ORANGE, "think")
    beam = '<path d="M%s %s L116 70 L116 190Z" fill="%s" opacity=".18"/>' % (f(hx + 10), f(hy - 4), YELLOW) + arrow(150, 76, 150, 180, ORANGE, 3)
    return frame("scan", "#fff8ee", menu + beam + p, "#f1e2c9", 214)

@scene("stimulate")
def _():
    bread = '<path d="M140 140 C140 100 220 100 220 140 V156 H140Z" fill="#e8b85a"/><path d="M160 120 l10 -8 M180 118 l10 -8 M200 120 l10 -8" stroke="#c9862c" stroke-width="3"/>'
    smell = '<path d="M150 100 C120 80 120 60 90 70" stroke="#e0a100" stroke-width="4" fill="none" stroke-dasharray="6 5"/>'
    p = P(60, 214, 0.85, ORANGE, "love")
    growl = text(60, 200, "grrr", 12, ORANGE, 900)
    return frame("stimulate", "#fff8ee", bread + smell + p + growl, "#f1e2c9", 214)

@scene("crawl")
def _():
    baby = '<g transform="translate(120 190)"><ellipse cx="0" cy="-16" rx="30" ry="18" fill="#ffc2d1"/><circle cx="34" cy="-28" r="16" fill="%s"/>' % SKIN + face(34, -28, 0.6, "happy") + '<path d="M-20 -2 v14 M14 -2 v14" stroke="%s" stroke-width="8" stroke-linecap="round"/></g>' % SKIN
    toys = '<rect x="20" y="186" width="22" height="22" fill="%s"/><circle cx="56" cy="198" r="10" fill="%s"/>' % (BLUE, YELLOW)
    target = '<rect x="190" y="150" width="40" height="50" rx="4" fill="#ffe08a"/>' + text(210, 140, "pudding", 10, BROWN, 900)
    return frame("crawl", "#fff2f6", toys + baby + target + motion(80, 170, 3, GRAY, -12, 8), "#f6d9e3", 210)

@scene("distinct")
def _():
    door = '<rect x="20" y="40" width="80" height="170" fill="%s"/>' % BROWN + sign(30, 60, 60, 20, "STAFF", "#fff", INK, 10, False)
    smoke = '<path d="M100 120 C130 100 150 130 180 110 S220 90 230 70" stroke="#6b7280" stroke-width="10" fill="none" stroke-linecap="round" opacity=".6"/>'
    pop = "".join('<circle cx="%s" cy="%s" r="6" fill="#3b2a1f"/>' % (x, y) for x, y in ((130, 190), (150, 196), (140, 182)))
    p = P(190, 214, 0.7, GREEN, "surprised")
    return frame("distinct", "#f2f2f5", door + smoke + pop + p + text(160, 50, "sniff…", 14, GRAY, 900), "#e0e0e8", 210)

@scene("drain")
def _():
    sink = '<rect x="20" y="130" width="200" height="80" rx="6" fill="#cfd6e3"/><rect x="34" y="140" width="172" height="60" rx="6" fill="#a7b4c6"/><circle cx="120" cy="196" r="8" fill="#3b3f55"/>'
    col = '<path d="M70 120 h100 l-16 40 h-68z" fill="%s"/>' % GRAY + "".join('<circle cx="%s" cy="140" r="3" fill="#a7b4c6"/>' % x for x in (90, 110, 130, 150))
    pasta = '<path d="M110 160 q4 20 10 36 M124 160 q-4 20 -6 36" stroke="#f3d27a" stroke-width="4" fill="none"/>'
    p = P(200, 120, 0.5, ORANGE, "shock")
    return frame("drain", "#f2f4f8", sink + col + pasta + p + '<path d="M90 120 q10 -20 0 -40 M130 120 q10 -20 0 -40" stroke="#e2e8f0" stroke-width="4" fill="none"/>', "#dfe3ea", 210)

@scene("extinct")
def _():
    bones = '<g stroke="#e8e0cc" stroke-width="8" stroke-linecap="round" fill="none"><path d="M40 140 C80 120 140 120 180 140"/><path d="M180 140 C200 120 200 80 210 70"/><path d="M40 140 L14 150"/><path d="M80 130 v40 M120 128 v42 M150 132 v38"/></g>' + "".join('<path d="M%s 128 q0 -16 0 -16" stroke="#e8e0cc" stroke-width="4"/>' % x for x in range(70, 170, 14))
    skull = '<path d="M196 60 h30 a10 10 0 0 1 0 20 h-30z" fill="#e8e0cc"/><circle cx="216" cy="68" r="3" fill="#3b2a1f"/>'
    return frame("extinct", "#5a4a3a", bones + skull + text(120, 40, "66,000,000", 13, "#e8e0cc", 900), "#3b3026", 200)

@scene("innovation")
def _():
    chop = '<path d="M120 220 L140 40" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % BROWN
    fork = '<g transform="translate(140 40) rotate(6)"><path d="M-12 -30 V0 M-4 -30 V0 M4 -30 V0 M12 -30 V0 M-12 0 h24 v10 h-24z" stroke="%s" stroke-width="3" fill="%s"/></g>' % (GRAY, GRAY)
    tape = '<rect x="122" y="100" width="34" height="14" rx="2" fill="#ffe9a8" transform="rotate(-10 139 107)"/><rect x="126" y="140" width="30" height="14" rx="2" fill="#ffe9a8" transform="rotate(-10 141 147)"/>'
    return frame("innovation", "#f5f1ff", chop + fork + tape + bulb(60, 70, 1) + text(60, 170, "NEW!", 18, PURPLE, 900))

@scene("portion")
def _():
    pie = '<circle cx="110" cy="120" r="70" fill="#cfd6e3"/><path d="M110 120 L110 50 A70 70 0 1 1 49 155 Z" fill="%s"/>' % ORANGE
    lbl = text(140, 140, "bakery", 13, "#fff", 900)
    coin_ = coin(206, 60, 0.8)
    return frame("portion", "#fff8ee", pie + lbl + coin_ + '<path d="M200 200 h28 a6 6 0 0 0 0 -12 h-28z" fill="#e8b85a"/>')

@scene("shallow")
def _():
    pool = '<rect x="0" y="150" width="240" height="70" fill="#7fd0f5"/><path d="M0 150 H240" stroke="#fff" stroke-width="4"/>'
    p, h, (hx, hy, hr) = person(120, 210, 0.85, ORANGE, "surprised", legs=True)
    gog = '<rect x="%s" y="%s" width="36" height="14" rx="6" fill="%s" opacity=".8"/><path d="M%s %s V%s" stroke="%s" stroke-width="5"/>' % (f(hx - 18), f(hy - 8), BLUE, f(hx + 22), f(hy - 4), f(hy - 40), YELLOW)
    ruler = '<path d="M210 150 V210" stroke="%s" stroke-width="3"/>' % RED + text(220, 190, "30cm", 10, RED, 900)
    return frame("shallow", "#eef8ff", p + pool + gog + ruler + '<rect x="0" y="150" width="240" height="70" fill="#7fd0f5" opacity=".5"/>', "#bfe6f7", 220)

@scene("vessel")
def _():
    sea = '<rect x="0" y="140" width="240" height="100" fill="#3f88c5"/>'
    boat = '<g transform="translate(80 150)"><path d="M-60 -20 H60 L46 10 H-46Z" fill="%s"/><rect x="-20" y="-50" width="40" height="30" fill="#fff"/><path d="M20 -50 L50 -80" stroke="%s" stroke-width="3"/></g>' % (RED, INK)
    raft = '<ellipse cx="190" cy="160" rx="34" ry="10" fill="%s"/>' % YELLOW + '<circle cx="190" cy="146" r="10" fill="%s"/>' % SKIN + face(190, 146, 0.4, "sleep") + zzz(204, 130)
    rope = '<path d="M120 130 Q150 110 180 150" stroke="#c9a26b" stroke-width="3" fill="none"/>'
    return frame("vessel", "#e6f0fb", sea + boat + raft + rope)

@scene("activate")
def _():
    sprinks = "".join('<rect x="%s" y="20" width="12" height="10" fill="%s"/>' % (x, GRAY) + "".join('<path d="M%s 34 l%s 30" stroke="#7cc4ff" stroke-width="3" stroke-linecap="round"/>' % (x + 6, dx) for dx in (-14, 0, 14)) for x in (40, 120, 190))
    p = P(110, 214, 0.85, BLUE, "shock", arms=[("R", -60, 30)])
    sw = '<rect x="200" y="120" width="26" height="40" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="206" y="128" width="14" height="10" fill="%s"/>' % RED
    return frame("activate", "#eef5fb", sprinks + p + sw + text(50, 150, "!!", 20, RED, 900), "#d8e6f0", 214)

@scene("celebrity")
def _():
    tv = '<rect x="30" y="40" width="180" height="130" rx="10" fill="%s"/><rect x="40" y="50" width="160" height="110" fill="#e8f4ff"/>' % INK
    p = P(120, 160, 0.7, PURPLE, "proud", arms=[("R", -60, 26)])
    stars_ = star(60, 70, 8) + star(180, 70, 8) + star(70, 130, 6)
    tm = text(120, 196, "3 sec!", 14, RED, 900)
    return frame("celebrity", "#fff8ee", tv + p + stars_ + tm, "#f1e2c9", 210)

@scene("fraction")
def _():
    piz = '<circle cx="80" cy="110" r="50" fill="#cfd6e3"/><path d="M80 110 L80 60 A50 50 0 0 1 130 110 Z" fill="#ffd27a"/>'
    frac = text(180, 100, "1", 30, INK, 900) + '<path d="M160 110 h40" stroke="%s" stroke-width="4"/>' % INK + text(180, 146, "4", 30, INK, 900)
    return frame("fraction", "#f2f6ff", piz + frac, "#dbe4f5", 200)

@scene("grain")
def _():
    bowl = '<path d="M40 140 h160 a80 50 0 0 1 -160 0z" fill="%s"/>' % RED
    rice = '<path d="M50 140 C60 100 180 100 190 140Z" fill="#fff"/>' + "".join('<ellipse cx="%s" cy="%s" rx="4" ry="2.5" fill="#f1f5f9" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((90, 124, 20), (110, 116, -30), (130, 120, 40), (150, 126, -10), (120, 132, 10)))
    wheat = '<path d="M210 210 V80" stroke="#d9a520" stroke-width="3"/>' + "".join('<ellipse cx="%s" cy="%s" rx="5" ry="9" fill="#e8b85a" transform="rotate(%s %s %s)"/>' % (210 + d * 6, y, d * 30, 210 + d * 6, y) for y in (90, 106, 122) for d in (-1, 1))
    return frame("grain", "#fff8ee", rice + bowl + wheat, "#f1e2c9", 200)

@scene("recession")
def _():
    shops = "".join('<rect x="%s" y="80" width="60" height="120" fill="#cfd6e3"/><path d="M%s 80 h64 l-6 -14 h-52z" fill="#94a3b8"/>' % (x, x - 2) + sign(x + 6, 120, 48, 18, "CLOSED", "#fff", GRAY, 9, False) for x in (10, 170))
    pud = '<rect x="90" y="80" width="60" height="120" fill="#ffe2b8"/><path d="M88 80 h64 l-6 -14 h-52z" fill="%s"/>' % ORANGE + '<path d="M106 130 h28 l-5 -22 h-18z" fill="#ffe08a"/>' + sign(96, 150, 48, 18, "OPEN", GREEN, "#fff", 10, False)
    graph = '<path d="M20 30 L80 40 L140 60 L200 50" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("recession", "#eef0f5", graph + shops + pud, "#cfd6e3", 200)

@scene("remedy")
def _():
    cup = '<path d="M80 110 h70 v60 a12 12 0 0 1 -12 12 h-46 a12 12 0 0 1 -12 -12z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M150 124 q20 0 20 18 q0 18 -20 18" stroke="#c7cbe0" stroke-width="5" fill="none"/><rect x="86" y="116" width="58" height="14" fill="#e8c06a"/>'
    ginger = '<path d="M170 190 c10 -10 26 -6 30 4 c8 -6 20 0 16 10 c-6 10 -40 8 -46 -14z" fill="#d9b06a"/>'
    steam = '<path d="M100 100 q8 -10 0 -20 q-8 -10 0 -20 M126 100 q8 -10 0 -20 q-8 -10 0 -20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("remedy", "#fff8ee", steam + cup + ginger + heart(200, 60, 0.8), "#f1e2c9", 200)

@scene("revise")
def _():
    paper = '<rect x="40" y="30" width="160" height="180" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M58 %s h120" stroke="#dde3ee" stroke-width="5"/>' % y for y in (60, 90, 120, 150))
    marks = '<path d="M58 90 h80" stroke="%s" stroke-width="3"/><path d="M150 86 l10 -16" stroke="%s" stroke-width="3"/>' % (RED, RED) + text(170, 66, "fix", 12, RED, 900) + '<circle cx="110" cy="150" r="18" fill="none" stroke="%s" stroke-width="3"/>' % RED
    pen = '<g transform="translate(200 180) rotate(30)"><rect x="-5" y="-40" width="10" height="44" rx="3" fill="%s"/><path d="M-5 4 l5 10 l5 -10z" fill="%s"/></g>' % (RED, INK)
    return frame("revise", "#f2f6ff", paper + marks + pen)

@scene("rivalry")
def _():
    s1 = '<rect x="10" y="80" width="100" height="120" fill="#ffe2b8"/><path d="M6 80 h108 l-8 -20 h-92z" fill="%s"/>' % RED + text(60, 120, "¥500", 18, RED, 900)
    s2 = '<rect x="130" y="80" width="100" height="120" fill="#e8f4ff"/><path d="M126 80 h108 l-8 -20 h-92z" fill="%s"/>' % BLUE + text(180, 120, "¥490", 18, BLUE, 900)
    zap = '<path d="M112 40 l14 10 l-10 4 l14 10" stroke="%s" stroke-width="4" fill="none"/>' % ORANGE
    p = P(120, 236, 0.45, ORANGE, "love")
    return frame("rivalry", "#fff8ee", s1 + s2 + zap + p, "#f1e2c9", 200)

@scene("vomit")
def _():
    track = '<path d="M0 200 C40 40 80 40 100 140 C120 220 160 220 180 100 C190 40 220 40 240 80" stroke="%s" stroke-width="6" fill="none"/>' % RED
    cart_ = '<rect x="150" y="140" width="40" height="20" rx="4" fill="%s"/>' % YELLOW
    p, h, (hx, hy, hr) = person(170, 150, 0.45, ORANGE, "dizzy", skin="#c9e8b0")
    return frame("vomit", "#f3f9f0", track + p + cart_ + text(60, 200, "×3", 18, RED, 900) + text(200, 30, "urp…", 14, GREEN, 900))

@scene("agenda")
def _():
    board = '<rect x="30" y="20" width="180" height="140" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>' + text(120, 44, "AGENDA", 14, BLUE, 900)
    items = "".join(text(50, 72 + i * 26, "%d." % (i + 1), 13, INK, 900, "start") + '<path d="M72 %s h110" stroke="#dde3ee" stroke-width="5"/>' % (68 + i * 26) for i in range(4))
    lunch = '<rect x="80" y="58" width="40" height="18" rx="3" fill="%s"/>' % BLUE + '<circle cx="150" cy="66" r="12" fill="none" stroke="%s" stroke-width="3"/>' % RED + text(150, 71, "?", 13, RED, 900)
    ppl = "".join(P(x, 240, 0.45, c, "think") for x, c in ((50, ORANGE), (120, GREEN), (190, PINK)))
    return frame("agenda", "#f2f6ff", board + items + lunch + ppl)

@scene("cautious")
def _():
    c = cat(80, 200, 1.2, "#f2a65a")
    bowl = '<path d="M150 196 h60 a30 14 0 0 1 -60 0z" fill="%s"/>' % GREEN + '<circle cx="170" cy="194" r="5" fill="#a8906a"/><circle cx="186" cy="194" r="5" fill="#a8906a"/>'
    sniff = '<path d="M124 150 q6 -4 12 0 q6 4 12 0" stroke="%s" stroke-width="2.5" fill="none"/>' % GRAY + text(180, 160, "?", 18, GRAY, 900)
    vase = '<path d="M200 60 c-12 20 -12 40 0 60 h20 c12 -20 12 -40 0 -60z" fill="%s"/>' % BLUE
    return frame("cautious", "#f6f2ec", vase + c + bowl + sniff, "#e7dccb", 200)

@scene("hatch")
def _():
    nest = '<path d="M40 190 C40 150 200 150 200 190 C200 210 40 210 40 190Z" fill="#a8734a"/>'
    eggs = '<ellipse cx="80" cy="166" rx="18" ry="22" fill="#fff6e6"/>' + '<path d="M106 170 l6 -8 l6 8 l6 -8 l6 8 v14 a14 14 0 0 1 -24 0z" fill="#fff6e6"/>' + bird(120, 150, 0.8, YELLOW) + '<ellipse cx="166" cy="170" rx="18" ry="22" fill="#fff6e6"/><path d="M152 160 l6 4 l4 -6 l6 4" stroke="%s" stroke-width="2" fill="none"/>' % INK
    return frame("hatch", "#fff8ea", nest + eggs + text(120, 60, "peep!", 16, ORANGE, 900), "#f1e4c6", 200)

@scene("retain")
def _():
    t = thermos(80, 130, 1.4)
    steam = '<path d="M74 50 q8 -10 0 -20 q-8 -10 0 -20 M92 50 q8 -10 0 -20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    clk = clock(180, 90, 26, (0.5, -0.1), (0, -0.7)) + text(180, 136, "12h", 16, ORANGE, 900)
    return frame("retain", "#fff6ea", t + steam + clk + text(80, 210, "still HOT", 13, RED, 900), "#f1e4c6", 200)

@scene("surveillance")
def _():
    jar = '<rect x="90" y="120" width="60" height="70" rx="12" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="3"/><rect x="86" y="110" width="68" height="14" rx="4" fill="%s"/>' % RED + cookie(110, 160, 10) + cookie(130, 150, 10)
    cam = lambda x, y, fl: '<g transform="translate(%s %s) scale(%s 1)"><rect x="-20" y="-10" width="36" height="20" rx="4" fill="#3b3f55"/><circle cx="16" cy="0" r="6" fill="%s"/><path d="M-20 0 h-14" stroke="#64748b" stroke-width="4"/></g>' % (x, y, -1 if fl else 1, RED)
    eyes = "".join('<path d="M%s %s L120 150" stroke="%s" stroke-width="1.5" stroke-dasharray="4 4"/>' % (x, y, RED) for x, y in ((50, 50), (190, 50)))
    return frame("surveillance", "#f2f4f8", cam(50, 50, False) + cam(190, 50, True) + eyes + jar, "#dfe3ea", 190)

@scene("terrain")
def _():
    land = '<path d="M0 170 L30 140 L50 160 L80 110 L110 150 L140 120 L170 160 L200 100 L240 140 V240 H0Z" fill="#a8906a"/>' + "".join('<circle cx="%s" cy="%s" r="%s" fill="#8a7a6a"/>' % (x, y, r) for x, y, r in ((40, 180, 8), (120, 190, 10), (190, 180, 7)))
    shop = '<rect x="180" y="190" width="50" height="30" fill="#fff"/>' + text(205, 210, "24h", 10, GREEN, 900)
    bike = '<g transform="translate(110 150) rotate(-20)"><circle cx="-18" cy="0" r="12" fill="none" stroke="%s" stroke-width="4"/><circle cx="18" cy="0" r="12" fill="none" stroke="%s" stroke-width="4"/><path d="M-18 0 L-4 -16 H12 L18 0" stroke="%s" stroke-width="4" fill="none"/></g>' % (INK, INK, ORANGE)
    return frame("terrain", "#eaf4fb", land + bike + shop)

@scene("toll")
def _():
    booth = '<rect x="150" y="70" width="60" height="100" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M146 70 h68 l-10 -16 h-48z" fill="%s"/>' % BLUE + text(180, 110, "¥300", 15, INK, 900)
    bar = '<path d="M150 150 H60" stroke="%s" stroke-width="8" stroke-dasharray="14 10"/>' % RED
    c = car(60, 190, 1, YELLOW)
    road = '<path d="M20 60 C60 40 90 90 60 120" stroke="%s" stroke-width="4" stroke-dasharray="6 6" fill="none"/>' % GRAY + text(46, 40, "¥2000 gas…", 11, GRAY, 900)
    return frame("toll", "#eef0f5", booth + bar + c + road, "#a3acbd", 200)

@scene("breakup")
def _():
    p = P(80, 214, 0.9, BLUE, "sad")
    ice = '<path d="M150 160 h60 l-8 50 h-44z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="168" cy="150" r="16" fill="#ffc2d1"/><circle cx="192" cy="150" r="16" fill="#f3e0a8"/><circle cx="180" cy="132" r="16" fill="#8a5a3b"/>'
    return frame("breakup", "#f2f4f8", heart(80, 50, 1.6, RED, True) + p + ice + text(180, 100, "×3 days", 12, GRAY, 900), "#dfe3ea", 214)

@scene("confidential")
def _():
    folder = '<path d="M30 70 h60 l10 14 h110 v120 h-180z" fill="#e8c06a"/>'
    stamp = '<g transform="translate(120 140) rotate(-12)"><rect x="-80" y="-18" width="160" height="36" rx="4" fill="none" stroke="%s" stroke-width="4"/>' % RED + text(0, 8, "CONFIDENTIAL", 18, RED, 900) + '</g>'
    cake = '<g transform="translate(196 60)"><path d="M-16 8 L16 8 L16 -4 L-16 -10Z" fill="#ffe2b8"/><circle cx="0" cy="-14" r="4" fill="%s"/></g>' % RED
    return frame("confidential", "#f6f2ec", folder + stamp + cake + '<path d="M180 76 l-14 20" stroke="%s" stroke-width="2" stroke-dasharray="3 3"/>' % GRAY)

@scene("corridor")
def _():
    hall = '<path d="M0 240 L80 100 H160 L240 240Z" fill="#e2d6c2"/><path d="M80 100 V20 M160 100 V20" stroke="#c9b89a" stroke-width="3"/>'
    sgn = sign(170, 30, 66, 40, "", "#fff", INK, 10, False) + '<circle cx="203" cy="50" r="14" fill="none" stroke="%s" stroke-width="3"/><path d="M193 40 l20 20" stroke="%s" stroke-width="3"/>' % (RED, RED) + text(203, 54, "run", 8, INK, 900)
    p = P(90, 214, 0.75, ORANGE, "shock", legs=True)
    pr = P(150, 190, 0.6, PURPLE, "angry")
    return frame("corridor", "#f2f2f5", hall + sgn + motion(56, 160, 3, GRAY, -16, 10) + pr + p)

@scene("currency")
def _():
    chocs = "".join('<g transform="translate(%s %s) rotate(%s)"><rect x="-26" y="-14" width="52" height="28" rx="3" fill="#5a3a1f"/><path d="M-8 -14 v28 M8 -14 v28 M-26 0 h52" stroke="#3b2a1f" stroke-width="2"/></g>' % (x, y, r) for x, y, r in ((70, 140, -10), (110, 120, 6), (150, 146, -4)))
    hands = '<path d="M20 200 L80 170" stroke="%s" stroke-width="16" stroke-linecap="round"/><circle cx="84" cy="168" r="10" fill="%s"/><path d="M220 200 L170 180" stroke="%s" stroke-width="16" stroke-linecap="round"/><circle cx="166" cy="178" r="10" fill="%s"/>' % (BLUE, SKIN, ORANGE, SKIN)
    return frame("currency", "#fff8ee", chocs + hands + text(120, 60, "= ¥", 26, GREEN, 900), "#f1e2c9", 210)

@scene("horizontal")
def _():
    desk = '<rect x="20" y="150" width="200" height="10" fill="%s"/>' % BROWN
    p = '<g transform="translate(126 150) rotate(-90)">' + P(0, 0, 0.65, BLUE, "sleep") + '</g>'
    lvl = '<rect x="60" y="40" width="120" height="24" rx="6" fill="%s"/><rect x="106" y="44" width="28" height="16" rx="8" fill="#e8f4ff"/><circle cx="120" cy="52" r="5" fill="%s"/>' % (YELLOW, GREEN)
    return frame("horizontal", "#f2f6ff", lvl + desk + p + zzz(170, 120), "#dbe4f5", 200)

@scene("sweep")
def _():
    p, h, _ = person(80, 214, 0.85, GREEN, "calm", arms=[("R", 40, 40)])
    broom = '<path d="M%s %s L160 200" stroke="%s" stroke-width="5"/><path d="M146 196 h34 l8 18 h-50z" fill="%s"/>' % (f(h["R"][0] - 20), f(h["R"][1] - 30), BROWN, YELLOW)
    leaves = "".join('<ellipse cx="%s" cy="%s" rx="6" ry="3" fill="%s"/>' % (x, y, c) for x, y, c in ((196, 206, ORANGE), (210, 210, RED), (220, 204, YELLOW)))
    return frame("sweep", "#f6f2ec", p + broom + leaves + motion(140, 206, 2, GRAY, -12, 6), "#e7dccb", 214)

@scene("specimen")
def _():
    boxx = '<rect x="30" y="40" width="180" height="150" rx="6" fill="#fff" stroke="%s" stroke-width="8"/>' % BROWN
    beetle = '<g transform="translate(120 115)"><ellipse cx="0" cy="10" rx="30" ry="40" fill="#2f5a3a"/><path d="M0 -30 V50" stroke="#1f3a28" stroke-width="2"/><circle cx="0" cy="-36" r="14" fill="#1f3a28"/><path d="M-30 -10 l-20 -10 M30 -10 l20 -10 M-30 20 l-20 6 M30 20 l20 6 M-26 40 l-16 16 M26 40 l16 16 M-6 -48 l-6 -16 M6 -48 l6 -16" stroke="%s" stroke-width="3"/></g>' % INK
    pin = '<circle cx="120" cy="100" r="4" fill="%s"/>' % RED
    tag = '<rect x="150" y="170" width="50" height="14" fill="#fffbe6"/>'
    return frame("specimen", "#f6f2ec", boxx + beetle + pin + tag)

@scene("publicity")
def _():
    paper = '<rect x="20" y="40" width="200" height="160" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 66, "ZOO NEWS", 16, INK, 900) + '<rect x="40" y="80" width="90" height="100" fill="#e8f4ff"/>' + penguin(85, 170, 1) + "".join('<path d="M142 %s h60" stroke="#dde3ee" stroke-width="5"/>' % y for y in (90, 106, 122, 138, 154))
    flash = '<path d="M200 20 l10 14 l14 -6 l-6 14 l12 10 l-16 2 l-2 16 l-10 -12 l-14 6 l6 -14 l-12 -10 l16 -2z" fill="%s"/>' % YELLOW
    return frame("publicity", "#f2f6ff", paper + flash)

@scene("utility")
def _():
    bills_ = "".join('<g transform="translate(%s 130) rotate(%s)"><rect x="-30" y="-44" width="60" height="88" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (x, r) + ic + text(0, 34, "¥¥", 12, RED, 900) + '</g>' for x, r, ic in ((60, -8, '<path d="M-8 -26 l10 -12 l-4 10 h10 l-12 14 l4 -10z" fill="%s"/>' % YELLOW), (120, 0, '<path d="M0 -36 q-12 14 0 22 q12 -8 0 -22z" fill="#7cc4ff"/>'), (180, 8, flame(0, -14, 0.4))))
    return frame("utility", "#f2f4f8", bills_ + text(120, 40, "×2!", 20, RED, 900), "#dfe3ea", 210)


def frog(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-10" rx="20" ry="12" fill="#5cb85c"/><circle cx="-10" cy="-22" r="7" fill="#5cb85c"/><circle cx="10" cy="-22" r="7" fill="#5cb85c"/><circle cx="-10" cy="-23" r="3" fill="%s"/><circle cx="10" cy="-23" r="3" fill="%s"/><path d="M-8 -8 q8 6 16 0" stroke="%s" stroke-width="2" fill="none"/></g>' % (x, base, s, INK, INK, INK)
def turtle(x, base, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-10" rx="22" ry="14" fill="#6b8f4a"/><path d="M-12 -18 l8 8 l8 -8 l8 8" stroke="#4a6b30" stroke-width="2" fill="none"/><circle cx="26" cy="-10" r="7" fill="#9cc27a"/><circle cx="28" cy="-12" r="1.6" fill="%s"/></g>' % (x, base, s, INK)
def plane(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><path d="M-40 0 C-40 -8 30 -10 40 -2 C44 0 44 4 40 6 C30 10 -40 8 -40 0Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M-6 0 L-20 26 H-10 L10 2Z M-34 -2 L-40 -18 H-32 L-24 -2Z" fill="%s"/></g>' % (x, y, rot, s, BLUE)


@scene("alienate")
def _():
    grp = P(150, 214, 0.6, GREEN, "angry") + P(200, 214, 0.6, PINK, "angry") + P(175, 200, 0.5, PURPLE, "angry")
    p = P(50, 214, 0.75, ORANGE, "smirk")
    pl = plate(60, 120, 0.7) + '<circle cx="50" cy="114" r="3" fill="#d99a52"/>'
    return frame("alienate", "#f6f2ec", grp + p + pl + '<path d="M110 60 V200" stroke="%s" stroke-width="3" stroke-dasharray="6 6"/>' % GRAY + text(176, 90, "…", 22, GRAY, 900), "#e7dccb", 214)

@scene("aquatic")
def _():
    pond = '<ellipse cx="120" cy="160" rx="110" ry="60" fill="#6fb8e8"/><ellipse cx="80" cy="130" rx="20" ry="6" fill="#43a35a"/>'
    return frame("aquatic", "#eaf4e4", pond + frog(80, 130, 1) + turtle(150, 160, 1) + fish(110, 190, 1, ORANGE) + fish(170, 196, 0.8, YELLOW, True) + '<path d="M196 150 v-20 h10 v20" stroke="%s" stroke-width="2" fill="none"/>' % GRAY, "#a9d18e", 230)

@scene("comparable")
def _():
    ck = cookie(60, 110, 34)
    ticket = '<g transform="translate(180 110) rotate(8)"><rect x="-44" y="-26" width="88" height="52" rx="4" fill="%s"/>' % YELLOW + text(0, 6, "WIN!", 18, RED, 900) + '</g>'
    return frame("comparable", "#fff8ee", ck + ticket + text(120, 122, "≈", 30, INK, 900) + star(180, 60, 8) + heart(60, 50, 0.8), "#f1e2c9", 200)

@scene("compile")
def _():
    sheets = "".join('<rect x="%s" y="%s" width="44" height="56" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(%s %s %s)"/>' % (x, y, r, x, y) for x, y, r in ((20, 40, -10), (70, 30, 8), (30, 110, 6)))
    binder = '<rect x="140" y="90" width="80" height="110" rx="6" fill="%s"/><rect x="148" y="98" width="64" height="94" fill="#fff"/>' % BLUE + "".join('<path d="M156 %s h48" stroke="#dde3ee" stroke-width="4"/>' % y for y in (114, 128, 142, 156, 170))
    return frame("compile", "#f2f6ff", sheets + binder + arrow(80, 140, 130, 150, ORANGE, 5), "#dbe4f5", 214)

@scene("descent")
def _():
    pl = plane(120, 90, 1.4, 20)
    path_ = '<path d="M20 30 Q80 50 110 80" stroke="%s" stroke-width="3" stroke-dasharray="6 6" fill="none"/>' % GRAY
    town = "".join('<rect x="%s" y="%s" width="24" height="%s" fill="#94a3b8"/>' % (x, 200 - hh, hh) for x, hh in ((20, 30), (50, 44), (90, 26), (180, 40), (210, 30)))
    return frame("descent", "#e6f0fb", cloud(190, 40, 0.8) + path_ + pl + town + arrow(190, 120, 210, 170, ORANGE, 4) + '<path d="M120 210 H240" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>', "#8892a6", 200)

@scene("errand")
def _():
    p, h, _ = person(80, 214, 0.85, ORANGE, "happy", arms=[("R", 60, 34)])
    bag = '<path d="M%s %s h44 l-4 40 h-36z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0] - 6), f(h["R"][1] - 6))
    cake = '<g transform="translate(%s %s)"><path d="M-14 6 L14 6 L14 -4 L-14 -10Z" fill="#ffe2b8"/><circle cx="0" cy="-14" r="4" fill="%s"/></g>' % (f(h["R"][0] + 16), f(h["R"][1] - 8), RED)
    th = thought(176, 60, 80, 56) + '<rect x="166" y="44" width="20" height="30" rx="3" fill="#fff" stroke="%s" stroke-width="2"/>' % BLUE + text(176, 64, "MILK", 6, BLUE, 900) + cross(196, 48, 0.5)
    return frame("errand", "#fff8ee", p + bag + cake + th, "#f1e2c9", 214)

@scene("grind")
def _():
    grinder = '<path d="M80 100 h80 l-10 100 h-60z" fill="%s"/><rect x="70" y="90" width="100" height="14" rx="4" fill="#7a4f2f"/><path d="M120 90 V60 H170" stroke="%s" stroke-width="6" fill="none"/><circle cx="174" cy="60" r="8" fill="%s"/>' % (BROWN, INK, RED)
    beans = "".join('<ellipse cx="%s" cy="%s" rx="6" ry="4" fill="#5a3a1f"/>' % (x, y) for x, y in ((40, 80), (54, 70), (30, 100)))
    powder = '<path d="M90 210 q30 -14 60 0z" fill="#7a4f2f"/>'
    return frame("grind", "#f6f2ec", beans + grinder + powder + '<path d="M150 40 a26 26 0 1 1 40 20" stroke="%s" stroke-width="3" fill="none"/>' % ORANGE, "#e7dccb", 210)

@scene("outburst")
def _():
    desks = "".join('<rect x="%s" y="170" width="56" height="8" fill="%s"/>' % (x, BROWN) for x in (14, 92, 170))
    kids = P(42, 176, 0.55, BLUE, "shock") + P(198, 176, 0.55, GREEN, "shock")
    p = P(120, 176, 0.65, ORANGE, "happy")
    return frame("outburst", "#f2f4f8", kids + p + desks + text(120, 60, "HAHAHA!", 20, ORANGE, 900) + text(40, 70, "!", 18, RED, 900) + text(200, 70, "!", 18, RED, 900), "#dfe3ea", 200)

@scene("submerge")
def _():
    school = '<rect x="40" y="60" width="160" height="140" fill="#f3e7c9"/><path d="M36 60 h168 l-12 -20 h-144z" fill="%s"/>' % RED + "".join('<rect x="%s" y="80" width="24" height="24" fill="#cfe3f5"/>' % x for x in (60, 108, 156))
    water = '<rect x="0" y="130" width="240" height="110" fill="#6fb8e8" opacity=".85"/><path d="M0 130 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none"/>'
    return frame("submerge", "#9aa6b8", cloud(60, 30, 1, "#64748b") + cloud(180, 30, 1, "#64748b") + school + water + duck(120, 136, 1))

@scene("torture")
def _():
    cup = '<path d="M80 110 h80 l-10 90 h-60z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="76" y="100" width="88" height="14" rx="3" fill="%s"/>' % RED
    clk = clock(196, 60, 24, (0.5, -0.2), (0, -0.7)) + text(196, 104, "3:00", 14, GRAY, 900)
    p = P(40, 214, 0.6, ORANGE, "worried")
    return frame("torture", "#fff8ee", cup + clk + p + sweat(56, 120) + text(120, 160, "…", 22, GRAY, 900), "#f1e2c9", 214)

@scene("acoustic")
def _():
    g = guitar(120, 120, 2, -20)
    notes = text(190, 60, "♪", 26, INK, 900) + text(210, 90, "♫", 22, INK, 900)
    plug = '<path d="M40 200 h30" stroke="%s" stroke-width="5"/>' % GRAY + cross(56, 180, 0.5)
    return frame("acoustic", "#fff6ea", g + notes + plug, "#f1e4c6", 210)

@scene("burden")
def _():
    p = '<g transform="translate(120 214) rotate(8)">' + P(0, 0, 0.85, GREEN, "tired", legs=True) + '</g>'
    load = '<rect x="80" y="50" width="90" height="80" rx="8" fill="#a8734a"/><path d="M80 90 h90" stroke="#7a4f2f" stroke-width="4"/>' + text(125, 100, "100kg", 14, "#fff", 900)
    return frame("burden", "#f6f2ec", load + p + sweat(160, 120) + sweat(80, 130), "#e7dccb", 214)

@scene("cram")
def _():
    lb = '<rect x="40" y="90" width="160" height="90" rx="10" fill="%s"/><rect x="50" y="100" width="140" height="70" rx="6" fill="#fff6ea"/>' % BLUE
    sandw = "".join('<g transform="translate(%s %s) rotate(%s)"><path d="M-20 -10 h40 l-20 26z" fill="#f3d9a6"/><path d="M-16 -6 h32" stroke="#7bc96f" stroke-width="4"/></g>' % (x, y, r) for x, y, r in ((70, 130, 0), (100, 124, 180), (130, 132, 0), (160, 122, 180), (90, 96, 20), (150, 92, -20)))
    lid = '<rect x="40" y="40" width="160" height="16" rx="6" fill="%s" transform="rotate(-10 120 48)"/>' % BLUE
    return frame("cram", "#fff8ee", lb + sandw + lid + text(200, 210, "×6", 18, RED, 900), "#f1e2c9", 200)

@scene("feast")
def _():
    table = '<rect x="10" y="140" width="220" height="14" rx="4" fill="%s"/>' % BROWN
    foods = '<ellipse cx="60" cy="130" rx="34" ry="10" fill="#fff"/><path d="M36 128 C40 104 80 104 84 128Z" fill="#c9862c"/>' + burger(120, 120, 1) + cake_(170, 126, 1.3) + '<circle cx="210" cy="120" r="10" fill="%s"/><circle cx="200" cy="130" r="8" fill="%s"/>' % (RED, GREEN)
    ppl = "".join('<circle cx="%s" cy="190" r="14" fill="%s"/>' % (x, SKIN) + face(x, 190, 0.6, "happy") for x in (50, 100, 150, 200))
    return frame("feast", "#fff8ee", table + foods + ppl + star(30, 40, 8) + star(210, 40, 8), "#f1e2c9", 210)

@scene("generosity")
def _():
    p1, h1, _ = person(70, 214, 0.85, ORANGE, "happy", arms=[("R", -10, 40)])
    half = '<path d="M%s %s a16 16 0 0 1 0 32z" fill="#d99a52"/><circle cx="%s" cy="%s" r="2.5" fill="#7a4f2f"/>' % (f(h1["R"][0] + 4), f(h1["R"][1] - 16), f(h1["R"][0] + 10), f(h1["R"][1] - 4))
    p2 = P(186, 214, 0.75, BLUE, "surprised")
    return frame("generosity", "#fff2f6", p1 + half + p2 + heart(130, 70, 1.1) + text(186, 80, "!?", 16, GRAY, 900), "#f6d9e3", 214)

@scene("projection")
def _():
    axes = '<path d="M30 30 V200 H220" stroke="%s" stroke-width="3" fill="none"/>' % INK
    line = '<path d="M40 60 L100 100 L130 130" stroke="%s" stroke-width="4" fill="none"/><path d="M130 130 L190 196" stroke="%s" stroke-width="4" stroke-dasharray="8 6" fill="none"/>' % (GREEN, RED)
    days = "".join(text(50 + i * 36, 220, d, 11, GRAY, 900) for i, d in enumerate(("MON", "TUE", "WED", "THU")))
    return frame("projection", "#f2f6ff", axes + line + days + coin(60, 50, 0.6) + text(190, 180, "¥0", 13, RED, 900))

@scene("rubbish")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.85, "#f2a0b8", "shock", arms=[("R", 40, 34)])
    robe = '<path d="M%s %s l14 30" stroke="#d6336c" stroke-width="5"/>' % (f(hx - 6), f(hy + hr + 10))
    bag = '<path d="M%s %s h34 l-4 44 h-26z" fill="#3b3f55"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 4))
    neigh = P(30, 214, 0.55, GREEN, "surprised") + P(210, 214, 0.55, BLUE, "surprised") + P(186, 204, 0.45, ORANGE, "surprised")
    return frame("rubbish", "#eef0f5", neigh + p + robe + bag + text(110, 50, "…morning", 13, GRAY, 900), "#d8dce6", 214)

@scene("cater")
def _():
    trays = '<rect x="20" y="150" width="200" height="12" fill="%s"/>' % BROWN + "".join('<ellipse cx="%s" cy="146" rx="28" ry="7" fill="#e2e8f0"/>' % x for x in (50, 120, 190)) + '<circle cx="44" cy="136" r="8" fill="%s"/><circle cx="56" cy="138" r="7" fill="%s"/>' % (RED, GREEN) + cake_(120, 136, 1) + '<rect x="176" y="130" width="28" height="12" rx="4" fill="#e8b85a"/>'
    chef, h, (hx, hy, hr) = person(120, 120, 0.55, "#fff", "smile")
    return frame("cater", "#fff8ee", chef + chef_hat(hx, hy - hr - 2, 0.7) + trays + star(30, 40, 8) + star(210, 40, 8), "#f1e2c9", 200)

@scene("communal")
def _():
    fridge = '<rect x="60" y="20" width="120" height="190" rx="8" fill="#e8f4ff" stroke="#c7cbe0" stroke-width="3"/><path d="M60 90 h120" stroke="#c7cbe0" stroke-width="3"/>'
    labels = "".join('<rect x="%s" y="%s" width="26" height="14" rx="2" fill="%s"/>' % (x, y, c) for x, y, c in ((70, 110, PINK), (100, 120, YELLOW), (140, 108, GREEN), (80, 150, BLUE)))
    empty = '<path d="M140 150 h30 l-5 -20 h-20z" fill="none" stroke="%s" stroke-width="2" stroke-dasharray="3 3"/>' % RED + text(155, 170, "?", 14, RED, 900)
    return frame("communal", "#f2f4f8", fridge + labels + empty + text(120, 60, "SHARED", 14, GRAY, 900) + P(214, 220, 0.4, ORANGE, "angry"), "#dfe3ea", 210)

@scene("cooperative")
def _():
    table = '<rect x="20" y="160" width="200" height="12" fill="#cfd6e3"/>'
    c = cat(110, 162, 1.2, "#f2a65a")
    vet, h, _ = person(200, 214, 0.6, "#e8f4ff", "smile", arms=[("L", -170, 30)])
    therm = '<rect x="140" y="80" width="30" height="8" rx="4" fill="#fff" stroke="%s" stroke-width="2"/>' % GRAY + text(140, 66, "?!", 14, RED, 900)
    return frame("cooperative", "#eef6f5", table + c + vet + therm + check(50, 60, 0.7), "#d3ebe6", 214)

@scene("disregard")
def _():
    bottle = '<rect x="40" y="70" width="40" height="110" rx="8" fill="%s"/><rect x="50" y="56" width="20" height="16" fill="%s"/>' % (RED, INK) + '<path d="M60 100 l14 24 h-28z" fill="%s"/>' % YELLOW + text(60, 122, "!", 14, INK, 900)
    p = P(140, 214, 0.75, ORANGE, "shock", skin="#ffb3a0")
    milk = "".join('<rect x="%s" y="140" width="24" height="44" rx="3" fill="#fff" stroke="%s" stroke-width="2"/>' % (x, BLUE) for x in (190, 214))
    return frame("disregard", "#fff0ea", bottle + p + flame(140, 70, 0.5) + milk, "#f3d6c9", 214)

@scene("freight")
def _():
    rail = '<path d="M0 190 H240 M0 200 H240" stroke="#5b4636" stroke-width="3"/>'
    cars_ = "".join('<rect x="%s" y="140" width="56" height="44" rx="3" fill="%s"/><circle cx="%s" cy="190" r="7" fill="%s"/><circle cx="%s" cy="190" r="7" fill="%s"/>' % (x, c, x + 12, INK, x + 44, INK) for x, c in ((-20, RED), (42, BLUE), (104, GREEN), (166, ORANGE)))
    cross_ = '<path d="M210 120 V60" stroke="%s" stroke-width="4"/><path d="M196 56 l28 16 M196 72 l28 -16" stroke="%s" stroke-width="5"/>' % (GRAY, RED)
    return frame("freight", "#eef0f5", cars_ + rail + cross_ + text(80, 80, "…long", 14, GRAY, 900), "#cfd6e3", 200)

@scene("induce")
def _():
    board = '<rect x="20" y="20" width="200" height="60" rx="4" fill="#2f4a3a"/>' + text(120, 58, "F = …", 18, "#fff", 900)
    kids = "".join(P(x, 214, 0.6, c, "sleep") for x, c in ((40, BLUE), (120, ORANGE), (200, GREEN)))
    return frame("induce", "#f2f2f5", board + kids + zzz(54, 120) + zzz(134, 120) + zzz(214, 120), "#e0e0e8", 214)

@scene("irreversible")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 1.0, BLUE, "shock", hairstyle="bald")
    hair = '<path d="M%s %s C%s %s %s %s %s %s Z" fill="%s"/>' % (f(hx - hr), f(hy - 10), f(hx - hr), f(hy - hr * 1.4), f(hx + hr), f(hy - hr * 1.4), f(hx + hr), f(hy - 10), HAIR) + '<path d="M%s %s h%s" stroke="%s" stroke-width="5"/>' % (f(hx - hr + 6), f(hy - 12), f(hr * 2 - 12), HAIR)
    sc = '<g transform="translate(190 80) rotate(30)"><path d="M0 0 L-30 -6 M0 0 L-30 6" stroke="%s" stroke-width="4"/><circle cx="8" cy="-6" r="6" fill="none" stroke="%s" stroke-width="3"/><circle cx="8" cy="6" r="6" fill="none" stroke="%s" stroke-width="3"/></g>' % (GRAY, ORANGE, ORANGE)
    bits = '<path d="M60 120 l6 -4 M70 130 l4 -6 M160 130 l-4 -6" stroke="%s" stroke-width="2"/>' % HAIR
    return frame("irreversible", "#f2f6ff", p + hair + sc + bits + text(50, 60, "oh no", 14, RED, 900), "#dbe4f5", 214)

@scene("recess")
def _():
    bell = '<g transform="translate(40 50)"><path d="M-18 14 C-18 -14 18 -14 18 14 h4 v6 h-44 v-6z" fill="%s"/><circle cx="0" cy="24" r="4" fill="%s"/></g>' % (YELLOW, BROWN)
    kids = "".join(P(x, 214, 0.55, c, "happy", legs=True) for x, c in ((110, BLUE), (160, ORANGE), (210, GREEN)))
    return frame("recess", "#eaf4e4", sun(200, 40, 14) + bell + motion(90, 150, 3, GRAY, -16, 10) + kids + text(80, 50, "RING!", 14, ORANGE, 900), "#a9d18e", 214)

@scene("ruthless")
def _():
    paper = '<rect x="40" y="30" width="160" height="180" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M60 %s h120" stroke="#dde3ee" stroke-width="5"/>' % y for y in range(60, 200, 24))
    xs = "".join('<path d="M%s %s l14 14 m0 -14 l-14 14" stroke="%s" stroke-width="4"/>' % (x, y, RED) for x, y in ((150, 50), (120, 74), (160, 98), (90, 122), (140, 146), (110, 170)))
    pen = '<g transform="translate(200 190) rotate(30)"><rect x="-5" y="-40" width="10" height="44" rx="3" fill="%s"/></g>' % RED
    return frame("ruthless", "#fff2f2", paper + xs + pen + text(60, 26, "0", 18, RED, 900))

@scene("variable")
def _():
    therm = '<rect x="104" y="30" width="32" height="140" rx="16" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="112" y="80" width="16" height="96" rx="8" fill="%s"/><circle cx="120" cy="184" r="22" fill="%s"/>' % (RED, RED)
    arrows_ = arrow(170, 120, 170, 60, ORANGE, 5) + arrow(190, 60, 190, 120, BLUE, 5)
    x_ = text(60, 110, "x", 40, PURPLE, 900)
    return frame("variable", "#f5f1ff", therm + arrows_ + x_ + text(60, 150, "= ?", 16, PURPLE, 900))

@scene("wholesome")
def _():
    l = plate(70, 150, 0.9) + '<circle cx="56" cy="144" r="10" fill="#fff"/><circle cx="56" cy="144" r="5" fill="%s"/><rect x="70" y="136" width="20" height="10" rx="3" fill="#e8b85a"/><circle cx="90" cy="150" r="6" fill="%s"/>' % (YELLOW, GREEN) + check(70, 90, 0.7)
    r = '<path d="M150 120 h28 v34 a6 6 0 0 1 -6 6 h-16 a6 6 0 0 1 -6 -6z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M186 120 h28 v34 a6 6 0 0 1 -6 6 h-16 a6 6 0 0 1 -6 -6z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + cross(182, 90, 0.7)
    return frame("wholesome", "#f6fbef", l + r + text(182, 190, "coffee ×2", 12, BROWN, 900), "#e1efd2", 200)

@scene("anonymous")
def _():
    note = '<rect x="50" y="50" width="140" height="120" rx="4" fill="#fffbe6" stroke="#e5d9a8" stroke-width="2"/>' + "".join('<path d="M66 %s h108" stroke="#e5d9a8" stroke-width="4"/>' % y for y in (80, 100, 120))
    sig = text(160, 156, "— ???", 14, GRAY, 900)
    sil = '<circle cx="200" cy="200" r="16" fill="#94a3b8"/><path d="M176 240 C176 214 224 214 224 240Z" fill="#94a3b8"/>' + text(200, 206, "?", 16, "#fff", 900)
    return frame("anonymous", "#f2f2f5", note + sig + sil)

@scene("antiquity")
def _():
    vase = '<path d="M90 50 h60 l-6 16 c30 20 30 90 -10 120 h-28 c-40 -30 -40 -100 -10 -120z" fill="#c96a3c"/><path d="M84 110 h72" stroke="%s" stroke-width="6"/><path d="M90 140 l10 -10 l10 10 l10 -10 l10 10 l10 -10 l10 10" stroke="%s" stroke-width="3" fill="none"/>' % (INK, INK)
    crack = '<path d="M140 80 l-6 14 l8 8" stroke="#7a3a1f" stroke-width="2" fill="none"/>'
    stand = '<rect x="70" y="190" width="100" height="20" fill="#e2d6c2"/>'
    return frame("antiquity", "#f6efe2", vase + crack + stand + text(196, 60, "B.C.", 14, BROWN, 900))

@scene("mumble")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, ORANGE, "worried")
    mumb = '<path d="M%s %s q6 -6 12 0 q6 6 12 0 q6 -6 12 0 q6 6 12 0" stroke="%s" stroke-width="3" fill="none"/>' % (f(hx + 24), f(hy + 10), GRAY)
    b = bubble(130, 50, 96, 40, "mm…mmh", "L", 13, "#f2f2f5", GRAY)
    t = P(200, 214, 0.6, PURPLE, "think")
    return frame("mumble", "#f2f6ff", p + mumb + b + t + text(200, 116, "?", 16, PURPLE, 900), "#dbe4f5", 214)

@scene("proportion")
def _():
    phone = '<rect x="60" y="20" width="120" height="200" rx="14" fill="%s"/><rect x="68" y="34" width="104" height="172" rx="4" fill="#fff"/>' % INK
    grid = "".join('<rect x="%s" y="%s" width="30" height="30" rx="3" fill="%s"/>' % (72 + c * 34, 40 + r * 34, (ORANGE if (r * 3 + c) % 9 != 4 else "#cfe3f5")) for r in range(5) for c in range(3))
    icons = "".join('<circle cx="%s" cy="%s" r="7" fill="#fff6c2"/>' % (87 + c * 34, 55 + r * 34) for r in range(5) for c in range(3) if (r * 3 + c) % 9 != 4)
    return frame("proportion", "#fff8ee", phone + grid + icons + text(206, 120, "90%", 14, ORANGE, 900))

@scene("sensation")
def _():
    p = '<g transform="translate(110 200)"><ellipse cx="0" cy="0" rx="50" ry="12" fill="#3b4a7a"/></g>' + P(110, 200, 0.85, BLUE, "worried")
    tingle = "".join('<path d="M%s %s l4 -6 l4 6 l4 -6" stroke="%s" stroke-width="2.5" fill="none"/>' % (x, y, YELLOW) for x, y in ((50, 190), (160, 190), (70, 210), (140, 214)))
    return frame("sensation", "#f6f2ec", p + tingle + text(110, 60, "?!", 20, RED, 900) + clock(200, 60, 16, (0, -0.6), (0.6, 0)), "#e7dccb", 210)

@scene("terminate")
def _():
    scr = '<rect x="20" y="40" width="200" height="130" rx="8" fill="%s"/><rect x="30" y="50" width="180" height="110" fill="#1f2233"/>' % INK + text(120, 104, "ACCOUNT", 16, "#fff", 900) + text(120, 128, "TERMINATED", 18, RED, 900)
    p = P(200, 236, 0.45, ORANGE, "shock")
    return frame("terminate", "#f2f2f5", scr + p + '<rect x="100" y="170" width="40" height="20" fill="%s"/>' % INK)

@scene("creditor")
def _():
    sis, h, _ = person(70, 214, 0.75, PINK, "smirk", arms=[("R", -20, 34)], hairstyle="long")
    note = '<g transform="translate(%s %s)"><rect x="-6" y="-26" width="56" height="40" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0] + 6), f(h["R"][1] - 4)) + text(22, 0, "IOU", 12, INK, 900) + '</g>'
    cookies = cookie(170, 190, 12) + cookie(196, 186, 12) + cookie(184, 166, 12)
    p = P(200, 140, 0.45, ORANGE, "worried")
    return frame("creditor", "#fff2f6", sis + note + cookies + p + text(160, 100, "+ interest", 11, RED, 900), "#f6d9e3", 214)

@scene("facade")
def _():
    front = '<rect x="20" y="40" width="130" height="170" fill="#f3e7c9"/>' + "".join('<rect x="%s" y="60" width="14" height="140" fill="#e2d6b8"/>' % x for x in (34, 66, 98, 130)) + '<path d="M14 40 h142 l-71 -30z" fill="#c9a26b"/>' + star(85, 30, 6)
    back = '<rect x="150" y="80" width="80" height="130" fill="#cfd6e3"/>' + '<g transform="translate(196 200) rotate(14)">' + chair(0, 0, 0.6, GRAY) + '</g>'
    return frame("facade", "#eef0f5", front + back + '<path d="M150 80 V210" stroke="%s" stroke-width="3" stroke-dasharray="6 6"/>' % RED, "#c9c2b6", 210)

@scene("flock")
def _():
    p = P(190, 214, 0.75, ORANGE, "worried", legs=True)
    birds = "".join(pigeon(x, y, 0.7, False) for x, y in ((40, 214), (70, 206), (100, 214), (130, 204), (60, 190), (110, 186)))
    return frame("flock", "#eaf4e4", birds + p + text(80, 120, "coo coo", 14, GRAY, 900), "#a9d18e", 214)

@scene("hail")
def _():
    stones = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % ((i * 53 + 11) % 230, (i * i * 13 + i * 19) % 150 + 40, 5 + i % 4) for i in range(18))
    c = car(120, 200, 1.2, BLUE) + '<path d="M96 186 l6 6 M140 184 l-4 8" stroke="#fff" stroke-width="2"/>'
    return frame("hail", "#94a3b8", cloud(70, 30, 1.2, "#64748b") + cloud(180, 30, 1.2, "#64748b") + stones + c, "#7b8799", 214)

@scene("manipulate")
def _():
    c = cat(80, 60, 0.9, "#f2a65a", "half")
    bar = '<path d="M50 70 H130" stroke="%s" stroke-width="5"/>' % BROWN
    p, h, (hx, hy, hr) = person(120, 214, 0.8, BLUE, "dizzy", arms=[("L", -120, 30), ("R", -60, 30)])
    strings = '<path d="M60 70 L%s %s M100 70 L%s %s M120 70 L%s %s" stroke="%s" stroke-width="1.5"/>' % (f(h["L"][0]), f(h["L"][1]), f(hx), f(hy - hr), f(h["R"][0]), f(h["R"][1]), GRAY)
    bowl = '<path d="M180 196 h40 a20 10 0 0 1 -40 0z" fill="%s"/>' % RED + text(200, 180, "×2", 13, RED, 900)
    return frame("manipulate", "#f5f1ff", bar + c + strings + p + bowl, "#e2dcf5", 214)

@scene("pastime")
def _():
    lt = '<rect x="60" y="80" width="120" height="80" rx="6" fill="#3b3f55"/><rect x="68" y="88" width="104" height="64" fill="#fff"/><path d="M50 160 H190 L180 170 H60Z" fill="#94a3b8"/>' + text(120, 104, "MENU", 11, RED, 900) + burger(98, 130, 0.5) + pizza_slice(140, 132, 0.4, 180)
    p = P(200, 220, 0.5, ORANGE, "love")
    sofa = '<rect x="20" y="180" width="200" height="30" rx="10" fill="%s"/>' % TEAL
    return frame("pastime", "#fff8ee", lt + sofa + p + heart(40, 60, 0.8), "#f1e2c9", 210)

@scene("phonetic")
def _():
    card = '<rect x="20" y="50" width="200" height="110" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>' + text(120, 94, "phonetic", 22, INK, 900) + text(120, 134, "/fəˈnetɪk/", 22, BLUE, 800)
    mouth = '<ellipse cx="200" cy="200" rx="14" ry="10" fill="%s"/>' % INK + '<path d="M170 190 q-10 10 0 20 M160 186 q-14 14 0 28" stroke="%s" stroke-width="3" fill="none"/>' % ORANGE
    return frame("phonetic", "#f2f6ff", card + mouth)

@scene("swamp")
def _():
    sw = '<rect x="0" y="140" width="240" height="100" fill="#5a7a4a"/><ellipse cx="60" cy="170" rx="30" ry="8" fill="#7a9a5a"/><ellipse cx="180" cy="200" rx="34" ry="8" fill="#7a9a5a"/>'
    reeds = "".join('<path d="M%s 150 V110" stroke="#4a6b30" stroke-width="4"/><ellipse cx="%s" cy="110" rx="4" ry="10" fill="%s"/>' % (x, x, BROWN) for x in (20, 30, 210, 222))
    p = P(120, 196, 0.7, ORANGE, "worried")
    mud = '<rect x="80" y="170" width="80" height="40" fill="#5a7a4a"/>'
    return frame("swamp", "#d9e4cf", reeds + p + mud + sw.replace('<rect x="0" y="140" width="240" height="100" fill="#5a7a4a"/>', '') + frog(190, 180, 0.8) + text(60, 60, "shortcut?", 13, GRAY, 900), "#5a7a4a", 170)

@scene("thesis")
def _():
    stack = "".join('<rect x="%s" y="%s" width="120" height="12" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/>' % (60 + (i % 2) * 3, 200 - i * 10) for i in range(10))
    c = cat(120, 104, 1, "#f2a65a", "half")
    return frame("thesis", "#f5f1ff", stack + c + text(196, 60, "300p", 14, PURPLE, 900) + zzz(150, 60), "#e2dcf5", 210)


def hamster(x, base, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, base, -s if flip else s, s)
    return '<g transform="%s"><ellipse cx="0" cy="-12" rx="16" ry="12" fill="#e8b885"/><ellipse cx="2" cy="-8" rx="9" ry="6" fill="#fff6ea"/><circle cx="-8" cy="-22" r="4" fill="#e8b885"/><circle cx="8" cy="-22" r="4" fill="#e8b885"/><circle cx="8" cy="-14" r="2" fill="%s"/><circle cx="14" cy="-11" r="1.6" fill="#ff8fb1"/></g>' % (t, INK)
def lantern(x, y, c=RED):
    return '<g transform="translate(%s %s)"><ellipse cx="0" cy="0" rx="12" ry="16" fill="%s"/><rect x="-6" y="-20" width="12" height="5" fill="%s"/><rect x="-6" y="15" width="12" height="5" fill="%s"/><ellipse cx="0" cy="0" rx="6" ry="10" fill="#ffe08a" opacity=".6"/></g>' % (x, y, c, INK, INK)


@scene("beckon")
def _():
    cart = '<rect x="140" y="150" width="90" height="10" fill="%s"/><rect x="140" y="110" width="90" height="10" fill="%s"/><path d="M146 160 v40 M224 160 v40" stroke="%s" stroke-width="4"/>' % (GRAY, GRAY, GRAY) + cake_(160, 102, 0.8) + cake_(204, 102, 0.8) + cone(184, 130, 0.6)
    w, h, _ = person(110, 214, 0.75, "#fff", "smile", arms=[("R", -60, 26)])
    tie = '<path d="M110 160 l-4 6 l4 16 l4 -16z" fill="%s"/>' % INK
    p = P(30, 214, 0.6, ORANGE, "love")
    return frame("beckon", "#fff8ee", cart + w + tie + p + '<path d="M%s %s q8 -6 0 -12" stroke="%s" stroke-width="2.5" fill="none"/>' % (f(h["R"][0] + 10), f(h["R"][1]), GRAY), "#f1e2c9", 214)

@scene("deadlock")
def _():
    p1 = P(50, 214, 0.75, ORANGE, "angry", arms=[("L", -10, 20), ("R", 170, 20)])
    p2 = P(190, 214, 0.75, BLUE, "angry", arms=[("L", -10, 20), ("R", 170, 20)])
    b1 = bubble(10, 40, 80, 50, "", "R") + '<rect x="30" y="58" width="40" height="14" rx="6" fill="#fff"/><rect x="30" y="54" width="40" height="8" rx="3" fill="#ff8a65"/>'
    b2 = bubble(150, 40, 80, 50, "", "L") + '<path d="M170 66 h40 a20 12 0 0 1 -40 0z" fill="%s"/><path d="M176 64 q4 -10 8 0 q4 -10 8 0 q4 -10 8 0" stroke="#f3d27a" stroke-width="3" fill="none"/>' % RED
    lock = '<rect x="104" y="130" width="32" height="26" rx="4" fill="%s"/><path d="M110 130 v-8 a10 10 0 0 1 20 0 v8" stroke="%s" stroke-width="4" fill="none"/>' % (GRAY, GRAY)
    return frame("deadlock", "#f2f4f8", b1 + b2 + p1 + p2 + lock, "#dfe3ea", 214)

@scene("devious")
def _():
    p = P(70, 214, 0.9, ORANGE, "smirk", arms=[("R", -60, 30)])
    cakes = cake_(170, 120, 1.6) + cake_(200, 170, 1.6) + text(185, 70, "×2", 18, RED, 900)
    cal = calendar(180, 210, 0.5, False)
    return frame("devious", "#fff8ee", p + cakes + text(60, 70, "heh heh", 14, PURPLE, 900), "#f1e2c9", 214)

@scene("downplay")
def _():
    c1 = car(80, 180, 1.2, RED)
    c2 = car(170, 180, 1.2, BLUE, flip=True)
    dent = '<path d="M118 168 l6 6 l-4 6" stroke="#fff" stroke-width="3" fill="none"/>' + star(124, 150, 8)
    b = bubble(40, 40, 160, 44, "just a little kiss", "L", 13)
    return frame("downplay", "#eef0f5", c1 + c2 + dent + b, "#a3acbd", 200)

@scene("erratic")
def _():
    wifi = "".join('<path d="M%s %s a%s %s 0 0 1 %s 0" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round" opacity="%s"/>' % (120 - r, 110, r, r, 2 * r, BLUE, o) for r, o in ((60, .25), (40, .5), (20, 1))) + '<circle cx="120" cy="114" r="7" fill="%s"/>' % BLUE
    line = '<path d="M20 190 L50 160 L70 200 L100 150 L120 190 L140 170 L160 210 L190 140 L220 190" stroke="%s" stroke-width="4" fill="none"/>' % ORANGE
    return frame("erratic", "#f2f6ff", wifi + line + text(196, 60, "?!", 18, RED, 900))

@scene("inanimate")
def _():
    copier = '<rect x="130" y="90" width="90" height="110" rx="6" fill="#cfd6e3"/><rect x="138" y="78" width="74" height="14" rx="3" fill="#94a3b8"/><rect x="150" y="110" width="50" height="20" fill="#2c3157"/>' + text(175, 125, "ERR", 10, RED, 900)
    p = P(60, 214, 0.85, PURPLE, "angry", arms=[("R", -20, 40)])
    b = bubble(60, 30, 110, 40, "Why?!", "L", 15)
    return frame("inanimate", "#f2f4f8", copier + p + b + text(176, 70, "…", 20, GRAY, 900), "#dfe3ea", 210)

@scene("incessant")
def _():
    d = dog(80, 206, 1.3, BROWN)
    woofs = "".join(text(x, y, "WOOF", s, RED, 900) for x, y, s in ((150, 50, 16), (190, 80, 13), (140, 100, 14), (200, 130, 12), (160, 150, 15), (110, 60, 12)))
    clk = clock(40, 50, 16, (0, -0.6), (0.6, 0))
    return frame("incessant", "#f6f2ec", d + woofs + clk, "#e7dccb", 206)

@scene("lofty")
def _():
    mt = '<path d="M20 220 L120 30 L220 220Z" fill="#8fa3b8"/><path d="M96 76 L120 30 L144 76 L132 70 L120 80 L108 70Z" fill="#fff"/>'
    flag = '<path d="M120 30 V4" stroke="%s" stroke-width="3"/><path d="M122 4 h22 l-6 7 l6 7 h-22z" fill="%s"/>' % (INK, RED)
    p = P(50, 230, 0.45, ORANGE, "proud", arms=[("R", -50, 26)])
    return frame("lofty", "#e6f0fb", mt + flag + p + star(190, 40, 8) + cloud(190, 100, 0.6))

@scene("quaint")
def _():
    inn = '<path d="M40 200 V110 L120 60 L200 110 V200Z" fill="#f3e0c0"/><path d="M30 114 L120 56 L210 114" stroke="#7a4f2f" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M60 110 V200 M180 110 V200 M40 140 H200" stroke="#7a4f2f" stroke-width="5"/><rect x="104" y="150" width="32" height="50" fill="%s"/>' % BROWN + '<rect x="70" y="120" width="22" height="22" fill="#ffe08a"/><rect x="148" y="120" width="22" height="22" fill="#ffe08a"/>' + lantern(150, 160, RED)
    return frame("quaint", "#eaf4e4", inn + tree(20, 210, 0.6) + tree(220, 210, 0.6) + '<path d="M90 40 q4 -10 0 -20 q-4 -10 0 -16" stroke="%s" stroke-width="3" fill="none"/>' % GRAY, "#a9d18e", 200)

@scene("subtract")
def _():
    paper = '<rect x="50" y="20" width="140" height="200" rx="4" fill="#fffbe6" stroke="#e5d9a8" stroke-width="2"/>' + text(120, 46, "LIST", 14, INK, 900)
    items = "".join(text(70, 76 + i * 26, w, 13, INK, 800, "start") + ('<path d="M66 %s h110" stroke="%s" stroke-width="3"/>' % (72 + i * 26, RED) if w != "toothpaste" else "") for i, w in enumerate(("chips", "cookies", "pudding", "candy", "toothpaste", "cake")))
    return frame("subtract", "#f2f2f5", paper + items + check(200, 180, 0.6))

@scene("breakout")
def _():
    cage = '<rect x="20" y="70" width="110" height="110" rx="6" fill="none" stroke="%s" stroke-width="4"/>' % GRAY + "".join('<path d="M%s 70 V180" stroke="%s" stroke-width="3"/>' % (x, GRAY) for x in (40, 60, 80, 100)) + '<path d="M120 70 V180" stroke="#f2f6ff" stroke-width="6"/>'
    hams = hamster(150, 200, 1) + hamster(190, 196, 1) + hamster(220, 206, 0.9)
    return frame("breakout", "#f2f6ff", cage + hams + motion(140, 186, 3, GRAY, -14, 6) + text(190, 70, "FREE!", 16, ORANGE, 900), "#dbe4f5", 206)

@scene("envious")
def _():
    lb = '<rect x="90" y="120" width="70" height="44" rx="8" fill="%s"/><rect x="96" y="126" width="58" height="32" rx="4" fill="#fff6ea"/><circle cx="112" cy="142" r="8" fill="%s"/><rect x="126" y="134" width="22" height="14" rx="3" fill="#a0522d"/>' % (BLUE, RED)
    p = P(124, 236, 0.5, ORANGE, "happy")
    others = P(30, 214, 0.6, GREEN, "love") + P(210, 214, 0.6, PINK, "love")
    return frame("envious", "#fff8ee", others + lb + p + text(124, 90, "3 days old", 11, GRAY, 900) + star(124, 108, 6), "#f1e2c9", 214)

@scene("garment")
def _():
    big = '<path d="M30 60 l20 -12 h30 l20 12 l-10 18 l-8 -6 v70 h-44 v-70 l-8 6z" fill="%s"/>' % PINK
    small = '<path d="M160 120 l10 -6 h16 l10 6 l-5 9 l-4 -3 v34 h-24 v-34 l-4 3z" fill="%s"/>' % PINK
    tag = '<rect x="80" y="170" width="80" height="40" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M96 196 q12 -16 24 0z" fill="none" stroke="%s" stroke-width="3"/><path d="M110 178 v8" stroke="%s" stroke-width="3"/>' % (BLUE, BLUE) + text(140, 196, "hand", 9, BLUE, 900)
    return frame("garment", "#f5f2fb", big + arrow(110, 110, 150, 130, GRAY, 4) + small + tag + text(196, 100, "!?", 16, RED, 900))

@scene("inheritance")
def _():
    scope = '<g transform="translate(70 120)"><rect x="-10" y="-40" width="80" height="22" rx="8" fill="%s" transform="rotate(-30)"/><path d="M10 -10 L-20 70 M10 -10 L40 70 M10 -10 V70" stroke="%s" stroke-width="4"/></g>' % (BLUE, INK)
    ch = '<rect x="140" y="110" width="80" height="60" rx="14" fill="%s"/><rect x="140" y="70" width="80" height="50" rx="14" fill="#a50e3e"/><rect x="150" y="170" width="8" height="30" fill="%s"/><rect x="202" y="170" width="8" height="30" fill="%s"/>' % (RED, INK, INK)
    return frame("inheritance", "#2c3157", star(40, 30, 6) + star(120, 20, 8) + star(200, 40, 5) + scope + ch + coin(120, 200, 0.6), "#3b4270", 206)

@scene("ominous")
def _():
    clouds = cloud(60, 40, 1.4, "#3b3f55") + cloud(170, 50, 1.4, "#2c3157")
    bolt = '<path d="M120 70 l-14 30 h16 l-12 30" stroke="%s" stroke-width="5" fill="none"/>' % YELLOW
    kids = "".join(P(x, 214, 0.55, c, "scared") for x, c in ((40, BLUE), (120, ORANGE), (200, GREEN)))
    return frame("ominous", "#6b7280", clouds + bolt + kids + text(120, 160, "…", 22, "#fff", 900), "#4b5563", 214)

@scene("pinch")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 1.1, ORANGE, "sleep", arms=[("L", -50, 30), ("R", -130, 30)])
    cheeks = '<ellipse cx="%s" cy="%s" rx="8" ry="5" fill="#ff8fb1"/><ellipse cx="%s" cy="%s" rx="8" ry="5" fill="#ff8fb1"/>' % (f(hx - 16), f(hy + 8), f(hx + 16), f(hy + 8))
    return frame("pinch", "#fff2f6", p + cheeks + text(196, 60, "wake up!", 13, RED, 900) + '<circle cx="%s" cy="%s" r="7" fill="%s"/><circle cx="%s" cy="%s" r="7" fill="%s"/>' % (f(hx - 20), f(hy + 8), SKIN, f(hx + 20), f(hy + 8), SKIN), "#f6d9e3", 214)

@scene("slam")
def _():
    door = '<rect x="80" y="30" width="100" height="180" fill="%s"/><circle cx="164" cy="120" r="6" fill="%s"/>' % (BROWN, YELLOW)
    lines = '<path d="M60 40 l-20 -10 M60 120 h-30 M60 200 l-20 10 M200 40 l20 -10 M200 120 h30 M200 200 l20 10" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % RED
    return frame("slam", "#f6f2ec", door + lines + text(130, 24, "BANG!", 20, RED, 900), "#e7dccb", 210)

@scene("solitude")
def _():
    desks = "".join('<rect x="%s" y="%s" width="40" height="8" fill="%s"/>' % (x, y, BROWN) for x in (20, 100, 180) for y in (120, 180))
    p = P(120, 186, 0.6, PURPLE, "calm")
    win = '<rect x="160" y="20" width="60" height="60" fill="#fff3c2" stroke="#c9b89a" stroke-width="4"/>'
    return frame("solitude", "#f2f0ea", win + '<path d="M160 80 L100 190 L220 190 L220 80Z" fill="#fff6c2" opacity=".35"/>' + desks + p + '<path d="M70 110 q4 -6 0 -12" stroke="%s" stroke-width="2" fill="none"/>' % GRAY, "#e3ddd0", 200)

@scene("upcoming")
def _():
    cal = calendar(70, 90, 1.6, False) + '<circle cx="84" cy="104" r="10" fill="none" stroke="%s" stroke-width="3"/>' % RED + text(70, 160, "EXAM", 14, RED, 900)
    pens = "".join('<rect x="%s" y="130" width="10" height="60" rx="3" fill="%s" transform="rotate(%s %s 160)"/>' % (x, c, r, x) for x, c, r in ((160, BLUE, -10), (180, RED, 0), (200, GREEN, 10)))
    return frame("upcoming", "#f2f6ff", cal + pens + arrow(130, 60, 100, 80, ORANGE, 4) + text(180, 120, "NEW!", 12, ORANGE, 900), "#dbe4f5", 200)

@scene("backlog")
def _():
    stacks = "".join('<rect x="%s" y="%s" width="60" height="10" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="1.5"/>' % (x + (i % 2) * 3, 200 - i * 10) for x, n in ((20, 14), (90, 18), (160, 12)) for i in range(n))
    p = P(200, 236, 0.4, PURPLE, "tired")
    return frame("backlog", "#f2f2f5", stacks + zzz(196, 120) + text(120, 20, "200", 16, RED, 900), "#e0e0e8", 210)

@scene("bow")
def _():
    piano = '<rect x="20" y="120" width="90" height="70" rx="6" fill="%s"/><rect x="24" y="124" width="82" height="16" fill="#fff"/>' % INK + "".join('<rect x="%s" y="124" width="5" height="10" fill="%s"/>' % (x, INK) for x in range(30, 104, 10))
    p = '<g transform="translate(170 214)"><g transform="rotate(30 0 -40)">' + P(0, 0, 0.8, "#2c3157", "calm") + '</g></g>'
    return frame("bow", "#2c3157", '<rect x="0" y="0" width="240" height="210" fill="#3b3f6e"/>' + '<path d="M170 0 L120 210 H230Z" fill="#fff6c2" opacity=".2"/>' + piano + p + text(60, 50, "clap clap", 14, YELLOW, 900), "#a50e3e", 210)

@scene("conscience")
def _():
    pl = plate(120, 190, 1) + '<circle cx="110" cy="186" r="3" fill="#ffe2b8"/><circle cx="130" cy="188" r="3" fill="#ffe2b8"/>'
    p, h, (hx, hy, hr) = person(120, 176, 0.75, ORANGE, "worried")
    angel = '<circle cx="60" cy="60" r="16" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="60" cy="40" rx="14" ry="4" fill="none" stroke="%s" stroke-width="3"/>' % YELLOW + face(60, 60, 0.6, "sad") + '<path d="M40 64 l-16 -6 l6 14z M80 64 l16 -6 l-6 14z" fill="#fff" stroke="#c7cbe0"/>'
    return frame("conscience", "#fff8ee", angel + p + pl + text(110, 40, "…now?", 13, GRAY, 900), "#f1e2c9", 200)

@scene("discord")
def _():
    bed = '<rect x="60" y="150" width="120" height="40" rx="8" fill="#cfe3f5"/><rect x="60" y="190" width="120" height="10" fill="#7a4f2f"/>'
    c = cat(120, 160, 0.8, "#f2a65a", "half")
    p1 = P(30, 214, 0.65, BLUE, "angry", arms=[("R", -20, 30)])
    p2 = P(210, 214, 0.65, PINK, "angry", arms=[("L", -160, 30)])
    return frame("discord", "#f2f6ff", bed + c + p1 + p2 + '<path d="M90 60 l10 -16 l10 16 l10 -16 l10 16 l10 -16" stroke="%s" stroke-width="4" fill="none"/>' % RED, "#dbe4f5", 214)

@scene("droop")
def _():
    sill = '<rect x="10" y="100" width="220" height="8" fill="%s"/>' % BROWN
    fl = pot(50, 100, 0.6) + flower_(50, 80, 0.6, PINK, 40) + pot(190, 100, 0.6) + flower_(190, 80, 0.6, YELLOW, -40)
    kids = "".join('<g transform="translate(%s 214) rotate(%s)">' % (x, r) + P(0, 0, 0.5, c, "tired") + '</g>' for x, c, r in ((60, BLUE, 10), (120, ORANGE, -8), (180, GREEN, 12)))
    return frame("droop", "#f6f2ec", sill + fl + kids, "#e7dccb", 214)

@scene("extinguish")
def _():
    ck = '<rect x="40" y="150" width="100" height="50" rx="6" fill="#ffe2b8"/><rect x="40" y="144" width="100" height="12" rx="4" fill="#fff"/>' + "".join('<rect x="%s" y="124" width="5" height="22" fill="%s"/>' % (x, c) for x, c in ((60, PINK), (86, BLUE), (112, GREEN)))
    ext = '<g transform="translate(190 120) rotate(-20)"><rect x="-16" y="-30" width="32" height="70" rx="8" fill="%s"/><path d="M0 -30 v-10 h-30" stroke="%s" stroke-width="5" fill="none"/></g>' % (RED, INK)
    foam = "".join('<circle cx="%s" cy="%s" r="%s" fill="#fff"/>' % (x, y, r) for x, y, r in ((80, 120, 16), (100, 110, 14), (60, 116, 12), (120, 116, 12), (140, 96, 10)))
    return frame("extinguish", "#fff0ea", ck + foam + ext + text(60, 50, "pshhh", 14, GRAY, 900), "#f3d6c9", 200)

@scene("numb")
def _():
    hand = '<path d="M60 220 L100 150" stroke="%s" stroke-width="22" stroke-linecap="round"/><circle cx="108" cy="136" r="22" fill="#cfe3f5"/>' % BLUE + "".join('<path d="M%s %s l%s -26" stroke="#cfe3f5" stroke-width="9" stroke-linecap="round"/>' % (x, y, dx) for x, y, dx in ((96, 120, -6), (106, 116, 0), (116, 118, 6), (124, 126, 12)))
    snow = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % ((i * 47 + 9) % 230, (i * 31 + 5) % 110) for i in range(14))
    return frame("numb", "#b8d4ea", snow + hand + '<path d="M150 120 l4 -6 l4 6 l4 -6" stroke="%s" stroke-width="2" fill="none"/>' % INK + text(180, 160, "brrr", 16, BLUE, 900), "#e8f4ff", 210)

@scene("revitalize")
def _():
    lanterns = '<path d="M0 50 Q120 80 240 50" stroke="%s" stroke-width="2" fill="none"/>' % INK + "".join(lantern(x, y, c) for x, y, c in ((40, 76, RED), (100, 86, ORANGE), (160, 86, RED), (210, 74, ORANGE)))
    stalls = "".join('<rect x="%s" y="140" width="60" height="70" fill="#fff6ea"/><path d="M%s 140 h64 l-6 -16 h-52z" fill="%s"/>' % (x, x - 2, c) for x, c in ((20, RED), (90, YELLOW), (160, GREEN)))
    crowd = "".join('<circle cx="%s" cy="212" r="10" fill="%s"/>' % (x, SKIN) for x in (40, 80, 130, 170, 210))
    return frame("revitalize", "#2c3157", lanterns + stalls + crowd + star(120, 20, 6), "#3b4270", 214)

@scene("scam")
def _():
    pb = pill_bottle(80, 120, 1.8) + text(80, 128, "MIRACLE", 7, RED, 900)
    stamp = '<g transform="translate(160 160) rotate(-14)"><rect x="-44" y="-18" width="88" height="36" rx="4" fill="none" stroke="%s" stroke-width="4"/>' % RED + text(0, 8, "SCAM", 20, RED, 900) + '</g>'
    return frame("scam", "#f4f6fb", pb + stamp + star(150, 60, 8) + star(190, 90, 6) + text(180, 40, "100%!!", 14, ORANGE, 900))

@scene("synthesize")
def _():
    s_ = sun(40, 40, 18)
    leaf = '<path d="M120 200 V120" stroke="#2f9e57" stroke-width="6"/><path d="M120 140 C80 140 70 100 90 80 C110 100 120 120 120 140Z M120 120 C160 120 170 80 150 60 C130 80 120 100 120 120Z" fill="#43c46b"/>'
    ins = text(200, 110, "CO₂", 14, GRAY, 900) + '<path d="M200 200 q-6 -10 0 -14 q6 4 0 14z" fill="#7cc4ff"/>' + text(200, 220, "H₂O", 12, BLUE, 900)
    sugar = '<rect x="40" y="160" width="26" height="26" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + arrow(90, 170, 74, 172, ORANGE, 3)
    return frame("synthesize", "#eef7ea", s_ + leaf + ins + sugar + arrow(60, 60, 96, 96, YELLOW, 3), "#cfe3c4", 210)

@scene("utterance")
def _():
    baby = '<circle cx="80" cy="150" r="30" fill="%s"/>' % SKIN + face(80, 150, 1.1, "happy") + '<path d="M80 120 q6 -10 0 -12" stroke="%s" stroke-width="3" fill="none"/>' % HAIR + '<path d="M50 230 C50 190 110 190 110 230Z" fill="#ffc2d1"/>'
    b = bubble(110, 40, 120, 54, "", "L") + chips(170, 66, 0.5, RED)
    return frame("utterance", "#fff2f6", baby + b + text(150, 120, "“chips!”", 14, RED, 900))

@scene("boundless")
def _():
    d = dog(70, 200, 1, "#e8c08a")
    loop = '<path d="M120 120 C90 70 30 70 30 120 C30 170 90 170 120 120 C150 70 210 70 210 120 C210 170 150 170 120 120Z" stroke="%s" stroke-width="3" stroke-dasharray="8 6" fill="none"/>' % ORANGE
    p = '<g transform="translate(190 214) rotate(-80)">' + P(0, 0, 0.45, BLUE, "tired") + '</g>'
    return frame("boundless", "#fff8ee", loop + d + p + motion(40, 180, 3, GRAY, -12, 8) + star(120, 120, 10), "#f1e2c9", 214)

@scene("dissolve")
def _():
    cup = '<path d="M60 90 h110 v80 a14 14 0 0 1 -14 14 h-82 a14 14 0 0 1 -14 -14z" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="66" y="100" width="98" height="20" fill="#c9862c"/>'
    cube = '<rect x="100" y="40" width="28" height="28" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + arrow(114, 72, 114, 96, GRAY, 3)
    sparkle = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % (x, y) for x, y in ((90, 110), (110, 106), (140, 112)))
    steam = '<path d="M80 80 q8 -10 0 -20 M150 80 q8 -10 0 -20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("dissolve", "#fff8ee", steam + cup + sparkle + cube, "#f1e2c9", 200)

@scene("fumigate")
def _():
    lib = '<rect x="30" y="50" width="180" height="150" fill="#d9cbb5"/>' + text(120, 74, "LIBRARY", 13, BROWN, 900) + '<rect x="100" y="120" width="40" height="80" fill="%s"/>' % BROWN
    fog = cloud(70, 120, 1, "#cfe3c4") + cloud(170, 130, 1, "#cfe3c4") + cloud(120, 100, 0.8, "#cfe3c4")
    s_ = sign(50, 160, 140, 30, "CLOSED 1 WEEK", RED, "#fff", 12, False)
    bugs = "".join(ant(x, y, 1, r) + '<path d="M%s %s l6 6 m0 -6 l-6 6" stroke="%s" stroke-width="2"/>' % (x - 3, y - 12, RED) for x, y, r in ((40, 220, 0), (200, 216, 30)))
    return frame("fumigate", "#eef4ec", lib + fog + s_ + bugs, "#d8e4cf", 210)

@scene("majestic")
def _():
    mts = '<path d="M0 200 L80 60 L150 170 L190 90 L240 200Z" fill="#7b8fb0"/><path d="M62 92 L80 60 L98 92 L88 86 L80 96 L72 86Z M178 112 L190 90 L202 112Z" fill="#fff"/>'
    p, h, (hx, hy, hr) = person(150, 230, 0.7, ORANGE, "happy", arms=[("R", -70, 34)])
    phone = '<rect x="%s" y="%s" width="16" height="24" rx="3" fill="%s"/>' % (f(h["R"][0] - 8), f(h["R"][1] - 26), INK)
    return frame("majestic", "#ffd9a8", sun(200, 50, 20) + mts + p + phone)

@scene("meditate")
def _():
    p, h, (hx, hy, hr) = person(120, 180, 0.9, TEAL, "sleep", arms=[("L", 120, 30), ("R", 60, 30)])
    legs = '<ellipse cx="120" cy="190" rx="50" ry="14" fill="#1a8f86"/>'
    clk = clock(200, 50, 16, (0.5, 0), (0, -0.7)) + text(200, 84, "+2h", 12, RED, 900)
    return frame("meditate", "#eef7f5", legs + p + clk + zzz(150, 80), "#d3ebe6", 204)

@scene("rebound")
def _():
    path_ = '<path d="M30 40 Q60 200 90 200 Q120 200 150 100 Q180 200 200 200 Q220 200 230 150" stroke="%s" stroke-width="3" stroke-dasharray="6 6" fill="none"/>' % GRAY
    ball = '<circle cx="150" cy="96" r="18" fill="%s"/><path d="M134 90 q16 10 32 0" stroke="#fff" stroke-width="3" fill="none"/>' % ORANGE
    return frame("rebound", "#f2f6ff", path_ + ball + arrow(150, 150, 150, 120, GREEN, 4) + '<ellipse cx="90" cy="206" rx="20" ry="4" fill="#c7cbe0"/>', "#dbe4f5", 210)

@scene("repel")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.85, GREEN, "smile", arms=[("R", -30, 34)])
    spr = '<rect x="%s" y="%s" width="16" height="30" rx="4" fill="%s"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 26), BLUE)
    mist = '<path d="M%s %s L210 50 L210 140Z" fill="#dbeafe" opacity=".7"/>' % (f(h["R"][0] + 12), f(h["R"][1] - 16))
    mozz = mosquito(196, 60, 1.6) + mosquito(220, 110, 1.4) + motion(212, 60, 2, GRAY, 14, 6)
    return frame("repel", "#f2f8ef", mist + p + spr + mozz, "#d8ecd0", 214)

@scene("shove")
def _():
    train = '<rect x="140" y="40" width="100" height="170" fill="%s"/><rect x="150" y="60" width="50" height="150" fill="#e8f4ff"/>' % BLUE
    crowd = "".join(P(x, 214, 0.55, c, k, arms=[("R", -10, 24)]) for x, c, k in ((40, ORANGE, "angry"), (80, PINK, "worried"), (120, GREEN, "shock"), (160, PURPLE, "scared")))
    return frame("shove", "#f2f4f8", train + crowd + motion(30, 150, 3, GRAY, -12, 10) + text(80, 60, "push!", 14, RED, 900), "#dfe3ea", 214)

@scene("sly")
def _():
    p = P(70, 214, 0.9, ORANGE, "smirk")
    shelf = '<rect x="130" y="110" width="100" height="8" fill="%s"/>' % BROWN
    boxx = '<rect x="150" y="70" width="60" height="40" rx="3" fill="#d6a56f"/>' + text(180, 96, "COOKIES", 9, "#7a4f2f", 900) + text(180, 60, "empty", 11, GRAY, 900)
    crumbs = "".join('<circle cx="%s" cy="%s" r="2.5" fill="#d99a52"/>' % (x, y) for x, y in ((80, 170), (90, 176), (70, 180)))
    return frame("sly", "#fff8ee", shelf + boxx + p + crumbs, "#f1e2c9", 214)

@scene("swap")
def _():
    carrot = '<g transform="translate(60 100) rotate(30)"><path d="M0 -24 L10 24 L-10 24Z" fill="%s" transform="rotate(180)"/><path d="M-4 -26 l4 -12 l4 12" stroke="%s" stroke-width="3" fill="none"/></g>' % (ORANGE, GREEN)
    chicken = '<g transform="translate(180 100)"><ellipse rx="26" ry="20" fill="#c9862c"/><path d="M14 10 l16 14" stroke="#fff6ea" stroke-width="6" stroke-linecap="round"/></g>'
    arrows_ = arrow(90, 80, 150, 80, GRAY, 4) + arrow(150, 120, 90, 120, GRAY, 4)
    return frame("swap", "#fff8ee", carrot + chicken + arrows_)

@scene("upscale")
def _():
    rest = '<rect x="0" y="0" width="240" height="200" fill="#3b2a4a"/>' + '<path d="M120 0 v20" stroke="%s" stroke-width="2"/><path d="M96 20 h48 l-10 20 h-28z" fill="%s"/>' % (GRAY, YELLOW)
    p, h, (hx, hy, hr) = person(80, 214, 0.8, ORANGE, "worried", legs=True)
    sand = '<path d="M64 210 h14 M86 210 h14" stroke="%s" stroke-width="4"/>' % BROWN
    waiter, h2, _ = person(180, 214, 0.75, INK, "calm", arms=[("L", -170, 30)])
    jacket = '<path d="M%s %s l-14 -6 h-24 l-6 30 h40z" fill="#2c3157"/>' % (f(h2["L"][0] + 10), f(h2["L"][1] + 4))
    return frame("upscale", "#3b2a4a", rest + star(40, 40, 5) + star(200, 50, 5) + p + sand + waiter + jacket, "#a50e3e", 210)

@scene("ensue")
def _():
    tray = '<g transform="translate(60 150) rotate(-30)"><rect x="-30" y="-4" width="60" height="8" rx="3" fill="%s"/></g>' % GRAY
    balls = "".join('<circle cx="%s" cy="%s" r="7" fill="#7a3a1f"/>' % (x, y) for x, y in ((90, 200), (120, 190), (150, 206), (180, 196), (110, 210), (200, 208)))
    ppl = '<g transform="translate(160 200) rotate(-30)">' + P(0, 0, 0.5, BLUE, "shock", legs=True) + '</g>' + P(220, 200, 0.5, PINK, "scared")
    return frame("ensue", "#f6f2ec", tray + balls + ppl + text(110, 60, "CHAOS!", 20, RED, 900) + P(40, 214, 0.55, ORANGE, "shock"), "#e7dccb", 214)

@scene("occupancy")
def _():
    el = '<rect x="40" y="30" width="160" height="180" rx="4" fill="#cfd6e3"/><path d="M120 30 V210" stroke="#94a3b8" stroke-width="3"/>'
    s_ = sign(60, 40, 120, 30, "MAX 8", "#fff", RED, 16, False)
    ppl = "".join('<circle cx="%s" cy="%s" r="10" fill="%s"/>' % (60 + (i % 5) * 30, 110 + (i // 5) * 30, SKIN) + face(60 + (i % 5) * 30, 110 + (i // 5) * 30, 0.4, "worried") for i in range(10))
    return frame("occupancy", "#f2f4f8", el + s_ + ppl + text(210, 220, "10?!", 12, RED, 900))

@scene("resilient")
def _():
    ice = '<path d="M50 200 a14 6 0 0 0 28 0z" fill="#ffc2d1"/><path d="M56 190 l8 14 l8 -14z" fill="#e8b85a"/>'
    p = P(150, 214, 0.8, ORANGE, "happy", arms=[("L", -120, 30), ("R", -60, 30)])
    spring = '<path d="M100 120 l10 -10 l10 10 l10 -10 l10 10" stroke="%s" stroke-width="3" fill="none"/>' % GREEN
    return frame("resilient", "#fff2f6", ice + p + spring + arrow(100, 160, 120, 130, GREEN, 4) + text(60, 160, "oops", 12, GRAY, 900), "#f6d9e3", 214)

@scene("setback")
def _():
    path_ = '<path d="M20 200 L120 120 L200 60" stroke="%s" stroke-width="6" stroke-dasharray="10 8" fill="none"/>' % GRAY
    shop = '<rect x="140" y="140" width="80" height="70" fill="#fff6ea"/><path d="M136 140 h88 l-8 -16 h-72z" fill="%s"/>' % RED + text(180, 180, "RAMEN", 11, RED, 900)
    p = P(110, 214, 0.65, ORANGE, "love")
    return frame("setback", "#f2f6ff", path_ + shop + p + arrow(110, 110, 70, 150, RED, 5) + text(200, 40, "GOAL", 12, GREEN, 900), "#dbe4f5", 214)

@scene("showdown")
def _():
    board = '<rect x="80" y="150" width="80" height="20" fill="#fff"/>' + "".join('<rect x="%s" y="150" width="10" height="10" fill="%s"/><rect x="%s" y="160" width="10" height="10" fill="%s"/>' % (80 + i * 20, INK, 90 + i * 20, INK) for i in range(4))
    p1 = P(40, 214, 0.75, BLUE, "angry")
    p2 = P(200, 214, 0.75, RED, "angry")
    zap = '<path d="M100 80 l14 10 l-6 6 l20 12" stroke="%s" stroke-width="4" fill="none"/>' % YELLOW
    ref = '<g transform="translate(120 130)"><circle r="10" fill="%s"/></g>' % SKIN + face(120, 130, 0.4, "sleep") + zzz(130, 116, GRAY)
    return frame("showdown", "#2c3157", zap + ref + board + p1 + p2, "#3b4270", 214)

@scene("sprout")
def _():
    pots = "".join('<g transform="translate(%s %s)"><ellipse rx="22" ry="16" fill="#c9a26b"/>%s</g>' % (x, y, "".join('<path d="M%s %s q%s -20 %s -30" stroke="#5cb85c" stroke-width="4" fill="none"/>' % (dx, -10, dx * 0.5, dx) for dx in (-10, 0, 10))) for x, y in ((60, 190), (120, 196), (180, 186)))
    cup = '<rect x="10" y="40" width="220" height="10" fill="%s"/>' % BROWN
    return frame("sprout", "#2c2a26", cup + pots + text(120, 100, "forest?!", 16, "#9fe09f", 900), "#3b3530", 210)

@scene("stout")
def _():
    boot = lambda x: '<path d="M%s 90 h40 v80 h36 a12 12 0 0 1 0 24 h-76z" fill="#7a4f2f"/><rect x="%s" y="186" width="80" height="12" fill="#3b2a1f"/><path d="M%s 110 h30 M%s 126 h30 M%s 142 h30" stroke="%s" stroke-width="3"/>' % (x, x - 4, x + 5, x + 5, x + 5, YELLOW)
    return frame("stout", "#f6f2ec", boot(20) + boot(130) + check(200, 50, 0.7), "#e7dccb", 200)

@scene("triumph")
def _():
    carrier = '<rect x="120" y="120" width="100" height="80" rx="10" fill="%s"/><rect x="130" y="130" width="50" height="60" rx="4" fill="#2c3157"/><path d="M150 120 q20 -26 40 0" stroke="%s" stroke-width="6" fill="none"/>' % (BLUE, BLUE) + '<path d="M140 150 L144 136 L152 146 L160 146 L168 136 L172 150Z" fill="%s"/><circle cx="156" cy="160" r="16" fill="%s"/>' % (ORANGE, ORANGE) + "".join('<path d="M%s 130 v60" stroke="%s" stroke-width="3"/>' % (x, GRAY) for x in (142, 155, 168)) + '<circle cx="150" cy="158" r="2.5" fill="%s"/><circle cx="162" cy="158" r="2.5" fill="%s"/><path d="M152 166 q4 3 8 0" stroke="%s" stroke-width="1.5" fill="none"/>' % (INK, INK, INK)
    p, h, (hx, hy, hr) = person(60, 214, 0.85, GREEN, "proud", arms=[("R", -80, 40)])
    scratches = '<path d="M%s %s l10 10 M%s %s l10 10 M%s %s l10 10" stroke="%s" stroke-width="2"/>' % (f(hx - 14), f(hy - 4), f(hx - 8), f(hy - 8), f(hx - 2), f(hy - 12), RED)
    return frame("triumph", "#eef8f1", carrier + p + scratches + star(150, 60, 12) + text(60, 40, "WIN!", 16, GREEN, 900), "#d4ecdd", 214)


def ghost(x, y, s=1, c="#fff"):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-22 26 V-4 C-22 -20 -12 -30 0 -30 C12 -30 22 -20 22 -4 V26 l-7 -7 l-8 7 l-7 -7 l-7 7 l-7 -7 l-8 7Z" fill="%s" opacity=".92"/><ellipse cx="-7" cy="-8" rx="3.5" ry="5" fill="%s"/><ellipse cx="7" cy="-8" rx="3.5" ry="5" fill="%s"/><ellipse cx="0" cy="6" rx="4" ry="5" fill="%s"/></g>' % (x, y, s, c, INK, INK, INK)
def monkey(x, base, s=1):
    t = 'translate(%s %s) scale(%s)' % (x, base, s)
    return ('<g transform="%s"><path d="M-14 -16 q-26 4 -22 -26" stroke="#8a5a36" stroke-width="6" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-20" rx="16" ry="20" fill="#8a5a36"/>'
            '<circle cx="-16" cy="-52" r="7" fill="#8a5a36"/><circle cx="16" cy="-52" r="7" fill="#8a5a36"/><circle cx="0" cy="-50" r="16" fill="#8a5a36"/><ellipse cx="0" cy="-46" rx="11" ry="10" fill="#f2c9a0"/>'
            '<circle cx="-5" cy="-50" r="2.4" fill="%s"/><circle cx="5" cy="-50" r="2.4" fill="%s"/><path d="M-5 -41 q5 5 10 0" stroke="%s" stroke-width="2" fill="none"/></g>') % (t, INK, INK, INK)
def mic(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-3" y="10" width="6" height="40" fill="#64748b"/><rect x="-10" y="-14" width="20" height="28" rx="10" fill="%s"/><path d="M-10 -4 h20 M-10 4 h20" stroke="#94a3b8" stroke-width="2"/></g>' % (x, y, s, INK)
def speaker(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-18" y="-28" width="36" height="56" rx="6" fill="#2c3157"/><circle cx="0" cy="-12" r="8" fill="#64748b"/><circle cx="0" cy="10" r="12" fill="#64748b"/><circle cx="0" cy="10" r="5" fill="#2c3157"/></g>' % (x, y, s)
def waves(x, y, n=3, c=BLUE, r0=14, gap=12, w=4):
    return "".join('<path d="M%s %s a%s %s 0 0 1 0 %s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>' % (f(x), f(y - (r0 + i * gap)), f(r0 + i * gap), f(r0 + i * gap), f(2 * (r0 + i * gap)), c, w) for i in range(n))
def key_(x, y, s=1, c=YELLOW, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><circle cx="-14" cy="0" r="10" fill="%s"/><circle cx="-14" cy="0" r="4" fill="#fff"/><path d="M-4 -3 H22 V3 H18 V9 H14 V3 H10 V8 H6 V3 H-4Z" fill="%s"/></g>' % (x, y, rot, s, c, c)
def bike(x, y, s=1, c=BLUE, rust=False):
    wc = "#a0522d" if rust else INK
    out = '<g transform="translate(%s %s) scale(%s)"><circle cx="-30" cy="0" r="20" fill="none" stroke="%s" stroke-width="5"/><circle cx="30" cy="0" r="20" fill="none" stroke="%s" stroke-width="5"/>' % (x, y, s, wc, wc)
    out += '<path d="M-30 0 L-8 -30 L22 -30 L30 0 M-8 -30 L0 0 L22 -30 M-12 -38 h10 M22 -30 L18 -44 h10" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' % c
    return out + "</g>"
def ramen_bowl(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-36 -6 H36 C36 18 18 30 0 30 C-18 30 -36 18 -36 -6Z" fill="%s"/><ellipse cx="0" cy="-6" rx="36" ry="8" fill="#f6d28a"/><path d="M-22 -8 q6 -6 12 0 q6 6 12 0 q6 -6 12 0" stroke="#f2b84b" stroke-width="3" fill="none"/><circle cx="18" cy="-8" r="6" fill="#fff"/><circle cx="18" cy="-8" r="3" fill="%s"/><path d="M-30 6 h60" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/></g>' % (x, y, s, RED, YELLOW)
def tv(x, y, w=70, h=50, inner=""):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="6" fill="%s"/><rect x="%s" y="%s" width="%s" height="%s" rx="3" fill="#7fb3ff"/>%s<path d="M%s %s v10 M%s %s h30" stroke="%s" stroke-width="4"/>' % (f(x), f(y), w, h, INK, f(x + 5), f(y + 5), w - 10, h - 10, inner, f(x + w / 2), f(y + h), f(x + w / 2 - 15), f(y + h + 10), INK)


@scene("amnesty")
def _():
    board = '<rect x="20" y="22" width="130" height="62" rx="8" fill="#fff" stroke="%s" stroke-width="3"/>' % GREEN + text(85, 46, "LATE BOOKS?", 14, GREEN, 900) + text(85, 70, "NO FINE TODAY", 13, INK, 900)
    p, h, (hx, hy, hr) = person(170, 200, 0.85, ORANGE, "happy", arms=[("L", 200, 34)])
    bk = book(h["L"][0] - 14, h["L"][1] - 6, 0.9, "#9b8a6a") + '<path d="M%s %s q4 -8 8 0 M%s %s q4 -8 8 0" stroke="#b8b8b8" stroke-width="2" fill="none"/>' % (f(h["L"][0] - 24), f(h["L"][1] - 26), f(h["L"][0] - 8), f(h["L"][1] - 30)) + text(h["L"][0] - 14, h["L"][1] + 28, "1998", 12, BROWN, 900)
    desk = '<rect x="20" y="150" width="90" height="50" fill="%s"/>' % BROWN
    return frame("amnesty", "#eef8f1", board + desk + p + bk + check(60, 128, 0.8), "#d4ecdd", 200)

@scene("blissful")
def _():
    ray = '<path d="M150 0 L240 0 L240 40 L130 200 L40 200Z" fill="#fff3b0" opacity=".8"/>'
    body = '<ellipse cx="100" cy="186" rx="52" ry="14" fill="%s"/><circle cx="160" cy="178" r="20" fill="%s"/><path d="M142 172 C142 152 178 152 178 172 C170 164 150 164 142 172Z" fill="%s"/>' % (BLUE, SKIN, HAIR)
    face_ = '<path d="M150 180 q4 4 8 0 M164 180 q4 4 8 0" stroke="%s" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M156 190 q5 4 10 0" stroke="%s" stroke-width="2.5" fill="none" stroke-linecap="round"/>' % (INK, INK)
    return frame("blissful", "#fff8ee", ray + body + face_ + cat(60, 200, 0.8, eyes="closed") + heart(200, 120, 0.8, PINK) + zzz(176, 140), "#f1e2c9", 200)

@scene("caption")
def _():
    photo = '<rect x="50" y="20" width="140" height="150" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="62" y="32" width="116" height="100" fill="#cfe0ff"/>'
    p = P(120, 132, 0.62, BLUE, "worried")
    cap = '<rect x="62" y="140" width="116" height="22" rx="4" fill="#fff3c4"/>' + text(120, 157, "&quot;Why?&quot;", 14, INK, 900)
    arr = arrow(214, 196, 184, 160, ORANGE, 5)
    return frame("caption", "#f2f2f5", photo + p + '<rect x="62" y="132" width="116" height="8" fill="#fff"/>' + cap + arr, "#e0e0e8", 205)

@scene("clause")
def _():
    paper = doc_(100, 105, 120, 170, 0, 0)
    lines = "".join('<path d="M54 %s h92" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>' % y for y in (42, 54, 66, 104, 116, 128))
    hl = '<rect x="50" y="76" width="100" height="20" fill="#fff07a"/><path d="M54 86 h92" stroke="#94a3b8" stroke-width="3" stroke-linecap="round"/>' + text(48, 92, "§3", 11, RED, 900, "end")
    sig = '<path d="M60 160 q10 -14 20 0 q10 14 22 -4 q8 -10 18 2" stroke="%s" stroke-width="3" fill="none"/>' % BLUE
    lens = '<circle cx="170" cy="110" r="44" fill="#fff" stroke="%s" stroke-width="6"/><path d="M200 142 L226 170" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % (INK, INK) + text(170, 102, "clean the", 11, INK, 900) + text(170, 118, "gym every", 11, INK, 900) + text(170, 134, "Saturday", 11, RED, 900)
    return frame("clause", "#f2f6ff", paper + lines + hl + sig + lens)

@scene("constellation")
def _():
    pts = [(40, 150), (70, 110), (110, 120), (140, 80), (180, 60), (190, 110), (150, 150)]
    lines = '<path d="M%s" stroke="#9fb4ff" stroke-width="2" fill="none" stroke-dasharray="4 4"/>' % " L".join("%s %s" % p for p in pts)
    stars = "".join(star(x, y, 9, "#fff6c2") for x, y in pts)
    small = "".join('<circle cx="%s" cy="%s" r="1.6" fill="#fff"/>' % ((i * 53 + i * i * 7) % 240, (i * 37 + i * i * 11) % 190) for i in range(30))
    p = P(200, 240, 0.6, ORANGE, "happy", arms=[("L", -130, 34)])
    return frame("constellation", "#1f2550", small + lines + stars + p, "#2c3157", 210)

@scene("delirious")
def _():
    p, h, (hx, hy, hr) = person(80, 200, 0.85, PURPLE, "dizzy", arms=[("R", -20, 40)])
    therm = '<rect x="%s" y="%s" width="6" height="26" rx="3" fill="#fff" stroke="%s" stroke-width="1.5" transform="rotate(30 %s %s)"/><circle cx="%s" cy="%s" r="4" fill="%s"/>' % (f(hx - 3), f(hy + 4), GRAY, f(hx), f(hy + 4), f(hx - 8), f(hy + 26), RED)
    flush = '<ellipse cx="%s" cy="%s" rx="5" ry="3" fill="#ff8f8f"/><ellipse cx="%s" cy="%s" rx="5" ry="3" fill="#ff8f8f"/>' % (f(hx - 13), f(hy + 6), f(hx + 13), f(hy + 6))
    remote = '<rect x="%s" y="%s" width="10" height="22" rx="3" fill="%s" transform="rotate(60 %s %s)"/>' % (f(h["R"][0] - 5), f(h["R"][1] - 11), INK, f(h["R"][0]), f(h["R"][1]))
    t = tv(160, 100, 66, 50, text(193, 132, "?", 18, INK, 900))
    th = thought(170, 50, 70, 44, pizza_slice(170, 52, 0.7))
    return frame("delirious", "#fdf0f0", t + th + '<circle cx="134" cy="76" r="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + p + flush + remote + text(40, 40, "39℃", 16, RED, 900), "#f0d9d9", 200)

@scene("eternity")
def _():
    mw = '<rect x="110" y="70" width="110" height="80" rx="8" fill="#e2e8f0"/><rect x="118" y="78" width="66" height="64" rx="4" fill="#ffe8a3"/><rect x="190" y="82" width="24" height="14" rx="2" fill="%s"/>' % INK + text(202, 93, "0:10", 9, "#7dff9b", 900)
    p = P(60, 200, 0.85, ORANGE, "tired")
    inf = '<path d="M90 40 c-14 -18 -40 -18 -40 0 c0 18 26 18 40 0 c14 -18 40 -18 40 0 c0 18 -26 18 -40 0Z" stroke="%s" stroke-width="6" fill="none"/>' % PURPLE
    return frame("eternity", "#f2f2fb", mw + p + inf + clock(170, 180, 14) + '<rect x="100" y="150" width="130" height="10" fill="%s"/>' % BROWN, "#dedef0", 200)

@scene("ferocious")
def _():
    board = '<rect x="30" y="20" width="180" height="90" rx="8" fill="%s"/><rect x="117" y="110" width="6" height="90" fill="#64748b"/>' % YELLOW + text(120, 44, "BEWARE OF", 13, INK, 900) + text(120, 62, "FEROCIOUS DOG", 13, RED, 900)
    face_ = '<circle cx="120" cy="88" r="16" fill="%s"/><path d="M106 92 l4 6 l4 -6 l4 6 l4 -6 l4 6 l4 -6" stroke="#fff" stroke-width="2" fill="none"/><path d="M110 80 l8 4 M130 80 l-8 4" stroke="%s" stroke-width="3"/>' % (BROWN, INK)
    belly = '<g transform="translate(170 196) scale(0.8)"><ellipse cx="0" cy="-14" rx="28" ry="14" fill="%s"/><ellipse cx="0" cy="-14" rx="16" ry="8" fill="#f2d5b8"/><path d="M-18 -24 v-14 M-6 -26 v-14 M8 -26 v-14 M18 -24 v-14" stroke="%s" stroke-width="6" stroke-linecap="round"/><circle cx="34" cy="-12" r="13" fill="%s"/><path d="M28 -14 q3 3 6 0 M36 -14 q3 3 6 0" stroke="%s" stroke-width="2" fill="none"/></g>' % (BROWN, BROWN, BROWN, INK)
    return frame("ferocious", "#eef6e9", board + face_ + belly + heart(214, 140, 0.7, PINK), "#cfe5c4", 200)

@scene("glimpse")
def _():
    door = '<rect x="20" y="20" width="110" height="180" fill="#c4935e"/><rect x="130" y="20" width="10" height="180" fill="#2c1f14"/><rect x="140" y="20" width="80" height="180" fill="#e5d5bd"/>'
    face_ = '<path d="M140 80 a18 18 0 0 1 0 36Z" fill="%s"/><circle cx="146" cy="96" r="4" fill="%s"/><path d="M140 76 a20 20 0 0 1 14 6 L140 84Z" fill="%s"/>' % (SKIN, INK, HAIR)
    lines = '<path d="M154 96 L210 70 M154 96 L210 120" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % ORANGE
    paper = doc_(214, 98, 30, 36, 0, 3)
    return frame("glimpse", "#f5efe6", door + face_ + lines + paper + text(200, 40, "!", 20, ORANGE, 900))

@scene("haunt")
def _():
    piano = '<rect x="30" y="120" width="120" height="70" rx="4" fill="%s"/><rect x="36" y="128" width="108" height="20" fill="#fff"/>' % INK + "".join('<rect x="%s" y="128" width="5" height="12" fill="%s"/>' % (40 + i * 11, INK) for i in range(10))
    notes = text(70, 90, "♪", 22, "#c9c4ff", 900) + text(110, 70, "♫", 22, "#c9c4ff", 900)
    moon = '<circle cx="200" cy="40" r="18" fill="#fff6c2"/><circle cx="208" cy="34" r="16" fill="#2a2f55"/>'
    return frame("haunt", "#2a2f55", moon + piano + ghost(170, 120, 1.1) + notes, "#3a3f6a", 190)

@scene("sphere")
def _():
    orange = '<circle cx="120" cy="104" r="62" fill="%s"/><path d="M120 42 C90 70 90 138 120 166 M120 42 C150 70 150 138 120 166 M60 104 H180 M66 76 H174 M66 132 H174" stroke="#fff" stroke-width="2" fill="none" opacity=".6"/><path d="M116 42 q4 -12 14 -14" stroke="%s" stroke-width="4" fill="none"/><ellipse cx="136" cy="32" rx="10" ry="5" fill="%s"/>' % (ORANGE, BROWN, GREEN)
    shine = '<ellipse cx="96" cy="78" rx="12" ry="18" fill="#fff" opacity=".35"/>'
    return frame("sphere", "#eef4ff", '<ellipse cx="120" cy="196" rx="60" ry="8" fill="#cbd5e1"/>' + orange + shine, "#dbe4f5", 205)

@scene("swerve")
def _():
    path_ = '<path d="M20 170 C80 170 100 170 120 150 C140 120 170 110 200 100" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="6 6"/>' % ORANGE
    hedge = '<ellipse cx="210" cy="110" rx="40" ry="34" fill="#3a9a5a"/><ellipse cx="190" cy="96" rx="20" ry="16" fill="#46b06a"/>'
    rider = bike(170, 120, 0.7, RED) + P(160, 96, 0.5, BLUE, "shock")
    return frame("swerve", "#eef6ff", path_ + pigeon(110, 190, 0.9) + hedge + rider + motion(130, 100, 3, GRAY), "#d8d8d8", 190)

@scene("abstract")
def _():
    canvas = '<rect x="40" y="20" width="160" height="140" fill="#fff" stroke="%s" stroke-width="8"/>' % BROWN
    shapes = '<circle cx="90" cy="70" r="26" fill="%s"/><rect x="120" y="40" width="50" height="50" fill="%s" transform="rotate(20 145 65)"/><path d="M60 140 L100 100 L130 140Z" fill="%s"/><path d="M140 110 q20 -20 40 10 q10 20 -10 30" stroke="%s" stroke-width="6" fill="none"/>' % (RED, BLUE, YELLOW, PURPLE)
    p = P(190, 230, 0.55, GREEN, "think")
    return frame("abstract", "#f5f2ec", canvas + shapes + '<path d="M120 160 l-24 40 M120 160 l24 40" stroke="%s" stroke-width="5"/>' % BROWN + p + text(214, 140, "?", 18, GRAY, 900), "#e7e0d2", 200)

@scene("admonish")
def _():
    shelf = '<rect x="0" y="30" width="240" height="8" fill="%s"/><rect x="0" y="90" width="240" height="8" fill="%s"/>' % (BROWN, BROWN) + "".join('<rect x="%s" y="%s" width="12" height="%s" fill="%s"/>' % (6 + i * 16, 46 - (i % 3) * 4, 44 + (i % 3) * 4, (BLUE, RED, GREEN, YELLOW, PURPLE)[i % 5]) for i in range(15))
    lib, h, _h = person(60, 214, 0.85, PURPLE, "angry", hairstyle="long", arms=[("R", -50, 34)])
    finger = '<path d="M%s %s l6 -12" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % (f(h["R"][0]), f(h["R"][1]), SKIN)
    stu, h2, _h2 = person(176, 214, 0.8, ORANGE, "scared", arms=[("L", 220, 26)])
    cr = '<rect x="%s" y="%s" width="14" height="14" rx="2" fill="#e8c27a"/>' % (f(h2["L"][0] - 7), f(h2["L"][1] - 14)) + "".join('<circle cx="%s" cy="%s" r="1.6" fill="#e8c27a"/>' % (150 + i * 9, 206 + (i % 2) * 4) for i in range(4))
    return frame("admonish", "#f4efe6", shelf + lib + finger + bubble(70, 104, 54, 26, "Shh!", "L", 14) + stu + cr, "#e3d8c4", 214)

@scene("chronicle")
def _():
    line = '<path d="M20 120 H220" stroke="%s" stroke-width="4"/>' % GRAY
    items = ""
    for i, (yr, c) in enumerate((("2016", YELLOW), ("2019", ORANGE), ("2022", RED), ("2026", GREEN))):
        x = 40 + i * 54
        items += '<circle cx="%s" cy="120" r="6" fill="%s"/>' % (x, INK) + text(x, 148, yr, 11, INK, 900) + plate(x, 96, 0.5) + '<circle cx="%s" cy="90" r="8" fill="%s"/>' % (x, c)
    bk = '<rect x="70" y="160" width="100" height="40" rx="4" fill="%s"/>' % BLUE + text(120, 186, "MY LUNCHES", 11, "#fff", 900)
    return frame("chronicle", "#fff8ee", line + items + bk + arrow(200, 120, 226, 120, GRAY, 4))

@scene("eerie")
def _():
    hall = '<path d="M0 0 L80 70 V160 L0 240Z" fill="#1c2036"/><path d="M240 0 L160 70 V160 L240 240Z" fill="#1c2036"/><rect x="80" y="70" width="80" height="90" fill="#0e1124"/>'
    v = vend(96, 86, 48, 74)
    glow = '<ellipse cx="120" cy="124" rx="56" ry="50" fill="#7fd0ff" opacity=".18"/>'
    return frame("eerie", "#10132a", hall + glow + v + text(176, 100, "hmmm…", 11, "#9fb4ff", 800) + '<circle cx="40" cy="40" r="3" fill="#fff6c2"/>')

@scene("enrage")
def _():
    fans = ""
    for i, c in enumerate((RED, BLUE, ORANGE)):
        x = 50 + i * 70
        p, h, _h = person(x, 214, 0.75, c, "angry", arms=[("L", -120, 30), ("R", -60, 30)])
        fans += p
    corn = "".join('<circle cx="%s" cy="%s" r="5" fill="#fff6d6" stroke="#e8c27a" stroke-width="2"/>' % (30 + (i * 37) % 180, 20 + (i * i * 13) % 80) for i in range(14))
    steam = '<path d="M50 96 q-6 -8 0 -16 M120 96 q-6 -8 0 -16 M190 96 q-6 -8 0 -16" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("enrage", "#fff0ea", corn + fans + steam + text(120, 20, "BOO!", 16, RED, 900), "#f3d6cc", 214)

@scene("falsify")
def _():
    paper = doc_(105, 105, 150, 170, 0, 0)
    bars = '<rect x="50" y="130" width="22" height="40" fill="%s"/><rect x="84" y="120" width="22" height="50" fill="%s"/><rect x="118" y="140" width="22" height="30" fill="%s"/>' % (BLUE, BLUE, BLUE)
    fake = '<rect x="118" y="60" width="22" height="80" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="5 4"/><path d="M40 170 H160" stroke="%s" stroke-width="2"/>' % (RED, INK)
    pen = '<g transform="rotate(35 170 70)"><rect x="160" y="20" width="14" height="70" rx="3" fill="%s"/><path d="M160 90 h14 l-7 14z" fill="%s"/></g>' % (RED, INK)
    return frame("falsify", "#f2f2f5", paper + text(105, 46, "DATA", 14, INK, 900) + bars + fake + pen + text(200, 150, "shh", 12, GRAY, 900))

@scene("incriminate")
def _():
    pl = plate(70, 180, 0.8) + "".join('<circle cx="%s" cy="178" r="2" fill="#7a4f2f"/>' % (55 + i * 10) for i in range(4))
    p, h, (hx, hy, hr) = person(170, 210, 0.85, BLUE, "worried", arms=[("L", -150, 30), ("R", -30, 30)])
    choco = '<circle cx="%s" cy="%s" r="7" fill="#6b3f22"/><circle cx="%s" cy="%s" r="7" fill="#6b3f22"/><path d="M%s %s q-3 6 0 9" stroke="#6b3f22" stroke-width="3" fill="none"/>' % (f(h["L"][0]), f(h["L"][1]), f(h["R"][0]), f(h["R"][1]), f(hx + 6), f(hy + 10))
    mag = magnifier(80, 100, 0.9)
    return frame("incriminate", "#fff8ee", pl + text(70, 214, "cake?", 12, GRAY, 900) + p + choco + mag + text(36, 40, "!", 22, RED, 900), "#f1e2c9", 210)

@scene("pretense")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.9, GREEN, "happy", arms=[("L", -60, 30), ("R", -120, 30)])
    tb = '<rect x="64" y="152" width="112" height="62" rx="4" fill="%s"/>' % BLUE + text(120, 190, "MATH", 16, "#fff", 900)
    comic = '<rect x="150" y="150" width="50" height="60" rx="3" fill="%s" transform="rotate(14 175 180)"/>' % YELLOW + text(182, 180, "POW!", 11, RED, 900)
    eyes = '<path d="M%s %s h4" stroke="%s" stroke-width="3"/>' % (f(hx + 12), f(hy - 2), INK)
    return frame("pretense", "#f6f2ff", p + comic + tb + arrow(222, 110, 204, 144, ORANGE, 4) + text(60, 60, "studying…", 13, GRAY, 900), "#e4def5", 214)

@scene("replenish")
def _():
    jar = '<path d="M60 90 h80 v100 a10 10 0 0 1 -10 10 h-60 a10 10 0 0 1 -10 -10Z" fill="#e8f4ff" stroke="#b8c8de" stroke-width="3"/><rect x="66" y="78" width="68" height="14" rx="4" fill="%s"/>' % RED
    candies = "".join('<circle cx="%s" cy="%s" r="8" fill="%s"/>' % (72 + (i % 5) * 14, 190 - (i // 5) * 14, (RED, YELLOW, GREEN, PINK, BLUE)[i % 5]) for i in range(30))
    pour = "".join('<circle cx="%s" cy="%s" r="7" fill="%s"/>' % (130 + i * 14, 60 - i * 12, (YELLOW, PINK, BLUE)[i % 3]) for i in range(3))
    bag = '<path d="M170 10 l50 -10 l10 40 l-50 14Z" fill="%s"/>' % ORANGE
    return frame("replenish", "#fff8ee", jar + candies + pour + bag + arrow(200, 120, 200, 170, GREEN, 5) + text(206, 196, "FULL", 13, GREEN, 900, "end"), "#f1e2c9", 210)

@scene("static")
def _():
    p, h, (hx, hy, hr) = person(100, 214, 0.9, PINK, "surprised", hairstyle="bald", arms=[("R", -40, 34)])
    hair_ = "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (f(hx + hr * 0.8 * math.cos(math.radians(a))), f(hy - 4 + hr * 0.8 * math.sin(math.radians(a))), f(hx + (hr + 22) * math.cos(math.radians(a))), f(hy - 4 + (hr + 22) * math.sin(math.radians(a))), HAIR) for a in range(-170, -9, 12))
    bal = '<ellipse cx="%s" cy="%s" rx="24" ry="28" fill="%s"/><path d="M%s %s q-4 10 0 20" stroke="%s" stroke-width="2" fill="none"/>' % (f(h["R"][0] + 18), f(h["R"][1] - 34), RED, f(h["R"][0] + 18), f(h["R"][1] - 6), GRAY)
    zap = '<path d="M150 40 l-8 14 h10 l-8 14" stroke="%s" stroke-width="3" fill="none"/>' % YELLOW
    return frame("static", "#f2f6ff", hair_ + p + bal + zap + text(196, 200, "bzzt", 13, PURPLE, 900), "#dbe4f5", 214)

@scene("underfed")
def _():
    kit = '<g transform="translate(90 196)"><path d="M-14 -10 q-16 -4 -12 -22" stroke="#b9b0a4" stroke-width="4" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-12" rx="14" ry="9" fill="#b9b0a4"/><path d="M-6 -12 v12 M6 -12 v12" stroke="#b9b0a4" stroke-width="3"/><circle cx="12" cy="-28" r="11" fill="#b9b0a4"/><path d="M4 -34 l1 -10 l7 7z M20 -34 l-1 -10 l-7 7z" fill="#b9b0a4"/><ellipse cx="9" cy="-28" rx="2" ry="3" fill="%s"/><ellipse cx="17" cy="-28" rx="2" ry="3" fill="%s"/><path d="M-6 -16 v6 M0 -17 v7 M6 -16 v6" stroke="#8c8478" stroke-width="1.5"/></g>' % (INK, INK)
    bowl = '<path d="M140 184 h50 l-6 14 h-38Z" fill="%s"/>' % BLUE + text(165, 176, "empty", 11, GRAY, 900)
    return frame("underfed", "#f5f2ec", kit + bowl + sweat(110, 150) + text(90, 120, "mew…", 13, GRAY, 900), "#e7e0d2", 198)

@scene("vicinity")
def _():
    rings = '<circle cx="120" cy="120" r="90" fill="#eaf6ee" stroke="%s" stroke-width="3" stroke-dasharray="8 6"/>' % GREEN
    school = '<rect x="98" y="100" width="44" height="36" fill="#fff" stroke="%s" stroke-width="3"/><path d="M94 102 L120 82 L146 102Z" fill="%s"/>' % (INK, RED) + text(120, 126, "SCHOOL", 8, INK, 900)
    stores = ""
    for i in range(5):
        a = math.radians(-90 + i * 72); x = 120 + 62 * math.cos(a); y = 120 + 62 * math.sin(a)
        stores += '<rect x="%s" y="%s" width="26" height="20" rx="3" fill="%s"/><rect x="%s" y="%s" width="26" height="6" fill="%s"/>' % (f(x - 13), f(y - 10), "#fff", f(x - 13), f(y - 10), (BLUE, GREEN, ORANGE, BLUE, GREEN)[i])
    return frame("vicinity", "#f6f8f2", rings + school + stores)

@scene("amplify")
def _():
    p, h, (hx, hy, hr) = person(50, 214, 0.8, GREEN, "worried")
    m = mic(84, 120, 0.8)
    small = text(80, 90, "on?", 9, GRAY, 800)
    sp = speaker(170, 110, 1.2)
    big = waves(196, 100, 3, ORANGE, 14, 12, 5) + text(150, 46, "ON?!", 30, ORANGE, 900)
    return frame("amplify", "#f6f2ff", p + m + small + sp + big + arrow(100, 120, 140, 120, GRAY, 4), "#e4def5", 214)

@scene("bundle")
def _():
    st = "".join('<rect x="%s" y="%s" width="100" height="14" rx="2" fill="%s"/>' % (70 + (i % 2) * 4, 180 - i * 14, (RED, BLUE, YELLOW, GREEN, PURPLE, ORANGE, PINK)[i]) for i in range(7))
    string = '<path d="M122 80 V196 M70 140 H178" stroke="#b07a3a" stroke-width="4" fill="none"/><path d="M122 80 q-14 -16 -4 -20 q10 4 4 20 q14 -16 4 -20 q-10 4 -4 20" stroke="#b07a3a" stroke-width="4" fill="none"/>'
    return frame("bundle", "#fff8ee", st + string, "#f1e2c9", 196)

@scene("disperse")
def _():
    birds = ""
    for i, (x, y, fl) in enumerate(((40, 60, True), (190, 50, False), (30, 140, True), (210, 130, False), (120, 30, False))):
        birds += bird(x, y, 0.9, "#9aa3b5", fl)
    arrows_ = "".join(arrow(120, 140, 120 + 70 * math.cos(math.radians(a)), 140 + 70 * math.sin(math.radians(a)), GRAY, 3) for a in (-150, -30, -90, 180, 0))
    p = P(120, 214, 0.7, ORANGE, "smile")
    return frame("disperse", "#eef6ff", arrows_ + birds + p + '<circle cx="80" cy="206" r="3" fill="#e8c27a"/>', "#d8d8d8", 214)

@scene("flare")
def _():
    logs = '<path d="M80 196 L160 176 M80 176 L160 196" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % BROWN
    p, h, _h = person(200, 214, 0.7, BLUE, "shock", arms=[("L", 200, 26)])
    bag = '<rect x="%s" y="%s" width="20" height="26" rx="3" fill="#2c3157"/>' % (f(h["L"][0] - 18), f(h["L"][1] - 10))
    return frame("flare", "#2a2f55", flame(120, 180, 2.1) + logs + p + bag + text(60, 40, "WHOOSH", 14, YELLOW, 900), "#3a3f6a", 200)

@scene("gauge")
def _():
    dial = '<path d="M30 160 A90 90 0 0 1 210 160" stroke="%s" stroke-width="14" fill="none"/><path d="M30 160 A90 90 0 0 1 50 104" stroke="%s" stroke-width="14" fill="none"/>' % ("#cbd5e1", RED)
    labels = text(40, 186, "E", 20, RED, 900) + text(200, 186, "F", 20, INK, 900)
    needle = '<path d="M120 160 L48 132" stroke="%s" stroke-width="6" stroke-linecap="round"/><circle cx="120" cy="160" r="10" fill="%s"/>' % (INK, INK)
    pump = '<rect x="104" y="96" width="32" height="40" rx="4" fill="%s"/><rect x="110" y="102" width="20" height="12" fill="#fff"/><path d="M136 104 q12 0 12 14 v14" stroke="%s" stroke-width="3" fill="none"/>' % (ORANGE, INK)
    return frame("gauge", "#f2f2f5", dial + labels + pump + needle)

@scene("gratitude")
def _():
    bed = '<rect x="20" y="150" width="200" height="50" rx="10" fill="#cfe0ff"/><rect x="30" y="130" width="90" height="30" rx="14" fill="#fff"/>'
    bug = '<ellipse cx="74" cy="134" rx="9" ry="6" fill="#3a3a3a"/><path d="M66 128 l-4 -4 M70 128 l-2 -5 M78 128 l2 -5 M82 128 l4 -4" stroke="#3a3a3a" stroke-width="2"/>'
    return frame("gratitude", "#f6f2ff", bed + bug + cat(170, 150, 0.9) + heart(150, 60, 1.2, PINK) + text(70, 100, "gift!", 14, PURPLE, 900), "#e4def5", 200)

@scene("immovable")
def _():
    chair_ = chair(110, 214, 1.2)
    p, h, (hx, hy, hr) = person(110, 190, 0.85, BLUE, "worried", arms=[("L", 160, 34), ("R", 20, 34)])
    c = cat(110, 172, 0.8, eyes="closed")
    lock = '<rect x="180" y="60" width="34" height="28" rx="4" fill="%s"/><path d="M186 60 v-8 a11 11 0 0 1 22 0 v8" stroke="%s" stroke-width="5" fill="none"/>' % (GRAY, GRAY)
    return frame("immovable", "#fff8ee", chair_ + p + c + lock + sweat(hx + 22, hy - 16) + zzz(140, 110), "#f1e2c9", 214)

@scene("invincible")
def _():
    cape = '<path d="M90 120 L60 210 H180 L150 120Z" fill="%s"/>' % RED
    p, h, (hx, hy, hr) = person(120, 214, 0.9, BLUE, "proud", arms=[("L", -130, 34), ("R", -50, 34)])
    test = '<rect x="%s" y="%s" width="34" height="40" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0] - 6), f(h["R"][1] - 40)) + text(h["R"][0] + 11, h["R"][1] - 16, "100", 12, RED, 900)
    shine = "".join('<path d="M%s %s l%s %s" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (120, 60, f(30 * math.cos(math.radians(a))), f(30 * math.sin(math.radians(a))), YELLOW) for a in (-160, -120, -60, -20))
    return frame("invincible", "#eef4ff", shine + cape + p + test + star(40, 50, 10) + star(200, 40, 8), "#dbe4f5", 214)

@scene("probe")
def _():
    planet = '<circle cx="60" cy="180" r="70" fill="#c9734a"/><circle cx="40" cy="160" r="10" fill="#b05f3a"/><circle cx="80" cy="200" r="14" fill="#b05f3a"/>'
    sat = '<g transform="translate(160 80) rotate(-20)"><rect x="-14" y="-14" width="28" height="28" rx="4" fill="%s"/><rect x="-60" y="-8" width="40" height="16" fill="%s"/><rect x="20" y="-8" width="40" height="16" fill="%s"/><path d="M-14 0 h-6 M14 0 h6" stroke="%s" stroke-width="3"/><path d="M0 14 L-6 28 h12Z" fill="%s"/></g>' % (YELLOW, BLUE, BLUE, GRAY, GRAY)
    beam = '<path d="M150 106 L80 150 L110 170Z" fill="#fff6c2" opacity=".5"/>'
    small = "".join('<circle cx="%s" cy="%s" r="1.5" fill="#fff"/>' % ((i * 61 + i * i * 7) % 240, (i * 29 + i * i * 13) % 120) for i in range(20))
    return frame("probe", "#141833", small + planet + beam + sat)

@scene("upturn")
def _():
    rain = "".join('<path d="M%s %s l-4 10" stroke="#7cc4ff" stroke-width="2"/>' % ((i * 41 + i * i * 9) % 240, (i * 23 + i * i * 5) % 90) for i in range(24))
    axes = '<path d="M30 60 V190 H220" stroke="%s" stroke-width="3" fill="none"/>' % INK
    line = '<path d="M36 170 L80 165 L110 172 L140 140 L170 110 L210 70" stroke="%s" stroke-width="6" fill="none" stroke-linejoin="round"/>' % GREEN
    um = umbrella(80, 120, 0.7, BLUE) + umbrella(180, 160, 0.6, RED)
    return frame("upturn", "#eef4ff", rain + axes + um + line + arrow(196, 84, 214, 64, GREEN, 6) + text(200, 110, "+", 22, GREEN, 900))

@scene("agonize")
def _():
    case = '<rect x="20" y="130" width="200" height="70" rx="6" fill="#e8f4ff" stroke="#b8c8de" stroke-width="3"/>' + "".join('<circle cx="%s" cy="160" r="14" fill="%s"/>' % (50 + i * 35, c) for i, c in enumerate(("#fff6d6", "#8a5a36", "#ffb3c7", "#b9f0c4", "#ffd27a", "#c9b3ff")))
    p, h, (hx, hy, hr) = person(120, 126, 0.75, ORANGE, "worried", arms=[("L", -120, 26), ("R", -60, 26)])
    q = text(60, 40, "?", 22, PURPLE, 900) + text(180, 36, "?", 22, PURPLE, 900) + text(200, 70, "?", 18, PURPLE, 900)
    return frame("agonize", "#fff8ee", p + case + q + sweat(hx + 26, hy - 18) + clock(36, 80, 14), "#f1e2c9", 200)

@scene("annotation")
def _():
    page = '<rect x="30" y="20" width="180" height="190" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M150 20 V210" stroke="%s" stroke-width="2"/>' % "#ffc0c0"
    lines = "".join('<path d="M44 %s h96" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>' % y for y in range(40, 200, 16))
    doodle = '<g transform="translate(160 80) scale(0.55)"><circle cx="18" cy="-40" r="16" fill="none" stroke="%s" stroke-width="3"/><path d="M5 -50 l2 -16 l10 10 M31 -50 l-2 -16 l-10 10" stroke="%s" stroke-width="3" fill="none"/><circle cx="12" cy="-42" r="2" fill="%s"/><circle cx="24" cy="-42" r="2" fill="%s"/></g>' % (BLUE, BLUE, BLUE, BLUE)
    doodle2 = '<g transform="translate(160 150) scale(0.55)"><circle cx="18" cy="-40" r="16" fill="none" stroke="%s" stroke-width="3"/><path d="M5 -50 l2 -16 l10 10 M31 -50 l-2 -16 l-10 10" stroke="%s" stroke-width="3" fill="none"/><path d="M10 -40 q2 -3 4 0 M22 -40 q2 -3 4 0" stroke="%s" stroke-width="2" fill="none"/></g>' % (BLUE, BLUE, BLUE)
    ul = '<path d="M44 72 h80" stroke="%s" stroke-width="3"/><path d="M128 72 q20 -10 30 -2" stroke="%s" stroke-width="2" fill="none"/>' % (RED, RED) + text(186, 200, "note!", 11, RED, 900)
    return frame("annotation", "#f2f2f5", page + lines + doodle + doodle2 + ul)

@scene("corrode")
def _():
    b = bike(110, 160, 1.1, "#b5653a", rust=True)
    spots = "".join('<circle cx="%s" cy="%s" r="%s" fill="#8a4a24"/>' % (x, y, r) for x, y, r in ((90, 128, 4), (118, 128, 3), (104, 146, 3), (134, 140, 4)))
    bell = '<circle cx="80" cy="196" r="8" fill="%s"/><path d="M72 196 h16" stroke="%s" stroke-width="2"/>' % (YELLOW, INK)
    return frame("corrode", "#eef6f6", '<path d="M0 60 q30 -10 60 0 t60 0 t60 0 t60 0" stroke="#9fd6ff" stroke-width="4" fill="none"/>' + b + spots + bell + text(54, 186, "clink", 11, GRAY, 900) + text(200, 40, "salt air", 11, BLUE, 800), "#dcd6c8", 200)

@scene("detachment")
def _():
    a, h, _a = person(50, 214, 0.75, RED, "angry", arms=[("R", -30, 30)])
    b, h2, _b = person(130, 214, 0.75, BLUE, "angry", arms=[("L", 210, 30)])
    bolt = '<path d="M86 90 l-8 14 h10 l-8 14" stroke="%s" stroke-width="3" fill="none"/>' % RED
    sofa = '<rect x="168" y="150" width="64" height="50" rx="10" fill="%s"/>' % PURPLE
    return frame("detachment", "#f4f0ea", a + b + bolt + sofa + cat(190, 160, 0.75, eyes="closed") + text(200, 90, "…", 22, GRAY, 900), "#e3ddd0", 214)

@scene("dilution")
def _():
    glass = '<path d="M80 60 H160 L150 200 H90Z" fill="#fff" stroke="#b8c8de" stroke-width="3"/><path d="M84 110 H156 L150 198 H90Z" fill="#ffe7c2"/>'
    tap = '<path d="M150 10 h40 v14 h-20 v10" stroke="%s" stroke-width="8" fill="none"/>' % GRAY + '<path d="M170 34 V110" stroke="#9fd6ff" stroke-width="6"/>'
    o = '<circle cx="50" cy="160" r="20" fill="%s"/><path d="M50 142 l4 -8" stroke="%s" stroke-width="3"/>' % (ORANGE, GREEN)
    return frame("dilution", "#eef6ff", glass + tap + o + text(50, 204, "ORANGE?", 10, ORANGE, 900) + text(200, 160, "+water", 12, BLUE, 900), "#dbe4f5", 210)

@scene("duplicate")
def _():
    m = '<rect x="70" y="80" width="100" height="70" rx="8" fill="%s"/><rect x="80" y="92" width="40" height="14" rx="3" fill="#2c3157"/>' % GRAY + text(150, 104, "COPY", 9, "#fff", 900)
    orig = key_(40, 60, 1)
    copies = key_(70, 190, 0.8, YELLOW, -10) + key_(130, 196, 0.8, YELLOW, 6) + key_(190, 186, 0.8, YELLOW, -4)
    return frame("duplicate", "#fff8ee", m + orig + arrow(60, 70, 90, 88, ORANGE, 4) + arrow(120, 154, 120, 172, ORANGE, 4) + copies + text(200, 60, "×3", 18, ORANGE, 900))

@scene("fracture")
def _():
    film = '<rect x="40" y="20" width="160" height="190" rx="8" fill="#1d2133"/>'
    bone = '<g stroke="#e8f0ff" stroke-width="16" stroke-linecap="round"><path d="M120 40 V100"/><path d="M120 116 V180"/></g><circle cx="110" cy="38" r="12" fill="#e8f0ff"/><circle cx="130" cy="38" r="12" fill="#e8f0ff"/><circle cx="110" cy="182" r="12" fill="#e8f0ff"/><circle cx="130" cy="182" r="12" fill="#e8f0ff"/>'
    crack = '<path d="M106 102 l8 6 l-6 4 l10 6 l-4 4" stroke="%s" stroke-width="4" fill="none"/>' % RED
    return frame("fracture", "#e6ecf5", film + bone + crack + '<circle cx="120" cy="108" r="26" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="6 4"/>' % RED + text(196, 204, "X-ray", 12, GRAY, 900, "end"))

@scene("gaudy")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 1.0, "#ff2fb0", "proud", arms=[("L", 150, 30), ("R", 30, 30)])
    flowers = "".join('<circle cx="%s" cy="%s" r="6" fill="%s"/><circle cx="%s" cy="%s" r="2" fill="#fff"/>' % (x, y, c, x, y) for x, y, c in ((104, 170, YELLOW), (130, 160, "#3dff8a"), (116, 196, "#3dd6ff"), (142, 186, YELLOW), (98, 190, "#ff6a00")))
    glare = "".join('<path d="M%s %s l%s %s" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (120 + 74 * math.cos(math.radians(a)), 160 + 74 * math.sin(math.radians(a)), f(14 * math.cos(math.radians(a))), f(14 * math.sin(math.radians(a))), YELLOW) for a in (-160, -130, -50, -20, 0, 180))
    shades = '<rect x="%s" y="%s" width="36" height="10" rx="4" fill="%s"/>' % (f(hx - 18), f(hy - 6), INK)
    p2 = P(30, 240, 0.6, GRAY, "shock")
    return frame("gaudy", "#eef6ff", glare + p + flowers + shades + p2, "#dbe4f5", 214)

@scene("menace")
def _():
    cart = '<g transform="translate(110 150)"><path d="M-30 -30 H40 L32 10 H-24Z" fill="#cbd5e1" stroke="%s" stroke-width="3"/><path d="M-30 -30 l-10 -14 h-10" stroke="%s" stroke-width="4" fill="none"/><circle cx="-16" cy="24" r="7" fill="%s"/><circle cx="26" cy="24" r="7" fill="%s"/></g>' % (GRAY, GRAY, INK, INK)
    p = P(50, 214, 0.75, ORANGE, "happy", arms=[("R", -10, 30)])
    v1 = P(190, 196, 0.6, BLUE, "shock", legs=True)
    warn = '<path d="M120 30 L144 72 H96Z" fill="%s"/>' % YELLOW + text(120, 66, "!", 22, INK, 900)
    return frame("menace", "#f2f2f5", warn + cart + p + v1 + motion(80, 140, 3) + text(196, 120, "ow!", 12, RED, 900), "#e0e0e8", 214)

@scene("paralyze")
def _():
    snow = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % ((i * 47 + i * i * 11) % 240, (i * 31 + i * i * 7) % 140) for i in range(30))
    train = '<rect x="20" y="110" width="160" height="70" rx="12" fill="%s"/>' % GREEN + "".join('<rect x="%s" y="124" width="26" height="22" rx="3" fill="#e8f4ff"/>' % (32 + i * 36) for i in range(4)) + '<path d="M20 110 Q100 90 180 110 V118 H20Z" fill="#fff"/>'
    stop = sign(150, 40, 80, 30, "STOPPED", RED, "#fff", 11, False)
    return frame("paralyze", "#cfe0f5", snow + train + stop + '<rect x="0" y="180" width="240" height="20" fill="#fff"/>', "#94a3b8", 200)

@scene("tactical")
def _():
    door = '<rect x="160" y="40" width="70" height="160" fill="#c4935e"/><rect x="166" y="48" width="58" height="30" fill="#ffe8a3"/>' + text(195, 68, "KITCHEN", 9, INK, 900)
    steam = '<path d="M180 30 q-6 -8 0 -16 M200 30 q-6 -8 0 -16" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    table = '<rect x="80" y="150" width="70" height="8" fill="%s"/><path d="M88 158 v42 M142 158 v42" stroke="%s" stroke-width="5"/>' % (BROWN, BROWN)
    p = P(100, 200, 0.7, ORANGE, "smirk")
    plates = plate(150, 120, 0.4) + '<circle cx="150" cy="114" r="7" fill="%s"/>' % ORANGE
    return frame("tactical", "#fff8ee", door + steam + p + table + plates + arrow(170, 110, 160, 116, ORANGE, 3) + '<circle cx="40" cy="60" r="14" fill="none" stroke="%s" stroke-width="3"/><path d="M40 46 v28 M26 60 h28" stroke="%s" stroke-width="2"/>' % (RED, RED), "#f1e2c9", 200)

@scene("admiration")
def _():
    bowl = ramen_bowl(120, 140, 1.3)
    eater = P(120, 120, 0.6, ORANGE, "proud")
    fans = ""
    for x, c in ((30, BLUE), (210, GREEN)):
        fans += P(x, 214, 0.65, c, "love")
    return frame("admiration", "#fff3ea", eater + bowl + fans + star(60, 40, 10) + star(180, 40, 10) + text(120, 30, "WOW!", 16, ORANGE, 900), "#f3dccb", 214)

@scene("perspire")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, BLUE, "scared")
    drops = sweat(hx + 24, hy - 20) + sweat(hx - 30, hy - 10) + sweat(hx + 30, hy + 6)
    door = '<rect x="150" y="50" width="80" height="150" fill="#c4935e"/>'
    pr = P(190, 214, 0.85, GRAY, "neutral", hairstyle="bald")
    tie = '<path d="M190 140 l-5 6 l5 24 l5 -24z" fill="%s"/>' % RED
    return frame("perspire", "#f2f6ff", door + pr + tie + p + drops, "#dbe4f5", 214)

@scene("posture")
def _():
    good = P(70, 214, 0.85, GREEN, "proud")
    line = '<path d="M70 40 V214" stroke="%s" stroke-width="2" stroke-dasharray="5 5"/>' % GREEN
    bad = '<g transform="rotate(25 170 214)">%s</g>' % P(170, 214, 0.85, GRAY, "tired")
    return frame("posture", "#f6f8f2", line + good + check(70, 30, 0.7) + bad + cross(196, 40, 0.6), "#e4ead8", 214)

@scene("rampage")
def _():
    mess = '<path d="M20 190 l30 -4 l-10 10Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M180 186 l26 2 l-6 10Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + pot(60, 120, 0.8) + '<ellipse cx="160" cy="196" rx="20" ry="4" fill="#ffd27a"/>'
    shelf = '<rect x="20" y="70" width="200" height="8" fill="%s"/>' % BROWN + plate(60, 66, 0.4) + '<g transform="rotate(30 140 60)">%s</g>' % plate(140, 60, 0.4)
    m = monkey(120, 190, 1.2) + banana(150, 120, 0.6, YELLOW, -30)
    return frame("rampage", "#fff3ea", shelf + mess + m + motion(90, 150, 3) + text(190, 40, "CRASH!", 14, RED, 900), "#f3dccb", 200)

@scene("referral")
def _():
    doc = P(60, 214, 0.85, "#fff", "smile", arms=[("R", -10, 40)])
    cross_ = '<path d="M52 158 h12 M58 152 v12" stroke="%s" stroke-width="3"/>' % RED
    env = envelope(130, 120, 1.0)
    arr = arrow(150, 120, 190, 120, ORANGE, 5)
    sp = '<rect x="180" y="60" width="54" height="80" rx="6" fill="#e8f4ff" stroke="%s" stroke-width="3"/>' % BLUE + text(207, 90, "SPECIAL", 8, BLUE, 900) + text(207, 102, "-IST", 8, BLUE, 900) + '<path d="M200 116 h14 M207 109 v14" stroke="%s" stroke-width="4"/>' % RED
    return frame("referral", "#f2f6ff", doc + cross_ + env + arr + sp, "#dbe4f5", 214)

@scene("renounce")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, BLUE, "proud", arms=[("R", -10, 40)])
    hand = '<rect x="%s" y="%s" width="8" height="24" rx="4" fill="%s"/>' % (f(h["R"][0] + 2), f(h["R"][1] - 22), SKIN)
    sweets = cake_(170, 120, 1.4) + cookie(200, 170, 12) + '<circle cx="150" cy="170" r="10" fill="%s"/>' % PINK
    no = '<circle cx="176" cy="140" r="54" fill="none" stroke="%s" stroke-width="6"/><path d="M138 102 L214 178" stroke="%s" stroke-width="6"/>' % (RED, RED)
    return frame("renounce", "#fff8ee", sweets + no + p + hand + text(70, 40, "NO MORE!", 14, BLUE, 900), "#f1e2c9", 214)

@scene("stunt")
def _():
    ramp = '<path d="M0 200 L90 200 Q110 200 110 160 V200Z" fill="#94a3b8"/>'
    board = '<g transform="rotate(-30 150 110)"><rect x="120" y="120" width="60" height="8" rx="4" fill="%s"/><circle cx="130" cy="132" r="5" fill="%s"/><circle cx="170" cy="132" r="5" fill="%s"/></g>' % (RED, INK, INK)
    p = '<g transform="rotate(-20 150 110)">%s</g>' % P(150, 120, 0.6, ORANGE, "happy", arms=[("L", -150, 26), ("R", -30, 26)])
    arc = '<path d="M100 160 Q150 20 200 150" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="6 6"/>' % GRAY
    return frame("stunt", "#eef6ff", ramp + arc + board + p + star(60, 50, 10) + star(210, 70, 8), "#d8d8d8", 200)

@scene("sublime")
def _():
    cake = '<path d="M60 170 L180 170 L180 130 L60 110Z" fill="#fff3c4"/><path d="M60 110 L180 130 L180 122 L60 102Z" fill="#ffd27a"/><path d="M60 170 h120 v10 h-120Z" fill="#c4935e"/>'
    fork = '<path d="M120 100 V40 M112 40 V56 M120 40 V56 M128 40 V56 M112 56 h16" stroke="%s" stroke-width="4" fill="none"/>' % GRAY
    sparkle = star(40, 60, 12) + star(200, 50, 14) + star(200, 120, 8) + star(30, 140, 8)
    return frame("sublime", "#fff3ea", '<circle cx="120" cy="130" r="90" fill="#fff6c2" opacity=".6"/>' + cake + fork + sparkle + text(120, 214, "mmm…", 16, ORANGE, 900), "#f3dccb", 196)

@scene("unravel")
def _():
    sweater = '<path d="M30 40 L60 30 H90 L120 40 L130 80 L110 84 V140 H40 V84 L20 80Z" fill="%s"/>' % RED
    thread_ = '<path d="M90 140 C100 170 140 160 150 190 C156 206 180 200 190 190" stroke="%s" stroke-width="4" fill="none"/>' % RED
    holes = '<path d="M60 140 L70 120 L80 140" fill="#fff8ee"/>'
    c = cat(170, 200, 0.85)
    ball = '<circle cx="200" cy="180" r="12" fill="%s"/><path d="M190 176 q10 6 20 0 M192 186 q8 -6 16 0" stroke="#b02a2f" stroke-width="2" fill="none"/>' % RED
    return frame("unravel", "#fff8ee", sweater + holes + thread_ + c + ball, "#f1e2c9", 200)


def bee(x, y, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return '<g transform="%s"><ellipse cx="-2" cy="-12" rx="7" ry="6" fill="#e8f4ff" opacity=".9"/><ellipse cx="0" cy="0" rx="12" ry="8" fill="%s"/><path d="M-4 -7 v14 M3 -7 v14" stroke="%s" stroke-width="3"/><circle cx="11" cy="-1" r="1.6" fill="%s"/></g>' % (t, YELLOW, INK, INK)
def gavel(x, y, s=1, rot=-30):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-4" y="0" width="8" height="54" rx="3" fill="%s"/><rect x="-24" y="-16" width="48" height="20" rx="5" fill="#7a4f2f"/></g>' % (x, y, rot, s, BROWN)
def boom(x, y, s=1):
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5); r = 50 if i % 2 == 0 else 28
        pts.append("%s,%s" % (f(r * math.cos(a)), f(r * math.sin(a))))
    return '<g transform="translate(%s %s) scale(%s)"><polygon points="%s" fill="%s"/><polygon points="%s" fill="%s" transform="scale(.6)"/></g>' % (x, y, s, " ".join(pts), ORANGE, " ".join(pts), YELLOW)
def shoe(x, y, s=1, c=BLUE, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, y, -s if flip else s, s)
    return '<g transform="%s"><path d="M-18 0 V-14 Q-18 -20 -10 -20 H-2 Q2 -10 14 -8 Q20 -6 20 0Z" fill="%s"/><rect x="-18" y="-2" width="38" height="5" rx="2" fill="#fff"/></g>' % (t, c)
def baby(x, y, s=1, face="sad"):
    return '<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="10" rx="22" ry="16" fill="#cfe7ff"/><circle cx="0" cy="-10" r="16" fill="%s"/><path d="M-2 -26 q4 -6 6 0" stroke="%s" stroke-width="2" fill="none"/>%s</g>' % (x, y, s, SKIN, HAIR, face_mini(face))
def face_mini(kind):
    if kind == "sad":
        return '<path d="M-9 -12 q3 -3 6 0 M3 -12 q3 -3 6 0" stroke="%s" stroke-width="2" fill="none"/><ellipse cx="0" cy="-2" rx="4" ry="3" fill="%s"/><path d="M-8 -9 v8 M8 -9 v8" stroke="#7cc4ff" stroke-width="2"/>' % (INK, INK)
    return '<path d="M-9 -11 q3 3 6 0 M3 -11 q3 3 6 0" stroke="%s" stroke-width="2" fill="none"/><path d="M-3 -3 q3 3 6 0" stroke="%s" stroke-width="2" fill="none"/>' % (INK, INK)
def truck(x, y, s=1, c=GRAY):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-60" y="-50" width="80" height="50" rx="4" fill="%s"/><path d="M20 -34 H40 L52 -16 V0 H20Z" fill="%s"/><path d="M26 -30 H38 L46 -18 H26Z" fill="#dbeafe"/><circle cx="-40" cy="2" r="9" fill="%s"/><circle cx="34" cy="2" r="9" fill="%s"/></g>' % (x, y, s, c, BLUE, INK, INK)
def bottle_(x, y, c=RED, cap=WHITE, label=""):
    return '<path d="M%s %s h24 v-44 q0 -10 -6 -14 v-8 h-12 v8 q-6 4 -6 14Z" fill="%s"/><rect x="%s" y="%s" width="12" height="8" rx="2" fill="%s"/>' % (f(x - 12), f(y), c, f(x - 6), f(y - 74), cap) + (text(x, y - 20, label, 8, "#fff", 900) if label else "")


@scene("brag")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.9, ORANGE, "proud", arms=[("L", 120, 26), ("R", 60, 26)])
    nose_up = '<path d="M%s %s l10 -4" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (f(hx + 4), f(hy + 4), INK)
    b = bubble(90, 30, 110, 40, "I'm the BEST!", "L", 13)
    other = P(196, 214, 0.7, GRAY, "tired")
    return frame("brag", "#fff8ee", p + b + other + text(196, 110, "…", 18, GRAY, 900) + star(40, 60, 10), "#f1e2c9", 214)

@scene("congregate")
def _():
    heat = '<rect x="96" y="120" width="48" height="80" rx="6" fill="%s"/>' % RED + "".join('<path d="M104 %s h32" stroke="#ffb3b3" stroke-width="4"/>' % y for y in range(134, 190, 12)) + '<path d="M110 110 q-6 -8 0 -16 M130 110 q-6 -8 0 -16" stroke="%s" stroke-width="3" fill="none"/>' % ORANGE
    ppl = P(40, 214, 0.7, BLUE, "happy") + P(76, 220, 0.6, GREEN, "happy") + P(170, 220, 0.6, PINK, "happy") + P(206, 214, 0.7, PURPLE, "happy")
    snow = "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % ((i * 53 + i * i * 7) % 240, (i * 17 + i * i * 5) % 60) for i in range(14))
    return frame("congregate", "#dfe9f7", snow + heat + ppl + arrow(20, 120, 60, 130, GRAY, 3) + arrow(220, 120, 180, 130, GRAY, 3), "#c9d6ea", 214)

@scene("disdain")
def _():
    chef = person(90, 214, 0.95, "#fff", "angry", arms=[("R", 10, 34)])
    p, h, (hx, hy, hr) = chef
    hat = chef_hat(hx, hy - hr - 6, 0.9)
    look = '<path d="M%s %s l14 6" stroke="%s" stroke-width="3"/>' % (f(hx + 6), f(hy + 8), INK)
    jar = '<rect x="160" y="140" width="40" height="56" rx="6" fill="#7a4f2f"/><rect x="156" y="132" width="48" height="12" rx="3" fill="%s"/><rect x="164" y="156" width="32" height="20" fill="#fff"/>' % RED + text(180, 170, "INSTANT", 7, INK, 900)
    return frame("disdain", "#f2f2f5", p + hat + look + jar + text(150, 80, "hmph.", 16, GRAY, 900), "#e0e0e8", 196)

@scene("ecstatic")
def _():
    p, h, (hx, hy, hr) = person(80, 190, 0.85, PINK, "love", arms=[("L", -130, 36), ("R", -50, 36)])
    bar = '<rect x="140" y="130" width="90" height="70" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(185, 124, "DESSERT BAR", 10, PINK, 900) + cake_(160, 156, 0.7) + '<circle cx="190" cy="150" r="8" fill="%s"/><circle cx="210" cy="160" r="8" fill="#8a5a36"/>' % PINK + cookie(196, 182, 9)
    return frame("ecstatic", "#fff0f6", p + bar + star(40, 40, 12) + star(130, 30, 10) + star(110, 90, 7), "#f5d6e3", 210)

@scene("empathy")
def _():
    desk = '<rect x="20" y="160" width="110" height="10" fill="%s"/><path d="M30 170 v30 M120 170 v30" stroke="%s" stroke-width="5"/>' % (BROWN, BROWN)
    sleeper = P(70, 190, 0.7, BLUE, "sleep")
    arm = '<path d="M50 150 h40" stroke="%s" stroke-width="10" stroke-linecap="round"/>' % BLUE
    t, h, (hx, hy, hr) = person(170, 214, 0.85, GREEN, "sad", arms=[("L", 200, 50)])
    hearts = heart(120, 70, 0.8, PINK) + heart(146, 56, 0.6, PINK)
    return frame("empathy", "#f6f8f2", sleeper + arm + desk + zzz(80, 90) + t + hearts, "#e4ead8", 200)

@scene("entice")
def _():
    tray = '<ellipse cx="60" cy="140" rx="44" ry="10" fill="%s"/>' % GRAY + "".join(cookie(36 + i * 24, 132, 10) for i in range(3)) + sign(30, 160, 60, 22, "FREE", GREEN, "#fff", 12)
    smell = '<path d="M60 120 C80 80 120 120 150 80 C160 66 170 70 176 80" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="2 8" stroke-linecap="round"/>' % ORANGE
    p, h, (hx, hy, hr) = person(190, 214, 0.85, PURPLE, "love", arms=[("L", 190, 30)])
    return frame("entice", "#fff8ee", tray + smell + p + motion(220, 150, 3, GRAY, 14), "#f1e2c9", 214)

@scene("imposing")
def _():
    bld = '<rect x="30" y="60" width="180" height="140" fill="#e8e2d4"/><path d="M20 64 L120 14 L220 64Z" fill="#cfc6b0"/>' + "".join('<rect x="%s" y="74" width="14" height="116" fill="#fff"/>' % (44 + i * 32) for i in range(6)) + '<rect x="20" y="190" width="200" height="10" fill="#cfc6b0"/>'
    p = P(120, 214, 0.28, ORANGE, "surprised")
    return frame("imposing", "#e6f0ff", bld + p + text(120, 52, "LIBRARY", 11, INK, 900), "#cfd8e6", 210)

@scene("inept")
def _():
    lines = "".join('<path d="M%s 120 V200" stroke="#fff" stroke-width="4"/>' % x for x in (30, 90, 150, 210))
    c = '<g transform="rotate(35 120 160)">%s</g>' % car(120, 160, 1.1, BLUE)
    return frame("inept", "#eef0f5", '<rect x="0" y="110" width="240" height="90" fill="#7b8596"/>' + lines + c + text(60, 60, "Parked!", 16, ORANGE, 900) + text(190, 70, "?!", 18, RED, 900))

@scene("alignment")
def _():
    rows = ""
    for r in range(3):
        for c in range(4):
            x = 30 + c * 52; y = 80 + r * 44
            rows += '<rect x="%s" y="%s" width="36" height="20" rx="3" fill="%s"/><path d="M%s %s v14 M%s %s v14" stroke="%s" stroke-width="3"/>' % (x, y, BROWN, x + 4, y + 20, x + 32, y + 20, BROWN)
    guide = '<path d="M20 74 H220 M20 118 H220 M20 162 H220" stroke="%s" stroke-width="2" stroke-dasharray="5 5"/>' % GREEN
    return frame("alignment", "#f6f8f2", guide + rows + check(200, 40, 0.8) + '<path d="M40 40 h120" stroke="%s" stroke-width="4"/><path d="M40 34 v12 M160 34 v12" stroke="%s" stroke-width="4"/>' % (BLUE, BLUE), "#e4ead8", 214)

@scene("banish")
def _():
    door = '<rect x="20" y="40" width="80" height="160" fill="#c4935e"/><rect x="100" y="40" width="10" height="160" fill="#2c1f14"/>' + text(60, 70, "KITCHEN", 10, INK, 900)
    hand = '<rect x="96" y="120" width="30" height="12" rx="6" fill="%s"/>' % SKIN
    c = cat(170, 200, 0.85)
    butter = '<rect x="196" y="140" width="22" height="12" rx="2" fill="#ffe27a"/>'
    return frame("banish", "#fff8ee", door + hand + c + arrow(120, 110, 150, 110, RED, 4) + text(160, 40, "OUT!", 18, RED, 900) + motion(140, 170, 3), "#f1e2c9", 200)

@scene("bounce")
def _():
    path_ = '<path d="M20 40 Q40 200 70 190 Q100 90 130 190 Q150 120 180 150" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="6 6"/>' % GRAY
    ball = '<circle cx="170" cy="140" r="12" fill="%s"/>' % ORANGE
    bag = '<path d="M160 160 h50 l-6 40 h-38Z" fill="%s"/><path d="M168 160 q17 -24 34 0" stroke="%s" stroke-width="4" fill="none"/>' % (BLUE, BLUE)
    marks = '<path d="M60 196 l-6 4 M80 196 l6 4 M120 196 l-6 4 M140 196 l6 4" stroke="%s" stroke-width="2"/>' % GRAY
    return frame("bounce", "#eef6ff", path_ + marks + bag + ball + check(200, 60, 0.6), "#dbe4f5", 200)

@scene("condemn")
def _():
    bench = '<rect x="20" y="120" width="200" height="80" fill="%s"/>' % BROWN
    judge, h, (hx, hy, hr) = person(120, 130, 0.8, INK, "angry", arms=[("R", -60, 30)])
    g = gavel(h["R"][0] + 4, h["R"][1] - 10, 0.8, -40)
    return frame("condemn", "#f2ede4", judge + bench + g + text(120, 170, "GUILTY", 22, "#fff", 900) + '<path d="M200 60 l10 -6 M204 76 l12 0 M200 92 l10 6" stroke="%s" stroke-width="3"/>' % RED)

@scene("detonate")
def _():
    bm = boom(80, 140, 1.4) + text(80, 148, "BOOM", 18, RED, 900)
    wire = '<path d="M120 170 C150 196 170 196 190 180" stroke="%s" stroke-width="3" fill="none"/>' % INK
    box_ = '<rect x="180" y="170" width="40" height="28" rx="3" fill="%s"/><path d="M200 170 V150 M188 150 h24" stroke="%s" stroke-width="5"/>' % (RED, INK)
    return frame("detonate", "#f2ede4", bm + wire + box_ + text(200, 40, "safe", 12, GREEN, 900), "#d9cfbf", 200)

@scene("emulate")
def _():
    a = P(70, 214, 0.85, BLUE, "proud", arms=[("R", -60, 30)]) + crown(70, 80, 0.8)
    b = P(170, 214, 0.85, ORANGE, "think", arms=[("R", -60, 30)])
    pc1 = '<rect x="20" y="190" width="40" height="12" rx="6" fill="%s"/>' % PINK
    pc2 = '<rect x="190" y="190" width="40" height="12" rx="6" fill="%s"/>' % PINK
    return frame("emulate", "#f6f2ff", a + b + pc1 + pc2 + arrow(110, 120, 130, 120, PURPLE, 4) + text(120, 40, "same!", 14, PURPLE, 900), "#e4def5", 214)

@scene("manuscript")
def _():
    st = "".join('<rect x="%s" y="%s" width="110" height="140" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (60 - i * 4, 40 + i * 4) for i in range(3))
    lines = "".join('<path d="M58 %s q8 -4 16 0 t16 0 t16 0 t16 0 t16 0" stroke="#5a6b8a" stroke-width="2" fill="none"/>' % y for y in range(70, 170, 14))
    pen = '<g transform="rotate(30 190 120)"><rect x="184" y="60" width="12" height="70" rx="3" fill="%s"/><path d="M184 130 h12 l-6 12z" fill="%s"/></g>' % (BLUE, INK)
    return frame("manuscript", "#f5f2ec", st + lines + text(108, 60, "CHAPTER 1", 10, INK, 900) + pen)

@scene("peculiar")
def _():
    box_ = '<rect x="90" y="150" width="60" height="40" rx="6" fill="%s"/><rect x="86" y="144" width="68" height="10" rx="3" fill="%s"/>' % (GREEN, "#1f8a50")
    smell = '<path d="M100 140 q-8 -12 0 -24 q8 -12 0 -24 M120 140 q-8 -12 0 -24 q8 -12 0 -24 M140 140 q-8 -12 0 -24 q8 -12 0 -24" stroke="#9ab86a" stroke-width="4" fill="none"/>'
    a, h, (hx, hy, hr) = person(36, 214, 0.65, BLUE, "shock")
    b, h2, (hx2, hy2, hr2) = person(204, 214, 0.65, PINK, "worried")
    pinch = '<circle cx="%s" cy="%s" r="5" fill="%s"/><circle cx="%s" cy="%s" r="5" fill="%s"/>' % (f(hx), f(hy + 4), SKIN2, f(hx2), f(hy2 + 4), SKIN2)
    return frame("peculiar", "#f6f2ff", box_ + smell + a + b + pinch + text(120, 40, "?!", 18, PURPLE, 900), "#e4def5", 196)

@scene("subordinate")
def _():
    boss = '<rect x="90" y="30" width="60" height="40" rx="6" fill="%s"/>' % BLUE + P(120, 66, 0.35, BLUE, "smile")
    lines = '<path d="M120 70 V100 M50 100 H190 M50 100 V130 M120 100 V130 M190 100 V130" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    subs = "".join('<rect x="%s" y="130" width="50" height="36" rx="6" fill="%s"/>' % (x - 25, "#e8f4ff") + P(x, 162, 0.3, c, "smile") for x, c in ((50, GREEN), (120, ORANGE), (190, PINK)))
    return frame("subordinate", "#f2f6ff", lines + '<rect x="90" y="30" width="60" height="40" rx="6" fill="#ffe8a3"/>' + P(120, 66, 0.35, BLUE, "smile") + crown(140, 34, 0.35) + subs + arrow(220, 60, 220, 150, GRAY, 3))

@scene("additive")
def _():
    bread = '<path d="M50 190 V110 Q50 70 120 70 Q190 70 190 110 V190Z" fill="#e8b86f"/><path d="M60 186 V114 Q60 82 120 82 Q180 82 180 114 V186Z" fill="#fff1d6"/>'
    mold = "".join('<circle cx="%s" cy="%s" r="%s" fill="#7fb36b" opacity=".8"/>' % (x, y, r) for x, y, r in ((90, 120, 10), (140, 150, 14), (160, 110, 8), (100, 170, 8)))
    lbl = sign(20, 20, 130, 28, "NO ADDITIVES", GREEN, "#fff", 12, False)
    return frame("additive", "#fff8ee", bread + mold + lbl + text(200, 50, "FRI", 14, RED, 900), "#f1e2c9", 196)

@scene("adrift")
def _():
    water = '<rect x="0" y="130" width="240" height="110" fill="#7fb8e8"/><path d="M0 140 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none"/>'
    boat = '<path d="M80 140 H170 L156 166 H94Z" fill="%s"/>' % BROWN
    rope = '<path d="M170 146 q20 10 30 -4 q6 -8 14 -2" stroke="#d6b27a" stroke-width="3" fill="none"/>'
    d = duck(124, 142, 1.0)
    pier = '<rect x="0" y="110" width="40" height="20" fill="%s"/><path d="M30 130 V170" stroke="%s" stroke-width="6"/>' % (BROWN, BROWN)
    return frame("adrift", "#e6f2ff", water + pier + boat + d + rope + text(140, 60, "~?~", 16, BLUE, 900) + arrow(180, 190, 220, 190, "#fff", 4))

@scene("blink")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 1.0, BLUE, "smile", hairstyle="bald")
    cover = '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(hx), f(hy), f(hr), SKIN)
    hair_ = '<path d="M%s %s C%s %s %s %s %s %s C%s %s %s %s %s %s Z" fill="%s"/>' % (f(hx - hr), f(hy - 2), f(hx - hr), f(hy - hr * 1.3), f(hx + hr), f(hy - hr * 1.3), f(hx + hr), f(hy - 2), f(hx + hr * 0.6), f(hy - hr * 0.55), f(hx - hr * 0.6), f(hy - hr * 0.55), f(hx - hr), f(hy - 2), HAIR)
    eyes = '<path d="M%s %s q4 3 8 0 M%s %s q4 3 8 0" stroke="%s" stroke-width="3" fill="none"/><path d="M%s %s q4 3 8 0" stroke="%s" stroke-width="2" fill="none"/>' % (f(hx - 12), f(hy - 2), f(hx + 4), f(hy - 2), INK, f(hx - 4), f(hy + 10), INK)
    c = cat(160, 214, 1.1)
    stare = '<path d="M100 100 H170" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % GRAY
    return frame("blink", "#fff8ee", stare + p + cover + hair_ + eyes + c + text(70, 40, "blink", 14, ORANGE, 900) + '<path d="M%s %s l-6 -6 M%s %s l0 -8 M%s %s l6 -6" stroke="%s" stroke-width="2"/>' % (f(hx - 8), f(hy - 10), f(hx), f(hy - 12), f(hx + 8), f(hy - 10), ORANGE), "#f1e2c9", 214)

@scene("customary")
def _():
    step = '<rect x="0" y="150" width="240" height="20" fill="#d9c7a8"/><rect x="0" y="170" width="240" height="70" fill="#b8a07a"/>'
    shoes = "".join(shoe(30 + i * 46, 194, 0.8, c) + shoe(48 + i * 46, 194, 0.8, c) for i, c in enumerate((BLUE, RED, GREEN, ORANGE)))
    door = '<rect x="80" y="20" width="80" height="130" fill="#e8dccb" stroke="%s" stroke-width="4"/>' % BROWN
    return frame("customary", "#f5efe6", door + step + shoes + sign(170, 30, 60, 36, "Shoes", YELLOW, INK, 11, False) + text(200, 80, "OFF", 12, RED, 900))

@scene("gravitate")
def _():
    table = '<rect x="140" y="140" width="90" height="10" fill="%s"/><path d="M150 150 v50 M220 150 v50" stroke="%s" stroke-width="5"/>' % (BROWN, BROWN) + burger(160, 128, 0.6) + cake_(200, 128, 0.8)
    p = P(80, 214, 0.8, ORANGE, "love")
    arcs = "".join('<path d="M%s %s Q%s %s %s %s" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="4 5"/>' % (110, 120 + i * 20, 130, 110 + i * 20, 140, 130 + i * 5, PINK) for i in range(3))
    return frame("gravitate", "#fff3ea", table + arcs + p + arrow(110, 196, 136, 196, PINK, 4) + '<circle cx="190" cy="120" r="40" fill="#ffe08a" opacity=".3"/>', "#f3dccb", 214)

@scene("ignorance")
def _():
    p = P(80, 214, 0.9, GREEN, "calm")
    hammock_ = '<path d="M20 150 Q80 200 140 150" stroke="%s" stroke-width="8" fill="none"/>' % ORANGE
    cal = calendar(190, 80, 1.1, False) + '<circle cx="190" cy="86" r="16" fill="none" stroke="%s" stroke-width="4"/>' % RED + text(190, 132, "DEADLINE", 10, RED, 900)
    return frame("ignorance", "#eef8f1", cal + p + text(60, 60, "la la la ♪", 13, GREEN, 900), "#d4ecdd", 214)

@scene("instigate")
def _():
    pil = lambda x, y, r: '<rect x="%s" y="%s" width="36" height="24" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="2" transform="rotate(%s %s %s)"/>' % (x - 18, y - 12, r, x, y)
    a, h, _a = person(60, 214, 0.8, ORANGE, "smirk", arms=[("R", -60, 34)])
    b = P(180, 214, 0.8, BLUE, "surprised")
    return frame("instigate", "#f6f2ff", a + pil(h["R"][0] + 10, h["R"][1] - 10, -20) + b + pil(140, 90, 30) + motion(126, 90, 3, GRAY) + text(80, 40, "START!", 14, RED, 900) + pil(30, 60, 10), "#e4def5", 214)

@scene("repeal")
def _():
    s = sign(30, 40, 180, 70, "NO SNACKS", RED, "#fff", 22)
    x_ = '<path d="M40 50 L200 104 M200 50 L40 104" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % INK
    cheer = P(60, 214, 0.6, GREEN, "happy", arms=[("L", -120, 26), ("R", -60, 26)]) + P(180, 214, 0.6, PINK, "happy", arms=[("L", -120, 26), ("R", -60, 26)])
    return frame("repeal", "#eef6ff", s + x_ + cheer + chips(120, 190, 0.6), "#dbe4f5", 214)

@scene("stationary")
def _():
    t = truck(150, 170, 1.0)
    c = car(66, 180, 0.8, RED)
    bump = '<path d="M94 156 l6 -6 M96 168 l8 0 M94 180 l6 6" stroke="%s" stroke-width="3"/>' % ORANGE
    return frame("stationary", "#eef0f5", t + c + bump + turtle(60, 120, 0.8) + text(60, 80, "slow…", 12, GRAY, 900) + text(150, 100, "PARKED", 12, INK, 900), "#b8bfcc", 190)

@scene("thrust")
def _():
    a, h, _a = person(60, 214, 0.85, ORANGE, "worried", arms=[("R", 0, 50)])
    rep = '<rect x="%s" y="%s" width="30" height="38" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0]), f(h["R"][1] - 19))
    b = P(190, 214, 0.85, BLUE, "surprised")
    return frame("thrust", "#fff8ee", a + rep + b + motion(96, 130, 3, GRAY) + clock(120, 50, 16, (0, -0.7), (-0.1, -0.7)) + text(160, 54, "11:59", 12, RED, 900), "#f1e2c9", 214)

@scene("utensil")
def _():
    rack = '<rect x="20" y="40" width="200" height="8" rx="4" fill="%s"/>' % GRAY
    items = ('<path d="M50 48 V150" stroke="%s" stroke-width="5"/><ellipse cx="50" cy="160" rx="14" ry="10" fill="%s"/>' % (GRAY, GRAY) +
             '<path d="M100 48 V140" stroke="%s" stroke-width="5"/><rect x="88" y="140" width="24" height="34" rx="4" fill="%s"/>' % (BROWN, BROWN) +
             '<path d="M150 48 V120" stroke="%s" stroke-width="5"/><path d="M150 120 C134 140 136 176 150 176 C164 176 166 140 150 120Z M150 120 V176 M142 130 C138 150 142 170 150 176 M158 130 C162 150 158 170 150 176" stroke="%s" stroke-width="2" fill="none"/>' % (GRAY, GRAY) +
             '<path d="M196 48 V110" stroke="%s" stroke-width="5"/><path d="M186 110 h20 v30 q-10 10 -20 0Z" fill="%s"/>' % (BROWN, BROWN))
    hooks = "".join('<circle cx="%s" cy="48" r="5" fill="none" stroke="%s" stroke-width="2"/>' % (x, INK) for x in (50, 100, 150, 196))
    return frame("utensil", "#f5f2ec", rack + items + hooks + pot(120, 220, 0.9), "#e7e0d2", 210)

@scene("assimilate")
def _():
    bk = book(50, 100, 1.4, BLUE)
    p, h, (hx, hy, hr) = person(170, 214, 0.9, ORANGE, "think")
    flow = "".join(text(80 + i * 22, 100 - i * 6, ch, 14, BLUE, 900) for i, ch in enumerate(("a", "b", "c", "?")))
    sponge = '<circle cx="%s" cy="%s" r="%s" fill="#ffe08a" opacity=".5"/>' % (f(hx), f(hy), f(hr + 10))
    return frame("assimilate", "#f2f6ff", bk + sponge + p + flow + arrow(80, 120, 140, 110, BLUE, 4), "#dbe4f5", 214)

@scene("crest")
def _():
    hill = '<path d="M0 200 Q120 40 240 200Z" fill="#7cc48a"/>'
    flag = '<path d="M120 80 V40" stroke="%s" stroke-width="3"/><path d="M120 40 h24 l-6 8 l6 8 h-24Z" fill="%s"/>' % (INK, RED)
    p = P(150, 104, 0.35, ORANGE, "tired")
    picnic = '<rect x="96" y="86" width="40" height="8" fill="#ffb3c7"/>' + P(100, 90, 0.3, BLUE, "happy") + P(130, 90, 0.3, GREEN, "happy")
    return frame("crest", "#e6f4ff", sun(40, 40, 16) + hill + flag + picnic + p + sweat(162, 60) + '<path d="M30 190 Q80 150 140 100" stroke="#fff" stroke-width="3" fill="none" stroke-dasharray="4 6"/>')

@scene("hereditary")
def _():
    dna = "".join('<circle cx="%s" cy="%s" r="5" fill="%s"/><circle cx="%s" cy="%s" r="5" fill="%s"/><path d="M%s %s H%s" stroke="#c7cbe0" stroke-width="2"/>' % (f(120 + 22 * math.sin(i * 0.7)), 30 + i * 12, BLUE, f(120 - 22 * math.sin(i * 0.7)), 30 + i * 12, PINK, f(120 + 22 * math.sin(i * 0.7)), 30 + i * 12, f(120 - 22 * math.sin(i * 0.7))) for i in range(12))
    par = P(50, 214, 0.85, GREEN, "smile") + '<path d="M38 112 q12 -14 24 0" stroke="%s" stroke-width="5" fill="none"/>' % "#e05a3a"
    kid = P(190, 214, 0.6, GREEN, "smile") + '<path d="M181 145 q9 -10 18 0" stroke="%s" stroke-width="4" fill="none"/>' % "#e05a3a"
    return frame("hereditary", "#f2f6ff", dna + par + kid + arrow(90, 180, 150, 180, ORANGE, 4), "#dbe4f5", 214)

@scene("initiative")
def _():
    a, h, _a = person(70, 214, 0.9, ORANGE, "proud", arms=[("R", -80, 46)])
    others = P(150, 214, 0.7, GRAY, "neutral") + P(206, 214, 0.7, GRAY, "neutral")
    return frame("initiative", "#fff8ee", a + others + bubble(100, 30, 110, 36, "I'll do it!", "L", 13) + star(h["R"][0], h["R"][1] - 16, 10), "#f1e2c9", 214)

@scene("phase")
def _():
    out = ""
    for i in range(5):
        x = 30 + i * 45; frac = i / 4.0
        out += '<circle cx="%s" cy="110" r="18" fill="#3a3f6a"/>' % x
        if i == 4:
            out += '<circle cx="%s" cy="110" r="18" fill="#fff6c2"/>' % x
        elif i > 0:
            rx = 18 * abs(1 - 2 * frac)
            sweep = 1 if frac > 0.5 else 0
            out += '<path d="M%s 92 A18 18 0 0 1 %s 128 A%s 18 0 0 %s %s 92Z" fill="#fff6c2"/>' % (x, x, f(rx), sweep, x)
    return frame("phase", "#1f2550", out + arrow(30, 160, 210, 160, GRAY, 4) + text(120, 60, "1 → 2 → 3 → 4 → 5", 11, GRAY, 800))

@scene("revoke")
def _():
    card = '<rect x="30" y="60" width="180" height="110" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="44" y="80" width="50" height="60" rx="4" fill="#cfe0ff"/>' + P(69, 140, 0.3, BLUE, "worried") + "".join('<path d="M108 %s h88" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>' % y for y in (90, 108, 126)) + text(120, 76, "LICENSE", 10, INK, 900)
    stamp = '<g transform="rotate(-18 130 120)"><rect x="70" y="100" width="130" height="40" rx="6" fill="none" stroke="%s" stroke-width="5"/>' % RED + text(135, 130, "REVOKED", 20, RED, 900) + "</g>"
    return frame("revoke", "#f2f2f5", card + stamp)

@scene("solemn")
def _():
    ppl = "".join(P(30 + i * 45, 214, 0.65, INK, "calm") for i in range(5))
    phone = '<rect x="130" y="40" width="22" height="36" rx="4" fill="%s"/>' % BLUE + text(166, 50, "♪", 18, ORANGE, 900) + text(180, 70, "♫", 16, ORANGE, 900)
    banner = '<rect x="20" y="20" width="90" height="26" rx="4" fill="#fff"/>' + text(65, 38, "CEREMONY", 11, INK, 900)
    return frame("solemn", "#e8e4dc", banner + ppl + phone + text(160, 110, "!?", 16, RED, 900), "#d4cfc2", 214)

@scene("soothe")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.95, GREEN, "calm", arms=[("L", 60, 34), ("R", 120, 34)])
    b = baby(110, 176, 0.8, "happy")
    note = text(170, 60, "♪", 20, PURPLE, 900) + text(190, 90, "shh…", 13, PURPLE, 900)
    return frame("soothe", "#f6f2ff", p + b + note + '<path d="M60 150 q-8 10 0 20 M160 150 q8 10 0 20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY, "#e4def5", 214)

@scene("swarm")
def _():
    bees = "".join(bee(20 + (i * 37) % 110, 40 + (i * i * 13) % 110, 0.8) for i in range(14))
    p = P(190, 214, 0.8, ORANGE, "scared", legs=True)
    return frame("swarm", "#eef8e6", bees + p + motion(160, 130, 3, GRAY) + '<path d="M120 90 L156 90" stroke="%s" stroke-width="3" stroke-dasharray="4 4"/>' % GRAY, "#cfe5c4", 214)

@scene("torment")
def _():
    bed = '<rect x="20" y="150" width="200" height="50" rx="10" fill="#cfe0ff"/><rect x="30" y="130" width="60" height="26" rx="12" fill="#fff"/>'
    p, h, (hx, hy, hr) = person(70, 186, 0.6, BLUE, "tired")
    blanket = '<rect x="50" y="150" width="160" height="30" rx="10" fill="%s"/>' % PURPLE
    m = mosquito(160, 70, 1.2)
    buzz = '<path d="M100 80 q20 -30 40 0 t40 -10" stroke="%s" stroke-width="2" fill="none" stroke-dasharray="4 4"/>' % GRAY
    moon = '<circle cx="210" cy="36" r="14" fill="#fff6c2"/><circle cx="216" cy="32" r="12" fill="#2a2f55"/>'
    return frame("torment", "#2a2f55", moon + bed + p + blanket + buzz + m + text(170, 120, "bzzz", 12, YELLOW, 900), "#3a3f6a", 200)

@scene("tumble")
def _():
    stairs = '<path d="M0 60 H60 V100 H110 V140 H160 V180 H240 V240 H0Z" fill="#c4b49a"/>'
    p = '<g transform="rotate(-120 140 150)">%s</g>' % P(140, 190, 0.6, ORANGE, "dizzy", arms=[("L", -150, 26), ("R", -30, 26)])
    stars_ = star(170, 120, 8) + star(190, 100, 6)
    return frame("tumble", "#f2ede4", stairs + p + stars_ + '<path d="M60 70 Q100 60 130 120" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="5 5"/>' % GRAY + text(200, 230, "oof", 14, RED, 900))

@scene("unperturbed")
def _():
    bell = '<circle cx="50" cy="50" r="22" fill="%s"/><circle cx="50" cy="50" r="8" fill="#ffe08a"/>' % RED + '<path d="M18 30 l-8 -6 M18 50 h-10 M82 30 l8 -6 M82 50 h10" stroke="%s" stroke-width="3"/>' % RED + text(50, 96, "RING!", 13, RED, 900)
    run = P(220, 214, 0.55, GRAY, "scared")
    p, h, (hx, hy, hr) = person(140, 214, 0.9, GREEN, "calm", arms=[("R", -40, 26)])
    sand = '<path d="M%s %s h30 l-4 12 h-22Z" fill="#ffd27a"/><rect x="%s" y="%s" width="30" height="5" fill="%s"/>' % (f(h["R"][0] - 6), f(h["R"][1] - 16), f(h["R"][0] - 6), f(h["R"][1] - 10), GREEN)
    return frame("unperturbed", "#fff3ea", bell + run + p + sand + text(170, 70, "munch", 12, GREEN, 900), "#f3dccb", 214)

@scene("condiment")
def _():
    out = bottle_(50, 190, RED, WHITE, "KETCHUP") + bottle_(100, 190, YELLOW, WHITE, "") + text(100, 170, "MUSTARD", 7, INK, 900) + bottle_(150, 190, "#3a2a1f", RED, "SOY") + '<rect x="176" y="150" width="34" height="40" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><circle cx="186" cy="146" r="2" fill="%s"/><circle cx="200" cy="146" r="2" fill="%s"/><rect x="176" y="140" width="34" height="12" rx="4" fill="%s"/>' % (INK, INK, GRAY) + text(193, 176, "SALT", 8, INK, 900)
    return frame("condiment", "#fff8ee", out, "#f1e2c9", 190)

@scene("dispel")
def _():
    fog = "".join(cloud(x, y, 1.0, "#cbd5e1") for x, y in ((150, 60), (190, 110), (160, 160)))
    s = sun(60, 80, 28)
    blow = "".join('<path d="M90 %s q20 -6 40 0" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (y, YELLOW) for y in (70, 90, 110))
    return frame("dispel", "#eaf4ff", fog + s + blow + arrow(200, 190, 236, 190, GRAY, 4), "#cfe0f5", 210)

@scene("diverge")
def _():
    road = '<path d="M100 240 L110 150 L40 40 H70 L120 130 L170 40 H200 L130 150 L140 240Z" fill="#94a3b8"/><path d="M120 236 V160 M110 140 L64 60 M130 140 L176 60" stroke="#fff" stroke-width="3" stroke-dasharray="8 8"/>'
    return frame("diverge", "#eef8f1", road + arrow(60, 60, 40, 30, BLUE, 5) + arrow(180, 60, 200, 30, ORANGE, 5) + P(120, 226, 0.4, GREEN, "think") + text(120, 110, "?", 18, PURPLE, 900))

@scene("eradicate")
def _():
    germ = lambda x, y, s: '<g transform="translate(%s %s) scale(%s)"><circle r="16" fill="%s"/>%s<circle cx="-5" cy="-3" r="2.5" fill="%s"/><circle cx="5" cy="-3" r="2.5" fill="%s"/></g>' % (x, y, s, GREEN, "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="3"/>' % (f(14 * math.cos(math.radians(a))), f(14 * math.sin(math.radians(a))), f(22 * math.cos(math.radians(a))), f(22 * math.sin(math.radians(a))), GREEN) for a in range(0, 360, 45)), INK, INK)
    out = germ(70, 80, 1.2) + germ(150, 70, 0.9) + germ(110, 150, 1.0) + germ(180, 150, 0.8)
    out += cross(70, 80, 0.9) + cross(150, 70, 0.7) + cross(110, 150, 0.8) + cross(180, 150, 0.6)
    return frame("eradicate", "#eef6ff", out + text(120, 214, "0%", 18, BLUE, 900))

@scene("futile")
def _():
    a, h, (hx, hy, hr) = person(70, 214, 0.85, BLUE, "worried", arms=[("R", 60, 30)])
    hidden = cookie(h["R"][0] + 6, h["R"][1], 10)
    b, h2, (hx2, hy2, hr2) = person(180, 214, 0.85, ORANGE, "happy", arms=[("L", 200, 30)])
    sniff = '<path d="M%s %s q-10 -6 -20 0 q-10 6 -20 0" stroke="%s" stroke-width="3" fill="none"/>' % (f(hx2 - 24), f(hy2 + 4), GRAY)
    return frame("futile", "#fff8ee", a + hidden + b + sniff + text(180, 40, "sniff sniff", 12, GRAY, 900) + '<path d="M%s %s l-30 40" stroke="%s" stroke-width="2" stroke-dasharray="3 4"/>' % (f(hx2 - 30), f(hy2), ORANGE), "#f1e2c9", 214)

@scene("muddle")
def _():
    cal = calendar(170, 90, 1.5, False) + text(170, 66, "MARCH", 9, "#fff", 900)
    p = P(60, 214, 0.85, ORANGE, "happy", arms=[("L", -120, 30), ("R", -60, 30)])
    b = bubble(20, 20, 110, 36, "Happy New Year!", "L", 11)
    q = text(220, 170, "?", 20, PURPLE, 900) + text(130, 170, "?", 16, PURPLE, 900)
    return frame("muddle", "#f6f2ff", cal + p + b + q, "#e4def5", 214)

@scene("noble")
def _():
    a, h, (hx, hy, hr) = person(80, 214, 0.9, PURPLE, "proud", arms=[("R", -10, 40)])
    cr = crown(hx, hy - hr - 6, 0.7)
    ck = cookie(h["R"][0] + 10, h["R"][1] - 4, 12) + '<circle cx="%s" cy="%s" r="5" fill="#fff8ee"/>' % (f(h["R"][0] + 20), f(h["R"][1] - 12))
    b = P(190, 214, 0.75, GREEN, "love")
    shine = "".join('<path d="M%s %s l%s %s" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (f(hx + 40 * math.cos(math.radians(a_))), f(hy + 40 * math.sin(math.radians(a_))), f(10 * math.cos(math.radians(a_))), f(10 * math.sin(math.radians(a_))), YELLOW) for a_ in (-160, -120, -60, -20))
    return frame("noble", "#fff8ee", shine + a + cr + ck + b, "#f1e2c9", 214)

@scene("overlap")
def _():
    v = '<circle cx="90" cy="110" r="60" fill="%s" opacity=".55"/><circle cx="150" cy="110" r="60" fill="%s" opacity=".55"/>' % (BLUE, ORANGE)
    return frame("overlap", "#f2f2f5", v + text(120, 116, "both", 13, "#fff", 900) + text(70, 196, "A", 16, BLUE, 900) + text(170, 196, "B", 16, ORANGE, 900))

@scene("reminiscent")
def _():
    bowl = '<path d="M40 160 h100 c0 30 -20 40 -50 40 c-30 0 -50 -10 -50 -40Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="90" cy="160" rx="50" ry="10" fill="#e8b86f"/>'
    steam = '<path d="M76 146 q-6 -10 0 -20 M100 146 q-6 -10 0 -20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    th = thought(170, 70, 100, 90) + '<circle cx="128" cy="130" r="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + P(170, 110, 0.4, PURPLE, "smile", hair="#d0d0d0") + '<path d="M150 72 a20 20 0 0 1 40 0" stroke="#d0d0d0" stroke-width="2" fill="none"/>'
    return frame("reminiscent", "#fff8ee", bowl + steam + th + heart(210, 26, 0.6, PINK), "#f1e2c9", 200)

@scene("saturate")
def _():
    rain = "".join('<path d="M%s %s l-5 12" stroke="#7cc4ff" stroke-width="3"/>' % ((i * 41 + i * i * 9) % 240, (i * 23 + i * i * 5) % 110) for i in range(30))
    paper = '<rect x="60" y="100" width="120" height="100" rx="3" fill="#eef4ff"/>' + "".join('<path d="M74 %s h92" stroke="#7c9cff" stroke-width="3"/>' % y for y in (118, 136, 154)) + "".join('<path d="M%s %s v%s" stroke="#7c9cff" stroke-width="3" opacity=".6"/>' % (80 + i * 18, 120 + (i % 3) * 16, 20 + (i * 7) % 30) for i in range(6))
    drips = "".join('<path d="M%s 200 q-4 8 0 12 q4 -4 0 -12z" fill="#7cc4ff"/>' % x for x in (80, 120, 160))
    return frame("saturate", "#dfe9f7", rain + paper + drips + cloud(60, 20, 1.2, "#94a3b8") + cloud(180, 16, 1.1, "#94a3b8"), "#c9d6ea", 214)


def phone_(x, y, s=1, c=INK, screen="#dbeafe"):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-16" y="-28" width="32" height="56" rx="6" fill="%s"/><rect x="-12" y="-22" width="24" height="42" rx="2" fill="%s"/></g>' % (x, y, s, c, screen)
def building(x, y, w, h, c="#cfd8e6", win="#fff6c2"):
    out = '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (x, y, w, h, c)
    for r in range(int((h - 20) // 22)):
        for k in range(int((w - 10) // 20)):
            out += '<rect x="%s" y="%s" width="10" height="12" fill="%s"/>' % (x + 10 + k * 20, y + 12 + r * 22, win)
    return out
def ribbon(x, y, s=1, c=RED):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-8 6 L-14 30 L-4 24 L0 34 L4 6Z M8 6 L14 30 L4 24 L0 34 L-4 6Z" fill="%s"/><circle r="14" fill="%s"/><circle r="8" fill="%s"/></g>' % (x, y, s, c, YELLOW, "#ffe08a")
def jar_(x, y, c=RED, label=""):
    return '<rect x="%s" y="%s" width="50" height="56" rx="8" fill="%s"/><rect x="%s" y="%s" width="56" height="14" rx="3" fill="%s"/><rect x="%s" y="%s" width="36" height="22" rx="3" fill="#fff"/>' % (x - 25, y - 56, c, x - 28, y - 68, "#fff3c4", x - 18, y - 40) + (text(x, y - 25, label, 9, c, 900) if label else "")


@scene("absorb")
def _():
    cake = '<path d="M50 190 V140 H190 V190Z" fill="#ffe2a8"/><path d="M50 140 H190 V156 C170 166 150 150 120 160 C90 168 70 152 50 160Z" fill="#c98a2e" opacity=".85"/>'
    pour = '<path d="M150 40 L170 20 L196 34 L176 56Z" fill="%s"/><path d="M160 54 C150 80 140 110 130 140" stroke="#c98a2e" stroke-width="8" fill="none" stroke-linecap="round"/>' % "#e8f4ff"
    drops = '<path d="M80 178 v8 M110 174 v10 M160 176 v8" stroke="#c98a2e" stroke-width="3" stroke-linecap="round"/>'
    return frame("absorb", "#fff8ee", pour + cake + drops + text(60, 60, "slurp", 14, ORANGE, 900) + arrow(100, 100, 100, 150, ORANGE, 4), "#f1e2c9", 190)

@scene("address")
def _():
    env = '<rect x="30" y="50" width="180" height="120" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="170" y="62" width="28" height="32" fill="%s"/><path d="M174 66 h20 v24 h-20Z" fill="none" stroke="#fff" stroke-width="2"/>' % RED
    lines = '<path d="M70 110 h100 M70 128 h80 M70 146 h90" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % "#5a6b8a"
    pin = '<path d="M54 104 c-10 -14 -4 -26 6 -26 c10 0 16 12 6 26 l-6 10Z" fill="%s"/><circle cx="60" cy="90" r="4" fill="#fff"/>' % RED
    return frame("address", "#f2f6ff", env + lines + pin)

@scene("alternative")
def _():
    stairs = '<path d="M20 200 V170 H50 V140 H80 V110 H110 V200Z" fill="#c4b49a"/>'
    elev = '<rect x="140" y="60" width="80" height="140" fill="#cbd5e1"/><path d="M180 60 V200" stroke="#94a3b8" stroke-width="3"/>' + sign(142, 110, 76, 26, "BROKEN", RED, "#fff", 11, False)
    p = P(120, 236, 0.5, ORANGE, "think")
    return frame("alternative", "#f2f2f5", stairs + elev + p + arrow(110, 196, 70, 150, GREEN, 4) + check(40, 120, 0.6) + cross(200, 40, 0.6), "#e0e0e8", 200)

@scene("ban")
def _():
    ph = phone_(120, 110, 1.6, INK)
    no = '<circle cx="120" cy="110" r="70" fill="none" stroke="%s" stroke-width="10"/><path d="M70 60 L170 160" stroke="%s" stroke-width="10"/>' % (RED, RED)
    return frame("ban", "#fff3ea", ph + no + text(120, 214, "NO PHONES", 16, RED, 900))

@scene("budget")
def _():
    pie = '<circle cx="100" cy="110" r="70" fill="%s"/><path d="M100 110 L100 40 A70 70 0 0 1 100 180Z" fill="%s"/>' % (BLUE, ORANGE)
    labels = chips(132, 120, 0.5) + text(60, 116, "other", 13, "#fff", 900)
    coin_ = coin(200, 60, 1.0) + coin(210, 90, 0.8) + text(200, 140, "¥", 30, GREEN, 900)
    return frame("budget", "#f6f8f2", pie + labels + coin_ + text(136, 90, "50%", 14, "#fff", 900))

@scene("consume")
def _():
    c = car(140, 170, 1.4, "#8a8a8a")
    pump = '<rect x="20" y="90" width="44" height="110" rx="4" fill="%s"/><rect x="28" y="100" width="28" height="20" fill="#fff"/>' % RED + '<path d="M64 120 q30 0 40 30" stroke="%s" stroke-width="5" fill="none"/>' % INK
    g = '<path d="M150 60 A30 30 0 0 1 210 60" stroke="#cbd5e1" stroke-width="6" fill="none"/><path d="M180 60 L156 50" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % RED + text(150, 76, "E", 12, RED, 900) + text(210, 76, "F", 12, INK, 900)
    return frame("consume", "#f2f2f5", pump + c + g + text(120, 40, "glug glug", 13, GRAY, 900), "#cbd5e1", 196)

@scene("facility")
def _():
    bld = '<rect x="20" y="60" width="200" height="90" rx="6" fill="#fff" stroke="%s" stroke-width="3"/><path d="M14 64 Q120 20 226 64Z" fill="%s"/>' % (BLUE, BLUE) + text(120, 52, "SPORTS CENTER", 11, "#fff", 900)
    pool = '<rect x="30" y="160" width="120" height="30" rx="4" fill="#7fc8ff"/><path d="M30 175 h120" stroke="#fff" stroke-width="2" stroke-dasharray="6 6"/>'
    icons = '<g transform="translate(60 100)"><rect x="-16" y="-3" width="32" height="6" fill="%s"/><rect x="-22" y="-10" width="6" height="20" fill="%s"/><rect x="16" y="-10" width="6" height="20" fill="%s"/></g>' % (INK, INK, INK) + '<circle cx="120" cy="104" r="16" fill="%s"/><path d="M104 104 h32 M120 88 v32" stroke="#fff" stroke-width="2"/>' % ORANGE + burger(180, 112, 0.6)
    return frame("facility", "#eef6ff", bld + icons + pool, "#cfe0f5", 196)

@scene("illegal")
def _():
    signs = "".join('<circle cx="%s" cy="%s" r="22" fill="%s" stroke="%s" stroke-width="5"/><path d="M%s %s l30 30" stroke="%s" stroke-width="5"/>' % (x, y, BLUE, RED, x - 15, y - 15, RED) + text(x, y + 7, "P", 20, "#fff", 900) for x, y in ((40, 50), (120, 40), (200, 50)))
    poles = "".join('<rect x="%s" y="%s" width="5" height="%s" fill="#64748b"/>' % (x - 2, y + 22, 170 - y) for x, y in ((40, 50), (120, 40), (200, 50)))
    c = car(120, 170, 1.3, RED)
    return frame("illegal", "#f2f2f5", poles + signs + c + text(120, 130, "!", 22, RED, 900), "#b8bfcc", 190)

@scene("potential")
def _():
    shadow = '<g opacity=".25">%s</g>' % tree(120, 200, 2.2, GREEN)
    sp = sprout(120, 200, 1.2)
    return frame("potential", "#eef8f1", shadow + sp + star(190, 50, 12) + arrow(160, 180, 180, 120, GREEN, 4), "#c9a77a", 200)

@scene("property")
def _():
    u = umbrella(120, 90, 2.0, BLUE)
    tag = '<path d="M140 150 l30 14" stroke="%s" stroke-width="2"/><rect x="160" y="150" width="70" height="40" rx="6" fill="%s"/>' % (GRAY, YELLOW) + text(195, 166, "SCHOOL", 10, INK, 900) + text(195, 182, "PROPERTY", 9, INK, 900)
    return frame("property", "#f2f6ff", u + tag, "#dbe4f5", 214)

@scene("widespread")
def _():
    land = '<path d="M30 60 C80 30 160 40 200 70 C230 100 210 170 160 180 C110 196 40 180 30 140 C20 110 20 80 30 60Z" fill="#cfe5c4"/>'
    dots = "".join('<circle cx="%s" cy="%s" r="5" fill="%s"/>' % (40 + (i * 37) % 170, 60 + (i * i * 13) % 120, RED) for i in range(28))
    return frame("widespread", "#e6f2ff", land + dots + '<circle cx="120" cy="120" r="10" fill="%s"/>' % RED + "".join(arrow(120, 120, 120 + 70 * math.cos(math.radians(a)), 120 + 50 * math.sin(math.radians(a)), ORANGE, 3) for a in (0, 90, 180, 270)))

@scene("analyze")
def _():
    paper = '<rect x="30" y="30" width="140" height="160" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M44 160 L70 120 L96 136 L124 80 L152 100" stroke="%s" stroke-width="4" fill="none"/><path d="M44 170 H156 M44 60 V170" stroke="%s" stroke-width="2"/>' % (BLUE, INK)
    m = magnifier(150, 100, 2.2)
    return frame("analyze", "#f2f2f5", paper + m + text(200, 210, "data", 12, GRAY, 900))

@scene("beneficial")
def _():
    p = P(80, 210, 0.85, BLUE, "sleep")
    plus = '<rect x="160" y="60" width="50" height="50" rx="10" fill="%s"/><path d="M185 70 v30 M170 85 h30" stroke="#fff" stroke-width="8" stroke-linecap="round"/>' % GREEN
    return frame("beneficial", "#eef8f1", p + zzz(110, 80) + plus + heart(185, 150, 1.0, RED) + arrow(130, 120, 158, 100, GREEN, 4), "#d4ecdd", 210)

@scene("colleague")
def _():
    desks = '<rect x="10" y="150" width="220" height="10" fill="%s"/>' % BROWN + laptop(60, 140, 0.6) + laptop(180, 140, 0.6)
    a = P(60, 150, 0.6, BLUE, "smile")
    b = P(180, 150, 0.6, ORANGE, "smile")
    badge = '<rect x="52" y="120" width="16" height="10" rx="2" fill="#fff"/><rect x="172" y="120" width="16" height="10" rx="2" fill="#fff"/>'
    return frame("colleague", "#f2f6ff", a + b + desks + badge + handshake(120, 70, 0.9), "#dbe4f5", 200)

@scene("invest")
def _():
    pot_ = pot(120, 210, 1.2)
    stem = '<path d="M120 172 V90" stroke="%s" stroke-width="5"/>' % GREEN
    leaves = coin(96, 110, 1.0) + coin(146, 96, 1.0) + coin(100, 76, 0.9) + coin(140, 130, 0.9) + coin(120, 60, 1.0)
    drop = coin(60, 40, 0.8) + arrow(60, 60, 100, 160, GRAY, 3)
    return frame("invest", "#f6f8f2", stem + leaves + pot_ + drop + arrow(200, 180, 200, 60, GREEN, 5), "#e4ead8", 210)

@scene("medication")
def _():
    b = pill_bottle(80, 140, 1.4)
    pills = '<rect x="140" y="150" width="30" height="14" rx="7" fill="%s"/><path d="M155 150 v14" stroke="#fff" stroke-width="2"/><circle cx="190" cy="160" r="8" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="160" y="176" width="30" height="14" rx="7" fill="%s"/>' % (RED, BLUE)
    cup = '<path d="M180 100 h30 l-4 40 h-22Z" fill="#e8f4ff" stroke="#b8c8de" stroke-width="2"/>'
    return frame("medication", "#f2f6ff", b + pills + cup, "#dbe4f5", 196)

@scene("promotion")
def _():
    steps = '<path d="M20 200 V170 H70 V140 H120 V110 H170 V80 H220 V200Z" fill="%s"/>' % "#cfd8e6"
    p = P(190, 80, 0.5, BLUE, "proud", arms=[("L", -130, 26), ("R", -50, 26)])
    tag = sign(20, 40, 80, 24, "MANAGER", YELLOW, INK, 10, False)
    return frame("promotion", "#f2f6ff", steps + p + tag + arrow(40, 160, 150, 70, GREEN, 5) + star(120, 40, 10), "#dbe4f5", 200)

@scene("register")
def _():
    form = '<rect x="40" y="30" width="140" height="170" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(110, 56, "SIGN UP", 14, BLUE, 900)
    rows = "".join('<rect x="54" y="%s" width="16" height="16" rx="3" fill="none" stroke="%s" stroke-width="2"/><path d="M78 %s h88" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>' % (70 + i * 30, GRAY, 78 + i * 30) for i in range(4))
    ck = check(62, 78, 0.35) + '<path d="M80 78 q10 -8 20 0 q10 8 20 0 q8 -6 14 0" stroke="%s" stroke-width="3" fill="none"/>' % BLUE
    pen = '<g transform="rotate(30 190 110)"><rect x="184" y="50" width="12" height="70" rx="3" fill="%s"/><path d="M184 120 h12 l-6 12z" fill="%s"/></g>' % (ORANGE, INK)
    return frame("register", "#f2f6ff", form + rows + ck + pen)

@scene("shift")
def _():
    pl = '<ellipse cx="110" cy="140" rx="90" ry="40" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>'
    meat = '<ellipse cx="100" cy="140" rx="30" ry="16" fill="#a0522d"/>'
    veg = '<circle cx="170" cy="130" r="9" fill="%s"/><circle cx="182" cy="146" r="9" fill="%s"/><path d="M172 150 l10 -4" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % (GREEN, GREEN, ORANGE)
    fork = '<path d="M150 40 V100 M142 40 V56 M150 40 V56 M158 40 V56 M142 56 h16" stroke="%s" stroke-width="4" fill="none"/>' % GRAY
    return frame("shift", "#fff8ee", pl + meat + veg + fork + arrow(120, 120, 158, 130, ORANGE, 4) + motion(130, 160, 2, GRAY), "#f1e2c9", 196)

@scene("affordable")
def _():
    tag = '<g transform="rotate(-15 120 110)"><path d="M60 70 H170 L200 110 L170 150 H60Z" fill="%s"/><circle cx="176" cy="110" r="6" fill="#fff"/></g>' % YELLOW + text(112, 124, "¥300", 34, INK, 900)
    wallet = '<rect x="20" y="160" width="60" height="40" rx="6" fill="%s"/><circle cx="70" cy="180" r="5" fill="%s"/>' % (BROWN, YELLOW)
    return frame("affordable", "#fff8ee", tag + wallet + check(180, 180, 0.9) + text(120, 40, "OK!", 16, GREEN, 900), "#f1e2c9", 210)

@scene("agricultural")
def _():
    field = '<rect x="0" y="130" width="240" height="110" fill="#a9d07a"/>' + "".join('<path d="M0 %s H240" stroke="#8ab85e" stroke-width="4"/>' % y for y in range(140, 240, 14))
    trees = "".join(tree(x, 140, 0.9) + '<circle cx="%s" cy="100" r="5" fill="%s"/><circle cx="%s" cy="110" r="5" fill="%s"/>' % (x - 8, RED, x + 8, RED) for x in (40, 100))
    barn = '<rect x="150" y="80" width="70" height="60" fill="%s"/><path d="M144 84 L185 50 L226 84Z" fill="#8a2f2f"/><rect x="174" y="104" width="22" height="36" fill="#fff"/>' % RED
    return frame("agricultural", "#e6f4ff", sun(200, 30, 14) + barn + trees + field)

@scene("candidate")
def _():
    pod = '<rect x="80" y="164" width="80" height="50" fill="%s"/>' % BLUE + text(120, 196, "VOTE", 16, "#fff", 900)
    p = P(120, 170, 0.8, ORANGE, "happy", arms=[("L", -130, 30), ("R", -50, 30)])
    sash = '<path d="M106 114 L134 160" stroke="%s" stroke-width="8"/>' % RED
    ice = cone(200, 100, 0.8)
    return frame("candidate", "#f2f6ff", p + sash + pod + ice + text(50, 50, "Vote me!", 13, ORANGE, 900), "#dbe4f5", 214)

@scene("criticism")
def _():
    p = P(120, 214, 0.9, BLUE, "sad")
    thumbs = "".join('<g transform="translate(%s %s) rotate(180)"><rect x="-10" y="-6" width="20" height="18" rx="4" fill="%s"/><rect x="-4" y="-22" width="8" height="18" rx="4" fill="%s"/></g>' % (x, y, SKIN, SKIN) for x, y in ((30, 60), (210, 60), (40, 140), (200, 140)))
    b1 = bubble(40, 10, 60, 26, "Bad!", "L", 12) + bubble(140, 10, 60, 26, "No!", "R", 12)
    return frame("criticism", "#f4f0ea", p + thumbs + b1 + sweat(150, 110), "#e3ddd0", 214)

@scene("enormous")
def _():
    board = '<rect x="20" y="20" width="200" height="130" rx="4" fill="#2f5d48"/><rect x="20" y="150" width="200" height="8" fill="%s"/>' % BROWN
    spider = '<g transform="translate(120 84)"><ellipse rx="34" ry="26" fill="%s"/><circle cx="0" cy="30" r="18" fill="%s"/>' % (INK, INK) + "".join('<path d="M0 0 Q%s %s %s %s" stroke="%s" stroke-width="6" fill="none"/>' % (f(50 * sgn), f(-20 + k * 16), f(80 * sgn), f(-10 + k * 22), INK) for sgn in (-1, 1) for k in range(4)) + '<circle cx="-6" cy="30" r="3" fill="#fff"/><circle cx="6" cy="30" r="3" fill="#fff"/></g>'
    p = P(214, 214, 0.45, GREEN, "scared")
    return frame("enormous", "#f2ede4", board + spider + p + text(200, 166, "!!", 14, RED, 900), "#d9cfbf", 214)

@scene("guarantee")
def _():
    cert = '<rect x="30" y="30" width="180" height="150" rx="6" fill="#fffaf0" stroke="%s" stroke-width="4"/>' % YELLOW + text(120, 66, "GUARANTEE", 16, INK, 900) + text(120, 96, "30 min", 20, RED, 900)
    lines = '<path d="M60 120 h120 M60 136 h90" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>'
    return frame("guarantee", "#f2f6ff", cert + lines + ribbon(170, 160, 1.2) + check(60, 160, 0.7))

@scene("lessen")
def _():
    meter = '<rect x="160" y="30" width="30" height="160" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="164" y="130" width="22" height="56" rx="6" fill="%s"/><path d="M164 60 h22" stroke="%s" stroke-width="3" stroke-dasharray="4 3"/>' % (GREEN, RED) + text(175, 22, "PAIN", 11, RED, 900)
    cup = '<path d="M40 120 h60 v50 a14 14 0 0 1 -14 14 h-32 a14 14 0 0 1 -14 -14Z" fill="%s"/><path d="M100 132 q20 0 20 16 q0 16 -20 16" stroke="%s" stroke-width="6" fill="none"/><ellipse cx="70" cy="120" rx="30" ry="6" fill="#7a4f2f"/>' % (PINK, PINK)
    steam = '<path d="M60 108 q-6 -10 0 -20 M80 108 q-6 -10 0 -20" stroke="%s" stroke-width="3" fill="none"/>' % GRAY
    return frame("lessen", "#fff3ea", cup + steam + meter + arrow(140, 70, 140, 130, GREEN, 5), "#f3dccb", 196)

@scene("numerous")
def _():
    warn = "".join('<path d="M%s %s l14 -24 l14 24Z" fill="%s"/>' % (x - 14, y, YELLOW) + text(x, y - 4, "!", 13, INK, 900) for x, y in ((30, 40), (80, 30), (130, 50), (180, 34), (220, 60), (40, 90), (100, 86), (160, 96), (210, 110)))
    bottle = '<path d="M100 200 h40 v-60 q0 -14 -10 -18 v-14 h-20 v14 q-10 4 -10 18Z" fill="%s"/>' % GREEN
    spray = '<path d="M120 108 Q100 70 80 120 M120 108 Q140 60 170 130" stroke="#bff0c8" stroke-width="6" fill="none"/>'
    return frame("numerous", "#f2f6ff", warn + spray + bottle, "#dbe4f5", 200)

@scene("reduction")
def _():
    big = "".join('<rect x="30" y="%s" width="70" height="10" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (190 - i * 12) for i in range(10))
    small = "".join('<rect x="140" y="%s" width="70" height="10" rx="2" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (190 - i * 12) for i in range(3))
    return frame("reduction", "#f6f8f2", big + small + arrow(104, 120, 136, 160, GREEN, 5) + text(176, 120, "−70%", 20, GREEN, 900), "#e4ead8", 200)

@scene("costly")
def _():
    win = '<rect x="30" y="30" width="110" height="120" fill="#9fb4d9" stroke="#fff" stroke-width="6"/><path d="M30 30 L60 60 L40 90 L80 110 L60 150" stroke="#fff" stroke-width="3" fill="none"/>'
    rain = "".join('<path d="M%s %s l-6 14" stroke="#4f7cff" stroke-width="3"/>' % (40 + i * 20, 40 + (i * 37) % 80) for i in range(5))
    money = bill(170, 70, 0.8, 20) + bill(200, 120, 0.8, -15) + coin(170, 170, 1.0) + text(190, 40, "¥¥¥", 16, RED, 900)
    return frame("costly", "#eef0f5", win + rain + money + '<path d="M30 160 q30 20 60 0 q20 -10 40 4" fill="#7fb8e8"/>', "#b8bfcc", 200)

@scene("deposit")
def _():
    atm = '<rect x="110" y="30" width="110" height="170" rx="8" fill="%s"/><rect x="122" y="44" width="86" height="56" rx="4" fill="#cfe7ff"/><rect x="140" y="120" width="50" height="8" rx="3" fill="%s"/>' % (BLUE, INK) + text(165, 78, "BANK", 14, BLUE, 900)
    p, h, _h = person(50, 214, 0.8, ORANGE, "proud", arms=[("R", -20, 50)])
    c = coin(h["R"][0] + 20, h["R"][1] - 4, 1.0)
    return frame("deposit", "#f2f6ff", atm + p + c + arrow(110, 160, 140, 126, YELLOW, 4) + text(80, 40, "+500", 16, GREEN, 900), "#dbe4f5", 214)

@scene("detect")
def _():
    wall = '<rect x="110" y="40" width="10" height="160" fill="#c4b49a"/>'
    d = dog(50, 200, 1.0)
    sniff = '<path d="M90 160 q10 -6 20 0" stroke="%s" stroke-width="3" fill="none"/><path d="M120 150 C150 120 170 170 190 150" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="3 6"/>' % (GRAY, ORANGE)
    return frame("detect", "#f5efe6", wall + d + sniff + chips(200, 180, 0.8) + text(60, 80, "sniff!", 14, ORANGE, 900) + '<circle cx="80" cy="150" r="8" fill="none" stroke="%s" stroke-width="2"/>' % ORANGE, "#e7dcc6", 200)

@scene("insurance")
def _():
    h_ = house(120, 196, 1.3)
    um = '<path d="M30 110 A90 70 0 0 1 210 110 q-22 -14 -45 0 q-22 -14 -45 0 q-22 -14 -45 0 q-22 -14 -45 0Z" fill="%s"/><path d="M120 40 V30" stroke="%s" stroke-width="4"/>' % (BLUE, INK)
    rain = "".join('<path d="M%s %s l-4 10" stroke="#7cc4ff" stroke-width="3"/>' % (20 + i * 30, 10 + (i * 13) % 20) for i in range(8))
    return frame("insurance", "#eef4ff", rain + h_ + um + check(200, 170, 0.6), "#dbe4f5", 196)

@scene("oppose")
def _():
    ppl = ""
    for i, c in enumerate((GREEN, GREEN, GREEN)):
        x = 30 + i * 50
        p, h, _h = person(x, 214, 0.6, c, "smile", arms=[("R", -80, 28)])
        ppl += p + check(h["R"][0], h["R"][1] - 12, 0.4)
    q, hq, _q = person(200, 214, 0.75, RED, "angry", arms=[("L", -110, 34)])
    return frame("oppose", "#f6f8f2", ppl + q + cross(hq["L"][0], hq["L"][1] - 16, 0.6) + text(200, 40, "NO!", 18, RED, 900), "#e4ead8", 214)

@scene("preserve")
def _():
    j = jar_(80, 190, RED, "JAM") + jar_(160, 190, PURPLE, "JAM")
    fruit = '<circle cx="40" cy="60" r="14" fill="%s"/><circle cx="60" cy="50" r="12" fill="%s"/><path d="M50 40 l6 -10" stroke="%s" stroke-width="3"/>' % (RED, RED, GREEN)
    return frame("preserve", "#fff8ee", j + fruit + arrow(80, 66, 110, 90, ORANGE, 4) + text(190, 60, "keeps!", 14, GREEN, 900), "#f1e2c9", 190)

@scene("priority")
def _():
    lst = '<rect x="40" y="20" width="160" height="190" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>'
    rows = ""
    for i in range(4):
        y = 50 + i * 42
        rows += text(60, y + 8, str(i + 1), 18, RED if i == 0 else GRAY, 900) + '<path d="M80 %s h100" stroke="%s" stroke-width="%s" stroke-linecap="round"/>' % (y, "#ffd27a" if i == 0 else "#cbd5e1", 14 if i == 0 else 5)
    return frame("priority", "#f6f2ff", lst + rows + burger(130, 50, 0.5) + star(196, 30, 12))

@scene("representative")
def _():
    grp = "".join(P(30 + i * 36, 200, 0.5, c, "smile") for i, c in enumerate((GRAY, GRAY, GRAY, GRAY)))
    p, h, _h = person(190, 214, 0.85, ORANGE, "proud", arms=[("R", -80, 34)])
    return frame("representative", "#f2f6ff", grp + p + arrow(150, 150, 166, 150, ORANGE, 4) + text(190, 40, "Class 2-B", 12, ORANGE, 900) + star(h["R"][0], h["R"][1] - 14, 8), "#dbe4f5", 214)

@scene("strategy")
def _():
    board = '<rect x="20" y="20" width="200" height="180" rx="6" fill="#2f5d48"/>'
    xs = text(60, 70, "X", 22, "#fff", 900) + text(170, 150, "X", 22, "#fff", 900) + '<circle cx="80" cy="150" r="12" fill="none" stroke="#fff" stroke-width="4"/><circle cx="150" cy="70" r="12" fill="none" stroke="#fff" stroke-width="4"/>'
    arr = '<path d="M80 136 Q110 100 140 80" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="8 6"/><path d="M60 84 Q90 130 156 146" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="8 6"/>' % (YELLOW, YELLOW)
    return frame("strategy", "#f2ede4", board + arr + xs + arrow(130, 90, 142, 78, YELLOW, 4) + arrow(140, 140, 156, 146, YELLOW, 4))

@scene("artificial")
def _():
    pl = pot(100, 200, 1.4) + '<path d="M100 160 V80" stroke="%s" stroke-width="5"/><path d="M100 120 l-30 -16 l30 0Z M100 100 l30 -16 l-30 0Z M100 84 l-20 -24 l20 6Z" fill="#2fd36b"/>' % GREEN
    tag = '<path d="M130 130 l24 10" stroke="%s" stroke-width="2"/><rect x="150" y="128" width="64" height="28" rx="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % GRAY + text(182, 147, "PLASTIC", 10, INK, 900)
    return frame("artificial", "#f6f8f2", pl + tag + '<path d="M60 70 l10 6 M140 60 l-8 8" stroke="%s" stroke-width="2"/>' % GRAY, "#e4ead8", 200)

@scene("corporation")
def _():
    b1 = building(70, 30, 100, 170, "#7b8fb0", "#e8f4ff")
    b2 = building(10, 110, 50, 90, "#cfd8e6", "#fff") + building(180, 90, 50, 110, "#cfd8e6", "#fff")
    logo = '<rect x="96" y="40" width="48" height="20" rx="4" fill="%s"/>' % ORANGE + text(120, 55, "CORP", 11, "#fff", 900)
    return frame("corporation", "#e6f2ff", b2 + b1 + logo, "#b8bfcc", 200)

@scene("executive")
def _():
    table = '<ellipse cx="120" cy="170" rx="100" ry="24" fill="%s"/>' % BROWN
    ppl = "".join(P(x, 166, 0.5, INK, "neutral") + '<path d="M%s 128 l-3 4 l3 14 l3 -14z" fill="%s"/>' % (x, RED) for x in (50, 95, 145, 190))
    clk = clock(200, 40, 16, (0.6, 0), (0, -0.7)) + text(160, 44, "3h", 14, RED, 900)
    return frame("executive", "#eef0f5", clk + ppl + table, "#d4d8e2", 200)

@scene("extend")
def _():
    rod = '<rect x="20" y="100" width="70" height="24" rx="6" fill="%s"/><rect x="90" y="104" width="60" height="16" rx="4" fill="%s"/><rect x="150" y="107" width="60" height="10" rx="3" fill="%s"/>' % (BLUE, "#7c9cff", "#b0c4ff")
    arr = arrow(150, 150, 214, 150, ORANGE, 5) + '<path d="M90 140 V160" stroke="%s" stroke-width="2" stroke-dasharray="3 3"/>' % GRAY
    cal = calendar(60, 50, 0.9, False) + text(130, 56, "+1 day", 14, ORANGE, 900)
    return frame("extend", "#f2f6ff", rod + arr + cal, "#dbe4f5", 200)

@scene("fossil")
def _():
    rock = '<path d="M20 200 L40 80 L120 50 L200 70 L224 200Z" fill="#cbb79a"/>'
    amm = '<g transform="translate(120 130)"><circle r="44" fill="#b39d7d"/>' + "".join('<path d="M0 0 L%s %s" stroke="#8f7a5c" stroke-width="2"/>' % (f(44 * math.cos(math.radians(a))), f(44 * math.sin(math.radians(a)))) for a in range(0, 360, 30)) + '<path d="M0 0 a6 6 0 0 1 12 0 a12 12 0 0 1 -24 0 a18 18 0 0 1 36 0 a24 24 0 0 1 -48 0 a30 30 0 0 1 60 0" stroke="#6f5c40" stroke-width="4" fill="none"/></g>'
    brush = '<g transform="rotate(30 200 60)"><rect x="196" y="20" width="8" height="50" fill="%s"/><rect x="190" y="68" width="20" height="16" rx="3" fill="%s"/></g>' % (BROWN, "#e8d29a")
    return frame("fossil", "#f5efe6", rock + amm + brush)

@scene("landscape")
def _():
    win = '<rect x="20" y="20" width="200" height="140" rx="16" fill="#8fd0ff" stroke="#cbd5e1" stroke-width="10"/>'
    view = '<path d="M25 120 L80 60 L130 120Z" fill="#7b8fb0"/><path d="M80 60 L92 74 L68 74Z" fill="#fff"/><path d="M100 120 L160 70 L215 120Z" fill="#94a3b8"/><path d="M25 120 H215 V155 H25Z" fill="#7cc48a"/>' + "".join(tree(x, 150, 0.4) for x in (50, 90, 170, 200)) + '<path d="M120 155 Q140 135 215 130" stroke="#7fc8ff" stroke-width="6" fill="none"/>'
    p = P(120, 260, 0.7, BLUE, "love")
    return frame("landscape", "#cfd8e6", win + view + sun(190, 44, 12) + p, "#94a3b8", 200)

@scene("luxury")
def _():
    gem = '<path d="M60 70 L80 50 H120 L140 70 L100 120Z" fill="#9fe8ff"/><path d="M60 70 H140 M80 50 L90 70 L100 120 L110 70 L120 50" stroke="#fff" stroke-width="2" fill="none"/>'
    pud = lambda x: '<path d="M%s 190 h44 l-6 -30 h-32Z" fill="#ffd27a"/><path d="M%s 160 h32 q0 -8 -16 -8 q-16 0 -16 8Z" fill="#7a4f2f"/>' % (x - 22, x - 16)
    return frame("luxury", "#fff3ea", crown(170, 60, 1.6) + gem + pud(90) + pud(160) + plate(125, 194, 1.2) + star(200, 120, 8) + star(30, 140, 8), "#f3dccb", 196)

@scene("manufacture")
def _():
    belt = '<rect x="0" y="150" width="240" height="20" rx="10" fill="%s"/>' % INK + "".join('<circle cx="%s" cy="160" r="6" fill="#64748b"/>' % x for x in range(20, 240, 30))
    ducks = "".join(duck(x, 150, 0.9) for x in (40, 100, 160, 220))
    mach = '<rect x="60" y="20" width="120" height="80" rx="8" fill="%s"/><rect x="104" y="100" width="32" height="30" fill="%s"/>' % (GRAY, "#64748b") + gear(90, 60, 14, "#cbd5e1") + gear(150, 60, 14, "#cbd5e1")
    return frame("manufacture", "#f2f2f5", mach + belt + ducks + arrow(20, 200, 220, 200, ORANGE, 4), "#e0e0e8", 186)

@scene("mine")
def _():
    hill = '<path d="M0 200 V90 Q120 20 240 90 V200Z" fill="#a8896a"/>'
    door = '<path d="M80 200 V120 Q120 80 160 120 V200Z" fill="#2a2014"/><path d="M76 200 V118 Q120 72 164 118 V200" stroke="%s" stroke-width="8" fill="none"/>' % BROWN
    rails = '<path d="M90 200 L60 240 M150 200 L180 240" stroke="#64748b" stroke-width="4"/>'
    cart = '<path d="M30 180 h60 l-8 24 h-44Z" fill="#64748b"/><circle cx="48" cy="206" r="6" fill="%s"/><circle cx="74" cy="206" r="6" fill="%s"/>' % (INK, INK) + '<circle cx="50" cy="176" r="8" fill="%s"/><circle cx="66" cy="172" r="9" fill="%s"/>' % (YELLOW, YELLOW)
    pick = '<path d="M180 160 L210 200" stroke="%s" stroke-width="5"/><path d="M170 170 Q186 146 200 152" stroke="%s" stroke-width="6" fill="none"/>' % (BROWN, GRAY)
    return frame("mine", "#e6f0ff", hill + door + rails + cart + pick, "#8a7358", 210)

@scene("minimum")
def _():
    bars = "".join('<rect x="%s" y="%s" width="30" height="%s" rx="4" fill="%s"/>' % (30 + i * 40, 190 - hgt, hgt, c) for i, (hgt, c) in enumerate(((140, "#cbd5e1"), (100, "#cbd5e1"), (70, "#cbd5e1"), (14, ORANGE), (120, "#cbd5e1"))))
    return frame("minimum", "#f2f2f5", bars + arrow(165, 120, 165, 168, ORANGE, 4) + text(165, 110, "MIN", 16, ORANGE, 900) + '<path d="M20 190 H220" stroke="%s" stroke-width="3"/>' % INK)

@scene("qualified")
def _():
    d = '<rect x="30" y="40" width="180" height="130" rx="6" fill="#fffaf0" stroke="%s" stroke-width="4"/>' % BLUE + text(120, 74, "CERTIFICATE", 13, BLUE, 900) + '<path d="M60 100 h120 M60 118 h90" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>'
    cap = '<path d="M60 30 L100 14 L140 30 L100 46Z" fill="%s"/><path d="M80 38 v12 q20 10 40 0 v-12" fill="%s"/><path d="M140 30 v18" stroke="%s" stroke-width="2"/>' % (INK, INK, YELLOW)
    return frame("qualified", "#f2f6ff", d + ribbon(170, 150, 1.1) + cap + check(60, 150, 0.6))

@scene("reminder")
def _():
    ph = phone_(120, 120, 2.6)
    note = '<rect x="92" y="78" width="56" height="30" rx="5" fill="#fff"/>' + text(120, 90, "Reminder", 7, GRAY, 800) + text(120, 102, "Buy milk", 9, INK, 900)
    bell = '<path d="M170 40 q0 -14 14 -14 q14 0 14 14 v12 l6 6 h-40 l6 -6Z" fill="%s"/><circle cx="184" cy="62" r="4" fill="%s"/>' % (YELLOW, YELLOW)
    milk = '<path d="M30 190 V130 L40 116 H66 L76 130 V190Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(53, 166, "MILK", 9, BLUE, 900)
    return frame("reminder", "#f6f2ff", ph + note + bell + milk + text(184, 96, "ding!", 11, ORANGE, 900), "#e4def5", 200)


def germ_(x, y, s=1, c=GREEN):
    spikes = "".join('<path d="M%s %s L%s %s" stroke="%s" stroke-width="3"/>' % (f(14 * math.cos(math.radians(a))), f(14 * math.sin(math.radians(a))), f(22 * math.cos(math.radians(a))), f(22 * math.sin(math.radians(a))), c) for a in range(0, 360, 45))
    return '<g transform="translate(%s %s) scale(%s)">%s<circle r="16" fill="%s"/><circle cx="-5" cy="-3" r="2.5" fill="%s"/><circle cx="5" cy="-3" r="2.5" fill="%s"/></g>' % (x, y, s, spikes, c, INK, INK)
def mug(x, y, s=1, c=BROWN):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-14 -16 h28 v26 a6 6 0 0 1 -6 6 h-16 a6 6 0 0 1 -6 -6Z" fill="%s"/><path d="M14 -10 q10 0 10 8 q0 8 -10 8" stroke="%s" stroke-width="4" fill="none"/></g>' % (x, y, s, c, c)
def raccoon(x, base, s=1):
    return ('<g transform="translate(%s %s) scale(%s)"><ellipse cx="0" cy="-14" rx="20" ry="14" fill="#8e8e96"/><path d="M-18 -16 q-18 -2 -22 -16" stroke="#8e8e96" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M-30 -26 l4 4 M-34 -22 l4 4" stroke="%s" stroke-width="3"/>'
            '<circle cx="18" cy="-30" r="14" fill="#8e8e96"/><path d="M8 -40 l2 -10 l8 6z M28 -40 l-2 -10 l-8 6z" fill="#8e8e96"/><path d="M6 -32 q12 -8 24 0 q-12 8 -24 0Z" fill="%s"/><circle cx="13" cy="-32" r="2" fill="#fff"/><circle cx="23" cy="-32" r="2" fill="#fff"/><circle cx="30" cy="-26" r="3" fill="%s"/></g>') % (x, base, s, INK, INK, INK)
def gnome(x, base, s=1, ghost_=False):
    if ghost_:
        return '<g transform="translate(%s %s) scale(%s)"><path d="M-16 0 V-30 L0 -70 L16 -30 V0Z" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/></g>' % (x, base, s, GRAY)
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-16 0 V-24 H16 V0Z" fill="%s"/><circle cx="0" cy="-32" r="10" fill="%s"/><path d="M-10 -28 q10 22 20 0Z" fill="#fff"/><path d="M-12 -38 L0 -70 L12 -38Z" fill="%s"/></g>' % (x, base, s, BLUE, SKIN, RED)
def goggles(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M-30 0 H30" stroke="%s" stroke-width="4"/><rect x="-26" y="-10" width="22" height="18" rx="7" fill="#bfe6ff" stroke="%s" stroke-width="3"/><rect x="4" y="-10" width="22" height="18" rx="7" fill="#bfe6ff" stroke="%s" stroke-width="3"/></g>' % (x, y, s, INK, INK, INK)


@scene("applicant")
def _():
    chairs = '<rect x="20" y="150" width="200" height="10" fill="%s"/><path d="M30 160 v40 M210 160 v40" stroke="%s" stroke-width="5"/>' % (GRAY, GRAY)
    p1 = P(60, 156, 0.6, BLUE, "sleep") + P(120, 156, 0.6, GREEN, "worried") + P(180, 156, 0.6, PINK, "smile")
    cvs = "".join(doc_(x + 14, 136, 18, 24, 0, 3) for x in (60, 120, 180))
    door = sign(70, 20, 100, 26, "INTERVIEW", BLUE, "#fff", 12, False)
    return frame("applicant", "#f2f6ff", door + chairs + p1 + cvs + zzz(74, 80) + text(120, 214, "No. 1 · 2 · 3", 12, GRAY, 900), "#dbe4f5", 200)

@scene("clue")
def _():
    sofa = '<rect x="10" y="130" width="100" height="60" rx="12" fill="%s"/><rect x="10" y="110" width="100" height="30" rx="10" fill="#a58bff"/>' % PURPLE
    crumbs = "".join('<circle cx="%s" cy="%s" r="3" fill="#d99a52"/>' % (60 + i * 16, 190 + (i % 2) * 6) for i in range(8))
    p = P(210, 214, 0.65, ORANGE, "worried")
    m = magnifier(80, 170, 1.4)
    return frame("clue", "#f5efe6", sofa + crumbs + m + p + text(200, 120, "!", 18, RED, 900) + cookie(196, 166, 7), "#e7dcc6", 200)

@scene("immune")
def _():
    p = P(80, 214, 0.9, GREEN, "proud")
    shield = '<path d="M140 50 L190 64 V110 C190 140 165 160 140 170 C115 160 90 140 90 110 V64Z" fill="%s" opacity=".9"/><path d="M120 106 l14 14 l26 -28" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/>' % BLUE
    gs = germ_(214, 60, 0.7) + germ_(220, 120, 0.6) + germ_(210, 180, 0.7)
    bounce = '<path d="M196 80 l-10 6 M200 130 l-10 0 M196 168 l-10 -6" stroke="%s" stroke-width="3"/>' % RED
    return frame("immune", "#eef8f1", p + shield + gs + bounce, "#d4ecdd", 214)

@scene("intense")
def _():
    seat = '<rect x="100" y="130" width="40" height="40" rx="6" fill="%s"/><rect x="100" y="90" width="40" height="44" rx="6" fill="%s"/>' % (BLUE, "#7c9cff") + '<rect x="96" y="20" width="48" height="50" rx="6" fill="#cfe7ff" stroke="#fff" stroke-width="4"/>'
    a, h, _h = person(50, 214, 0.75, RED, "angry", arms=[("R", -10, 34)])
    b, h2, _h2 = person(190, 214, 0.75, GREEN, "angry", arms=[("L", 190, 34)])
    spark = '<path d="M110 70 l-6 12 h10 l-6 12 M130 70 l-6 12 h10 l-6 12" stroke="%s" stroke-width="3" fill="none"/>' % ORANGE
    return frame("intense", "#fff0ea", seat + a + b + spark + flame(30, 110, 0.5) + flame(210, 110, 0.5), "#f3d6cc", 214)

@scene("prey")
def _():
    c = '<g transform="translate(70 200) scale(1.1)"><ellipse cx="0" cy="-8" rx="28" ry="10" fill="#f2a65a"/><circle cx="26" cy="-14" r="14" fill="#f2a65a"/><path d="M16 -24 l2 -14 l8 8z M36 -24 l-2 -14 l-8 8z" fill="#f2a65a"/><ellipse cx="22" cy="-16" rx="2" ry="3.4" fill="%s"/><ellipse cx="31" cy="-16" rx="2" ry="3.4" fill="%s"/><path d="M-26 -10 q-14 -6 -10 -22" stroke="#f2a65a" stroke-width="6" fill="none" stroke-linecap="round"/></g>' % (INK, INK)
    sock = '<path d="M170 150 h20 v30 q0 10 10 10 h14 v16 h-30 q-14 0 -14 -16Z" fill="%s"/><path d="M170 150 h20 v8 h-20Z" fill="#fff"/>' % RED
    eyes = '<path d="M110 176 L160 176" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % ORANGE
    return frame("prey", "#fff8ee", c + eyes + sock + text(110, 120, "…", 22, GRAY, 900), "#f1e2c9", 206)

@scene("relocate")
def _():
    small = '<rect x="10" y="130" width="50" height="60" fill="#cfd8e6"/><path d="M6 132 L35 110 L64 132Z" fill="%s"/>' % GRAY
    big = building(160, 50, 70, 150, "#7b8fb0", "#e8f4ff")
    tr = '<g transform="translate(110 190)"><rect x="-36" y="-40" width="50" height="34" rx="3" fill="%s"/><path d="M14 -28 h14 l10 14 v8 h-24Z" fill="%s"/><circle cx="-22" cy="-4" r="7" fill="%s"/><circle cx="24" cy="-4" r="7" fill="%s"/></g>' % (ORANGE, BLUE, INK, INK)
    boxes = box(80, 132, 22, 18) + box(92, 120, 16, 12)
    return frame("relocate", "#e6f2ff", small + big + tr + arrow(60, 70, 150, 70, ORANGE, 5) + text(105, 60, "MOVE", 12, ORANGE, 900), "#b8bfcc", 196)

@scene("toxic")
def _():
    shroom = '<path d="M60 130 Q60 60 120 60 Q180 60 180 130Z" fill="%s"/><circle cx="96" cy="94" r="10" fill="#e9d5ff"/><circle cx="140" cy="84" r="8" fill="#e9d5ff"/><circle cx="160" cy="112" r="7" fill="#e9d5ff"/><rect x="104" y="130" width="32" height="60" rx="10" fill="#f4ecd8"/>' % PURPLE
    warn = '<path d="M190 30 L214 72 H166Z" fill="%s"/>' % YELLOW + text(190, 66, "!", 22, INK, 900)
    p = P(30, 214, 0.5, ORANGE, "scared")
    return frame("toxic", "#eef4e6", shroom + warn + cross(40, 40, 0.7) + p + '<path d="M100 40 q-6 -10 0 -16 M140 36 q-6 -10 0 -16" stroke="%s" stroke-width="3" fill="none"/>' % "#9ab86a", "#cfdcc0", 190)

@scene("worsen")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.85, BLUE, "sad", arms=[("R", -60, 30)])
    m = mic(h["R"][0] + 4, h["R"][1] - 6, 0.5)
    scarf = '<rect x="%s" y="%s" width="44" height="10" rx="4" fill="%s"/>' % (f(hx - 22), f(hy + hr - 4), RED)
    chart = '<path d="M140 50 V170 H226" stroke="%s" stroke-width="3" fill="none"/><path d="M146 70 L170 90 L190 120 L220 160" stroke="%s" stroke-width="5" fill="none"/>' % (INK, RED)
    return frame("worsen", "#f4f0ea", chart + arrow(200, 130, 222, 162, RED, 5) + p + m + scarf + text(40, 40, "cough", 12, GRAY, 900) + text(200, 40, "38℃", 14, RED, 900), "#e3ddd0", 214)

@scene("crisis")
def _():
    mach = '<rect x="80" y="40" width="80" height="110" rx="8" fill="%s"/><rect x="92" y="54" width="56" height="20" rx="3" fill="%s"/>' % (GRAY, INK) + text(120, 69, "ERROR", 10, RED, 900) + mug(120, 136, 0.8, "#fff")
    smoke = '<path d="M150 36 q10 -10 0 -20 q-10 -10 0 -20" stroke="#64748b" stroke-width="5" fill="none"/>'
    a = P(36, 214, 0.65, BLUE, "shock", arms=[("L", -130, 26), ("R", -50, 26)])
    b = P(204, 214, 0.65, PINK, "scared", arms=[("L", -130, 26), ("R", -50, 26)])
    return frame("crisis", "#fff0ea", mach + smoke + a + b + text(120, 200, "MONDAY", 14, RED, 900), "#f3d6cc", 214)

@scene("overcome")
def _():
    wall = '<rect x="100" y="110" width="40" height="90" fill="%s"/>' % BROWN + "".join('<path d="M100 %s h40" stroke="#7a4f2f" stroke-width="2"/>' % y for y in range(126, 200, 16))
    arc = '<path d="M40 190 Q120 0 200 190" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="6 6"/>' % GREEN
    p = '<g transform="rotate(20 120 70)">%s</g>' % P(120, 110, 0.55, ORANGE, "proud", arms=[("L", -150, 26), ("R", -30, 26)])
    return frame("overcome", "#eef8f1", arc + wall + p + star(200, 50, 10) + arrow(180, 160, 200, 190, GREEN, 4), "#d4ecdd", 200)

@scene("participation")
def _():
    ppl = ""
    for i, c in enumerate((BLUE, ORANGE, GREEN, PINK, PURPLE)):
        x = 26 + i * 47
        p, h, _h = person(x, 214, 0.55, c, "happy", arms=[("R", -80, 34)])
        ppl += p
    return frame("participation", "#fff8ee", ppl + bubble(70, 20, 100, 30, "Me! Me!", "L", 13), "#f1e2c9", 214)

@scene("pottery")
def _():
    wheel = '<ellipse cx="120" cy="170" rx="70" ry="14" fill="%s"/><rect x="110" y="170" width="20" height="30" fill="%s"/>' % (GRAY, "#64748b")
    vase = '<path d="M96 168 C86 140 100 120 108 100 H134 C142 120 156 140 146 168Z" fill="#c96a3c"/><ellipse cx="121" cy="100" rx="13" ry="4" fill="#a3502a"/>'
    bowls = "".join('<g transform="rotate(-12 %s 70)"><path d="M%s 60 h36 c0 16 -8 22 -18 22 c-10 0 -18 -6 -18 -22Z" fill="#c96a3c"/></g>' % (x + 18, x) for x in (20, 180))
    return frame("pottery", "#f5efe6", bowls + wheel + vase + '<path d="M60 170 a60 12 0 0 0 30 10" stroke="#fff" stroke-width="2" fill="none"/>' + motion(206, 166, 2, GRAY, 14), "#e7dcc6", 200)

@scene("removal")
def _():
    door = '<rect x="170" y="40" width="60" height="160" fill="#2c1f14"/><rect x="230" y="40" width="10" height="160" fill="#c4935e"/>'
    sofa = '<g transform="rotate(-10 110 130)"><rect x="50" y="110" width="120" height="40" rx="10" fill="%s"/><rect x="50" y="90" width="120" height="26" rx="10" fill="#a58bff"/></g>' % PURPLE
    a = P(40, 214, 0.65, BLUE, "worried", arms=[("R", -40, 30)])
    b = P(170, 214, 0.65, ORANGE, "worried", arms=[("L", -140, 30)])
    return frame("removal", "#f5efe6", door + sofa + a + b + arrow(150, 60, 200, 60, ORANGE, 4) + sweat(56, 106), "#e7dcc6", 214)

@scene("sensitive")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 1.0, GREEN, "think")
    nose = '<ellipse cx="%s" cy="%s" rx="14" ry="10" fill="%s"/>' % (f(hx + 16), f(hy + 6), "#ffb8a0")
    smell = '<path d="M110 100 q20 -10 40 0 t40 0" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="3 6"/>' % ORANGE
    curry = '<ellipse cx="190" cy="150" rx="32" ry="10" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M164 150 q26 -14 52 0Z" fill="#c98a2e"/>'
    return frame("sensitive", "#fff8ee", p + nose + smell + curry + text(190, 70, "curry!", 14, ORANGE, 900) + '<path d="M%s %s l-8 -6 M%s %s l-8 0" stroke="%s" stroke-width="2"/>' % (f(hx + 34), f(hy - 4), f(hx + 36), f(hy + 6), ORANGE), "#f1e2c9", 214)

@scene("statistics")
def _():
    axes = '<path d="M30 30 V190 H210" stroke="%s" stroke-width="3" fill="none"/>' % INK
    bars = "".join('<rect x="%s" y="%s" width="26" height="%s" rx="3" fill="%s"/>' % (44 + i * 36, 190 - hh, hh, c) for i, (hh, c) in enumerate(((60, BLUE), (100, BLUE), (140, ORANGE), (80, BLUE), (120, BLUE))))
    pie = '<circle cx="190" cy="50" r="24" fill="%s"/><path d="M190 50 L190 26 A24 24 0 0 1 214 50Z" fill="%s"/>' % (GREEN, YELLOW)
    return frame("statistics", "#f2f6ff", axes + bars + pie + text(130, 44, "%", 18, ORANGE, 900))

@scene("substantial")
def _():
    pl = plate(120, 180, 2.4)
    food = '<ellipse cx="80" cy="166" rx="24" ry="12" fill="#fff"/><circle cx="80" cy="164" r="8" fill="%s"/>' % YELLOW + '<rect x="110" y="120" width="40" height="40" rx="6" fill="#e8b86f"/><rect x="114" y="98" width="36" height="30" rx="6" fill="#d9a35a"/><rect x="118" y="80" width="32" height="24" rx="6" fill="#e8b86f"/>' + '<path d="M156 160 q20 -20 40 0Z" fill="%s"/><path d="M160 150 q6 -6 12 0 M174 146 q6 -6 12 0" stroke="#c0392b" stroke-width="5" fill="none"/>' % "#7cc48a"
    return frame("substantial", "#fff8ee", pl + food + text(120, 40, "BIG!", 18, ORANGE, 900) + mug(30, 110, 0.9, BLUE), "#f1e2c9", 200)

@scene("supervise")
def _():
    p, h, (hx, hy, hr) = person(60, 214, 0.9, BLUE, "proud", arms=[("R", -20, 30)])
    clip = '<rect x="%s" y="%s" width="26" height="34" rx="3" fill="%s"/><rect x="%s" y="%s" width="20" height="26" fill="#fff"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 20), BROWN, f(h["R"][0] - 1), f(h["R"][1] - 14))
    stu = P(160, 214, 0.6, ORANGE, "smile") + P(210, 214, 0.6, GREEN, "smile") + chef_hat(160, 140, 0.6) + chef_hat(210, 140, 0.6)
    look = '<path d="M84 110 L150 150" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % GRAY
    return frame("supervise", "#fff8ee", look + stu + p + clip, "#f1e2c9", 214)

@scene("temporary")
def _():
    roof = '<path d="M0 40 L120 10 L240 40 V56 H0Z" fill="%s"/><path d="M110 56 l6 6 l-4 4" stroke="%s" stroke-width="3" fill="none"/>' % (RED, INK)
    drops = '<path d="M116 80 q-5 8 0 11 q5 -3 0 -11z M116 110 q-5 8 0 11 q5 -3 0 -11z" fill="#7cc4ff"/>'
    bucket = '<path d="M90 150 h52 l-6 50 h-40Z" fill="%s"/><path d="M90 150 q26 -20 52 0" stroke="%s" stroke-width="3" fill="none"/>' % (BLUE, GRAY)
    tag = '<rect x="150" y="160" width="80" height="26" rx="5" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(190, 178, "temporary", 11, INK, 900)
    return frame("temporary", "#f2f2f5", roof + drops + bucket + tag + clock(50, 120, 18), "#e0e0e8", 200)

@scene("warehouse")
def _():
    hall = '<path d="M10 200 V70 L120 30 L230 70 V200Z" fill="#cfd8e6"/>'
    shelves = "".join('<rect x="%s" y="%s" width="60" height="6" fill="#64748b"/>' % (x, y) for x in (30, 150) for y in (110, 150, 190))
    boxes = "".join(box(x + 4 + k * 18, y - 16, 16, 16) for x in (30, 150) for y in (110, 150, 190) for k in range(3))
    fl = '<rect x="100" y="150" width="30" height="40" fill="%s"/><path d="M130 160 v30 M130 186 h14" stroke="%s" stroke-width="4"/>' % (YELLOW, INK)
    return frame("warehouse", "#e6f0ff", hall + shelves + boxes + fl, "#94a3b8", 200)

@scene("competitive")
def _():
    chair_ = chair(200, 200, 1.2)
    ppl = "".join(P(30 + i * 28, 214 - (i % 2) * 6, 0.5, c, "angry") for i, c in enumerate((BLUE, ORANGE, GREEN, PINK, PURPLE, RED)))
    return frame("competitive", "#fff3ea", chair_ + ppl + motion(190, 150, 3) + text(200, 70, "1 seat", 14, RED, 900) + text(80, 60, "20 : 1", 20, INK, 900), "#f3dccb", 210)

@scene("engage")
def _():
    a = P(50, 214, 0.75, BLUE, "angry", arms=[("R", -30, 30)])
    b = P(190, 214, 0.75, ORANGE, "angry", arms=[("L", 210, 30)])
    oni = lambda x, y, c: '<path d="M%s %s l20 -30 l20 30Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><rect x="%s" y="%s" width="22" height="12" fill="%s"/><circle cx="%s" cy="%s" r="5" fill="%s"/>' % (x - 20, y, x - 11, y - 12, INK, x, y - 16, c)
    b1 = bubble(10, 20, 90, 60, "", "L") + oni(55, 66, RED)
    b2 = bubble(140, 20, 90, 60, "", "R") + oni(185, 66, "#f2b84b")
    return frame("engage", "#f6f2ff", b1 + b2 + a + b + text(120, 140, "VS", 16, PURPLE, 900), "#e4def5", 214)

@scene("finance")
def _():
    pig = '<ellipse cx="100" cy="140" rx="56" ry="40" fill="%s"/><circle cx="148" cy="130" r="14" fill="#ffb3c7"/><circle cx="144" cy="128" r="2" fill="%s"/><circle cx="152" cy="128" r="2" fill="%s"/><path d="M80 104 l8 -14 l8 14" fill="%s"/><rect x="88" y="100" width="24" height="5" rx="2" fill="%s"/><path d="M60 176 v14 M80 178 v14 M120 178 v14 M140 176 v14" stroke="%s" stroke-width="8"/>' % (PINK, INK, INK, PINK, INK, PINK)
    coins = coin(100, 70, 0.9) + coin(170, 60, 0.8) + bill(190, 110, 0.8, 10)
    chart = '<path d="M170 150 L190 170 L210 160 L230 190" stroke="%s" stroke-width="4" fill="none"/>' % RED
    return frame("finance", "#fff0f6", pig + coins + chart + arrow(100, 90, 100, 104, YELLOW, 3), "#f5d6e3", 200)

@scene("forbid")
def _():
    pad = '<rect x="60" y="80" width="120" height="70" rx="30" fill="%s"/><path d="M84 115 h24 M96 103 v24" stroke="#fff" stroke-width="6"/><circle cx="148" cy="106" r="6" fill="%s"/><circle cx="162" cy="122" r="6" fill="%s"/>' % (INK, RED, GREEN)
    no = '<circle cx="120" cy="115" r="80" fill="none" stroke="%s" stroke-width="10"/><path d="M64 59 L176 171" stroke="%s" stroke-width="10"/>' % (RED, RED)
    return frame("forbid", "#fff3ea", pad + no + text(120, 222, "Mon–Fri", 14, RED, 900))

@scene("inspection")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, "#fff", "think", arms=[("R", -20, 30)])
    clip = '<rect x="%s" y="%s" width="26" height="34" rx="3" fill="%s"/><rect x="%s" y="%s" width="20" height="26" fill="#fff"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 20), BROWN, f(h["R"][0] - 1), f(h["R"][1] - 14)) + check(h["R"][0] + 9, h["R"][1] - 6, 0.3)
    stove = '<rect x="130" y="130" width="100" height="70" fill="#cbd5e1"/>' + pot(170, 130, 0.8) + cat(210, 130, 0.5)
    return frame("inspection", "#f2f6ff", stove + p + clip + magnifier(150, 70, 1.2) + text(214, 70, "?", 16, PURPLE, 900), "#dbe4f5", 214)

@scene("ongoing")
def _():
    crane = '<path d="M60 200 V30 H200" stroke="%s" stroke-width="8" fill="none"/><path d="M180 30 V100" stroke="%s" stroke-width="2"/><rect x="166" y="100" width="28" height="18" fill="%s"/>' % (YELLOW, INK, ORANGE)
    bld = '<rect x="100" y="140" width="110" height="60" fill="#cfd8e6"/><path d="M100 140 V120 H130 V140 M150 140 V110 H180 V140" stroke="#64748b" stroke-width="3" fill="none"/>'
    sign_ = sign(14, 140, 80, 30, "WORKING", YELLOW, INK, 11)
    return frame("ongoing", "#e6f0ff", crane + bld + sign_ + cone(200, 196, 0.6) + arrow(150, 80, 120, 80, GRAY, 3) + text(110, 70, "…", 18, GRAY, 900), "#cbd5e1", 200)

@scene("opponent")
def _():
    board = '<rect x="70" y="140" width="100" height="16" fill="%s"/>' % BROWN + "".join('<rect x="%s" y="126" width="12" height="14" fill="%s"/>' % (80 + i * 16, INK if i % 2 else "#fff") for i in range(6))
    a = P(40, 214, 0.85, BLUE, "worried")
    k = P(200, 214, 0.5, ORANGE, "smirk")
    return frame("opponent", "#f6f2ff", board + a + k + text(120, 60, "VS", 26, PURPLE, 900) + sweat(60, 100), "#e4def5", 214)

@scene("shrink")
def _():
    big = '<path d="M20 60 L50 50 H80 L110 60 L118 96 L100 100 V150 H30 V100 L12 96Z" fill="none" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/>' % GRAY
    c = cat(170, 200, 1.1)
    small = '<path d="M152 160 L162 156 H184 L194 160 L196 172 L190 174 V190 H156 V174 L150 172Z" fill="%s"/>' % RED
    return frame("shrink", "#fff8ee", big + arrow(110, 120, 150, 150, ORANGE, 5) + c + small, "#f1e2c9", 200)

@scene("theft")
def _():
    garden = '<rect x="0" y="150" width="240" height="50" fill="#a9d07a"/>' + flower_(40, 170, 0.8) + flower_(200, 170, 0.8, YELLOW)
    g = gnome(120, 170, 1.0, True)
    steps = "".join('<ellipse cx="%s" cy="%s" rx="5" ry="3" fill="#6b8f4a"/>' % (140 + i * 18, 180 + (i % 2) * 8) for i in range(5))
    return frame("theft", "#e6f2ff", garden + g + steps + text(120, 60, "?!", 22, RED, 900) + magnifier(60, 90, 1.0), "#8ab85e", 200)

@scene("alert")
def _():
    d = dog(80, 200, 1.3, BROWN, True)
    ears = '<path d="M84 104 l4 -16 l8 12Z" fill="#7a4f2f"/>'
    leaf = '<path d="M190 150 q20 -20 30 0 q-14 14 -30 0Z" fill="%s"/>' % ORANGE
    bark = text(150, 80, "WOOF!", 16, RED, 900) + '<path d="M120 100 l10 -4 M122 110 l12 0" stroke="%s" stroke-width="3"/>' % RED
    return frame("alert", "#2a2f55", '<circle cx="200" cy="40" r="14" fill="#fff6c2"/>' + d + bark + leaf, "#3a3f6a", 200)

@scene("contribution")
def _():
    boxx = '<rect x="70" y="110" width="100" height="90" rx="6" fill="%s"/><rect x="100" y="110" width="40" height="6" rx="3" fill="%s"/>' % (RED, INK) + heart(120, 160, 1.2, "#fff")
    p, h, _h = person(200, 214, 0.75, GREEN, "smile", arms=[("L", -150, 34)])
    c = coin(130, 80, 0.9) + arrow(130, 92, 124, 108, YELLOW, 3)
    return frame("contribution", "#fff8ee", boxx + p + c + coin(60, 60, 0.7) + coin(90, 40, 0.6), "#f1e2c9", 200)

@scene("hybrid")
def _():
    c = car(110, 160, 2.0, GREEN)
    leaf = '<path d="M80 100 q20 -30 40 0 q-20 16 -40 0Z" fill="#7cdb92"/>'
    plug = '<path d="M190 100 v20 M200 100 v20" stroke="%s" stroke-width="4"/><rect x="184" y="120" width="22" height="20" rx="3" fill="%s"/><path d="M195 140 q0 20 -14 20" stroke="%s" stroke-width="4" fill="none"/>' % (INK, GRAY, INK)
    fuel = '<rect x="20" y="70" width="30" height="40" rx="4" fill="%s"/>' % RED
    return frame("hybrid", "#eef8f1", leaf + c + plug + fuel + text(120, 50, "+", 22, GREEN, 900) + text(35, 60, "GAS", 10, RED, 900) + text(195, 70, "ELEC", 10, BLUE, 900), "#cfe5c4", 190)

@scene("impressive")
def _():
    cups = ""
    rows = [5, 4, 3, 2, 1]
    for r, n in enumerate(rows):
        for k in range(n):
            x = 120 - (n - 1) * 17 + k * 34; y = 200 - r * 28
            cups += '<path d="M%s %s h26 l-4 -26 h-18Z" fill="#fff3c4" stroke="#e8c27a" stroke-width="2"/>' % (x - 13, y)
    return frame("impressive", "#fff3ea", cups + star(40, 50, 12) + star(200, 40, 12) + text(120, 40, "WOW", 18, ORANGE, 900), "#f3dccb", 200)

@scene("isolate")
def _():
    snow = '<rect x="0" y="0" width="240" height="240" fill="#eef4ff"/>' + "".join('<circle cx="%s" cy="%s" r="3" fill="#fff"/>' % ((i * 47 + i * i * 11) % 240, (i * 31 + i * i * 7) % 240) for i in range(30))
    village = '<ellipse cx="120" cy="130" rx="70" ry="44" fill="#cfd8e6"/>' + house(95, 140, 0.6) + house(145, 145, 0.6, "#fff", BLUE)
    road = '<path d="M0 200 Q60 180 70 150" stroke="#b8c4d6" stroke-width="10" fill="none"/>'
    return frame("isolate", "#eef4ff", snow + road + village + cross(30, 186, 0.7) + text(120, 60, "3 days", 14, BLUE, 900))

@scene("possession")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 0.95, ORANGE, "love", arms=[("L", 30, 30), ("R", 150, 30)])
    spoon = '<ellipse cx="110" cy="110" rx="12" ry="16" fill="#e2e8f0" stroke="%s" stroke-width="2"/><rect x="106" y="124" width="8" height="40" rx="3" fill="#e2e8f0" stroke="%s" stroke-width="2"/>' % (GRAY, GRAY)
    return frame("possession", "#fff8ee", p + '<g transform="translate(40 20)">' + spoon + "</g>" + ribbon(170, 140, 0.8) + heart(190, 60, 1.0, PINK) + star(50, 50, 10), "#f1e2c9", 214)

@scene("protective")
def _():
    p, h, (hx, hy, hr) = person(90, 214, 1.0, "#fff", "smile")
    g = goggles(hx, hy - 4, 1.0)
    flask = '<path d="M170 100 v30 l-24 50 h60 l-24 -50 v-30Z" fill="#bff0c8" stroke="%s" stroke-width="3"/><path d="M156 170 h40" stroke="#2fb36b" stroke-width="6"/>' % GRAY
    splash = '<circle cx="150" cy="80" r="4" fill="%s"/><circle cx="140" cy="94" r="3" fill="%s"/>' % (GREEN, GREEN)
    return frame("protective", "#eef6ff", p + g + flask + splash + check(40, 40, 0.6), "#dbe4f5", 214)

@scene("storage")
def _():
    room = '<rect x="20" y="20" width="200" height="180" fill="#d9cfbf"/>'
    chairs_ = "".join(chair(x, y, 0.7, BROWN) for x, y in ((50, 200), (80, 196), (110, 200), (60, 150), (95, 148), (50, 104)))
    tro = '<path d="M170 120 h30 v10 q0 20 -15 22 q-15 -2 -15 -22Z" fill="%s"/><rect x="180" y="150" width="10" height="16" fill="%s"/><rect x="172" y="166" width="26" height="8" fill="%s"/>' % (YELLOW, YELLOW, BROWN)
    return frame("storage", "#f2ede4", room + chairs_ + tro + text(185, 100, "?", 18, PURPLE, 900) + box(130, 160, 40, 40) + box(134, 124, 34, 36) + box(180, 176, 30, 24) + box(140, 96, 26, 28), "#a8967c", 200)

@scene("uncover")
def _():
    cookies_ = "".join(cookie(80 + i * 30, 150, 12) for i in range(3))
    pl = plate(110, 160, 1.2)
    cloth = '<path d="M130 60 Q170 40 200 70 L210 110 Q180 120 150 100Z" fill="%s"/>' % RED
    tag = '<rect x="40" y="170" width="80" height="22" rx="4" fill="%s"/>' % YELLOW + text(80, 185, "SUPERMARKET", 8, INK, 900)
    hand = '<circle cx="200" cy="70" r="8" fill="%s"/>' % SKIN
    return frame("uncover", "#f6f2ff", pl + cookies_ + tag + cloth + hand + arrow(150, 120, 190, 90, ORANGE, 4) + text(50, 60, "Aha!", 16, PURPLE, 900), "#e4def5", 200)

@scene("wilderness")
def _():
    mts = '<path d="M0 160 L60 70 L110 150 L160 60 L240 160Z" fill="#7b8fb0"/>'
    trees = "".join(tree(x, 190, 0.6, "#2f8a50") for x in (20, 50, 190, 220))
    tent = '<path d="M90 190 L120 140 L150 190Z" fill="%s"/><path d="M120 140 V190" stroke="#fff" stroke-width="2"/>' % ORANGE
    ph = '<rect x="170" y="20" width="30" height="50" rx="5" fill="%s"/><rect x="174" y="26" width="22" height="36" fill="#dbeafe"/>' % INK + cross(185, 44, 0.4)
    return frame("wilderness", "#e6f4ff", mts + trees + tent + ph + text(150, 90, "no signal", 10, RED, 900), "#8ab85e", 190)

@scene("checkup")
def _():
    doc = P(70, 214, 0.9, "#fff", "smile", arms=[("R", -10, 40)])
    steth = '<path d="M60 140 q-6 24 14 30 q20 -6 14 -30" stroke="%s" stroke-width="3" fill="none"/><circle cx="74" cy="170" r="5" fill="%s"/>' % (INK, GRAY)
    pat = P(180, 214, 0.8, BLUE, "smile")
    chart = '<rect x="150" y="20" width="70" height="50" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><path d="M156 46 h12 l6 -14 l8 26 l6 -12 h28" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("checkup", "#eef6ff", doc + steth + pat + chart + check(40, 40, 0.6), "#dbe4f5", 214)

@scene("debt")
def _():
    notes = "".join('<g transform="rotate(%s %s %s)"><rect x="%s" y="%s" width="80" height="44" rx="4" fill="#fff8d6" stroke="#e8c27a" stroke-width="2"/>%s%s</g>' % (r, x + 40, y + 22, x, y, text(x + 40, y + 20, "I.O.U.", 12, RED, 900), text(x + 40, y + 36, "1 bread", 10, INK, 800)) for x, y, r in ((20, 30, -8), (140, 40, 6), (80, 90, -3)))
    p = P(120, 214, 0.6, ORANGE, "worried")
    return frame("debt", "#f5efe6", notes + p + sweat(140, 150), "#e7dcc6", 214)

@scene("equality")
def _():
    beam = '<path d="M30 80 H210" stroke="%s" stroke-width="6"/><path d="M120 80 V190 M100 190 h40" stroke="%s" stroke-width="6"/>' % (INK, INK)
    pans = '<path d="M50 80 L30 130 H70Z M190 80 L170 130 H210Z" fill="none" stroke="%s" stroke-width="2"/><path d="M24 130 h52 q-4 14 -26 14 q-22 0 -26 -14Z M164 130 h52 q-4 14 -26 14 q-22 0 -26 -14Z" fill="%s"/>' % (GRAY, YELLOW)
    cakes = cake_(50, 118, 0.7) + cake_(190, 118, 0.7)
    return frame("equality", "#f6f8f2", beam + pans + cakes + text(120, 50, "=", 26, GREEN, 900), "#e4ead8", 200)

@scene("fluid")
def _():
    glass = '<path d="M80 60 H160 L150 200 H90Z" fill="#fff" stroke="#b8c8de" stroke-width="3"/><path d="M84 100 H156 L150 198 H90Z" fill="#9fd6ff"/>'
    pour = '<path d="M180 20 L200 40 L170 70 L150 50Z" fill="%s"/><path d="M160 64 Q140 80 130 100" stroke="#9fd6ff" stroke-width="8" fill="none"/>' % BLUE
    drops = '<path d="M50 140 q-8 12 0 16 q8 -4 0 -16z M40 100 q-6 10 0 13 q6 -3 0 -13z" fill="#9fd6ff"/>'
    return frame("fluid", "#eef6ff", glass + pour + drops, "#dbe4f5", 200)

@scene("investigation")
def _():
    p, h, (hx, hy, hr) = person(60, 214, 0.8, BLUE, "surprised", arms=[("R", -50, 34)])
    beam = '<path d="M%s %s L90 90 L160 90Z" fill="#fff6c2" opacity=".7"/>' % (f(h["R"][0]), f(h["R"][1]))
    return frame("investigation", "#3a3f6a", '<rect x="0" y="0" width="240" height="90" fill="#cbb79a"/>' + beam + '<rect x="70" y="40" width="110" height="50" fill="#2c1f14"/>' + raccoon(104, 88, 0.9) + raccoon(150, 88, 0.6) + p + magnifier(200, 160, 1.2), "#2c3157", 214)

@scene("moisture")
def _():
    win = '<rect x="40" y="30" width="160" height="150" rx="6" fill="#cfe0f0" stroke="#fff" stroke-width="8"/><path d="M120 30 V180" stroke="#fff" stroke-width="6"/>'
    drops = "".join('<path d="M%s %s q-5 8 0 11 q5 -3 0 -11z" fill="#7cc4ff"/><path d="M%s %s v%s" stroke="#9fd6ff" stroke-width="2"/>' % (x, y, x, y + 11, 10 + (x % 3) * 8) for x, y in ((60, 50), (90, 80), (150, 60), (180, 100), (70, 120), (140, 130), (170, 150)))
    return frame("moisture", "#eaf2f8", win + drops + text(200, 220, "humid", 12, BLUE, 900, "end"), "#cfdce8", 200)

@scene("outbreak")
def _():
    gs = germ_(120, 90, 1.2) + germ_(60, 60, 0.8) + germ_(190, 70, 0.8) + germ_(40, 140, 0.7) + germ_(200, 140, 0.7)
    arrows_ = "".join(arrow(120, 90, 120 + 70 * math.cos(math.radians(a)), 90 + 50 * math.sin(math.radians(a)), RED, 3) for a in (-150, -30, 150, 30))
    s = sign(60, 170, 120, 30, "SCHOOL CLOSED", RED, "#fff", 12, False)
    return frame("outbreak", "#fdf0f0", arrows_ + gs + s)

@scene("permanently")
def _():
    shop = '<rect x="30" y="50" width="180" height="150" fill="#e8dccb"/><path d="M20 50 H220 L210 80 H30Z" fill="%s"/>' % GREEN + text(120, 72, "BOOKS", 14, "#fff", 900)
    boards = '<path d="M60 100 L180 180 M180 100 L60 180" stroke="%s" stroke-width="12"/>' % BROWN
    s = '<rect x="70" y="120" width="100" height="34" rx="4" fill="#fff"/>' + text(120, 143, "CLOSED", 18, RED, 900)
    inf = '<path d="M120 26 c-8 -10 -22 -10 -22 0 c0 10 14 10 22 0 c8 -10 22 -10 22 0 c0 10 -14 10 -22 0Z" stroke="%s" stroke-width="4" fill="none"/>' % PURPLE
    return frame("permanently", "#f2f2f5", shop + boards + s + inf, "#cbd5e1", 200)

@scene("plantation")
def _():
    hills = '<path d="M0 120 Q60 70 120 110 T240 100 V240 H0Z" fill="#7cc48a"/>'
    rows = "".join('<path d="M0 %s Q60 %s 120 %s T240 %s" stroke="#2f8a50" stroke-width="8" fill="none" stroke-linecap="round"/>' % (130 + i * 22, 90 + i * 22, 130 + i * 22, 120 + i * 22) for i in range(5))
    cup = '<path d="M170 30 h40 v20 q0 14 -20 14 q-20 0 -20 -14Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/><ellipse cx="190" cy="32" rx="18" ry="4" fill="#9ab86a"/>'
    return frame("plantation", "#e6f4ff", sun(50, 40, 16) + hills + rows + cup)

@scene("satellite")
def _():
    earth = '<circle cx="80" cy="190" r="100" fill="#4f7cff"/><path d="M20 140 q30 -20 50 0 q20 20 50 0 M40 200 q30 -10 50 10" fill="none" stroke="#2fb36b" stroke-width="16" stroke-linecap="round"/>'
    typh = '<g transform="translate(110 150)"><path d="M0 0 m-20 0 a20 20 0 1 1 40 0 M0 0 m10 0 a10 10 0 1 1 -20 0" stroke="#fff" stroke-width="5" fill="none"/></g>'
    sat = '<g transform="translate(170 60) rotate(-20)"><rect x="-12" y="-12" width="24" height="24" rx="3" fill="%s"/><rect x="-52" y="-7" width="36" height="14" fill="%s"/><rect x="16" y="-7" width="36" height="14" fill="%s"/><path d="M-16 0 h4 M12 0 h4" stroke="%s" stroke-width="3"/></g>' % (GRAY, BLUE, BLUE, INK)
    beam = '<path d="M164 76 L110 140 L140 150Z" fill="#fff6c2" opacity=".4"/>'
    small = "".join('<circle cx="%s" cy="%s" r="1.5" fill="#fff"/>' % ((i * 61 + i * i * 7) % 240, (i * 29 + i * i * 13) % 110) for i in range(16))
    return frame("satellite", "#141833", small + earth + beam + typh + sat)


def chicken(x, base, s=1, flip=False):
    t = 'translate(%s %s) scale(%s %s)' % (x, base, -s if flip else s, s)
    return ('<g transform="%s"><ellipse cx="0" cy="-16" rx="16" ry="13" fill="#fff" stroke="#e2e8f0" stroke-width="2"/><circle cx="12" cy="-30" r="8" fill="#fff" stroke="#e2e8f0" stroke-width="2"/><path d="M10 -40 q3 -6 6 0 q3 -6 5 2Z" fill="%s"/>'
            '<path d="M19 -30 l7 2 l-7 3z" fill="%s"/><circle cx="14" cy="-32" r="1.6" fill="%s"/><path d="M-4 -3 v6 M4 -3 v6" stroke="%s" stroke-width="3"/></g>') % (t, RED, YELLOW, INK, ORANGE)
def onigiri(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><path d="M0 -18 C10 -18 22 10 18 14 C14 18 -14 18 -18 14 C-22 10 -10 -18 0 -18Z" fill="#fff" stroke="#e2e8f0" stroke-width="2"/><rect x="-10" y="4" width="20" height="12" fill="%s"/></g>' % (x, y, s, INK)
def dumbbell(x, y, s=1, rot=0):
    return '<g transform="translate(%s %s) rotate(%s) scale(%s)"><rect x="-22" y="-3" width="44" height="6" fill="%s"/><rect x="-30" y="-14" width="10" height="28" rx="3" fill="%s"/><rect x="20" y="-14" width="10" height="28" rx="3" fill="%s"/></g>' % (x, y, rot, s, GRAY, INK, INK)


@scene("behavioral")
def _():
    pup = dog(80, 200, 1.0, "#d9a35a")
    shoe_ = shoe(130, 190, 1.0, RED) + '<path d="M120 176 l4 -6 l4 6 l4 -6" stroke="%s" stroke-width="2" fill="none"/>' % INK
    t, h, _h = person(200, 214, 0.75, GREEN, "think", arms=[("L", 200, 30)])
    clip = '<rect x="%s" y="%s" width="22" height="28" rx="3" fill="%s"/>' % (f(h["L"][0] - 18), f(h["L"][1] - 14), BROWN)
    return frame("behavioral", "#f6f8f2", pup + shoe_ + t + clip + text(60, 60, "NO!", 16, RED, 900) + text(120, 140, "chew", 12, GRAY, 900), "#e4ead8", 210)

@scene("define")
def _():
    bk = '<rect x="30" y="30" width="180" height="160" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><path d="M120 30 V190" stroke="#c7cbe0" stroke-width="2"/>'
    entry = text(44, 64, "snack", 16, BLUE, 900, "start") + text(44, 84, "(n.)", 11, GRAY, 800, "start") + '<path d="M44 100 h66 M44 116 h56 M44 132 h62" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>'
    right = pizza_slice(166, 100, 1.2) + text(166, 160, "= small?", 12, ORANGE, 900)
    return frame("define", "#f2f6ff", bk + entry + right + '<rect x="40" y="48" width="70" height="22" fill="#fff07a" opacity=".5"/>')

@scene("due")
def _():
    cal = calendar(90, 100, 2.2, False) + '<circle cx="82" cy="102" r="12" fill="none" stroke="%s" stroke-width="4"/>' % RED + text(82, 140, "DUE", 14, RED, 900)
    p = P(200, 214, 0.6, ORANGE, "shock")
    rep = doc_(200, 60, 40, 50, 10, 4)
    return frame("due", "#f2f2f5", cal + p + rep + text(200, 120, "!!", 16, RED, 900), "#e0e0e8", 214)

@scene("fame")
def _():
    scr = '<rect x="20" y="20" width="200" height="130" rx="10" fill="%s"/><rect x="28" y="28" width="184" height="114" rx="4" fill="#dbeafe"/>' % INK
    p = '<g transform="rotate(-30 110 110)">%s</g>' % P(110, 140, 0.55, BLUE, "shock", arms=[("L", -150, 22), ("R", -30, 22)])
    b = banana(140, 132, 0.4, YELLOW, 0)
    play = '<path d="M180 120 l14 8 l-14 8Z" fill="%s"/>' % RED
    views = text(120, 180, "1,000,000 views", 14, RED, 900) + heart(40, 200, 0.6, PINK) + heart(200, 200, 0.6, PINK) + star(120, 214, 8)
    return frame("fame", "#fff3ea", scr + p + b + play + views)

@scene("leverage")
def _():
    rock = '<path d="M150 150 C150 110 210 100 220 140 L226 170 H150Z" fill="#94a3b8"/>'
    lever = '<path d="M30 110 L190 170" stroke="%s" stroke-width="8" stroke-linecap="round"/>' % BROWN
    fulcrum = '<path d="M130 170 L148 140 L166 170Z" fill="%s"/>' % INK
    p, h, _h = person(30, 214, 0.6, ORANGE, "proud", arms=[("R", -60, 24)])
    return frame("leverage", "#f5efe6", rock + lever + fulcrum + p + arrow(50, 70, 50, 100, RED, 4) + arrow(200, 120, 200, 90, GREEN, 4), "#d9cfbf", 170)

@scene("multiple")
def _():
    st = "".join(doc_(60 + i * 12, 100 - i * 8, 70, 90, -6 + i * 3, 4) for i in range(6))
    copier = '<rect x="150" y="120" width="80" height="70" rx="6" fill="%s"/><rect x="160" y="110" width="60" height="12" fill="#cbd5e1"/>' % GRAY + text(190, 160, "×50", 16, "#fff", 900)
    return frame("multiple", "#f2f2f5", st + copier, "#e0e0e8", 196)

@scene("row")
def _():
    water = '<rect x="0" y="130" width="240" height="110" fill="#7fb8e8"/><path d="M0 140 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none"/>'
    boat = '<path d="M50 140 H190 L170 170 H70Z" fill="%s"/>' % BROWN
    p, h, _h = person(120, 150, 0.6, ORANGE, "happy", arms=[("L", 150, 30), ("R", 30, 30)])
    oars = '<path d="M%s %s L40 190 M%s %s L200 190" stroke="%s" stroke-width="5"/>' % (f(h["L"][0]), f(h["L"][1]), f(h["R"][0]), f(h["R"][1]), "#7a4f2f")
    blades = '<ellipse cx="38" cy="194" rx="10" ry="5" fill="#7a4f2f"/><ellipse cx="202" cy="194" rx="10" ry="5" fill="#7a4f2f"/>'
    return frame("row", "#e6f2ff", water + p + boat + oars + blades + motion(40, 100, 3, "#fff"))

@scene("vegetation")
def _():
    ground = '<path d="M0 240 V120 Q120 80 240 120 V240Z" fill="#5fae5a"/>'
    plants = "".join(tree(x, y, sc, c) for x, y, sc, c in ((30, 170, 1.0, "#2f8a50"), (90, 150, 1.2, "#3a9a5a"), (150, 165, 1.0, "#2f8a50"), (210, 150, 1.2, "#46b06a"), (60, 220, 0.9, "#46b06a"), (180, 225, 0.9, "#3a9a5a")))
    ferns = "".join('<path d="M%s 240 q-10 -30 -24 -40 M%s 240 q10 -30 24 -40 M%s 240 v-46" stroke="#2f8a50" stroke-width="5" fill="none"/>' % (x, x, x) for x in (110, 130))
    return frame("vegetation", "#e6f4ff", ground + plants + ferns)

@scene("workforce")
def _():
    ppl = ""
    for r in range(2):
        for k in range(5):
            x = 30 + k * 45 + r * 20; base = 150 + r * 60
            ppl += P(x, base, 0.45, (BLUE, ORANGE, GREEN, PINK, PURPLE)[(k + r) % 5], "smile") + '<path d="M%s %s h20 l-4 -8 h-12Z" fill="%s"/>' % (x - 10, base - 47, YELLOW)
    return frame("workforce", "#f2f6ff", ppl, "#dbe4f5", 214)

@scene("approximately")
def _():
    c = clock(80, 100, 50, (0.6, 0.2), (0, -0.7))
    approx = text(170, 120, "≈ 2h", 30, BLUE, 900)
    return frame("approximately", "#f2f6ff", c + approx + '<path d="M40 180 Q120 150 200 180" stroke="%s" stroke-width="4" fill="none" stroke-dasharray="6 6"/>' % GRAY + car(200, 176, 0.5, RED), "#dbe4f5", 196)

@scene("bargain")
def _():
    onis = "".join(onigiri(40 + (i % 4) * 46, 100 + (i // 4) * 40, 0.9) for i in range(12))
    tag = '<g transform="rotate(-10 120 200)"><rect x="50" y="180" width="140" height="40" rx="6" fill="%s"/></g>' % RED + text(120, 208, "12 for 10!", 18, "#fff", 900)
    return frame("bargain", "#fff8ee", onis + tag + star(210, 40, 12) + text(60, 50, "SALE", 16, RED, 900))

@scene("infant")
def _():
    crib = '<rect x="30" y="120" width="180" height="70" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="3"/>' + "".join('<path d="M%s 120 V190" stroke="#c7cbe0" stroke-width="3"/>' % x for x in range(50, 210, 20))
    b = '<g transform="translate(120 104)">%s</g>' % baby(0, 0, 1.1, "happy")
    blanket = '<rect x="70" y="118" width="100" height="40" rx="12" fill="%s"/>' % "#ffd1e0"
    return frame("infant", "#f6f2ff", b + blanket + crib + zzz(160, 80) + '<circle cx="190" cy="40" r="14" fill="#fff6c2"/>', "#e4def5", 200)

@scene("populate")
def _():
    hill = '<path d="M0 240 V130 Q120 90 240 130 V240Z" fill="#a9d07a"/>'
    sh = "".join(sheep(x, y, 0.6) for x, y in ((40, 160), (90, 150), (150, 160), (200, 150), (60, 210), (120, 200), (180, 210), (220, 196)))
    p = P(120, 120, 0.4, ORANGE, "surprised")
    return frame("populate", "#e6f4ff", hill + house(40, 120, 0.5) + sh + p + text(180, 60, "sheep > people", 12, INK, 900))

@scene("routine")
def _():
    c = '<circle cx="120" cy="120" r="80" fill="#fff" stroke="%s" stroke-width="5"/>' % INK
    items = '<g transform="translate(120 56)">%s</g>' % zzz(-14, 6) + sun(184, 120, 14) + '<g transform="translate(120 184)"><rect x="-14" y="-10" width="28" height="20" rx="4" fill="%s"/></g>' % BLUE + text(56, 128, "Run!", 12, RED, 900)
    arr = '<path d="M170 60 A80 80 0 0 1 200 120" stroke="%s" stroke-width="5" fill="none"/><path d="M200 120 l-10 -8 M200 120 l6 -12" stroke="%s" stroke-width="5"/>' % (ORANGE, ORANGE)
    return frame("routine", "#fff8ee", c + items + arr + '<path d="M120 120 L120 80 M120 120 L150 130" stroke="%s" stroke-width="5" stroke-linecap="round"/>' % INK)

@scene("voucher")
def _():
    v = '<g transform="rotate(-6 120 120)"><rect x="30" y="70" width="180" height="90" rx="10" fill="%s"/><path d="M160 70 V160" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/></g>' % ORANGE
    t = text(96, 112, "MEAL", 18, "#fff", 900) + text(96, 138, "VOUCHER", 14, "#fff", 900) + text(186, 124, "¥500", 12, "#fff", 900)
    sc = '<path d="M180 180 l30 30 M210 180 l-30 30" stroke="%s" stroke-width="4"/><circle cx="180" cy="210" r="7" fill="none" stroke="%s" stroke-width="3"/><circle cx="210" cy="210" r="7" fill="none" stroke="%s" stroke-width="3"/>' % (GRAY, GRAY, GRAY)
    return frame("voucher", "#fff8ee", v + t + sc)

@scene("well-being")
def _():
    p = P(120, 214, 0.95, GREEN, "calm")
    glow = '<circle cx="120" cy="140" r="90" fill="#fff6c2" opacity=".6"/>'
    return frame("well-being", "#eef8f1", glow + p + heart(50, 60, 1.0, PINK) + heart(190, 50, 0.8, PINK) + sun(200, 120, 12) + sprout(40, 210, 1.0), "#d4ecdd", 210)

@scene("climatic")
def _():
    earth = '<circle cx="110" cy="120" r="70" fill="%s"/><path d="M60 90 q30 -20 50 0 q20 20 50 0 M70 150 q30 -10 50 10" fill="none" stroke="%s" stroke-width="14" stroke-linecap="round"/>' % (BLUE, GREEN)
    therm = '<rect x="196" y="40" width="16" height="120" rx="8" fill="#fff" stroke="%s" stroke-width="3"/><rect x="200" y="80" width="8" height="80" fill="%s"/><circle cx="204" cy="170" r="14" fill="%s"/>' % (GRAY, RED, RED)
    return frame("climatic", "#eef4ff", earth + therm + sun(40, 40, 14) + cloud(40, 200, 0.9, "#cbd5e1"))

@scene("cuisine")
def _():
    pasta = plate(70, 90, 0.9) + '<path d="M44 86 q8 -10 16 0 q8 10 16 0 q8 -10 16 0" stroke="#f2b84b" stroke-width="5" fill="none"/><circle cx="70" cy="80" r="6" fill="%s"/>' % RED
    croi = '<path d="M140 100 Q170 50 200 100 Q170 86 140 100Z" fill="#e8b86f"/>' + plate(170, 104, 0.8)
    sushi = plate(70, 180, 0.9) + '<rect x="50" y="164" width="18" height="12" rx="4" fill="#fff"/><rect x="50" y="160" width="18" height="6" rx="3" fill="#ff8a5c"/><rect x="74" y="164" width="18" height="12" rx="4" fill="#fff"/><rect x="74" y="160" width="18" height="6" rx="3" fill="#ff8a5c"/>'
    curry = plate(170, 180, 0.9) + '<path d="M140 178 q30 -16 60 0Z" fill="#c98a2e"/><path d="M150 172 q20 -12 40 -2" stroke="#fff" stroke-width="5" fill="none"/>'
    labels = text(70, 124, "Italian", 12, INK, 900) + text(170, 124, "French", 12, INK, 900) + text(70, 214, "Japanese", 12, INK, 900) + text(170, 214, "Indian", 12, INK, 900)
    return frame("cuisine", "#fff8ee", pasta + croi + sushi + curry + labels)

@scene("curious")
def _():
    cup = '<rect x="20" y="30" width="140" height="170" fill="#e8dccb" stroke="%s" stroke-width="4"/><rect x="160" y="30" width="60" height="170" fill="#d9c7a8" transform="skewY(10) translate(0 -28)"/>' % BROWN
    conts = "".join('<rect x="%s" y="%s" width="30" height="20" rx="4" fill="%s" transform="rotate(%s %s %s)"/>' % (x, y, c, r, x + 15, y + 10) for x, y, c, r in ((40, 160, "#cfe7ff", 10), (80, 150, "#ffd1e0", -20), (110, 170, "#d4f5dc", 30), (60, 120, "#fff3c4", -10), (100, 100, "#cfe7ff", 15), (130, 130, "#ffd1e0", -25)))
    c = cat(80, 200, 0.8)
    return frame("curious", "#fff8ee", cup + c + conts + text(200, 20, "?", 18, PURPLE, 900), "#f1e2c9", 200)

@scene("knowledgeable")
def _():
    books = "".join('<rect x="%s" y="%s" width="70" height="14" rx="2" fill="%s"/>' % (150 + (i % 2) * 4, 186 - i * 14, (RED, BLUE, GREEN, YELLOW, PURPLE, ORANGE, PINK, TEAL)[i]) for i in range(8))
    p = P(80, 214, 0.9, BLUE, "proud") + '<path d="M60 118 q20 -10 40 0" stroke="%s" stroke-width="3" fill="none"/>' % INK
    return frame("knowledgeable", "#f6f2ff", books + p + bulb(80, 40, 1.0) + text(130, 60, "E=mc²", 12, PURPLE, 900), "#e4def5", 200)

@scene("legislation")
def _():
    bld = '<rect x="30" y="80" width="180" height="110" fill="#e8e2d4"/><path d="M20 84 L120 30 L220 84Z" fill="#cfc6b0"/>' + "".join('<rect x="%s" y="94" width="12" height="90" fill="#fff"/>' % (44 + i * 30) for i in range(6))
    lawbook = '<rect x="80" y="150" width="80" height="60" rx="4" fill="%s"/>' % "#7a2f2f" + text(120, 186, "LAW", 18, YELLOW, 900)
    return frame("legislation", "#e6f0ff", bld + lawbook + gavel(190, 170, 0.7, -30), "#cfd8e6", 210)

@scene("makeup")
def _():
    mirror = '<ellipse cx="80" cy="100" rx="50" ry="64" fill="#dbeafe" stroke="%s" stroke-width="6"/>' % PINK
    face_ = P(80, 210, 0.7, PURPLE, "happy") + '<ellipse cx="68" cy="146" rx="5" ry="3" fill="#ff8fb1"/><ellipse cx="92" cy="146" rx="5" ry="3" fill="#ff8fb1"/>'
    lip = '<rect x="160" y="110" width="20" height="60" rx="4" fill="%s"/><path d="M162 110 l8 -24 l8 24Z" fill="%s"/>' % (INK, RED)
    brush = '<path d="M200 100 L220 180" stroke="%s" stroke-width="6"/><ellipse cx="198" cy="94" rx="8" ry="12" fill="#ffb3c7"/>' % BROWN
    compact = '<circle cx="190" cy="210" r="16" fill="#ffd1e0" stroke="%s" stroke-width="3"/>' % PINK
    return frame("makeup", "#fff0f6", mirror + face_ + lip + brush + compact, "#f5d6e3", 210)

@scene("pedestrian")
def _():
    road = '<rect x="0" y="120" width="240" height="100" fill="#64748b"/>' + "".join('<rect x="%s" y="130" width="16" height="80" fill="#fff"/>' % x for x in range(40, 200, 28))
    p = P(120, 196, 0.7, ORANGE, "smile", legs=True)
    sig = '<rect x="200" y="20" width="26" height="50" rx="4" fill="%s"/><circle cx="213" cy="34" r="8" fill="#555"/><circle cx="213" cy="56" r="8" fill="%s"/><rect x="210" y="70" width="6" height="50" fill="%s"/>' % (INK, GREEN, GRAY)
    return frame("pedestrian", "#eef0f5", road + p + sig + car(30, 100, 0.6, RED), "#cbd5e1", 220)

@scene("sewage")
def _():
    pipe = '<path d="M0 60 H90 V150 H130" stroke="%s" stroke-width="22" fill="none"/>' % GRAY
    dirty = '<path d="M130 140 q10 10 20 0" stroke="#8a6a3a" stroke-width="8" fill="none"/>'
    plant = '<rect x="140" y="110" width="80" height="80" rx="6" fill="#cfd8e6"/>' + gear(180, 150, 18, "#64748b")
    clean = '<path d="M220 170 q10 20 20 20" stroke="#7fc8ff" stroke-width="8" fill="none"/>'
    return frame("sewage", "#eef6f6", pipe + dirty + plant + clean + house(30, 60, 0.5) + check(206, 90, 0.5), "#c9d6d6", 196)

@scene("strand")
def _():
    plat = '<rect x="0" y="150" width="240" height="20" fill="#cbd5e1"/><rect x="0" y="170" width="240" height="70" fill="#64748b"/>'
    tr = '<rect x="150" y="90" width="120" height="60" rx="10" fill="%s"/>' % GREEN + "".join('<rect x="%s" y="102" width="20" height="16" rx="3" fill="#e8f4ff"/>' % x for x in (160, 190, 220))
    p, h, _h = person(70, 150, 0.7, BLUE, "sad", arms=[("R", -40, 26)])
    ice = cone(h["R"][0] + 4, h["R"][1] - 4, 0.6)
    drip = '<path d="M%s %s v12" stroke="%s" stroke-width="3"/>' % (f(h["R"][0] + 4), f(h["R"][1] + 10), PINK)
    return frame("strand", "#2a2f55", '<circle cx="40" cy="40" r="14" fill="#fff6c2"/>' + plat + tr + motion(150, 106, 3, "#fff", -20) + p + ice + drip + text(70, 40, "…", 22, "#fff", 900))

@scene("accomplishment")
def _():
    bk = book(70, 160, 1.6, BLUE)
    tro = '<path d="M140 60 h60 v20 q0 40 -30 44 q-30 -4 -30 -44Z" fill="%s"/><path d="M140 70 q-16 0 -16 16 q0 14 18 18 M200 70 q16 0 16 16 q0 14 -18 18" stroke="%s" stroke-width="5" fill="none"/><rect x="162" y="124" width="16" height="30" fill="%s"/><rect x="148" y="154" width="44" height="14" rx="3" fill="%s"/>' % (YELLOW, YELLOW, YELLOW, BROWN)
    return frame("accomplishment", "#fff8ee", bk + tro + text(70, 120, "THE END", 12, BLUE, 900) + star(40, 50, 10) + star(220, 40, 8) + check(110, 60, 0.7), "#f1e2c9", 196)

@scene("capability")
def _():
    ph = phone_(120, 130, 2.4)
    langs = "".join(bubble(x, y, 48, 24, t, "L", 10) for x, y, t in ((10, 20, "Hello"), (180, 30, "Hola"), (10, 100, "Ciao"), (190, 110, "Hallo"), (170, 190, "Salut")))
    return frame("capability", "#f2f6ff", ph + langs + text(120, 136, "50", 22, BLUE, 900))

@scene("counterpart")
def _():
    a = P(60, 214, 0.85, BLUE, "smile") + '<rect x="46" y="160" width="28" height="18" rx="3" fill="#fff"/>' + text(60, 173, "A", 10, BLUE, 900)
    b = P(180, 214, 0.85, ORANGE, "smile") + '<rect x="166" y="160" width="28" height="18" rx="3" fill="#fff"/>' + text(180, 173, "B", 10, ORANGE, 900)
    link = '<path d="M90 90 H150" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/>' % PURPLE + text(120, 80, "=", 22, PURPLE, 900)
    return frame("counterpart", "#f6f2ff", a + b + link + text(60, 40, "School A", 11, BLUE, 900) + text(180, 40, "School B", 11, ORANGE, 900), "#e4def5", 214)

@scene("livelihood")
def _():
    sea = '<rect x="0" y="140" width="240" height="100" fill="#4f9bd9"/><path d="M0 146 q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-width="3" fill="none"/>'
    boat = ship(100, 140, 1.0, RED)
    net = '<path d="M150 120 L200 190" stroke="%s" stroke-width="2"/><path d="M180 170 l30 0 l-6 30 h-18Z" fill="none" stroke="#fff" stroke-width="2"/>' % INK + fish(196, 186, 0.5)
    return frame("livelihood", "#e6f2ff", sun(200, 40, 16) + sea + boat + net + P(80, 140, 0.45, BLUE, "happy"))

@scene("overtake")
def _():
    hill = '<path d="M0 220 L240 120 V240 H0Z" fill="#a9d07a"/>'
    slow = '<g transform="rotate(-22 70 190)">%s%s</g>' % (bike(70, 200, 0.5, BLUE), P(66, 180, 0.35, BLUE, "tired"))
    fast = '<g transform="rotate(-22 160 150)">%s%s</g>' % (bike(160, 160, 0.5, RED), P(156, 140, 0.35, PURPLE, "happy", hairstyle="long", hair="#d0d0d0"))
    return frame("overtake", "#e6f4ff", hill + slow + fast + motion(130, 140, 3, GRAY) + arrow(120, 100, 180, 76, ORANGE, 4) + sweat(70, 130))

@scene("questionable")
def _():
    fr = '<rect x="40" y="20" width="160" height="190" rx="10" fill="#e8f4ff" stroke="%s" stroke-width="4"/><path d="M40 90 H200" stroke="%s" stroke-width="4"/>' % (GRAY, GRAY)
    fsh = '<g transform="translate(120 150)"><ellipse rx="40" ry="18" fill="#9aa86a"/><path d="M40 0 l20 -14 v28Z" fill="#9aa86a"/><circle cx="-24" cy="-4" r="4" fill="%s"/><path d="M-28 -8 l8 8 M-20 -8 l-8 8" stroke="%s" stroke-width="2"/></g>' % ("#fff", INK)
    smell = '<path d="M100 126 q-6 -10 0 -20 M130 126 q-6 -10 0 -20" stroke="#9ab86a" stroke-width="3" fill="none"/>'
    return frame("questionable", "#f2f2f5", fr + fsh + smell + text(120, 64, "?", 30, PURPLE, 900) + mosquito(170, 110, 0.6))

@scene("retail")
def _():
    counter = '<rect x="20" y="150" width="200" height="50" fill="%s"/>' % BROWN
    shirts = "".join('<rect x="%s" y="%s" width="40" height="14" rx="3" fill="%s"/>' % (140 + (i % 2) * 6, 136 - i * 14, (BLUE, RED, GREEN, YELLOW)[i]) for i in range(4))
    p = P(70, 150, 0.7, ORANGE, "smile")
    reg = '<rect x="60" y="120" width="40" height="30" rx="4" fill="%s"/>' % GRAY
    s = sign(70, 20, 100, 28, "SHOP", RED, "#fff", 14, False)
    return frame("retail", "#fff8ee", s + p + counter + reg + shirts + text(120, 186, "¥1,980", 14, "#fff", 900), "#f1e2c9", 200)

@scene("revive")
def _():
    wilt = pot(60, 200, 0.9) + flower_(60, 174, 0.8, PINK, 1)
    fresh = pot(180, 200, 0.9) + flower_(180, 174, 0.8, PINK, 0)
    can = '<path d="M150 70 h40 v30 h-40Z" fill="%s"/><path d="M150 76 l-24 -10" stroke="%s" stroke-width="6"/>' % (BLUE, BLUE) + '<path d="M126 70 l-4 8 M120 70 l-6 8" stroke="#7cc4ff" stroke-width="2"/>'
    return frame("revive", "#eef8f1", wilt + fresh + arrow(90, 160, 140, 160, GREEN, 5) + star(210, 100, 10), "#d4ecdd", 200)

@scene("straightforward")
def _():
    curvy = '<path d="M20 60 C60 20 80 100 120 60 C160 20 180 100 220 60" stroke="%s" stroke-width="5" fill="none" stroke-dasharray="6 6"/>' % GRAY
    straight = '<path d="M20 160 H210" stroke="%s" stroke-width="8"/>' % GREEN + arrow(190, 160, 224, 160, GREEN, 8)
    return frame("straightforward", "#f6f8f2", curvy + cross(220, 30, 0.5) + straight + check(120, 120, 0.8) + text(20, 200, "A", 18, INK, 900, "start") + text(220, 200, "B", 18, INK, 900, "end"))

@scene("tip")
def _():
    jar = '<path d="M70 90 h100 v100 a10 10 0 0 1 -10 10 h-80 a10 10 0 0 1 -10 -10Z" fill="#e8f4ff" stroke="#b8c8de" stroke-width="3"/><rect x="80" y="120" width="80" height="30" rx="4" fill="%s"/>' % YELLOW + text(120, 142, "TIPS", 16, INK, 900)
    coins = coin(100, 180, 0.9) + coin(130, 176, 0.9) + coin(115, 166, 0.8) + coin(150, 186, 0.8)
    falling = coin(120, 50, 1.0) + arrow(120, 66, 120, 86, GRAY, 3)
    return frame("tip", "#fff8ee", jar + coins + falling + heart(200, 60, 0.7, PINK), "#f1e2c9", 200)

@scene("welfare")
def _():
    hs = house(120, 196, 1.6, "#fff", ORANGE) + '<rect x="100" y="160" width="40" height="36" fill="#f2c79a"/>'
    animals = dog(60, 200, 0.7, BROWN, True) + cat(180, 200, 0.7)
    return frame("welfare", "#fff8ee", hs + heart(120, 120, 1.2, RED) + animals, "#f1e2c9", 200)

@scene("workout")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.95, BLUE, "proud", arms=[("L", -130, 36), ("R", -50, 36)])
    db = dumbbell(h["L"][0], h["L"][1] - 6, 0.6, 90) + dumbbell(h["R"][0], h["R"][1] - 6, 0.6, 90)
    return frame("workout", "#f2f6ff", p + db + sweat(hx + 24, hy - 14) + text(200, 200, "1, 2!", 14, ORANGE, 900), "#dbe4f5", 214)

@scene("dairy")
def _():
    milk = '<path d="M30 190 V110 L44 92 H76 L90 110 V190Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(60, 150, "MILK", 12, BLUE, 900)
    cheese = '<path d="M110 190 V150 L190 130 V190Z" fill="#ffd24a"/><circle cx="140" cy="170" r="6" fill="#e8b830"/><circle cx="170" cy="160" r="5" fill="#e8b830"/>'
    butter = '<rect x="150" y="80" width="60" height="30" rx="4" fill="#fff3a8"/>'
    return frame("dairy", "#eef6ff", milk + cheese + butter + text(180, 70, "BUTTER", 9, INK, 900) + cone(120, 100, 0.8, "#fff6ea"), "#dbe4f5", 190)

@scene("fake")
def _():
    p, h, (hx, hy, hr) = person(80, 214, 0.95, ORANGE, "smirk")
    st = '<path d="M%s %s q8 -8 16 0 q8 -8 16 0 q-8 8 -16 2 q-8 6 -16 -2Z" fill="%s"/>' % (f(hx - 16), f(hy + 10), INK)
    tray = '<ellipse cx="180" cy="160" rx="40" ry="8" fill="%s"/>' % GRAY + "".join('<rect x="%s" y="146" width="12" height="12" rx="2" fill="%s"/>' % (156 + i * 16, ORANGE) for i in range(4)) + sign(150, 110, 60, 22, "FREE", GREEN, "#fff", 11, False)
    tag = text(80, 40, "FAKE!", 14, RED, 900) + arrow(80, 50, 82, 120, RED, 3)
    return frame("fake", "#fff8ee", p + st + tray + tag, "#f1e2c9", 214)

@scene("fancy")
def _():
    table = '<rect x="20" y="150" width="200" height="12" fill="#fff"/><path d="M20 162 h200 v8 h-200Z" fill="#e8e2f0"/>'
    cloche = '<path d="M80 150 a40 34 0 0 1 80 0Z" fill="#e2e8f0" stroke="%s" stroke-width="2"/><circle cx="120" cy="112" r="5" fill="%s"/>' % (GRAY, GRAY)
    candles = '<rect x="40" y="110" width="8" height="40" fill="#fff"/><rect x="192" y="110" width="8" height="40" fill="#fff"/>' + flame(44, 110, 0.25) + flame(196, 110, 0.25)
    return frame("fancy", "#2c2340", '<path d="M0 60 Q120 20 240 60" stroke="%s" stroke-width="3" fill="none"/>' % YELLOW + "".join('<circle cx="%s" cy="%s" r="3" fill="%s"/>' % (x, 50 - abs(120 - x) // 10, YELLOW) for x in range(20, 240, 30)) + table + cloche + candles + star(200, 30, 8), "#3d3256", 170)

@scene("fortune")
def _():
    mach = '<rect x="50" y="20" width="140" height="190" rx="10" fill="%s"/><rect x="62" y="34" width="116" height="110" rx="4" fill="#e8f4ff"/>' % PINK
    claw = '<path d="M120 34 V70 M108 80 l12 -10 l12 10 M108 80 v8 M132 80 v8" stroke="%s" stroke-width="4" fill="none"/>' % GRAY
    toys = '<circle cx="90" cy="130" r="12" fill="%s"/><circle cx="150" cy="130" r="12" fill="%s"/><circle cx="120" cy="134" r="10" fill="%s"/>' % (YELLOW, BLUE, GREEN)
    coins = "".join(coin(20 + (i % 2) * 20, 210 - i * 14, 0.6) for i in range(6)) + text(214, 60, "¥¥¥", 14, RED, 900)
    return frame("fortune", "#fff3ea", mach + claw + toys + '<rect x="92" y="160" width="56" height="30" rx="4" fill="%s"/>' % INK + coins + bear(214, 214, 0.35), "#f3dccb", 214)

@scene("modernization")
def _():
    old = clock(60, 110, 40) + '<rect x="40" y="150" width="40" height="40" fill="%s"/>' % BROWN
    new = '<rect x="140" y="80" width="90" height="56" rx="8" fill="%s"/>' % INK + text(185, 116, "12:00", 20, "#7dff9b", 900)
    return frame("modernization", "#f2f6ff", old + arrow(100, 110, 136, 110, BLUE, 5) + new + star(200, 50, 10), "#dbe4f5", 200)

@scene("roam")
def _():
    paths = '<path d="M20 200 C60 160 30 120 80 110 S140 150 180 120 S200 60 220 80" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="5 6"/>' % "#c9a77a"
    chs = chicken(60, 190, 1.0) + chicken(150, 150, 0.9, True) + chicken(200, 210, 0.8)
    fence = "".join('<path d="M%s 60 V90" stroke="%s" stroke-width="4"/>' % (x, BROWN) for x in range(0, 240, 24)) + '<path d="M0 70 H240 M0 82 H240" stroke="%s" stroke-width="3"/>' % BROWN
    return frame("roam", "#eef8e6", fence + paths + chs, "#cfe5c4", 100)


def outlet_(x, y, s=1):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-30" y="-40" width="60" height="80" rx="10" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="-12" y="-24" width="6" height="16" rx="2" fill="%s"/><rect x="6" y="-24" width="6" height="16" rx="2" fill="%s"/><rect x="-12" y="8" width="6" height="16" rx="2" fill="%s"/><rect x="6" y="8" width="6" height="16" rx="2" fill="%s"/></g>' % (x, y, s, INK, INK, INK, INK)
def fridge_(x, y, s=1, c="#e2e8f0"):
    return '<g transform="translate(%s %s) scale(%s)"><rect x="-20" y="-60" width="40" height="60" rx="5" fill="%s" stroke="%s" stroke-width="2"/><path d="M-20 -40 H20 M12 -54 v8 M12 -34 v14" stroke="%s" stroke-width="2"/></g>' % (x, y, s, c, GRAY, GRAY)


@scene("allowance")
def _():
    env = envelope(70, 100, 2.0) + text(70, 150, "ALLOWANCE", 11, INK, 900)
    coins = coin(70, 60, 1.0) + coin(90, 50, 0.9)
    store = '<rect x="150" y="80" width="80" height="120" fill="#fff" stroke="%s" stroke-width="3"/>' % ORANGE + sign(150, 66, 80, 22, "STORE", ORANGE, "#fff", 11, False) + chips(170, 150, 0.5) + cookie(206, 150, 10)
    cal = text(70, 200, "1 week…", 12, RED, 900)
    return frame("allowance", "#fff8ee", env + coins + store + arrow(110, 100, 146, 100, GRAY, 4) + cal, "#f1e2c9", 214)

@scene("bond")
def _():
    p, h, _h = person(80, 214, 0.9, BLUE, "love", arms=[("R", 0, 40)])
    c = cat(170, 214, 1.0, eyes="closed")
    link = '<path d="M90 60 q30 -30 60 0" stroke="%s" stroke-width="5" fill="none"/>' % PINK + heart(120, 50, 1.2, PINK)
    bowl = '<path d="M180 210 h40 l-5 10 h-30Z" fill="%s"/>' % RED
    return frame("bond", "#fff0f6", link + p + c, "#f5d6e3", 214)

@scene("chronic")
def _():
    p, h, (hx, hy, hr) = person(70, 214, 0.9, PURPLE, "sad", arms=[("R", 110, 30)])
    pain = '<path d="M90 170 l8 -8 l4 10 l8 -8" stroke="%s" stroke-width="3" fill="none"/>' % RED
    cals = "".join(calendar(150 + (i % 2) * 50, 60 + (i // 2) * 70, 0.8, True) for i in range(4))
    return frame("chronic", "#f6f2ff", cals + p + pain + text(170, 214, "every day", 12, RED, 900), "#e4def5", 214)

@scene("loyalty")
def _():
    p = P(70, 214, 0.9, BLUE, "smile", legs=True)
    d = dog(160, 210, 1.1, BROWN, True)
    look = '<path d="M150 140 L100 120" stroke="%s" stroke-width="2" stroke-dasharray="4 4"/>' % PINK
    return frame("loyalty", "#f6f8f2", p + d + look + heart(130, 90, 0.9, PINK) + '<path d="M120 200 h20 v8 h-20Z" fill="#e05a3a"/>', "#e4ead8", 214)

@scene("outstanding")
def _():
    pod = '<rect x="20" y="160" width="60" height="40" fill="#cbd5e1"/><rect x="90" y="120" width="60" height="80" fill="%s"/><rect x="160" y="170" width="60" height="30" fill="#e8b86f"/>' % YELLOW + text(120, 170, "1", 30, "#fff", 900)
    p = P(120, 120, 0.6, ORANGE, "proud", arms=[("L", -130, 26), ("R", -50, 26)])
    others = P(50, 160, 0.45, GRAY, "smile") + P(190, 170, 0.45, GRAY, "smile")
    return frame("outstanding", "#fff8ee", pod + p + others + star(120, 30, 14) + star(60, 60, 8) + star(190, 50, 8), "#f1e2c9", 200)

@scene("sector")
def _():
    pie = '<circle cx="110" cy="120" r="80" fill="#cbd5e1"/><path d="M110 120 L110 40 A80 80 0 0 1 180 80Z" fill="%s"/>' % ORANGE
    lbl = '<path d="M150 60 L200 30" stroke="%s" stroke-width="2"/>' % INK + text(206, 26, "tourism", 12, ORANGE, 900)
    return frame("sector", "#f2f6ff", pie + lbl + text(110, 160, "economy", 14, INK, 900))

@scene("stability")
def _():
    top = '<rect x="40" y="110" width="160" height="12" rx="3" fill="%s"/>' % BROWN
    legs = '<path d="M56 122 V190 M184 122 V176" stroke="%s" stroke-width="8"/>' % BROWN
    bk = '<rect x="168" y="176" width="34" height="16" rx="2" fill="%s"/>' % BLUE + text(185, 188, "PHYS", 7, "#fff", 900)
    cup = mug(120, 100, 0.8, ORANGE)
    return frame("stability", "#f6f8f2", top + legs + bk + cup + check(120, 50, 0.8) + arrow(220, 150, 204, 176, RED, 3), "#e4ead8", 192)

@scene("consistency")
def _():
    axes = '<path d="M30 30 V190 H220" stroke="%s" stroke-width="3" fill="none"/>' % INK
    bars = "".join('<rect x="%s" y="110" width="26" height="80" rx="3" fill="%s"/>' % (44 + i * 36, BLUE) for i in range(5))
    line = '<path d="M30 112 H220" stroke="%s" stroke-width="2" stroke-dasharray="6 5"/>' % RED
    return frame("consistency", "#f2f6ff", axes + bars + line + text(120, 90, "41 · 41 · 41 · 41 · 41", 12, BLUE, 900) + text(200, 50, "=", 22, GREEN, 900))

@scene("deserve")
def _():
    mop = '<path d="M50 60 L70 180" stroke="%s" stroke-width="5"/><path d="M58 180 h28 l4 16 h-36Z" fill="%s"/>' % (BROWN, GRAY)
    p, h, _h = person(110, 214, 0.85, ORANGE, "happy", arms=[("R", -40, 30)])
    pz = '<circle cx="190" cy="120" r="34" fill="#e8b86f"/><circle cx="190" cy="120" r="28" fill="#ffcf6a"/>' + "".join('<circle cx="%s" cy="%s" r="5" fill="%s"/>' % (190 + 14 * math.cos(math.radians(a)), 120 + 14 * math.sin(math.radians(a)), RED) for a in range(0, 360, 72))
    return frame("deserve", "#fff8ee", mop + p + pz + sweat(130, 106) + star(200, 60, 10) + text(60, 40, "clean!", 12, BLUE, 900), "#f1e2c9", 214)

@scene("eligible")
def _():
    ticket = '<g transform="rotate(-6 120 80)"><rect x="40" y="40" width="160" height="80" rx="10" fill="%s"/><path d="M160 40 V120" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/></g>' % BLUE + text(100, 76, "STUDENT", 14, "#fff", 900) + text(100, 100, "UNDER 18", 12, YELLOW, 900)
    a = P(70, 214, 0.6, GREEN, "happy") + check(70, 130, 0.6)
    b = P(170, 214, 0.75, GRAY, "worried") + cross(170, 116, 0.6)
    return frame("eligible", "#f2f6ff", ticket + a + b, "#dbe4f5", 214)

@scene("enthusiastic")
def _():
    ppl = ""
    for i, c in enumerate((BLUE, ORANGE, GREEN, PINK, PURPLE)):
        x = 26 + i * 47
        ppl += P(x, 214, 0.55, c, "happy", arms=[("L", -120, 24), ("R", -60, 24)])
    claps = "".join('<path d="M%s %s l-6 -6 M%s %s l0 -8 M%s %s l6 -6" stroke="%s" stroke-width="2"/>' % (x - 6, 120, x, 118, x + 6, 120, ORANGE) for x in (26, 73, 120, 167, 214))
    return frame("enthusiastic", "#fff3ea", ppl + claps + text(120, 50, "Bravo!", 20, ORANGE, 900) + star(40, 40, 10) + star(200, 40, 10), "#f3dccb", 214)

@scene("firsthand")
def _():
    water = '<rect x="0" y="130" width="240" height="110" fill="#7fb8e8"/>'
    boat = '<g transform="rotate(12 160 130)"><path d="M120 130 H210 L196 152 H134Z" fill="%s"/></g>' % BROWN
    p, h, (hx, hy, hr) = person(80, 172, 0.75, BLUE, "shock", arms=[("L", -130, 30), ("R", -50, 30)])
    splash = '<path d="M40 136 q10 -20 20 0 M100 136 q10 -20 20 0" stroke="#fff" stroke-width="4" fill="none"/>'
    shiver = '<path d="M%s %s l4 -4 l4 4 l4 -4 M%s %s l4 -4 l4 4 l4 -4" stroke="%s" stroke-width="2" fill="none"/>' % (f(hx - 40), f(hy), f(hx + 26), f(hy), BLUE)
    return frame("firsthand", "#e6f2ff", p + water + boat + splash + shiver + text(80, 40, "COLD!", 18, BLUE, 900) + '<rect x="0" y="130" width="240" height="10" fill="#7fb8e8" opacity=".6"/>')

@scene("highlight")
def _():
    paper = '<rect x="30" y="30" width="150" height="170" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + "".join('<path d="M44 %s h120" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>' % y for y in (56, 76, 116, 136, 156, 176))
    hl = '<rect x="40" y="88" width="130" height="16" fill="#fff07a"/><path d="M44 96 h120" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/>'
    pen = '<g transform="rotate(40 190 90)"><rect x="180" y="40" width="20" height="60" rx="4" fill="#ffe14d"/><path d="M180 100 h20 l-4 14 h-12Z" fill="#e8c400"/><rect x="180" y="34" width="20" height="10" rx="3" fill="%s"/></g>' % INK
    return frame("highlight", "#f2f2f5", paper + hl + pen)

@scene("intermediate")
def _():
    steps = '<rect x="20" y="150" width="60" height="50" fill="#cbd5e1"/><rect x="90" y="110" width="60" height="90" fill="%s"/><rect x="160" y="70" width="60" height="130" fill="#cbd5e1"/>' % ORANGE
    labels = text(50, 180, "BEGIN", 10, INK, 900) + text(120, 160, "MIDDLE", 11, "#fff", 900) + text(190, 140, "ADV", 10, INK, 900)
    p = P(120, 110, 0.45, BLUE, "worried")
    return frame("intermediate", "#f2f6ff", steps + labels + p + arrow(120, 30, 120, 56, ORANGE, 4), "#dbe4f5", 200)

@scene("invaluable")
def _():
    mp = '<path d="M30 50 L90 36 L150 50 L210 36 V180 L150 194 L90 180 L30 194Z" fill="#f2deb0" stroke="#c9a77a" stroke-width="3"/><path d="M90 36 V180 M150 50 V194" stroke="#c9a77a" stroke-width="2"/>'
    route = '<path d="M50 160 C80 120 110 160 140 110 S180 80 190 70" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="6 5"/>' % RED
    x_ = cross(190, 70, 0.5)
    ph = phone_(50, 70, 0.8, INK, "#555")
    return frame("invaluable", "#e6f2ff", mp + route + x_ + ph + text(50, 110, "0%", 10, RED, 900) + star(200, 160, 12) + star(30, 30, 8))

@scene("compassion")
def _():
    bed = '<rect x="100" y="150" width="130" height="40" rx="8" fill="#e8f4ff"/>'
    pt = P(170, 170, 0.6, "#cfe7ff", "sad")
    nurse, h, _h = person(70, 214, 0.9, PINK, "smile", arms=[("R", -10, 50)])
    cap = '<rect x="56" y="104" width="28" height="10" rx="3" fill="#fff"/><path d="M66 109 h8 M70 105 v8" stroke="%s" stroke-width="2"/>' % RED
    return frame("compassion", "#fff0f6", bed + pt + nurse + cap + heart(130, 70, 1.0, PINK), "#f5d6e3", 214)

@scene("convention")
def _():
    hall = '<rect x="20" y="40" width="200" height="30" rx="4" fill="%s"/>' % BLUE + text(120, 61, "PHYSICS 2026", 14, "#fff", 900)
    crowd = "".join(P(30 + i * 30, 214 - (i % 2) * 10, 0.4, (GRAY, BLUE, ORANGE, GREEN)[i % 4], "smile") + '<rect x="%s" y="%s" width="8" height="10" rx="1" fill="#fff"/>' % (26 + i * 30, 180 - (i % 2) * 10) for i in range(7))
    pens = "".join('<rect x="%s" y="100" width="6" height="40" rx="2" fill="%s" transform="rotate(%s %s 120)"/>' % (150 + i * 10, (RED, BLUE, GREEN, ORANGE)[i % 4], -20 + i * 8, 153 + i * 10) for i in range(6))
    return frame("convention", "#f2f6ff", hall + crowd + pens + text(180, 92, "free pens", 10, INK, 900), "#dbe4f5", 214)

@scene("debris")
def _():
    pile = '<path d="M20 200 L50 150 L80 170 L110 130 L150 160 L180 140 L220 200Z" fill="#a8967c"/>'
    bits = '<rect x="60" y="150" width="40" height="10" fill="%s" transform="rotate(20 80 155)"/><rect x="130" y="140" width="50" height="8" fill="%s" transform="rotate(-15 155 144)"/><path d="M100 120 l14 -6 l6 10Z M170 120 l12 4 l-4 10Z" fill="%s"/>' % (BROWN, BROWN, GRAY)
    tree_ = '<g transform="rotate(80 200 190)">%s</g>' % tree(200, 190, 0.7)
    return frame("debris", "#dfe6ef", cloud(60, 40, 1.0, "#94a3b8") + pile + bits + tree_ + P(40, 214, 0.45, ORANGE, "worried"), "#b8bfcc", 200)

@scene("discipline")
def _():
    coach, h, (hx, hy, hr) = person(50, 214, 0.85, RED, "angry", arms=[("R", -20, 30)])
    whistle = '<rect x="%s" y="%s" width="14" height="8" rx="3" fill="%s"/>' % (f(hx + 12), f(hy + 6), GRAY)
    line = "".join(P(110 + i * 34, 214, 0.55, BLUE, "neutral", legs=True) for i in range(4))
    return frame("discipline", "#f2f6ff", coach + whistle + line + clock(200, 50, 18, (0, -0.7), (0, -0.5)) + text(110, 40, "8:00!", 16, RED, 900) + '<path d="M%s %s l10 -6 M%s %s l12 0" stroke="%s" stroke-width="2"/>' % (f(hx + 30), f(hy), f(hx + 30), f(hy + 10), RED), "#dbe4f5", 214)

@scene("latitude")
def _():
    globe = '<circle cx="110" cy="120" r="80" fill="%s"/>' % "#7fb8e8"
    lines = "".join('<ellipse cx="110" cy="%s" rx="%s" ry="6" fill="none" stroke="#fff" stroke-width="2"/>' % (120 + d, f(math.sqrt(max(0, 80 * 80 - d * d)))) for d in (-60, -30, 0, 30, 60))
    hl = '<ellipse cx="110" cy="90" rx="%s" ry="6" fill="none" stroke="%s" stroke-width="5"/>' % (f(math.sqrt(80 * 80 - 900)), RED)
    dots = '<circle cx="60" cy="92" r="6" fill="%s"/><circle cx="160" cy="92" r="6" fill="%s"/>' % (YELLOW, YELLOW)
    return frame("latitude", "#eef4ff", globe + lines + hl + dots + text(206, 94, "40°N", 14, RED, 900))

@scene("offspring")
def _():
    mom = duck(60, 170, 1.8)
    kids = duck(120, 176, 0.9) + duck(160, 178, 0.9) + duck(200, 180, 0.9)
    return frame("offspring", "#eef8e6", mom + kids + heart(80, 80, 0.8, PINK) + '<path d="M0 190 H240" stroke="#fff" stroke-width="4" stroke-dasharray="14 10"/>', "#9aa3b5", 182)

@scene("outlet")
def _():
    o = outlet_(80, 110, 1.4)
    plug = '<rect x="150" y="90" width="50" height="40" rx="8" fill="%s"/><path d="M150 102 h-20 M150 118 h-20" stroke="%s" stroke-width="5"/><path d="M200 110 q30 0 30 60" stroke="%s" stroke-width="6" fill="none"/>' % (INK, GRAY, INK)
    return frame("outlet", "#f2f2f5", o + plug + arrow(140, 150, 110, 150, ORANGE, 4) + '<path d="M60 40 l-6 12 h10 l-6 12" stroke="%s" stroke-width="3" fill="none"/>' % YELLOW)

@scene("returnee")
def _():
    pl = plane(70, 50, 1.0, 10)
    p, h, _h = person(120, 214, 0.85, ORANGE, "happy", arms=[("R", 60, 34)])
    case = '<rect x="%s" y="%s" width="36" height="46" rx="6" fill="%s"/><path d="M%s %s v-8 h12 v8" stroke="%s" stroke-width="3" fill="none"/>' % (f(h["R"][0]), f(h["R"][1] - 4), RED, f(h["R"][0] + 12), f(h["R"][1] - 4), INK)
    s = sign(150, 40, 80, 26, "Welcome!", GREEN, "#fff", 11, False)
    return frame("returnee", "#e6f2ff", pl + s + p + case + arrow(110, 60, 140, 100, GRAY, 3), "#cbd5e1", 214)

@scene("script")
def _():
    sc = '<rect x="60" y="30" width="120" height="160" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 54, "SCRIPT", 14, INK, 900)
    lines = "".join(text(74, 80 + i * 22, ("A:", "B:", "A:", "B:", "A:")[i], 11, RED if i % 2 == 0 else BLUE, 900, "start") + '<path d="M96 %s h70" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>' % (76 + i * 22) for i in range(5))
    curtain = '<path d="M0 0 H50 Q40 120 50 240 H0Z" fill="%s"/><path d="M240 0 H190 Q200 120 190 240 H240Z" fill="%s"/>' % (RED, RED)
    return frame("script", "#3a2f45", sc + lines + curtain)

@scene("tense")
def _():
    t, h, _h = person(60, 214, 0.85, GREEN, "neutral", arms=[("R", -10, 36)])
    test = '<rect x="%s" y="%s" width="30" height="38" rx="3" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' % (f(h["R"][0]), f(h["R"][1] - 19))
    stu = P(170, 214, 0.65, BLUE, "scared") + P(214, 214, 0.55, PINK, "scared")
    tension = '<path d="M110 60 l10 -10 l10 10 l10 -10 l10 10 l10 -10" stroke="%s" stroke-width="3" fill="none"/>' % RED
    return frame("tense", "#f4f0ea", tension + t + test + stu + sweat(180, 110) + text(120, 30, "…", 22, GRAY, 900), "#e3ddd0", 214)

@scene("acceptance")
def _():
    letter = '<rect x="40" y="40" width="160" height="130" rx="6" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 76, "Congratulations!", 12, INK, 900) + '<path d="M60 100 h120 M60 116 h90" stroke="#cbd5e1" stroke-width="4" stroke-linecap="round"/>'
    stamp = '<g transform="rotate(-12 120 145)"><rect x="66" y="128" width="108" height="34" rx="6" fill="none" stroke="%s" stroke-width="4"/>' % GREEN + text(120, 152, "ACCEPTED", 16, GREEN, 900) + "</g>"
    return frame("acceptance", "#eef8f1", letter + stamp + star(30, 40, 10) + star(210, 200, 10) + envelope(200, 50, 0.8))

@scene("acclaim")
def _():
    stars_ = "".join(star(40 + i * 40, 60, 16) for i in range(5))
    screen = '<rect x="40" y="100" width="160" height="90" rx="6" fill="%s"/><path d="M110 130 l24 15 l-24 15Z" fill="#fff"/>' % INK
    news = text(120, 220, "“A masterpiece!”", 14, ORANGE, 900)
    return frame("acclaim", "#fff8ee", stars_ + screen + news)

@scene("buildup")
def _():
    case = '<rect x="40" y="40" width="160" height="150" rx="8" fill="#cbd5e1"/><rect x="50" y="50" width="140" height="130" rx="4" fill="#64748b"/>'
    fan = '<circle cx="120" cy="110" r="40" fill="#94a3b8"/>' + "".join('<path d="M120 110 L%s %s" stroke="#64748b" stroke-width="10"/>' % (f(120 + 36 * math.cos(math.radians(a))), f(110 + 36 * math.sin(math.radians(a)))) for a in range(0, 360, 60))
    dust = "".join('<circle cx="%s" cy="%s" r="%s" fill="#c9b8a0" opacity=".9"/>' % (60 + (i * 37) % 120, 60 + (i * i * 13) % 110, 4 + i % 4) for i in range(22))
    return frame("buildup", "#f2f2f5", case + fan + dust + text(200, 220, "rattle", 12, GRAY, 900, "end"))

@scene("comprehensive")
def _():
    mp = '<rect x="30" y="30" width="180" height="170" rx="6" fill="#e8f4e6" stroke="#c7cbe0" stroke-width="2"/><path d="M30 110 H210 M120 30 V200" stroke="#fff" stroke-width="8"/>'
    pins = "".join('<path d="M%s %s c-8 -12 -4 -20 4 -20 c8 0 12 8 4 20 l-4 8Z" fill="%s"/>' % (x, y, RED) for x, y in ((60, 70), (100, 60), (160, 76), (190, 60), (70, 150), (150, 150), (190, 180), (100, 186), (170, 120)))
    return frame("comprehensive", "#f6f8f2", mp + pins + check(200, 30, 0.6) + text(120, 224, "ALL shops", 12, INK, 900))

@scene("disband")
def _():
    ppl = P(40, 214, 0.6, BLUE, "smile") + P(200, 214, 0.6, ORANGE, "smile")
    arr = arrow(100, 150, 60, 150, GRAY, 4) + arrow(140, 150, 180, 150, GRAY, 4)
    s = '<g transform="rotate(-8 120 80)">' + sign(70, 60, 100, 34, "CHESS CLUB", "#e2e8f0", INK, 11, False) + "</g>" + '<path d="M70 50 L170 110" stroke="%s" stroke-width="5"/>' % RED
    return frame("disband", "#f6f2ff", s + ppl + arr + text(120, 30, "bye!", 14, PURPLE, 900), "#e4def5", 214)

@scene("excel")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.9, ORANGE, "proud", arms=[("L", -130, 34), ("R", -50, 34)])
    graph = '<path d="M20 200 L60 170 L100 160 L140 110 L190 50" stroke="%s" stroke-width="6" fill="none"/>' % GREEN
    medal = '<circle cx="%s" cy="%s" r="10" fill="%s"/>' % (f(hx), f(hy + 40), YELLOW)
    return frame("excel", "#eef8f1", graph + arrow(176, 66, 200, 36, GREEN, 6) + p + medal + star(40, 50, 12) + text(60, 90, "A+", 18, RED, 900), "#d4ecdd", 214)

@scene("longevity")
def _():
    g, h, (hx, hy, hr) = person(80, 214, 0.9, PURPLE, "happy", hair="#d0d0d0", hairstyle="long", arms=[("R", -30, 30)])
    tea = '<path d="M%s %s h22 v14 q0 8 -11 8 q-11 0 -11 -8Z" fill="#7fb36b"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 16))
    cake = '<rect x="150" y="150" width="70" height="40" rx="4" fill="#fff3c4"/><rect x="150" y="146" width="70" height="8" fill="#ffb3c7"/>' + text(185, 178, "100", 16, RED, 900) + '<path d="M170 146 v-14 M185 146 v-14 M200 146 v-14" stroke="%s" stroke-width="4"/>' % BLUE + flame(170, 132, 0.15) + flame(185, 132, 0.15) + flame(200, 132, 0.15)
    return frame("longevity", "#fff8ee", g + tea + cake + heart(190, 60, 0.8, PINK), "#f1e2c9", 200)

@scene("mortgage")
def _():
    h_ = house(80, 190, 1.4)
    doc = '<rect x="140" y="30" width="80" height="170" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(180, 52, "LOAN", 12, INK, 900) + "".join('<path d="M150 %s h60" stroke="#cbd5e1" stroke-width="3"/>' % y for y in range(66, 170, 10)) + text(180, 190, "30 yrs", 12, RED, 900)
    return frame("mortgage", "#f2f6ff", h_ + cat(70, 190, 0.5) + doc + coin(40, 60, 0.8), "#dbe4f5", 190)

@scene("outset")
def _():
    line = '<path d="M60 40 V200" stroke="#fff" stroke-width="8"/>' + text(60, 30, "START", 14, INK, 900)
    track = '<rect x="0" y="100" width="240" height="100" fill="#d9734a"/>' + "".join('<path d="M0 %s H240" stroke="#fff" stroke-width="2"/>' % y for y in (133, 166))
    p = P(90, 196, 0.6, BLUE, "proud", legs=True)
    flag = '<path d="M30 40 V90" stroke="%s" stroke-width="3"/><path d="M30 40 h20 l-6 8 l6 8 h-20Z" fill="%s"/>' % (INK, GREEN)
    return frame("outset", "#eef4ff", track + line + p + flag + arrow(130, 150, 200, 150, ORANGE, 5))

@scene("poll")
def _():
    board = '<rect x="20" y="30" width="200" height="150" rx="8" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(120, 56, "NAP or QUIZ?", 14, INK, 900)
    bars = '<rect x="40" y="80" width="140" height="30" rx="4" fill="%s"/><rect x="40" y="130" width="16" height="30" rx="4" fill="%s"/>' % (GREEN, RED) + text(190, 101, "90%", 13, GREEN, 900, "start") + text(64, 151, "10%", 13, RED, 900, "start")
    box_ = '<rect x="90" y="190" width="60" height="30" rx="4" fill="%s"/><path d="M106 194 h28" stroke="#fff" stroke-width="4"/>' % BLUE
    return frame("poll", "#f2f6ff", board + bars + box_ + zzz(200, 210))

@scene("spell")
def _():
    blocks = "".join('<rect x="%s" y="%s" width="36" height="36" rx="5" fill="%s"/>' % (20 + i * 40, 100 + (i % 2) * 6, c) + text(38 + i * 40, 126 + (i % 2) * 6, ch, 20, "#fff", 900) for i, (ch, c) in enumerate(zip("SPELL", (RED, BLUE, GREEN, ORANGE, PURPLE))))
    wand = '<path d="M160 200 L210 150" stroke="%s" stroke-width="6" stroke-linecap="round"/>' % INK + star(212, 146, 10) + star(190, 60, 8) + star(60, 50, 6)
    return frame("spell", "#f6f2ff", blocks + wand + text(120, 70, "S-P-E-L-L", 14, PURPLE, 900), "#e4def5", 200)

@scene("expenditure")
def _():
    rec = '<path d="M60 20 H160 V200 l-10 -8 l-10 8 l-10 -8 l-10 8 l-10 -8 l-10 8 l-10 -8 l-10 8 l-10 -8Z" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(110, 44, "RECEIPT", 12, INK, 900)
    rows = "".join('<path d="M72 %s h50" stroke="#cbd5e1" stroke-width="4"/>' % y for y in (66, 86, 106, 126)) + text(110, 164, "−¥50,000", 14, RED, 900)
    out = bill(200, 80, 0.8, 20) + bill(214, 140, 0.7, -10) + arrow(166, 110, 196, 110, RED, 4)
    return frame("expenditure", "#f2f2f5", rec + rows + out)

@scene("humiliate")
def _():
    bed = '<ellipse cx="80" cy="186" rx="60" ry="18" fill="%s"/>' % BLUE + cat(80, 186, 0.9, eyes="closed")
    d = dog(180, 200, 0.9, BROWN, True)
    bowl_ = '<path d="M30 206 h30 l-4 8 h-22Z" fill="%s"/>' % RED
    return frame("humiliate", "#f5efe6", bed + d + bowl_ + sweat(196, 120) + text(180, 90, "…", 22, GRAY, 900) + text(70, 120, "mine", 12, ORANGE, 900), "#e7dcc6", 200)

@scene("impersonal")
def _():
    letter = '<rect x="40" y="30" width="160" height="170" rx="4" fill="#fff" stroke="#c7cbe0" stroke-width="2"/>' + text(54, 60, "Dear Customer,", 13, INK, 900, "start") + "".join('<path d="M54 %s h130" stroke="#cbd5e1" stroke-width="4"/>' % y for y in (84, 100, 116, 132)) + text(186, 170, "– Company", 10, GRAY, 800, "end")
    robot = '<rect x="170" y="150" width="50" height="44" rx="6" fill="%s"/><rect x="180" y="162" width="10" height="8" fill="#fff"/><rect x="200" y="162" width="10" height="8" fill="#fff"/><path d="M182 182 h26" stroke="#fff" stroke-width="3"/><path d="M195 150 v-10" stroke="%s" stroke-width="3"/>' % (GRAY, GRAY)
    return frame("impersonal", "#f2f2f5", letter + robot)

@scene("leftover")
def _():
    box_ = '<rect x="40" y="110" width="160" height="80" rx="10" fill="#e8f4ff" stroke="#b8c8de" stroke-width="3"/><rect x="34" y="100" width="172" height="16" rx="6" fill="%s"/>' % BLUE
    food = '<ellipse cx="90" cy="160" rx="30" ry="14" fill="#fff"/><ellipse cx="150" cy="156" rx="24" ry="12" fill="#c98a2e"/><circle cx="170" cy="170" r="8" fill="%s"/>' % GREEN
    tag = '<rect x="80" y="70" width="80" height="24" rx="4" fill="%s"/>' % YELLOW + text(120, 87, "LEFTOVERS", 10, INK, 900)
    return frame("leftover", "#f6f8f2", box_ + food + tag + fridge_(214, 214, 0.6), "#e4ead8", 200)

@scene("outlive")
def _():
    rc = '<rect x="30" y="130" width="70" height="60" rx="18" fill="#fff" stroke="#c7cbe0" stroke-width="3"/><rect x="30" y="120" width="70" height="20" rx="10" fill="#e2e8f0"/><circle cx="65" cy="170" r="6" fill="%s"/>' % ORANGE + text(65, 110, "1990", 11, BROWN, 900)
    fr = fridge_(140, 190, 1.0) + fridge_(180, 190, 1.0) + fridge_(220, 190, 1.0)
    xs = cross(140, 150, 0.4) + cross(180, 150, 0.4) + cross(220, 150, 0.4)
    return frame("outlive", "#f5efe6", rc + fr + xs + check(65, 70, 0.7), "#e7dcc6", 190)

@scene("rigorous")
def _():
    ck = cookie(120, 130, 30)
    m = magnifier(160, 100, 1.8)
    p, h, _h = person(50, 214, 0.75, ORANGE, "think", arms=[("R", -20, 30)])
    clip = '<rect x="%s" y="%s" width="24" height="30" rx="3" fill="%s"/><rect x="%s" y="%s" width="18" height="22" fill="#fff"/>' % (f(h["R"][0] - 4), f(h["R"][1] - 16), BROWN, f(h["R"][0] - 1), f(h["R"][1] - 12))
    checks = "".join(check(200, 150 + i * 20, 0.35) for i in range(3))
    return frame("rigorous", "#fff8ee", plate(120, 162, 1.0) + ck + m + p + clip + checks + text(120, 40, "test #27", 13, GRAY, 900), "#f1e2c9", 214)

@scene("soar")
def _():
    b = '<g transform="translate(140 70)"><path d="M-50 0 Q-25 -26 0 0 Q25 -26 50 0 Q25 -10 0 6 Q-25 -10 -50 0Z" fill="#5a4636"/><circle cx="0" cy="2" r="6" fill="#fff"/><path d="M4 2 l6 2 l-6 2Z" fill="%s"/></g>' % YELLOW
    up = '<path d="M30 220 C60 170 90 140 120 100" stroke="%s" stroke-width="3" fill="none" stroke-dasharray="6 6"/>' % "#fff"
    return frame("soar", "#8fd0ff", cloud(60, 160, 1.2) + cloud(200, 190, 1.0) + up + b + sun(40, 40, 14) + arrow(196, 60, 220, 30, "#fff", 4))

@scene("speculation")
def _():
    drawer = '<rect x="80" y="130" width="80" height="70" fill="%s"/><rect x="88" y="140" width="64" height="24" rx="3" fill="#7a4f2f"/>' % BROWN + '<rect x="112" y="146" width="16" height="12" rx="2" fill="%s"/><path d="M116 146 v-4 a4 4 0 0 1 8 0 v4" stroke="%s" stroke-width="2" fill="none"/>' % (YELLOW, YELLOW)
    a = P(36, 214, 0.6, BLUE, "think") + thought(40, 50, 54, 40, cookie(40, 50, 10))
    b = P(204, 214, 0.6, PINK, "think") + thought(200, 50, 54, 40, coin(200, 50, 0.7))
    c = thought(120, 60, 46, 36) + text(120, 68, "?", 20, PURPLE, 900)
    return frame("speculation", "#f6f2ff", drawer + a + b + c, "#e4def5", 200)

@scene("strenuous")
def _():
    p, h, (hx, hy, hr) = person(120, 214, 0.95, RED, "worried", arms=[("L", -105, 72), ("R", -75, 72)])
    bar = '<path d="M30 %s H210" stroke="%s" stroke-width="6"/><rect x="20" y="%s" width="20" height="50" rx="4" fill="%s"/><rect x="200" y="%s" width="20" height="50" rx="4" fill="%s"/>' % (f(h["L"][1]), GRAY, f(h["L"][1] - 25), INK, f(h["R"][1] - 25), INK)
    return frame("strenuous", "#f2f6ff", p + bar + sweat(hx - 30, hy - 10) + sweat(hx + 26, hy - 18) + text(120, 30, "100 kg", 16, RED, 900), "#dbe4f5", 214)

@scene("temper")
def _():
    p, h, (hx, hy, hr) = person(110, 214, 1.0, "#fff", "angry", arms=[("L", -140, 30), ("R", -40, 30)])
    hat = chef_hat(hx, hy - hr - 6, 1.0)
    steam = '<path d="M%s %s q-8 -10 0 -20 M%s %s q8 -10 0 -20" stroke="%s" stroke-width="4" fill="none"/>' % (f(hx - 34), f(hy - 10), f(hx + 34), f(hy - 10), RED)
    face_red = '<circle cx="%s" cy="%s" r="%s" fill="%s" opacity=".25"/>' % (f(hx), f(hy), f(hr), RED)
    return frame("temper", "#fff0ea", p + face_red + hat + steam + text(200, 60, "!!", 22, RED, 900) + pot(200, 200, 0.8), "#f3d6cc", 214)


# ---------- 書き出し ----------
def clean(svg):
    return re.sub(r">\s+<", "><", svg).strip()

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    only = sys.argv[1:]
    for w, fn in S.items():
        if only and w not in only: continue
        open(os.path.join(OUT, w + ".svg"), "w", encoding="utf8").write(clean(fn()))
    # raw-img/ の SVG（手でかいた絵）もそのままコピー
    RAW = os.path.join(HERE, "raw-img")
    for fn in sorted(os.listdir(RAW)) if os.path.isdir(RAW) else []:
        if fn.endswith(".svg") and (not only or fn[:-4] in only):
            open(os.path.join(OUT, fn), "w", encoding="utf8").write(open(os.path.join(RAW, fn), encoding="utf8").read())
            S[fn[:-4]] = None
    print("画像:", len(S), "語")

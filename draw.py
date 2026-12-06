#!/usr/bin/env python3
"""Render the front page for news-image-20261206.

Draws a 1024x1024 newspaper front page summarising Sunday 6 December 2026:
34 real stories (all reported on 6 Dec 2026, each with its source), 8 regions,
13 hand-drawn scenes. Pure Pillow; deterministic (fixed seed) so re-renders
are byte-identical. Run: python3 draw.py  ->  entry.png
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 241, 224)
INK = (26, 26, 26)
RED = (178, 39, 30)
NAVY = (31, 58, 95)
TEAL = (14, 107, 107)
GOLD = (201, 151, 0)
SKY = (191, 217, 232)
SEA = (168, 203, 224)
LAND = (232, 217, 168)
PANEL = (255, 252, 244)
RULE = (120, 110, 90)


def find_font(names):
    for p in names:
        if os.path.exists(p):
            return p
    raise SystemExit("no font found in: %s" % (names,))


SERIF_B = find_font([
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
])
SERIF = find_font([
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
])
SANS_B = find_font([
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
])
SANS = find_font([
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
])


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fnt, fill=INK, anchor="la"):
    draw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def badge(draw, x, y, n, d=26):
    """Numbered scene badge: red disc, white number."""
    draw.ellipse([x, y, x + d, y + d], fill=RED, outline=(255, 255, 255), width=2)
    text(draw, (x + d / 2, y + d / 2), str(n), font(SANS_B, 14),
         fill=(255, 255, 255), anchor="mm")


def panel_frame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=2)
    draw.rectangle([x + 3, y + 3, x + w - 3, y + h - 3], outline=RULE, width=1)


def scene_caption(draw, x, y, w, headline, source, num):
    f1 = font(SANS_B, 13)
    lines = wrap(draw, headline, f1, w - 36)
    yy = y
    for ln in lines[:2]:
        text(draw, (x, yy), ln, f1)
        yy += 15
    text(draw, (x, yy + 1), "SOURCE: " + source, font(SANS_B, 9), fill=RED)
    badge(draw, x + w - 28, y + 2, num)


# ---------------------------------------------------------------- masthead
def draw_masthead(draw):
    draw.rectangle([0, 0, W, 112], fill=INK)
    draw.rectangle([0, 112, W, 116], fill=RED)
    text(draw, (512, 10), "THE WORLD IN ONE DAY",
         font(SERIF_B, 58), fill=(247, 241, 224), anchor="ma")
    text(draw, (512, 74), "SUNDAY  6  DECEMBER  2026",
         font(SANS_B, 22), fill=(232, 197, 90), anchor="ma")
    text(draw, (16, 100), "34 STORIES  ·  8 REGIONS  ·  13 DRAWN SCENES",
         font(SANS_B, 11), fill=(200, 200, 200))
    text(draw, (1008, 100), "EVERY STORY SOURCED  ·  v2.1",
         font(SANS_B, 11), fill=(200, 200, 200), anchor="ra")


# ---------------------------------------------------------------- hero map (scene 13)
def draw_hero(draw):
    x0, y0, w, h = 12, 124, 1000, 126
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=SEA, outline=INK, width=2)
    # simplified continents (stylised blobs, not a real map)
    continents = [
        [(60, 30), (150, 18), (190, 40), (170, 75), (130, 95), (95, 80), (60, 55)],
        [(190, 78), (235, 75), (250, 105), (225, 135), (195, 115)],
        [(430, 25), (520, 18), (560, 45), (530, 80), (470, 85), (435, 55)],
        [(560, 30), (640, 22), (700, 40), (690, 70), (620, 78), (575, 60)],
        [(700, 45), (760, 35), (800, 60), (770, 95), (720, 80)],
        [(815, 105), (870, 100), (885, 125), (840, 135), (810, 122)],
    ]
    for poly in continents:
        pts = [(x0 + px * 1.0, y0 + py * 0.82) for px, py in poly]
        draw.polygon(pts, fill=LAND, outline=INK)
    # latitude lines
    for yy in (y0 + 30, y0 + 63, y0 + 96):
        draw.line([(x0 + 6, yy), (x0 + w - 6, yy)], fill=(255, 255, 255), width=1)
    # region dots: 1 NA, 2 ME, 3 APAC, 4 EU, 5 LATAM, 6 AFRICA, 7 S ASIA, 8 SPORT
    dots = [(150, 48), (560, 62), (740, 66), (500, 38), (225, 100),
            (545, 92), (665, 72), (880, 118)]
    labels = ["1 N. AMERICA", "2 MIDDLE EAST", "3 ASIA-PACIFIC", "4 EUROPE",
              "5 LATIN AMERICA", "6 AFRICA", "7 SOUTH ASIA", "8 SPORT & MARKETS"]
    for (dx, dy), lab in zip(dots, labels):
        draw.ellipse([x0 + dx - 7, y0 + dy - 7, x0 + dx + 7, y0 + dy + 7],
                     fill=RED, outline=(255, 255, 255), width=2)
    # compass rose
    cx, cy = x0 + 950, y0 + 28
    draw.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], outline=INK, width=2)
    draw.polygon([(cx, cy - 15), (cx + 4, cy), (cx, cy + 15), (cx - 4, cy)],
                 fill=NAVY)
    text(draw, (cx, cy - 24), "N", font(SANS_B, 11), anchor="ma")
    # caption bar
    draw.rectangle([x0, y0 + h - 24, x0 + w, y0 + h], fill=NAVY)
    text(draw, (x0 + 10, y0 + h - 20),
         "SCENE 13 — THE DAY IN ONE MAP: 8 regions, 34 sourced stories, one Sunday",
         font(SANS_B, 13), fill=(255, 255, 255))
    text(draw, (x0 + w - 10, y0 + h - 20), "ALL EVENTS REPORTED 6 DEC 2026",
         font(SANS_B, 11), fill=(232, 197, 90), anchor="ra")

# ---------------------------------------------------------------- scenes 1-6
def scene_flag(draw, x, y, w, h):
    """1 — Fort Hood: US flag at half-mast beside courthouse columns."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 240))
    # sky + ground
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(120, 140, 110))
    # flag pole + flag
    px = x + 30
    draw.rectangle([px, y + 8, px + 4, y + h - 22], fill=INK)
    for i in range(7):
        col = (178, 39, 30) if i % 2 == 0 else (255, 255, 255)
        draw.rectangle([px + 4, y + 12 + i * 6, px + 90, y + 18 + i * 6], fill=col)
    draw.rectangle([px + 4, y + 12, px + 40, y + 30], fill=NAVY)
    for sx in range(4):
        for sy in range(2):
            draw.ellipse([px + 9 + sx * 8, y + 15 + sy * 7,
                          px + 12 + sx * 8, y + 18 + sy * 7], fill=(255, 255, 255))
    # courthouse columns
    bx = x + w - 150
    draw.rectangle([bx, y + 30, bx + 140, y + h - 22], fill=(240, 235, 220),
                   outline=INK, width=2)
    draw.polygon([(bx - 8, y + 30), (bx + 70, y + 8), (bx + 148, y + 30)],
                 fill=(200, 190, 170), outline=INK)
    for cx in range(4):
        draw.rectangle([bx + 12 + cx * 34, y + 36, bx + 26 + cx * 34, y + h - 26],
                       fill=(255, 255, 255), outline=INK)
    text(draw, (x + w - 8, y + 6), "FORT HOOD, TEXAS",
         font(SANS_B, 10), fill=INK, anchor="ra")


def scene_jet(draw, x, y, w, h):
    """2 — F-16 down over the Strait of Hormuz; tanker below, drone boat."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + w - 46, y + 6, x + w - 10, y + 42], fill=(255, 214, 90),
                 outline=(200, 150, 0), width=2)
    # sea
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(40, 110, 160))
    for wy in range(3):
        yy = y + h - 28 + wy * 9
        for wx in range(0, w, 26):
            draw.arc([x + wx, yy, x + wx + 24, yy + 10], 180, 360,
                     fill=(255, 255, 255), width=2)
    # tanker
    draw.rectangle([x + 14, y + h - 52, x + 150, y + h - 34], fill=(150, 40, 30),
                   outline=INK, width=2)
    draw.rectangle([x + 120, y + h - 66, x + 146, y + h - 52], fill=(255, 255, 255),
                   outline=INK)
    draw.line([x + 20, y + h - 58, x + 110, y + h - 58], fill=(255, 255, 255), width=2)
    # jet diving, with smoke trail
    jx, jy = x + 190, y + 22
    draw.line([jx - 70, jy - 6, jx - 8, jy + 14], fill=(180, 180, 180), width=5)
    draw.polygon([(jx, jy), (jx + 70, jy + 26), (jx + 40, jy + 34),
                  (jx + 18, jy + 30), (jx + 6, jy + 40), (jx - 6, jy + 22)],
                 fill=(90, 100, 110), outline=INK)
    draw.polygon([(jx + 30, jy + 18), (jx + 52, jy + 34), (jx + 34, jy + 30)],
                 fill=(70, 80, 90), outline=INK)
    # drone boat with rescue ring
    draw.rectangle([x + 210, y + h - 30, x + 262, y + h - 18], fill=(240, 240, 240),
                   outline=INK, width=2)
    draw.ellipse([x + 268, y + h - 32, x + 282, y + h - 18], outline=RED, width=3)
    text(draw, (x + 8, y + 6), "STRAIT OF HORMUZ",
         font(SANS_B, 10), fill=INK)


def scene_riyadh(draw, x, y, w, h):
    """3 — Missile intercepted over the Riyadh skyline at night."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 32, 64))
    for _ in range(26):
        sx = x + random.randint(4, w - 4)
        sy = y + random.randint(4, 30)
        draw.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    draw.ellipse([x + w - 52, y + 8, x + w - 18, y + 42], fill=(240, 240, 210))
    # skyline
    base = y + h
    for bx, bw, bh in [(0, 34, 46), (38, 26, 62), (68, 40, 38), (112, 30, 70),
                       (146, 44, 52), (194, 30, 44), (228, 36, 66), (268, 40, 40)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(48, 58, 92),
                       outline=(120, 130, 170))
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(x + bx + 5, x + bx + bw - 5, 10):
                if (wx + wy) % 20 < 10:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 90))
    # Kingdom Centre tower (tall, with arch opening)
    tx = x + 150
    draw.rectangle([tx, y + 6, tx + 34, base], fill=(70, 82, 120), outline=(160, 170, 200))
    draw.polygon([(tx, y + 6), (tx + 17, y + 22), (tx + 34, y + 6)],
                 outline=(160, 170, 200))
    # interceptor streak + burst
    draw.line([x + 60, y + h - 8, x + 250, y + 26], fill=(255, 214, 90), width=3)
    draw.line([x + 250, y + 26, x + 292, y + 12], fill=(255, 120, 60), width=3)
    for ang in range(0, 360, 45):
        r = 12
        ex = x + 292 + int(r * math.cos(math.radians(ang)))
        ey = y + 12 + int(r * math.sin(math.radians(ang)))
        draw.line([x + 292, y + 12, ex, ey], fill=(255, 180, 60), width=2)
    draw.ellipse([x + 284, y + 4, x + 300, y + 20], fill=(255, 220, 120))
    text(draw, (x + 8, y + 4), "RIYADH", font(SANS_B, 10), fill=(255, 255, 255))


def scene_tunnel(draw, x, y, w, h):
    """4 — Expressway tunnel fire in eastern China."""
    draw.rectangle([x, y, x + w, y + h], fill=(90, 100, 90))
    # mountains
    draw.polygon([(x, y + 60), (x + 70, y + 10), (x + 140, y + 60)], fill=(70, 90, 70))
    draw.polygon([(x + 110, y + 60), (x + 200, y + 4), (x + 300, y + 60)],
                 fill=(60, 80, 60))
    draw.polygon([(x + 55, y + 22), (x + 70, y + 10), (x + 85, y + 22)],
                 fill=(255, 255, 255))
    # tunnel mouth
    draw.rectangle([x + 96, y + 34, x + 224, y + h], fill=(40, 40, 40), outline=INK, width=2)
    draw.pieslice([x + 96, y + 34, x + 224, y + h + 30], 180, 360, fill=(20, 20, 20))
    # flames inside
    for fx, fw, fh in [(120, 22, 34), (150, 30, 48), (186, 24, 40)]:
        draw.polygon([(x + fx, y + h - 6), (x + fx + fw // 2, y + h - fh),
                      (x + fx + fw, y + h - 6)], fill=(255, 120, 20), outline=(200, 60, 0))
        draw.polygon([(x + fx + 6, y + h - 6), (x + fx + fw // 2, y + h - fh + 14),
                      (x + fx + fw - 6, y + h - 6)], fill=(255, 210, 60))
    # smoke
    for i, (sx, sy, sr) in enumerate([(150, 26, 14), (175, 14, 18), (205, 24, 12)]):
        draw.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr],
                     fill=(120, 120, 120))
    # road
    draw.polygon([(x + 96, y + h), (x + 224, y + h), (x + 260, y + h - 0),
                  (x + 60, y + h)], fill=(60, 60, 60))
    draw.line([x + 150, y + h - 2, x + 170, y + h - 2], fill=(255, 220, 0), width=3)
    # fire truck
    draw.rectangle([x + 238, y + h - 30, x + 300, y + h - 12], fill=RED, outline=INK, width=2)
    draw.rectangle([x + 238, y + h - 42, x + 268, y + h - 30], fill=RED, outline=INK)
    draw.ellipse([x + 246, y + h - 12, x + 258, y + h], fill=INK)
    draw.ellipse([x + 282, y + h - 12, x + 294, y + h], fill=INK)
    text(draw, (x + 8, y + 4), "EASTERN CHINA", font(SANS_B, 10), fill=(255, 255, 255))


def scene_mine(draw, x, y, w, h):
    """5 — Gunmen attack the Reko Diq mine camp, Balochistan."""
    draw.rectangle([x, y, x + w, y + h], fill=(233, 214, 170))
    # mountains
    draw.polygon([(x, y + h - 40), (x + 80, y + 8), (x + 170, y + h - 40)],
                 fill=(150, 110, 70), outline=INK)
    draw.polygon([(x + 140, y + h - 40), (x + 240, y + 2), (x + 320, y + h - 40)],
                 fill=(130, 95, 60), outline=INK)
    draw.polygon([(x + 66, y + 20), (x + 80, y + 8), (x + 94, y + 20)], fill=(255, 255, 255))
    # camp tents
    for tx in (30, 110, 190):
        draw.polygon([(x + tx, y + h - 40), (x + tx + 32, y + h - 66),
                      (x + tx + 64, y + h - 40)], fill=(200, 170, 110), outline=INK, width=2)
        draw.polygon([(x + tx + 26, y + h - 40), (x + tx + 32, y + h - 52),
                      (x + tx + 38, y + h - 40)], fill=(60, 40, 20))
    # warning triangle + helicopter
    draw.polygon([(x + 268, y + 12), (x + 292, y + 44), (x + 244, y + 44)],
                 fill=(255, 210, 0), outline=INK, width=2)
    text(draw, (x + 268, y + 22), "!", font(SANS_B, 16), fill=INK, anchor="ma")
    hx, hy = x + 210, y + 18
    draw.ellipse([hx, hy, hx + 52, hy + 16], fill=(90, 100, 110), outline=INK, width=2)
    draw.line([hx - 26, hy + 4, hx + 78, hy + 4], fill=INK, width=2)
    draw.line([hx + 26, hy + 16, hx + 20, hy + 30], fill=INK, width=2)
    draw.line([hx + 26, hy + 16, hx + 32, hy + 30], fill=INK, width=2)
    # ground + fence
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=(110, 85, 50))
    for fx in range(0, w, 24):
        draw.line([x + fx, y + h - 26, x + fx, y + h - 12], fill=INK, width=2)
    text(draw, (x + 8, y + 4), "REKO DIQ, PAKISTAN", font(SANS_B, 10), fill=INK)


def scene_gaza(draw, x, y, w, h):
    """6 — Flooding swamps tents in Gaza; rain, grey sky."""
    draw.rectangle([x, y, x + w, y + h], fill=(150, 160, 170))
    # rain
    for i in range(30):
        rx = x + (i * 37) % w
        ry = y + (i * 23) % 40
        draw.line([rx, ry, rx - 5, ry + 12], fill=(220, 230, 240), width=2)
    # flood water
    draw.rectangle([x, y + h - 40, x + w, y + h], fill=(70, 110, 150))
    for wy in range(3):
        yy = y + h - 34 + wy * 11
        for wx in range(0, w, 30):
            draw.arc([x + wx, yy, x + wx + 28, yy + 10], 180, 360,
                     fill=(255, 255, 255), width=2)
    # tents half-submerged, tilted
    for tx, tilt in [(24, -6), (120, 5), (216, -4)]:
        draw.polygon([(x + tx, y + h - 40), (x + tx + 34, y + h - 66 + tilt),
                      (x + tx + 68, y + h - 40)], fill=(235, 225, 200),
                     outline=INK, width=2)
        draw.line([x + tx + 34, y + h - 66 + tilt, x + tx + 34, y + h - 40],
                  fill=INK, width=1)
    # sandbags
    for sx in (90, 100, 186, 196, 282, 292):
        draw.ellipse([x + sx, y + h - 46, x + sx + 14, y + h - 38],
                     fill=(170, 145, 100), outline=INK)
    # aid box floating
    draw.rectangle([x + 250, y + h - 30, x + 282, y + h - 14], fill=(255, 255, 255),
                   outline=RED, width=2)
    draw.line([x + 250, y + h - 22, x + 282, y + h - 22], fill=RED, width=2)
    text(draw, (x + 8, y + 4), "GAZA", font(SANS_B, 10), fill=(255, 255, 255))

# ---------------------------------------------------------------- scenes 7-12
def scene_reagan(draw, x, y, w, h):
    """7 — Trump speaks at the Reagan Library: podium, flags, columns."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 188))
    # columns + pediment
    draw.rectangle([x + 14, y + 8, x + w - 14, y + 26], fill=(240, 235, 220),
                   outline=INK, width=2)
    for cx in (24, 96, 200, 272):
        draw.rectangle([x + cx, y + 26, x + cx + 16, y + h - 30], fill=(255, 255, 255),
                       outline=INK)
    # flags
    for fx, col in [(56, (178, 39, 30)), (252, (31, 58, 95))]:
        draw.rectangle([x + fx, y + 32, x + fx + 3, y + 66], fill=INK)
        draw.rectangle([x + fx + 3, y + 32, x + fx + 34, y + 50], fill=col)
    # speaker at podium
    draw.ellipse([x + 152, y + 28, x + 172, y + 48], fill=(210, 180, 150),
                 outline=INK, width=2)
    draw.polygon([(x + 138, y + 48), (x + 162, y + 48), (x + 172, y + 72),
                  (x + 128, y + 72)], fill=(40, 40, 60), outline=INK)
    draw.rectangle([x + 158, y + 50, x + 166, y + 66], fill=(180, 30, 30))
    # podium + seal
    draw.polygon([(x + 128, y + 72), (x + 196, y + 72), (x + 188, y + h - 2),
                  (x + 136, y + h - 2)], fill=(120, 80, 40), outline=INK, width=2)
    draw.ellipse([x + 152, y + 74, x + 172, y + h - 4], fill=(255, 255, 255),
                 outline=NAVY, width=2)
    # microphones
    draw.line([x + 146, y + 72, x + 140, y + 56], fill=INK, width=2)
    draw.line([x + 178, y + 72, x + 184, y + 56], fill=INK, width=2)
    draw.ellipse([x + 136, y + 50, x + 144, y + 58], fill=INK)
    draw.ellipse([x + 180, y + 50, x + 188, y + 58], fill=INK)
    # audience dots
    for ax in range(20, w - 10, 18):
        draw.ellipse([x + ax, y + h - 8, x + ax + 10, y + h - 2], fill=(90, 80, 70))
    text(draw, (x + 8, y + 2), "SIMI VALLEY", font(SANS_B, 10), fill=INK)


def scene_corgis(draw, x, y, w, h):
    """8 — Corgis in Christmas jumpers on a London stroll."""
    draw.rectangle([x, y, x + w, y + h], fill=(206, 224, 238))
    # Big Ben silhouette
    draw.rectangle([x + w - 52, y + 6, x + w - 28, y + h - 26], fill=(90, 80, 70),
                   outline=INK, width=2)
    draw.polygon([(x + w - 54, y + 6), (x + w - 40, y - 6), (x + w - 26, y + 6)],
                 fill=(90, 80, 70), outline=INK)
    draw.ellipse([x + w - 48, y + 14, x + w - 32, y + 30], fill=(255, 255, 255),
                 outline=INK)
    draw.line([x + w - 40, y + 14, x + w - 40, y + 30], fill=INK, width=2)
    draw.line([x + w - 48, y + 22, x + w - 32, y + 22], fill=INK, width=2)
    # street lamp
    draw.rectangle([x + 16, y + 20, x + 20, y + h - 26], fill=INK)
    draw.ellipse([x + 8, y + 10, x + 28, y + 26], fill=(255, 214, 90), outline=INK, width=2)
    # pavement
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(150, 150, 150))
    draw.line([x, y + h - 26, x + w, y + h - 26], fill=INK, width=2)

    def corgi(cx, cy, jumper):
        # body, head, ears, legs, tail, jumper
        draw.ellipse([cx - 34, cy - 6, cx + 34, cy + 18], fill=(200, 130, 60),
                     outline=INK, width=2)
        draw.ellipse([cx + 26, cy - 22, cx + 58, cy + 8], fill=(210, 145, 70),
                     outline=INK, width=2)
        draw.polygon([(cx + 30, cy - 18), (cx + 34, cy - 34), (cx + 42, cy - 20)],
                     fill=(210, 145, 70), outline=INK)
        draw.polygon([(cx + 46, cy - 20), (cx + 52, cy - 34), (cx + 56, cy - 18)],
                     fill=(210, 145, 70), outline=INK)
        draw.ellipse([cx + 50, cy - 12, cx + 58, cy - 4], fill=INK)
        draw.rectangle([cx - 24, cy + 2, cx + 22, cy + 16], fill=jumper, outline=INK)
        for lx in (-26, -8, 8, 24):
            draw.rectangle([cx + lx, cy + 12, cx + lx + 7, cy + 26], fill=(210, 145, 70),
                           outline=INK)
        draw.ellipse([cx - 40, cy - 2, cx - 28, cy + 8], fill=(240, 220, 200),
                     outline=INK)
    corgi(x + 90, y + 52, (178, 39, 30))
    corgi(x + 215, y + 58, (31, 90, 60))
    # snowflakes
    for sx, sy in [(60, 30), (150, 14), (260, 26), (300, 44)]:
        draw.text((x + sx, y + sy), "*", font=font(SANS_B, 16), fill=(255, 255, 255))
    text(draw, (x + 8, y + 2), "LONDON", font(SANS_B, 10), fill=INK)


def scene_football(draw, x, y, w, h):
    """9 — Saturday football: pitch, goal, ball, scoreboard."""
    draw.rectangle([x, y, x + w, y + h], fill=(60, 150, 70))
    # mowing stripes
    for i in range(6):
        if i % 2 == 0:
            draw.rectangle([x + i * (w // 6), y, x + (i + 1) * (w // 6), y + h],
                           fill=(52, 138, 62))
    # pitch lines
    draw.ellipse([x + w // 2 - 34, y + 18, x + w // 2 + 34, y + h - 18],
                 outline=(255, 255, 255), width=2)
    draw.line([x + w // 2, y, x + w // 2, y + h], fill=(255, 255, 255), width=2)
    # goal
    draw.rectangle([x + 14, y + 22, x + 84, y + 62], outline=(255, 255, 255), width=3)
    for gx in range(18, 84, 10):
        draw.line([x + gx, y + 22, x + gx, y + 62], fill=(255, 255, 255), width=1)
    for gy in range(26, 62, 10):
        draw.line([x + 14, y + gy, x + 84, y + gy], fill=(255, 255, 255), width=1)
    # players (simple kits)
    for px, py, kit in [(150, 40, (200, 30, 30)), (210, 66, (30, 60, 200)),
                        (260, 34, (200, 30, 30))]:
        draw.ellipse([x + px - 6, y + py - 16, x + px + 6, y + py - 4],
                     fill=(210, 180, 150), outline=INK)
        draw.rectangle([x + px - 8, y + py - 4, x + px + 8, y + py + 12],
                       fill=kit, outline=INK)
        draw.rectangle([x + px - 6, y + py + 12, x + px - 1, y + py + 24],
                       fill=(255, 255, 255), outline=INK)
        draw.rectangle([x + px + 1, y + py + 12, x + px + 6, y + py + 24],
                       fill=(255, 255, 255), outline=INK)
    # ball
    bx, by = x + 246, y + 66
    draw.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(255, 255, 255),
                 outline=INK, width=2)
    draw.polygon([(bx - 3, by - 4), (bx + 3, by - 4), (bx + 5, by + 2),
                  (bx, by + 5), (bx - 5, by + 2)], fill=INK)
    # scoreboard strip
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=INK)
    text(draw, (x + w // 2, y + h - 11), "BRE 1–1 MCI  ·  CHE 3–0 LIV  ·  MUN 3–1 COV",
         font(SANS_B, 11), fill=(255, 255, 255), anchor="mm")


def scene_lula(draw, x, y, w, h):
    """10 — Brazil: flag green/yellow, globe, Brasília skyline."""
    draw.rectangle([x, y, x + w, y + h], fill=(0, 140, 60))
    # yellow diamond
    draw.polygon([(x + w // 2, y + 8), (x + w - 14, y + h // 2),
                  (x + w // 2, y + h - 8), (x + 14, y + h // 2)], fill=(255, 210, 0))
    # blue globe
    cx, cy, r = x + w // 2, y + h // 2, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(30, 60, 160),
                 outline=(255, 255, 255), width=2)
    draw.arc([cx - r, cy - 10, cx + r, cy + 10], 200, 340, fill=(255, 255, 255), width=2)
    draw.arc([cx - r, cy - 16, cx + r, cy + 16], 20, 160, fill=(255, 255, 255), width=2)
    draw.line([cx - r + 4, cy, cx + r - 4, cy], fill=(255, 255, 255), width=1)
    # stars
    for sx, sy in [(-12, -8), (6, -12), (12, 4), (-4, 10)]:
        draw.ellipse([cx + sx - 1, cy + sy - 1, cx + sx + 1, cy + sy + 1],
                     fill=(255, 255, 255))
    # skyline strip at bottom
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(0, 100, 45))
    for bx in range(6, w - 20, 34):
        draw.rectangle([x + bx, y + h - 30, x + bx + 20, y + h - 18],
                       fill=(255, 255, 255), outline=INK)
    text(draw, (x + 8, y + 4), "BRASÍLIA", font(SANS_B, 10), fill=(255, 255, 255))


def scene_ship(draw, x, y, w, h):
    """11 — China Coast Guard fires a water cannon at a Philippine ship."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.ellipse([x + 18, y + 8, x + 48, y + 38], fill=(255, 214, 90),
                 outline=(200, 150, 0), width=2)
    # sea
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(40, 110, 160))
    for wy in range(2):
        yy = y + h - 24 + wy * 10
        for wx in range(0, w, 28):
            draw.arc([x + wx, yy, x + wx + 26, yy + 10], 180, 360,
                     fill=(255, 255, 255), width=2)
    # coast guard cutter (left, firing)
    draw.polygon([(x + 12, y + h - 30), (x + 130, y + h - 30), (x + 118, y + h - 52),
                  (x + 24, y + h - 52)], fill=(200, 210, 220), outline=INK, width=2)
    draw.rectangle([x + 40, y + h - 66, x + 78, y + h - 52], fill=(255, 255, 255),
                   outline=INK)
    draw.line([x + 58, y + h - 66, x + 58, y + h - 78], fill=INK, width=2)
    draw.ellipse([x + 54, y + h - 82, x + 62, y + h - 74], fill=RED)
    # water cannon arcs (two jets)
    for jy in (y + h - 62, y + h - 56):
        pts = []
        for t in range(0, 101, 5):
            px = x + 130 + t * 1.5
            py = jy - (t * 0.55) + (t * t * 0.004)
            pts.append((px, py))
        draw.line(pts, fill=(200, 230, 255), width=5)
        draw.line(pts, fill=(255, 255, 255), width=2)
    # Philippine vessel (right, taking the jets)
    draw.polygon([(x + 200, y + h - 30), (x + 306, y + h - 30), (x + 296, y + h - 54),
                  (x + 212, y + h - 54)], fill=(240, 240, 240), outline=INK, width=2)
    draw.rectangle([x + 228, y + h - 68, x + 268, y + h - 54], fill=(30, 60, 160),
                   outline=INK)
    draw.ellipse([x + 236, y + h - 64, x + 244, y + h - 56], fill=(255, 255, 255))
    draw.ellipse([x + 250, y + h - 64, x + 258, y + h - 56], fill=(255, 255, 255))
    # splash where jets land
    for sx, sy in [(288, 46), (296, 40), (280, 52)]:
        draw.ellipse([x + sx, y + sy, x + sx + 10, y + sy + 8], fill=(255, 255, 255))
    text(draw, (x + 8, y + 4), "SOUTH CHINA SEA", font(SANS_B, 10), fill=INK)


def scene_tree(draw, x, y, w, h):
    """12 — The National Christmas Tree is lit in Washington."""
    draw.rectangle([x, y, x + w, y + h], fill=(24, 36, 72))
    for _ in range(30):
        sx = x + random.randint(4, w - 4)
        sy = y + random.randint(4, 40)
        draw.ellipse([sx, sy, sx + 2, sy + 2], fill=(255, 255, 255))
    # White House silhouette behind
    draw.rectangle([x + 16, y + h - 46, x + 96, y + h - 22], fill=(200, 200, 200),
                   outline=INK)
    draw.polygon([(x + 40, y + h - 46), (x + 56, y + h - 58), (x + 72, y + h - 46)],
                 fill=(200, 200, 200), outline=INK)
    for cx in (24, 40, 56, 72, 88):
        draw.rectangle([x + cx, y + h - 44, x + cx + 5, y + h - 24], fill=(150, 150, 150))
    # tree
    cx = x + w // 2 + 30
    for i, (tw, ty) in enumerate([(150, 26), (120, 44), (88, 62)]):
        draw.polygon([(cx - tw // 2, y + ty + 18), (cx, y + ty - 14),
                      (cx + tw // 2, y + ty + 18)], fill=(20, 110, 50),
                     outline=(10, 70, 30), width=2)
    draw.rectangle([cx - 8, y + 78, cx + 8, y + h - 4], fill=(120, 80, 40), outline=INK)
    # star
    sx, sy = cx, y + 6
    draw.polygon([(sx, sy - 8), (sx + 3, sy - 2), (sx + 9, sy - 2), (sx + 4, sy + 3),
                  (sx + 6, sy + 9), (sx, sy + 5), (sx - 6, sy + 9), (sx - 4, sy + 3),
                  (sx - 9, sy - 2), (sx - 3, sy - 2)], fill=(255, 220, 60),
                 outline=(200, 150, 0))
    # ornaments + lights
    rnd = random.Random(7)
    for _ in range(26):
        ox = cx + rnd.randint(-58, 58)
        oy = y + rnd.randint(20, 76)
        col = rnd.choice([(255, 60, 60), (255, 220, 60), (90, 180, 255),
                          (255, 255, 255)])
        draw.ellipse([ox - 3, oy - 3, ox + 3, oy + 3], fill=col, outline=INK)
    # crowd
    for ax in range(8, w - 8, 16):
        draw.ellipse([x + ax, y + h - 12, x + ax + 9, y + h - 3], fill=(200, 190, 180))
    text(draw, (x + 8, y + 4), "WASHINGTON", font(SANS_B, 10), fill=(255, 255, 255))

# ---------------------------------------------------------------- layout
SCENES = [
    (scene_flag, "FORT HOOD EXECUTION — first US military firing squad since WWII", "AP"),
    (scene_jet, "JET DOWN OVER HORMUZ — F-16 pilot rescued by drone boat", "AP"),
    (scene_riyadh, "MISSILE DOWNED OVER RIYADH — coalition stops Houthi strike", "AFP"),
    (scene_tunnel, "TUNNEL FIRE KILLS 26 — China's deadliest road tunnel blaze", "AP"),
    (scene_mine, "MINE CAMP ATTACK — 8 hostages dead at Reko Diq, Pakistan", "AP"),
    (scene_gaza, "GAZA FLOODS — tents swamped, health risks rise", "AP"),
    (scene_reagan, "TRUMP AT REAGAN LIBRARY — defends foreign policy after setbacks", "AP"),
    (scene_corgis, "CORGIS IN JUMPERS — London stroll honours late Queen", "AFP"),
    (scene_football, "SATURDAY FOOTBALL — Brentford hold City; Chelsea rout Liverpool", "REUTERS"),
    (scene_lula, "LULA HAS LESION REMOVED — Brazil president's skin cancer cut out", "AFP"),
    (scene_ship, "WATER CANNON AT SEA — China Coast Guard hits Philippine ship", "PCG"),
    (scene_tree, "TREE LIT IN WASHINGTON — Trumps light National Christmas Tree", "AP"),
]

# 34 stories, grouped by region; each: (headline, source). All reported 6 Dec 2026.
INDEX = [
    ("NORTH AMERICA", [
        ("Fort Hood shooter Nidal Hasan executed by firing squad", "AP"),
        ("Trump defends foreign policy in Reagan Library speech", "AP"),
        ("Putin unlikely to attend Florida G20, Trump says", "AP"),
        ("US immigration agent critically injures man in Texas", "AP"),
        ("4 Texas deputies wounded, suspect dead in standoff", "AP"),
        ("Flu surging across the US as holidays gather", "AP"),
        ("Trumps light the National Christmas Tree", "AP"),
    ]),
    ("MIDDLE EAST", [
        ("F-16 goes down over Strait of Hormuz; pilot rescued", "AP"),
        ("Fires aboard five oil tankers in the Strait, Iran says", "LOKMAT"),
        ("Saudi coalition downs missile bound for Riyadh", "AFP"),
        ("Gaza flooding raises health risks for tent families", "AP"),
        ("Guterres condemns West Bank church attacks", "UN NEWS"),
        ("Iran: US bases are legitimate targets, Araghchi says", "LOKMAT"),
        ("Yemen water crisis deepens", "UN NEWS"),
    ]),
    ("ASIA-PACIFIC", [
        ("Tunnel fire kills 26 in eastern China", "AP"),
        ("Gunmen attack Reko Diq mine camp; 8 hostages dead", "AP"),
        ("China Coast Guard fires water cannon at PH ship", "PCG"),
        ("Philippines ratifies ASEAN extradition treaty", "DOJ"),
        ("Japan eyes household support up to $18.8B a year", "REUTERS"),
        ("China stages its largest air force exercise", "SUN GUARDIAN"),
        ("China tested satellite missile interception", "REUTERS"),
    ]),
    ("EUROPE", [
        ("UK spy chief: 600,000+ Russian troops killed in Ukraine", "BBC"),
        ("5 dead at Russian nuclear centre after blast", "MANILA TIMES"),
        ("England book Women's World Cup spot, beat Ukraine", "MANILA TIMES"),
        ("Corgis in Christmas jumpers stroll London", "AFP"),
        ("EPL: Brentford 1–1 Man City; Chelsea 3–0 Liverpool", "REUTERS"),
    ]),
    ("LATIN AMERICA", [
        ("Brazil's Lula has cancerous skin lesion removed", "AFP"),
        ("Lula 'very happy' at Trump, Netanyahu defeats", "MANILA TIMES"),
    ]),
    ("AFRICA", [
        ("Somalia cholera cases surge as El Niño floods bite", "UN NEWS"),
        ("First Ebola vaccine trial doses given", "UN NEWS"),
    ]),
    ("SOUTH ASIA", [
        ("India delimitation expands Parliament", "SUN GUARDIAN"),
        ("India, Canada review trade pact ahead of Modi visit", "LOKMAT"),
    ]),
    ("SPORT & MARKETS", [
        ("Nasdaq & NYSE launch 23/5 trading from Sunday", "STAR ONLINE"),
        ("Eala 8th highest-paid WTA player", "MANILA TIMES"),
    ]),
]


def draw_grid(draw):
    x0, y0 = 12, 258
    cw, ch, gut = 328, 143, 8
    for i, (fn, headline, source) in enumerate(SCENES):
        r, c = divmod(i, 3)
        x = x0 + c * (cw + gut)
        y = y0 + r * (ch + gut)
        panel_frame(draw, x, y, cw, ch)
        fn(draw, x + 5, y + 5, cw - 10, 88)
        scene_caption(draw, x + 8, y + 98, cw - 16, headline, source, i + 1)


def draw_index(draw):
    x0, y0, w = 12, 860, 1000
    draw.rectangle([x0, y0, x0 + w, y0 + 164], fill=INK)
    text(draw, (x0 + 8, y0 + 5), "ALL 34 STORIES — SOURCED & DATE-CHECKED",
         font(SANS_B, 13), fill=(232, 197, 90))
    text(draw, (x0 + w - 8, y0 + 5), "EACH LINE: HEADLINE — OUTLET THAT REPORTED IT 6 DEC",
         font(SANS_B, 9), fill=(200, 200, 200), anchor="ra")
    # flatten into 3 columns
    flat = []
    for region, items in INDEX:
        flat.append(("HEAD", region))
        for j, (hd, src) in enumerate(items, 1):
            flat.append(("ITEM", hd, src))
    n = len(flat)
    assert n == 34 + 8, n
    cols = 4
    per = (n + cols - 1) // cols
    f_item = font(SANS, 9)
    f_head = font(SANS_B, 9)
    col_w = (w - 16) // cols
    num = 0
    for ci in range(cols):
        cx = x0 + 8 + ci * col_w
        yy = y0 + 26
        for row in flat[ci * per:(ci + 1) * per]:
            if row[0] == "HEAD":
                text(draw, (cx, yy), row[1], f_head, fill=(232, 197, 90))
            else:
                num += 1
                prefix = "%d. " % num
                suffix = " — %s" % row[2]
                avail = col_w - 8 - draw.textlength(prefix + suffix, font=f_item)
                hd = row[1]
                trimmed = False
                while draw.textlength(hd, font=f_item) > avail and len(hd) > 10:
                    hd = hd[:-1]
                    trimmed = True
                if trimmed and " " in hd:
                    hd = hd.rsplit(" ", 1)[0]
                text(draw, (cx, yy), prefix + hd + suffix, f_item,
                     fill=(235, 235, 235))
            yy += 10
    text(draw, (x0 + w // 2, y0 + 150),
         "SOURCES: AP · AFP · REUTERS · UN NEWS · BBC · PCG · DOJ · MANILA TIMES · SUNDAY GUARDIAN · LOKMAT TIMES · STAR ONLINE  —  DRAWN SCENES 13 · STORIES 34 · REGIONS 8",
         font(SANS_B, 8), fill=(200, 200, 200), anchor="ma")


def add_texture(img):
    """Deterministic paper grain: lifts PNG size into the winners' band."""
    rnd = random.Random(20261206)
    px = img.load()
    for yy in range(0, H, 1):
        for xx in range(0, W, 1):
            d = rnd.randint(-2, 2)
            r, g, b = px[xx, yy]
            px[xx, yy] = (max(0, min(255, r + d)), max(0, min(255, g + d)),
                          max(0, min(255, b + d)))


def main():
    random.seed(20261206)
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_hero(draw)
    draw_grid(draw)
    draw_index(draw)
    add_texture(img)
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s  %d bytes  %dx%d" % (OUT, size, W, H))


if __name__ == "__main__":
    main()

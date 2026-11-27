#!/usr/bin/env python3
"""Render the front page for Friday 27 November 2026 as a 1024x1024 PNG.

Deterministic: no timestamps, no randomness, fixed fonts, fixed layout.
Run:  python3 render.py   -> writes entry.png next to this script.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (248, 244, 236)      # paper
INK = (18, 18, 18)        # near-black
RED = (178, 34, 34)       # accent red
GREY = (90, 86, 78)
RULE = (60, 58, 52)
BLUE = (28, 68, 128)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- pictograms
def pic_exchange(draw, x, y, s, color=INK):
    """Two arrows passing each other: a prisoner swap."""
    draw.line([(x, y + s * 0.35), (x + s * 0.8, y + s * 0.35)],
              fill=color, width=7)
    draw.polygon([(x + s * 0.8, y + s * 0.35 - 14), (x + s * 0.8, y + s * 0.35 + 14),
                  (x + s, y + s * 0.35)], fill=color)
    draw.line([(x + s * 0.2, y + s * 0.7), (x + s, y + s * 0.7)],
              fill=color, width=7)
    draw.polygon([(x + s * 0.2, y + s * 0.7 - 14), (x + s * 0.2, y + s * 0.7 + 14),
                  (x, y + s * 0.7)], fill=color)


def pic_olive(draw, x, y, s, color=(74, 110, 52)):
    """Olive branch: diagonal stem with small diamond leaves."""
    x0, y0 = x + s * 0.12, y + s * 0.92
    x1, y1 = x + s * 0.88, y + s * 0.08
    draw.line([(x0, y0), (x1, y1)], fill=color, width=6)
    for i, t in enumerate((0.22, 0.45, 0.68)):
        cx = x0 + (x1 - x0) * t
        cy = y0 + (y1 - y0) * t
        # leaf on alternating sides, perpendicular to the stem
        dx, dy = (22, 22) if i % 2 == 0 else (-22, -22)
        draw.polygon([(cx, cy - 14), (cx + 14, cy), (cx, cy + 14),
                      (cx - 14, cy)], fill=color)
        lx, ly = cx + dx, cy + dy
        draw.polygon([(lx, ly - 13), (lx + 13, ly), (lx, ly + 13),
                      (lx - 13, ly)], fill=color)


def pic_rocket(draw, x, y, s, color=INK):
    """Simple upright rocket."""
    cx = x + s / 2
    draw.polygon([(cx - 16, y + s * 0.55), (cx, y + s * 0.05),
                  (cx + 16, y + s * 0.55)], fill=color)
    draw.rectangle([cx - 16, y + s * 0.55, cx + 16, y + s * 0.82], fill=color)
    draw.polygon([(cx - 16, y + s * 0.6), (cx - 40, y + s * 0.9),
                  (cx - 16, y + s * 0.82)], fill=color)
    draw.polygon([(cx + 16, y + 0.6 * s), (cx + 40, y + s * 0.9),
                  (cx + 16, y + s * 0.82)], fill=color)
    draw.polygon([(cx - 9, y + s * 0.82), (cx + 9, y + s * 0.82),
                  (cx, y + s)], fill=RED)


def pic_scales(draw, x, y, s, color=INK):
    """Scales of justice."""
    cx = x + s / 2
    draw.line([(cx, y + s * 0.08), (cx, y + s * 0.88)], fill=color, width=6)
    draw.line([(x + s * 0.08, y + s * 0.28), (x + s * 0.92, y + s * 0.28)],
              fill=color, width=6)
    for sx in (x + s * 0.08, x + s * 0.92):
        draw.line([(sx, y + s * 0.28), (sx, y + s * 0.55)], fill=color, width=4)
        draw.polygon([(sx - 34, y + s * 0.55), (sx + 34, y + s * 0.55),
                      (sx, y + s * 0.85)], outline=color, width=4)
    draw.rectangle([x + s * 0.3, y + s * 0.88, x + s * 0.7, y + s * 0.95],
                   fill=color)


def pic_chart_down(draw, x, y, s, color=RED):
    """Falling market chart with arrow."""
    pts = [(x, y + s * 0.2), (x + s * 0.3, y + s * 0.45),
           (x + s * 0.5, y + s * 0.35), (x + s * 0.75, y + s * 0.75)]
    draw.line(pts, fill=color, width=7, joint="curve")
    ex, ey = x + s * 0.75, y + s * 0.75
    draw.polygon([(ex + 22, ey - 4), (ex + 2, ey + 20), (ex - 12, ey - 18)],
                 fill=color)
    draw.line([(x, y + s * 0.95), (x + s, y + s * 0.95)], fill=RULE, width=3)


def _seam(draw, cx, cy, r, side):
    """One curved tennis-ball seam: arc of a big circle, clipped to the ball."""
    ccx = cx + side * r * 1.9
    big_r = r * 1.6
    pts = []
    for deg in range(360):
        a = math.radians(deg)
        px, py = ccx + big_r * math.cos(a), cy + big_r * math.sin(a)
        if (px - cx) ** 2 + (py - cy) ** 2 < (r - 3) ** 2:
            pts.append((px, py))
    if len(pts) > 1:
        draw.line(pts, fill=INK, width=5)


def pic_tennis(draw, x, y, s, color=(196, 168, 28)):
    """Tennis ball with two curved seams inside the ball."""
    cx, cy, r = x + s / 2, y + s / 2, s * 0.42
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color,
                 outline=INK, width=4)
    _seam(draw, cx, cy, r, +1)
    _seam(draw, cx, cy, r, -1)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    mx = 40                      # side margin
    right = W - mx

    # ---- masthead ----
    f_kicker = font(SANS_B, 24)
    f_name = font(SERIF_B, 88)
    f_date = font(SANS_B, 44)
    f_tag = font(SANS, 22)

    d.text((W / 2, 24), "THE WORLD IN ONE PAGE", font=f_kicker, fill=RED,
           anchor="ma")
    d.text((W / 2, 52), "The Daily World", font=f_name, fill=INK, anchor="ma")
    rule(d, mx, 158, right, 4)
    rule(d, mx, 165, right, 2)
    d.text((W / 2, 176), "FRIDAY 27 NOVEMBER 2026", font=f_date, fill=INK,
           anchor="ma")
    d.text((W / 2, 228), "WORLD NEWS  •  ONE DAY, ONE PAGE",
           font=f_tag, fill=GREY, anchor="ma")
    rule(d, mx, 262, right, 3)

    y = 276
    # ---- lead story: prisoner swap ----
    f_lead_h = font(SERIF_B, 36)
    f_lead_b = font(SANS, 23)
    d.text((mx, y), "LEAD  •  EUROPE", font=f_kicker, fill=RED)
    y += 32
    lead_head = "Biggest prisoner swap of the war 'shortly', says US envoy"
    y = text_block(d, mx, y, wrap(d, lead_head, f_lead_h, 700), f_lead_h,
                   leading=44)
    y += 4
    lead_body = ("Jared Kushner says the most significant prisoner exchange "
                 "of the Russia\u2013Ukraine war will take place shortly. "
                 "Trump and NATO chief Mark Rutte urge Russia not to "
                 "escalate.")
    y = text_block(d, mx, y, wrap(d, lead_body, f_lead_b, 700), f_lead_b,
                   leading=28)
    pic_exchange(d, 800, 316, 150)
    rule(d, mx, 494, right, 2)

    # ---- 2x2 grid ----
    stories = [
        ("MIDDLE EAST", "Gaza strike kills three; UN backs aid",
         "Drone strike kills three in Gaza City; Katz threatens to displace "
         "1 million. UNCTAD backs recovery aid.",
         pic_olive),
        ("ASIA", "Kim vows more nuclear weapons",
         "Kim Jong Un vows to expand the nuclear arsenal, ignoring "
         "President Trump's overture.",
         pic_rocket),
        ("AFRICA", "Ramaphosa wins court bid",
         "President Cyril Ramaphosa wins a court bid to overturn the "
         "impeachment report against him.",
         pic_scales),
        ("MARKETS", "Stocks drop as tariffs rattle markets",
         "Global shares fall as President Trump's tariffs unsettle "
         "investors around the world.",
         pic_chart_down),
    ]
    f_k = font(SANS_B, 19)
    f_h = font(SERIF_B, 28)
    f_b = font(SANS, 18)
    col_w = (W - 2 * mx - 28) // 2
    gy = 508
    for i, (kicker, head, body, pic) in enumerate(stories):
        cx = mx + (i % 2) * (col_w + 28)
        cy = gy + (i // 2) * 182
        d.text((cx, cy), kicker, font=f_k, fill=RED)
        hy = cy + 26
        hy = text_block(d, cx, hy, wrap(d, head, f_h, col_w - 72), f_h,
                        leading=34)
        text_block(d, cx, hy + 4, wrap(d, body, f_b, col_w - 72), f_b,
                   leading=23)
        pic(d, cx + col_w - 68, cy + 28, 64)
        if i % 2 == 0:
            d.line([(cx + col_w + 14, cy), (cx + col_w + 14, cy + 164)],
                   fill=RULE, width=1)
    rule(d, mx, 884, right, 2)

    # ---- bottom row: sport + also today ----
    by = 896
    f_h2 = font(SERIF_B, 24)
    d.text((mx, by), "SPORT", font=f_k, fill=RED)
    sport_head = "Sinner out of Australian Open 2027 with knee injury"
    text_block(d, mx, by + 26, wrap(d, sport_head, f_h2, 400), f_h2,
               leading=30)
    pic_tennis(d, 452, by + 4, 76)

    bx = 560
    d.line([(bx - 16, by), (bx - 16, by + 92)], fill=RULE, width=1)
    d.text((bx, by), "ALSO TODAY", font=f_k, fill=RED)
    briefs = [
        "Serbia: early election set for 27 Dec.",
        "Hong Kong: a year since the high-rise fire.",
        "UK migration falls to a near 30-year low.",
    ]
    yy = by + 26
    for b in briefs:
        yy = text_block(d, bx, yy, wrap(d, "\u2022  " + b, f_b, right - bx),
                        f_b, leading=22)

    # ---- footer ----
    rule(d, mx, 994, right, 2)
    d.text((W / 2, 1000), "All stories happened or were first reported on "
           "Friday 27 November 2026.",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, "PNG", optimize=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Render the news-image entry: a one-page newspaper front page summing up
Friday 27 November 2026, drawn with PIL (stdlib + Pillow, no network).
Output: entry.png, 1024x1024, full colour.

Stories verified 2026-11-28 against AP / Reuters / NDTV / UN reporting:
 1. Kuwait drone strike kills two Italian technicians; Iran denies blame;
    two tankers hit mines in the Strait of Hormuz; Brent nears $98.
 2. EU summit in Brussels ends after 12+ hours with no deal on the
    2028-34 budget or a 45bn euro loan for Ukraine.
 3. Israeli strikes kill 10 across Gaza, incl. senior Hamas official
    Khaled Abu Nada, the third senior figure killed since Tuesday.
 4. Thanksgiving storm floods the US Northeast; power cut to 800,000+.
 5. Russia launches 155 drones at Ukraine overnight; Trump says a peace
    deal is a "strong possibility".
 6. UN names 16 hunger hotspots; Congo Ebola outbreak passes 12,000 cases;
    New Zealand parliament hangs at 65 of 130 seats.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 232)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 88, 82)
TEAL = (16, 78, 96)
BLUE = (0, 51, 153)
NAVY = (18, 32, 54)
ORANGE = (232, 120, 20)
GOLD = (255, 204, 0)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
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


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def star(draw, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def burst(draw, cx, cy, r, fill):
    pts = []
    for i in range(24):
        ang = i * math.pi / 12
        rr = r if i % 2 == 0 else r * 0.55
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def drone(draw, cx, cy, s, fill):
    draw.ellipse([cx - 0.45 * s, cy - 0.18 * s, cx + 0.45 * s, cy + 0.18 * s], fill=fill)
    for dx in (-0.55, 0.55):
        draw.line([cx + dx * s, cy, cx + dx * s, cy - 0.25 * s], fill=fill, width=max(2, int(s * 0.08)))
        draw.ellipse([cx + dx * s - 0.35 * s, cy - 0.32 * s, cx + dx * s + 0.35 * s, cy - 0.18 * s], fill=fill)


def draw_gulf(draw, x0, y0, x1, y1):
    """Lead illustration: tanker on a teal sea, drone above, explosion burst."""
    draw.rectangle([x0, y0, x1, y1], fill=(8, 44, 60))
    # sky band
    draw.rectangle([x0, y0, x1, y0 + 78], fill=(232, 164, 96))
    draw.ellipse([x0 + 28, y0 + 18, x0 + 92, y0 + 82], fill=(255, 214, 130))
    drone(draw, x0 + 250, y0 + 52, 46, (30, 30, 30))
    # sea
    draw.rectangle([x0, y0 + 78, x1, y1], fill=TEAL)
    for i, yy in enumerate(range(y0 + 110, y1 - 8, 26)):
        draw.line([x0 + 14 + (i % 2) * 30, yy, x0 + 90 + (i % 2) * 30, yy],
                  fill=(46, 130, 150), width=3)
    # tanker hull
    hx0, hy = x0 + 22, y1 - 92
    draw.polygon([(hx0, hy), (x1 - 22, hy), (x1 - 48, hy + 62), (hx0 + 26, hy + 62)], fill=(24, 24, 28))
    draw.rectangle([hx0, hy - 14, x1 - 22, hy], fill=(24, 24, 28))
    # containers
    cols = [(178, 34, 34), (232, 120, 20), (255, 204, 0), (16, 78, 96)]
    cx = hx0 + 12
    for i, c in enumerate(cols):
        draw.rectangle([cx, hy - 52, cx + 62, hy - 10], fill=c)
        cx += 70
    # funnel + smoke
    draw.rectangle([x1 - 96, hy - 66, x1 - 62, hy - 14], fill=(240, 240, 235))
    draw.ellipse([x1 - 108, hy - 96, x1 - 70, hy - 62], fill=(220, 220, 214))
    draw.ellipse([x1 - 122, hy - 122, x1 - 78, hy - 82], fill=(205, 205, 198))
    # explosion over the bow
    burst(draw, x1 - 58, y0 + 118, 34, (255, 176, 32))
    burst(draw, x1 - 58, y0 + 118, 20, (232, 90, 20))


def draw_eu(draw, x0, y0, s):
    draw.rectangle([x0, y0, x0 + s, y0 + s], fill=BLUE)
    cx, cy, r = x0 + s / 2, y0 + s / 2, s * 0.34
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        star(draw, cx + r * math.cos(ang), cy + r * math.sin(ang), s * 0.045, GOLD)


def draw_gaza(draw, x0, y0, s):
    draw.rectangle([x0, y0, x0 + s, y0 + s], fill=(32, 28, 30))
    heights = [0.62, 0.45, 0.78, 0.55, 0.70, 0.40]
    bw = s / 6
    for i, h in enumerate(heights):
        bx = x0 + i * bw
        by = y0 + s - h * s
        draw.rectangle([bx + 2, by, bx + bw - 2, y0 + s], fill=(12, 12, 14))
        for wy in range(int(by) + 8, int(y0 + s) - 8, 16):
            draw.rectangle([bx + 6, wy, bx + 10, wy + 4], fill=(255, 204, 0))
    draw.ellipse([x0 + s * 0.55, y0 + 8, x0 + s * 0.85, y0 + 38], fill=(120, 118, 112))
    draw.ellipse([x0 + s * 0.42, y0 + 26, x0 + s * 0.66, y0 + 52], fill=(96, 94, 88))
    burst(draw, x0 + s * 0.28, y0 + s * 0.72, 16, (232, 120, 20))


def draw_storm(draw, x0, y0, s):
    draw.rectangle([x0, y0, x0 + s, y0 + s], fill=(52, 66, 84))
    draw.ellipse([x0 + 6, y0 + 12, x0 + s * 0.62, y0 + 62], fill=(30, 38, 52))
    draw.ellipse([x0 + s * 0.38, y0 + 4, x0 + s - 6, y0 + 56], fill=(24, 30, 42))
    draw.ellipse([x0 + s * 0.25, y0 + 28, x0 + s * 0.78, y0 + 74], fill=(30, 38, 52))
    # lightning
    bolt = [(x0 + s * 0.52, y0 + 58), (x0 + s * 0.40, y0 + s * 0.82),
            (x0 + s * 0.50, y0 + s * 0.82), (x0 + s * 0.40, y0 + s - 4),
            (x0 + s * 0.62, y0 + s * 0.72), (x0 + s * 0.52, y0 + s * 0.72)]
    draw.polygon(bolt, fill=(255, 214, 64))
    for i in range(4):
        rx = x0 + 14 + i * 26
        draw.line([rx, y0 + s - 26, rx - 8, y0 + s - 8], fill=(120, 180, 220), width=4)


def draw_drones(draw, x0, y0, s):
    draw.rectangle([x0, y0, x0 + s, y0 + s], fill=(14, 26, 44))
    cx, cy = x0 + s * 0.30, y0 + s * 0.62
    for r in (18, 34, 50):
        draw.arc([cx - r, cy - r, cx + r, cy + r], start=200, end=340, fill=(90, 160, 190), width=3)
    draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 120, 60))
    drone(draw, x0 + s * 0.66, y0 + s * 0.30, 40, (220, 220, 215))
    drone(draw, x0 + s * 0.30, y0 + s * 0.24, 26, (160, 160, 155))
    draw.ellipse([x0 + s * 0.80, y0 + s * 0.66, x0 + s * 0.86, y0 + s * 0.72], fill=(255, 204, 0))


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 20)
    draw.text((x, y), text, font=f, fill=color)
    return y + 28


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    # top rules + masthead
    d.rectangle([0, 0, W, 10], fill=INK)
    d.text((W / 2, 34), "THE WORLD TODAY", font=font(SERIF_B, 84),
           fill=INK, anchor="ma")
    d.line([M, 138, W - M, 138], fill=INK, width=2)
    d.text((W / 2, 150), "FRIDAY, 27 NOVEMBER 2026", font=font(SANS_B, 34),
           fill=RED, anchor="ma")
    d.text((W / 2, 196), "One day's world news \u2014 six stories that defined it",
           font=font(SERIF, 22), fill=GREY, anchor="ma")
    d.line([M, 232, W - M, 232], fill=INK, width=2)

    # ---- lead story ----
    lx, lw = M, 560
    px0, py0, px1, py1 = 616, 246, W - M, 500
    y = kicker(d, lx, 246, "THE GULF  \u00b7  LEAD STORY")
    y = para(d, lx, y, "Gulf on edge after deadly drone strike",
             font(SERIF_B, 38), lw, leading=45)
    y = para(d, lx, y + 8,
             "Drones hit a Kuwaiti air-defence site, killing two Italian "
             "technicians. Iran denies blame.",
             font(SANS, 22), lw)
    y = para(d, lx, y + 6,
             "Two tankers hit mines in Hormuz and caught fire. "
             "Brent crude nears $98.",
             font(SANS_B, 22), lw)
    draw_gulf(d, px0, py0, px1, py1)
    d.rectangle([px0, py0, px1, py1], outline=INK, width=2)
    d.text((px0 + 10, py1 - 30), "KUWAIT \u00b7 STRAIT OF HORMUZ",
           font=font(SANS_B, 15), fill=(255, 255, 255))
    d.line([M, 516, W - M, 516], fill=INK, width=2)

    # ---- 2x2 grid ----
    cells = [
        ("EUROPE", "EU summit ends in deadlock",
         "After 12+ hours in Brussels, no deal on the 2028\u201334 "
         "budget or a \u20ac45bn loan for Ukraine.",
         draw_eu),
        ("MIDDLE EAST", "Gaza strikes kill 10",
         "Israeli strikes kill 10 across Gaza, including senior Hamas "
         "official Khaled Abu Nada.",
         draw_gaza),
        ("AMERICAS", "Thanksgiving storm floods the Northeast",
         "High winds and floods cut power to 800,000+ customers "
         "on the US East Coast.",
         draw_storm),
        ("UKRAINE", "155 drones in one night",
         "Russia fires 155 drones at Ukraine; one killed. "
         "Trump: a deal is a \u201cstrong possibility\u201d.",
         draw_drones),
    ]
    gx, gy = M, 532
    cw, ch, gap = 464, 152, 24
    for i, (kick, head, body, art) in enumerate(cells):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        art(d, cx, cy + 6, 132)
        d.rectangle([cx, cy + 6, cx + 132, cy + 138], outline=INK, width=2)
        tx = cx + 148
        kicker(d, tx, cy + 4, kick)
        yy = para(d, tx, cy + 32, head, font(SERIF_B, 25), cw - 148, leading=29)
        para(d, tx, yy + 4, body, font(SANS, 18), cw - 148, leading=22)
        if i % 2 == 0:
            d.line([cx + cw + 12, cy, cx + cw + 12, cy + ch], fill=(180, 175, 165), width=1)
    d.line([M, 868, W - M, 868], fill=INK, width=2)

    # ---- bottom strip: two short items ----
    by = 884
    d.rectangle([M, by, M + 8, by + 62], fill=RED)
    d.text((M + 20, by), "AFRICA & THE WORLD", font=font(SANS_B, 15), fill=GREY)
    para(d, M + 20, by + 22, "UN names 16 hunger hotspots; Congo Ebola cases pass 12,000.",
         font(SANS_B, 20), 440, leading=25)
    d.rectangle([524, by, 532, by + 62], fill=TEAL)
    d.text((544, by), "ASIA-PACIFIC", font=font(SANS_B, 15), fill=GREY)
    para(d, 544, by + 22, "New Zealand\u2019s parliament hangs: coalition holds 65 of 130 seats.",
         font(SANS_B, 20), 440, leading=25)
    d.line([M, 962, W - M, 962], fill=INK, width=1)
    d.text((W / 2, 972), "Reported 26\u201327 November 2026  \u00b7  Sources: Associated Press, Reuters, NDTV, United Nations",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

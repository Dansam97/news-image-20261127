# draw.py — draws the winning front page for news-image-20261127.
#
# "THE FRIDAY LEDGER" — a one-page newspaper summing up Friday
# 27 November 2026, drawn with PIL from the facts in the brief only.
# Run:  LAYOUT=A python3 draw.py   (A..E, five tournament candidates)
# Output: entry.png (1024x1024) in this directory.
#
# main.py (stdlib only) copies the rendered entry.png to the output dir;
# this file is the build-time artist and never runs in the grader.

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 18, 18)
BLUE = (31, 58, 110)
GREY = (90, 86, 78)
RULE = (60, 56, 48)

FD = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False, serif=True):
    if serif:
        name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    else:
        name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FD, name), size)


def wrap(text, fnt, width):
    """Greedy word wrap to pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, w, lines, fnt, fill=INK, leading=None, align="left"):
    leading = leading or int(fnt.size * 1.22)
    for line in lines:
        if align == "center":
            lx = x + (w - fnt.getlength(line)) / 2
        else:
            lx = x
        d.text((lx, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(d, x0, x1, y, width=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- pictograms

def pic_storm(d, x, y, w, h):
    """Dark storm cloud, rain, lightning over a small parade balloon.

    All coordinates stay inside the (x, y, w, h) box: nothing may bleed
    past the frame or into the headline band below it.
    """
    # cloud: three overlapping ellipses, all inside the box
    for x0, y0, x1, y1 in [(0.04, 0.06, 0.38, 0.44),
                           (0.24, 0.02, 0.60, 0.40),
                           (0.52, 0.08, 0.84, 0.44)]:
        d.ellipse([x + x0 * w, y + y0 * h, x + x1 * w, y + y1 * h],
                  fill=(52, 58, 74))
    # lightning bolt, tip stays above the headline band (0.76h)
    d.polygon([(x + 0.52 * w, y + 0.38 * h), (x + 0.44 * w, y + 0.58 * h),
               (x + 0.50 * w, y + 0.58 * h), (x + 0.42 * w, y + 0.74 * h),
               (x + 0.58 * w, y + 0.48 * h), (x + 0.51 * w, y + 0.48 * h)],
              fill=(245, 197, 66))
    # rain
    for i in range(5):
        rx = x + w * (0.08 + i * 0.14)
        d.line([(rx, y + h * 0.48), (rx - 6, y + h * 0.68)],
               fill=(70, 110, 160), width=4)
    # parade balloon, small, bottom right, "100" centred on it
    bx, by = x + w * 0.86, y + h * 0.42
    d.ellipse([bx - 32, by - 42, bx + 32, by + 42], fill=RED,
              outline=(120, 10, 10), width=3)
    f100 = font(24, bold=True, serif=False)
    t100 = "100"
    d.text((bx - f100.getlength(t100) / 2, by - 13), t100, font=f100,
           fill=(255, 255, 255))
    d.line([(bx, by + 42), (bx, by + 66)], fill=INK, width=2)
    d.line([(bx - 20, by + 66), (bx + 20, by + 66)], fill=INK, width=3)


def pic_tariff(d, x, y, w, h):
    """Stacked cargo containers under a big % sign."""
    cols = [(RED, 0), (BLUE, 1), ((60, 120, 60), 2)]
    for i, (c, _) in enumerate(cols):
        bx = x + w * (0.06 + i * 0.30)
        by = y + h * 0.55
        d.rectangle([bx, by, bx + w * 0.26, by + h * 0.28], fill=c,
                    outline=(20, 20, 20), width=2)
        for k in range(4):
            d.line([(bx + 8, by + 8 + k * 12), (bx + w * 0.26 - 8, by + 8 + k * 12)],
                   fill=(255, 255, 255), width=1)
    d.text((x + w * 0.52, y + h * 0.02), "%", font=font(86, bold=True, serif=False),
           fill=RED)


def pic_missile(d, x, y, w, h):
    """Missile streaking down toward a city skyline."""
    d.polygon([(x + w * 0.62, y + h * 0.06), (x + w * 0.72, y + h * 0.22),
               (x + w * 0.58, y + h * 0.30), (x + w * 0.52, y + h * 0.16)],
              fill=(70, 70, 78))
    d.polygon([(x + w * 0.55, y + h * 0.30), (x + w * 0.50, y + h * 0.42),
               (x + w * 0.62, y + h * 0.36)], fill=(245, 150, 40))
    for i in range(3):
        d.line([(x + w * (0.30 + i * 0.08), y + h * 0.05),
                (x + w * (0.22 + i * 0.08), y + h * 0.28)],
               fill=(150, 150, 150), width=3)
    for i, bh in enumerate([0.30, 0.48, 0.36, 0.55]):
        bx = x + w * (0.08 + i * 0.20)
        d.rectangle([bx, y + h * (0.95 - bh), bx + w * 0.14, y + h * 0.95],
                    fill=(52, 58, 74))
    d.ellipse([x + w * 0.60, y + h * 0.72, x + w * 0.92, y + h * 0.98],
              fill=(245, 150, 40))
    d.ellipse([x + w * 0.68, y + h * 0.78, x + w * 0.84, y + h * 0.94],
              fill=(245, 197, 66))


def pic_refinery(d, x, y, w, h):
    """Refinery towers with flames and smoke."""
    for i, th in enumerate([0.55, 0.72, 0.45]):
        tx = x + w * (0.10 + i * 0.24)
        d.rectangle([tx, y + h * (0.90 - th), tx + w * 0.16, y + h * 0.90],
                    fill=(80, 76, 70))
        d.rectangle([tx + 6, y + h * (0.90 - th) - 14, tx + w * 0.16 - 6,
                     y + h * (0.90 - th)], fill=(80, 76, 70))
    d.polygon([(x + w * 0.62, y + h * 0.90), (x + w * 0.70, y + h * 0.55),
               (x + w * 0.78, y + h * 0.90)], fill=(245, 120, 30))
    d.polygon([(x + w * 0.68, y + h * 0.90), (x + w * 0.72, y + h * 0.68),
               (x + w * 0.76, y + h * 0.90)], fill=(245, 197, 66))
    d.polygon([(x + w * 0.80, y + h * 0.90), (x + w * 0.86, y + h * 0.62),
               (x + w * 0.92, y + h * 0.90)], fill=(245, 120, 30))
    for dx, dy, r in [(-0.05, -0.05, 0.12), (0.12, -0.12, 0.15), (0.28, -0.06, 0.11)]:
        d.ellipse([x + w * (0.55 + dx) - r * w, y + h * (0.30 + dy) - r * h,
                   x + w * (0.55 + dx) + r * w, y + h * (0.30 + dy) + r * h],
                  fill=(120, 116, 108))


def pic_tanker(d, x, y, w, h):
    """Fuel tanker truck with a fireball above it."""
    d.ellipse([x + w * 0.10, y + h * 0.62, x + w * 0.62, y + h * 0.88],
              fill=(180, 180, 175), outline=(40, 40, 40), width=2)
    d.rectangle([x + w * 0.62, y + h * 0.66, x + w * 0.84, y + h * 0.88],
                fill=RED, outline=(40, 40, 40), width=2)
    d.rectangle([x + w * 0.68, y + h * 0.70, x + w * 0.78, y + h * 0.78],
                fill=(200, 230, 245))
    for wx in (0.22, 0.48, 0.72):
        d.ellipse([x + w * wx - 16, y + h * 0.86 - 16, x + w * wx + 16,
                   y + h * 0.86 + 16], fill=(30, 30, 30))
    d.ellipse([x + w * 0.30, y + h * 0.08, x + w * 0.62, y + h * 0.42],
              fill=(245, 150, 40))
    d.ellipse([x + w * 0.38, y + h * 0.16, x + w * 0.54, y + h * 0.34],
              fill=(245, 197, 66))


def pic_eu(d, x, y, w, h):
    """Circle of stars around a euro sign."""
    import math
    cx, cy, r = x + w * 0.5, y + h * 0.52, min(w, h) * 0.34
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=(245, 197, 66))
    d.text((cx - 34, cy - 44), "€", font=font(72, bold=True, serif=False), fill=BLUE)


def pic_migration(d, x, y, w, h):
    """Downward arrow over a small crowd."""
    d.polygon([(x + w * 0.42, y + h * 0.06), (x + w * 0.58, y + h * 0.06),
               (x + w * 0.58, y + h * 0.42), (x + w * 0.72, y + h * 0.42),
               (x + w * 0.50, y + h * 0.66), (x + w * 0.28, y + h * 0.42),
               (x + w * 0.42, y + h * 0.42)], fill=BLUE)
    for i in range(4):
        px = x + w * (0.14 + i * 0.20)
        hy = y + h * 0.74
        d.ellipse([px - 11, hy - 11, px + 11, hy + 11], fill=INK)
        d.rectangle([px - 13, hy + 13, px + 13, y + h * 0.99], fill=INK)


# ---------------------------------------------------------------- panels

PANELS = [
    ("TRADE", "Trump's new tariffs",
     "New duties on China, India and the EU.", pic_tariff),
    ("WAR IN UKRAINE", "Russia strikes Kyiv",
     "Ballistic missiles hit the capital.", pic_missile),
    ("THAILAND", "Bangkok refinery fire",
     "Bangchak shuts every unit after a huge fire.", pic_refinery),
    ("EGYPT", "Tanker fire kills 31+",
     "Blaze near Cairo claims at least 31 lives.", pic_tanker),
    ("EUROPE", "EU's €1.6tn budget",
     "2028–34 plan, plus more funding for Ukraine.", pic_eu),
    ("BRITAIN", "UK migration falls",
     "Net migration at its lowest in nearly 30 years.",
     pic_migration),
]

TICKER = ("ALSO:  Saudi Arabia intercepts two Houthi missiles bound for Riyadh  •  "
          "Kim Jong Un vows more nuclear weapons  •  Ramaphosa wins bid to scrap "
          "impeachment report  •  India marks Constitution Day  •  Sooryavanshi "
          "204 off 53 balls  •  Beaver supermoon  •  USA to host the 2031 "
          "Women's World Cup")


def masthead(d, y=14):
    f = font(62, bold=True)
    t = "THE FRIDAY LEDGER"
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=INK)
    hline(d, 36, W - 36, y + 78, width=3)
    hline(d, 36, W - 36, y + 84, width=1)
    f2 = font(30, bold=True, serif=False)
    t2 = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - f2.getlength(t2)) / 2, y + 94), t2, font=f2, fill=RED)
    f3 = font(19, serif=False)
    t3 = "THE WORLD'S NEWS IN ONE PAGE"
    d.text(((W - f3.getlength(t3)) / 2, y + 132), t3, font=f3, fill=GREY)
    return y + 162


def panel(d, x, y, w, h, kicker, title, body, pic):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    d.rectangle([x, y, x + w, y + 26], fill=INK)
    d.text((x + 10, y + 3), kicker, font=font(17, bold=True, serif=False),
           fill=(255, 255, 255))
    pic_h = int(h * 0.36)
    pic(d, x + 8, y + 34, w - 16, pic_h)
    # Title and body stack dynamically: the body starts below however
    # many lines the title actually wrapped to, so they never overlap.
    tf, bf = font(20, bold=True), font(18)
    tlines = wrap(title, tf, w - 20)
    ty = y + 34 + pic_h + 8
    text_block(d, x + 10, ty, w - 20, tlines, tf, leading=25)
    by = ty + 25 * len(tlines) + 2
    text_block(d, x + 10, by, w - 20, wrap(body, bf, w - 20), bf,
               fill=(40, 40, 40), leading=22)


def ticker(d, y, h=76):
    d.rectangle([36, y, W - 36, y + h], fill=(26, 26, 26))
    lines = wrap(TICKER, font(17, serif=False), W - 72)
    text_block(d, 48, y + 8, W - 72, lines[:3], font(17, serif=False),
               fill=(240, 240, 235), leading=22)


def lead_headline(d, y, size=46):
    f = font(size, bold=True)
    lines = ["STORM STOPS", "THANKSGIVING"]
    for line in lines:
        d.text(((W - f.getlength(line)) / 2, y), line, font=f, fill=INK)
        y += size + 6
    return y


def lead_art(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    pic_storm(d, x, y, w, h)


def lead_caption(d, y):
    f = font(24, bold=True)
    t = "Macy's 100th parade delayed — a first"
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=RED)
    f2 = font(21)
    t2 = "500,000+ without power  •  hundreds of flights cancelled  •  ~80m travelling"
    d.text(((W - f2.getlength(t2)) / 2, y + 34), t2, font=f2, fill=INK)
    return y + 66


# ---------------------------------------------------------------- layouts

def layout_a(d):
    """Classic broadsheet: masthead, date, big lead, 3x2 grid, ticker."""
    y = masthead(d)
    y = lead_headline(d, y + 2, size=50)
    lead_art(d, 36, y + 6, W - 72, 218)
    y = lead_caption(d, y + 6 + 218 + 10)
    gy, gh, gap = y + 8, 178, 12
    pw = (W - 72 - 2 * gap) / 3
    for i, (k, t, b, p) in enumerate(PANELS):
        px = 36 + (i % 3) * (pw + gap)
        py = gy + (i // 3) * (gh + gap)
        panel(d, px, py, pw, gh, k, t, b, p)
    ticker(d, gy + 2 * gh + gap + 10)


def layout_b(d):
    """Photo-dominant (WINNER): thin masthead, one huge storm picture
    with the headline band inside it, all six panels in a 3x2 grid,
    ticker strip at the bottom. Fits 1024x1024 with room to spare."""
    f = font(44, bold=True)
    t = "THE FRIDAY LEDGER"
    d.text(((W - f.getlength(t)) / 2, 16), t, font=f, fill=INK)
    f2 = font(26, bold=True, serif=False)
    t2 = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - f2.getlength(t2)) / 2, 72), t2, font=f2, fill=RED)
    ay, ah = 108, 396
    lead_art(d, 36, ay, W - 72, ah)
    d.rectangle([36, ay + ah - 96, W - 36, ay + ah], fill=(26, 26, 26))
    f3 = font(40, bold=True)
    d.text((56, ay + ah - 88), "STORM STOPS THANKSGIVING", font=f3,
           fill=(255, 255, 255))
    f4 = font(21, serif=False)
    d.text((56, ay + ah - 38),
           "Macy's 100th parade delayed — a first  •  500,000+ without power",
           font=f4, fill=(240, 240, 235))
    gy, gh, gap = 520, 192, 12
    pw = (W - 72 - 2 * gap) / 3
    for i, (k, t, b, p) in enumerate(PANELS):
        px = 36 + (i % 3) * (pw + gap)
        py = gy + (i // 3) * (gh + gap)
        panel(d, px, py, pw, gh, k, t, b, p)
    ticker(d, gy + 2 * gh + gap + 12)


def layout_c(d):
    """Magazine grid: lead panel double-wide, five panels around it."""
    y = masthead(d)
    gap = 12
    cw = (W - 72 - gap) / 2
    ch = 218
    # lead spans full width
    d.rectangle([36, y, W - 36, y + ch], outline=RULE, width=2)
    pic_storm(d, 36, y, 380, ch)
    d.text((436, y + 14), "STORM STOPS", font=font(42, bold=True), fill=INK)
    d.text((436, y + 62), "THANKSGIVING", font=font(42, bold=True), fill=INK)
    text_block(d, 436, y + 122, W - 36 - 436 - 12,
               wrap("Macy's 100th parade delayed — a first. "
                    "500,000+ without power, hundreds of flights "
                    "cancelled, ~80m travelling.", font(20), W - 36 - 436 - 12),
               font(20))
    gy = y + ch + gap
    for i, (k, t, b, p) in enumerate(PANELS):
        px = 36 + (i % 2) * (cw + gap)
        py = gy + (i // 2) * (ch + gap)
        if i == 4:
            py = gy + 2 * (ch + gap)
            px = 36
        panel(d, px, py, cw if i < 4 else W - 72, ch, k, t, b, p)
    ticker(d, gy + 3 * (ch + gap) + 4)


def layout_d(d):
    """Left-rail lead: big lead left, stacked panels right, row below."""
    y = masthead(d)
    lx, lw = 36, 560
    y2 = lead_headline(d, y, size=44)
    lead_art(d, lx, y2 + 4, lw, 300)
    y3 = lead_caption(d, y2 + 4 + 300 + 10)
    rx, rw = lx + lw + 16, W - 36 - (lx + lw + 16)
    ph = 168
    for i, (k, t, b, p) in enumerate(PANELS[:3]):
        panel(d, rx, y + i * (ph + 12), rw, ph, k, t, b, p)
    gy = y3 + 6
    gap = 12
    pw = (W - 72 - 2 * gap) / 3
    for i, (k, t, b, p) in enumerate(PANELS[3:]):
        panel(d, 36 + i * (pw + gap), gy, pw, 200, k, t, b, p)
    ticker(d, gy + 200 + 12)


def layout_e(d):
    """Poster: centred date, one wide band, 2x2 panels, ticker."""
    y = masthead(d)
    f = font(58, bold=True)
    t = "STORM STOPS THANKSGIVING"
    d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=INK)
    lead_art(d, 36, y + 76, W - 72, 250)
    y2 = lead_caption(d, y + 76 + 250 + 10)
    gap = 12
    cw = (W - 72 - gap) / 2
    ch = 210
    for i, (k, t, b, p) in enumerate(PANELS[:4]):
        px = 36 + (i % 2) * (cw + gap)
        py = y2 + (i // 2) * (ch + gap)
        panel(d, px, py, cw, ch, k, t, b, p)
    ticker(d, y2 + 2 * (ch + gap) + 10)


LAYOUTS = {"A": layout_a, "B": layout_b, "C": layout_c, "D": layout_d,
           "E": layout_e}


def main():
    # Default layout B: the tournament winner (photo-dominant broadsheet).
    name = os.environ.get("LAYOUT", "B").upper()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    LAYOUTS[name](d)
    out = os.environ.get("DRAW_OUT", "entry.png")
    img.save(out, optimize=True)
    print(f"layout {name} -> {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()

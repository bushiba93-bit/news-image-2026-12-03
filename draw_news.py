#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news infographic (1024x1024 PNG).

Deterministic: fixed fonts, fixed layout, no randomness, no time, no network.
Run: python3 draw_news.py  -> writes entry.png next to this script.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

# --- palette: newspaper style, restrained ---
PAPER = (247, 243, 232)      # warm off-white
NAVY = (27, 42, 74)          # dark blue
NAVY_LIGHT = (52, 68, 104)
RED = (179, 39, 30)          # news red
GOLD = (232, 196, 104)
INK = (24, 24, 28)
GREY = (96, 96, 100)
CARD = (255, 255, 255)
CARD_LINE = (205, 200, 186)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill, spacing=0):
    """Draw text centred on the canvas; spacing adds px between chars."""
    if spacing:
        text = (" " * spacing).join(list(text))
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return w


# --- hand-drawn pictograms (white on navy disc) ---
def icon_chart(d, cx, cy, s):
    # ascending bars + arrow
    bars = [(-30, 18, -18, 34), (-8, 2, 4, 34), (14, -14, 26, 34)]
    for x0, y0, x1, y1 in bars:
        d.rectangle([cx + x0, cy + y0, cx + x1, cy + y1], fill=(255, 255, 255))
    d.line([(cx - 32, cy + 8), (cx - 12, cy - 10), (cx + 2, cy - 2),
            (cx + 30, cy - 26)], fill=(255, 255, 255), width=5, joint="curve")
    d.polygon([(cx + 30, cy - 26), (cx + 18, cy - 28), (cx + 30, cy - 14)],
              fill=(255, 255, 255))


def icon_train(d, cx, cy, s):
    d.rounded_rectangle([cx - 34, cy - 26, cx + 34, cy + 16], radius=8,
                        outline=(255, 255, 255), width=5)
    for wx in (-22, 0, 22):
        d.rectangle([cx + wx - 8, cy - 18, cx + wx + 8, cy - 2],
                    outline=(255, 255, 255), width=3)
    d.line([(cx - 34, cy + 6), (cx + 34, cy + 6)], fill=(255, 255, 255), width=3)
    for wx in (-18, 18):
        d.ellipse([cx + wx - 7, cy + 12, cx + wx + 7, cy + 26],
                  outline=(255, 255, 255), width=4)
    d.line([(cx - 40, cy + 34), (cx + 40, cy + 34)], fill=(255, 255, 255), width=4)


def icon_camera(d, cx, cy, s):
    d.rectangle([cx - 30, cy - 12, cx + 30, cy + 24], outline=(255, 255, 255), width=5)
    for rx in (-16, 16):
        d.ellipse([cx + rx - 11, cy - 32, cx + rx + 11, cy - 10],
                  outline=(255, 255, 255), width=4)
        d.ellipse([cx + rx - 3, cy - 24, cx + rx + 3, cy - 18],
                  fill=(255, 255, 255))
    d.ellipse([cx - 8, cy - 2, cx + 8, cy + 14], outline=(255, 255, 255), width=4)
    d.line([(cx + 30, cy - 4), (cx + 38, cy - 12)], fill=(255, 255, 255), width=4)


def icon_quake(d, cx, cy, s):
    pts = [(cx - 36, cy + 6), (cx - 24, cy + 6), (cx - 16, cy - 22),
           (cx - 8, cy + 22), (cx, cy - 26), (cx + 8, cy + 18),
           (cx + 16, cy - 14), (cx + 24, cy + 6), (cx + 36, cy + 6)]
    d.line(pts, fill=(255, 255, 255), width=5, joint="curve")
    d.arc([cx - 30, cy + 22, cx + 30, cy + 40], 0, 180, fill=(255, 255, 255), width=3)


def icon_satellite(d, cx, cy, s):
    d.rectangle([cx - 10, cy - 8, cx + 10, cy + 10], fill=(255, 255, 255))
    d.rectangle([cx - 34, cy - 4, cx - 14, cy + 6], outline=(255, 255, 255), width=3)
    d.rectangle([cx + 14, cy - 4, cx + 34, cy + 6], outline=(255, 255, 255), width=3)
    d.line([(cx - 14, cy + 1), (cx - 10, cy + 1)], fill=(255, 255, 255), width=3)
    d.line([(cx + 10, cy + 1), (cx + 14, cy + 1)], fill=(255, 255, 255), width=3)
    d.arc([cx - 38, cy - 34, cx + 38, cy + 38], 200, 340,
          fill=(255, 255, 255), width=3)
    d.ellipse([cx + 26, cy - 34, cx + 32, cy - 28], fill=(255, 255, 255))
    d.line([(cx - 6, cy + 10), (cx - 14, cy + 24)], fill=(255, 255, 255), width=3)
    d.ellipse([cx - 17, cy + 22, cx - 11, cy + 28], outline=(255, 255, 255), width=3)


def icon_branch(d, cx, cy, s):
    d.line([(cx - 30, cy + 28), (cx + 28, cy - 28)], fill=(255, 255, 255), width=5)
    for t in (0.2, 0.45, 0.7):
        lx = cx - 30 + t * 58
        ly = cy + 28 - t * 56
        d.ellipse([lx - 14, ly - 16, lx + 2, ly + 2], fill=(255, 255, 255))
        d.ellipse([lx - 2, ly - 2, lx + 14, ly + 16], fill=(255, 255, 255))


STORIES = [
    ("OBITUARY  ·  BUSINESS", "Warren Buffett dies at 96",
     "Berkshire Hathaway chairman and legendary investor dies aged 96.",
     icon_chart),
    ("ASIA  ·  DIPLOMACY", "Kim Jong Un arrives in Beijing",
     "North Korean leader arrives by armoured train for his first state "
     "visit to China in 15 years.",
     icon_train),
    ("OBITUARY  ·  FILM", "Michael Caine dies at 93",
     "Two-time Oscar winner, star of Alfie and The Dark Knight, dies aged 93.",
     icon_camera),
    ("NATURAL DISASTER", "7.5 quake off Alaska",
     "Magnitude 7.5 quake near the Aleutian Islands triggers a tsunami "
     "warning; a 6.8 quake also hits southern Mexico.",
     icon_quake),
    ("DEFENCE  ·  SPACE", "China tested space weapon",
     "Pentagon confirms China tested an in-orbit space weapon in October, "
     "Reuters reports.",
     icon_satellite),
    ("MIDDLE EAST", "UN: Israel committed war crimes",
     "UN report finds war crimes in Lebanon; Israeli strike kills two "
     "MSF staff at a Gaza clinic.",
     icon_branch),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 152], fill=RED)
    f_date = font(FONT_BOLD, 52)
    draw_centered(d, 18, "Thursday, 3 December 2026", f_date, (255, 255, 255))
    f_sub = font(FONT_BOLD, 25)
    draw_centered(d, 96, "THE WORLD IN ONE DAY", f_sub, GOLD, spacing=1)

    # --- 2 x 3 grid of story cards ---
    f_tag = font(FONT_BOLD, 16)
    f_head = font(FONT_BOLD, 29)
    f_body = font(FONT_REG, 20)
    margin, gap = 24, 16
    cw = (W - 2 * margin - gap) // 2          # 480
    ch = 260
    top, row_gap = 168, 16
    for i, (tag, head, body, icon) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (cw + gap)
        y = top + row * (ch + row_gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=CARD_LINE, width=2)
        d.rectangle([x, y, x + 6, y + ch], fill=RED)   # red spine

        # icon disc
        cx, cy = x + 66, y + 62
        d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=NAVY)
        icon(d, cx, cy, 1)

        # tag + headline (right of the disc)
        tx = x + 132
        d.text((tx, y + 20), tag, font=f_tag, fill=RED)
        head_lines = wrap(d, head, f_head, cw - 132 - 18)
        hy = y + 48
        for line in head_lines:
            d.text((tx, hy), line, font=f_head, fill=INK)
            hy += 36

        # body, full card width below (never overlapping a 3-line headline)
        by = max(y + 150, hy + 10)
        for line in wrap(d, body, f_body, cw - 40):
            d.text((x + 20, by), line, font=f_body, fill=(58, 58, 64))
            by += 27

    # --- footer ---
    f_foot = font(FONT_REG, 17)
    draw_centered(d, 992, "All six stories were reported on Thursday, 3 December 2026.",
                  f_foot, GREY)

    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

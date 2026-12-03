#!/usr/bin/env python3
"""Render the 3 December 2026 world-news summary image (1024x1024 PNG).

Drawn entirely with PIL: every letter is rendered by code, so the text
stays crisp and nothing is hallucinated by an image model.
Stories are the five most consequential items first reported on
3 December 2026, each verified against AP / Reuters / AFP reporting.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

INK = (18, 22, 30)
PAPER = (250, 246, 238)
RED = (178, 34, 34)
NAVY = (24, 48, 96)
TEAL = (14, 110, 110)
GOLD = (176, 124, 18)
PURPLE = (96, 48, 128)
GREY = (90, 92, 98)
RULE = (200, 192, 176)

# (tag, colour, headline, detail, icon)
STORIES = [
    ("UKRAINE WAR", RED,
     "Rubio warns war could spread",
     "US Secretary of State tells NATO ministers in Brussels the war risks spreading; Poland urges shooting down Russian missiles.",
     "globe"),
    ("WASHINGTON", NAVY,
     "Senate passes Epstein files bill",
     "Senate votes unanimously to force release of more Epstein files; bill goes to Trump.",
     "dome"),
    ("TECH", TEAL,
     "Nvidia's Huang grilled by Congress",
     "CEO Jensen Huang faces a public hearing on how advanced AI chips reached China.",
     "chip"),
    ("ASIA", PURPLE,
     "Kim meets Xi in Beijing",
     "Kim Jong Un, on his first state visit, pledges closer ties as Xi promises firm support.",
     "flags"),
    ("DISASTER", GOLD,
     "Nepal flood toll jumps to 5,366",
     "The declaration lets thousands of families claim death certificates and compensation.",
     "mountain"),
]

ALSO_TODAY = ("ALSO TODAY:  Supreme Court weighs assault-rifle bans  •  "
              "Houthi debris injures 4 in Riyadh")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, s, colour):
    """Small flat pictogram, drawn with plain PIL shapes."""
    if kind == "globe":
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=colour, width=5)
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=None)
        d.arc([cx - s, cy - s, cx + s, cy + s], 0, 360, fill=colour, width=4)
        d.line([cx - s, cy, cx + s, cy], fill=colour, width=4)
        d.arc([cx - s * 0.45, cy - s, cx + s * 0.45, cy + s], 0, 360,
              fill=colour, width=4)
    elif kind == "dome":
        d.polygon([(cx - s, cy + s * 0.6), (cx - s, cy),
                   (cx, cy - s), (cx + s, cy), (cx + s, cy + s * 0.6)],
                  outline=colour, width=5)
        d.rectangle([cx - s * 1.15, cy + s * 0.6, cx + s * 1.15, cy + s * 0.8],
                    fill=colour)
        for x in (-0.6, 0, 0.6):
            d.line([cx + x * s, cy + s * 0.1, cx + x * s, cy + s * 0.55],
                   fill=colour, width=5)
    elif kind == "chip":
        d.rectangle([cx - s * 0.7, cy - s * 0.7, cx + s * 0.7, cy + s * 0.7],
                    outline=colour, width=5)
        d.rectangle([cx - s * 0.3, cy - s * 0.3, cx + s * 0.3, cy + s * 0.3],
                    fill=colour)
        for i in (-1, 0, 1):
            d.line([cx + i * s * 0.45, cy - s, cx + i * s * 0.45, cy - s * 0.7],
                   fill=colour, width=4)
            d.line([cx + i * s * 0.45, cy + s * 0.7, cx + i * s * 0.45, cy + s],
                   fill=colour, width=4)
            d.line([cx - s, cy + i * s * 0.45, cx - s * 0.7, cy + i * s * 0.45],
                   fill=colour, width=4)
            d.line([cx + s * 0.7, cy + i * s * 0.45, cx + s, cy + i * s * 0.45],
                   fill=colour, width=4)
    elif kind == "flags":
        d.line([cx - s * 0.7, cy - s, cx - s * 0.7, cy + s], fill=colour, width=5)
        d.polygon([(cx - s * 0.7, cy - s), (cx + s * 0.1, cy - s * 0.6),
                   (cx - s * 0.7, cy - s * 0.2)], fill=colour)
        d.line([cx + s * 0.7, cy - s * 0.4, cx + s * 0.7, cy + s],
               fill=colour, width=5)
        d.polygon([(cx + s * 0.7, cy - s * 0.4), (cx - s * 0.1, cy),
                   (cx + s * 0.7, cy + s * 0.4)], fill=colour)
    elif kind == "mountain":
        d.polygon([(cx - s, cy + s * 0.7), (cx - s * 0.25, cy - s * 0.7),
                   (cx + s * 0.2, cy + s * 0.1), (cx + s * 0.55, cy - s * 0.35),
                   (cx + s, cy + s * 0.7)], outline=colour, width=5)
        d.arc([cx - s, cy + s * 0.35, cx + s, cy + s * 0.9], 180, 360,
              fill=colour, width=4)


def render(path, hero_first=True):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 44  # margin

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=INK)
    d.text((m, 18), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=(255, 255, 255))
    d.text((m, 92), "WORLD NEWS  •  THURSDAY",
           font=font(BOLD, 26), fill=(214, 196, 150))
    d.text((W - m, 92), "5 STORIES",
           font=font(BOLD, 26), fill=(214, 196, 150), anchor="ra")

    # ---- date banner ----
    d.rectangle([0, 148, W, 232], fill=RED)
    d.text((W // 2, 190), "3 DECEMBER 2026",
           font=font(SERIF_B, 62), fill=(255, 255, 255), anchor="mm")

    # ---- hero story (full width) ----
    tag, colour, head, detail, icon = STORIES[0]
    y = 252
    d.rectangle([m, y, W - m, y + 168], outline=RULE, width=2)
    d.rectangle([m, y, m + 8, y + 168], fill=colour)
    draw_icon(d, icon, m + 78, y + 84, 46, colour)
    d.text((m + 140, y + 16), "1  •  " + tag, font=font(BOLD, 25), fill=colour)
    d.text((m + 140, y + 50), head, font=font(BOLD, 40), fill=INK)
    for i, line in enumerate(wrap(d, detail, font(REG, 24), W - 2 * m - 140)):
        d.text((m + 140, y + 102 + i * 31), line, font=font(REG, 24),
               fill=(52, 56, 66))

    # ---- 2 x 2 grid for the other four ----
    cols, rows = 2, 2
    gx, gy = m, 440
    cw = (W - 2 * m - 28) // 2
    ch = 212
    for idx, (tag, colour, head, detail, icon) in enumerate(STORIES[1:]):
        x = gx + (idx % cols) * (cw + 28)
        yy = gy + (idx // cols) * (ch + 24)
        d.rectangle([x, yy, x + cw, yy + ch], outline=RULE, width=2)
        d.rectangle([x, yy, x + cw, yy + 8], fill=colour)
        draw_icon(d, icon, x + 46, yy + 52, 30, colour)
        d.text((x + 88, yy + 32), f"{idx + 2}  •  {tag}",
               font=font(BOLD, 22), fill=colour)
        for i, line in enumerate(wrap(d, head, font(BOLD, 30), cw - 32)):
            d.text((x + 16, yy + 78 + i * 38), line, font=font(BOLD, 30),
                   fill=INK)
        n_head = len(wrap(d, head, font(BOLD, 30), cw - 32))
        for i, line in enumerate(
                wrap(d, detail, font(REG, 19), cw - 32)[:2]):
            d.text((x + 16, yy + 78 + n_head * 38 + 2 + i * 25), line,
                   font=font(REG, 19), fill=(52, 56, 66))

    # ---- also-today strip ----
    sy = 894
    d.rectangle([m, sy, W - m, sy + 40], fill=(232, 226, 212))
    d.text((W // 2, sy + 20), ALSO_TODAY, font=font(BOLD, 17),
           fill=INK, anchor="mm")

    # ---- footer ----
    d.line([m, 952, W - m, 952], fill=RULE, width=2)
    d.text((W // 2, 972),
           "Sources: AP  •  Reuters  •  AFP  •  BBC  —  Events of 3 December 2026",
           font=font(REG, 21), fill=GREY, anchor="ma")
    img.save(path, "PNG", optimize=True)


if __name__ == "__main__":
    import sys
    render(sys.argv[1] if len(sys.argv) > 1 else "entry.png")

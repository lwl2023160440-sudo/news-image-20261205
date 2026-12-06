#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024, PIL only).

Newspaper front page: masthead + date, one lead story with a small
falling-chart illustration, six stories in a two-column grid, one more
story in a bottom strip. All eight stories were first reported on
Saturday 5 December 2026 (Reuters, AP, WSJ, Euronews). Deterministic:
no clock, no randomness, no network -- the same bytes on every run.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (24, 24, 24)
DIM = (88, 82, 70)
RED = (178, 36, 28)
RULE = (198, 190, 170)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def put_lines(draw, text_lines, fnt, x, y, fill, gap=3):
    for line in text_lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y


def centred(draw, text, fnt, y, fill):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="mt")
    return y + fnt.size + 3


def tag(draw, x, y, label, colour):
    pad = 10
    w = int(draw.textlength(label, font=font(SANS_B, 15))) + 2 * pad
    draw.rectangle([x, y, x + w, y + 26], fill=colour)
    draw.text((x + w // 2, y + 4), label, font=font(SANS_B, 15),
              fill=(255, 255, 255), anchor="mt")
    return w


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# Frame
d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

# Masthead and date
y = 36
y = centred(d, "THE WORLD TODAY", font(SERIF_B, 60), y, INK)
y = 112
d.line([60, y, W - 60, y], fill=INK, width=2)
y += 10
y = centred(d, "SATURDAY, 5 DECEMBER 2026", font(SANS_B, 26), y, RED)
y += 38
d.line([60, y, W - 60, y], fill=INK, width=2)
d.line([60, y + 4, W - 60, y + 4], fill=INK, width=1)

# ---- Lead story: Bitcoin ----
y = 202
tag(d, 60, y, "MARKETS", RED)
head = "Bitcoin plunges 13.8% to $41,399"
hl = wrap(d, head, font(SERIF_B, 38), 904)
y = put_lines(d, hl, font(SERIF_B, 38), 60, y + 40, INK, gap=2)
y += 2
deck = "Crypto rout deepens on AI encryption fears; stocks slide with it."
dl = wrap(d, deck, font(SANS, 21), 904)
y = put_lines(d, dl, font(SANS, 21), 60, y, DIM, gap=2)

# Small illustration: a falling market chart in a panel. The area under
# the line is tinted on a separate overlay so the paper colour shows
# through, a dashed line marks the opening price, and the close is
# labelled with its dollar value next to the percentage drop.
top = 356
panel = (233, 229, 215)
d.rectangle([60, top, W - 60, top + 62], fill=panel)
# descending line: open $48,027 -> close $41,399 (-13.8%)
pts = [(90, top + 16), (210, top + 20), (330, top + 18), (450, top + 28),
       (570, top + 30), (690, top + 42), (810, top + 44), (930, top + 50)]
base = top + 52
shade = Image.new("RGB", (W, H), panel)
ImageDraw.Draw(shade).polygon(pts + [(930, base), (90, base)],
                              fill=(233, 176, 166))
img.paste(Image.blend(img, shade, 0.55).crop((60, top, W - 60, top + 62)),
          (60, top))
d = ImageDraw.Draw(img)
# dashed opening-price line across the panel
dash_x = 90
while dash_x < 930:
    d.line([dash_x, pts[0][1], min(dash_x + 14, 930), pts[0][1]],
           fill=DIM, width=1)
    dash_x += 22
# axes
d.line([80, top + 10, 80, base], fill=INK, width=2)
d.line([80, base, W - 80, base], fill=INK, width=2)
d.line(pts, fill=RED, width=4)
for (px, py) in pts:
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED)
d.text((W - 80, top + 14), "$41,399  -13.8%", font=font(SANS_B, 20),
       fill=RED, anchor="rt")
d.line([60, top + 62, W - 60, top + 62], fill=INK, width=2)

# ---- Grid: six stories, 2 columns x 3 rows ----
stories = [
    ("UNITED STATES", (31, 78, 140),
     "Bolton gets six months for classified notes",
     "Ex-national security adviser sentenced; pension stripped."),
    ("UNITED STATES", (0, 110, 110),
     "Trump names Waltz press secretary",
     "UN ambassador moves to the White House briefing room."),
    ("DIPLOMACY", (40, 60, 120),
     "Putin to skip Trump-hosted G20 summit",
     "Lavrov to lead Russia's delegation in Florida instead."),
    ("ECONOMY", (110, 50, 140),
     "US jobs fall short in November",
     "Economy unexpectedly sheds jobs ahead of the Fed meeting."),
    ("UNITED STATES", (120, 70, 40),
     "Courts clear Hasan firing-squad execution",
     "Fort Hood gunman faces first US military execution since 1961."),
    ("UKRAINE", (30, 120, 60),
     "EU: Russian strikes may be war crimes",
     "Attacks on civilians condemned as winter assaults go on."),
]
col_w, row_h = 442, 148
gx, gy = 60, 436
for i, (label, colour, head, deck) in enumerate(stories):
    x0 = gx + (i % 2) * (col_w + 20)
    y0 = gy + (i // 2) * row_h
    tag(d, x0, y0, label, colour)
    hl = wrap(d, head, font(SANS_B, 23), col_w)
    yy = put_lines(d, hl[:2], font(SANS_B, 23), x0, y0 + 34, INK, gap=1)
    dl = wrap(d, deck, font(SANS, 17), col_w)
    put_lines(d, dl[:2], font(SANS, 17), x0, yy + 2, DIM, gap=1)
    if i % 2 == 0:
        d.line([x0 + col_w + 10, y0 + 4, x0 + col_w + 10, y0 + row_h - 12],
               fill=RULE, width=1)
    if i < 4:
        d.line([x0, y0 + row_h - 8, x0 + col_w, y0 + row_h - 8],
               fill=RULE, width=1)

# ---- Bottom strip: Indonesia ----
by = gy + 3 * row_h + 6
d.line([60, by, W - 60, by], fill=INK, width=2)
by += 12
tag(d, 60, by, "INDONESIA", (170, 90, 20))
d.text((252, by - 2), "Papua self-rule riots kill 62",
       font=font(SANS_B, 23), fill=INK)
d.text((252, by + 28), "Unrest over self-rule turns deadly across the region.",
       font=font(SANS, 17), fill=DIM)

# Footer
fy = 962
d.line([60, fy, W - 60, fy], fill=INK, width=1)
d.text((W // 2, fy + 10),
       "All stories first reported on 5 December 2026  \u00b7  Sources: Reuters, AP, WSJ, Euronews",
       font=font(SANS, 15), fill=DIM, anchor="mt")

img.save("entry.png", "PNG")
print("wrote entry.png", img.size)

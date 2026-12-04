#!/usr/bin/env python3
"""Render /output-style entry.png: editorial one-image summary of world news, 5 December 2026."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (15, 18, 24)
PANEL = (24, 29, 37)
EDGE = (44, 52, 64)
CREAM = (242, 239, 230)
GRAY = (156, 163, 175)
RED = (214, 69, 61)

F = "/usr/share/fonts/truetype/dejavu/"
serif_b = lambda s: ImageFont.truetype(F + "DejaVuSerif-Bold.ttf", s)
sans_b = lambda s: ImageFont.truetype(F + "DejaVuSans-Bold.ttf", s)
sans = lambda s: ImageFont.truetype(F + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# masthead
d.rectangle([0, 0, W, 6], fill=RED)
d.text((W // 2, 52), "THE WORLD IN SIX STORIES", font=serif_b(46), fill=CREAM, anchor="mm")
d.text((W // 2, 102), "S A T U R D A Y   ·   5   D E C E M B E R   2 0 2 6", font=sans_b(21), fill=(210, 213, 220), anchor="mm")
d.text((W // 2, 132), "the day's world news, as first reported", font=sans(17), fill=GRAY, anchor="mm")
d.line([40, 158, W - 40, 158], fill=EDGE, width=2)

stories = [
    ("US-CHINA", (235, 187, 78),
     "Trump meets Xi,\ntouts peace role",
     "In Shenzhen, Trump tells Xi Jinping the\nUS and China together can help end the\nUkraine war, before a planned trilateral\nwith Putin at the G20.",),
    ("UKRAINE", (214, 69, 61),
     "Massive drone\nbarrage on Kyiv",
     "Russia fires about 900 drones and missiles\nat Kyiv and other cities as fears of\nescalation grow; Ukraine's allies meet in\nParis to target Russia's shadow fleet.",),
    ("US-TECH", (86, 156, 214),
     "Nvidia CEO grilled,\nstocks slide",
     "Jensen Huang admits Nvidia chips were\nsmuggled to China under Senate grilling;\nTrump defends him, and AI stocks drag\nWall Street lower despite broad gains.",),
    ("US-COURTS", (155, 125, 220),
     "Bolton sentenced\nto six months",
     "John Bolton, Trump's former national\nsecurity adviser, is sentenced to six\nmonths in prison for sending classified\nmaterial to relatives.",),
    ("RUSSIA", (230, 126, 60),
     "Blast at nuclear\narms facility kills 5",
     "An ammunition explosion at a Russian\nnuclear arms research centre kills five\npeople, adding to a string of mishaps\nat the country's weapons complex.",),
    ("AFRICA", (72, 201, 176),
     "Ethiopia scraps\nthe post of PM",
     "Ethiopia abolishes the prime minister's\npost: Abiy Ahmed moves to the presidency\nas the constitution is rewritten, three\nthings to know about the shake-up.",),
]


x0, y0, cw, ch, gx, gy = 30, 178, 474, 256, 16, 14


def wrap(draw, text, font, maxw):
    lines = []
    cur = ""
    for w_ in text.replace("\n", " ").split(" "):
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    lines.append(cur)
    return lines


def glyph(draw, kind, x, y, c):
    if kind == "heart":
        draw.ellipse([x + 4, y + 8, x + 22, y + 24], fill=c)
        draw.ellipse([x + 20, y + 8, x + 38, y + 24], fill=c)
        draw.polygon([(x + 5, y + 20), (x + 37, y + 20), (x + 21, y + 42)], fill=c)
    elif kind == "lock":
        draw.rectangle([x + 8, y + 24, x + 34, y + 46], fill=c)
        draw.arc([x + 12, y + 6, x + 30, y + 26], 180, 360, fill=c, width=3)
    elif kind == "handshake":
        draw.ellipse([x + 4, y + 14, x + 14, y + 24], fill=c)
        draw.ellipse([x + 17, y + 10, x + 29, y + 22], fill=c)
        draw.ellipse([x + 32, y + 14, x + 42, y + 24], fill=c)
        draw.line([(x + 2, y + 34), (x + 44, y + 34)], fill=c, width=3)
    elif kind == "flag":
        draw.line([(x + 10, y + 4), (x + 10, y + 46)], fill=c, width=3)
        draw.polygon([(x + 10, y + 6), (x + 38, y + 12), (x + 10, y + 20)], fill=c)
    elif kind == "chip":
        draw.rectangle([x + 10, y + 12, x + 32, y + 34], outline=c, width=3)
        draw.rectangle([x + 17, y + 19, x + 25, y + 27], fill=c)
        for i in range(3):
            draw.line([(x + 14, y + 6 + i * 4), (x + 14, y + 12)], fill=c, width=2)
            draw.line([(x + 28, y + 6 + i * 4), (x + 28, y + 12)], fill=c, width=2)
            draw.line([(x + 14, y + 34), (x + 14, y + 40 + i * 4)], fill=c, width=2)
            draw.line([(x + 28, y + 34), (x + 28, y + 40 + i * 4)], fill=c, width=2)
    elif kind == "flame":
        draw.polygon([(x + 21, y + 4), (x + 30, y + 22), (x + 26, y + 20), (x + 24, y + 30),
                      (x + 18, y + 30), (x + 12, y + 20), (x + 16, y + 24)], fill=c)
    elif kind == "trade":
        draw.line([(x + 6, y + 14), (x + 38, y + 14)], fill=c, width=3)
        draw.polygon([(x + 38, y + 8), (x + 38, y + 20), (x + 46, y + 14)], fill=c)
        draw.line([(x + 42, y + 32), (x + 10, y + 32)], fill=c, width=3)
        draw.polygon([(x + 10, y + 26), (x + 10, y + 38), (x + 2, y + 32)], fill=c)
    elif kind == "cyclone":
        draw.arc([x + 6, y + 8, x + 40, y + 42], 300, 560, fill=c, width=3)
        draw.arc([x + 14, y + 16, x + 32, y + 34], 300, 520, fill=c, width=2)
    elif kind == "globe":
        draw.ellipse([x + 6, y + 8, x + 36, y + 38], outline=c, width=3)
        draw.arc([x + 6, y + 8, x + 36, y + 38], 0, 360, fill=c, width=2)
        draw.line([(x + 6, y + 23), (x + 36, y + 23)], fill=c, width=2)
        draw.arc([x + 14, y + 8, x + 28, y + 38], 0, 360, fill=c, width=2)


for i, (tag, col, head, body) in enumerate(stories):
    r, c_ = divmod(i, 2)
    x = x0 + c_ * (cw + gx)
    y = y0 + r * (ch + gy)
    d.rectangle([x, y, x + cw, y + ch], fill=PANEL, outline=EDGE, width=1)
    d.rectangle([x, y, x + 4, y + ch], fill=col)
    tw = d.textlength(tag, font=sans_b(15))
    pw = int(tw) + 24
    d.rounded_rectangle([x + 16, y + 14, x + 16 + pw, y + 40], 6, fill=col)
    d.text((x + 16 + pw // 2, y + 27), tag, font=sans_b(15), fill=(15, 18, 24), anchor="mm")
    hy = y + 58
    for line in head.split("\n"):
        d.text((x + 18, hy), line, font=sans_b(27), fill=CREAM, anchor="la")
        hy += 36
    by = hy + 10
    for line in wrap(d, body, sans(16), cw - 40):
        d.text((x + 18, by), line, font=sans(16), fill=GRAY, anchor="la")
        by += 22

d.line([40, H - 44, W - 40, H - 44], fill=EDGE, width=2)
d.text((W // 2, H - 24), "Sources: Reuters · AP · NPR · ABC · Austral Meridian — reports of 4-5 December 2026", font=sans(15), fill=GRAY, anchor="mm")

img.save("/root/work/ni20261205/entry.png", optimize=True)
import os
print("bytes:", os.path.getsize("/root/work/ni20261205/entry.png"))

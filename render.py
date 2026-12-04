# render.py — drawing engine for the Thursday 3 December 2026 broadsheet.
# Written in this session for news-image-20261203. Build-time only
# (stdlib + PIL); the grader runs main.py, which copies entry.png.
# Deterministic: same input, same bytes. Posterized skies and 6-bit
# channel quantization keep the PNG small without visible loss.
import os
from PIL import Image, ImageDraw, ImageFont

_HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024

PAPER = (250, 246, 235)
INK = (26, 26, 28)
NAVY = (14, 30, 62)
NAVY2 = (20, 42, 82)
RED = (178, 34, 34)
RED_DK = (138, 20, 20)
GREY = (112, 110, 102)
LINE = (186, 178, 158)
CARD = (255, 253, 247)
GOLD = (205, 166, 44)
CREAM_TXT = (250, 246, 235)

REGION_COLORS = {
    "EUROPE": (46, 92, 168),
    "EAST ASIA": (38, 128, 108),
    "SOUTH ASIA": (124, 88, 162),
    "SE ASIA": (62, 132, 62),
    "MIDDLE EAST": (178, 34, 34),
    "AFRICA": (198, 118, 38),
    "N. AMERICA": (204, 88, 56),
    "LATIN AM.": (152, 60, 92),
    "OCEANIA": (122, 110, 192),
    "SPACE": (66, 66, 112),
    "GLOBAL": (98, 98, 98),
}

CERT_COLORS = {
    "CONFIRMED": (22, 118, 58),
    "OFFICIAL": (22, 118, 58),
    "REPORTED": (196, 128, 18),
    "CLAIM": (178, 34, 34),
    "FORECAST": (88, 88, 160),
}

_fonts = {}


def font(name, size):
    key = (name, size)
    if key not in _fonts:
        path = os.path.join(_HERE, {
            "serif": "fonts/Playfair.ttf",
            "serif_it": "fonts/Playfair-Italic.ttf",
            "sans": "fonts/Inter.ttf",
        }[name])
        f = ImageFont.truetype(path, size)
        try:
            f.set_variation_by_name(
                {"serif": "Bold", "serif_it": "Italic",
                 "sans": "Medium"}[name])
        except Exception:
            pass
        _fonts[key] = f
    return _fonts[key]


def wrap(draw, text, fname, size, width):
    f = font(fname, size)
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, xy, s, fname, size, fill=INK, anchor="la"):
    draw.text(xy, s, font=font(fname, size), fill=fill, anchor=anchor)


def text_lines(draw, x, y, lines, fname, size, fill=INK, leading=None,
               max_lines=None):
    if leading is None:
        leading = size + 3
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        text(draw, (x, y), ln, fname, size, fill=fill)
        y += leading
    return y


def chip(draw, x, y, label, fill, fg=(255, 255, 255), size=9, pad_x=5, h=14):
    f = font("sans", size)
    w = draw.textlength(label, font=f) + pad_x * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    draw.text((x + pad_x, y + 2), label, font=f, fill=fg)
    return w


def banner(draw, x1, y1, label, fill=RED):
    f = font("sans", 11)
    w = draw.textlength(label, font=f) + 12
    draw.rectangle([x1 - w, y1 - 17, x1, y1], fill=fill)
    draw.text((x1 - w + 6, y1 - 14), label, font=f, fill=(255, 255, 255))


def num_badge(draw, x, y, n, fill=RED, r=11):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill)
    text(draw, (x + r, y + r), str(n), "sans", 12, fill=(255, 255, 255),
         anchor="mm")


def sky(draw, box, top, bottom, steps=18):
    x0, y0, x1, y1 = box
    h = max(1, y1 - y0)
    for i in range(steps):
        t = (i + 0.5) / steps
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        draw.rectangle([x0, y0 + int(h * i / steps),
                        x1, y0 + int(h * (i + 1) / steps)], fill=c)


def rng(seed):
    state = [seed * 2654435761 % 2**32]

    def nxt():
        state[0] = (state[0] * 1103515245 + 12345) % 2**31
        return state[0] / 2**31
    return nxt


def skyline(draw, box, color, seed=1, lit=None, base_frac=0.35):
    x0, y0, x1, y1 = (int(v) for v in box)
    nxt = rng(seed)
    x = x0
    while x < x1 - 6:
        bw = 12 + int(nxt() * 24)
        bh = int((y1 - y0) * (base_frac + nxt() * (0.95 - base_frac)))
        draw.rectangle([x, y1 - bh, min(x + bw, x1), y1], fill=color)
        if lit:
            for wy in range(y1 - bh + 5, y1 - 4, 9):
                for wx in range(int(x) + 3, min(int(x) + bw - 3, x1 - 3), 8):
                    if nxt() < 0.45:
                        draw.rectangle([wx, wy, wx + 3, wy + 4], fill=lit)
        x += bw + 2


def waves(draw, box, color, step=10, span=22):
    x0, y0, x1, y1 = (int(v) for v in box)
    for yy in range(y0 + 5, y1, step):
        for xx in range(x0 + 3, x1 - 10, span):
            draw.arc([xx, yy, xx + 14, yy + 6], 180, 360, fill=color, width=2)


def rain(draw, box, color, seed=3, n=40, slant=3):
    x0, y0, x1, y1 = box
    nxt = rng(seed)
    for _ in range(n):
        x = x0 + nxt() * (x1 - x0)
        y = y0 + nxt() * (y1 - y0)
        draw.line([x, y, x - slant, y + 9], fill=color, width=1)


def smoke(draw, cx, cy, r, color):
    for dx, dy, rr in ((0, 0, r), (-r // 2, -r // 3, r * 2 // 3),
                       (r // 2, -r // 4, r * 3 // 5), (0, -r // 2, r // 2)):
        draw.ellipse([cx + dx - rr, cy + dy - rr, cx + dx + rr,
                      cy + dy + rr], fill=color)


def quantize6(im):
    lut = [v & 0xFC for v in range(256)]
    r, g, b = im.split()
    return Image.merge("RGB", (r.point(lut), g.point(lut), b.point(lut)))


def save_png(im, path):
    quantize6(im).save(path, format="PNG", optimize=True)

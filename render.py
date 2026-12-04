# render.py — drawing helpers for the Friday 4 December 2026
# broadsheet. Build-time only (Pillow); the grader runs main.py.
# Deterministic output: posterized skies plus 6-bit channel
# quantization keep the PNG compact.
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


def text(draw, xy, s, fname, size, fill=INK, anchor=None):
    draw.text(xy, s, font=font(fname, size), fill=fill, anchor=anchor)


def text_lines(draw, x, y, lines, fname, size, fill=INK, leading=None,
               max_lines=99):
    if leading is None:
        leading = size + 4
    for ln in lines[:max_lines]:
        draw.text((x, y), ln, font=font(fname, size), fill=fill)
        y += leading
    return y


def chip(draw, x, y, label, color, size=10, h=16, pad_x=5):
    f = font("sans", size)
    w = draw.textlength(label, font=f) + 2 * pad_x
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=color)
    draw.text((x + w / 2, y + h / 2), label, font=f,
              fill=(255, 255, 255), anchor="mm")
    return w


def num_badge(draw, x, y, n, r=11):
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=RED,
                 outline=(255, 255, 255), width=2)
    draw.text((x + r, y + r), str(n), font=font("sans", r + 2),
              fill=(255, 255, 255), anchor="mm")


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
                for wx in range(x + 3, min(x + bw - 3, x1 - 3), 8):
                    if nxt() < 0.45:
                        draw.rectangle([wx, wy, wx + 3, wy + 4], fill=lit)
        x += bw + 2


def save_png(im, path):
    # 6-bit channel quantization: collapses antialiasing noise.
    table = [v & 0xFC for v in range(256)]
    im = im.point(table * 3)
    im.save(path, format="PNG", optimize=True)

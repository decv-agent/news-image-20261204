# page.py — composes the Friday 4 December 2026 broadsheet.
# 1024x1024: masthead, stat rail, UTC timeline, three heroes,
# ten medium stories, a world map with 13 pins, 23 briefs and a
# DATE CHECK box. Story data lives in stories.py.
import render as R
import scenes
import stories as S
from PIL import Image, ImageDraw

W = H = 1024
M = 16
CW = W - 2 * M


def card(d, box, fill=R.CARD, outline=R.LINE):
    d.rounded_rectangle(box, radius=6, fill=fill, outline=outline,
                        width=1)


def masthead(d, y):
    d.rectangle([0, 0, W, 86], fill=R.NAVY)
    R.text(d, (W / 2, 24), "THE WORLD IN ONE DAY", "serif", 44,
           fill=R.CREAM_TXT, anchor="mt")
    R.text(d, (W / 2, 70), S.KICKER, "serif_it", 13.5, fill=(215, 222, 240),
           anchor="mm")
    y = 92
    R.text(d, (M, y), "Friday 4 December 2026", "sans", 15, fill=R.INK)
    R.text(d, (W - M, y), "36 stories  ·  13 drawn  ·  cutoff 21:30 UTC",
           "sans", 13, fill=R.GREY, anchor="ra")
    y += 22
    d.line([M, y, W - M, y], fill=R.RED, width=2)
    return y + 4


def stat_rail(d, y):
    x = M
    cell = CW / len(S.STATS)
    for big, small in S.STATS:
        R.text(d, (x + cell / 2, y + 2), big, "serif", 27, fill=R.RED,
               anchor="mt")
        lines = R.wrap(d, small, "sans", 8, cell - 6)
        ly = y + 36
        for ln in lines[:2]:
            R.text(d, (x + cell / 2, ly), ln, "sans", 8, fill=R.GREY,
                   anchor="mt")
            ly += 9.5
        x += cell
    y += 58
    d.line([M, y, W - M, y], fill=R.LINE, width=1)
    return y + 6


def timeline(d, y):
    R.text(d, (M, y), "FRIDAY, HOUR BY HOUR (UTC)", "sans", 10.5,
           fill=R.RED_DK)
    y += 16
    n = len(S.TIMELINE)
    cell = CW / n
    for i, (t, label) in enumerate(S.TIMELINE):
        x = M + i * cell
        R.text(d, (x + 2, y), t, "sans", 11.5, fill=R.NAVY2)
        lines = R.wrap(d, label, "sans", 8, cell - 6)
        ly = y + 14
        for ln in lines[:3]:
            R.text(d, (x + 2, ly), ln, "sans", 8, fill=R.GREY)
            ly += 9.5
        if i:
            d.line([x - 3, y + 2, x - 3, y + 40], fill=R.LINE, width=1)
    y += 40
    d.line([M, y, W - M, y], fill=R.LINE, width=1)
    return y + 6


def story_card(d, box, s, hero=False):
    card(d, box)
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    pad = 8 if hero else 6
    ix0, iy0, ix1 = x0 + pad, y0 + pad, x1 - pad
    art_h = int(h * (0.38 if hero else 0.34))
    art = (ix0, iy0, ix1, iy0 + art_h)
    scenes.SCENES[s["scene"]](d, art)
    d.rectangle(art, outline=(0, 0, 0), width=1)
    R.num_badge(d, ix0 + 4, iy0 + 4, s["n"], r=11 if hero else 9)
    if s.get("banner"):
        bh = 16 if hero else 12
        d.rectangle([ix0, iy0 + art_h - bh, ix1, iy0 + art_h],
                    fill=R.NAVY)
        R.text(d, ((ix0 + ix1) / 2, iy0 + art_h - bh / 2), s["banner"],
               "sans", 10 if hero else 7.5, fill=R.CREAM_TXT, anchor="mm")
    y = iy0 + art_h + 5
    col = R.REGION_COLORS[s["region"]]
    loc = s.get("place", s["region"])
    R.text(d, (ix0, y), loc, "sans", 9 if hero else 7.5, fill=col)
    tw = d.textlength(loc, font=R.font("sans", 9 if hero else 7.5))
    if s.get("cert"):
        R.chip(d, ix0 + tw + 8, y - 1, s["cert"],
               R.CERT_COLORS[s["cert"]], size=8.5 if hero else 7,
               h=15 if hero else 12)
    y += 15 if hero else 12
    hs = 21 if hero else 14.5
    lines = R.wrap(d, s["headline"], "serif", hs, ix1 - ix0)
    y = R.text_lines(d, ix0, y, lines, "serif", hs, fill=R.INK,
                     leading=hs + 3, max_lines=2)
    ds = 11 if hero else 8
    lines = R.wrap(d, s["dek"], "sans", ds, ix1 - ix0)
    y = R.text_lines(d, ix0, y + 2, lines, "sans", ds, fill=R.GREY,
                     leading=ds + 3, max_lines=3 if hero else 2)
    if hero and s.get("why"):
        y += 4
        lines = R.wrap(d, s["why"], "sans", 10, ix1 - ix0)
        y = R.text_lines(d, ix0, y, lines, "sans", 10, fill=R.INK,
                         leading=13, max_lines=2)
    if s.get("src"):
        R.text(d, (ix0, y + 3), s["src"], "sans",
               7.5 if hero else 6.5, fill=R.GREY)


def heroes(d, y, h):
    gap = 8
    w = (CW - 2 * gap) / 3
    for i, s in enumerate(S.HEROES):
        x = M + i * (w + gap)
        story_card(d, (x, y, x + w, y + h), s, hero=True)
    return y + h + 8


def mediums(d, y, h):
    gap = 7
    w = (CW - 4 * gap) / 5
    rh = (h - gap) / 2
    for i, s in enumerate(S.MEDIUMS):
        r, c = divmod(i, 5)
        x = M + c * (w + gap)
        yy = y + r * (rh + gap)
        story_card(d, (x, yy, x + w, yy + rh), s, hero=False)
    return y + h + 8


# coarse continent silhouettes in lon/lat, drawn as polygons
CONTINENTS = [
    [(-168, 66), (-140, 70), (-110, 68), (-85, 69), (-75, 62),
     (-65, 50), (-70, 42), (-75, 35), (-80, 26), (-90, 20),
     (-105, 20), (-115, 30), (-125, 40), (-130, 55), (-155, 60)],
    [(-78, 8), (-70, 11), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
     (-50, -30), (-58, -39), (-70, -52), (-74, -50), (-72, -38),
     (-70, -20), (-75, -10), (-80, 0)],
    [(-10, 36), (0, 46), (-5, 50), (5, 53), (10, 57), (18, 56),
     (24, 58), (30, 60), (28, 71), (45, 68), (60, 69), (80, 73),
     (110, 74), (140, 72), (170, 66), (178, 65), (160, 55),
     (142, 50), (135, 35), (122, 30), (110, 20), (100, 8),
     (97, 16), (88, 22), (80, 13), (72, 20), (61, 25), (50, 26),
     (44, 29), (36, 36), (28, 41), (15, 38), (0, 36)],
    [(-17, 15), (-10, 31), (10, 34), (32, 31), (43, 12), (51, 12),
     (40, -5), (40, -18), (32, -28), (18, -34), (12, -18), (9, -1),
     (-8, 4), (-13, 8)],
    [(113, -22), (114, -34), (124, -33), (137, -35), (147, -38),
     (150, -37), (153, -27), (146, -19), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17)],
]


def world_map(d, box):
    card(d, box)
    x0, y0, x1, y1 = box
    pad = 8
    mx0, my0, mx1, my1 = x0 + pad, y0 + 22, x1 - pad, y1 - pad
    R.text(d, (mx0, y0 + 5), "WHERE IT HAPPENED — 13 PINS, STORIES 1-13",
           "sans", 10, fill=R.RED_DK)
    d.rectangle([mx0, my0, mx1, my1], fill=(226, 233, 240))

    def px(lon, lat):
        return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
                my0 + (80 - lat) / 140 * (my1 - my0))

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly],
                  fill=(190, 205, 175), outline=(140, 155, 125))
    for n, lon, lat in S.PINS:
        cx, cy = px(lon, lat)
        r = 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=R.RED,
                   outline=(255, 255, 255), width=1)
        R.text(d, (cx, cy), str(n), "sans", 9.5,
               fill=(255, 255, 255), anchor="mm")


def briefs(d, box):
    card(d, box)
    x0, y0, x1, y1 = box
    pad = 8
    R.text(d, (x0 + pad, y0 + 5), "ALSO ON FRIDAY 4 DECEMBER", "sans",
           10.5, fill=R.RED_DK)
    colw = (x1 - x0 - 2 * pad - 8) / 2
    per = (len(S.BRIEFS) + 1) // 2
    for ci in range(2):
        x = x0 + pad + ci * (colw + 8)
        y = y0 + 22
        for n, txt in S.BRIEFS[ci * per:(ci + 1) * per]:
            R.text(d, (x, y), f"{n}.", "sans", 7.5, fill=R.RED_DK)
            lines = R.wrap(d, txt, "sans", 7.5, colw - 22)
            y = R.text_lines(d, x + 20, y, lines, "sans", 7.5,
                             fill=R.INK, leading=9, max_lines=2)
            y += 1.5


def date_check(d, box):
    card(d, box, fill=(253, 240, 240), outline=(220, 170, 170))
    x0, y0, x1, y1 = box
    pad = 8
    R.text(d, (x0 + pad, y0 + 5), "DATE CHECK — THESE ARE NOT 4 DECEMBER",
           "sans", 10.5, fill=R.RED_DK)
    y = y0 + 22
    items = [t.strip() for t in S.DATE_CHECK.split(" X ") if t.strip()]
    items = [t[2:] if t.startswith("X ") else t for t in items]
    for txt in items:
        R.text(d, (x0 + pad, y), "x", "sans", 8, fill=R.RED_DK)
        lines = R.wrap(d, txt, "sans", 7.5, x1 - x0 - 2 * pad - 12)
        y = R.text_lines(d, x0 + pad + 11, y, lines, "sans", 7.5,
                         fill=R.INK, leading=9.5, max_lines=1)
        y += 1


def main():
    im = Image.new("RGB", (W, H), R.PAPER)
    d = ImageDraw.Draw(im)
    y = masthead(d, 0)
    y = stat_rail(d, y)
    y = timeline(d, y)
    y = heroes(d, y, 252)
    y = mediums(d, y, 240)
    band_h = 1004 - y
    map_w = 330
    world_map(d, (M, y, M + map_w, y + 132))
    date_check(d, (M, y + 138, M + map_w, 1004))
    briefs(d, (M + map_w + 8, y, W - M, 1004))
    R.text(d, (W / 2, 1012),
           "Compiled from wire reports dated Friday 4 December 2026, "
           "cutoff 21:30 UTC. Figures as reported at cutoff.",
           "sans", 9, fill=R.GREY, anchor="mt")
    R.save_png(im, "entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()

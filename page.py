# page.py — layout for the Thursday 3 December 2026 broadsheet.
# Masthead, stat rail, UTC timeline, 3 hero + 10 medium drawn-scene
# cards, world map with pins, numbered briefs, DATE CHECK box.
# Rendered at 2x and downscaled for clean type, then quantized.
from PIL import Image, ImageDraw
import render as R
from scenes import SCENES
import stories as S

SS = 2  # supersample factor


def card(d, x, y, w, h, st, big=False):
    s = SS
    d.rectangle([x, y, x + w, y + h], fill=R.CARD, outline=R.LINE, width=2 * s)
    art_h = int(h * (0.30 if big else 0.24))
    SCENES[st["scene"]](d, [x + 3 * s, y + 3 * s, x + w - 3 * s, y + art_h])
    R.num_badge(d, x + 8 * s, y + 8 * s, st["n"], r=(13 if big else 11) * s)
    # banner (scaled inline; render.banner is 1x)
    bf = R.font("sans", 11 * s)
    bw = d.textlength(st["banner"], font=bf) + 12 * s
    d.rectangle([x + w - 3 * s - bw, y + art_h - 17 * s, x + w - 3 * s,
                 y + art_h], fill=R.RED)
    d.text((x + w - 3 * s - bw + 6 * s, y + art_h - 14 * s), st["banner"],
           font=bf, fill=(255, 255, 255))
    ty = y + art_h + (10 if big else 7) * s
    region_col = R.REGION_COLORS.get(st["region"], R.GREY)
    R.text(d, (x + 10 * s, ty), "%s · %s" % (st["region"],
           st["field"].upper()), "sans", (12 if big else 10) * s,
           fill=region_col)
    ty += (18 if big else 15) * s
    hs = (24 if big else 16) * s
    lines = R.wrap(d, st["headline"], "serif", hs, w - 20 * s)
    ty = R.text_lines(d, x + 10 * s, ty, lines, "serif", hs,
                      leading=hs + 4 * s, max_lines=2)
    ty += 3 * s
    ds = (12.5 if big else 10) * s
    dlines = R.wrap(d, st["dek"], "sans", ds, w - 20 * s)
    ty = R.text_lines(d, x + 10 * s, ty, dlines, "sans", ds,
                      fill=(52, 50, 48), leading=ds + 3.5 * s, max_lines=3)
    if big and st.get("why"):
        ty += 1 * s
        wlines = R.wrap(d, st["why"], "sans", 11 * s, w - 20 * s)
        ty = R.text_lines(d, x + 10 * s, ty, wlines, "sans", 11 * s,
                          fill=R.GREY, leading=14 * s, max_lines=1)
    fy = y + h - 21 * s
    R.text(d, (x + 10 * s, fy + 2 * s), st["src"], "sans",
           (10 if big else 8.5) * s, fill=R.GREY)
    label = st["cert"]
    cw = d.textlength(label, font=R.font("sans", 10 * s)) + 12 * s
    R.chip(d, x + w - cw - 8 * s, fy, label,
           R.CERT_COLORS.get(label, R.GREY), size=10 * s, h=16 * s,
           pad_x=5 * s)


# coarse continent outlines (lon, lat), equirectangular
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-78, 58), (-65, 50), (-55, 47), (-65, 44), (-70, 42),
     (-74, 39), (-76, 35), (-81, 31), (-81, 26), (-84, 30), (-89, 29),
     (-94, 29), (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21),
     (-88, 16), (-83, 9), (-79, 9), (-83, 15), (-92, 15), (-97, 16),
     (-102, 18), (-105, 20), (-110, 24), (-114, 29), (-117, 33),
     (-122, 37), (-124, 42), (-124, 47), (-130, 54), (-140, 60),
     (-152, 60), (-162, 61)],
    [(-79, 9), (-72, 12), (-64, 10), (-55, 6), (-50, 0), (-44, -3),
     (-35, -8), (-39, -13), (-40, -21), (-48, -26), (-52, -33), (-58, -39),
     (-65, -41), (-65, -45), (-67, -50), (-69, -54), (-71, -54), (-74, -50),
     (-73, -44), (-73, -37), (-71, -30), (-70, -20), (-75, -15), (-79, -8),
     (-81, -4), (-80, 1), (-77, 4)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (32, 31),
     (35, 28), (39, 21), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2),
     (40, -10), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32),
     (14, -22), (12, -15), (9, -1), (9, 4), (-8, 5), (-13, 8)],
    [(-9, 43), (-2, 49), (0, 51), (5, 53), (8, 55), (8, 57), (12, 56),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (28, 66), (32, 70),
     (45, 68), (60, 69), (75, 72), (90, 75), (105, 77), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (158, 52), (142, 50),
     (140, 42), (135, 35), (129, 33), (122, 31), (120, 25), (110, 20),
     (108, 12), (103, 2), (100, 6), (98, 10), (92, 16), (88, 22), (80, 13),
     (77, 8), (72, 20), (66, 25), (57, 26), (50, 29), (48, 30), (44, 29),
     (42, 20), (39, 21), (35, 28), (34, 31), (36, 36), (30, 36), (27, 37),
     (23, 36), (19, 40), (12, 44), (8, 44), (3, 43), (-2, 37), (-9, 37),
     (-9, 43)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33), (130, -32),
     (136, -35), (140, -38), (145, -38), (150, -37), (153, -30), (153, -25),
     (150, -22), (146, -19), (142, -11), (142, -17), (136, -15), (132, -11),
     (126, -14), (122, -17), (117, -20)],
    [(-45, 60), (-40, 63), (-32, 68), (-22, 70), (-20, 76), (-25, 80),
     (-40, 80), (-55, 76), (-58, 70), (-53, 64)],
]


def world_map(d, x, y, w, h, pins):
    d.rectangle([x, y, x + w, y + h], fill=(24, 44, 74))
    mx0, my0 = x + 8, y + 8
    mw, mh = w - 16, h - 16

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw,
                my0 + (84 - lat) / 144 * mh)
    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(196, 178, 140))
    for n, lon, lat in pins:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=R.RED,
                  outline=(255, 255, 255), width=1)
        R.text(d, (px, py), str(n), "sans", 9, fill=(255, 255, 255),
               anchor="mm")


def build():
    im = Image.new("RGB", (R.W * SS, R.H * SS), R.PAPER)
    d = ImageDraw.Draw(im)
    d.scale = SS

    def X(v):
        return v * SS

    # ---- masthead ----
    d.rectangle([0, 0, X(1024), X(112)], fill=R.NAVY)
    R.text(d, (X(14), X(8)), "THE WORLD IN ONE DAY", "sans", 13 * SS,
           fill=R.GOLD)
    R.text(d, (X(1010), X(8)), "13 STORIES DRAWN · SOURCES ON EVERY STORY",
           "sans", 11 * SS, fill=R.CREAM_TXT, anchor="ra")
    R.text(d, (X(1010), X(24)), "ALL TIMES UTC", "sans", 11 * SS,
           fill=R.CREAM_TXT, anchor="ra")
    R.text(d, (X(14), X(22)), "Friday 4 December 2026", "serif", 56 * SS,
           fill=R.CREAM_TXT)
    R.text(d, (X(14), X(86)), S.KICKER, "serif_it", 15 * SS,
           fill=(226, 220, 200))

    # ---- stat rail ----
    d.rectangle([0, X(112), X(1024), X(154)], fill=R.NAVY2)
    d.rectangle([0, X(112), X(1024), X(115)], fill=R.RED)
    R.text(d, (X(14), X(120)), "FRIDAY", "sans", 12 * SS, fill=R.GOLD)
    R.text(d, (X(14), X(134)), "IN NUMBERS", "sans", 12 * SS, fill=R.GOLD)
    sx = 118
    for big, small in S.STATS:
        R.text(d, (X(sx), X(117)), big, "serif", 21 * SS, fill=R.CREAM_TXT)
        for i, ln in enumerate(small.split("\n")):
            R.text(d, (X(sx), X(141 + i * 8)), ln, "sans", 8.5 * SS,
                   fill=(200, 206, 224))
        sx += 152
        if sx < 1020:
            d.line([X(sx - 12), X(120), X(sx - 12), X(148)],
                   fill=(70, 92, 140), width=SS)

    # ---- timeline ----
    d.rectangle([0, X(154), X(1024), X(176)], fill=(240, 234, 218))
    tx = 14
    for label, txt in S.TIMELINE:
        R.text(d, (X(tx), X(158)), label, "sans", 10 * SS, fill=R.RED_DK)
        lw = d.textlength(label + " ", font=R.font("sans", 10 * SS))
        R.text(d, (X(tx) + lw, X(158)), txt, "sans", 10 * SS, fill=R.INK)
        tx += (lw + d.textlength(txt, font=R.font("sans", 10 * SS))) / SS + 16

    # ---- heroes ----
    hy, hh = 180, 240
    hw = (1024 - 28 - 16) // 3
    for i, st in enumerate(S.HEROES):
        card(d, X(14 + i * (hw + 8)), X(hy), X(hw), X(hh), st, big=True)

    # ---- mediums: two rows of five ----
    my, mh = 426, 158
    mw = (1024 - 28 - 32) // 5
    for i, st in enumerate(S.MEDIUMS):
        row, col = divmod(i, 5)
        card(d, X(14 + col * (mw + 8)), X(my + row * (mh + 6)), X(mw),
             X(mh), st, big=False)

    # ---- map + briefs ----
    by = 752
    R.text(d, (X(14), X(by)), "THE DAY ON THE MAP", "sans", 12 * SS,
           fill=R.NAVY)
    R.text(d, (X(14), X(by + 14)), "13 PINS · STORIES 1-13", "sans",
           9.5 * SS, fill=R.GREY)
    world_map(d, X(14), X(by + 28), X(280), X(140), S.PINS)
    _mn = R.wrap(d, S.MAP_NOTE, "sans", 9.5 * SS, X(296))
    R.text_lines(d, X(14), X(by + 172), _mn, "sans", 9.5 * SS, fill=R.GREY,
                 leading=11.5 * SS, max_lines=2)

    R.text(d, (X(308), X(by)), "ALSO ON FRIDAY 4 DECEMBER", "sans", 12 * SS,
           fill=R.NAVY)
    R.text(d, (X(1010), X(by)), "%d MORE STORIES" % len(S.BRIEFS), "sans",
           9.5 * SS, fill=R.GREY, anchor="ra")
    cols = [S.BRIEFS[:8], S.BRIEFS[8:16], S.BRIEFS[16:]]
    for ci, col in enumerate(cols):
        cx = 308 + ci * 238
        cy = by + 20
        for n, txt in col:
            R.text(d, (X(cx), X(cy)), str(n), "sans", 9.5 * SS, fill=R.RED)
            lines = R.wrap(d, txt, "sans", 8.5 * SS, X(208))
            cy2 = R.text_lines(d, X(cx + 20), X(cy), lines, "sans", 8.5 * SS,
                               leading=9.5 * SS, max_lines=2)
            cy = cy2 / SS + 1

    # ---- date check ----
    dy = 938
    d.rectangle([X(14), X(dy), X(1010), X(dy + 44)], outline=R.RED, width=2 * SS)
    R.text(d, (X(22), X(dy + 5)), "DATE CHECK — THESE ARE NOT 4 DECEMBER",
           "sans", 11 * SS, fill=R.RED_DK)
    lines = R.wrap(d, S.DATE_CHECK, "sans", 9.5 * SS, X(972))
    R.text_lines(d, X(22), X(dy + 19), lines, "sans", 9.5 * SS,
                 fill=(52, 50, 48), leading=11.5 * SS, max_lines=2)

    # ---- footer ----
    R.text(d, (X(14), X(988)),
           "Every story above happened or was first reported on Friday "
           "4 December 2026 (any time zone). Scenes are drawn, not "
           "photographs.", "sans", 9 * SS, fill=R.GREY)
    R.text(d, (X(14), X(1000)),
           "OFFICIAL: authority's word · CONFIRMED: 2+ outlets · REPORTED: "
           "one outlet · CLAIM: one side, unverified · FORECAST: scheduled",
           "sans", 9 * SS, fill=R.GREY)

    im = im.resize((R.W, R.H), Image.LANCZOS)
    return im


if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    R.save_png(build(), out)
    print("wrote", out, os.path.getsize(out))

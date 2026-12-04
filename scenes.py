# scenes.py — drawn scene art for the 3 December 2026 broadsheet.
# Every hero card gets its own scene (no repeated filler): layered
# silhouettes, banded skies, one clear subject per story. All scenes
# draw inside the given box using fractional coordinates so they scale
# from hero cards down to medium cards.
import math
from render import sky, skyline, waves, rain, smoke, rng


class Box:
    def __init__(self, box):
        self.x0, self.y0, self.x1, self.y1 = box
        self.w = self.x1 - self.x0
        self.h = self.y1 - self.y0

    def x(self, f):
        return self.x0 + f * self.w

    def y(self, f):
        return self.y0 + f * self.h

    def rect(self, d, fx0, fy0, fx1, fy1, fill):
        d.rectangle([self.x(fx0), self.y(fy0), self.x(fx1), self.y(fy1)],
                    fill=fill)

    def circ(self, d, fx, fy, fr, fill):
        cx, cy, r = self.x(fx), self.y(fy), fr * self.h
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)

    def poly(self, d, pts, fill):
        d.polygon([(self.x(fx), self.y(fy)) for fx, fy in pts], fill=fill)

    def line(self, d, fx0, fy0, fx1, fy1, fill, width=2):
        d.line([self.x(fx0), self.y(fy0), self.x(fx1), self.y(fy1)],
               fill=fill, width=width)


def s_kyiv(d, box):
    b = Box(box)
    sky(d, box, (96, 120, 150), (214, 196, 168))
    b.circ(d, 0.86, 0.22, 0.13, (240, 196, 96))
    skyline(d, [b.x(0), b.y(0.30), b.x(1), b.y(1.0)], (120, 118, 116), seed=7)
    # embassy block with columns, one corner blackened
    b.rect(d, 0.16, 0.42, 0.72, 0.96, (232, 222, 200))
    b.poly(d, [(0.12, 0.42), (0.44, 0.28), (0.76, 0.42)], (196, 178, 148))
    for i in range(6):
        fx = 0.22 + i * 0.085
        b.rect(d, fx, 0.46, fx + 0.028, 0.92, (250, 246, 232))
    b.rect(d, 0.58, 0.42, 0.72, 0.96, (58, 54, 52))
    b.poly(d, [(0.58, 0.42), (0.76, 0.42), (0.66, 0.28)], (70, 64, 60))
    smoke(d, b.x(0.66), b.y(0.30), int(b.h * 0.16), (88, 84, 84))
    smoke(d, b.x(0.76), b.y(0.20), int(b.h * 0.11), (120, 116, 114))
    # opera dome left
    b.poly(d, [(0.02, 0.60), (0.09, 0.44), (0.16, 0.60)], (96, 140, 130))
    b.rect(d, 0.03, 0.60, 0.15, 0.96, (222, 214, 196))
    # missile trail
    for i in range(7):
        fx, fy = 0.88 - i * 0.035, 0.06 + i * 0.045
        b.circ(d, fx, fy, 0.022 - i * 0.0015, (235, 230, 220))
    b.poly(d, [(0.62, 0.40), (0.66, 0.34), (0.68, 0.42)], (240, 140, 50))
    # rubble + rescuers
    for fx in (0.30, 0.42, 0.52):
        b.poly(d, [(fx, 0.96), (fx + 0.05, 0.88), (fx + 0.10, 0.96)],
               (120, 112, 100))
    for fx in (0.36, 0.48):
        b.circ(d, fx, 0.86, 0.022, (40, 36, 32))
        b.rect(d, fx - 0.012, 0.885, fx + 0.012, 0.96, (230, 120, 30))
    # drone silhouette
    dx, dy = b.x(0.30), b.y(0.20)
    d.line([dx - 12, dy, dx + 12, dy], fill=(30, 30, 34), width=3)
    d.ellipse([dx - 4, dy - 3, dx + 4, dy + 4], fill=(30, 30, 34))
    for sx in (-12, 12):
        d.line([dx + sx - 6, dy - 4, dx + sx + 6, dy - 4],
               fill=(30, 30, 34), width=2)
    b.rect(d, 0, 0.96, 1, 1.0, (84, 78, 70))


def s_kim_train(d, box):
    b = Box(box)
    sky(d, box, (168, 188, 216), (238, 232, 220))
    b.circ(d, 0.10, 0.20, 0.12, (246, 206, 110))
    # palace roof silhouette behind
    b.poly(d, [(0.55, 0.52), (0.72, 0.30), (0.89, 0.52)], (150, 60, 44))
    b.rect(d, 0.60, 0.52, 0.84, 0.78, (176, 92, 58))
    b.rect(d, 0.58, 0.48, 0.86, 0.54, (120, 44, 34))
    # green state train
    b.rect(d, 0.04, 0.62, 0.96, 0.86, (34, 96, 64))
    b.rect(d, 0.04, 0.62, 0.96, 0.68, (214, 176, 84))
    for i in range(9):
        fx = 0.08 + i * 0.10
        b.rect(d, fx, 0.70, fx + 0.055, 0.79, (240, 236, 210))
    for i in range(6):
        b.circ(d, 0.10 + i * 0.16, 0.89, 0.045, (28, 28, 30))
    b.rect(d, 0, 0.92, 1, 1.0, (150, 142, 128))
    for i in range(12):
        fx = i / 12
        b.rect(d, fx, 0.92, fx + 0.02, 1.0, (120, 112, 100))
    # platform crowd
    for i in range(9):
        fx = 0.08 + i * 0.10
        b.circ(d, fx, 0.52, 0.020, (44, 40, 44))
        b.rect(d, fx - 0.014, 0.54, fx + 0.014, 0.62, (70, 66, 80))
    b.rect(d, 0.04, 0.44, 0.52, 0.48, (178, 34, 34))
    # flags
    b.rect(d, 0.06, 0.30, 0.075, 0.62, (90, 90, 90))
    b.rect(d, 0.075, 0.30, 0.16, 0.40, (178, 34, 34))
    b.rect(d, 0.86, 0.16, 0.875, 0.48, (90, 90, 90))
    b.rect(d, 0.875, 0.16, 0.96, 0.26, (38, 60, 140))


def s_boat(d, box):
    b = Box(box)
    sky(d, box, (70, 110, 150), (190, 200, 200))
    b.circ(d, 0.88, 0.20, 0.12, (246, 214, 130))
    b.rect(d, 0, 0.52, 1, 1.0, (36, 96, 130))
    waves(d, [b.x(0), b.y(0.55), b.x(1), b.y(1.0)], (120, 180, 200))
    # capsized hull
    b.poly(d, [(0.10, 0.66), (0.52, 0.56), (0.58, 0.70), (0.18, 0.78)],
           (150, 84, 40))
    b.poly(d, [(0.10, 0.66), (0.52, 0.56), (0.54, 0.62), (0.14, 0.71)],
           (110, 58, 26))
    # figures in the water
    for fx, fy in ((0.30, 0.78), (0.42, 0.84), (0.64, 0.74), (0.72, 0.82)):
        b.circ(d, fx, fy, 0.035, (30, 30, 34))
    # rescue ship
    b.poly(d, [(0.66, 0.50), (0.96, 0.50), (0.92, 0.60), (0.70, 0.60)],
           (228, 226, 220))
    b.rect(d, 0.78, 0.38, 0.88, 0.50, (240, 240, 236))
    b.rect(d, 0.78, 0.38, 0.88, 0.42, (178, 34, 34))
    b.line(d, 0.58, 0.62, 0.70, 0.54, (240, 240, 236), width=2)
    # helicopter
    hx, hy = b.x(0.30), b.y(0.16)
    d.ellipse([hx - 12, hy - 6, hx + 12, hy + 6], fill=(230, 230, 226))
    d.line([hx - 20, hy - 9, hx + 20, hy - 9], fill=(60, 60, 66), width=2)
    d.line([hx + 10, hy, hx + 24, hy - 4], fill=(230, 230, 226), width=3)
    d.line([hx, hy + 6, hx, hy + 26], fill=(240, 240, 236), width=1)
    b.circ(d, 0.30, 0.34, 0.018, (30, 30, 34))
    # sun path on water
    for i in range(5):
        yy = 0.58 + i * 0.08
        b.rect(d, 0.82 - i * 0.01, yy, 0.94 + i * 0.01, yy + 0.02,
               (250, 220, 150))
    # life ring
    cx, cy, r = b.x(0.50), b.y(0.84), b.h * 0.07
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 240, 236))
    d.ellipse([cx - r * 0.55, cy - r * 0.55, cx + r * 0.55, cy + r * 0.55],
              fill=(36, 96, 130))
    for a in (45, 135, 225, 315):
        px = cx + r * 0.78 * math.cos(math.radians(a))
        py = cy + r * 0.78 * math.sin(math.radians(a))
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(178, 34, 34))


def s_court(d, box):
    b = Box(box)
    sky(d, box, (150, 170, 196), (226, 222, 208))
    b.rect(d, 0.14, 0.30, 0.86, 0.94, (236, 230, 216))
    b.poly(d, [(0.08, 0.30), (0.50, 0.10), (0.92, 0.30)], (196, 188, 168))
    b.circ(d, 0.50, 0.22, 0.05, (150, 140, 118))
    for i in range(5):
        fx = 0.20 + i * 0.14
        b.rect(d, fx, 0.34, fx + 0.05, 0.86, (250, 247, 238))
        b.rect(d, fx - 0.01, 0.32, fx + 0.06, 0.36, (210, 200, 178))
    b.rect(d, 0.10, 0.86, 0.90, 0.94, (190, 180, 156))
    # gavel
    gx, gy = b.x(0.78), b.y(0.62)
    d.line([gx, gy, gx + b.w * 0.10, gy + b.h * 0.22], fill=(120, 78, 40),
           width=4)
    d.rectangle([gx - b.w * 0.05, gy - b.h * 0.06, gx + b.w * 0.05,
                 gy + b.h * 0.05], fill=(150, 100, 52))
    b.rect(d, 0, 0.94, 1, 1.0, (140, 132, 116))


def s_climate(d, box):
    b = Box(box)
    sky(d, box, (250, 210, 140), (240, 140, 80))
    # globe
    cx, cy, r = b.x(0.36), b.y(0.52), b.h * 0.40
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(70, 130, 180))
    d.ellipse([cx - r * 0.55, cy - r * 0.45, cx - r * 0.05, cy - r * 0.05],
              fill=(96, 160, 96))
    d.ellipse([cx + r * 0.05, cy - r * 0.10, cx + r * 0.55, cy + r * 0.35],
              fill=(120, 170, 90))
    d.ellipse([cx - r * 0.30, cy + r * 0.15, cx + r * 0.05, cy + r * 0.55],
              fill=(110, 165, 95))
    for i, c in enumerate([(240, 90, 60), (244, 130, 60), (248, 170, 70)]):
        yy = cy - r * 0.5 + i * r * 0.5
        d.arc([cx - r, yy - r * 0.18, cx + r, yy + r * 0.18], 20, 160,
              fill=c, width=3)
    # thermometer
    tx = b.x(0.74)
    d.rounded_rectangle([tx - 7, b.y(0.10), tx + 7, b.y(0.82)], radius=7,
                        fill=(250, 248, 240))
    d.rectangle([tx - 3, b.y(0.22), tx + 3, b.y(0.80)], fill=(216, 48, 36))
    b.circ(d, 0.74, 0.86, 0.11, (216, 48, 36))
    for i in range(4):
        yy = b.y(0.18 + i * 0.16)
        d.line([tx + 9, yy, tx + 17, yy], fill=(90, 60, 40), width=2)
    b.circ(d, 0.90, 0.16, 0.10, (252, 224, 120))
    for i in range(3):
        fx = 0.08 + i * 0.07
        d.arc([b.x(fx), b.y(0.06), b.x(fx + 0.05), b.y(0.30)], 270, 90,
              fill=(250, 160, 80), width=2)
    b.rect(d, 0, 0.92, 1, 1.0, (70, 120, 150))
    waves(d, [b.x(0), b.y(0.93), b.x(1), b.y(1.0)], (160, 200, 220))


def s_storm(d, box):
    b = Box(box)
    sky(d, box, (84, 100, 124), (150, 162, 170))
    # cloud bank
    for fx, fy, fr in ((0.25, 0.20, 0.16), (0.45, 0.14, 0.20),
                       (0.66, 0.20, 0.16), (0.85, 0.16, 0.13)):
        b.circ(d, fx, fy, fr, (96, 108, 124))
    # hill with mudslide
    b.poly(d, [(0, 0.62), (0.35, 0.34), (0.62, 0.52), (1, 0.60), (1, 1),
               (0, 1)], (96, 122, 82))
    b.poly(d, [(0.34, 0.36), (0.44, 0.40), (0.52, 0.86), (0.40, 0.88)],
           (140, 104, 66))
    # houses at the foot, one tilted
    b.rect(d, 0.08, 0.72, 0.22, 0.90, (238, 232, 216))
    b.poly(d, [(0.06, 0.72), (0.15, 0.62), (0.24, 0.72)], (150, 70, 50))
    b.poly(d, [(0.60, 0.80), (0.74, 0.72), (0.76, 0.90), (0.62, 0.94)],
           (230, 224, 208))
    b.rect(d, 0, 0.92, 1, 1.0, (110, 96, 70))
    b.poly(d, [(0.52, 0.20), (0.46, 0.38), (0.52, 0.38), (0.44, 0.56),
               (0.58, 0.34), (0.52, 0.34)], (252, 224, 110))
    rain(d, [b.x(0.02), b.y(0.26), b.x(0.98), b.y(0.62)], (210, 226, 240),
         seed=11, n=46)


def s_chip(d, box):
    b = Box(box)
    sky(d, box, (28, 36, 66), (60, 74, 110))
    # hearing room silhouettes: long bench + microphones
    b.rect(d, 0.06, 0.68, 0.94, 0.94, (44, 38, 34))
    for i in range(5):
        fx = 0.14 + i * 0.17
        b.circ(d, fx, 0.60, 0.055, (22, 22, 28))
        b.rect(d, fx - 0.035, 0.65, fx + 0.035, 0.72, (22, 22, 28))
        b.line(d, fx, 0.66, fx + 0.03, 0.56, (200, 200, 210), width=2)
        b.circ(d, fx + 0.032, 0.55, 0.018, (200, 200, 210))
    b.rect(d, 0.08, 0.10, 0.20, 0.30, (178, 34, 34))
    b.rect(d, 0.08, 0.10, 0.14, 0.20, (40, 60, 140))
    b.rect(d, 0.80, 0.10, 0.92, 0.30, (200, 60, 50))
    b.circ(d, 0.86, 0.20, 0.045, (250, 214, 110))
    # glowing chip above
    cx, cy, s = b.x(0.50), b.y(0.30), b.h * 0.20
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(24, 60, 44))
    d.rectangle([cx - s * 0.55, cy - s * 0.55, cx + s * 0.55,
                 cy + s * 0.55], fill=(64, 220, 140))
    for i in range(-2, 3):
        off = i * s * 0.4
        d.line([cx + off, cy - s - 6, cx + off, cy - s], fill=(150, 200, 170),
               width=2)
        d.line([cx + off, cy + s, cx + off, cy + s + 6], fill=(150, 200, 170),
               width=2)
        d.line([cx - s - 6, cy + off, cx - s, cy + off], fill=(150, 200, 170),
               width=2)
        d.line([cx + s, cy + off, cx + s + 6, cy + off], fill=(150, 200, 170),
               width=2)


def s_flood(d, box, seed=5):
    b = Box(box)
    sky(d, box, (120, 140, 160), (200, 204, 196))
    # terraced hills
    b.poly(d, [(0, 0.30), (0.4, 0.12), (1, 0.26), (1, 0.62), (0, 0.62)],
           (110, 140, 92))
    for i in range(3):
        yy = 0.30 + i * 0.10
        b.line(d, 0.02, yy + 0.06, 0.98, yy, (140, 168, 116), width=3)
    # swollen river + rooftops
    b.rect(d, 0, 0.60, 1, 1.0, (70, 120, 150))
    waves(d, [b.x(0), b.y(0.62), b.x(1), b.y(1.0)], (150, 190, 210))
    for fx, fy in ((0.14, 0.70), (0.38, 0.76), (0.62, 0.70), (0.84, 0.78)):
        b.poly(d, [(fx - 0.07, fy), (fx, fy - 0.09), (fx + 0.07, fy)],
               (150, 66, 44))
    # rescue boat
    b.poly(d, [(0.44, 0.82), (0.62, 0.82), (0.58, 0.90), (0.47, 0.90)],
           (240, 180, 60))
    b.circ(d, 0.50, 0.78, 0.03, (30, 30, 34))
    b.circ(d, 0.56, 0.78, 0.03, (30, 30, 34))
    rain(d, [b.x(0.02), b.y(0.04), b.x(0.98), b.y(0.40)], (200, 220, 236),
         seed=seed, n=30)


def s_church(d, box):
    b = Box(box)
    sky(d, box, (196, 168, 140), (240, 222, 196))
    b.circ(d, 0.12, 0.18, 0.11, (250, 220, 140))
    b.poly(d, [(0, 0.66), (0.5, 0.50), (1, 0.66), (1, 1), (0, 1)],
           (178, 150, 104))
    # stone church, scorched door
    b.rect(d, 0.34, 0.44, 0.66, 0.92, (226, 214, 192))
    b.poly(d, [(0.30, 0.44), (0.50, 0.26), (0.70, 0.44)], (160, 70, 48))
    b.rect(d, 0.44, 0.30, 0.56, 0.44, (226, 214, 192))
    b.line(d, 0.50, 0.18, 0.50, 0.30, (90, 70, 50), width=3)
    b.line(d, 0.465, 0.22, 0.535, 0.22, (90, 70, 50), width=3)
    b.rect(d, 0.455, 0.66, 0.545, 0.92, (40, 34, 32))
    b.poly(d, [(0.47, 0.66), (0.50, 0.54), (0.53, 0.66)], (240, 120, 40))
    b.poly(d, [(0.485, 0.66), (0.50, 0.58), (0.515, 0.66)], (252, 200, 80))
    smoke(d, b.x(0.52), b.y(0.50), int(b.h * 0.09), (110, 104, 100))
    # olive trees
    for fx in (0.16, 0.84):
        b.rect(d, fx - 0.012, 0.68, fx + 0.012, 0.92, (110, 84, 56))
        b.circ(d, fx, 0.60, 0.10, (96, 128, 76))
    # dove
    dx, dy = b.x(0.74), b.y(0.24)
    d.ellipse([dx - 9, dy - 4, dx + 9, dy + 4], fill=(250, 250, 248))
    d.polygon([(dx - 2, dy - 2), (dx - 14, dy - 12), (dx + 2, dy - 8)],
              fill=(250, 250, 248))


def s_quake(d, box):
    b = Box(box)
    sky(d, box, (170, 196, 220), (238, 234, 220))
    b.circ(d, 0.86, 0.18, 0.12, (250, 220, 130))
    b.rect(d, 0, 0.58, 1, 1.0, (150, 132, 100))
    # crack
    pts = [(0.05, 0.98), (0.30, 0.80), (0.44, 0.88), (0.62, 0.72),
           (0.80, 0.82), (0.96, 0.70)]
    for i in range(len(pts) - 1):
        b.line(d, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
               (40, 34, 28), width=4)
    # houses, one leaning
    b.rect(d, 0.10, 0.38, 0.28, 0.62, (240, 236, 224))
    b.poly(d, [(0.07, 0.38), (0.19, 0.26), (0.31, 0.38)], (160, 80, 56))
    b.poly(d, [(0.56, 0.44), (0.74, 0.36), (0.78, 0.62), (0.60, 0.66)],
           (236, 230, 214))
    b.poly(d, [(0.54, 0.44), (0.66, 0.30), (0.78, 0.38)], (140, 70, 50))
    # seismograph trace
    pts2 = [(0.06, 0.14), (0.20, 0.14), (0.26, 0.06), (0.32, 0.22),
            (0.38, 0.04), (0.44, 0.24), (0.50, 0.14), (0.64, 0.14)]
    for i in range(len(pts2) - 1):
        b.line(d, pts2[i][0], pts2[i][1], pts2[i + 1][0], pts2[i + 1][1],
               (178, 34, 34), width=2)


def s_clipper(d, box):
    b = Box(box)
    sky(d, box, (8, 12, 34), (26, 36, 72))
    nxt = rng(23)
    for _ in range(26):
        x = b.x(nxt())
        y = b.y(nxt() * 0.7)
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=(230, 234, 250))
    # Earth limb
    cx, cy, r = b.x(0.78), b.y(1.30), b.h * 0.85
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(52, 110, 180))
    d.ellipse([cx - r * 0.5, cy - r * 0.95, cx - r * 0.05, cy - r * 0.55],
              fill=(96, 160, 96))
    d.ellipse([cx + r * 0.02, cy - r * 0.80, cx + r * 0.42, cy - r * 0.45],
              fill=(120, 170, 90))
    d.arc([cx - r * 1.04, cy - r * 1.04, cx + r * 1.04, cy + r * 1.04],
          200, 330, fill=(140, 200, 250), width=3)
    # trajectory
    d.arc([b.x(0.02), b.y(-0.30), b.x(1.05), b.y(1.05)], 100, 210,
          fill=(250, 210, 90), width=2)
    # spacecraft with big solar arrays
    sx, sy = b.x(0.34), b.y(0.34)
    d.rectangle([sx - 6, sy - 6, sx + 6, sy + 6], fill=(230, 230, 226))
    d.rectangle([sx - b.w * 0.20, sy - 4, sx - 8, sy + 4], fill=(70, 110, 200))
    d.rectangle([sx + 8, sy - 4, sx + b.w * 0.20, sy + 4], fill=(70, 110, 200))
    d.line([sx, sy + 6, sx, sy + 14], fill=(230, 230, 226), width=2)
    d.ellipse([sx - 5, sy + 13, sx + 5, sy + 19], fill=(230, 230, 226))


def s_tents(d, box):
    b = Box(box)
    sky(d, box, (110, 126, 142), (190, 196, 192))
    b.poly(d, [(0, 0.44), (1, 0.36), (1, 0.62), (0, 0.62)], (168, 152, 122))
    # tent rows
    for row, fy in enumerate((0.52, 0.66)):
        for i in range(5):
            fx = 0.08 + i * 0.19 + row * 0.05
            b.poly(d, [(fx - 0.07, fy + 0.12), (fx, fy), (fx + 0.07, fy + 0.12)],
                   (240, 238, 230) if (i + row) % 2 else (210, 196, 170))
    # floodwater in front
    b.rect(d, 0, 0.80, 1, 1.0, (84, 124, 146))
    waves(d, [b.x(0), b.y(0.82), b.x(1), b.y(1.0)], (160, 196, 214))
    b.rect(d, 0.78, 0.60, 0.94, 0.72, (240, 240, 236))
    b.rect(d, 0.90, 0.64, 0.97, 0.72, (220, 220, 214))
    b.circ(d, 0.82, 0.74, 0.025, (30, 30, 34))
    b.circ(d, 0.92, 0.74, 0.025, (30, 30, 34))
    b.rect(d, 0.82, 0.62, 0.88, 0.70, (178, 34, 34))
    for fx in (0.20, 0.34, 0.52):
        b.circ(d, fx, 0.74, 0.020, (40, 36, 32))
    rain(d, [b.x(0.02), b.y(0.03), b.x(0.98), b.y(0.42)], (205, 222, 236),
         seed=17, n=36)


def s_report(d, box):
    b = Box(box)
    sky(d, box, (200, 190, 168), (240, 232, 212))
    # cedar
    b.rect(d, 0.16, 0.55, 0.185, 0.95, (110, 80, 52))
    for fy, fw in ((0.30, 0.20), (0.42, 0.26), (0.54, 0.32)):
        b.poly(d, [(0.172 - fw / 2, fy + 0.14), (0.172, fy),
                   (0.172 + fw / 2, fy + 0.14)], (52, 110, 66))
    # scales of justice
    cx = 0.62
    b.line(d, cx, 0.14, cx, 0.80, (70, 64, 58), width=4)
    b.line(d, cx - 0.20, 0.24, cx + 0.20, 0.24, (70, 64, 58), width=3)
    b.circ(d, cx, 0.14, 0.035, (70, 64, 58))
    for sx in (cx - 0.20, cx + 0.20):
        b.line(d, sx, 0.24, sx - 0.07, 0.42, (70, 64, 58), width=2)
        b.line(d, sx, 0.24, sx + 0.07, 0.42, (70, 64, 58), width=2)
        b.poly(d, [(sx - 0.08, 0.42), (sx + 0.08, 0.42), (sx, 0.50)],
               (196, 158, 62))
    b.rect(d, cx - 0.10, 0.80, cx + 0.10, 0.86, (70, 64, 58))
    b.rect(d, 0, 0.95, 1, 1.0, (150, 138, 114))


def s_village(d, box):
    b = Box(box)
    sky(d, box, (238, 196, 140), (250, 226, 184))
    b.circ(d, 0.84, 0.20, 0.13, (252, 222, 130))
    b.rect(d, 0, 0.62, 1, 1.0, (196, 160, 104))
    # huts
    for fx in (0.14, 0.36, 0.60, 0.82):
        b.rect(d, fx - 0.06, 0.66, fx + 0.06, 0.86, (226, 204, 168))
        b.poly(d, [(fx - 0.09, 0.66), (fx, 0.52), (fx + 0.09, 0.66)],
               (150, 104, 58))
    smoke(d, b.x(0.38), b.y(0.44), int(b.h * 0.12), (120, 110, 104))
    smoke(d, b.x(0.62), b.y(0.38), int(b.h * 0.09), (140, 130, 122))
    # acacia
    b.rect(d, 0.50, 0.52, 0.52, 0.80, (110, 84, 56))
    b.poly(d, [(0.38, 0.52), (0.51, 0.40), (0.64, 0.52)], (96, 128, 70))
    # fleeing figures
    for fx in (0.24, 0.30, 0.72):
        b.circ(d, fx, 0.90, 0.028, (40, 34, 30))
        b.line(d, fx, 0.93, fx, 1.0, (40, 34, 30), width=2)


def s_missile(d, box):
    b = Box(box)
    sky(d, box, (30, 40, 72), (90, 104, 130))
    b.rect(d, 0, 0.82, 1, 1.0, (40, 44, 50))
    # tanker
    b.poly(d, [(0.10, 0.72), (0.62, 0.72), (0.56, 0.82), (0.16, 0.82)],
           (60, 64, 72))
    b.rect(d, 0.16, 0.64, 0.50, 0.72, (96, 100, 108))
    b.rect(d, 0.52, 0.58, 0.60, 0.72, (230, 228, 222))
    # mine + blast
    b.circ(d, 0.70, 0.80, 0.05, (30, 30, 34))
    for a in range(0, 360, 60):
        px = b.x(0.70) + b.h * 0.07 * math.cos(math.radians(a))
        py = b.y(0.80) + b.h * 0.07 * math.sin(math.radians(a))
        d.line([b.x(0.70), b.y(0.80), px, py], fill=(30, 30, 34), width=2)
    b.poly(d, [(0.70, 0.62), (0.76, 0.74), (0.64, 0.74)], (250, 170, 60))
    smoke(d, b.x(0.70), b.y(0.52), int(b.h * 0.13), (100, 100, 106))
    # interceptor arcs
    d.arc([b.x(0.30), b.y(-0.10), b.x(0.95), b.y(0.75)], 90, 190,
          fill=(250, 210, 90), width=2)
    b.circ(d, 0.38, 0.30, 0.03, (250, 210, 90))


def s_parliament(d, box):
    b = Box(box)
    sky(d, box, (160, 178, 200), (230, 226, 210))
    # clock tower + hall
    b.rect(d, 0.20, 0.34, 0.32, 0.94, (206, 190, 158))
    b.poly(d, [(0.19, 0.34), (0.26, 0.14), (0.33, 0.34)], (90, 110, 130))
    b.circ(d, 0.26, 0.44, 0.06, (250, 248, 240))
    b.line(d, 0.26, 0.44, 0.26, 0.39, (40, 40, 44), width=2)
    b.line(d, 0.26, 0.44, 0.29, 0.46, (40, 40, 44), width=2)
    b.rect(d, 0.32, 0.56, 0.84, 0.94, (216, 202, 172))
    b.poly(d, [(0.32, 0.56), (0.58, 0.44), (0.84, 0.56)], (150, 134, 104))
    for i in range(5):
        fx = 0.38 + i * 0.09
        b.rect(d, fx, 0.62, fx + 0.035, 0.76, (90, 100, 116))
    # crossed-out smart glasses
    gx, gy = b.x(0.66), b.y(0.28)
    d.rounded_rectangle([gx - 16, gy - 6, gx - 2, gy + 6], radius=3,
                        outline=(40, 40, 44), width=3)
    d.rounded_rectangle([gx + 2, gy - 6, gx + 16, gy + 6], radius=3,
                        outline=(40, 40, 44), width=3)
    d.line([gx - 18, gy - 10, gx + 18, gy + 10], fill=(178, 34, 34), width=3)
    b.rect(d, 0, 0.94, 1, 1.0, (140, 132, 114))


def s_chess(d, box):
    b = Box(box)
    sky(d, box, (52, 44, 66), (96, 84, 104))
    # board in perspective
    for r in range(4):
        for c in range(6):
            fx = 0.14 + c * 0.12 + r * 0.02
            fy = 0.52 + r * 0.11
            col = (240, 234, 218) if (r + c) % 2 else (70, 58, 48)
            b.poly(d, [(fx, fy), (fx + 0.115, fy), (fx + 0.125, fy + 0.105),
                       (fx + 0.01, fy + 0.105)], col)
    # knight silhouette
    kx, ky = b.x(0.40), b.y(0.30)
    d.polygon([(kx - 12, ky + 18), (kx - 10, ky - 6), (kx - 2, ky - 18),
               (kx + 6, ky - 22), (kx + 14, ky - 12), (kx + 8, ky - 4),
               (kx + 12, ky + 18)], fill=(240, 236, 224))
    # king
    gx, gy = b.x(0.64), b.y(0.34)
    d.rectangle([gx - 9, gy - 4, gx + 9, gy + 18], fill=(36, 32, 36))
    d.line([gx, gy - 16, gx, gy - 4], fill=(36, 32, 36), width=4)
    d.line([gx - 6, gy - 11, gx + 6, gy - 11], fill=(36, 32, 36), width=3)


def s_market(d, box):
    b = Box(box)
    sky(d, box, (20, 30, 58), (44, 62, 100))
    skyline(d, [b.x(0), b.y(0.18), b.x(1), b.y(0.96)], (30, 42, 74), seed=31,
            lit=(250, 214, 110))
    # rising line chart
    pts = [(0.06, 0.78), (0.22, 0.70), (0.36, 0.74), (0.52, 0.56),
           (0.68, 0.48), (0.84, 0.34), (0.95, 0.26)]
    for i in range(len(pts) - 1):
        b.line(d, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
               (90, 230, 140), width=3)
    for fx, fy in pts:
        b.circ(d, fx, fy, 0.025, (90, 230, 140))
    b.poly(d, [(0.95, 0.18), (0.99, 0.30), (0.90, 0.30)], (90, 230, 140))


def s_plane(d, box):
    b = Box(box)
    sky(d, box, (120, 160, 200), (220, 232, 240))
    b.circ(d, 0.12, 0.20, 0.11, (250, 224, 140))
    # control tower
    b.rect(d, 0.78, 0.42, 0.84, 0.94, (120, 124, 130))
    b.rect(d, 0.74, 0.32, 0.88, 0.44, (60, 80, 110))
    # plane
    px, py = b.x(0.40), b.y(0.36)
    d.polygon([(px - 30, py), (px + 26, py - 5), (px + 34, py),
               (px + 26, py + 5), (px - 30, py + 4)], fill=(240, 242, 246))
    d.polygon([(px - 2, py), (px - 14, py + 16), (px + 2, py + 4)],
              fill=(200, 206, 214))
    d.polygon([(px - 28, py), (px - 36, py - 12), (px - 24, py - 2)],
              fill=(178, 34, 34))
    # queue of planes on tarmac
    b.rect(d, 0, 0.86, 1, 1.0, (110, 112, 116))
    for fx in (0.14, 0.34, 0.54):
        b.poly(d, [(fx - 0.05, 0.84), (fx + 0.05, 0.80), (fx + 0.05, 0.86)],
               (230, 232, 236))
    # warning triangle
    b.poly(d, [(0.62, 0.52), (0.68, 0.64), (0.56, 0.64)], (250, 190, 40))
    b.line(d, 0.62, 0.56, 0.62, 0.60, (40, 40, 40), width=2)


def s_generic(d, box, seed=9):
    b = Box(box)
    sky(d, box, (140, 160, 180), (226, 222, 206))
    b.circ(d, 0.84, 0.20, 0.12, (250, 220, 130))
    skyline(d, [b.x(0), b.y(0.34), b.x(1), b.y(1.0)], (110, 116, 124),
            seed=seed, lit=(250, 220, 140))


def s_strike(d, box):
    b = Box(box)
    sky(d, box, (240, 200, 140), (250, 240, 215))
    b.rect(d, 0, 0.62, 1, 1, (90, 92, 100))
    b.rect(d, 0.08, 0.30, 0.92, 0.62, (178, 34, 34))
    b.rect(d, 0.08, 0.30, 0.92, 0.40, (240, 240, 240))
    for i in range(5):
        b.rect(d, 0.14 + i * 0.16, 0.44, 0.24 + i * 0.16, 0.56, (250, 230, 150))
    b.circ(d, 0.22, 0.68, 0.05, (30, 30, 34))
    b.circ(d, 0.78, 0.68, 0.05, (30, 30, 34))
    b.line(d, 0, 0.78, 1, 0.78, (240, 240, 240), width=3)
    for fx in (0.30, 0.50, 0.70):
        b.line(d, fx, 0.78, fx, 0.92, (20, 20, 24), width=4)
        b.circ(d, fx, 0.74, 0.035, (20, 20, 24))


def s_heat(d, box):
    b = Box(box)
    sky(d, box, (250, 160, 70), (252, 220, 150))
    b.circ(d, 0.80, 0.22, 0.16, (255, 120, 30))
    b.circ(d, 0.80, 0.22, 0.10, (255, 200, 60))
    b.poly(d, [(0.30, 0.85), (0.38, 0.45), (0.44, 0.85)], (250, 250, 250))
    b.poly(d, [(0.42, 0.85), (0.52, 0.38), (0.58, 0.85)], (245, 245, 245))
    b.poly(d, [(0.54, 0.85), (0.62, 0.50), (0.68, 0.85)], (250, 250, 250))
    b.rect(d, 0, 0.85, 1, 1, (70, 130, 170))
    for fx in (0.12, 0.20, 0.86):
        b.line(d, fx, 0.85, fx + 0.03, 0.60, (40, 90, 50), width=4)
        b.circ(d, fx + 0.03, 0.56, 0.06, (50, 140, 70))


def s_ship(d, box):
    b = Box(box)
    sky(d, box, (120, 160, 200), (220, 232, 240))
    b.rect(d, 0, 0.66, 1, 1, (40, 90, 140))
    b.poly(d, [(0.12, 0.62), (0.88, 0.62), (0.80, 0.78), (0.20, 0.78)],
           (30, 34, 44))
    b.rect(d, 0.22, 0.48, 0.42, 0.62, (178, 34, 34))
    b.rect(d, 0.44, 0.48, 0.64, 0.62, (240, 180, 40))
    b.rect(d, 0.66, 0.44, 0.80, 0.62, (240, 240, 240))
    b.line(d, 0.73, 0.44, 0.73, 0.30, (30, 30, 34), width=3)
    b.poly(d, [(0.73, 0.30), (0.82, 0.34), (0.73, 0.38)], (178, 34, 34))
    for fx in (0.25, 0.45, 0.65):
        b.line(d, fx, 0.84, fx + 0.08, 0.84, (220, 235, 245), width=2)


SCENES = {
    "kyiv": s_kyiv,
    "kim": s_kim_train,
    "boat": s_boat,
    "court": s_court,
    "climate": s_climate,
    "storm": s_storm,
    "chip": s_chip,
    "flood": s_flood,
    "church": s_church,
    "quake": s_quake,
    "clipper": s_clipper,
    "tents": s_tents,
    "report": s_report,
    "village": s_village,
    "missile": s_missile,
    "parliament": s_parliament,
    "chess": s_chess,
    "market": s_market,
    "plane": s_plane,
    "generic": s_generic,
    "strike": s_strike,
    "heat": s_heat,
    "ship": s_ship,
}

# scenes.py — drawn scenes for the Friday 4 December 2026 page.
# Each scene is a small vector illustration built from boxes,
# circles, polygons and lines in fractional coordinates, so the
# same drawing serves hero and medium cards at any size.
import render as R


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
        r = fr * self.w
        d.ellipse([self.x(fx) - r, self.y(fy) - r, self.x(fx) + r,
                   self.y(fy) + r], fill=fill)

    def poly(self, d, pts, fill):
        d.polygon([(self.x(a), self.y(c)) for a, c in pts], fill=fill)

    def line(self, d, fx0, fy0, fx1, fy1, fill, width=2):
        d.line([self.x(fx0), self.y(fy0), self.x(fx1), self.y(fy1)],
               fill=fill, width=width)


def sky(d, box, top, bottom, steps=14):
    x0, y0, x1, y1 = box
    for i in range(steps):
        t = i / max(steps - 1, 1)
        col = tuple(int(top[c] + (bottom[c] - top[c]) * t)
                    for c in range(3))
        d.rectangle([x0, y0 + (y1 - y0) * i / steps, x1,
                     y0 + (y1 - y0) * (i + 1) / steps + 1], fill=col)


def s_kyiv(d, box):
    b = Box(box)
    sky(d, box, (30, 44, 86), (105, 118, 152))
    b.circ(d, 0.84, 0.16, 0.06, (245, 240, 220))
    R.skyline(d, [b.x(0), b.y(0.26), b.x(1), b.y(1.0)], (20, 26, 44),
              seed=7, lit=(250, 220, 140))
    # golden-domed cathedral, flag at half-mast, candle vigil
    for fx, fr in ((0.30, 0.045), (0.42, 0.062), (0.54, 0.045)):
        b.circ(d, fx, 0.50, fr, (225, 185, 60))
        b.line(d, fx, 0.50 - fr - 0.05, fx, 0.50 - fr, (225, 185, 60),
               width=2)
        b.rect(d, fx - fr * 0.8, 0.50, fx + fr * 0.8, 0.80,
               (240, 234, 218))
        b.rect(d, fx - 0.012, 0.62, fx + 0.012, 0.74, (60, 50, 40))
    b.line(d, 0.70, 0.24, 0.70, 0.80, (25, 25, 30), width=3)
    b.rect(d, 0.70, 0.42, 0.87, 0.50, (60, 110, 190))
    b.rect(d, 0.70, 0.50, 0.87, 0.58, (245, 205, 40))
    b.rect(d, 0.06, 0.80, 0.94, 0.84, (16, 20, 34))
    for fx in (0.14, 0.22, 0.30, 0.38, 0.46, 0.54, 0.62, 0.70, 0.78,
               0.86):
        b.circ(d, fx, 0.90, 0.014, (255, 175, 65))
        b.line(d, fx, 0.915, fx, 0.955, (245, 240, 225), width=2)


def s_village(d, box):
    b = Box(box)
    sky(d, box, (150, 170, 190), (235, 230, 210))
    b.poly(d, [(0, 0.62), (0.30, 0.30), (0.55, 0.62)], (90, 120, 95))
    b.poly(d, [(0.40, 0.62), (0.68, 0.24), (1.0, 0.62)], (75, 105, 85))
    b.poly(d, [(0.60, 0.34), (0.68, 0.24), (0.76, 0.34)], (245, 245, 245))
    b.rect(d, 0, 0.62, 1, 1, (110, 95, 70))
    for fx, fy in ((0.16, 0.70), (0.34, 0.76), (0.55, 0.70), (0.74, 0.78)):
        b.poly(d, [(fx - 0.07, fy), (fx, fy - 0.09), (fx + 0.07, fy)],
               (70, 55, 40))
        b.rect(d, fx - 0.05, fy, fx + 0.05, fy + 0.08, (230, 220, 195))
    # smoke columns and flames over the town
    for fx in (0.24, 0.62):
        b.circ(d, fx, 0.52, 0.045, (80, 80, 86))
        b.circ(d, fx + 0.03, 0.42, 0.055, (100, 100, 106))
        b.circ(d, fx + 0.07, 0.32, 0.065, (125, 125, 130))
        b.poly(d, [(fx - 0.03, 0.68), (fx, 0.56), (fx + 0.03, 0.68)],
               (255, 140, 40))
    # displaced families on the road
    for fx in (0.10, 0.18, 0.44, 0.52, 0.84, 0.90):
        b.circ(d, fx, 0.88, 0.016, (30, 28, 30))
        b.line(d, fx, 0.90, fx, 0.97, (30, 28, 30), width=3)


def s_market(d, box):
    b = Box(box)
    sky(d, box, (22, 34, 66), (44, 66, 110))
    R.skyline(d, [b.x(0), b.y(0.18), b.x(1), b.y(0.96)], (30, 42, 74),
              seed=31, lit=(250, 220, 140))
    # red candlesticks under a falling line
    nxt = R.rng(99)
    for i in range(9):
        fx = 0.08 + i * 0.105
        top = 0.34 + i * 0.055 + nxt() * 0.04
        b.rect(d, fx, top, fx + 0.055, top + 0.16, (225, 70, 60))
        b.line(d, fx + 0.027, top - 0.05, fx + 0.027, top + 0.21,
               (225, 70, 60), width=2)
    pts = [(0.06, 0.26), (0.22, 0.33), (0.38, 0.30), (0.52, 0.46),
           (0.66, 0.57), (0.80, 0.73), (0.94, 0.85)]
    for i in range(len(pts) - 1):
        b.line(d, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
               (255, 220, 90), width=4)
    for fx, fy in pts:
        b.circ(d, fx, fy, 0.016, (255, 240, 180))
    b.poly(d, [(0.88, 0.77), (0.97, 0.89), (0.86, 0.89)], (240, 90, 80))


def s_parliament(d, box):
    b = Box(box)
    sky(d, box, (245, 205, 150), (252, 240, 215))
    b.circ(d, 0.85, 0.16, 0.08, (255, 190, 70))
    b.rect(d, 0.14, 0.42, 0.86, 0.88, (238, 232, 218))
    b.poly(d, [(0.10, 0.42), (0.50, 0.22), (0.90, 0.42)], (160, 70, 50))
    b.circ(d, 0.50, 0.20, 0.05, (200, 160, 60))
    for i in range(6):
        fx = 0.20 + i * 0.115
        b.rect(d, fx, 0.50, fx + 0.05, 0.84, (210, 200, 180))
    b.rect(d, 0.08, 0.88, 0.92, 0.93, (150, 140, 120))
    # rate gauge needle at 6.00
    b.circ(d, 0.50, 0.66, 0.09, (255, 255, 255))
    b.line(d, 0.50, 0.66, 0.56, 0.60, (178, 34, 34), width=3)
    # tricolour on the dome, crowd below
    b.line(d, 0.50, 0.06, 0.50, 0.16, (40, 40, 44), width=2)
    b.rect(d, 0.50, 0.06, 0.60, 0.09, (255, 140, 40))
    b.rect(d, 0.50, 0.09, 0.60, 0.12, (250, 250, 250))
    b.rect(d, 0.50, 0.12, 0.60, 0.15, (30, 140, 60))
    for fx in (0.16, 0.26, 0.36, 0.64, 0.74, 0.84):
        b.circ(d, fx, 0.95, 0.018, (40, 36, 34))


def s_court(d, box):
    b = Box(box)
    sky(d, box, (225, 215, 195), (250, 245, 232))
    b.rect(d, 0.10, 0.30, 0.90, 0.92, (240, 235, 222))
    b.poly(d, [(0.06, 0.30), (0.50, 0.12), (0.94, 0.30)], (120, 110, 95))
    for i in range(5):
        fx = 0.16 + i * 0.17
        b.rect(d, fx, 0.38, fx + 0.08, 0.88, (215, 205, 185))
    # price tag with slash: the misleading discount
    b.poly(d, [(0.58, 0.40), (0.82, 0.40), (0.82, 0.62), (0.66, 0.72),
               (0.58, 0.62)], (250, 200, 40))
    b.line(d, 0.60, 0.70, 0.80, 0.42, (178, 34, 34), width=4)
    b.circ(d, 0.64, 0.47, 0.02, (255, 255, 255))
    # gavel and scales
    b.line(d, 0.24, 0.70, 0.36, 0.58, (110, 70, 40), width=5)
    b.rect(d, 0.30, 0.50, 0.42, 0.58, (140, 95, 55))
    b.line(d, 0.50, 0.34, 0.50, 0.52, (90, 80, 60), width=2)
    b.line(d, 0.38, 0.38, 0.62, 0.38, (90, 80, 60), width=2)
    b.poly(d, [(0.33, 0.46), (0.43, 0.46), (0.38, 0.52)], (200, 170, 80))
    b.poly(d, [(0.57, 0.46), (0.67, 0.46), (0.62, 0.52)], (200, 170, 80))


def s_kim(d, box):
    b = Box(box)
    sky(d, box, (250, 190, 120), (252, 235, 200))
    b.circ(d, 0.16, 0.20, 0.09, (255, 170, 60))
    b.rect(d, 0, 0.72, 1, 1, (90, 110, 80))
    # armoured train at dawn
    b.rect(d, 0.10, 0.44, 0.92, 0.68, (38, 92, 60))
    b.rect(d, 0.10, 0.44, 0.92, 0.52, (250, 240, 210))
    for i in range(7):
        fx = 0.15 + i * 0.11
        b.rect(d, fx, 0.55, fx + 0.07, 0.63, (250, 225, 140))
    b.poly(d, [(0.92, 0.44), (1.0, 0.56), (0.92, 0.68)], (30, 74, 48))
    for fx in (0.20, 0.42, 0.64, 0.86):
        b.circ(d, fx, 0.72, 0.035, (25, 25, 28))
    b.line(d, 0, 0.78, 1, 0.78, (60, 60, 64), width=3)
    b.line(d, 0, 0.84, 1, 0.84, (60, 60, 64), width=2)
    # border mountains and signal gantry
    b.poly(d, [(0, 0.44), (0.14, 0.22), (0.28, 0.44)], (110, 125, 105))
    b.line(d, 0.80, 0.20, 0.80, 0.44, (50, 50, 54), width=3)
    b.circ(d, 0.80, 0.24, 0.02, (40, 180, 80))


def s_missile(d, box):
    b = Box(box)
    sky(d, box, (250, 175, 95), (252, 225, 170))
    b.circ(d, 0.84, 0.18, 0.09, (255, 150, 50))
    b.rect(d, 0, 0.68, 1, 1, (36, 84, 130))
    # tanker silhouette
    b.poly(d, [(0.14, 0.60), (0.86, 0.60), (0.78, 0.74), (0.22, 0.74)],
           (24, 28, 38))
    b.rect(d, 0.20, 0.50, 0.70, 0.60, (50, 56, 70))
    b.rect(d, 0.72, 0.44, 0.82, 0.60, (235, 232, 225))
    # mine below the hull
    b.circ(d, 0.48, 0.88, 0.045, (18, 18, 22))
    for ang in (0, 60, 120, 180, 240, 300):
        import math
        dx = 0.055 * math.cos(math.radians(ang))
        dy = 0.075 * math.sin(math.radians(ang))
        b.line(d, 0.48, 0.88, 0.48 + dx, 0.88 + dy, (18, 18, 22), width=2)
    b.poly(d, [(0.44, 0.62), (0.50, 0.50), (0.54, 0.62)], (255, 140, 40))
    # Musandam headland and a second tanker turning back
    b.poly(d, [(0.86, 0.68), (0.94, 0.40), (1.0, 0.68)], (150, 115, 80))
    b.poly(d, [(0.02, 0.64), (0.14, 0.64), (0.12, 0.72), (0.04, 0.72)],
           (40, 46, 60))
    for fx in (0.18, 0.34, 0.62, 0.78):
        b.line(d, fx, 0.80, fx + 0.07, 0.80, (200, 225, 240), width=2)


def s_plane(d, box):
    b = Box(box)
    sky(d, box, (140, 185, 230), (235, 243, 250))
    b.circ(d, 0.14, 0.16, 0.07, (255, 225, 130))
    b.poly(d, [(0.08, 0.58), (0.80, 0.42), (0.92, 0.46), (0.30, 0.66)],
           (245, 246, 248))
    b.poly(d, [(0.42, 0.52), (0.60, 0.66), (0.50, 0.68), (0.36, 0.56)],
           (200, 210, 220))
    b.poly(d, [(0.10, 0.58), (0.06, 0.44), (0.16, 0.46)], (60, 110, 190))
    for i in range(6):
        fx = 0.34 + i * 0.08
        b.circ(d, fx, 0.53 - i * 0.008, 0.014, (70, 120, 180))
    b.rect(d, 0, 0.86, 1, 1, (120, 130, 140))
    for fx in (0.20, 0.45, 0.70):
        b.circ(d, fx, 0.80, 0.02, (255, 220, 90))
    # welcoming crowd with flags
    for fx in (0.12, 0.24, 0.36, 0.48, 0.60, 0.72, 0.84):
        b.circ(d, fx, 0.82, 0.016, (35, 35, 40))
        b.line(d, fx, 0.84, fx, 0.90, (35, 35, 40), width=2)
    b.rect(d, 0.24, 0.74, 0.30, 0.78, (250, 205, 40))
    b.rect(d, 0.60, 0.74, 0.66, 0.78, (60, 110, 190))


def s_strike(d, box):
    b = Box(box)
    sky(d, box, (240, 200, 140), (250, 240, 215))
    b.rect(d, 0, 0.62, 1, 1, (90, 92, 100))
    b.rect(d, 0.08, 0.30, 0.92, 0.62, (178, 34, 34))
    b.rect(d, 0.08, 0.30, 0.92, 0.40, (240, 240, 240))
    for i in range(5):
        b.rect(d, 0.14 + i * 0.16, 0.44, 0.24 + i * 0.16, 0.56,
               (250, 230, 150))
    b.circ(d, 0.22, 0.68, 0.05, (30, 30, 34))
    b.circ(d, 0.78, 0.68, 0.05, (30, 30, 34))
    b.line(d, 0, 0.78, 1, 0.78, (240, 240, 240), width=3)
    for fx in (0.30, 0.50, 0.70):
        b.line(d, fx, 0.78, fx, 0.92, (20, 20, 24), width=4)
        b.circ(d, fx, 0.74, 0.035, (20, 20, 24))
    # union banners over the picket line
    b.rect(d, 0.24, 0.66, 0.38, 0.72, (250, 245, 235))
    b.rect(d, 0.62, 0.66, 0.76, 0.72, (250, 245, 235))
    b.line(d, 0.26, 0.69, 0.36, 0.69, (178, 34, 34), width=3)
    b.line(d, 0.64, 0.69, 0.74, 0.69, (178, 34, 34), width=3)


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
    # thermometer at 41.7
    b.rect(d, 0.06, 0.18, 0.10, 0.62, (250, 250, 250))
    b.rect(d, 0.075, 0.26, 0.085, 0.62, (225, 50, 40))
    b.circ(d, 0.08, 0.66, 0.035, (225, 50, 40))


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
    # inspection launch alongside, signal flags
    b.poly(d, [(0.30, 0.80), (0.48, 0.80), (0.44, 0.88), (0.34, 0.88)],
           (240, 240, 240))
    b.rect(d, 0.36, 0.74, 0.42, 0.80, (60, 110, 190))
    for i, col in enumerate(((178, 34, 34), (250, 205, 40), (60, 110, 190),
                             (30, 140, 60))):
        fx = 0.24 + i * 0.13
        b.rect(d, fx, 0.30, fx + 0.05, 0.36, col)


def s_chess(d, box):
    b = Box(box)
    sky(d, box, (235, 225, 200), (250, 245, 232))
    sq = min((b.x(0.82) - b.x(0.18)) / 8, (b.y(0.92) - b.y(0.14)) / 8)
    x0 = (b.x(0.18) + b.x(0.82)) / 2 - 4 * sq
    y0 = (b.y(0.14) + b.y(0.92)) / 2 - 4 * sq
    x1, y1 = x0 + 8 * sq, y0 + 8 * sq
    for r in range(8):
        for c in range(8):
            col = (240, 235, 220) if (r + c) % 2 == 0 else (90, 70, 55)
            d.rectangle([x0 + c * sq, y0 + r * sq, x0 + (c + 1) * sq,
                         y0 + (r + 1) * sq], fill=col)
    # two kings facing off
    for fx, col in ((0.36, (250, 250, 250)), (0.62, (25, 25, 28))):
        b.rect(d, fx - 0.035, 0.38, fx + 0.035, 0.66, col)
        b.circ(d, fx, 0.34, 0.035, col)
        b.line(d, fx, 0.26, fx, 0.31, col, width=3)
        b.line(d, fx - 0.02, 0.285, fx + 0.02, 0.285, col, width=3)
        b.rect(d, fx - 0.05, 0.66, fx + 0.05, 0.72, col)


SCENES = {
    "kyiv": s_kyiv,
    "village": s_village,
    "market": s_market,
    "parliament": s_parliament,
    "court": s_court,
    "kim": s_kim,
    "missile": s_missile,
    "plane": s_plane,
    "strike": s_strike,
    "heat": s_heat,
    "ship": s_ship,
    "chess": s_chess,
}

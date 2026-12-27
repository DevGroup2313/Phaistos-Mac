"""Textures for Babylon's seventh version (8 December 2026): the Ishtar Gate's glazed bricks, drawn here so the gate carries its own
rows of aurochs and dragons and its bands of rosettes, not a plain blue.

    python3 tex7.py <out_dir>

ishtar_col.png  colour: deep blue glazed bricks, each a little different; rows of golden aurochs and pale dragons, a band of white rosettes
                with yellow hearts at the foot and at the top. One tile is 12 m by 12 m (170 pixels a metre).
ishtar_h.png    height: the animals and rosettes stand out of the wall a little (their relief), the joints sink.
ishtar_r.png    roughness: the glaze shines, the joints do not."""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
S = 2048; M = S / 12.0          # pixels a metre
R = random.Random(5)
col = Image.new("RGB", (S, S)); hgt = Image.new("L", (S, S), 128); rgh = Image.new("L", (S, S), 70)
dc, dh, dr = ImageDraw.Draw(col), ImageDraw.Draw(hgt), ImageDraw.Draw(rgh)

# the bricks: 0.33 m by 0.085 m with joints of 0.012 m, each course set half a brick over the last
BW, BH, J = 0.33 * M, 0.085 * M, 0.012 * M
y = 0.0; row = 0
while y < S:
    x = -(BW / 2 if row % 2 else 0)
    while x < S:
        k = R.uniform(0.84, 1.12); g = R.uniform(-6, 6)
        c = (int(16 * k + g * 0.3), int(66 * k + g * 0.6), int(150 * k + g))      # hue about 218: a sapphire blue, never toward violet
        dc.rectangle([x + J / 2, y + J / 2, x + BW - J / 2, y + BH - J / 2], fill=c)
        dh.rectangle([x + J / 2, y + J / 2, x + BW - J / 2, y + BH - J / 2], fill=150)
        dr.rectangle([x + J / 2, y + J / 2, x + BW - J / 2, y + BH - J / 2], fill=int(55 + R.uniform(-8, 8)))
        x += BW
    # the joints: a pale grey mortar, matte, sunk
    dc.rectangle([0, y + BH - J / 2, S, y + BH + J / 2], fill=(150, 156, 166)); dh.rectangle([0, y + BH - J / 2, S, y + BH + J / 2], fill=96)
    dr.rectangle([0, y + BH - J / 2, S, y + BH + J / 2], fill=220)
    y += BH; row += 1
# the head joints between bricks in each course
y = 0.0; row = 0
while y < S:
    x = -(BW / 2 if row % 2 else 0)
    while x < S:
        dc.rectangle([x - J / 2, y, x + J / 2, y + BH], fill=(150, 156, 166)); dh.rectangle([x - J / 2, y, x + J / 2, y + BH], fill=96)
        dr.rectangle([x - J / 2, y, x + J / 2, y + BH], fill=220)
        x += BW
    y += BH; row += 1

def P(pts, ox, oy, sc=1.0, flip=False):
    """points in metres (x right, y up) placed at (ox, oy) metres from the tile's foot, as pixels"""
    out = []
    for (px, py) in pts:
        if flip: px = 1.6 - px
        out.append((ox * M + px * M * sc, S - (oy * M + py * M * sc)))
    return out

def ellipse(cx, cy, rx, ry, n=28):
    return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]

def aurochs(ox, oy, flip):
    body = (196, 150, 62); dark = (120, 84, 30); horn = (70, 170, 160)
    parts = [(ellipse(0.75, 0.66, 0.52, 0.22), body),                                   # the body
             ([(1.08, 0.78), (1.20, 0.96), (1.30, 0.92), (1.30, 0.70), (1.12, 0.56)], body),   # the hump and neck
             ([(1.28, 0.90), (1.52, 0.80), (1.56, 0.66), (1.44, 0.62), (1.26, 0.70)], body),   # the head
             ([(1.30, 0.90), (1.36, 1.08), (1.46, 1.10), (1.38, 0.92)], horn),                 # the horn
             ([(0.30, 0.48), (0.37, 0.48), (0.38, 0.05), (0.31, 0.05)], body), ([(0.44, 0.48), (0.51, 0.48), (0.50, 0.05), (0.43, 0.05)], dark),
             ([(1.02, 0.48), (1.09, 0.48), (1.10, 0.05), (1.03, 0.05)], body), ([(1.14, 0.48), (1.21, 0.48), (1.22, 0.05), (1.15, 0.05)], dark),
             ([(0.26, 0.76), (0.20, 0.70), (0.16, 0.36), (0.20, 0.34), (0.24, 0.66)], body)]   # the tail
    for pts, c in parts:
        q = P(pts, ox, oy, flip=flip); dc.polygon(q, fill=c); dh.polygon(q, fill=205); dr.polygon(q, fill=48)
    for hx in (0.34, 0.47, 1.06, 1.18):                                                    # the hooves, blue-green
        q = P([(hx - 0.045, 0.08), (hx + 0.045, 0.08), (hx + 0.05, 0.0), (hx - 0.05, 0.0)], ox, oy, flip=flip); dc.polygon(q, fill=horn)

def dragon(ox, oy, flip):
    body = (230, 206, 136); scale = (196, 168, 96); horn = (90, 150, 190)
    parts = [(ellipse(0.72, 0.60, 0.44, 0.14), body),                                    # the body
             ([(1.05, 0.66), (1.22, 0.98), (1.32, 1.00), (1.20, 0.70), (1.08, 0.54)], body),   # the long neck
             ([(1.22, 0.96), (1.50, 1.00), (1.54, 0.94), (1.30, 0.88)], body),                 # the snake's head
             ([(1.30, 0.99), (1.40, 1.12), (1.44, 1.10), (1.36, 0.98)], horn),                 # the horn
             ([(0.30, 0.62), (0.18, 0.80), (0.10, 1.00), (0.16, 1.02), (0.24, 0.84), (0.34, 0.68)], body),  # the tail, curled up
             ([(1.00, 0.50), (1.06, 0.50), (1.10, 0.04), (1.02, 0.04)], body), ([(1.10, 0.50), (1.16, 0.50), (1.20, 0.04), (1.12, 0.04)], scale),
             ([(0.36, 0.50), (0.44, 0.50), (0.40, 0.10), (0.46, 0.0), (0.30, 0.0), (0.34, 0.10)], body),  # the eagle's legs behind
             ([(0.50, 0.50), (0.58, 0.50), (0.54, 0.10), (0.60, 0.0), (0.44, 0.0), (0.48, 0.10)], scale)]
    for pts, c in parts:
        q = P(pts, ox, oy, flip=flip); dc.polygon(q, fill=c); dh.polygon(q, fill=200); dr.polygon(q, fill=48)
    for k in range(6):                                                                     # its scales, a few darker marks
        q = P(ellipse(0.48 + k * 0.1, 0.60, 0.03, 0.05, 8), ox, oy, flip=flip); dc.polygon(q, fill=scale)

def rosette(cx, cy, r):
    for k in range(8):
        a = k * math.pi / 4
        pts = [(cx, cy), (cx + r * math.cos(a - 0.28), cy + r * math.sin(a - 0.28)), (cx + r * 1.05 * math.cos(a), cy + r * 1.05 * math.sin(a)),
               (cx + r * math.cos(a + 0.28), cy + r * math.sin(a + 0.28))]
        q = [(px * M, S - py * M) for px, py in pts]; dc.polygon(q, fill=(236, 236, 228)); dh.polygon(q, fill=190); dr.polygon(q, fill=50)
    q = [(px * M, S - py * M) for px, py in ellipse(cx, cy, r * 0.32, r * 0.32, 12)]; dc.polygon(q, fill=(226, 176, 60)); dh.polygon(q, fill=215)

# the rosettes: a band at the foot and one at the top of each tile, on a darker blue
for yb in (0.55, 11.45):
    dc.rectangle([0, S - (yb + 0.28) * M, S, S - (yb - 0.28) * M], fill=(12, 44, 108))
    for k in range(int(12 / 0.5) + 1):
        rosette(0.25 + k * 0.5, yb, 0.19)
    for yl in (yb - 0.3, yb + 0.3):                                                        # thin white lines either side
        dc.rectangle([0, S - (yl + 0.025) * M, S, S - (yl - 0.025) * M], fill=(226, 226, 216))
# five rows of animals between, aurochs and dragons by turns, each walking the same way along its row
for i, yr in enumerate((1.25, 3.25, 5.25, 7.25, 9.25)):
    for k in range(4):                                                                    # wide apart, the blue the greater part
        ox = 0.5 + k * 3.0 + (1.5 if i % 2 else 0.0)
        (aurochs if i % 2 == 0 else dragon)(ox % 12.0, yr, False)

col = col.filter(ImageFilter.GaussianBlur(0.6)); hgt = hgt.filter(ImageFilter.GaussianBlur(1.6)); rgh = rgh.filter(ImageFilter.GaussianBlur(0.8))
col.save(os.path.join(OUT, "ishtar_col.png")); hgt.save(os.path.join(OUT, "ishtar_h.png")); rgh.save(os.path.join(OUT, "ishtar_r.png"))
col.resize((512, 512), Image.LANCZOS).save(os.path.join(OUT, "ishtar_col_small.png"))
print("written", OUT)

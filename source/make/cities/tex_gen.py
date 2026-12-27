"""Textures no library has, for Babylon's render: the Ishtar Gate's glazed brick with its relief rows (aurochs and mushhushshu dragons),
its rosette band, a date palm's frond (leaflets cut out by alpha) and its bark (the diamond pattern of old leaf bases).
Each colour map comes with a height map turned into a normal map, so the relief catches the light.
    python3 tex_gen.py <out folder>"""
import sys, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
R = random.Random(7)


def normal_from_height(h, strength):
    """h: float array 0..1; OpenGL normal map (green up)"""
    gy, gx = np.gradient(h.astype(np.float32))
    nx, ny, nz = -gx * strength, gy * strength, np.ones_like(h, dtype=np.float32)
    ln = np.sqrt(nx * nx + ny * ny + nz * nz)
    n = np.stack([nx / ln, ny / ln, nz / ln], -1)
    return Image.fromarray(((n * 0.5 + 0.5) * 255).clip(0, 255).astype(np.uint8), "RGB")


# ---------------------------------------------------------------- the glazed wall: 4 m wide by 8 m tall, 256 px a metre
PX = 256
W, H = 4 * PX, 8 * PX
BW, BH = int(0.33 * PX), int(0.085 * PX)          # a brick 33 by 8.5 cm (Babylonian baked bricks were about 33 cm square in plan)
col = Image.new("RGB", (W, H))
hgt = Image.new("L", (W, H), 0)
cd, hd = ImageDraw.Draw(col), ImageDraw.Draw(hgt)
for row in range(H // BH + 1):
    off = (row % 2) * BW // 2
    for c in range(-1, W // BW + 2):
        x0, y0 = c * BW + off, row * BH
        v = R.uniform(-1, 1)
        base = (int(22 + 10 * v), int(64 + 16 * v), int(150 + 22 * v))      # lapis to cobalt, each brick its own
        if R.random() < 0.06:
            base = (int(36 + 8 * v), int(96 + 14 * v), int(176 + 14 * v))    # a few lighter, worn glaze
        cd.rectangle([x0 + 1, y0 + 1, x0 + BW - 2, y0 + BH - 2], fill=base)
        hd.rectangle([x0 + 2, y0 + 2, x0 + BW - 3, y0 + BH - 3], fill=150)
        hd.rectangle([x0 + 4, y0 + 3, x0 + BW - 5, y0 + BH - 4], fill=170)
# mortar between them, a dull bitumen grey
arr = np.array(col)
mask = np.array(hgt) == 0
arr[mask] = (58, 62, 70)
col = Image.fromarray(arr)
cd = ImageDraw.Draw(col)


def aurochs(d, h, x, y, s, flip=False):
    """a striding bull in profile, as on the gate: yellow body, blue-white horns, hooves and the hair of its mane"""
    def P(pts):
        return [((x + (-px if flip else px) * s), y + py * s) for px, py in pts]
    body = P([(-1.05, -0.05), (-0.95, -0.35), (-0.6, -0.48), (-0.1, -0.5), (0.35, -0.62), (0.62, -0.55), (0.78, -0.62), (0.98, -0.6),
              (1.12, -0.48), (1.1, -0.3), (0.98, -0.25), (0.86, -0.3), (0.72, -0.18), (0.6, 0.05), (0.55, 0.12), (-0.8, 0.12), (-1.0, 0.05)])
    d.polygon(body, fill=(214, 164, 62), outline=(120, 80, 24))
    h.polygon(body, fill=235)
    for lx, dx in ((-0.85, 0.06), (-0.62, -0.04), (0.38, 0.05), (0.56, -0.05)):          # four legs, striding
        leg = P([(lx - 0.07, 0.08), (lx + 0.07, 0.08), (lx + 0.06 + dx, 0.62), (lx - 0.05 + dx, 0.62)])
        d.polygon(leg, fill=(206, 156, 58), outline=(120, 80, 24)); h.polygon(leg, fill=225)
        hoof = P([(lx - 0.07 + dx, 0.6), (lx + 0.08 + dx, 0.6), (lx + 0.08 + dx, 0.68), (lx - 0.08 + dx, 0.68)])
        d.polygon(hoof, fill=(60, 110, 190)); h.polygon(hoof, fill=225)
    horn = P([(0.88, -0.6), (0.94, -0.86), (1.08, -0.98), (1.0, -0.84), (0.95, -0.62)])
    d.polygon(horn, fill=(232, 236, 240), outline=(90, 110, 150)); h.polygon(horn, fill=245)
    tail = P([(-1.02, -0.02), (-1.12, 0.2), (-1.08, 0.42), (-1.02, 0.42), (-1.04, 0.2), (-0.98, 0.0)])
    d.polygon(tail, fill=(196, 146, 52)); h.polygon(tail, fill=220)
    for k in range(7):                                                                    # the blue curls of the mane and belly
        cx, cy = 0.1 + k * 0.1, -0.42 + (k % 2) * 0.04
        q = P([(cx - 0.035, cy - 0.035), (cx + 0.035, cy + 0.035)])
        d.ellipse([min(q[0][0], q[1][0]), q[0][1], max(q[0][0], q[1][0]), q[1][1]], fill=(70, 120, 196))
    eye = P([(0.96, -0.5)])[0]
    d.ellipse([eye[0] - 2, eye[1] - 2, eye[0] + 2, eye[1] + 2], fill=(30, 30, 40))


def dragon(d, h, x, y, s, flip=False):
    """the mushhushshu: a scaled serpent body, a long neck and a horned serpent head, lion's forelegs, eagle's hind claws, a scorpion's tail"""
    def P(pts):
        return [((x + (-px if flip else px) * s), y + py * s) for px, py in pts]
    body = P([(-0.9, -0.1), (-0.7, -0.32), (-0.2, -0.36), (0.3, -0.34), (0.5, -0.42), (0.62, -0.78), (0.7, -1.0), (0.86, -1.08), (1.02, -1.04),
              (1.06, -0.98), (0.9, -0.95), (0.8, -0.86), (0.74, -0.62), (0.66, -0.3), (0.56, -0.05), (0.45, 0.08), (-0.7, 0.1)])
    d.polygon(body, fill=(238, 228, 200), outline=(120, 100, 60)); h.polygon(body, fill=235)
    for lx, dx in ((-0.62, 0.05), (-0.42, -0.05), (0.3, 0.05), (0.46, -0.04)):
        leg = P([(lx - 0.06, 0.06), (lx + 0.06, 0.06), (lx + 0.05 + dx, 0.6), (lx - 0.05 + dx, 0.6)])
        d.polygon(leg, fill=(228, 214, 180), outline=(120, 100, 60)); h.polygon(leg, fill=225)
        claw = P([(lx - 0.08 + dx, 0.58), (lx + 0.09 + dx, 0.58), (lx + 0.1 + dx, 0.66), (lx - 0.1 + dx, 0.66)])
        d.polygon(claw, fill=(214, 164, 62)); h.polygon(claw, fill=225)
    tail = P([(-0.88, -0.08), (-1.06, -0.3), (-1.08, -0.58), (-0.98, -0.66), (-1.0, -0.5), (-0.98, -0.32), (-0.84, -0.14)])
    d.polygon(tail, fill=(230, 214, 180), outline=(120, 100, 60)); h.polygon(tail, fill=225)
    horn = P([(0.92, -1.06), (0.98, -1.26), (1.04, -1.08)])
    d.polygon(horn, fill=(214, 164, 62)); h.polygon(horn, fill=240)
    tongue = P([(1.06, -0.99), (1.16, -0.97), (1.06, -0.96)])
    d.polygon(tongue, fill=(180, 60, 40))
    for k in range(9):                                                                     # the scales, as small yellow marks
        cx, cy = -0.6 + k * 0.13, -0.2
        q = P([(cx - 0.03, cy - 0.03), (cx + 0.03, cy + 0.03)])
        d.ellipse([min(q[0][0], q[1][0]), q[0][1], max(q[0][0], q[1][0]), q[1][1]], fill=(214, 170, 80))


hd = ImageDraw.Draw(hgt)
s = 0.62 * PX                                    # an animal about 1.4 m long
for i in range(2):                               # two beasts in each row across the 4 m tile, facing the passage
    aurochs(cd, hd, int(1.0 * PX + i * 2 * PX), int(2.2 * PX), s)
    dragon(cd, hd, int(1.0 * PX + i * 2 * PX), int(6.1 * PX), s)
# the rosette band near the top of each storey: white petals round a yellow heart, on the blue
def rosette(d, h, cx, cy, r):
    for k in range(12):
        a = k * math.pi / 6
        px, py = cx + math.cos(a) * r * 0.62, cy + math.sin(a) * r * 0.62
        d.ellipse([px - r * 0.3, py - r * 0.3, px + r * 0.3, py + r * 0.3], fill=(240, 238, 228), outline=(120, 130, 150))
        h.ellipse([px - r * 0.3, py - r * 0.3, px + r * 0.3, py + r * 0.3], fill=230)
    d.ellipse([cx - r * 0.36, cy - r * 0.36, cx + r * 0.36, cy + r * 0.36], fill=(222, 176, 60), outline=(120, 90, 30))
    h.ellipse([cx - r * 0.36, cy - r * 0.36, cx + r * 0.36, cy + r * 0.36], fill=250)
for yb in (int(0.35 * PX), int(4.35 * PX)):
    for k in range(10):
        rosette(cd, hd, int((k + 0.5) * W / 10), yb, int(0.16 * PX))
col.save(os.path.join(OUT, "glaze_diff.png"))
h = np.array(hgt.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32) / 255.0
normal_from_height(h, 6.0).save(os.path.join(OUT, "glaze_nor.png"))
rough = (0.22 + (1 - h) * 0.5).clip(0, 1)                       # the glaze shines, the mortar does not
Image.fromarray((rough * 255).astype(np.uint8), "L").save(os.path.join(OUT, "glaze_rough.png"))

# ---------------------------------------------------------------- a date palm's frond: a long rachis, leaflets in V along both sides
FW, FH = 512, 2048
fr = Image.new("RGBA", (FW, FH), (0, 0, 0, 0))
fd = ImageDraw.Draw(fr)
cx = FW // 2
for i in range(140):
    t = i / 139.0
    y = int(60 + t * (FH - 120))
    L = int((0.35 + 0.65 * math.sin(min(1, t * 1.15) * math.pi * 0.95)) * FW * 0.46)   # shortest at the base and the tip
    if t < 0.12:
        L = int(L * 0.45)                                                                # the spines near the base
    for side in (-1, 1):
        ang = math.radians(28 + R.uniform(-6, 6))
        ex, ey = cx + side * L * math.cos(ang), y - L * math.sin(ang) * 0.5
        g = R.randint(-12, 12)
        c = (52 + g, 96 + g + int(30 * t), 38 + g // 2, 255)
        wdt = 5 if t > 0.12 else 2
        fd.line([(cx, y), (ex, ey)], fill=c, width=wdt)
        fd.line([(cx + side * 2, y - 1), (ex - side * 1, ey - 2)], fill=(min(255, c[0] + 40), min(255, c[1] + 40), c[2] + 10, 255), width=1)
fd.line([(cx, 30), (cx, FH - 40)], fill=(150, 140, 80, 255), width=7)                    # the rachis
fr.save(os.path.join(OUT, "frond.png"))

# ---------------------------------------------------------------- a date palm's bark: the overlapping diamond scars of old leaf bases
BWd = 512
bk = Image.new("RGB", (BWd, BWd), (98, 82, 62))
bh = Image.new("L", (BWd, BWd), 90)
bd, bhd = ImageDraw.Draw(bk), ImageDraw.Draw(bh)
for row in range(-1, 9):
    for c in range(-1, 9):
        x = c * 64 + (row % 2) * 32
        y = row * 64
        v = R.randint(-18, 18)
        pts = [(x, y - 30), (x + 30, y), (x, y + 34), (x - 30, y)]
        bd.polygon(pts, fill=(112 + v, 92 + v, 66 + v), outline=(58, 46, 34))
        bhd.polygon(pts, fill=170 + v)
        bd.line([(x - 22, y + 4), (x + 22, y + 4)], fill=(70, 56, 40), width=3)
bk = bk.filter(ImageFilter.GaussianBlur(0.8))
bk.save(os.path.join(OUT, "bark_diff.png"))
normal_from_height(np.array(bh.filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255.0, 4.0).save(os.path.join(OUT, "bark_nor.png"))
print("textures written to", OUT)

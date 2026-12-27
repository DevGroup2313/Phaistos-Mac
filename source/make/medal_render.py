"""Phaistos's gold, painted as Vocatio's compass is painted (28 November 2026).

Her words: "I want the gold to be defined, sharpened and refined. I want to see the texture and the definition of the 3D designs. I want
you to match the Compass from the Vocatio page from Ingenium and the other pages and how amazing, light and truly 3D and realistic
everything looked"; and before: "The weird gray shading and overgloss dark gold look of the 3D designs all look fake and cheap".

So the gold is no longer lit by gold_render.py's dark studio. It is lit by the compass's own light, ported here line for line from the
compass's painter (modules/r290.js: vcEnv, vcWin, vcTone, vcEnamel, vcN and the medallions' vcMedalUrl): a soft bright sky, a floor
below, the camera behind the eye, a large window above on the left whose reflection is a crisp pane, a slim light on the right, and the
thin dark horizon line that gives polished metal its definition. Gold is that room reflected in gold.

Each page's drawing becomes a medallion made as Vocatio's medallions are made: a milled gold edge (ribs, as a coin's), a polished bevel,
a sunken groove, and a domed face of enamel over an engine-turned guilloche (waved rings and a fine sunburst seen through the glaze),
the drawing raised on it in polished gold, its edge engraved so it reads at any size. By day the enamel is pearl; by night black, for
the black and gold she asked for. The logo is never in a holder: it is painted alone, the Carved Phi in polished gold, and its frames
move the window's reflection across it, so it glistens as it turns.

    python3 medal_render.py <out dir> <layers pickle> [logo key]
writes  logo_frames.webp  (32 frames of 480: 0 at rest, 1 to 23 the light passing), logo_1024.png,
        emblem_<name>.png (640, by day), emblem_<name>_n.png (640, by night)
"""
import os, pickle, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gold_render as G  # noqa: E402  (its relief: the drawing's layers as a height field)


def nrm(v):
    v = np.array(v, float); return v / np.linalg.norm(v)


L0 = nrm([-.5, -.62, .6])


def frame(L):
    e1 = nrm([-L[2], 0, L[0]]); e2 = np.cross(L, e1); return e1, e2


def S(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def win(x, y, z, L):
    e1, e2 = frame(L)
    on = (x * L[0] + y * L[1] + z * L[2]) >= .6
    a = np.abs(x * e1[0] + y * e1[1] + z * e1[2]); b = np.abs(x * e2[0] + y * e2[1] + z * e2[2])
    return on * (1 - S(.17, .215, a)) * (1 - S(.25, .3, b))


def env(x, y, z, nt, L=L0):
    """the room the metal reflects (vcEnv): a soft sky above, the floor below, the camera behind the eye, the window, a slim light"""
    up = -y
    if nt:
        a = .22 + .2 * S(-.2, .85, up); r, g, b = a * .92, a * .9, a * 1.22; f = S(0, .7, -up); r, g, b = r - f * .15, g - f * .14, b - f * .18
    else:
        a = .86 + .13 * S(-.2, .9, up); r, g, b = a * .985, a * .98, a * 1.0; f = S(-.05, .65, -up) * FLOOR; r, g, b = r - f * .4, g - f * .4, b - f * .36
    hz = (1 - S(.1, .28, np.abs(y))) * (1 - S(.5, .78, z)) * .85; hd = .07 if nt else HORIZON
    r, g, b = r + (hd - r) * hz, g + (hd - g) * hz, b + (hd * 1.12 - b) * hz
    cam = S(.88, .975, z) * .8; cd = .1 if nt else .5
    r, g, b = r + (cd - r) * cam, g + (cd - g) * cam, b + (cd * 1.08 - b) * cam
    k = win(x, y, z, L); r, g, b = r + k * 1.3, g + k * 1.3, b + k * 1.34
    fs = S(.55, .72, x) * (1 - S(.25, .5, np.abs(y + .1)))
    r, g, b = r + fs * (.55 if nt else .6), g + fs * (.53 if nt else .6), b + fs * (.68 if nt else .64)
    return np.stack([np.maximum(r, 0), np.maximum(g, 0), np.maximum(b, 0)], -1)


def tone(v):
    return np.where(v < .8, np.maximum(v, 0), .8 + .2 * (1 - np.exp(-(v - .8) * 5)))


# polished yellow gold, as the compass's silver is (vcSilver) but with gold's colour: light, never brown
GOLD = np.array([1.0, .825, .49])
# 29 November 2026, her words: "I want the gold to be more light and a champagne colour instead of the darker gold that it is if the gold 3D
# design look is to remain", with Light blue her palette: champagne gold, lit in a lighter studio (a paler floor, a softer horizon line)
CHAMPAGNE = np.array([1.0, .872, .595])   # (29 November, later: "The champagne gold looks more like silver than gold": warmer, still light)
FLOOR, HORIZON = .62, .46
GOLD = CHAMPAGNE
# (29 November, later: "I want the silver look built-in as a second option": the first champagne, which read as silver, in a neutral light)
METALS_OUT = {"": (CHAMPAGNE, np.array([1.0, .975, .92])), "_s": (np.array([1.0, .915, .755]), np.array([1.0, 1.0, 1.0]))}
# each medallion's face, by palette: pale-blue porcelain for Light blue, rose pearl for Blush; by night (3.15, her words, 1 December 2026:
# "Please make the fills in of the gold medallions navy blue and red instead of black") navy enamel for Light blue, deep red for Blush
FACES = {"": np.array([.905, .948, .992]), "_b": np.array([1.0, .948, .95]), "_n": np.array([.052, .105, .215]), "_bn": np.array([.30, .042, .075])}
NIGHT = ("_n", "_bn")


def reflect(n):
    nx, ny, nz = n[..., 0], n[..., 1], n[..., 2]; d = 2 * nz
    return d * nx, d * ny, d * nz - 1


WARMTH = np.array([1.0, .975, .92])   # the light the metal is seen in: a warm light makes champagne read as gold, not silver


def metal(n, nt, L=L0, F=None):
    F = GOLD if F is None else F   # (read when it paints, so a new gold takes effect)
    x, y, z = reflect(n); return tone(env(x, y, z, nt, L) * WARMTH * F)


def enamel(n, base, nt, L=L0):
    """glazed enamel (vcEnamel), its glaze's reflections kept warm (never a grey or lilac cast) and the window's pane soft on a large dome"""
    nx, ny, nz = n[..., 0], n[..., 1], n[..., 2]
    dl = nx * L[0] + ny * L[1] + nz * L[2]
    df = (.62 + .5 * np.maximum(dl, 0)) if nt else (.8 + .26 * np.maximum(dl, 0))
    x, y, z = reflect(n); E = env(x, y, z, nt, L) * (np.array([1, .95, .84]) if nt else np.array([1, .985, .95]))
    fr = .035 + .5 * (1 - nz) ** 5; k = win(x, y, z, L)
    pane = np.array([.13, .12, .1]) if nt else np.array([.26, .255, .24])
    return tone(base * df[..., None] + E * fr[..., None] + k[..., None] * pane)


def vn(a, b, ph):
    """a normal from a slope across the ring (a, outward) and along it (b) (vcN)"""
    c, s = np.cos(ph), np.sin(ph); sa, ca, sb, cb = np.sin(a), np.cos(a), np.sin(b), np.cos(b)
    return np.stack([sa * c - sb * s, sa * s + sb * c, ca * cb], -1)


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def medal(H, cover, nt, N=1024, art=.6, face=None):
    """a medallion of N points: milled edge, bevel, groove, a domed enamel face over guilloche, the drawing raised in polished gold"""
    yy, xx = np.mgrid[0:N, 0:N]
    c = N / 2; x = (xx + .5 - c) / c; y = (yy + .5 - c) / c; r = np.sqrt(x * x + y * y); ph = np.arctan2(y, x)
    R, EDGE, BEZ, GRV = 1.0, .925, .82, .785
    out = np.zeros((N, N, 3)); alpha = (r <= R).astype(float)
    # the milled edge: 72 ribs
    m = (r >= EDGE) & (r <= R)
    t = (R - r) / (R - EDGE); a = 1.05 * (1 - 2 * t); q = ph * 72 / (2 * np.pi); q -= np.floor(q); b = (2 * q - 1) * .75
    col = metal(vn(a, b, ph), 0 if nt else 0) * (.8 + .2 * np.sin(np.pi * q))[..., None]
    out[m] = col[m]
    # the polished bevel
    m = (r >= BEZ) & (r < EDGE); t = (EDGE - r) / (EDGE - BEZ); a = .95 * (1 - 2 * t) + .12
    out[m] = metal(vn(a, 0 * r, ph), 0)[m]
    # the groove
    m = (r >= GRV) & (r < BEZ); t = (BEZ - r) / (BEZ - GRV); a = -.75 + 1.5 * t
    out[m] = (metal(vn(a, 0 * r, ph), 0) * (.46 + .3 * np.abs(2 * t - 1))[..., None])[m]
    # the dome: enamel over guilloche (waved rings and a fine sunburst)
    m = r < GRV
    dome = np.arcsin(np.minimum(.98, (r / GRV) * .52))
    gw = .5 + .5 * np.cos(2 * np.pi * (r * 46 + .85 * np.sin(ph * 10))); sb = .5 + .5 * np.cos(ph * 96)
    pf = 1 + .11 * (gw - .5) + .05 * (sb - .5)
    base = face if face is not None else (np.array([.075, .072, .07]) if nt else np.array([1.0, .975, .915]))   # the face: by palette, or black enamel by night
    n_d = vn(dome, 0 * r, ph)
    face = enamel(n_d, base[None, None, :] * pf[..., None], nt)
    out[m] = face[m]
    # the drawing raised in polished gold, fitted to the dome's middle
    if H is not None:
        S0 = H.shape[0]; s = int(N * art); off = (N - s) // 2
        Hi = np.asarray(Image.fromarray((np.clip(H, 0, 1) * 65535).astype(np.uint16)).resize((s, s), Image.BILINEAR), float) / 65535
        Ci = np.asarray(Image.fromarray((np.clip(cover, 0, 1) * 255).astype(np.uint8)).resize((s, s), Image.BILINEAR), float) / 255
        h = np.zeros((N, N)); cv = np.zeros((N, N)); h[off:off + s, off:off + s] = Hi; cv[off:off + s, off:off + s] = Ci
        gy, gx = np.gradient(h); k = 34.0 * (N / 1024)
        nn = unit(np.stack([n_d[..., 0] - gx * k, n_d[..., 1] - gy * k, n_d[..., 2]], -1))
        g = metal(nn, 0)
        cgy, cgx = np.gradient(cv); edge = np.clip(np.sqrt(cgx * cgx + cgy * cgy) * N / 1024 * 9, 0, 1)
        cut = 1 - (.38 if not nt else .5) * edge * (1 - S(.35, .7, cv))
        mm = S(.05, .5, cv)[..., None]
        out = np.where((r < GRV)[..., None], (out + (g - out) * mm) * cut[..., None], out)
    # supersampled: painted at N, kept as RGBA
    return np.concatenate([np.clip(out, 0, 1), alpha[..., None]], -1)


def logo(H, cover, L=L0):
    """the logo alone, in polished gold through the compass's light: no medallion, nothing behind it"""
    gy, gx = np.gradient(H); N = H.shape[0]; k = 34.0 * (N / 1024)
    n = unit(np.stack([-gx * k, -gy * k, np.ones_like(H)], -1))
    g = metal(n, 0, L)
    lum = (cover > .5)
    edge = np.clip(np.sqrt(np.sum(np.stack(np.gradient(cover), -1) ** 2, -1)) * 9, 0, 1)
    g = g * (1 - .25 * edge)[..., None]
    return np.concatenate([np.clip(g, 0, 1), cover[..., None]], -1)


def img(a, size):
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8), "RGBA")
    return im.resize((size, size), Image.LANCZOS)


def letter(ch, N=1024, font=None):
    """a house's initial as a relief: Cormorant's capital, its edges rounded, for a medallion (as Vocatio's numerals are raised)"""
    from PIL import ImageDraw, ImageFont, ImageFilter
    font = font or os.path.join(HERE, "cormorant600.ttf")
    m = Image.new("L", (N, N), 0); d = ImageDraw.Draw(m); f = ImageFont.truetype(font, int(N * .78))
    bb = d.textbbox((0, 0), ch, font=f); w, h = bb[2] - bb[0], bb[3] - bb[1]
    d.text(((N - w) / 2 - bb[0], (N - h) / 2 - bb[1]), ch, font=f, fill=255)
    cover = np.asarray(m, float) / 255
    H = np.asarray(m.filter(ImageFilter.GaussianBlur(N / 90)), float) / 255
    H = np.clip((H - .15) / .85, 0, 1) ** .7 * (cover > .02)
    return H, cover


def houses(out, size=192):
    """the five houses of Mentes (Velox, Scriba, Magister, Faber, Oracle), each a medallion with its initial raised in gold"""
    global GOLD, WARMTH
    for ch in "VSMFO":
        H, cover = letter(ch)
        for msuf, (F, Wm) in METALS_OUT.items():
            GOLD, WARMTH = F, Wm
            for suf, face in FACES.items():
                img(medal(H, cover, suf in NIGHT, art=.5, face=face), size).save(os.path.join(out, "house_%s%s%s.webp" % (ch, msuf, suf)), "WEBP", lossless=True, quality=100, method=6)


if __name__ == "__main__":
    global_names = None
    out, cache = sys.argv[1], sys.argv[2]; key = sys.argv[3] if len(sys.argv) > 3 else "phi"
    os.makedirs(out, exist_ok=True)
    if "--houses" in sys.argv:
        houses(out); print("houses"); sys.exit(0)
    masks = pickle.load(open(cache, "rb"))
    # (a cache kept as 8-bit pictures is turned back into the painter's floats)
    def _f(a):
        return a.astype(np.float64) / 255 if getattr(a, "dtype", None) == np.uint8 else a
    masks = {n: ([(z, _f(a), fl) for z, a, fl in lay], _f(flat)) for n, (lay, flat) in masks.items()}
    only = sys.argv[4].split(",") if len(sys.argv) > 4 else None
    # the medallions, by day and by night
    for k in ("chat", "code", "models", "blend", "guide", "settings"):
        if only and k not in only:
            continue
        lay, flat = masks[k]
        H, cover = G.relief(lay, 1024, 10)
        for msuf, (F, Wm) in METALS_OUT.items():
            GOLD, WARMTH = F, Wm
            for suf, face in FACES.items():
                img(medal(H, cover, suf in NIGHT, face=face), 480).save(os.path.join(out, "emblem_%s%s%s.webp" % (k, msuf, suf)), "WEBP", lossless=True, quality=100, method=6)
        print("medallion", k)
    if only and "logo" not in only:
        sys.exit(0)
    # the logos: the Carved Phi, and the Golden Tripod (her backup) without its drawn flame, whose place a live fire takes in the app;
    # at rest, then the window's reflection passing across (the light swung from the left to the right and back to rest)
    for name, key, skip in (("logo", "logo", None), ("tripod", "tripod", 2)):
        if key not in masks:
            continue
        lay, flat = masks[key]
        if skip is not None:
            lay = [l for i, l in enumerate(lay) if i != skip]
        H, cover = G.relief(lay, 1024, 14)
        for msuf, (F, Wm) in METALS_OUT.items():
            GOLD, WARMTH = F, Wm
            frames = []
            for i in range(32):
                if 1 <= i <= 23:
                    t = (i - 1) / 22.0; ang = -0.55 + 1.1 * t
                    L = nrm([np.sin(ang) * .78, -.62, np.cos(ang) * .78])
                else:
                    L = L0
                frames.append(img(logo(H, cover, L), 480))
            strip = Image.new("RGBA", (480 * 32, 480))
            for i, f in enumerate(frames):
                strip.paste(f, (480 * i, 0))
            strip.save(os.path.join(out, "%s_frames%s.webp" % (name, msuf)), "WEBP", lossless=True, quality=100, method=6)
            if msuf == "":
                img(logo(H, cover), 1024).save(os.path.join(out, "%s_1024.png" % name), "PNG", optimize=True)
        print(name)

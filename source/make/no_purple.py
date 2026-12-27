"""No purple in Phaistos (28 November 2026).

Her words: "I don't want to see any purple inside of Phaistos, please take this seriously!"

Phaistos is made from Ingenium's Gift edition, and Ingenium is purple through and through. So every colour the page writes is
read, in every way the page writes one (#rgb to #rrggbbaa, rgb() and rgba(), hsl() and hsla(), %23 inside the pictures written
as text, colour names after fill, stroke and color), and so is every picture the page carries inside itself (SVG text, base64
SVG, PNG, WebP, JPEG). Whatever is purple, from blue-violet to mauve, moves to Phaistos's warm palette:
  - a strong purple goes to the palette's own stops by its lightness (white, the soft yellow, the gold edge, the greys, the ink),
    as make_phaistos.py has always done;
  - a greyish lilac (the metals, the shadows, the night's surfaces) goes to a warm grey of the same lightness, so depth stays;
  - a picture's purple pixels go to gold of the same lightness (in CIELAB), so its shading and its 3D stay as they were.
Then the page is read again with check(), and make_phaistos.py stops if any purple is left where it could be seen.
"""
import base64, colorsys, io, re

LO, HI = 230.0, 332.0      # purple's hues, in degrees, from the indigo side of blue (past 230) to mauve (pink begins past 330)
SEEN = 6                   # the least difference between a colour's strongest and weakest channel (out of 255) still seen as a tint
GOLD_H = 86.0              # CIELAB hue of Phaistos's gold, for pictures

COLOUR_NAMES = {"purple": (128, 0, 128), "violet": (238, 130, 238), "indigo": (75, 0, 130), "orchid": (218, 112, 214),
                "plum": (221, 160, 221), "magenta": (255, 0, 255), "fuchsia": (255, 0, 255), "lavender": (230, 230, 250),
                "thistle": (216, 191, 216), "mediumpurple": (147, 112, 219), "blueviolet": (138, 43, 226), "darkviolet": (148, 0, 211),
                "darkorchid": (153, 50, 204), "mediumorchid": (186, 85, 211), "rebeccapurple": (102, 51, 153), "darkmagenta": (139, 0, 139),
                "slateblue": (106, 90, 205), "darkslateblue": (72, 61, 139), "mediumslateblue": (123, 104, 238)}


def hue_of(r, g, b):
    return colorsys.rgb_to_hls(r / 255, g / 255, b / 255)[0] * 360


# 3.9 (30 November 2026): colours she asked for by name, kept as they are wherever they are written (Schedae's lavender, wisteria,
# hydrangea and orchid papers and their night faces; her words: "I want a lavender colour added to Phaistos' sticky notes colour shades
# with its own Night mode colour, add the purple colour shades from Ingenium's sticky notes. I want the Wisteria shade and the Aubergine
# or dark plum from Clavis to also be added"). make_phaistos.py fills it with those papers' exact colours and nothing else.
ALLOW = set()


def is_purple(r, g, b):
    if (r, g, b) in ALLOW:
        return False
    return max(r, g, b) - min(r, g, b) >= SEEN and LO <= hue_of(r, g, b) <= HI


def warm_grey(r, g, b):
    """a greyish lilac, as a neutral grey of the same lightness: dark ones with no hue at all (a dark yellowish grey reads as olive
    green), light ones with only the faintest warmth"""
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    warmth = min(s, 0.12) * 0.45 * max(0.0, min(1.0, (l - 0.55) / 0.35))
    x = colorsys.hls_to_rgb(32 / 360, l, warmth)
    return tuple(round(v * 255) for v in x)


class Palette:
    """what a purple becomes: stops(L) is make_phaistos.py's by_lightness, giving '#rrggbb'"""

    def __init__(self, stops):
        self.stops = stops

    def new(self, r, g, b):
        if not is_purple(r, g, b):
            return None
        h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        if max(r, g, b) - min(r, g, b) >= 48 and s > 0.25:
            x = self.stops(l).lstrip("#")
            return tuple(int(x[i:i + 2], 16) for i in (0, 2, 4))
        return warm_grey(r, g, b)


HEX = re.compile(r"(?<![0-9A-Za-z&_])#([0-9a-fA-F]{8}|[0-9a-fA-F]{6})(?![0-9A-Za-z_])")
HEX_URL = re.compile(r"(?:(?<=['\"=:,(])|(?<=%22)|(?<=%27)|(?<=%3A))%23([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])")
RGB = re.compile(r"(rgba?\(\s*)(\d{1,3})(\s*,\s*|\s+)(\d{1,3})(\s*,\s*|\s+)(\d{1,3})(?![\d.%])")
HSL = re.compile(r"(hsla?\(\s*)(-?\d+(?:\.\d+)?)(deg)?(\s*,\s*|\s+)(\d+(?:\.\d+)?)%(\s*,\s*|\s+)(\d+(?:\.\d+)?)%")
NAMED = re.compile(r"(?i)((?:fill|stroke|stop-color|flood-color|lighting-color|color|background|background-color|border-color|outline-color)"
                   r"\s*(?:=\s*[\"']?|:\s*))(" + "|".join(sorted(COLOUR_NAMES, key=len, reverse=True)) + r")(?![\w-])")


TRIPLE = re.compile(r"(--[\w-]+\s*:\s*|([\"']))(\d{1,3})(\s*,\s*)(\d{1,3})(\s*,\s*)(\d{1,3})(?=\s*(?:[;}!]|\2))")


def hexs(rgb):
    return "%02x%02x%02x" % rgb


def text(s, pal, svg=False):
    """every colour written in s, moved off purple"""
    def hx(m):
        h = m.group(1)
        rgb = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        n = pal.new(*rgb)
        return m.group(0) if n is None else "#" + hexs(n) + h[6:]
    s = HEX.sub(hx, s)

    def ux(m):
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        n = pal.new(*(int(h[i:i + 2], 16) for i in (0, 2, 4)))
        return m.group(0) if n is None else "%23" + hexs(n)
    s = HEX_URL.sub(ux, s)

    def rg(m):
        rgb = tuple(int(m.group(i)) for i in (2, 4, 6))
        if max(rgb) > 255:
            return m.group(0)
        n = pal.new(*rgb)
        if n is None:
            return m.group(0)
        return m.group(1) + str(n[0]) + m.group(3) + str(n[1]) + m.group(5) + str(n[2])
    s = RGB.sub(rg, s)

    def hs(m):
        h, sa, li = float(m.group(2)), float(m.group(5)) / 100, float(m.group(7)) / 100
        if sa > 1 or li > 1:
            return m.group(0)
        x = colorsys.hls_to_rgb((h % 360) / 360, li, sa)
        n = pal.new(*(round(v * 255) for v in x))
        if n is None:
            return m.group(0)
        H, L, S = colorsys.rgb_to_hls(*(v / 255 for v in n))
        return m.group(1) + "%g" % round(H * 360, 1) + (m.group(3) or "") + m.group(4) + "%g%%" % round(S * 100, 1) + m.group(6) + "%g%%" % round(L * 100, 1)
    s = HSL.sub(hs, s)

    def nm(m):
        n = pal.new(*COLOUR_NAMES[m.group(2).lower()])
        return m.group(0) if n is None else m.group(1) + "#" + hexs(n)
    s = NAMED.sub(nm, s)

    def tri(m):
        rgb = tuple(int(m.group(i)) for i in (3, 5, 7))
        if max(rgb) > 255:
            return m.group(0)
        n = pal.new(*rgb)
        if n is None:
            return m.group(0)
        return m.group(1) + str(n[0]) + m.group(4) + str(n[1]) + m.group(6) + str(n[2])
    s = TRIPLE.sub(tri, s)
    return s


# ---------------- pictures ----------------
def _np():
    import numpy as np
    return np


def _lab(rgb):
    np = _np()
    lin = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    xyz = lin @ M.T / np.array([0.95047, 1.0, 1.08883])
    d = 6 / 29
    f = np.where(xyz > d ** 3, np.cbrt(xyz), xyz / (3 * d * d) + 4 / 29)
    return 116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])


def _rgb(L, a, b):
    np = _np()
    fy = (L + 16) / 116
    fx, fz = fy + a / 500, fy - b / 200
    d = 6 / 29
    inv = lambda t: np.where(t > d, t ** 3, 3 * d * d * (t - 4 / 29))
    xyz = np.stack([inv(fx), inv(fy), inv(fz)], -1) * np.array([0.95047, 1.0, 1.08883])
    M = np.array([[0.4124564, 0.3575761, 0.1804375], [0.2126729, 0.7151522, 0.0721750], [0.0193339, 0.1191920, 0.9503041]])
    lin = xyz @ np.linalg.inv(M).T
    return np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.power(np.clip(lin, 0, None), 1 / 2.4) - 0.055)


def _hue(rgb):
    np = _np()
    mx, mn = rgb.max(-1), rgb.min(-1)
    c = mx - mn
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    return np.where(c > 1e-9, h, -1), c


def _weights(rgb, alpha):
    """inside purple's hues (1): the pixel turns gold; just outside them (between 0 and 1): it only loses some of its colour, keeping
    its own hue (a blend toward gold would pass through purple on its way); elsewhere (0): untouched"""
    np = _np()
    h, c = _hue(rgb)
    inside = (h >= LO) & (h <= HI) & (c * 255 >= 2) & (alpha > 0)
    near = np.clip((h - (LO - 10)) / 10, 0, 1) * np.clip(((HI + 10) - h) / 10, 0, 1)
    near = np.where(inside | (c * 255 < 2) | (alpha == 0), 0, near)
    return inside, near


def _gold(rgb):
    """pixels (N x 3, 0..1) as gold of the same lightness (CIELAB), their colour a little softer, kept within what a screen shows"""
    np = _np()
    L, A, B = _lab(rgb)
    C = np.hypot(A, B) * 0.8
    hg = np.deg2rad(GOLD_H)
    out = _rgb(L, C * np.cos(hg), C * np.sin(hg))
    bad = ((out < -1e-4) | (out > 1 + 1e-4)).any(-1)
    if bad.any():
        Lb, Cb = L[bad], C[bad]
        lo, hi = np.zeros(Lb.shape), np.ones(Lb.shape)
        for _ in range(12):
            mid = (lo + hi) / 2
            o = _rgb(Lb, Cb * mid * np.cos(hg), Cb * mid * np.sin(hg))
            ok = ((o >= -1e-4) & (o <= 1 + 1e-4)).all(-1)
            lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
        out[bad] = _rgb(Lb, Cb * lo * np.cos(hg), Cb * lo * np.sin(hg))
    return np.clip(out, 0, 1)


def _seen_purple(arr):
    np = _np()
    h, c = _hue(arr[..., :3].astype(np.float64) / 255)
    return (c * 255 >= SEEN - 0.5) & (h >= LO) & (h <= HI) & (arr[..., 3] > 0)


def recolour_array(arr):
    """an RGBA uint8 array with its purple pixels turned to gold of the same lightness; None when it holds no purple"""
    np = _np()
    new = _recolour_once(arr)
    if new is None:
        return None
    # a pixel the rounding to whole numbers carried back inside purple's hues (a near-white, a near-black, an edge) turns gold too
    for _ in range(3):
        hit = _seen_purple(new)
        if not hit.any():
            break
        px = new[hit][:, :3].astype(np.float64) / 255
        new[hit, :3] = np.round(_gold(px) * 255).astype(np.uint8)
    return new


def _recolour_once(arr):
    np = _np()
    rgb = arr[..., :3].astype(np.float64) / 255
    inside, near = _weights(rgb, arr[..., 3])
    if not inside.any():
        return None
    w = inside.astype(np.float64)
    L, A, B = _lab(rgb)
    C = np.hypot(A, B) * 0.8
    hg = np.deg2rad(GOLD_H)
    out = _rgb(L, C * np.cos(hg), C * np.sin(hg))
    bad = ((out < -1e-4) | (out > 1 + 1e-4)).any(-1) & (w > 0)
    if bad.any():
        Lb, Cb = L[bad], C[bad]
        lo, hi = np.zeros(Lb.shape), np.ones(Lb.shape)
        for _ in range(12):
            mid = (lo + hi) / 2
            o = _rgb(Lb, Cb * mid * np.cos(hg), Cb * mid * np.sin(hg))
            ok = ((o >= -1e-4) & (o <= 1 + 1e-4)).all(-1)
            lo, hi = np.where(ok, mid, lo), np.where(ok, hi, mid)
        out[bad] = _rgb(Lb, Cb * lo * np.cos(hg), Cb * lo * np.sin(hg))
    out = np.clip(out, 0, 1)
    res = rgb * (1 - w[..., None]) + out * w[..., None]
    # just outside purple's hues: towards the pixel's own grey, its hue unchanged (only the channels' differences shrink)
    grey = rgb.mean(-1, keepdims=True)
    res = np.where(near[..., None] > 0, grey + (rgb - grey) * (1 - 0.6 * near[..., None]), res)
    new = arr.copy()
    new[..., :3] = np.round(res * 255).astype(np.uint8)
    return new


def recolour_picture(blob, mime):
    """the same picture in the same kind of file with no purple in it; None when it had none"""
    from PIL import Image
    np = _np()
    im = Image.open(io.BytesIO(blob))
    if getattr(im, "n_frames", 1) > 1:
        return None
    arr = np.asarray(im.convert("RGBA"))
    new = recolour_array(arr)
    if new is None:
        return None
    out = Image.fromarray(new, "RGBA")
    buf = io.BytesIO()
    if mime == "image/png":
        if im.mode in ("RGB", "L", "P") and (arr[..., 3] == 255).all():
            out = out.convert("RGB")
        out.save(buf, "PNG", optimize=True)
    elif mime == "image/webp":
        out.save(buf, "WEBP", lossless=True, quality=100, method=6)   # lossy WebP would bring tinted fringes back
    elif mime in ("image/jpeg", "image/jpg"):
        # 3.53 (18 December 2026): a recoloured photograph is kept as lossless WebP, not PNG. Saved as PNG, the Quiet Screen's
        # landscapes grew five to six times (La Citadelle's night from 421 KB to 2,519 KB) and Phaistos passed GitHub's limit for one
        # file; lossless WebP keeps every pixel exactly as PNG did, about a third smaller (31 pictures: 13.0 MB as PNG, 8.9 MB).
        # JPEG was tried and refused: even at full colour and quality 100 its noise leaves pixels the purple check finds.
        if (np.asarray(out)[..., 3] == 255).all():
            out = out.convert("RGB")
        out.save(buf, "WEBP", lossless=True, quality=100, method=6)   # JPEG would bring tinted fringes back
        return buf.getvalue(), "image/webp"
    else:
        return None
    return buf.getvalue(), mime


DATA_B64 = re.compile(r"data:(image/(?:svg\+xml|png|jpeg|jpg|webp))(;charset=[\w-]+)?;base64,([A-Za-z0-9+/]+={0,2})")


def pictures(s, pal, log=None):
    """every picture the page holds as base64, moved off purple; returns the page and how many pictures changed"""
    count = [0, 0]

    def one(m):
        mime, cs, body = m.group(1), m.group(2) or "", m.group(3)
        if len(body) < 60:
            return m.group(0)
        try:
            raw = base64.b64decode(body)
        except Exception:
            return m.group(0)
        if mime == "image/svg+xml":
            t = raw.decode("utf-8", "replace")
            n = text(t, pal, svg=True)
            if n == t:
                return m.group(0)
            count[0] += 1
            return "data:" + mime + cs + ";base64," + base64.b64encode(n.encode("utf-8")).decode("ascii")
        try:
            new = recolour_picture(raw, mime)
        except Exception as e:
            if log:
                log("a picture could not be read (%s): %s" % (mime, e))
            return m.group(0)
        if new is None:
            return m.group(0)
        count[1] += 1
        return "data:" + new[1] + cs + ";base64," + base64.b64encode(new[0]).decode("ascii")
    s = DATA_B64.sub(one, s)
    return s, count


# ---------------- the check ----------------
def purple_pixels(blob):
    from PIL import Image
    np = _np()
    im = Image.open(io.BytesIO(blob)).convert("RGBA")
    arr = np.asarray(im)
    rgb = arr[..., :3].astype(np.float64) / 255
    mx, mn = rgb.max(-1), rgb.min(-1)
    c = mx - mn
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    hit = (c * 255 >= SEEN) & (h >= LO) & (h <= HI) & (arr[..., 3] >= 24)
    return int(hit.sum()), int((arr[..., 3] >= 24).sum())


def written(s):
    """purple colours written in s, as (what, where)"""
    left = []
    for m in HEX.finditer(s):
        h = m.group(1)
        if is_purple(*(int(h[i:i + 2], 16) for i in (0, 2, 4))):
            left.append(("#" + h, m.start()))
    for m in HEX_URL.finditer(s):
        h = m.group(1)
        if len(h) == 3:
            h = "".join(c * 2 for c in h)
        if is_purple(*(int(h[i:i + 2], 16) for i in (0, 2, 4))):
            left.append(("%23" + m.group(1), m.start()))
    for m in RGB.finditer(s):
        rgb = tuple(int(m.group(i)) for i in (2, 4, 6))
        if max(rgb) <= 255 and is_purple(*rgb):
            left.append((m.group(0), m.start()))
    for m in HSL.finditer(s):
        h, sa, li = float(m.group(2)), float(m.group(5)) / 100, float(m.group(7)) / 100
        if sa <= 1 and li <= 1 and is_purple(*(round(v * 255) for v in colorsys.hls_to_rgb((h % 360) / 360, li, sa))):
            left.append((m.group(0), m.start()))
    for m in NAMED.finditer(s):
        if is_purple(*COLOUR_NAMES[m.group(2).lower()]):
            left.append((m.group(0), m.start()))
    for m in TRIPLE.finditer(s):
        rgb = tuple(int(m.group(i)) for i in (3, 5, 7))
        if max(rgb) <= 255 and is_purple(*rgb):
            left.append((m.group(0), m.start()))
    return left


def check(s):
    """what purple is left: colours written where they colour something, and pictures; each as (what, where)"""
    left = written(s)
    for m in DATA_B64.finditer(s):
        mime, body = m.group(1), m.group(3)
        if len(body) < 60:
            continue
        try:
            raw = base64.b64decode(body)
        except Exception:
            continue
        if mime == "image/svg+xml":
            w = written(raw.decode("utf-8", "replace"))
            if w:
                left.append(("a base64 SVG holding " + ", ".join(sorted(set(x for x, _ in w))[:6]), m.start()))
        else:
            try:
                n, seen = purple_pixels(raw)
            except Exception:
                continue
            if n:
                left.append(("a picture (%s) with %d purple pixels of %d" % (mime, n, seen), m.start()))
    return left

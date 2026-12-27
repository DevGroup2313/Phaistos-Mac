"""Phaistos 3.9 · the night landscapes behind the 3D drawings, rendered from the real land (30 November 2026)

Her words: "I need you to give the Hearth 3D drawing on the Home card an animated starry night landscape background and please weave that
in some of the other 3D headers in the app on Night mode", then of the first, painted one: "The backgroud looks fake on the Home page on
Night mode". So the land is no longer painted: it is the real ground around the palace of Phaistos, as it is seen from its terrace at
night, traced from elevation data and lit by the moon:

  hearth   north, over the Messara plain to Mount Ida (Psiloritis, 2,456 m), snow on its summit (Home, behind the Golden Tripod)
  sea      south-west, over the plain to the Gulf of Messara and the Libyan Sea (the Guide)
  ridge    south-south-east, to the Asterousia mountains (Settings, and Mentes's low horizon)
  ridge2   east, along the Messara between Ida's foothills and the Asterousia (Concordia)

Each view is traced column by column across the terrain (the first rise of the land above each ray), lit by a low moon (soft shadows from
the land itself), darkened in its hollows, hazed with distance into the very colour of the sky's horizon in sky.js, with a night mist over
the plain and the courtyard's flagstones near at hand. It is written as two layers with transparent sky, far and near, so the mist that
drifts in the app passes between them, and with the places of a few village lamps for the app to light.

Elevation: Terrain Tiles on the AWS Registry of Open Data (Mapzen/Tilezen), from SRTM (NASA, public domain) among other sources: "Terrain
Tiles: Mapzen/Tilezen and others; SRTM, NASA". The tiles are fetched once into a working folder (fetch_dem below), never into the app.

    python3 night_render.py WORKDIR        (writes renders/night/<view>_far.webp, <view>_near.webp and night.json)
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "renders", "night")
Z = 12
LAT0, LON0 = 35.0513, 24.8136          # the palace of Phaistos, its central court
PPD = 22                               # pixels per degree in the written pictures (traced at twice that, then filtered)
SS = 2
EYE = 7.0                              # metres above the palace's ground: its upper terrace
HORIZON = (30, 56, 94)                 # sky.js's horizon colour (#1e385e): far land hazes into exactly this
VIEWS = {
    #         heading, half width, top, bottom (degrees), anchor azimuth (a summit or a point the app places)
    "hearth": (349.0, 62.0, 13.0, -38.0, 347.6),
    "sea":    (232.0, 62.0, 9.0, -38.0, 232.0),
    "ridge":  (160.0, 62.0, 9.0, -38.0, 160.0),
    "ridge2": (88.0, 62.0, 9.0, -38.0, 88.0),
    # 3.11: Mentes's own (her words, 1 December 2026: "give the other 3D headers their own 3D landscape designs to match the Home page"):
    # from the Nida plateau, high on Ida, west-north-west up to the summit of Psiloritis itself, 1,100 metres above the meadow
    "summit": (289.0, 62.0, 30.0, -38.0, 289.0),
}
# where a view is seen from, if not the palace's terrace: latitude, longitude, metres above the ground (found in the elevation data: the
# plateau's flat meadow at 1,341 m, 6.9 km east-south-east of the summit's 2,441 m)
ORIGIN = {"summit": (35.2064, 24.8425, 4.0)}
# 3.11: the headers' views are whole landscapes, the ground near at hand drawn too (the hill's own slope, the plateau's meadow), as Home's is
# with its sand; only Home's view keeps its near ground open, for the tripod's own ground stands there. (near, ramp) in metres
NEARFADE = {"hearth": (260.0, 1100.0)}
# 3.11: the headers' moon from the side, so their hills stand in relief and their slopes catch its light (Home's as she chose it)
MOON = {"hearth": (290.0, 24.0), "sea": (150.0, 30.0), "ridge": (250.0, 28.0), "ridge2": (178.0, 30.0), "summit": (200.0, 30.0)}   # azimuth, elevation
# 3.11: the same land by day (her words, 1 December 2026: "give the Hearth 3D header design its own landscape look on Day mode to match its
# Night mode look the same way it is done with the Vesta and Adamas page on Ingenium"): a clear Cretan morning, the sun in the south-east
# behind the eye, so Ida's southern faces are lit; limestone and scrub on the mountains, olive groves and gold fields on the plain, snow on
# the summit, the far land hazed into the sky's own pale blue at its horizon (sky.js's DAY_HORIZON)
# 3.11: the sun from the side and a little behind, an afternoon's: the slopes lit on one side and shaded on the other, so the mountains stand
# in relief rather than lie flat in a sun behind the eye (Home's: behind on the left, as tripod3d.js's own sun)
SUN = {"hearth": (240.0, 26.0), "sea": (123.0, 30.0), "ridge": (269.0, 28.0), "ridge2": (197.0, 30.0), "summit": (180.0, 28.0)}
DAY_HORIZON = (203, 221, 238)
OUT_DAY = os.path.join(HERE, "renders", "day")


def fetch_dem(work):
    """the tiles around the palace, into work/ (once)"""
    kx = 111.320 * math.cos(math.radians(LAT0))
    lat_min, lat_max = LAT0 - 22.5 / 110.574, LAT0 + 42.5 / 110.574
    lon_min, lon_max = LON0 - 42.5 / kx, LON0 + 36.5 / kx
    tx = lambda lon: (lon + 180) / 360 * 2 ** Z
    ty = lambda lat: (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * 2 ** Z
    x0, x1, y0, y1 = int(tx(lon_min)), int(tx(lon_max)), int(ty(lat_max)), int(ty(lat_min))
    os.makedirs(work, exist_ok=True)
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            f = os.path.join(work, "t_%d_%d.png" % (x, y))
            if not os.path.exists(f):
                subprocess.run(["curl", "-s", "-f", "-o", f, "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/%d/%d/%d.png" % (Z, x, y)], check=True, timeout=60)
    return x0, x1, y0, y1


def mosaic(work, x0, x1, y0, y1):
    H, W = (y1 - y0 + 1) * 256, (x1 - x0 + 1) * 256
    m = np.zeros((H, W), np.float32)
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            a = np.asarray(Image.open(os.path.join(work, "t_%d_%d.png" % (x, y))).convert("RGB")).astype(np.float32)
            m[(y - y0) * 256:(y - y0 + 1) * 256, (x - x0) * 256:(x - x0 + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    return m


def bilin(g, y, x):
    H, W = g.shape
    x = np.clip(x, 0, W - 1.001)
    y = np.clip(y, 0, H - 1.001)
    xi = x.astype(np.int32)
    yi = y.astype(np.int32)
    fx = (x - xi).astype(np.float32)
    fy = (y - yi).astype(np.float32)
    a = g[yi, xi]; b = g[yi, xi + 1]; c = g[yi + 1, xi]; d = g[yi + 1, xi + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def box(g, r):
    """a box blur of radius r cells, by sums (twice gives a soft bell)"""
    for ax in (0, 1):
        c = np.cumsum(np.pad(g, [(r + 1, r), (0, 0)] if ax == 0 else [(0, 0), (r + 1, r)], mode="edge"), axis=ax, dtype=np.float64)
        g = ((c[2 * r + 1:] - c[:-2 * r - 1]) if ax == 0 else (c[:, 2 * r + 1:] - c[:, :-2 * r - 1])) / (2 * r + 1)
        g = g.astype(np.float32)
    return g


def noise(shape, cell, rng):
    """smooth value noise with features about `cell` cells wide"""
    H, W = shape
    h, w = H // cell + 3, W // cell + 3
    base = rng.random((h, w), dtype=np.float32)
    yy, xx = np.meshgrid(np.arange(H, dtype=np.float32) / cell, np.arange(W, dtype=np.float32) / cell, indexing="ij")
    return bilin(base, yy, xx)


def vnoise(x, y, seed):
    """value noise at any point (one unit = one feature), for detail finer than any grid"""
    xi = np.floor(x).astype(np.int64)
    yi = np.floor(y).astype(np.int64)
    fx = (x - xi).astype(np.float32)
    fy = (y - yi).astype(np.float32)
    def h(i, j):
        v = (i * 374761393 + j * 668265263 + seed * 2654435761) & 0xFFFFFFFF
        v = ((v ^ (v >> 13)) * 1274126177) & 0xFFFFFFFF
        return ((v ^ (v >> 16)) & 0xFFFF).astype(np.float32) / 65535.0
    u = fx * fx * (3 - 2 * fx)
    w = fy * fy * (3 - 2 * fy)
    return (h(xi, yi) * (1 - u) + h(xi + 1, yi) * u) * (1 - w) + (h(xi, yi + 1) * (1 - u) + h(xi + 1, yi + 1) * u) * w


def fine(wx, wy, seed):
    """scrub, stones and the crowns of trees, a metre to twenty across"""
    return (0.5 * vnoise(wx / 2.2, wy / 2.2, seed) + 0.3 * vnoise(wx / 6.5, wy / 6.5, seed + 1) + 0.2 * vnoise(wx / 19.0, wy / 19.0, seed + 2))


def fbm(shape, cells, rng):
    out = np.zeros(shape, np.float32)
    amp, tot = 1.0, 0.0
    for c in cells:
        out += amp * (noise(shape, c, rng) - 0.5)
        tot += amp
        amp *= 0.55
    return out / tot


class Land:
    def __init__(self, work):
        x0, x1, y0, y1 = fetch_dem(work)
        m = mosaic(work, x0, x1, y0, y1)
        self.cell0 = 156543.03392 * math.cos(math.radians(LAT0)) / 2 ** Z       # metres per tile pixel here (about 31.3)
        n = 2 ** Z
        cx = (LON0 + 180) / 360 * n
        cy = (1 - math.asinh(math.tan(math.radians(LAT0))) / math.pi) / 2 * n
        # twice as fine, with the small relief the tiles are too coarse to hold (rock and scrub a few tens of metres across)
        H, W = m.shape[0] * 2, m.shape[1] * 2
        yy, xx = np.meshgrid(np.arange(H, dtype=np.float32) / 2, np.arange(W, dtype=np.float32) / 2, indexing="ij")
        h = bilin(m, yy, xx)
        del yy, xx
        self.cell = self.cell0 / 2
        rng = np.random.default_rng(1700)
        sea = h <= 0.3
        h = h + 0.55 * (h - box(box(h, 2), 2))                              # the ridges the coarse tiles soften, given back their edge
        gy, gx = np.gradient(h, self.cell)
        slope = np.sqrt(gx * gx + gy * gy)
        amp = (4.5 + 16.0 * np.clip(slope, 0, 1.0)) * (~sea)
        h = h + amp * fbm(h.shape, (40, 14, 6, 3), rng) * 1.9
        crag = np.clip((h - 450) / 900, 0, 1) * (~sea)                       # crags and gullies on the mountains
        r1 = 1 - np.abs(2 * noise(h.shape, 9, rng) - 1)
        r2 = 1 - np.abs(2 * noise(h.shape, 4, rng) - 1)
        h = h + crag * (16.0 * r1 * r1 + 6.0 * r2 * r2 - 9.0)
        h[sea] = 0.0
        self.cx = (cx - x0) * 256 * 2          # the palace, in cells of the finer grid
        self.cy = (cy - y0) * 256 * 2
        # the ground under the eye (a small level place, so the eye never stands inside the hill)
        ry, rx = np.ogrid[:H, :W]
        rr = np.sqrt((rx - self.cx) ** 2 + (ry - self.cy) ** 2) * self.cell
        g0 = float(bilin(h, np.array([self.cy]), np.array([self.cx]))[0])
        k = np.clip((rr - 12.0) / 30.0, 0, 1)
        h = (g0 * (1 - k) + h * k).astype(np.float32)
        self.ground = g0
        self.h = h
        self.sea = sea
        gy, gx = np.gradient(h, self.cell)
        self.gx, self.gy = gx.astype(np.float32), gy.astype(np.float32)
        self.slope = np.sqrt(gx * gx + gy * gy).astype(np.float32)
        # hollows darker: how far the ground lies under its surroundings
        self.ao = np.clip(1.0 - (box(box(h, 12), 12) - h) / 70.0, 0.38, 1.0).astype(np.float32)
        # patches of rock, scrub and field
        self.tex = (0.5 + fbm(h.shape, (40, 16, 6, 3), rng)).astype(np.float32)
        self.tex2 = (0.5 + fbm(h.shape, (90, 30), rng)).astype(np.float32)
        # olive groves: rows of small dark crowns, and the fields between them
        self.grove = np.clip((noise(h.shape, 2, rng) - 0.52) * 6, 0, 1).astype(np.float32)
        self.field = noise(h.shape, 26, rng).astype(np.float32)
        self.shadows = {}

    def shadow(self, az, el):
        """1 where the moon reaches the ground, 0 in the land's own shadow (soft at its edge)"""
        key = (az, el)
        if key in self.shadows:
            return self.shadows[key]
        h = self.h[::2, ::2]
        H, W = h.shape
        cell = self.cell * 2
        dx, dy = math.sin(math.radians(az)), -math.cos(math.radians(az))   # east, and north as rows go up
        yy, xx = np.meshgrid(np.arange(H, dtype=np.float32), np.arange(W, dtype=np.float32), indexing="ij")
        best = np.full(h.shape, -1e9, np.float32)
        step = 1.0
        s = 1.0
        while s * cell < 6000:
            hs = bilin(h, yy + dy * s, xx + dx * s)
            best = np.maximum(best, (hs - h) / (s * cell))
            s += step
            step *= 1.06
        t = math.tan(math.radians(el))
        sh = np.clip((t - best) / 0.06 + 0.5, 0, 1)
        sh = sh * sh * (3 - 2 * sh)
        full = bilin(sh.astype(np.float32), *np.meshgrid(np.arange(self.h.shape[0], dtype=np.float32) / 2, np.arange(self.h.shape[1], dtype=np.float32) / 2, indexing="ij"))
        self.shadows[key] = full.astype(np.float32)
        return self.shadows[key]


def blue_only(rgb, past=216.0, to=214.0):
    """every pixel kept in the night's blues: a hue past `past` (towards violet) is turned back to `to`, its brightness and its strength kept
    (Phaistos's pictures carry no purple; the deepest navy shadows and the haze sit close to it)"""
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = rgb.max(-1)
    mn = rgb.min(-1)
    c = mx - mn
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    bad = (c >= 2.0) & (h > past) & (h < 345)
    nb, nr = mx, mx - c
    ng = nr + c * ((240.0 - to) / 60.0)
    rgb[..., 0] = np.where(bad, nr, r)
    rgb[..., 1] = np.where(bad, ng, g)
    rgb[..., 2] = np.where(bad, nb, b)
    return rgb


def tone(L):
    """the moonlit night as the eye keeps it: deep, never black, the snow bright"""
    v = 1.0 - np.exp(-1.0 * np.maximum(L, 0))
    return np.power(v, 1 / 1.7)


def tone_day(L):
    """the day as the eye keeps it: bright, soft in its highlights, never burnt"""
    v = 1.0 - np.exp(-1.15 * np.maximum(L, 0))
    return np.power(v, 1 / 1.85)


def render(land, name, day=False):
    head, half, top, bot, anchor = VIEWS[name]
    maz, mel = (SUN if day else MOON)[name]
    ppd = PPD * SS
    ncol, nrow = int(round(2 * half * ppd)), int(round((top - bot) * ppd))
    az = head - half + (np.arange(ncol, dtype=np.float32) + 0.5) / ppd
    phi = top - (np.arange(nrow, dtype=np.float32) + 0.5) / ppd                     # elevation of each row, degrees
    tphi = np.tan(np.radians(phi)).astype(np.float32)
    # the distances along a ray, finer near at hand
    d = [1.2]
    while d[-1] < 62000:
        d.append(d[-1] * 1.0028 + 0.15)
    d = np.array(d, np.float32)
    K = len(d)
    ocx, ocy, eye = land.cx, land.cy, land.ground + EYE
    if name in ORIGIN:
        # the eye elsewhere on the island: its place in the finer grid, and the ground under it
        olat, olon, oup = ORIGIN[name]
        n2 = 2 ** Z
        tx = (olon + 180) / 360 * n2
        ty = (1 - math.asinh(math.tan(math.radians(olat))) / math.pi) / 2 * n2
        ocx = land.cx + (tx - (LON0 + 180) / 360 * n2) * 256 * 2
        ocy = land.cy + (ty - (1 - math.asinh(math.tan(math.radians(LAT0))) / math.pi) / 2 * n2) * 256 * 2
        eye = float(bilin(land.h, np.array([ocy], np.float32), np.array([ocx], np.float32))[0]) + oup
    curv = (d * d) / (2 * 6371000.0) * (1 - 0.13)
    sh = land.shadow(maz, mel)
    L = np.array([math.sin(math.radians(maz)) * math.cos(math.radians(mel)), math.cos(math.radians(maz)) * math.cos(math.radians(mel)), math.sin(math.radians(mel))], np.float32)
    rgb = np.zeros((nrow, ncol, 3), np.float32)
    alpha = np.zeros((nrow, ncol), np.float32)
    dist = np.full((nrow, ncol), np.inf, np.float32)
    lamps = []
    rng = np.random.default_rng({"hearth": 3, "sea": 5, "ridge": 7, "ridge2": 11, "summit": 13}[name])
    CH = 600
    for c0 in range(0, ncol, CH):
        cs = slice(c0, min(ncol, c0 + CH))
        a = np.radians(az[cs])
        ex, ny_ = np.sin(a), np.cos(a)                                                   # east and north of each column
        X = ocx + (d[:, None] * ex[None, :]) / land.cell
        Y = ocy - (d[:, None] * ny_[None, :]) / land.cell
        hh = bilin(land.h, Y, X)
        t = (hh - eye - curv[:, None]) / d[:, None]                                       # the tangent of each sample's elevation
        M = np.maximum.accumulate(t, axis=0)
        nc = t.shape[1]
        for j in range(nc):
            col = M[:, j]
            # rows whose ray meets the land: the first sample whose running highest reaches the row's tangent
            k = np.searchsorted(col, tphi, side="left")
            hit = k < K
            rows = np.nonzero(hit)[0]
            if not len(rows):
                continue
            kk = k[rows]
            kp = np.maximum(kk - 1, 0)
            ta, tb = t[kp, j], t[kk, j]
            f = np.where((tb - ta) > 1e-9, np.clip((tphi[rows] - ta) / np.maximum(tb - ta, 1e-9), 0, 1), 1.0).astype(np.float32)
            f = np.where(kk == 0, 1.0, f)
            dd = d[kp] + (d[kk] - d[kp]) * f
            cj = c0 + j
            xs = ocx + dd * ex[j] / land.cell
            ys = ocy - dd * ny_[j] / land.cell
            hgt = bilin(land.h, ys, xs)
            gx = bilin(land.gx, ys, xs); gy = bilin(land.gy, ys, xs)
            # the normal: x east, y north (rows grow southwards, so the north slope is -gy)
            nx, nyy, nz = -gx, gy, np.ones_like(gx)
            nl = np.sqrt(nx * nx + nyy * nyy + 1)
            nx, nyy, nz = nx / nl, nyy / nl, nz / nl
            ndl = np.clip(nx * L[0] + nyy * L[1] + nz * L[2], 0, 1)
            shd = bilin(sh, ys, xs)
            ao = bilin(land.ao, ys, xs)
            tex = bilin(land.tex, ys, xs); tex2 = bilin(land.tex2, ys, xs)
            slp = bilin(land.slope, ys, xs)
            water = (hgt <= 0.4) & (dd > 300)
            # what the ground is: pale limestone and scrub on the mountains, olive groves and fields on the plain, snow on Ida's summit
            alb_rock = 0.11 + 0.07 * np.clip((hgt - 300) / 1500, 0, 1)
            grove = bilin(land.grove, ys, xs); field = bilin(land.field, ys, xs)
            alb_plain = (0.042 + 0.03 * field) * (1 - 0.55 * grove)
            m_plain = np.clip((420 - hgt) / 260, 0, 1) * np.clip(1.2 - slp * 3, 0, 1)
            alb = alb_rock * (1 - m_plain) + alb_plain * m_plain
            alb = alb * (0.62 + 0.76 * tex)
            # near enough to see the ground's grain: scrub and stones, bushes darker than the earth between them
            wxm = dd * ex[j]; wym = dd * ny_[j]
            fgrain = fine(wxm, wym, 7)
            bush = np.clip((vnoise(wxm / 3.1, wym / 3.1, 11) - 0.58) * 5, 0, 1)
            gk = np.clip(1 - dd / 5000.0, 0, 1)
            alb = alb * (1 - gk) + alb * (0.5 + 1.0 * fgrain) * (1 - 0.6 * bush) * gk
            snow = np.clip((hgt - 1720) / 300, 0, 1) * np.clip((1.05 - slp) / 0.55, 0, 1) * np.clip((tex2 - 0.18) / 0.3, 0, 1)
            alb = alb * (1 - snow) + 0.82 * snow
            if day:
                # by day: the ground's own colours (limestone, scrub, olive groves, gold fields, snow), the sun warm, the sky's light blue
                rock = np.array([0.40, 0.375, 0.33], np.float32); scrub = np.array([0.25, 0.27, 0.16], np.float32)
                grovec = np.array([0.15, 0.20, 0.10], np.float32); fieldc = np.array([0.50, 0.41, 0.23], np.float32)
                greenf = np.array([0.29, 0.34, 0.16], np.float32); snowc = np.array([0.90, 0.92, 0.95], np.float32)
                sc = np.clip(tex - 0.35, 0, 1)[:, None]
                c_m = rock[None, :] * (1 - sc) + scrub[None, :] * sc
                f2 = field[:, None]
                c_p = (fieldc[None, :] * f2 + greenf[None, :] * (1 - f2)) * (1 - 0.6 * grove[:, None]) + grovec[None, :] * 0.6 * grove[:, None]
                mp = m_plain[:, None]
                past = (np.clip((0.14 - slp) / 0.08, 0, 1) * np.clip((hgt - 800) / 200, 0, 1))[:, None]
                pastc = np.array([0.38, 0.35, 0.21], np.float32)
                c_m = c_m * (1 - past) + pastc[None, :] * past
                albc = (c_m * (1 - mp) + c_p * mp) * (0.78 + 0.44 * tex)[:, None]
                near = gk[:, None]
                albc = albc * (1 - near) + albc * (0.62 + 0.76 * fgrain)[:, None] * (1 - 0.45 * bush)[:, None] * near
                albc = albc * (1 - snow[:, None]) + snowc[None, :] * snow[:, None]
                sun = np.array([1.0, 0.94, 0.84], np.float32) * 1.62
                amb = np.array([0.42, 0.52, 0.70], np.float32) * 0.31
                Lr = albc * (sun[None, :] * (ndl * shd)[:, None] + amb[None, :] * (ao * (0.55 + 0.45 * nz))[:, None])
                col_rgb = tone_day(Lr) * 255.0
            else:
                moon = np.array([0.74, 0.83, 1.0], np.float32)
                amb = np.array([0.10, 0.15, 0.28], np.float32)
                gain = 1.0 if name == "hearth" else 1.3     # 3.11: the headers' lands a little more moonlit, so they read as Home's does
                Lr = alb[:, None] * (moon[None, :] * (ndl * shd)[:, None] * 1.05 * gain + amb[None, :] * (ao * (0.55 + 0.45 * nz))[:, None])
                col_rgb = tone(Lr) * 255.0
                # the ground near at hand lies in the night's own dark: it gathers light only with distance
                near0 = 0.45 if name == "hearth" else 0.66
                col_rgb = col_rgb * (near0 + (1 - near0) * np.clip((dd - 300.0) / 2600.0, 0, 1))[:, None]
            # the sea: the sky's own colour, a little darker, lighter towards its horizon
            if water.any():
                g = np.clip(1 - dd[water] / 30000, 0, 1)
                if day:
                    col_rgb[water] = (np.array([96, 142, 186], np.float32)[None, :] * (0.78 + 0.3 * (1 - g))[:, None])
                else:
                    col_rgb[water] = (np.array(HORIZON, np.float32)[None, :] * (0.62 + 0.25 * (1 - g))[:, None])
            # the haze: far land fades into the horizon's own colour; a mist lies over the plain (by day a light morning haze)
            if day:
                T = np.exp(-dd / 44000.0)
                mist = (1 - np.exp(-dd / 8000.0)) * np.clip((175 - hgt) / 120, 0, 1) * 0.16
                hz = np.array(DAY_HORIZON, np.float32)
                mistc = np.array([226, 233, 240], np.float32)
            else:
                T = np.exp(-dd / 21000.0)
                mist = (1 - np.exp(-dd / 4200.0)) * np.clip((175 - hgt) / 120, 0, 1) * 0.66
                hz = np.array(HORIZON, np.float32)
                mistc = np.array([52, 74, 110], np.float32)
            col_rgb = col_rgb * T[:, None] + hz[None, :] * (1 - T)[:, None]
            col_rgb = col_rgb * (1 - mist)[:, None] + mistc[None, :] * mist[:, None]
            rgb[rows, cj] = col_rgb
            # near the eye the ground sinks into the night (the tripod stands in front of the land, on its own shadow)
            n0, n1 = NEARFADE.get(name, (14.0, 40.0))
            alpha[rows, cj] = np.clip((dd - n0) / n1, 0, 1) ** 1.3
            dist[rows, cj] = dd
            # the lamps of a village: low ground, not steep, near enough to see, lit now and then
            ok = (~water) & (dd > 1500) & (dd < 15000) & (hgt > 30) & (hgt < 700) & (slp < 0.22)
            if not day and ok.any() and rng.random() < 0.10:
                cand = rows[ok]
                pick = cand[rng.integers(0, len(cand))]
                lamps.append((cj, int(pick), float(dist[pick, cj] if np.isfinite(dist[pick, cj]) else 5000)))
    # far and near: the mist of the app drifts between them
    split = 5200.0
    out = {}
    for part, m in (("far", dist >= split), ("near", dist < split)):
        a2 = (alpha * m).astype(np.float32)
        c2 = rgb * a2[..., None]
        # filtered down to the written size (premultiplied)
        Hh, Ww = nrow // SS, ncol // SS
        c2 = c2[:Hh * SS, :Ww * SS].reshape(Hh, SS, Ww, SS, 3).mean(axis=(1, 3))
        a3 = a2[:Hh * SS, :Ww * SS].reshape(Hh, SS, Ww, SS).mean(axis=(1, 3))
        cc = np.where(a3[..., None] > 1e-4, c2 / np.maximum(a3[..., None], 1e-4), 0)
        cc = blue_only(np.clip(cc, 0, 255))
        im = np.dstack([np.clip(cc, 0, 255), np.clip(a3 * 255, 0, 255)]).astype(np.uint8)
        out[part] = Image.fromarray(im, "RGBA")
    # the lamps, a dozen villages chosen across the whole view, each a few lamps close together
    L2 = []
    pick = rng.choice(len(lamps), size=min(13, len(lamps)), replace=False) if lamps else []
    for (cj, r, dd) in [lamps[i] for i in pick]:
        n = 1 + int(rng.integers(0, 4))
        for _ in range(n):
            L2.append([round((cj + rng.normal(0, 2.2 * ppd / 44)) / SS, 1), round((r + rng.normal(0, 0.6)) / SS, 1), round(min(1.0, 4000 / max(dd, 1)), 2)])
    # the highest crest of the skyline within 25 degrees of the heading: the point the app places beside its drawing
    sky_top = np.argmax(alpha > 0, axis=0).astype(np.float32)
    sky_top[~(alpha > 0).any(axis=0)] = nrow
    lo, hi = int((half - 25) * ppd), int((half + 25) * ppd)
    cx_ = lo + int(np.argmin(sky_top[lo:hi]))
    meta = {"ppd": PPD, "w": ncol // SS, "h": nrow // SS, "top": top, "left": head - half, "anchor": round(head - half + cx_ / ppd, 2),
            "anchor_x": round(cx_ / SS, 1), "crest_y": round(float(sky_top[cx_]) / SS, 1), "horizon_y": round(top * PPD, 1), "lamps": L2}
    return out, meta


def main():
    work = sys.argv[1] if len(sys.argv) > 1 else "/tmp/phaistos_dem"
    args = sys.argv[2:]
    day = "--day" in args                 # 3.11: python3 night_render.py WORKDIR --day hearth   (renders/day, day.json)
    args = [a for a in args if a != "--day"]
    out_dir = OUT_DAY if day else OUT
    os.makedirs(out_dir, exist_ok=True)
    land = Land(work)
    meta = {}
    for name in args or VIEWS:
        imgs, m = render(land, name, day)
        for part, im in imgs.items():
            path = os.path.join(out_dir, "%s_%s.webp" % (name, part))
            # written, then read back with the builder's own test: a compressed picture can shift a dark pixel's hue
            sys.path.insert(0, HERE)
            import no_purple as NP
            for q in (84, 90, 95, 100):
                kw = {"quality": q, "method": 6} if q < 100 else {"lossless": True, "quality": 100, "method": 6}
                im.save(path, "WEBP", **kw)
                n, seen = NP.purple_pixels(open(path, "rb").read())
                if not n:
                    break
                arr = np.asarray(Image.open(path).convert("RGBA")).astype(np.float32)
                arr[..., :3] = blue_only(arr[..., :3], 212.0, 208.0)
                im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGBA")
            if n:
                sys.exit("night_render.py: %s keeps %d purple pixels" % (path, n))
            if os.environ.get("PHX_NIGHT_PNG"):
                im.save(os.path.join(out_dir, "%s_%s.png" % (name, part)))      # (previews only; never kept in the repository)
        meta[name] = m
        print(name, m["w"], "x", m["h"], "lamps", len(m["lamps"]))
    path = os.path.join(out_dir, "day.json" if day else "night.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    old.update(meta)
    json.dump(old, open(path, "w"), indent=1)


if __name__ == "__main__":
    main()

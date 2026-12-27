"""Phaistos 3.8: the Golden Tripod in true 3D, painted as the medallions are (30 November 2026).

Her words: "The 3D design of the tripod and fire look very fake and not realistic at all"; then, of a first model drawn by a general 3D
engine: "it still looks fake and not like real gold on either Day and Night mode ... It needs to match Ingenium's 3D headers' level of
designs like that of the Compass from Vocation, Adamas' diamond and so on".

So the tripod is a solid model (a cauldron on three legs), traced ray by ray, and every point of its gold is painted by the very painter
of the medallions and the Carved Phi (medal_render.py: the compass's own room, its window pane and horizon line, its tone and its
champagne gold), so it is the same gold, as crisp, by day and by night. Its craft, as a goldsmith's: a deep cauldron with lobed fluting
round its belly, a beaded rolled rim and two fine mouldings, two ring handles of twisted rope standing on collars, three tall legs fluted
and tapering to round feet, a turned collar at each knee. Soft occlusion where its parts meet, and the fire's warmth on the bowl's inner
wall. Two layers: all of it, and what stands in front of the fire (the front of the rim and bowl, the near legs, the near half of the
rings), so the live fire burns inside the bowl, between them.

    python3 tripod_render.py <out dir> [size=480] [frames=1]
writes  tripod3d.webp (or tripod3d_frames.webp: frame 0 at rest, then the window's light passing) and tripod3d_front(.webp|_frames.webp)
"""
import os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import medal_render as M  # noqa: E402

TOP = 0.54          # the rim's height
R = 0.66            # the bowl's radius
LEGS = [90, 210, 330]


def length(v):
    return np.sqrt(np.maximum(np.sum(v * v, -1), 1e-12))


def sd_torus_y(p, c, Rr, r):
    """a torus lying flat (its axis upright) centred at c"""
    q = p - c
    a = np.sqrt(q[:, 0] ** 2 + q[:, 2] ** 2) - Rr
    return np.sqrt(a * a + q[:, 1] ** 2) - r


def sd_round_cone(p, a, b, r1, r2):
    """a tapered rod with round ends, from a (radius r1) to b (radius r2)"""
    ba = b - a; l2 = np.dot(ba, ba); rr = r1 - r2; a2 = l2 - rr * rr; il2 = 1.0 / l2
    pa = p - a; y = pa @ ba; z = y - l2
    x = pa * l2 - np.outer(y, ba); x2 = np.sum(x * x, -1); y2 = y * y * l2; z2 = z * z * l2
    k = np.sign(rr) * rr * rr * x2
    d = np.where(np.sign(z) * a2 * z2 > k, np.sqrt(x2 + z2) * il2 - r2,
                 np.where(np.sign(y) * a2 * y2 < k, np.sqrt(x2 + y2) * il2 - r1, (np.sqrt(x2 * a2 * il2) + y * rr) * il2 - r1))
    return d


def sd_ring(p, c, Rr, r, rope=True):
    """a ring handle standing upright, facing the eye (its axis along z), its tube twisted as a rope"""
    q = p - c
    rho = np.sqrt(q[:, 0] ** 2 + q[:, 1] ** 2)
    a = rho - Rr
    d = np.sqrt(a * a + q[:, 2] ** 2) - r
    if rope:
        phi = np.arctan2(q[:, 1], q[:, 0]); th = np.arctan2(q[:, 2], a)
        d = d - 0.0055 * np.cos(3 * th + 34 * phi)       # three strands twisted round the ring
    return d


def sd_bowl(p):
    """the cauldron: a hemispherical shell, lobed fluting round its belly, open at the rim"""
    q = p - np.array([0, TOP, 0])
    rho = length(q)
    ang = np.arctan2(q[:, 2], q[:, 0])
    belly = np.clip((-q[:, 1] - 0.24) / 0.2, 0, 1) * np.clip((0.62 + q[:, 1]) / 0.12, 0, 1)   # the fluted zone, below the mouldings
    flute = 0.011 * belly * (np.abs(np.cos(14 * ang)) ** 0.6 - 0.5)
    outer = rho - (R + flute)
    shell = np.abs(outer + 0.018) - 0.018
    return np.maximum(shell, q[:, 1])                      # open at the rim


def sd_beads(p):
    q = p - np.array([0, TOP - 0.05, 0])
    ang = np.arctan2(q[:, 2], q[:, 0]); n = 84; sec = 2 * np.pi / n
    la = (np.mod(ang + sec / 2, sec) - sec / 2)
    rr = np.sqrt(q[:, 0] ** 2 + q[:, 2] ** 2)
    lx = rr * np.cos(la) - (R + 0.012); lz = rr * np.sin(la)
    return np.sqrt(lx * lx + q[:, 1] ** 2 + lz * lz) - 0.0165


def band_radius(yy):
    return np.sqrt(max(R * R - (yy - TOP) ** 2, 0)) + 0.004


LEGP = []
for deg in LEGS:
    r = np.radians(deg); cx, cz = np.cos(r), np.sin(r)
    LEGP.append((np.array([cx * 0.56, TOP - 0.2, cz * 0.56]), np.array([cx * 0.92, -1.34, cz * 0.92])))


def sd_leg(p, a, b):
    d = sd_round_cone(p, a, b, 0.056, 0.04)
    # fluting: eight shallow grooves along the leg
    ax = (b - a) / np.linalg.norm(b - a); pa = p - a; t = pa @ ax
    radial = pa - np.outer(t, ax)
    ref = np.cross(ax, [0, 0, 1.0]); ref /= np.linalg.norm(ref); ref2 = np.cross(ax, ref)
    alpha = np.arctan2(radial @ ref2, radial @ ref)
    tl = np.clip(t / np.linalg.norm(b - a), 0, 1)
    fl = 0.0042 * np.cos(8 * alpha) * np.clip((tl - 0.06) / 0.05, 0, 1) * np.clip((0.93 - tl) / 0.05, 0, 1)
    d = d + fl
    knee = a + (b - a) * 0.36
    dk = sd_torus_axis(p, knee, ax, 0.064, 0.016)                 # a turned collar at the knee
    dk2 = length(p - knee) - 0.062
    foot = b + np.array([0, -0.005, 0])
    df = np.maximum(length((p - foot) * np.array([1, 1.5, 1])) / 1.5 - 0.07, (foot[1] - 0.012) - p[:, 1])   # a round foot, flat below
    return np.minimum(np.minimum(np.minimum(d, dk), dk2), df)


def sd_torus_axis(p, c, ax, Rr, r):
    q = p - c; t = q @ ax; rad = q - np.outer(t, ax)
    a = length(rad) - Rr
    return np.sqrt(a * a + t * t) - r


RINGS = [np.array([sx * 0.45, TOP + 0.34, 0.0]) for sx in (-1, 1)]


def scene(p, parts=False):
    """the distance to the tripod's nearest surface, and which part it is (0 bowl, 1 rim, 2 rings, 3 legs)"""
    d_bowl = sd_bowl(p)
    d_rim = sd_torus_y(p, np.array([0, TOP + 0.012, 0]), R + 0.03, 0.03)                  # the rolled lip
    d_rim = np.minimum(d_rim, sd_beads(p))
    for k, yy in enumerate((TOP - 0.12, TOP - 0.2)):
        d_rim = np.minimum(d_rim, sd_torus_y(p, np.array([0, yy, 0]), band_radius(yy), 0.012 if k == 0 else 0.009))
    d_ring = np.full(len(p), 9.0)
    for c in RINGS:
        d_ring = np.minimum(d_ring, sd_ring(p, c, 0.25, 0.034))
        col = c + np.array([0, -0.26, 0])                                                    # its collar on the rim
        d_ring = np.minimum(d_ring, sd_round_cone(p, col + np.array([0, -0.04, 0]), col + np.array([0, 0.03, 0]), 0.064, 0.042))
    d_leg = np.full(len(p), 9.0)
    for a, b in LEGP:
        d_leg = np.minimum(d_leg, sd_leg(p, a, b))
        d_leg = np.minimum(d_leg, length((p - a) * np.array([1, 0.7, 1])) * 0.7 - 0.048)   # where the leg is fixed to the bowl
    d_knob = length((p - np.array([0, TOP - R - 0.01, 0])) * np.array([1, 1.4, 1])) / 1.4 - 0.07
    d = np.minimum(np.minimum(np.minimum(d_bowl, d_rim), np.minimum(d_ring, d_leg)), d_knob)
    if not parts:
        return d
    part = np.select([d == d_bowl, d == d_rim, d == d_ring, d == d_leg], [0, 1, 2, 3], 3)
    return d, part


def rot(yaw, pitch):
    cy, sy, cp, sp = np.cos(yaw), np.sin(yaw), np.cos(pitch), np.sin(pitch)
    Ry = np.array([[cy, 0, -sy], [0, 1, 0], [sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cp, sp], [0, -sp, cp]])
    return Rx @ Ry          # world to view (the eye on +z, looking down -z)


def render(N=480, ss=2, yaw=0.32, pitch=0.24, L=M.L0, half=1.5, center_y=-0.1):
    S = N * ss
    Vw = rot(yaw, pitch); Wv = Vw.T
    ys, xs = np.mgrid[0:S, 0:S]
    u = (xs + 0.5) / S * 2 - 1; v = 1 - (ys + 0.5) / S * 2
    o_v = np.stack([u * half, v * half + 0, np.full(u.shape, 4.0)], -1).reshape(-1, 3)
    o_w = o_v @ Wv.T + np.array([0, center_y, 0])
    d_w = (np.array([0, 0, -1.0]) @ Wv.T)
    t = np.zeros(len(o_w)); alive = np.ones(len(o_w), bool); hit = np.zeros(len(o_w), bool)
    for it in range(140):
        idx = np.nonzero(alive)[0]
        if not len(idx):
            break
        p = o_w[idx] + np.outer(t[idx], d_w)
        d = scene(p)
        t[idx] += d * 0.9
        h = d < 0.0006
        hit[idx[h]] = True
        alive[idx[h | (t[idx] > 9.0)]] = False
    P = o_w + np.outer(t, d_w)
    nrm = np.zeros_like(P); idx = np.nonzero(hit)[0]
    e = 0.0012
    for k, ax in enumerate(np.eye(3)):
        nrm[idx, k] = scene(P[idx] + ax * e) - scene(P[idx] - ax * e)
    nrm[idx] /= length(nrm[idx])[:, None]
    _, part = scene(P[idx], parts=True)
    # soft occlusion where parts meet: five steps out along the normal
    ao = np.ones(len(P))
    occ = np.zeros(len(idx))
    for i in range(1, 6):
        hh = 0.018 * i
        occ += (hh - scene(P[idx] + nrm[idx] * hh)) / (2 ** i)
    ao[idx] = np.clip(1 - 3.0 * occ, 0.3, 1)
    # the painter's frame: x right, y down, z towards the eye
    nv = nrm @ Vw.T
    n_p = np.stack([nv[:, 0], -nv[:, 1], nv[:, 2]], -1)
    col = np.zeros((len(P), 3))
    col[idx] = M.metal(n_p[idx][None, :, :], 0, L=L)[0]
    col[idx] *= (ao[idx] ** 1.25)[:, None]
    # the fire's warmth on the bowl's inner wall (the inner face of the shell, turned towards the bowl's middle)
    q = P[idx] - np.array([0, TOP, 0]); rq = length(q)
    inner = (part == 0) & (np.sum(nrm[idx] * (-q / rq[:, None]), -1) > 0.2) & (q[:, 1] < 0.0)
    warm = np.clip(1 - (-q[:, 1]) / 0.55, 0, 1) ** 1.5 * inner
    col[idx] = col[idx] * (1 - 0.35 * warm[:, None]) + np.array([1.0, 0.62, 0.26]) * (0.55 * warm)[:, None]
    # what stands in front of the fire: nearer the eye than the bowl's middle
    zv = (P - np.array([0, center_y, 0])) @ Vw.T
    zfire = (np.array([0, TOP - 0.1, 0]) - np.array([0, center_y, 0])) @ Vw.T
    front = hit & (zv[:, 2] > zfire[2] + 0.02)
    def img(mask):
        a = mask.reshape(S, S).astype(np.float64)
        c = np.clip(col.reshape(S, S, 3), 0, 1) * a[..., None]
        rgba = np.concatenate([c, a[..., None]], -1)
        im = Image.fromarray((rgba * 255 + 0.5).astype(np.uint8), "RGBA")
        if ss > 1:
            # premultiplied downsampling keeps the edges clean
            pm = np.asarray(im.resize((N, N), Image.BOX)).astype(np.float64) / 255
            al = pm[..., 3:]; rgb = np.where(al > 0, pm[..., :3] / np.maximum(al, 1e-6), 0)
            im = Image.fromarray((np.concatenate([np.clip(rgb, 0, 1), al], -1) * 255 + 0.5).astype(np.uint8), "RGBA")
        return im
    return img(hit), img(front)


def anchor(N=480, yaw=0.32, pitch=0.24, half=1.5, center_y=-0.1):
    """where the fire stands in the picture: the bowl's mouth (its middle and half its width), in parts of the picture's side"""
    Vw = rot(yaw, pitch)
    def px(P):
        v = Vw @ (np.array(P) - np.array([0, center_y, 0]))
        return (v[0] / half + 1) / 2, (1 - v[1] / half) / 2
    cx, cy = px([0, TOP, 0]); ex, _ = px([R, TOP, 0])
    return {"x": round(cx, 4), "y": round(cy, 4), "w": round(abs(ex - cx), 4)}


if __name__ == "__main__":
    out = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 480; F = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    os.makedirs(out, exist_ok=True)
    M.GOLD, M.WARMTH = M.METALS_OUT[""]
    if F == 1:
        a, b = render(N)
        a.save(os.path.join(out, "tripod3d.webp"), "WEBP", lossless=True, quality=100, method=6)
        b.save(os.path.join(out, "tripod3d_front.webp"), "WEBP", lossless=True, quality=100, method=6)
        a.save(os.path.join(out, "tripod3d.png"))
    else:
        backs, fronts = [], []
        for f in range(F):
            # frame 0 at rest; then the window's light swung from the left to the right and back to rest, as the logo's frames
            k = 0 if f == 0 else (f - 1) / max(1, F - 9)
            sw = np.sin(np.pi * min(k, 1.0)) * 0.9 if f else 0
            L = M.nrm([-0.5 + sw * 1.1, -0.62, 0.6])
            a, b = render(N, L=L); backs.append(a); fronts.append(b)
            print("frame", f, flush=True)
        for name, arr in (("tripod3d_frames.webp", backs), ("tripod3d_front_frames.webp", fronts)):
            sheet = Image.new("RGBA", (N * F, N))
            for i, im in enumerate(arr):
                sheet.paste(im, (i * N, 0))
            sheet.save(os.path.join(out, name), "WEBP", lossless=True, quality=100, method=6)
    print("tripod rendered into", out)

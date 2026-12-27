"""The city's panorama as grey planes for Phaistos's head (pool.js), 8 December 2026.

    python3 pack_city.py <render_day.png> <render_night.png> <depth.npy> <meta.json> <out_dir> [<width>]

Why grey planes: the page's purple guard (no_purple.py) reads every picture the page carries, and a lossy colour picture always holds
some faintly violet pixel in its near-blacks, which the guard would turn to gold and store again without loss (several megabytes). A
grey picture holds no colour at all, so the city goes as its brightness (Y), its two colour differences (Cb and Cr, at half size, one
above the other), its coverage (A: where the city is, against the head's own sky and water) and its nearness (D: the eye's height over
the horizontal distance, for the head's haze and for its mirror in the water). The head rebuilds the colour (JPEG's own formulas), and
its last step keeps every pixel it draws out of purple's hues. Before packing, any of the render's own pixels inside purple's hues (a
shadow's blue leaning toward violet) is turned to the nearest edge of those hues, its strength and lightness kept.

The colour is stored multiplied by the coverage (the city's edges against nothing are then dark, never a fringe of another colour)."""
import io, json, math, os, sys
import numpy as np
from PIL import Image

LO, HI = 228.0, 336.0          # a little wider than the guard's 230 to 332
DISP = 0.13                    # the nearness stored: (eye height / horizontal distance) / DISP, 0..1


def hue_clamp(rgb):
    """rgb float 0..1 (H x W x 3): pixels inside purple's hues moved to the nearest edge (226 or 338), max and min kept"""
    mx, mn = rgb.max(-1), rgb.min(-1)
    c = mx - mn
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    bad = (c * 255 >= 1.5) & (h >= LO) & (h <= HI)
    out = rgb.copy()
    lo = bad & (h < (LO + HI) / 2)     # toward blue: 226 degrees (B strongest, R weakest, G between)
    hi = bad & ~lo                     # toward rose: 338 degrees (R strongest, G weakest, B between)
    t = (240 - 226) / 60.0
    out[lo] = np.stack([mn[lo], mn[lo] + c[lo] * t, mx[lo]], -1)
    t2 = (360 - 338) / 60.0
    out[hi] = np.stack([mx[hi], mn[hi], mn[hi] + c[hi] * t2], -1)
    return out, int(bad.sum())


def grey_webp(a, lossless, q=86):
    """a 2D uint8 array as a WebP whose decoded pixels are exactly grey (checked)"""
    im = Image.fromarray(a, "L").convert("RGB")
    buf = io.BytesIO()
    if lossless:
        im.save(buf, "WEBP", lossless=True, quality=100, method=6)
    else:
        im.save(buf, "WEBP", quality=q, method=6)
    raw = buf.getvalue()
    back = np.asarray(Image.open(io.BytesIO(raw)).convert("RGB")).astype(int)
    spread = int((back.max(-1) - back.min(-1)).max())
    if spread >= 2:   # the guard sees a tint from a difference of 2 (out of 255) between channels; lossy WebP may leave 1
        sys.exit("pack_city.py: a grey plane came back with colour in it (%d)" % spread)
    err = float(np.abs(back[..., 0] - a.astype(int)).mean())
    return raw, err


def main():
    day_p, night_p, depth_p, meta_p, out = sys.argv[1:6]
    W = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    os.makedirs(out, exist_ok=True)
    meta = json.load(open(meta_p))
    lon, l0, l1 = meta["lon"], meta["latMin"], meta["latMax"]
    global DISP
    v7 = bool(meta.get("shore"))          # the seventh Babylon (babylon7.py): the eye 5 m over the river itself, the quay meta["shore"] m away
    if v7:
        H = meta["eye"][2]; DISP = 0.045  # nothing of the city is nearer than about 130 m: the nearness kept to 0.045, finer steps
    else:
        H = meta["eye"][2] + 0.6          # the eye over the water (the river lay 0.6 m under the ground)
    planes = {}
    A = None
    for tag, p in (("day", day_p), ("night", night_p)):
        im = Image.open(p).convert("RGBA")
        if W:
            im = im.resize((W, W * im.size[1] // im.size[0]), Image.LANCZOS)
        arr = np.asarray(im).astype(np.float64) / 255
        rgb, a = arr[..., :3], arr[..., 3]
        rgb, moved = hue_clamp(rgb)
        print("%s: %d pixels moved out of purple's hues" % (tag, moved))
        pm = rgb * a[..., None]            # the colour multiplied by the coverage
        R, G, B = pm[..., 0], pm[..., 1], pm[..., 2]
        Y = 0.299 * R + 0.587 * G + 0.114 * B
        Cb = 0.5 - 0.168736 * R - 0.331264 * G + 0.5 * B
        Cr = 0.5 + 0.5 * R - 0.418688 * G - 0.081312 * B
        h2, w2 = Y.shape[0] // 2, Y.shape[1] // 2
        half = lambda x: x[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2).mean((1, 3))
        C = np.concatenate([half(Cb), half(Cr)], 0)
        planes["Y_" + tag] = np.clip(np.round(Y * 255), 0, 255).astype(np.uint8)
        planes["C_" + tag] = np.clip(np.round(C * 255), 0, 255).astype(np.uint8)
        if A is None:
            A = a
    planes["A"] = np.clip(np.round(A * 255), 0, 255).astype(np.uint8)
    # the nearness: from the distance along each ray (Cycles' depth for a panoramic camera), the horizontal distance, then eye height over it
    dep = np.load(depth_p).astype(np.float64)
    hh, ww = A.shape
    if dep.shape != A.shape:
        # the depth at the picture's own size (nearest), so it lines up with the coverage
        yi = (np.arange(hh) * dep.shape[0] // hh)[:, None]; xi = (np.arange(ww) * dep.shape[1] // ww)[None, :]
        dep = dep[yi, xi]
    el = np.radians(l1 - (np.arange(hh) + 0.5) / hh * (l1 - l0))[:, None]
    dh = dep * np.cos(el)
    disp = np.where((A > 0.02) & (dep < 1e9), H / np.maximum(dh, 1.0), 0.0)
    cov = A > 0.02
    # carried a few pixels out past the city's edges, so an edge never reads as far away
    d2, c2 = disp.copy(), cov.copy()
    for _ in range(4):
        acc = np.zeros_like(d2); n = np.zeros_like(d2)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                sd = np.roll(np.roll(d2, dy, 0), dx, 1); sc = np.roll(np.roll(c2, dy, 0), dx, 1)
                acc += np.where(sc, sd, 0); n += sc
        fill = (~c2) & (n > 0)
        d2 = np.where(fill, acc / np.maximum(n, 1), d2); c2 = c2 | fill
    # half size: the nearest of each 2 x 2 (the largest nearness), so the shore and the walls keep their place
    h2, w2 = hh // 2, ww // 2
    Dh = d2[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2).max((1, 3))
    planes["D"] = np.clip(np.round(Dh / DISP * 255), 0, 255).astype(np.uint8)
    sizes = {}
    for k, a in planes.items():
        raw, err = grey_webp(a, lossless=k in ("A", "D"), q=88 if k.startswith("C") else 86)
        open(os.path.join(out, "city_%s.webp" % k), "wb").write(raw)
        sizes[k] = len(raw)
        print("%-8s %5d x %-4d %7d bytes  mean error %.2f" % (k, a.shape[1], a.shape[0], len(raw), err))
    m = {"lon": lon, "latMin": l0, "latMax": l1, "H": round(H, 2), "disp": DISP, "shore": round(H / (meta["shore"] if v7 else 609.0), 5),
         "sun": meta.get("sun", [142.0, 34.0]) if v7 else [142.0, 34.0], "size": [ww, hh]}
    if v7:
        m["haze"] = 3200.0
    json.dump(m, open(os.path.join(out, "city.json"), "w"))
    print("in all %d KB" % (sum(sizes.values()) // 1024), json.dumps(m))


if __name__ == "__main__":
    main()

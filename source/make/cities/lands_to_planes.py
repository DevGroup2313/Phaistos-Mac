"""A city of the Quiet Screen as grey planes for a page's head (pool.js, W.PHX_CITIES), 10 December 2026.

    python3 lands_to_planes.py <lands_dir> <city_id> <day_channels.npz> <day_land.jpg> <out_dir> [<width>]

Her words (10 December 2026, from her list): "TOP PRIORITY: Phaistos (then Ingenium) 3D headers with the ancient cities' navigable
landscapes", and earlier: "reuse some of those landscapes for Phaistos' pages' 3D headers. I want them to be navigable and interactive."

The Quiet Screen's cities were rendered in Blender (Cycles) as a band 90 degrees across seen from 0.42 m over the water, by night
(thoughts/quiet_v3/lands: <id>_land.jpg, the land in the moon's light; <id>_lights.jpg, what its lamps add; <id>_mask.png, red the
land's share of each point) and again by day (the same camera: its channels.npz, whose D is each point's distance in km, and
<id>_day_land.jpg, the land in the sun, from land_export.py day=1). The two line up to a fraction of a point (checked here).

They go to the head as Babylon's do (pack_city.py, whose reasons hold here too): the colour as grey planes (Y and the two colour
differences, by day and by night), the coverage (A) and the nearness (D: the eye's height over the horizontal distance), so the page's
purple guard finds no colour in them, and every pixel is first moved out of purple's hues."""
import json, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pack_city as PC  # noqa: E402

EYE = 0.42          # the eye over the water in the Quiet Screen's renders (metres)
DISP = 0.004        # the nearness stored: (eye height / horizontal distance) / DISP, 0..1 (the nearest land is about 136 m away)


def main():
    lands, cid, chan_p, day_p, out = sys.argv[1:6]
    W = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    os.makedirs(out, exist_ok=True)
    j = json.load(open(os.path.join(lands, cid + ".json")))
    w, h = j["size"]
    el_top, el_foot = j["el"]
    rd = lambda p: np.asarray(Image.open(os.path.join(lands, p)).convert("RGB")).astype(np.float64) / 255
    land, lights, mask = rd(cid + "_land.jpg"), rd(cid + "_lights.jpg"), rd(cid + "_mask.png")
    A = mask[..., 0]
    day = np.asarray(Image.open(day_p).convert("RGB")).astype(np.float64) / 255
    if day.shape[:2] != A.shape or land.shape[:2] != A.shape:
        sys.exit("lands_to_planes.py: the day's picture (%s) and the night's (%s) are not the same size" % (day.shape, land.shape))
    ch = np.load(chan_p)
    Ad, D = ch["A"].astype(np.float64), ch["D"].astype(np.float64)
    H0, W0 = Ad.shape
    c0, r0 = (W0 - w) // 2, H0 - h
    Ad, D = Ad[r0:, c0:c0 + w], D[r0:, c0:c0 + w]
    off = float(np.abs(Ad - A).mean())
    if off > 0.01:
        sys.exit("lands_to_planes.py: the day's render does not lie on the night's (%.4f)" % off)
    # the colours as the land shows them, not multiplied by its share of each point (pack_city multiplies them again)
    a = np.clip(A, 0, 1)
    un = lambda pm: np.clip(pm / np.maximum(a[..., None], 0.02), 0, 1)
    night = un(np.clip(land + lights, 0, 1))
    dayc = un(day)
    if W:
        size = (W, max(2, round(W * h / w)))
        rs = lambda x: np.asarray(Image.fromarray((np.clip(x, 0, 1) * 255 + 0.5).astype(np.uint8)).resize(size, Image.LANCZOS)).astype(np.float64) / 255
        night, dayc = rs(night), rs(dayc)
        a = np.asarray(Image.fromarray((a * 255 + 0.5).astype(np.uint8)).resize(size, Image.LANCZOS)).astype(np.float64) / 255
        yi = (np.arange(size[1]) * D.shape[0] // size[1])[:, None]; xi = (np.arange(size[0]) * D.shape[1] // size[0])[None, :]
        D = D[yi, xi]
    hh, ww = a.shape
    planes = {}
    for tag, rgb in (("day", dayc), ("night", night)):
        rgb, moved = PC.hue_clamp(rgb)
        print("%s: %d pixels moved out of purple's hues" % (tag, moved))
        pm = rgb * a[..., None]
        R, G, B = pm[..., 0], pm[..., 1], pm[..., 2]
        Y = 0.299 * R + 0.587 * G + 0.114 * B
        Cb = 0.5 - 0.168736 * R - 0.331264 * G + 0.5 * B
        Cr = 0.5 + 0.5 * R - 0.418688 * G - 0.081312 * B
        h2, w2 = hh // 2, ww // 2
        half = lambda x: x[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2).mean((1, 3))
        planes["Y_" + tag] = np.clip(np.round(Y * 255), 0, 255).astype(np.uint8)
        planes["C_" + tag] = np.clip(np.round(np.concatenate([half(Cb), half(Cr)], 0) * 255), 0, 255).astype(np.uint8)
    planes["A"] = np.clip(np.round(a * 255), 0, 255).astype(np.uint8)
    # the nearness: the eye's height over each point's horizontal distance (D is along the ray, in km)
    el = np.radians(el_top - (np.arange(hh) + 0.5) / hh * (el_top - el_foot))[:, None]
    dh = np.maximum(D * 1000.0 * np.cos(el), 1.0)
    cov = a > 0.02
    disp = np.where(cov, EYE / dh, 0.0)
    d2, c2 = disp.copy(), cov.copy()
    for _ in range(4):   # carried a few points out past the city's edges, so an edge never reads as far away
        acc = np.zeros_like(d2); n = np.zeros_like(d2)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                sd = np.roll(np.roll(d2, dy, 0), dx, 1); sc = np.roll(np.roll(c2, dy, 0), dx, 1)
                acc += np.where(sc, sd, 0); n += sc
        fill = (~c2) & (n > 0)
        d2 = np.where(fill, acc / np.maximum(n, 1), d2); c2 = c2 | fill
    h2, w2 = hh // 2, ww // 2
    Dh = d2[:h2 * 2, :w2 * 2].reshape(h2, 2, w2, 2).max((1, 3))
    if Dh.max() > DISP:
        print("note: %d points nearer than the scale keeps (%.5f > %.5f)" % (int((Dh > DISP).sum()), Dh.max(), DISP))
    planes["D"] = np.clip(np.round(Dh / DISP * 255), 0, 255).astype(np.uint8)
    sizes = {}
    for k, arr in planes.items():
        raw, err = PC.grey_webp(arr, lossless=k in ("A", "D"), q=88 if k.startswith("C") else 86)
        open(os.path.join(out, "city_%s.webp" % k), "wb").write(raw)
        sizes[k] = len(raw)
        print("%-8s %5d x %-4d %7d bytes  mean error %.2f" % (k, arr.shape[1], arr.shape[0], len(raw), err))
    foot = cov[-6:].any(0)
    shore_m = float(np.median(D[-6:][cov[-6:]]) * 1000.0) if foot.any() else 380.0
    dj = os.path.join(os.path.dirname(chan_p), "day.json")
    sun = json.load(open(dj)).get("sun") if os.path.exists(dj) else None
    # the renders give the sun's bearing turning to the right (x to the right, bearing atan2(x, y)); the head (pool.js) turns it to the
    # eye's left, as Babylon's (pack_city.py) does: so the sign is turned, or the city would be lit from the wrong side
    if sun:
        sun = [round(-float(sun[0]), 3), float(sun[1])]
    info = os.path.join(os.path.dirname(chan_p), "info.json")
    haze = float(json.load(open(info)).get("haze_km", 9.0)) * 1000.0 if os.path.exists(info) else 9000.0
    m = {"id": cid, "lon": round(-j["az"][0], 4), "latMin": el_foot, "latMax": el_top, "H": EYE, "disp": DISP, "shore": round(EYE / shore_m, 6),
         "sun": sun or [122.0, 27.0], "size": [ww, hh], "haze": haze}
    json.dump(m, open(os.path.join(out, "city.json"), "w"))
    print("in all %d KB" % (sum(sizes.values()) // 1024), json.dumps(m))


if __name__ == "__main__":
    main()

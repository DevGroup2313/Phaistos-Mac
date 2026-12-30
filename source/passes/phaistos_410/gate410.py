"""4.10: Babylon's gate on the Mentes head in the blue of the Quiet Screen's own Babylon (30 December 2026).

Her words: "The blue of the Babylon city gate looks off and a different shade from the one of the Quiet Screen page." Measured on the
two (the Quiet Screen's walk in Babylon, and the head's city by Day): the walk's glazed brick is hue 216 degrees, saturation 0.73,
value 0.59; the head's is hue 209, saturation 0.51, value 0.53, a greyer and darker blue. The head's city is kept as two grey planes,
its brightness (Y) and its colour (C: Cb over Cr, half as fine), joined in the shader by JPEG's own formulas; so only the glazed blue
of the city (its gate, its walls' blue bands, the shrine on the tower) is moved to the walk's blue, by Day and by Night alike, and the
planes are written back. Nothing else of the picture changes.
    python3 gate410.py <phaistos.html>"""
import base64, colorsys, io, json, sys
import numpy as np
from PIL import Image

PAGE = sys.argv[1]
s = open(PAGE, encoding="utf-8").read()
# as measured: by Day the hue turned 7 degrees, the saturation and the value raised; by Night (its glaze stored paler) a little less turn
AMT = {"day": (7.0 / 360.0, 1.43, 1.22, 0.10), "night": (5.0 / 360.0, 1.5, 1.10, 0.05)}


def dec(u):
    return np.asarray(Image.open(io.BytesIO(base64.b64decode(u.split(",", 1)[1]))).convert("L"), dtype=np.float32) / 255.0


def enc(a, q):
    im = Image.fromarray(np.clip(a * 255.0 + 0.5, 0, 255).astype(np.uint8), "L").convert("RGB")
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


def hsv_of(rgb):
    mx = rgb.max(-1); mn = rgb.min(-1); ch = mx - mn; hue = np.zeros_like(mx); m = ch > 1e-5
    rr, gg, bb = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    hb = m & (mx == bb); hue[hb] = (4.0 + (rr[hb] - gg[hb]) / ch[hb]) / 6.0
    hg = m & (mx == gg) & ~hb; hue[hg] = (2.0 + (bb[hg] - rr[hg]) / ch[hg]) / 6.0
    hr = m & (mx == rr) & ~hb & ~hg; hue[hr] = (((gg[hr] - bb[hr]) / ch[hr]) % 6.0) / 6.0
    return hue, np.where(mx > 1e-5, ch / np.maximum(mx, 1e-5), 0.0), mx


def rgb_of(h, s_, v):
    hh = (h % 1.0) * 6.0; k = np.floor(hh).astype(int) % 6; f = hh - np.floor(hh)
    p_ = v * (1 - s_); q_ = v * (1 - s_ * f); t_ = v * (1 - s_ * (1 - f)); out = np.zeros(h.shape + (3,), np.float32)
    for kk, (a_, b_, c_) in enumerate(((v, t_, p_), (q_, v, p_), (p_, v, t_), (p_, q_, v), (t_, p_, v), (v, p_, q_))):
        sel = k == kk; out[..., 0][sel] = a_[sel]; out[..., 1][sel] = b_[sel]; out[..., 2][sel] = c_[sel]
    return out


def glazed(rgb, cover, s0=0.10):
    """how much each pixel is glazed blue brick: a blue hue, some colour, on the city"""
    h, s_, v = hsv_of(rgb); deg = h * 360.0
    w = np.clip(1.0 - np.abs(deg - 212.0) / 28.0, 0.0, 1.0) * np.clip((s_ - s0) / 0.12, 0.0, 1.0) * cover
    from PIL import ImageFilter
    w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8)), dtype=np.float32) / 255.0
    return w, h, s_, v


def move(rgb, cover, lk, w=None):
    DH, TS, TV, s0 = AMT[lk]
    w0, h, s_, v = glazed(rgb, cover, s0)
    w = w0 if w is None else w
    out = rgb_of(h + DH * w, np.clip(s_ * (1.0 + (TS - 1.0) * w), 0, 0.92), np.clip(v * (1.0 + (TV - 1.0) * w), 0, 1))
    return out, w


def fix_city(city, name):
    P = city["planes"]; A = dec(P["A"]); H, W = A.shape; n = {}
    for lk in ("day", "night"):
        if "Y_" + lk not in P: continue
        Y = dec(P["Y_" + lk]); C = dec(P["C_" + lk]); h2 = C.shape[0] // 2
        cb = np.asarray(Image.fromarray((C[:h2] * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32) / 255.0 - 0.5
        cr = np.asarray(Image.fromarray((C[h2:] * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32) / 255.0 - 0.5
        rgb = np.clip(np.stack([Y + 1.402 * cr, Y - 0.344136 * cb - 0.714136 * cr, Y + 1.772 * cb], -1), 0, 1)
        out, w = move(rgb, np.clip((A - 0.4) / 0.3, 0.0, 1.0), lk)
        R2, G2, B2 = out[..., 0], out[..., 1], out[..., 2]
        Y2 = 0.299 * R2 + 0.587 * G2 + 0.114 * B2; cb2 = -0.168736 * R2 - 0.331264 * G2 + 0.5 * B2 + 0.5; cr2 = 0.5 * R2 - 0.418688 * G2 - 0.081312 * B2 + 0.5
        ws = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).resize((C.shape[1], h2), Image.BOX), dtype=np.float32) / 255.0
        Cn = C.copy()
        Cn[:h2] = np.where(ws > 0.002, np.asarray(Image.fromarray((np.clip(cb2, 0, 1) * 255).astype(np.uint8)).resize((C.shape[1], h2), Image.BOX), dtype=np.float32) / 255.0, C[:h2])
        Cn[h2:] = np.where(ws > 0.002, np.asarray(Image.fromarray((np.clip(cr2, 0, 1) * 255).astype(np.uint8)).resize((C.shape[1], h2), Image.BOX), dtype=np.float32) / 255.0, C[h2:])
        P["Y_" + lk] = enc(np.where(w > 0.002, Y2, Y), 90); P["C_" + lk] = enc(Cn, 90)
        n[lk] = int((w > 0.5).sum())
    print("  %s: glazed blue moved %s" % (name, n))


def swap_json(s, key):
    i = s.index(key + "="); j = s.index("};", i)
    return i + len(key) + 1, j + 1, json.loads(s[i + len(key) + 1: j + 1])


def fix_stills(kinds):
    a, b, ST = swap_json(s2[0], "PHX_POOL_STILLS")
    n = 0
    for kind in kinds:
        for pal in ("sky", "blush"):
            kd, kn = "%s_%s_day" % (kind, pal), "%s_%s_night" % (kind, pal)
            if kd not in ST: continue
            im = Image.open(io.BytesIO(base64.b64decode(ST[kd].split(",", 1)[1]))); has_a = im.mode in ("RGBA", "LA")
            rgb = np.asarray(im.convert("RGB"), dtype=np.float32) / 255.0
            h, s_, v = hsv_of(rgb)
            cover = np.clip((0.82 - v) / 0.08, 0, 1) * np.clip((s_ - 0.22) / 0.1, 0, 1)      # by Day the sky is pale: never the glaze
            out, w = move(rgb, cover, "day")
            ST[kd] = still_enc(out, im, has_a)
            if kn in ST:
                imn = Image.open(io.BytesIO(base64.b64decode(ST[kn].split(",", 1)[1])))
                rn = np.asarray(imn.convert("RGB"), dtype=np.float32) / 255.0
                if rn.shape == rgb.shape:
                    outn, _ = move(rn, np.ones(rn.shape[:2], np.float32), "night", w=w)
                    ST[kn] = still_enc(outn, imn, imn.mode in ("RGBA", "LA"))
            n += 1
    s2[0] = s2[0][:a] + json.dumps(ST, separators=(",", ":")) + s2[0][b:]
    print("  stills moved:", n, "pairs")


def still_enc(out, im, has_a):
    o = Image.fromarray(np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8), "RGB")
    if has_a: o.putalpha(im.getchannel("A"))
    b = io.BytesIO(); o.save(b, "WEBP", quality=86, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


# Home's city, and every head's city that is Babylon
a, b, home = swap_json(s, "PHX_CITY")
fix_city(home, "hearth"); s = s[:a] + json.dumps(home, separators=(",", ":")) + s[b:]
a, b, cities = swap_json(s, "PHX_CITIES")
kinds = [k for k, c in cities.items() if isinstance(c, dict) and c.get("id") == "babylon" and c.get("planes")]
for k in kinds:
    fix_city(cities[k], k)
s = s[:a] + json.dumps(cities, separators=(",", ":"), ensure_ascii=False) + s[b:]
s2 = [s]
fix_stills(["hearth"] + kinds)
s = s2[0]
open(PAGE, "w", encoding="utf-8").write(s)
print("4.10 gate: Babylon's glazed blue as the Quiet Screen's, in", ["hearth"] + kinds)

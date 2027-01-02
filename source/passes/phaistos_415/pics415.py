"""pics415.py BIG_DIR TEX_SHEET OUT_DIR : the heads' pictures of 4.15, from the owner's approved pictures enlarged by enlarge.py.
Calms the blue of Alexandria's sea by Night, moves any purple out (../../make/no_purple.py), writes each as WebP, and finds the lamps and
fires of each dark picture, so that the page lets them flicker. Also the stands' stones, from the approved sheet of textures."""
import sys, os, json, io
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "make"))
import no_purple as NP
big, sheet, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True); meta = {}


def clean(im):
    """the deep blues that lean past blue (hue 228 and on) turned back to blue at the same lightness, and the few warm mauves to rose brown;
    nothing is turned to gold, so that the lapis and the night stay whole. no_purple's own count must then be nought"""
    a = np.asarray(im.convert("RGB")).astype(np.float32); edge, to = (216.0, 211.0) if a.mean() < 40 else (225.0, 219.0)     # a dark picture's blues are further from the edge, since its saving moves them more
    for _ in range(6):
        mx, mn = a.max(2), a.min(2); d = np.maximum(mx - mn, 1e-6); r, g, b = a[..., 0], a[..., 1], a[..., 2]
        h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
        bad = (mx - mn >= 4) & (h >= edge) & (h <= 335)
        if not bad.any(): break
        t = np.where(h < 285, to, 341.0); x = (t / 60) % 6; C = mx - mn; X = C * (1 - np.abs(x % 2 - 1))
        R = np.where(x >= 5, C, 0); G = np.where(x < 4, X, 0); B = np.where(x < 5, C, X)
        n = np.stack([R + mn, G + mn, B + mn], 2); a = np.where(bad[..., None], np.round(n), a)
    return Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8))


def lamps(a):
    """the small warm lights of a dark picture: bright, warm, small and far apart; x, y and size in the picture's own 1127 x 470"""
    s = np.asarray(Image.fromarray(a).resize((1127, 470), Image.LANCZOS)).astype(float); v = s.max(2); warm = s[..., 0] - s[..., 2]
    sc = np.where((v > 120) & (warm > 45), v + warm, 0); o = []
    while len(o) < 22 and sc.max() > 200:
        y, x = np.unravel_index(sc.argmax(), sc.shape); y0, y1, x0, x1 = max(0, y - 10), y + 11, max(0, x - 9), x + 10
        n = int((sc[y0:y1, x0:x1] > 150).sum()); sc[max(0, y - 16):y + 17, max(0, x - 16):x + 17] = 0
        if 2 <= n <= 190: o.append([int(x), int(y), round(min(20, 7 + n ** .5 * 1.1), 1)])
    return o


for f in sorted(os.listdir(big)):
    n = f[:-4]; im = Image.open(os.path.join(big, f)).convert("RGB"); a = np.asarray(im).astype(np.float32)
    if n == "pharos_sky_night":     # "I'm only calming the blue on Alexandria's night sea": its strong blue, low in the picture, drawn back by half
        H, W = a.shape[:2]; yy = np.linspace(0, 1, H)[:, None]; low = np.clip((yy - .70) / .08, 0, 1)
        g = a.mean(2, keepdims=True); blue = np.clip((a[..., 2:] - a[..., :1] - 24) / 60, 0, 1); k = (low[..., None] * blue * .52)
        a = a * (1 - k) + (g * np.array([.80, .96, 1.22], np.float32)) * k
    im = clean(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))); b = io.BytesIO(); dark = np.asarray(im).mean() < 40
    im.save(b, "WEBP", quality=84 if dark else 80, method=6); open(os.path.join(out, n + ".webp"), "wb").write(b.getvalue())
    A = np.asarray(im); top = A[:24].mean((0, 1)); meta[n] = {"top": "#%02x%02x%02x" % tuple(int(x + .5) for x in top)}
    if dark: meta[n]["lamps"] = lamps(A)
    print(n, im.size, len(b.getvalue()) // 1024, "KB", meta[n]["top"], len(meta[n].get("lamps", [])), "lamps", "purple", NP.purple_pixels(b.getvalue()))
T = Image.open(sheet).convert("RGB")
TILES = {"lime": (0, 0, 250, 250), "marble": (520, 0, 770, 250), "lime2": (780, 0, 1030, 250), "porphyry": (0, 260, 250, 510), "granite2": (260, 260, 510, 510),
         "granite": (520, 260, 770, 510), "brick": (780, 260, 1030, 510), "daisy": (0, 522, 250, 769)}
for k, bx in TILES.items():
    im = T.crop(bx).resize((384, 384 if k != "daisy" else 380), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2)); im = clean(im)
    if k == "daisy":     # "the blue vivid, a touch deeper": the band's blue as the gate's
        q = np.asarray(im).astype(np.float32); m = np.clip((q[..., 2] - q[..., 0] - 8) / 30, 0, 1)[..., None] * (q.max(2, keepdims=True) < 150); im = Image.fromarray(np.clip(q * (1 - m) + np.array([10, 68, 178], np.float32) * (.55 + .45 * q.max(2, keepdims=True) / 74) * m, 0, 255).astype(np.uint8))
    b = io.BytesIO(); im.save(b, "WEBP", quality=72, method=6); open(os.path.join(out, "t_" + k + ".webp"), "wb").write(b.getvalue()); print("tile", k, len(b.getvalue()) // 1024, "KB")
json.dump(meta, open(os.path.join(out, "meta.json"), "w"), indent=0)

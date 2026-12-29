"""Phaistos's own copy of the real sky has no pixel in purple's hues: each deep blue that leans past 228 degrees is moved to the nearest
edge of those hues and a little past it (218, a pure blue, so that the picture's compression cannot push it back), its strength and
lightness kept, as the city's planes are (pack_city.py). 14% of the photograph's pixels lean that way, the deepest blue near the top of
the band. The screen's drawing keeps every colour out of those hues besides (noPurpleQ).
    python3 no_purple_sky.py <sky8192.webp as make_sky.py wrote it> <out.webp>"""
import sys
import numpy as np
from PIL import Image

LO, HI = 228.0, 336.0


def main(src, out):
    a = np.asarray(Image.open(src).convert("RGB")).astype(np.float32) / 255.0
    mx, mn = a.max(-1), a.min(-1); c = mx - mn
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    safe = np.where(c > 1e-9, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    bad = (c * 255 >= 1.5) & (h >= LO) & (h <= HI)
    o = a.copy()
    lo = bad & (h < (LO + HI) / 2); hi = bad & ~lo
    o[lo] = np.stack([mn[lo], mn[lo] + c[lo] * ((240 - 218) / 60.0), mx[lo]], -1)
    o[hi] = np.stack([mx[hi], mn[hi], mn[hi] + c[hi] * ((360 - 346) / 60.0)], -1)
    Image.fromarray((np.clip(o, 0, 1) * 255 + 0.5).astype(np.uint8)).save(out, "WEBP", quality=82, method=6)
    print("moved out of purple's hues: %d pixels (%.1f%%)" % (int(bad.sum()), 100 * bad.mean()))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

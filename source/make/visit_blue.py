"""3.61 (22 December 2026): Phaistos's own copy of La Citadelle up close, the Quiet Screen's visit: the two pictures the owner
approved (by Day and by Night), their faint cool tint moved off purple's hues to blue, so that Phaistos carries no purple (its rule)
and the pictures keep the look she approved.

Why not the build's own way: no_purple.recolour_picture turns a purple pixel gold. On these two pictures the purple pixels are the
cool grey of the stone and the noise of the sky (hue about 231 to 240, chroma a few points out of 255): turned gold, the clouds went
yellow, the sky was speckled and the Night rock was left with gold patches. Moved to the blue just beside them they keep their look.

The rule, pixel by pixel: a pixel whose hue lies in [229.5, 332.5] (a little wider than purple's 230 to 332, for the rounding) with
a chroma (strongest channel less weakest, out of 255) of at least 1.5 takes the hue 222 (blue) if its hue is at most 281, else 338
(the pink beyond mauve), keeping its value (strongest channel) and its chroma; a pixel that the rounding to whole numbers leaves inside
purple's hues turns grey (its three channels its mean). Kept as lossless WebP (as no_purple keeps a recoloured photograph), so no
noise brings the tint back. On the approved pictures: by Day 109,152 pixels moved, no channel by more than 21 out of 255; by Night
104,993 pixels, none by more than 10; no_purple.purple_pixels then finds none in either."""
import io

LO, HI = 229.5, 332.5
SEEN = 1.5
TO_BLUE, TO_PINK, SPLIT = 222.0, 338.0, 281.0


def _hue(rgb):
    import numpy as np
    mx, mn = rgb.max(-1), rgb.min(-1)
    c = mx - mn
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    safe = np.where(c > 0, c, 1)
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    return np.where(c > 0, h, -1), c, mx


def _from_hcv(h, c, v):
    """RGB (0 to 255, floats) from hue in degrees, chroma and value"""
    import numpy as np
    hp = (h / 60.0) % 6
    x = c * (1 - np.abs(hp % 2 - 1))
    m = v - c
    z = np.zeros_like(c)
    sec = np.floor(hp).astype(int)
    r = np.choose(sec, [c, x, z, z, x, c])
    g = np.choose(sec, [x, c, c, x, z, z])
    b = np.choose(sec, [z, z, x, c, c, x])
    return np.stack([r + m, g + m, b + m], -1)


def _inside(arr):
    import numpy as np
    h, c, _ = _hue(arr[..., :3].astype(np.float64))
    return (c >= SEEN) & (h >= LO) & (h <= HI)


def blue(arr):
    """an RGB uint8 array with its purple hues moved to blue (or to pink beyond mauve); returns the new array and how many pixels moved"""
    import numpy as np
    rgb = arr[..., :3].astype(np.float64)
    h, c, v = _hue(rgb)
    hit = (c >= SEEN) & (h >= LO) & (h <= HI)
    new = arr.copy()
    if hit.any():
        to = np.where(h[hit] <= SPLIT, TO_BLUE, TO_PINK)
        new[hit, :3] = np.clip(np.round(_from_hcv(to, c[hit], v[hit])), 0, 255).astype(np.uint8)
        left = _inside(new)
        if left.any():
            g = np.round(new[left][:, :3].astype(np.float64).mean(-1)).astype(np.uint8)
            new[left, 0] = g
            new[left, 1] = g
            new[left, 2] = g
    return new, int(hit.sum())


def picture(blob):
    """the picture (a JPEG) with its purple hues moved to blue, as lossless WebP; returns (bytes, pixels moved, largest change)"""
    import numpy as np
    from PIL import Image
    arr = np.asarray(Image.open(io.BytesIO(blob)).convert("RGB"))
    new, n = blue(arr)
    if _inside(new).any():
        raise SystemExit("visit_blue: a pixel was left inside purple's hues")
    buf = io.BytesIO()
    Image.fromarray(new, "RGB").save(buf, "WEBP", lossless=True, quality=100, method=6)
    return buf.getvalue(), n, int(np.abs(new.astype(int) - arr.astype(int)).max())

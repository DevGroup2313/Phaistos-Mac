"""3.56 (19 December 2026): a medallion's gold in the Send key's own gold.

Her words (19 December 2026): "I also want for the gold medaillions for the "Chat, Code, Mentes and Concordia" pages and cards on the Home
page are also made the same shade of gold as the "Send" buttons. The gold throughout the entire Phaistos app should be consistent and have
full parity." The medallions were painted in champagne gold (medal_render.py), paler and greyer than the Send key, whose gold is measured
from the golden tripod (design.css, 3.35): by Day its lit gold, by Night its fire-lit bronze. Each gold pixel of a medallion (warm and
coloured; the enamel, pearl, rose, navy or wine, is left as it is) takes the Send key's gold at its own lightness, so every bevel, rib and
engraved line keeps its light and shade, and only the metal's colour changes. The Day pictures take the Day gold and the Night pictures
(_n, _bn) the Night gold, as the Send key changes with the look. Silver (_s) is left silver.

    send_gold(raw, night) -> the same picture (lossless WebP) with its gold in the Send key's"""
import io
import numpy as np
from PIL import Image

# the Send key's own colours (design.css, .phx-ask-send), from its shade to its light; and by Night, its fire-lit bronze
DAY = ["#3b2709", "#6d4e26", "#8e6935", "#b38748", "#c69954", "#c89953", "#d9b264", "#e0bb6a", "#e4c272", "#f6e09a", "#f8e68b", "#fffbe4"]
NIGHT = ["#1e0e03", "#2e1708", "#522e12", "#9a5a20", "#a8652a", "#b0702c", "#c4823a", "#c98a3a", "#d0903f", "#f0b65c", "#f4c16a", "#fde6ae"]


def _rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float64) / 255


def _luma(c):
    return float(c @ np.array([0.2126, 0.7152, 0.0722]))


def _ramp(cols):
    pts = sorted(((_luma(_rgb(h)), _rgb(h)) for h in cols), key=lambda x: x[0])
    ys = np.array([p[0] for p in pts]); cs = np.stack([p[1] for p in pts])
    return ys, cs


RAMP = {False: _ramp(DAY), True: _ramp(NIGHT)}
# each look's lightness, so that the medallions' gold, measured as the screen draws it, is the Send key's (by Day the Send key's gold
# pixels average #caab6e and the medallions' #cba865; by Night #af7d3f and #b27532: the champagne was #b39d6d in both looks)
LIFT = {False: 1.13, True: 0.80}


def _smooth(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def recolour(a, night, lift=1.0):
    """a: float RGBA array 0..1 -> the same with its gold in the Send key's gold (lift: the lightness scaled before the ramp)"""
    rgb, al = a[..., :3], a[..., 3:]
    mx, mn = rgb.max(-1), rgb.min(-1)
    c = mx - mn
    safe = np.where(c > 1e-9, c, 1)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    h = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4)) * 60
    sat = np.where(mx > 1e-6, c / np.maximum(mx, 1e-6), 0)
    # gold: a warm hue, and enough colour to be metal rather than enamel (its weight falls off softly, so no edge shows)
    w = _smooth(0.07, 0.18, sat) * _smooth(14, 24, h) * (1 - _smooth(64, 76, h)) * _smooth(0.015, 0.05, c)
    Y = (rgb @ np.array([0.2126, 0.7152, 0.0722])) * lift
    ys, cs = RAMP[bool(night)]
    new = np.stack([np.interp(Y, ys, cs[:, k]) for k in range(3)], -1)
    out = rgb + (new - rgb) * w[..., None]
    return np.concatenate([np.clip(out, 0, 1), al], -1), w


def send_gold(raw, night, lift=None):
    a = np.asarray(Image.open(io.BytesIO(raw)).convert("RGBA")).astype(np.float64) / 255
    out, _ = recolour(a, night, LIFT[bool(night)] if lift is None else lift)
    buf = io.BytesIO()
    Image.fromarray((out * 255 + .5).astype(np.uint8), "RGBA").save(buf, "WEBP", lossless=True, quality=100, method=4)
    return buf.getvalue()

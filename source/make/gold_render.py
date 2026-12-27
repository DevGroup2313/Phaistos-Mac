"""Phaistos in real gold (28 November 2026).

Her words: "I want the Phaistos logo to be golden and really glisten and shine but also have a true 3D sleek and refined gold look for
the carved Phi drawing, I want it to look like real gold in the same way Ingenium's Adamas' diamond"; "I want crisps and beautiful 3D
rendered drawings and designs throughout Phaistos pages".

So the drawings are not painted gold any more: they are rendered. Each one (the logo and the pages' emblems, from logos3.json and
emblems.json) is turned into a relief: every layer of the drawing stands at its own height, its edges rounded as a goldsmith rounds
them, its engraved lines cut into it. That relief is then lit as polished metal is lit in a studio: a large soft light from the upper
left, a rim light at the right, a bright strip light, a dark floor below (it is the dark in a reflection that makes gold look like
gold), with gold's own reflectance and the white sheen it takes at a grazing angle. The parts of a drawing that are not gold (a page,
an eye) keep their colour and are lit as lacquer. The strip light is moved across the logo frame by frame, so it glistens as it turns.

    python3 gold_render.py renders/<logo key> <logo key>     (needs Chromium for the layers, through Playwright)
writes  logo_frames.webp   the logo, 32 frames side by side, the light passing across it (frame 0 is it at rest; 1 to 23 the pass)
        logo_1024.png      the logo at rest, 1024 points, for the icons
        emblem_<name>.png  each page's emblem at rest, 640 points (sharp at the heads' size on a fine screen)
make_phaistos.py carries them into the app.
"""
import json, math, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
GOLD_F0 = np.array([1.0, 0.72, 0.27])          # the reflectance of polished yellow gold at normal incidence (linear light)
# the other metals she may choose (28 November: "Maybe the gold should change"): (reflectance, its pale at a glancing angle, how much of
# the drawing's own gold tint to keep)
METALS = {"gold": (np.array([1.0, 0.72, 0.27]), np.array([1.0, 0.86, 0.6]), 0.25),
          "rose": (np.array([0.98, 0.62, 0.50]), np.array([1.0, 0.84, 0.78]), 0.0),
          "white": (np.array([0.90, 0.88, 0.84]), np.array([0.98, 0.97, 0.95]), 0.0)}
METAL = "gold"
WARM = np.array([1.0, 0.96, 0.9])               # the studio's light, a little warm


def layers_to_masks(items, size):
    """each layer of each drawing, rasterised alone by Chromium: {name: [(z, rgba array), ...]}, and the whole drawing flattened"""
    js = r"""
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [IN, OUT, S] = process.argv.slice(2); const items = JSON.parse(fs.readFileSync(IN, 'utf8')); const size = +S;
(async () => {
  const b = await pw.chromium.launch(); const p = await (await b.newContext({ viewport: { width: size, height: size }, deviceScaleFactor: 1 })).newPage();
  const out = {};
  for (const [name, L] of Object.entries(items)) {
    out[name] = [];
    for (let i = 0; i <= L.layers.length; i++) {
      const svgs = i < L.layers.length ? [L.layers[i].svg] : L.layers.map((x) => x.svg);
      await p.setContent('<!doctype html><html><body style="margin:0;background:transparent">' + svgs.map((s) => '<div style="position:absolute;left:0;top:0;width:' + size + 'px;height:' + size + 'px">' + s.replace('<svg ', '<svg width="' + size + '" height="' + size + '" ') + '</div>').join('') + '</body></html>');
      const buf = await p.screenshot({ omitBackground: true, clip: { x: 0, y: 0, width: size, height: size } });
      out[name].push(buf.toString('base64'));
    }
  }
  fs.writeFileSync(OUT, JSON.stringify(out)); await b.close();
})();
"""
    d = tempfile.mkdtemp()
    open(os.path.join(d, "r.js"), "w").write(js)
    json.dump(items, open(os.path.join(d, "in.json"), "w"))
    subprocess.run(["node", os.path.join(d, "r.js"), os.path.join(d, "in.json"), os.path.join(d, "out.json"), str(size)], check=True)
    raw = json.load(open(os.path.join(d, "out.json")))
    import base64, io
    res = {}
    for name, shots in raw.items():
        arrs = [np.asarray(Image.open(io.BytesIO(base64.b64decode(s))).convert("RGBA")).astype(np.float64) / 255 for s in shots]
        res[name] = ([(items[name]["layers"][i].get("z", 0), arrs[i], items[name]["layers"][i].get("flat", False)) for i in range(len(items[name]["layers"]))], arrs[-1])
    return res


def blur(a, r):
    im = Image.fromarray(np.clip(a * 65535, 0, 65535).astype(np.uint16) if False else (np.clip(a, 0, 1) * 255).astype(np.uint8))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float64) / 255


def fblur(a, r):
    """a Gaussian blur for a float field (in four 8-bit slices would lose depth): done in float with a separable kernel"""
    rad = max(1, int(r * 3))
    x = np.arange(-rad, rad + 1)
    k = np.exp(-(x * x) / (2 * r * r)); k /= k.sum()
    p = np.pad(a, rad, mode="edge")
    t = sum(k[i] * p[:, i:i + a.shape[1]] for i in range(len(k)))[rad:rad + a.shape[0], :]
    t = np.pad(t, ((0, 0), (0, 0)))
    p2 = np.pad(t, ((rad, rad), (0, 0)), mode="edge")
    return sum(k[i] * p2[i:i + a.shape[0], :] for i in range(len(k)))


def relief(layers, size, bevel):
    """the drawing as a height field: each layer at its depth, its edges rounded; engraved (dark) lines cut in"""
    H = np.zeros((size, size))
    cover = np.zeros((size, size))
    span = max(1e-6, max(z for z, _, _ in layers) - min(z for z, _, _ in layers))
    z0 = min(z for z, _, _ in layers)
    for z, arr, flat in layers:
        a = arr[..., 3]
        if a.max() < .05:
            continue
        m = (a > .5).astype(np.float64)
        prof = fblur(m, bevel)                                       # rounded edge: 0 outside, rising to 1 inside
        prof = np.clip((prof - .5) * 2, 0, 1) ** .55 * m
        dome = fblur(m, bevel * 5.5)                                 # a gentle swell across the whole face
        prof = (0.62 * prof + 0.38 * np.clip((dome - .5) * 2, 0, 1) ** .8) * m
        base = (z - z0) / span
        h = base * 0.55 + prof * 0.45
        # a layer's engraved lines (its darker strokes) are cut into it
        lum = arr[..., :3] @ np.array([.299, .587, .114])
        groove = np.clip((0.42 - lum) / 0.3, 0, 1) * (a > .5) * (0 if flat else 1)
        h = h - groove * 0.17
        H = np.where(a > .5, np.maximum(H, h) if flat else h, H)
        cover = np.maximum(cover, a)
    return fblur(H, 0.8), cover


def env(R, sweep):
    """the studio, as seen in a reflection: R points from the surface (x right, y down, z toward the viewer)"""
    x, y, z = R[..., 0], R[..., 1], R[..., 2]
    def lobe(d, w, s):
        d = np.array(d) / np.linalg.norm(d)
        c = np.clip(x * d[0] + y * d[1] + z * d[2], -1, 1)
        return s * np.exp(-((np.arccos(c) / w) ** 2))
    sky = 0.3 + 0.75 * np.clip(-y * 0.6 + 0.45, 0, 1)                   # brighter above, falling toward the horizon
    floor = np.where(y > 0.15, 0.22 + 0.3 * np.exp(-((y - .15) / .3) ** 2), 1.0)   # the dark floor: what makes metal read as metal
    key = lobe((-0.5, -0.66, 0.56), 0.62, 3.6)                         # the large soft light, upper left
    rim = lobe((0.85, -0.25, 0.46), 0.22, 2.2)                         # the rim light, at the right
    top = lobe((0.1, -0.95, 0.3), 0.3, 1.3)
    strip = 5.5 * np.exp(-((x - sweep) / 0.075) ** 2) * np.clip(1 - np.abs(y + 0.15) / 0.9, 0, 1) if sweep is not None else 0
    return (sky + key + rim + top + strip) * floor * 1.0


def shade(H, cover, albedo, scale, sweep):
    gy, gx = np.gradient(H)
    n = np.stack([-gx * scale, -gy * scale, np.ones_like(H)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    h, w = H.shape
    yy, xx = np.mgrid[0:h, 0:w]
    V = np.stack([(w / 2 - xx) / (w * 1.4), (h / 2 - yy) / (h * 1.4), np.ones_like(H)], -1)
    V /= np.linalg.norm(V, axis=-1, keepdims=True)
    nv = np.clip((n * V).sum(-1), 0, 1)
    R = 2 * nv[..., None] * n - V
    nz = nv
    E = env(R, sweep)[..., None] * WARM
    fres = (1 - np.clip(nz, 0, 1)) ** 5
    # metal where the drawing is gold (warm, saturated, or its dark gold lines); lacquer elsewhere (a page, an eye)
    a = albedo
    mx, mn = a.max(-1), a.min(-1)
    sat = np.where(mx > 1e-3, (mx - mn) / np.maximum(mx, 1e-3), 0)
    hue_ok = (a[..., 0] >= a[..., 1]) & (a[..., 1] >= a[..., 2] - 0.02)
    metal = np.clip((sat - 0.18) / 0.2, 0, 1) * hue_ok
    lum_a = a @ np.array([.299, .587, .114])
    near = np.clip(fblur(metal, 2.5) * 1.7, 0, 1)
    metal = np.maximum(metal, near * (lum_a > 0.72))
    lin_alb = np.clip(a, 0, 1) ** 2.2
    tint = lin_alb / np.maximum(lin_alb.max(-1, keepdims=True), 1e-3)            # the drawing's own gold, from pale to deep
    f0, pale, keep = METALS[METAL]
    F0 = f0 * ((1 - keep) + keep * tint) * (0.6 + 0.4 * np.clip(mx, 0, 1)[..., None])
    F = F0 + (pale - F0) * fres[..., None] * 0.45     # at a glancing angle the metal pales, but keeps its colour
    # gold reflected in gold deepens its colour: the less light a point takes, the more of its reflection has come off gold first
    lum = np.clip(E.mean(-1, keepdims=True) / 3.0, 0, 1)
    spec_metal = E * np.power(np.clip(F, 1e-4, 1), 1 + 0.75 * (1 - lum))
    L = np.array([-0.5, -0.65, 0.57]); L /= np.linalg.norm(L)
    diff = np.clip(n @ L, 0, 1)[..., None]
    lacquer = lin_alb * (0.32 + 0.78 * diff) + (0.04 + 0.6 * fres[..., None]) * E * 0.35
    col = spec_metal * metal[..., None] + lacquer * (1 - metal[..., None])
    ao = 0.7 + 0.3 * np.clip(H * 1.6, 0, 1)[..., None]
    col = col * ao
    col = col * 0.82
    k = np.clip(col - 0.78, 0, None)
    col = np.where(col < 0.78, col, 0.78 + k / (1 + k * 1.4))                                         # a soft roll-off, so the brightest gold stays gold
    srgb = np.where(col <= 0.0031308, col * 12.92, 1.055 * np.power(np.clip(col, 0, None), 1 / 2.4) - 0.055)
    rgba = np.concatenate([np.clip(srgb, 0, 1), cover[..., None]], -1)
    return (rgba * 255 + .5).astype(np.uint8)


def render(item_layers, flat, size, out_size, bevel, scale, sweeps):
    H, cover = relief(item_layers, size, bevel)
    albedo = flat[..., :3]
    frames = []
    for s in sweeps:
        im = Image.fromarray(shade(H, cover, albedo, scale, s), "RGBA")
        frames.append(im.resize((out_size, out_size), Image.LANCZOS))
    return frames


if __name__ == "__main__":
    out = sys.argv[1]; key = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "phi"
    if "--metal" in sys.argv:
        METAL = sys.argv[sys.argv.index("--metal") + 1]
    if "--layers" in sys.argv:
        LAYERS_FROM = sys.argv[sys.argv.index("--layers") + 1]
    else:
        LAYERS_FROM = None
    os.makedirs(out, exist_ok=True)
    logos = json.load(open(os.path.join(HERE, "logos3.json")))
    emb = json.load(open(os.path.join(HERE, "emblems.json")))
    items = {"logo": logos[key]}
    for k in ("chat", "code", "models", "blend", "guide", "settings"):
        items[k] = emb[k]
    S = 1024
    import pickle
    cache = LAYERS_FROM or os.path.join(out, "layers_%s.pickle" % key)
    if os.path.exists(cache) and "--fresh" not in sys.argv:
        masks = pickle.load(open(cache, "rb"))
    else:
        masks = layers_to_masks(items, S); pickle.dump(masks, open(cache, "wb"))
    if "--logo-only" in sys.argv:
        lay, flat = masks["logo"]
        fr = render(lay, flat, S, 320, bevel=14, scale=34, sweeps=[None, -0.4, 0.1, 0.5])
        sheet = Image.new("RGBA", (320 * 4, 320), (252, 250, 244, 255))
        for i, f in enumerate(fr): sheet.paste(f, (320 * i, 0), f)
        sheet.save(os.path.join(out, "logo_try.png")); sys.exit(0)
    # the logo: at rest, then the strip light passing across it
    lay, flat = masks["logo"]
    sweeps = [None] + [(-1.0 + 2.0 * i / 22) for i in range(23)] + [None] * 8
    # (480 points a frame: the logo stays sharp at Home's size on a fine screen; the strip is 15,360 points wide, under WebP's limit)
    FR = 480
    frames = render(lay, flat, S, FR, bevel=14, scale=34, sweeps=sweeps)
    strip = Image.new("RGBA", (FR * len(frames), FR))
    for i, f in enumerate(frames):
        strip.paste(f, (FR * i, 0))
    strip.save(os.path.join(out, "logo_frames.webp"), "WEBP", lossless=True, quality=100, method=6)
    big = render(lay, flat, S, 1024, bevel=14, scale=34, sweeps=[None])[0]
    big.save(os.path.join(out, "logo_1024.png"), "PNG", optimize=True)
    for k in ("chat", "code", "models", "blend", "guide", "settings"):
        lay, flat = masks[k]
        render(lay, flat, S, 640, bevel=10, scale=26, sweeps=[None])[0].save(os.path.join(out, "emblem_%s.png" % k), "PNG", optimize=True)
    print("rendered:", ", ".join(sorted(os.listdir(out))))

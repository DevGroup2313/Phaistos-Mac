"""Babylon's live 3D model (Phaistos 3.36): the city as it stands behind its trees, and the trees alone, packed as grey planes.
    python3 pack3d.py <with_trees.png> <with_trees_night.png> <with_trees_depth.npy> <no_trees.png> <no_trees_night.png> <no_trees_depth.npy> <out_dir>
The live model's walls and roofs take their colour from the render made with the plants hidden from the eye (their shadows kept), so a
wall a palm stood before is still a wall when the eye moves; each tree and palm is a card of its own, coloured by the render made with
them. Both renders are the head's band (8192 by 656, 160 degrees across, latitude -3.2 to 9.6), from the same eye 5 m over the river.
Each layer goes as grey planes, as pack_city.py packs the city (its brightness Y, its colour differences Cb and Cr at half size one above
the other, its coverage A, its nearness D), at 4096 by 328: the nearness at full size here, since the model tests each of its points
against it. A tree's pixel is one where the render with the plants is nearer than the render without them (or where only it has
anything at all), so its picture holds nothing but the plants. Every pixel is first kept out of purple's hues (pack_city.hue_clamp)."""
import json, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pack_city import hue_clamp, grey_webp

H, DISP, LON, L0, L1 = 5.0, 0.045, 80.0, -3.2, 9.6


def rgba(p):
    a = np.asarray(Image.open(p).convert("RGBA")).astype(np.float64) / 255
    rgb, moved = hue_clamp(a[..., :3])
    print("%s: %d pixels moved out of purple's hues" % (os.path.basename(p), moved))
    return rgb, a[..., 3]


def half(x):
    h, w = x.shape[0] // 2, x.shape[1] // 2
    return x[:h * 2, :w * 2].reshape(h, 2, w, 2, *x.shape[2:]).mean((1, 3))


def halfmax(x):
    h, w = x.shape[0] // 2, x.shape[1] // 2
    return x[:h * 2, :w * 2].reshape(h, 2, w, 2).max((1, 3))


def ycc(pm):
    R, G, B = pm[..., 0], pm[..., 1], pm[..., 2]
    Y = 0.299 * R + 0.587 * G + 0.114 * B
    Cb = 0.5 - 0.168736 * R - 0.331264 * G + 0.5 * B
    Cr = 0.5 + 0.5 * R - 0.418688 * G - 0.081312 * B
    C = np.concatenate([half(Cb), half(Cr)], 0)
    q = lambda v: np.clip(np.round(v * 255), 0, 255).astype(np.uint8)
    return q(Y), q(C)


def nearness(dep, cov):
    hh = dep.shape[0]
    el = np.radians(L1 - (np.arange(hh) + 0.5) / hh * (L1 - L0))[:, None]
    dh = dep * np.cos(el)
    return np.where(cov & (dep < 1e9), H / np.maximum(dh, 1.0), 0.0)


def carry(d, cov, n=3):
    """the nearness carried a few pixels out past its edges, so an edge never reads as far away"""
    d2, c2 = d.copy(), cov.copy()
    for _ in range(n):
        acc = np.zeros_like(d2); k = np.zeros_like(d2)
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                sd = np.roll(np.roll(d2, dy, 0), dx, 1); sc = np.roll(np.roll(c2, dy, 0), dx, 1)
                acc += np.where(sc, sd, 0); k += sc
        fill = (~c2) & (k > 0)
        d2 = np.where(fill, acc / np.maximum(k, 1), d2); c2 = c2 | fill
    return d2


def main():
    wd, wn, wdep, nd, nn, ndep, out = sys.argv[1:8]
    os.makedirs(out, exist_ok=True)
    Wd, aW = rgba(wd); Wn, aWn = rgba(wn); Nd, aN = rgba(nd); Nn, aNn = rgba(nn)
    dW = np.load(wdep).astype(np.float64); dN = np.load(ndep).astype(np.float64)
    assert dW.shape == aW.shape == dN.shape == aN.shape, (dW.shape, aW.shape, dN.shape, aN.shape)
    cd = np.abs(Wd - Nd).max(-1)        # a plant close before a wall: nearer by a little, and a colour of its own
    near = (dW < dN - np.maximum(0.6, 0.004 * np.minimum(dN, 1e5))) | ((dW < dN - 0.2) & (cd > 0.05))
    tree = (aW > 0.02) & ((near & (dW < 1e9)) | (aN < 0.02))
    print("tree pixels: %.1f%% of the band" % (100.0 * tree.mean()))
    aT = aW * tree
    planes = {}
    for tag, rgbW, rgbN, cN in (("day", Wd, Nd, aN), ("night", Wn, Nn, aNn)):
        planes["trees_Y_" + tag], planes["trees_C_" + tag] = ycc(half(rgbW * aT[..., None]))
        planes["city_Y_" + tag], planes["city_C_" + tag] = ycc(half(rgbN * cN[..., None]))
    q = lambda v: np.clip(np.round(v * 255), 0, 255).astype(np.uint8)
    planes["trees_A"] = q(half(aT)); planes["city_A"] = q(half(aN))
    covN = aN > 0.02
    planes["city_D"] = q(halfmax(carry(nearness(dN, covN), covN)) / DISP)
    planes["trees_D"] = q(halfmax(carry(nearness(dW, tree), tree, 2)) / DISP)
    sizes = {}
    for k, a in planes.items():
        raw, err = grey_webp(a, lossless=k.endswith("_A") or k.endswith("_D"), q=88 if "_C_" in k else 86)
        open(os.path.join(out, "%s.webp" % k), "wb").write(raw); sizes[k] = len(raw)
        print("%-14s %5d x %-4d %7d bytes  mean error %.2f" % (k, a.shape[1], a.shape[0], len(raw), err))
    meta = {"lon": LON, "latMin": L0, "latMax": L1, "H": H, "disp": DISP, "size": [planes["city_A"].shape[1], planes["city_A"].shape[0]]}
    json.dump(meta, open(os.path.join(out, "planes.json"), "w"))
    print("in all %d KB" % (sum(sizes.values()) // 1024), json.dumps(meta))


if __name__ == "__main__":
    main()

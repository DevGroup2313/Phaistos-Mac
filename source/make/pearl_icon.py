"""Phaistos's iPhone and iPad icon (3.9, 30 November 2026): the Carved Phi in its own gold, large, on the light pearl porcelain of the 3D
medallions' faces (their pale guilloche: waved rings and a fine sunburst under a glaze), lit from the upper left as they are; no yellow tile.
Her words: "why did you add this stupid yellow background instead of the gold and why is the logo smaller inside of this stupid yellow
square? ... bring it back now for the Iphone builds or at least replace it with the light pearl design of Phaistos 3D headers to keep in
line with the golden Ancient Greek Olympian look".   python3 pearl_icon.py <out.png> [size=1024]"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))


def pearl(N=1024):
    yy, xx = np.mgrid[0:N, 0:N]
    c = N / 2; x = (xx + .5 - c) / c; y = (yy + .5 - c) / c; r = np.sqrt(x * x + y * y); ph = np.arctan2(y, x)
    face = np.array([.905, .948, .992])                                    # the medallions' pale-blue porcelain (medal_render.FACES)
    gw = .5 + .5 * np.cos(2 * np.pi * (r * 30 + .85 * np.sin(ph * 10)))    # waved rings
    sb = .5 + .5 * np.cos(ph * 120)                                        # a fine sunburst
    pf = 1 + .07 * (gw - .5) + .035 * (sb - .5)
    light = 1.03 - .1 * np.clip((x * .55 + y * .75 + .2), -1, 1.4) - .06 * np.clip(r - .7, 0, 1)   # the glaze lit from the upper left
    col = face[None, None, :] * (pf * light)[..., None]
    glint = np.exp(-(((x + .42) / .55) ** 2 + ((y + .5) / .3) ** 2)) * .1   # the window's soft pane in the glaze
    col = col + glint[..., None]
    return np.clip(col, 0, 1)


def icon(out, N=1024):
    bg = Image.fromarray((pearl(N) * 255 + .5).astype(np.uint8), "RGB").convert("RGBA")
    logo = Image.open(os.path.join(HERE, "renders", "phi", "logo_1024.png")).convert("RGBA")
    a = np.asarray(logo)[..., 3]; ys, xs = np.nonzero(a > 8); logo = logo.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    h = int(N * .78); w = int(logo.width * h / logo.height); logo = logo.resize((w, h), Image.LANCZOS)
    # its shadow on the porcelain, soft, a little below and to the right (the light is above, on the left)
    sh = Image.new("RGBA", logo.size, (40, 70, 110, 0)); sa = np.asarray(logo)[..., 3].astype(np.float64) * .34
    sh.putalpha(Image.fromarray(sa.astype(np.uint8))); sh = sh.filter(ImageFilter.GaussianBlur(N * .012))
    ox, oy = (N - w) // 2, (N - h) // 2
    bg.alpha_composite(sh, (ox + int(N * .012), oy + int(N * .02)))
    bg.alpha_composite(logo, (ox, oy))
    bg.convert("RGB").save(out, "PNG", optimize=True)
    return out


if __name__ == "__main__":
    icon(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1024); print("written", sys.argv[1])

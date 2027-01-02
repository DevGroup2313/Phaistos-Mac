"""alexandria_day415.py DAY_CROPS EVENING NIGHT OUT.png : Alexandria by Day, made whole from the owner's approved checks (Phaistos 4.15).

The full picture of Alexandria by Day was lost with the session that drew it; four approved checks still hold its right side (from x 480 of
1127) behind four instruments. The pieces are laid where they belong (the lighthouse's edges aligned with the evening picture), each
instrument left out, and every pixel seen in any check is kept as it was. What no check shows is made from the same scene's other two
pictures: the sky from the Night picture, whose clouds are the Day's own, and the quay, the palaces, the ships and the water from the
evening picture, both turned to Day's colours as the seen side pairs them. The joins are spread so that no edge shows."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
crops, fe, fn, out = sys.argv[1:5]
A = lambda f: np.asarray(Image.open(f).convert("RGB")).astype(np.float32)
E, N = A(fe), A(fn); H, W = E.shape[:2]


def blur(a, r):
    """a Gaussian, channel by channel, edges held"""
    n = max(1, int(r * 2.6)); k = np.exp(-np.arange(-n, n + 1) ** 2 / (2 * r * r)).astype(np.float32); k /= k.sum(); a = a if a.ndim == 3 else a[..., None]
    p = np.pad(a, ((n, n), (0, 0), (0, 0)), "edge"); o = sum(w * p[i:i + a.shape[0]] for i, w in enumerate(k)); p = np.pad(o, ((0, 0), (n, n), (0, 0)), "edge")
    return sum(w * p[:, i:i + a.shape[1]] for i, w in enumerate(k))


def shape(size, polys=(), ells=()):
    im = Image.new("L", size, 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon(p, fill=255)
    for e in ells: d.ellipse(e, fill=255)
    return np.asarray(im.filter(ImageFilter.MaxFilter(5))) > 0


# 1. what the checks show
K = np.zeros((H, W, 3), np.float32); C = np.zeros((H, W), np.float32)
key560 = [(504, 6), (560, 6), (560, 58), (504, 58)]; key647 = [(588, 6), (647, 6), (647, 58), (588, 58)]
hide = {
    "c3.png": (480, shape((647, 436), [[(398, 12), (420, 12), (424, 70), (484, 108), (484, 130), (326, 130), (326, 108), (388, 70)], [(324, 120), (486, 120), (486, 232), (324, 232)], [(312, 226), (494, 226), (494, 292), (506, 300), (506, 362), (302, 362), (302, 300), (312, 292)],
                                            [(240, 352), (302, 316), (550, 312), (550, 340), (536, 436), (250, 436), (240, 380)], key647])),
    "c0.png": (560, shape((560, 436), [[(312, 14), (338, 14), (340, 70), (404, 106), (404, 130), (244, 130), (244, 106), (308, 70)], [(242, 120), (404, 120), (404, 232), (242, 232)], [(232, 226), (414, 226), (414, 292), (426, 300), (426, 364), (222, 364), (222, 300), (232, 292)],
                                            [(164, 354), (226, 316), (464, 312), (464, 340), (452, 436), (176, 436), (164, 382)], key560])),
    "c1.png": (560, shape((560, 436), [[(74, 66), (130, 66), (130, 112), (450, 112), (450, 66), (492, 66), (506, 108), (506, 250), (492, 262), (502, 316), (66, 300), (74, 262)], [(34, 274), (522, 292), (522, 436), (34, 436)], key560])),
    "c2.png": (560, shape((560, 436), [[(262, 290), (396, 290), (400, 366), (254, 366)], [(196, 350), (252, 322), (440, 326), (440, 436), (212, 436)], key560], [(186, 16, 474, 308)])),
}
for f, (x0, m) in hide.items():
    a = A(crops + "/" + f); h, w = a.shape[:2]; ok = (~m).astype(np.float32); ok[:3] = 0; ok[:, :3] = 0; ok[:, -6:] = 0
    yy, xx = np.mgrid[:h, :w]; r = 34
    for cy, cx in ((r, w - r), (h - r, w - r)):
        ok[((yy < r) if cy == r else (yy > h - r)) & (xx > w - r) & ((yy - cy) ** 2 + (xx - cx) ** 2 > (r - 3) ** 2)] = 0
    ok[h - 4:] = 0; x1 = min(W, x0 + w); y1 = min(H, 18 + h); wt = ok[:y1 - 18, :x1 - x0] * (2.0 if f == "c3.png" else 1.0)
    K[18:y1, x0:x1] += a[:y1 - 18, :x1 - x0] * wt[..., None]; C[18:y1, x0:x1] += wt
seen = C > 0; K[seen] /= C[seen][:, None]

# 2. sky, and what stands before it. The evening's sky is bright behind everything on the quay
yy, xx = np.mgrid[:H, :W].astype(np.float32); Le = E @ np.array([.3, .59, .11], np.float32)
obj = np.zeros((H, W), bool); d = Image.new("L", (W, H), 0); q = ImageDraw.Draw(d)
for p in ([(0, 300), (62, 296), (62, 470), (0, 470)], [(38, 296), (130, 294), (130, 470), (38, 470)], [(128, 318), (164, 312), (164, 470), (128, 470)], [(160, 306), (300, 300), (455, 294), (505, 290), (505, 470), (160, 470)], [(182, 264), (308, 264), (308, 420), (182, 420)], [(446, 256), (470, 256), (470, 400), (446, 400)],
          [(494, 240), (650, 240), (660, 250), (660, 470), (494, 470)], [(648, 74), (760, 74), (780, 470), (648, 470)], [(740, 318), (870, 318), (870, 380), (740, 380)], [(880, 312), (946, 312), (946, 384), (880, 384)], [(996, 312), (1050, 312), (1050, 384), (996, 384)], [(1054, 312), (1127, 312), (1127, 384), (1054, 384)], [(0, 372), (1127, 372), (1127, 470), (0, 470)]): q.polygon(p, fill=255)
box = np.asarray(d) > 0
top = Le.copy()
for _ in range(7): top = np.maximum(top, np.maximum(np.roll(top, 3, 1), np.roll(top, -3, 1)))      # the sky's own light beside each thing
a = np.clip((top * .90 - Le) / (top * .20), 0, 1); a[~box] = 0; a[yy > 376] = 1
solid = Image.new("L", (W, H), 0); q = ImageDraw.Draw(solid)
for p in ([(44, 312), (126, 312), (126, 372), (44, 372)], [(166, 322), (440, 306), (500, 302), (500, 376), (160, 376), (160, 330)], [(504, 290), (568, 262), (640, 288), (652, 300), (652, 376), (504, 376)], [(664, 208), (742, 208), (756, 376), (656, 376)], [(684, 142), (722, 142), (724, 206), (680, 206)], [(1060, 336), (1120, 336), (1120, 376), (1060, 376)]): q.polygon(p, fill=255)
a = np.maximum(a, np.asarray(solid) / 255.); a = np.clip(blur(a, .6)[..., 0], 0, 1)


def knn(F, T, Q, k=20, seed=3, n=3600):
    """what the seen side pairs with features like these: the weighted mean of its k nearest"""
    rng = np.random.default_rng(seed); i = rng.permutation(len(F))[:n]; F, T = F[i], T[i]; o = np.empty((len(Q), 3), np.float32); f2 = (F * F).sum(1)
    for j in range(0, len(Q), 6000):
        q = Q[j:j + 6000]; D = (q * q).sum(1)[:, None] + f2[None] - 2 * q @ F.T; b = np.argpartition(D, k, 1)[:, :k]; dd = np.take_along_axis(D, b, 1); w = np.exp(-dd / (2 * np.maximum(dd.min(1, keepdims=True), 20) * 4)); o[j:j + 6000] = (T[b] * w[..., None]).sum(1) / w.sum(1, keepdims=True)
    return o


# 3. the sky: the Night's clouds are the Day's
Nb = blur(N, 1.0); Ln = Nb @ np.array([.3, .59, .11], np.float32); Lw = blur(Ln, 9)[..., 0]
fs = np.stack([Ln * 3.2, Lw * 1.6, Nb[..., 2] * 1.4, yy / 3.0], -1); sky = a < .02
tr = sky & seen & (yy < 360); z = fs[::2, ::2]; S2 = knn(fs[tr], K[tr], z.reshape(-1, 4)).reshape(z.shape[0], z.shape[1], 3)
S = np.stack([np.asarray(Image.fromarray(S2[..., c]).resize((W, H), Image.BICUBIC)) for c in range(3)], -1)
# where there is no cloud the blue is one even sweep: the Night picture's faint blocks are not carried into it
flat = np.abs(Ln - blur(Ln, 14)[..., 0]); calm = np.clip(1 - blur(flat, 5)[..., 0] / 3.4, 0, 1); calm = np.clip(blur(calm, 4) * 1.25 - .1, 0, 1); S = blur(S, 1.2) * (1 - calm) + blur(S, 13) * calm
# 4. the quay and the water: the evening's, in the Day's colours
E1, E4 = blur(E, 1.3), blur(E, 5); fo = np.concatenate([E1 * .9, E4 * .55, N * .35, yy[..., None] / 2.2], -1); water = (yy > 400) | ((yy > 384) & (xx > 782))
band = seen & (blur((~seen).astype(np.float32), 5)[..., 0] > .004)      # the seen side's own edge, where what was made is compared with it
land = (a > .9) & ~water; tr = land & seen; go = (a > 0) & (~seen | band); B = np.zeros((H, W, 3), np.float32); B[go] = knn(fo[tr], K[tr], fo[go])
fw = np.concatenate([E1 * .5, E4 * .5, yy[..., None] * 1.6], -1); tr = water & seen; go = (yy > 378) & (~seen | band); V = np.where(go[..., None], 0, K); V[go] = knn(fw[tr], K[tr], fw[go], 30); V = blur(V, .8)
# the fine drawing of stone, sail and ripple comes from the evening picture itself
fine = (Le - blur(Le, 2.2)[..., 0])[..., None]; B = B + fine * .85; V = V + fine * .55
wa = np.clip(blur(water.astype(np.float32), 1.0), 0, 1); G = B * (1 - wa) + V * wa; P = S * (1 - a[..., None]) + G * a[..., None]
# the palace's tiles are red, as every roof of the city; its obelisk is the red granite of its pair by the temple, which the checks show
t = Image.new("L", (W, H), 0); ImageDraw.Draw(t).polygon([(164, 317), (300, 309), (452, 299), (500, 295), (502, 302), (452, 306), (300, 316), (166, 324)], fill=255); t = blur(np.asarray(t) / 255., .8) * .72
P = P * (1 - t) + np.array([206, 138, 108], np.float32) * (P.mean(-1, keepdims=True) / 176) * t
ob = Image.new("L", (W, H), 0); ImageDraw.Draw(ob).polygon([(458, 262), (464, 270), (466, 374), (450, 374), (452, 270)], fill=255); ob = blur(np.asarray(ob) / 255., .6); sh = np.roll(K, -186, 1); okk = np.roll(seen, -186, 1)[..., None]; P = np.where(okk, P * (1 - ob) + sh * ob, P)
# the causeway behind the lamp's stand: the wall's own stone, drawn by the evening picture
cw = Image.new("L", (W, H), 0); ImageDraw.Draw(cw).polygon([(752, 348), (832, 350), (836, 352), (860, 372), (858, 379), (752, 379)], fill=255); cw = blur(np.asarray(cw) / 255., 1.0); g = Le / np.maximum(blur(Le, 12)[..., 0], 1)
P = P * (1 - cw) + np.array([166, 160, 148], np.float32) * np.clip(.35 + .65 * g, .5, 1.25)[..., None] * (1.02 - (yy[..., None] - 348) / 31 * .16) * cw; band = band & (cw[..., 0] < .1)
# 5. every pixel seen is kept; the difference at its edge is spread over what was made
D = np.where(band[..., None], K - P, 0); w = band.astype(np.float32)[..., None]; M = np.zeros_like(D); got = np.zeros_like(w)
for r in (60, 30, 15, 8, 4, 2):
    bw = blur(w, r); m = blur(D * w, r) / np.maximum(bw, 1e-4); s = np.clip(bw * 6, 0, 1); M = M * (1 - s) + m * s
far = np.clip(1 - (480 - xx) / 190, 0, 1)[..., None]; R = P + M * far; edge = np.clip(blur(seen.astype(np.float32), 1.2) * 2 - 1, 0, 1); R = np.where(seen[..., None], K * edge + R * (1 - edge), R)
Image.fromarray(np.clip(R, 0, 255).astype(np.uint8)).save(out); print("Alexandria by Day", out, "seen in the checks: %.0f%%" % (seen.mean() * 100))

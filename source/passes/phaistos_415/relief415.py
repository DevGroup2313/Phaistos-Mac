"""relief415.py WORK_DIR OUT_DIR : the cylinder seal's relief (4.15): a lion, a star, a bull and a rosette drawn for Phaistos in the manner of
the gate's walls, baked as raised stone (the tablet), as carved lapis and as garnet (the roller), with the height used for the live light.
Needs node with playwright (it draws the shapes) and the stones of pics415.py in OUT_DIR."""
import sys, os, io, json, subprocess
import numpy as np
from PIL import Image, ImageFilter
work, out = map(os.path.abspath, sys.argv[1:3])
LION = '<path d="M40 96C60 78 110 74 150 78C175 70 190 50 214 42C236 32 264 36 278 52C292 57 306 68 307 78C307 88 296 94 282 94C278 108 262 118 246 122C244 132 246 140 250 150L263 186L277 191V198H246L231 156C226 150 216 146 206 146L214 186L228 191V198H198L185 148C160 151 130 149 108 142C104 152 97 160 92 168L104 189L117 193V198H88L73 168C70 158 66 150 62 144C56 156 45 165 41 172L52 191L65 194V198H36L21 170C23 150 29 130 34 118C31 110 33 102 40 96Z"/><path d="M42 99C14 92 2 62 15 38C19 30 28 30 31 38" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><ellipse cx="31" cy="42" rx="8" ry="12"/>'
BULL = '<path d="M30 84C60 69 120 69 170 74C196 72 214 61 232 57C250 53 262 49 276 53C293 57 306 72 309 87C309 95 298 99 288 95C276 93 268 97 262 105C251 120 241 128 230 134L232 151L241 184L252 190V198H224L213 152L200 150L204 186L215 191V198H188L181 147C150 151 120 147 96 139L84 160L92 188L103 192V198H76L61 160L58 141L48 164L52 188L63 192V198H36L25 164C30 140 26 120 24 104C22 94 24 88 30 84Z"/><path d="M270 55C267 36 279 23 297 22" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/><path d="M262 58L246 46L256 64Z"/><path d="M30 87C11 102 9 138 15 166" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><ellipse cx="15" cy="172" rx="7" ry="13"/>'
import math
star = "".join('<path d="M0 0L%.1f %.1fL%.1f %.1fL%.1f %.1fZ"/>' % (26 * math.cos(a - .38), 26 * math.sin(a - .38), 66 * math.cos(a), 66 * math.sin(a), 26 * math.cos(a + .38), 26 * math.sin(a + .38)) for a in [k * math.pi / 4 for k in range(8)]) + '<circle r="22"/>'
rose = "".join('<ellipse cx="0" cy="-27" rx="9" ry="19" transform="rotate(%d)"/>' % (k * 30) for k in range(12)) + '<circle r="11"/>'
body = ('<g transform="translate(34,150) scale(1.06)">%s</g><g transform="translate(462,170)">%s</g><g transform="translate(560,150) scale(1.06)">%s</g><g transform="translate(968,262) scale(1.05)">%s</g>' % (LION, star, BULL, rose)
        + "".join('<circle cx="%d" cy="58" r="9"/><circle cx="%d" cy="410" r="9"/>' % (x, x) for x in range(16, 1024, 32)) + '<rect x="0" y="20" width="1024" height="18"/><rect x="0" y="430" width="1024" height="18"/><rect x="0" y="80" width="1024" height="7"/><rect x="0" y="383" width="1024" height="7"/>')
det = ('<g transform="translate(34,150) scale(1.06)" fill="#fff">' + "".join('<circle cx="%d" cy="%d" r="4.6"/>' % (206 + (k % 7) * 12 + (k // 7 % 2) * 6, 56 + (k // 7) * 12) for k in range(35) if not (k % 7 > 4 and k // 7 < 2)) + '</g>')
cut = ('<g fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"><g transform="translate(34,150) scale(1.06)"><path d="M70 92C86 104 88 126 78 146M206 140C196 124 198 108 210 98M284 76L306 80M120 96C140 92 160 94 172 100"/></g>'
       '<g transform="translate(560,150) scale(1.06)"><path d="M62 88C80 100 84 122 74 142M196 146C184 128 186 104 202 90M226 74C232 92 230 112 222 128M286 82L306 88"/></g></g><g fill="#fff"><circle cx="328" cy="214" r="4"/><circle cx="858" cy="222" r="4"/></g>')
for n, b in (("mask", body), ("det", det), ("cut", cut)):
    open(os.path.join(work, n + ".svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="468" viewBox="0 0 1024 468"><rect width="1024" height="468" fill="#000"/><g fill="#fff">%s</g></svg>' % b)
js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1024,height:468}});for(const n of['mask','det','cut']){await p.goto('file://%s/'+n+'.svg');await p.screenshot({path:'%s/'+n+'.png'});}await b.close();})();" % (work, work)
open(os.path.join(work, "r.js"), "w").write(js); subprocess.check_call(["node", os.path.join(work, "r.js")], cwd=work)
L = lambda n: np.asarray(Image.open(os.path.join(work, n + ".png")).convert("L")).astype(np.float32) / 255


def blur(a, r):
    """a plain Gaussian, round the roller (the picture's ends meet) and held at its edges"""
    n = max(1, int(r * 2.6)); k = np.exp(-np.arange(-n, n + 1) ** 2 / (2 * r * r)).astype(np.float32); k /= k.sum(); o = np.zeros_like(a); p = np.pad(a, ((n, n), (0, 0)), "edge"); q = np.zeros_like(a)
    for i, w in enumerate(k): o += w * np.roll(a, i - n, 1)
    p = np.pad(o, ((n, n), (0, 0)), "edge")
    for i, w in enumerate(k): q += w * p[i:i + a.shape[0]]
    return q


m = L("mask"); dome = np.minimum(1, (blur(m, 3) * .30 + blur(m, 8) * .42 + blur(m, 15) * .40)) * np.clip(blur(m, 1.2) * 1.15, 0, 1)
h = dome + blur(L("det"), 1.6) * .16 - blur(L("cut"), 1.3) * .20 * m
rng = np.random.default_rng(7); n0 = rng.random(h.shape, np.float32); h = np.clip(h + (blur(n0, 1.2) - .5) * .10 + (blur(n0, 7) - .5) * .5, 0, 1.3) / 1.3
gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 9; gy = np.gradient(h, axis=0) * 18; nz = 1 / np.sqrt(gx ** 2 + gy ** 2 + 1); lit = (gx * .55 + gy * .62 + .56) * nz
cav = np.clip(h - blur(h, 9), -.3, .3)
shade = np.clip(.62 + lit * .66 + cav * 1.1, .28, 1.45)


def tile(name, size):
    t = Image.open(os.path.join(out, name)).convert("RGB"); t = t.resize((size, size), Image.LANCZOS); w = np.asarray(t); w = np.concatenate([w, w[:, ::-1]], 1); w = np.concatenate([w, w[::-1]], 0)
    return np.tile(w, (2, 3, 1))[:468, :1024].astype(np.float32)


def save(name, a, q):
    b = io.BytesIO(); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(b, "WEBP", quality=q, method=6); open(os.path.join(out, name), "wb").write(b.getvalue()); print(name, len(b.getvalue()) // 1024, "KB")


lime = tile("t_lime.webp", 300); save("s_tablet.webp", (lime * .55 + np.array([222, 200, 158]) * .45) * shade[..., None] * 1.02, 78)
v = (blur(n0, 2) - .5) * 2.2 + (blur(n0, 22) - .5) * 7
for nm, c0, c1, fl in (("s_lapis.webp", (8, 48, 138), (26, 100, 216), (232, 196, 110)), ("s_garnet.webp", (74, 6, 10), (124, 18, 22), (232, 190, 110))):
    t = np.clip(.42 + v, 0, 1)[..., None]; a = np.array(c0) * (1 - t) + np.array(c1) * t; sp = (rng.random(h.shape) > .9978)[..., None]; a = np.where(sp, np.array(fl), a)
    save(nm, a * (shade[..., None] * .92 + .12) + np.clip(lit - .78, 0, 1)[..., None] * 90, 78)
g = h * 255; save("s_height.webp", np.repeat(g[..., None], 3, 2), 70)
# the gate's glazed brick and its daisies in the dark red palette: the blue turned to a deep garnet, its gold and white kept
for nm in ("t_brick", "t_daisy"):
    a = np.asarray(Image.open(os.path.join(out, nm + ".webp")).convert("RGB")).astype(np.float32); b = np.clip((a[..., 2] - a[..., 0]) / np.maximum(a.max(2), 1) * 1.5, 0, 1)[..., None]; y = a.max(2, keepdims=True)
    r = np.concatenate([y * .62, y * .09, y * .13], 2); save(nm + "_r.webp", a * (1 - b) + r * b, 74)

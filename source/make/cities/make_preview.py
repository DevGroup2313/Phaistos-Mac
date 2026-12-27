"""The preview page for Babylon as Phaistos's Mentes header: the render as the head's picture, the page's plaque on its left, then the
picture alone, larger. One file, light (the pictures as WebP inside it).
    python3 make_preview.py <render.png> <out.html>"""
import sys, io, base64
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")


def webp(img, w, q):
    h = round(img.height * w / img.width)
    buf = io.BytesIO(); img.resize((w, h), Image.LANCZOS).save(buf, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode(), len(buf.getvalue())


head, n1 = webp(im, 1600, 84)
full, n2 = webp(im, 2560, 86)
html = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Babylon preview</title>
<style>
:root{--bg:#f3f7fb;--card:#ffffff;--ink:#1d3350;--ink2:#46607e;--gold:#a8843e;--edge:rgba(40,80,130,.14);--f:28,52,84}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:22px 16px 40px}
h1{font:600 28px/1.2 Georgia,"Cormorant Garamond",serif;margin:4px 0 6px}
.note{color:var(--ink2);margin:0 0 18px;max-width:64ch}
.head{position:relative;border-radius:20px;overflow:hidden;aspect-ratio:2560/692;background:#cfdceb center/cover no-repeat;
  box-shadow:inset 0 -2px 0 rgba(var(--f),.08),0 0 0 1px var(--edge),0 3px 0 rgba(var(--f),.16),0 14px 26px -16px rgba(var(--f),.18)}
.plaque{position:absolute;left:3.2%;top:12%;max-width:30%;padding:14px 18px 16px;border-radius:14px;background:rgba(255,255,255,.78);
  backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);box-shadow:0 0 0 1px var(--edge),0 2px 0 rgba(var(--f),.2),0 10px 20px -12px rgba(var(--f),.3)}
.eyebrow{font:600 11px/1 -apple-system,sans-serif;letter-spacing:.28em;color:var(--gold);margin:0 0 8px}
.title{font:600 clamp(26px,3.4vw,42px)/1.05 Georgia,"Cormorant Garamond",serif;margin:0 0 6px;color:var(--ink)}
.lede{font-size:13.5px;line-height:1.5;color:var(--ink2);margin:0}
h2{font:600 19px/1.3 Georgia,serif;margin:30px 0 8px}
.big{width:100%;border-radius:14px;display:block;box-shadow:0 0 0 1px var(--edge),0 12px 24px -16px rgba(var(--f),.35)}
ul{color:var(--ink2);padding-left:20px;max-width:72ch}
@media (max-width:640px){.plaque{position:static;max-width:none;margin:10px;background:#fff}.head{aspect-ratio:auto;padding-top:27%}}
</style></head><body><div class="wrap">
<h1>Babylon: the Mentes header, rendered in 3D</h1>
<p class="note">A preview for your approval before the other three cities. This is one still picture rendered in Blender with Cycles, a
renderer that traces light physically, from a 3D model of the city built to the reconstructions' measurements. In Phaistos it would be drawn
once, so it costs your devices nothing to show.</p>
<div class="head" style="background-image:url('HEAD')">
  <div class="plaque"><p class="eyebrow">II · DECEMBRIS · MMXXVI</p><p class="title">Mentes</p>
  <p class="lede">Babylon, the city of the first astronomers: the Ishtar Gate in its blue glaze, the Processional Way, the terraced
  gardens and Etemenanki.</p></div>
</div>
<h2>The picture alone, larger</h2>
<img class="big" src="FULL" alt="Babylon rendered in 3D: the Ishtar Gate over its moat, the Processional Way into the city, the terraced gardens on the left and the ziggurat Etemenanki on the right, under a sky of cumulus clouds">
<h2>What is in it</h2>
<ul>
<li>The Ishtar Gate: its outer and inner gates in blue glazed brick, rows of bulls and dragons, bands of rosettes, stepped crenels.</li>
<li>The double city wall with its towers and buttresses, the moat before it and the causeway to the gate.</li>
<li>The Processional Way, paved, between its blue-banded walls, running into the city.</li>
<li>Courtyard houses by the thousand in blocks and lanes, temple compounds with blue trim, date palms everywhere.</li>
<li>The terraced gardens on the left (the Hanging Gardens of the stories) and Etemenanki, the ziggurat, on the right.</li>
<li>Materials from real photographs (Poly Haven, public domain) and a photographed sky; the glazed brick and its beasts drawn for this.</li>
</ul>
<p class="note">These are reconstructions: where no source records a detail, it follows common reconstructions. The night version comes
once you approve the look.</p>
</div></body></html>
""".replace("HEAD", head).replace("FULL", full)
open(out, "w", encoding="utf-8").write(html)
print("preview", out, "bytes", len(html.encode()), "head", n1, "full", n2)

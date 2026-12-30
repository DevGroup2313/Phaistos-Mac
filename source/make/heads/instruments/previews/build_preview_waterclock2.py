"""The preview of Mentes's water clock made anew (30 December 2026): one page under 1 MB that opens by Day, with its own Day and Night
look; the clock on the Mentes head in Sky, Blush and Peach, the clock seen close, and the live drawing it would replace.
    python3 build_preview_waterclock2.py <final dir> <bg dir> <out.html>"""
import base64, io, os, sys
from PIL import Image

FINAL, BGD, OUT = sys.argv[1:4]
BX, BY, BW, BH = 1358, 20, 864, 864


def webp(im, width, q=74):
    im = im.convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()


def card(look):
    return Image.open(os.path.join(FINAL, "card_%s.png" % look))


def close(look):
    im = card(look)
    return im.crop((BX + 150, BY, BX + BW - 120, BY + BH))


PAL = [("sky", "Sky"), ("blush", "Blush"), ("peach", "Peach")]
parts = []
for key, name in PAL:
    parts.append('<figure class="d"><img alt="The new water clock on the Mentes head, %s, by Day" src="%s"><figcaption>%s, by Day</figcaption></figure>'
                 % (name, webp(card(key + "_day"), 1100), name))
    parts.append('<figure class="n"><img alt="The new water clock on the Mentes head, %s, by Night" src="%s"><figcaption>%s, by Night</figcaption></figure>'
                 % (name, webp(card(key + "_night"), 1100), name))
cl_d, cl_n = webp(close("sky_day"), 560, 80), webp(close("sky_night"), 560, 80)
cb_d, cb_n = webp(close("blush_day"), 560, 80), webp(close("blush_night"), 560, 80)
old_d = webp(Image.open(os.path.join(BGD, "with_sky_day.png")).crop((BX - 60, 0, BX + BW, 888)), 520, 72)
old_n = webp(Image.open(os.path.join(BGD, "with_sky_night.png")).crop((BX - 60, 0, BX + BW, 888)), 520, 72)
new_d = webp(card("sky_day").crop((BX - 60, 0, BX + BW, 888)), 520, 72)
new_n = webp(card("sky_night").crop((BX - 60, 0, BX + BW, 888)), 520, 72)

page = """<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mentes's water clock, made anew (preview)</title>
<style>
:root{--bg:#eef4fb;--ink:#14233a;--soft:#43546e;--card:#ffffff;--line:#cfdbea;--key:#1d4f91;--keyink:#fff}
body.night{--bg:#0b1322;--ink:#e8eef8;--soft:#a9b8cf;--card:#131e33;--line:#2a3a57;--key:#c9a75a;--keyink:#0b1322}
html,body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
main{max-width:1180px;margin:0 auto;padding:28px max(4vw,16px) 48px}
h1{font:600 30px/1.15 Georgia,"Times New Roman",serif;margin:0 0 6px}
h2{font:600 20px/1.3 Georgia,serif;margin:30px 0 10px}
p{max-width:76ch}
p.lead{margin:0 0 18px;color:var(--soft)}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.bar button{font:600 15px/1 inherit;font-family:inherit;padding:10px 18px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.bar button[aria-pressed="true"]{background:var(--key);color:var(--keyink);border-color:var(--key)}
.bar button:focus-visible{outline:3px solid var(--key);outline-offset:2px}
figure{margin:0 0 18px}
img{display:block;width:100%;height:auto;border-radius:16px;border:1px solid var(--line)}
figcaption{font-size:14px;color:var(--soft);margin-top:6px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.two>*{min-width:0}
ul{color:var(--soft);max-width:80ch;padding-left:20px}
li{margin:4px 0}
.n{display:none}body.night .n{display:block}body.night .d{display:none}
@media (max-width:640px){.two{grid-template-columns:1fr}}
</style></head>
<body>
<main>
<h1>Mentes's water clock, made anew</h1>
<p class="lead">A preview only: nothing here is in Phaistos yet. The clock is now drawn the way real glass and water behave. Light is carried through the glass and through the water, so Babylon behind it is seen bent and turned over in the water, as it would be in a real glass. The plinth keeps one stone by Day and by Night: lapis in Sky and Peach, a deep garnet in Blush.</p>
<div class="bar" role="group" aria-label="Look">
<button id="bDay" aria-pressed="true">By Day</button><button id="bNight" aria-pressed="false">By Night</button>
</div>
<h2>Before and after</h2>
<div class="two">
<figure class="d"><img alt="The water clock as it is drawn now, by Day" src=\"""" + old_d + """\"><figcaption>Now: drawn live, with a tinted, flat water</figcaption></figure>
<figure class="d"><img alt="The new water clock, by Day" src=\"""" + new_d + """\"><figcaption>New: real glass and water</figcaption></figure>
<figure class="n"><img alt="The water clock as it is drawn now, by Night" src=\"""" + old_n + """\"><figcaption>Now: drawn live, with a tinted, flat water</figcaption></figure>
<figure class="n"><img alt="The new water clock, by Night" src=\"""" + new_n + """\"><figcaption>New: real glass and water</figcaption></figure>
</div>
<h2>On the Mentes head, in each palette</h2>
""" + "\n".join(parts) + """
<h2>Seen close</h2>
<div class="two">
<figure class="d"><img alt="The new water clock close, Sky by Day" src=\"""" + cl_d + """\"><figcaption>Sky: the lapis plinth</figcaption></figure>
<figure class="d"><img alt="The new water clock close, Blush by Day" src=\"""" + cb_d + """\"><figcaption>Blush: the garnet plinth</figcaption></figure>
<figure class="n"><img alt="The new water clock close, Sky by Night" src=\"""" + cl_n + """\"><figcaption>Sky: the lapis plinth</figcaption></figure>
<figure class="n"><img alt="The new water clock close, Blush by Night" src=\"""" + cb_n + """\"><figcaption>Blush: the garnet plinth</figcaption></figure>
</div>
<h2>What it shows</h2>
<ul>
<li>An inflow clock, as Ctesibius made them: water falls in a thin stream from a glass bowl above, through a gilt tap, and rises in the tall glass below.</li>
<li>The hours are gilt lines and numerals laid on the glass. The water's own level is the reading.</li>
<li>A gilt frame of three fluted columns. Its ring and the plinth carry a band of Minoan running spirals in enamel, Phaistos's own mark. Nothing in it is taken from Ingenium.</li>
<li>A twisted gilt rope round the plinth's shoulder, and a row of beads at its foot.</li>
</ul>
<h2>How it would live in the app</h2>
<ul>
<li>The water's height would follow the model you choose, as it does now: the clock is drawn at several heights, and the nearest is shown.</li>
<li>Pressing the clock would open the tap and let the stream run.</li>
<li>It would no longer turn when dragged, since it is drawn ahead in Blender rather than live. Babylon behind it would still turn as it does now.</li>
</ul>
</main>
<script>
(function(){var d=document.getElementById("bDay"),n=document.getElementById("bNight");
function set(night){document.body.classList.toggle("night",night);d.setAttribute("aria-pressed",String(!night));n.setAttribute("aria-pressed",String(night));}
d.addEventListener("click",function(){set(false)});n.addEventListener("click",function(){set(true)});})();
</script>
</body></html>
"""
open(OUT, "w", encoding="utf-8").write(page)
print("preview", OUT, "%.0f KB" % (len(page.encode()) / 1024))

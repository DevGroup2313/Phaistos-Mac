"""Phaistos 4.11: the water clock's pictures, from its Blender renders (make/heads/instruments/previews/ipv_waterclock2.py, each rendered
against the Mentes head's own picture of its look, so the city is seen through its glass and water), into one list for the page.
    python3 pics411.py <renders dir> <out.json>
Renders are named wc_<sky|blush>_<day|night>_<0..5>.png (the level for none, one, two, three, four, five or more models)."""
import base64, io, json, os, sys
from PIL import Image

src, out = sys.argv[1:3]
P = {}; total = 0
for pal in ("sky", "blush"):
    for lk in ("day", "night"):
        for n in range(6):
            im = Image.open(os.path.join(src, "wc_%s_%s_%d.png" % (pal, lk, n))).convert("RGBA")
            b = io.BytesIO(); im.save(b, "WEBP", quality=84, alpha_quality=90, method=6)
            P["%s_%s_%d" % (pal, lk, n)] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode(); total += b.tell()
json.dump(P, open(out, "w", encoding="utf-8"), separators=(",", ":"))
print("water clock pictures: %d, %.0f KB" % (len(P), total / 1024))

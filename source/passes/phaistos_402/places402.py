"""Phaistos 4.02: the Quiet Screen's ancient cities by Day, in Phaistos's page. Each city's block (in the page) gains its Day picture
(day, as WebP at quality 90, and dayMeta, where the sun stood), rendered again in Blender by daylight on the very rows of its Night
picture; a city whose Day picture is not the size or place of its Night one stops everything.
usage: python3 places402.py PAGE DAYS     (DAYS: quiet-day-<city>/<city>_day_land.jpg and <city>_day.json; PAGE is changed in place)"""
import base64, io, json, os, sys
from PIL import Image

page, art = sys.argv[1], sys.argv[2]
s = open(page, encoding="utf-8").read()


def webp(path):
    b = io.BytesIO()
    Image.open(path).convert("RGB").save(b, "WEBP", quality=90, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode("ascii")


done = []
for city in ("alexandria", "thebes", "babylon", "tenochtitlan", "angkor", "minoan", "isle"):
    d = os.path.join(art, "quiet-day-" + city)
    if not os.path.exists(os.path.join(d, city + "_day_land.jpg")):
        sys.exit("%s has no Day picture in %s" % (city, art))
    tag = '<script type="application/json" id="ing-quiet-place-%s">' % city
    if s.count(tag) != 1:
        sys.exit("the block of %s stands %d times" % (city, s.count(tag)))
    a = s.index(tag) + len(tag)
    b = s.index("</script>", a)
    o = json.loads(s[a:b])
    if o.get("day"):
        sys.exit("%s has its Day picture already" % city)
    dm = json.load(open(os.path.join(d, city + "_day.json")))
    if dm.get("size") != o["meta"]["size"] or dm.get("el") != o["meta"]["el"]:
        sys.exit("%s by Day is not the size or place of its Night picture" % city)
    o["day"] = webp(os.path.join(d, city + "_day_land.jpg"))
    o["dayMeta"] = dict(sun=dm.get("sun"))
    body = json.dumps(o, separators=(",", ":"))
    if "</" in body:
        sys.exit("the block of %s would close itself" % city)
    s = s[:a] + body + s[b:]
    done.append(city)
open(page, "w", encoding="utf-8").write(s)
print("by Day:", ", ".join(done))

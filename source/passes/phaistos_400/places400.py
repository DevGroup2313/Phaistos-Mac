"""Phaistos 4.00: the Quiet Screen's places, all round and by Day, in Phaistos's page (its own copy of the places' wiring and pictures).

  1. The places' wiring (var PLACES ... function places()): the lake's three spots (SPOTS), each place standing on the lake given
     them, named in the language chosen, each spot's land read from its own block.
  2. The lake all round: its block, carried beside the page (carried-ing-quiet-place-lake.txt), becomes the ring seen from the middle
     of the lake (by Night and by Day); two blocks of its own for the other spots (carried-ing-quiet-place-lake_b.txt, _lake_c.txt),
     each named in the page with its size and fingerprint, as the carried files are.
  3. The ancient cities by Day: each city's block (in the page) gains its Day picture (day, dayMeta), where it was rendered.
Pictures go in as WebP (lossy, quality 90; the masks lossless), as Phaistos's other places do.

usage: python3 places400.py PAGE RINGS DAYS OUT_DIR
  RINGS: the lake's three spots scaled to 12288 wide (lake_{a,b,c}_*, as scale_ring.py writes them; WebP holds 16383 at most);
  DAYS: the cities' Day renders (quiet-day-<city>/); OUT_DIR receives the three carried files; PAGE is changed in place."""
import base64, hashlib, io, json, os, re, sys
from PIL import Image

page, rings, art, out_dir = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
s = open(page, encoding="utf-8").read()
if "var SPOTS = " in s:
    sys.exit("%s: the spots are in it already" % page)


def rep(old, new):
    global s
    if s.count(old) != 1:
        sys.exit("%s: expected once, found %d: %r" % (page, s.count(old), old[:80]))
    s = s.replace(old, new)


def webp(path, lossless=False):
    im = Image.open(path)
    im = im.convert("RGB")
    b = io.BytesIO()
    if lossless:
        im.save(b, "WEBP", lossless=True, method=6)
    else:
        im.save(b, "WEBP", quality=90, method=6)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode("ascii")


def land(pre_n, pre_d):
    meta = json.load(open(pre_n + ".json"))
    o = dict(land=webp(pre_n + "_land.jpg"), lights=webp(pre_n + "_lights.jpg"), mask=webp(pre_n + "_mask.png", True),
             glow=webp(pre_n + "_glow.jpg"), meta=meta)
    if pre_d:
        dm = json.load(open(pre_d + "_day.json"))
        if dm.get("size") != meta["size"] or dm.get("el") != meta["el"]:
            sys.exit("%s by Day is not the size or place of its Night" % pre_d)
        o.update(day=webp(pre_d + "_day_land.jpg"), dayMeta=dict(sun=dm.get("sun")))
    return o


# 1. the wiring
SPOTS = {"lake": [
    dict(id="a", land="lake", eye=[0, 0], en="The middle of the lake", fr="Le milieu du lac", ht="Mitan lak la", es="El centro del lago",
         pt="O meio do lago", it="Il centro del lago", nl="Het midden van het meer", de="Die Mitte des Sees"),
    dict(id="b", land="lake_b", eye=[20, 170], en="By the island", fr="Près de l’île", ht="Bò zile a", es="Junto a la isla",
         pt="Junto à ilha", it="Vicino all’isola", nl="Bij het eiland", de="Bei der Insel"),
    dict(id="c", land="lake_c", eye=[-69, 98], en="By the wooded point", fr="Près de la pointe boisée", ht="Bò pwent ki gen bwa a",
         es="Junto a la punta boscosa", pt="Junto à ponta arborizada", it="Vicino alla punta boscosa", nl="Bij de beboste landtong",
         de="Bei der bewaldeten Landzunge")]}
js = "{" + ",".join("%s:[%s]" % (json.dumps(k), ",".join("{" + ",".join("%s:%s" % (f, json.dumps(x[f], ensure_ascii=False))
                                                                             for f in ("id", "land", "eye", "en", "fr", "ht", "es", "pt", "it", "nl", "de")) + "}"
                                                                for x in L)) for k, L in SPOTS.items()) + "}"
rep("var PLACE_LANDS = {}, PLACE_WAIT = {};", "var PLACE_LANDS = {}, PLACE_WAIT = {};\n  /* 3.98: the spots of a land all round (the boat goes from one to another) */\n  var SPOTS = " + js + ";")
rep("line: p['l' + c] || p.len, dayLine: p['dl' + c] || p.dlen, land: function () { return placeLand(p.of || p.id); }, ",
    "line: p['l' + c] || p.len, dayLine: p['dl' + c] || p.dlen, land: function () { return placeLand(p.of || p.id); }, "
    "spots: (SPOTS[p.of || p.id] || null) && SPOTS[p.of || p.id].map(function (x) { return { id: x.id, eye: x.eye, name: x[c] || x.en, "
    "land: function () { return placeLand(x.land); } }; }), ")

# 2. the lake all round, carried beside the page
os.makedirs(out_dir, exist_ok=True)
for spot, lid in (("a", "lake"), ("b", "lake_b"), ("c", "lake_c")):
    pre_n = os.path.join(rings, "lake_%s" % spot)
    pre_d = os.path.join(rings, "lake_%s" % spot)
    o = land(pre_n, pre_d if os.path.exists(pre_d + "_day_land.jpg") else None)
    if o["meta"].get("ring") != 1 or max(o["meta"]["size"]) > 16383:
        sys.exit("the lake's spot %s is not all round, or too large for WebP" % spot)
    body = json.dumps(o, separators=(",", ":"))
    if "</" in body:
        sys.exit("the block of %s would close itself" % lid)
    name = "carried-ing-quiet-place-%s.txt" % lid
    data = body.encode("utf-8")
    open(os.path.join(out_dir, name), "wb").write(data)
    sha, n = hashlib.sha256(data).hexdigest(), len(data)
    place = ('<script type="application/json" id="ing-quiet-place-%s" data-defer="%s" data-side="%s" data-side-sha256="%s" '
             'data-defer-bytes="%d" data-side-tail="inline"></script>' % (lid, name, name, sha, n))
    m = re.search(r'<script type="application/json" id="ing-quiet-place-%s"[^>]*></script>' % re.escape(lid), s)
    if m:
        s = s[:m.start()] + place + s[m.end():]
    else:
        m = re.search(r'<script type="application/json" id="ing-quiet-place-lake"[^>]*></script>', s)
        s = s[:m.end()] + "\n" + place + s[m.end():]
    print("  %s: %d bytes beside the page" % (name, n))

# 3. the ancient cities by Day
done = []
for city in ("alexandria", "thebes", "babylon", "tenochtitlan", "angkor", "minoan", "isle"):
    d = os.path.join(art, "quiet-day-" + city)
    if not os.path.exists(os.path.join(d, city + "_day_land.jpg")):
        continue
    tag = '<script type="application/json" id="ing-quiet-place-%s">' % city
    if s.count(tag) != 1:
        sys.exit("the block of %s stands %d times" % (city, s.count(tag)))
    a = s.index(tag) + len(tag)
    b = s.index("</script>", a)
    o = json.loads(s[a:b])
    dm = json.load(open(os.path.join(d, city + "_day.json")))
    if dm.get("size") != o["meta"]["size"] or dm.get("el") != o["meta"]["el"]:
        sys.exit("%s by Day is not the size or place of its Night picture" % city)
    o["day"] = webp(os.path.join(d, city + "_day_land.jpg"))
    o["dayMeta"] = dict(sun=dm.get("sun"))
    body = json.dumps(o, separators=(",", ":"))
    s = s[:a] + body + s[b:]
    done.append(city)
print("  by Day:", ", ".join(done) or "none")
open(page, "w", encoding="utf-8").write(s)
print("the places all round and by Day are in", page)

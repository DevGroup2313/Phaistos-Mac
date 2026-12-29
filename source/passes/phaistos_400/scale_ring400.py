"""The lake all round, scaled for an app: each spot's pictures (by Night: land, lights, mask; its glow as it is; by Day: land) made
WIDTH wide, their heights in proportion, their notes saying the new size (the elevations they span do not change), Day and Night still on
the very same rows. The renders are 16384 wide; WebP holds no picture over 16383, and a page has its room.
    python3 -I scale_ring.py <artifacts: quiet-ring-lake-{a,b,c}-{night,day}/> <out folder> <width>
Writes lake_{a,b,c}{_land.jpg,_lights.jpg,_mask.png,_glow.jpg,.json,_day_land.jpg,_day.json} into the out folder."""
import json, os, shutil, sys
from PIL import Image

art, out, W = sys.argv[1], sys.argv[2], int(sys.argv[3])
os.makedirs(out, exist_ok=True)
for s in "abc":
    n = os.path.join(art, "quiet-ring-lake-%s-night" % s, "lake_%s" % s)
    d = os.path.join(art, "quiet-ring-lake-%s-day" % s, "lake_%s" % s)
    o = os.path.join(out, "lake_%s" % s)
    meta = json.load(open(n + ".json"))
    dm = json.load(open(d + "_day.json"))
    if meta.get("ring") != 1 or dm.get("size") != meta.get("size") or dm.get("el") != meta.get("el"):
        sys.exit("spot %s: not all round, or its Day is not on its Night's rows" % s)
    w0, h0 = meta["size"]
    H = max(1, round(h0 * W / w0))
    for src, dst, kind in ((n + "_land.jpg", o + "_land.jpg", "jpg"), (n + "_lights.jpg", o + "_lights.jpg", "jpg"),
                           (n + "_mask.png", o + "_mask.png", "png"), (d + "_day_land.jpg", o + "_day_land.jpg", "jpg")):
        im = Image.open(src)
        if im.size != (w0, h0):
            sys.exit("%s is %s, its note says %s" % (src, im.size, (w0, h0)))
        im = im.resize((W, H), Image.LANCZOS)
        if kind == "jpg":
            im.convert("RGB").save(dst, quality=93, optimize=True, subsampling=0)
        else:
            im.save(dst, optimize=True)
    shutil.copyfile(n + "_glow.jpg", o + "_glow.jpg")
    meta["size"] = [W, H]
    meta.setdefault("made", {})["scaled_from"] = "%dx%d" % (w0, h0)
    dm["size"] = [W, H]
    json.dump(meta, open(o + ".json", "w"), separators=(",", ":"))
    json.dump(dm, open(o + "_day.json", "w"), separators=(",", ":"))
    print("spot %s: %dx%d -> %dx%d" % (s, w0, h0, W, H))

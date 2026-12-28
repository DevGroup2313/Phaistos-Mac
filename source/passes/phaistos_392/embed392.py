"""Phaistos 3.92: lays the heads' new still pictures, and the instruments', into the page (28 December 2026).

usage: python3 embed392.py <phaistos.html from phaistos392.py> <STILLS_DIR> <phaistos.html, 3.92>
STILLS_DIR is what stills392.js wrote (kept in source/make/renders/pool392): pool_<kind>_<sky|blush>_<day|night>.webp for the four heads
with a city looked at freely (summit, ridge2, sea, ridge), inst_<id>_<day|night>.webp for the twelve instruments, and at.json. Home's own
stills (hearth_*, which have shown Babylon since 3.35) are kept as they are. Each still replaces the one of 3.16 under the same name in
window.PHX_POOL_STILLS; window.PHX_POOL_STILLS_AT (where each still's city stands) and window.PHX_INST_STILLS follow it. Every picture
is checked to be a WebP of the size expected, and the page to be Phaistos 3.92, whole, before anything is written."""
import base64, json, os, re, struct, sys

KINDS = ["summit", "ridge2", "sea", "ridge"]
INST = ["seal", "waterclock", "armillary", "libra", "lyre", "bells", "pharos", "scroll", "disc", "winds", "sundial", "balance"]


def webp_size(b):
    if b[:4] != b"RIFF" or b[8:12] != b"WEBP":
        raise SystemExit("not a WebP")
    k = b[12:16]
    if k == b"VP8X":
        return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
    if k == b"VP8L":
        v = struct.unpack("<I", b[21:25])[0]
        return (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
    if k == b"VP8 ":
        return struct.unpack("<H", b[26:28])[0] & 0x3FFF, struct.unpack("<H", b[28:30])[0] & 0x3FFF
    raise SystemExit("an unknown WebP")


def url(path, want=None):
    b = open(path, "rb").read()
    w, h = webp_size(b)
    if want and (w, h) != want:
        raise SystemExit("%s is %dx%d, not %dx%d" % (path, w, h, want[0], want[1]))
    if len(b) > 600 * 1024:
        raise SystemExit("%s is larger than 600 KB" % path)
    return "data:image/webp;base64," + base64.b64encode(b).decode("ascii"), (w, h)


def main(src, d, dst):
    s = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="3.92">' not in s[:2000000] or "PHX_POOL_STILLS_AT" not in s or "PHX_INST_STILLS" not in s:
        raise SystemExit("this is not the page phaistos392.py writes")
    at = json.load(open(os.path.join(d, "at.json"), encoding="utf-8"))
    m = re.search(r"window\.PHX_POOL_STILLS=(\{.*?\});", s, re.S)
    if not m or s.count("window.PHX_POOL_STILLS=") != 1:
        raise SystemExit("the page's stills are not where they were")
    stills = json.loads(m.group(1))
    for k in KINDS:
        a = at.get(k)
        if not a or not (0 < a["x"] < a["w"]) or a["w"] != 2400:
            raise SystemExit("at.json is not as expected for " + k)
        for pal in ("sky", "blush"):
            for lk in ("day", "night"):
                name = "%s_%s_%s" % (k, pal, lk)
                if name not in stills:
                    raise SystemExit("the page has no still " + name)
                stills[name] = url(os.path.join(d, "pool_%s.webp" % name), (a["w"], a["h"]))[0]
    inst = {}
    for i in INST:
        for lk in ("day", "night"):
            inst["%s_%s" % (i, lk)] = url(os.path.join(d, "inst_%s_%s.webp" % (i, lk)))[0]
    new = ("window.PHX_POOL_STILLS=" + json.dumps(stills, separators=(",", ":")) + ";"
           " window.PHX_POOL_STILLS_AT=" + json.dumps({k: at[k] for k in KINDS}, separators=(",", ":")) + ";"
           " window.PHX_INST_STILLS=" + json.dumps(inst, separators=(",", ":")) + ";")
    s = s[:m.start()] + new + s[m.end():]
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole")
    if len(s.encode("utf-8")) > 95 * 1024 * 1024:
        raise SystemExit("the page would pass 95 MB")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos 3.92: %d bytes, with %d head stills and %d instrument stills" % (len(s.encode("utf-8")), 4 * len(KINDS), len(inst)))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])

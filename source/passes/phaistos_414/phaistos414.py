"""Phaistos 4.14 (1 January 2027): the elven valley's waterfalls as the owner approved them, and its houses old and quiet.

The owner's words (1 January 2027): "Approve the valley" (the live preview of the valley); then "The houses and their lights are way too
bright on the elven valley, please fix it, it looks really modern and fake"; and, of carrying it into each of her apps: "Yes, all four".
Earlier (31 December 2026): "I want the curved or sideway waterfalls from the original design, they never needed to be removed, just
refined and improved." This pass is Phaistos's own work (each file beside it is Phaistos's own, with its own copy of the two tools it
needs; nothing of another app is read):
  1. The version 4.14 (the Master edition, as 4.13).
  2. The Quiet Screen draws up to six falls (screen_six.py beside this file): a fall's film can be turned round, its foot can fade into
     the air, and the mask's blue hides a fall where something stands in front of it (the bridge, its railing, the rocks). Each change
     is found once, or the pass stops.
  3. The elven valley's land, carried beside the page (carried-ing-quiet-place-vale.txt, as since 3.86), made again from vale/ beside
     this file: the middle fall slanted as first made, in its own place, with its pair beside it, slanting the same way, behind the
     bridge; two more falls along the cliffs; by Night the houses moonlit stone, their windows lit low and amber; by Day old ivory stone.
     Every picture in it goes through Phaistos's own no_purple.py (../../make/no_purple.py), as make_phaistos.py has always treated
     the pictures the page carries, and the pass stops if any purple is left. The page's empty block names the new file's length and
     fingerprint, so the page uses it only when it is exactly this one.
  4. What is new in the eight languages (lines414.py).
Phaistos Full is made from this page by tools/make_full.py in each build, as from 4.13.

usage: python3 phaistos414.py <phaistos.html as released, 4.13> <OUT_DIR>
writes OUT_DIR/phaistos.html and OUT_DIR/carried-ing-quiet-place-vale.txt."""
import base64, hashlib, json, os, re, runpy, sys

PREV, VER = "4.13", "4.14"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"
SIDE = "carried-ing-quiet-place-vale.txt"
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "make"))
import screen_six as SS   # noqa: E402
import no_purple as NP    # noqa: E402


def land(pre):
    """the valley's land for the screen, as the Quiet Screen's places.py writes a place: its pictures as data: addresses, and its
    measures (Phaistos's own copy of that function)"""
    def data(suffix, kind):
        return "data:%s;base64,%s" % (kind, base64.b64encode(open(pre + suffix, "rb").read()).decode("ascii"))
    meta = json.load(open(pre + ".json", encoding="utf-8"))
    for k in ("az", "el", "glow", "skyline", "size"):
        if k not in meta:
            raise SystemExit("vale.json has no " + k)
    out = dict(land=data("_land.jpg", "image/jpeg"), lights=data("_lights.jpg", "image/jpeg"), mask=data("_mask.png", "image/png"),
               glow=data("_glow.jpg", "image/jpeg"), meta=meta)
    dm = json.load(open(pre + "_day.json", encoding="utf-8"))
    if dm.get("size") != meta["size"] or dm.get("el") != meta["el"]:
        raise SystemExit("the valley by Day is not the size or place of its Night")
    out.update(day=data("_day_land.jpg", "image/jpeg"), dayMeta=dict(sun=dm.get("sun")))
    for (k, f, kind) in (("cut", "_falls.webp", "image/webp"), ("still", "_still.jpg", "image/jpeg"), ("dstill", "_day_still.jpg", "image/jpeg")):
        out[k] = data(f, kind)
    return out


def lists(s):
    out = {}
    for lang in ORDER:
        tag = '<script type="application/json" id="ing-lang-%s">' % lang
        if s.count(tag) != 1:
            raise SystemExit("the %s word list stands %d times, not once" % (lang, s.count(tag)))
        a = s.index(tag) + len(tag)
        b = s.index("</script>", a)
        out[lang] = (a, b, json.loads(s[a:b]))
    return out


def dump(d):
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\u0021--")


def main(src, out_dir):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0 or 'window.PHX_EDITION="master";' not in s0:
        raise SystemExit("the page given is not Phaistos %s, the Master edition" % PREV)
    s = s0

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    news = runpy.run_path(os.path.join(HERE, "lines414.py"))["NEWS"]
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    sp = re.search(r"mégaoctets(\s):", s).group(1)
    # 1. the version
    rep('window.PHX_VERSION="%s";window.PHX_EDITION="master";' % PREV, 'window.PHX_VERSION="%s";window.PHX_EDITION="master";' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    # 2. six falls
    if SS.MARK in s:
        raise SystemExit("the page already draws six falls")
    for a, b in SS.EDITS:
        rep(a, b)
    # 3. the valley, beside the page
    meta = json.load(open(os.path.join(HERE, "vale", "vale.json"), encoding="utf-8"))
    if len(meta.get("cuts", [])) != 6 or not meta.get("dimmed"):
        raise SystemExit("vale/ is not the approved valley (six falls, the quiet houses)")
    text = json.dumps(land(os.path.join(HERE, "vale", "vale")), separators=(",", ":"))
    text, changed = NP.pictures(text, None)
    left = NP.check(text)
    if left:
        raise SystemExit("purple is left in the valley: %s" % left[:3])
    if "</" in text:
        raise SystemExit("the valley's text would close its block")
    raw = text.encode("utf-8")
    m = re.search(r'<script type="application/json" id="ing-quiet-place-vale" data-defer="%s" data-side="%s" data-side-sha256="([0-9a-f]{64})" '
                  r'data-defer-bytes="(\d+)" data-side-tail="inline"></script>' % (re.escape(SIDE), re.escape(SIDE)), s)
    if not m or s.count('id="ing-quiet-place-vale"') != 1:
        raise SystemExit("the valley's empty block, naming its file beside the page, was not found once")
    new_block = m.group(0).replace(m.group(1), hashlib.sha256(raw).hexdigest()).replace('data-defer-bytes="%s"' % m.group(2), 'data-defer-bytes="%d"' % len(raw))
    s = s[:m.start()] + new_block + s[m.end():]
    # 4. What is new: the lines in every list, then first in the page's list
    L = lists(s)
    for idx, lang in reversed(list(enumerate(ORDER))):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        for line in news:
            if line["en"] in d["x"]:
                raise SystemExit("a %s line is already in the %s list" % (VER, lang))
            v = line[lang]
            d["x"][line["en"]] = re.sub(r" ([:;?!])", sp + r"\1", v) if lang == "fr" else v
        s = s[:a] + dump(d) + s[b:]
    i = s.index("var NEW=[") + len("var NEW=")
    k = s.index("]];", i) + 2
    old = json.loads(s[i:k])
    if old[0][0] != PREV:
        raise SystemExit("What is new does not open with a line of " + PREV)
    allnew = [[VER, n["en"]] for n in news] + old
    s = s[:i] + "[" + ", ".join("[" + ", ".join(json.dumps(x, ensure_ascii=False) for x in n) + "]" for n in allnew) + "]" + s[k:]
    for line in news:
        if s.count(line["en"]) != 1 + len(ORDER):
            raise SystemExit("a %s line of What is new stands %d times" % (VER, s.count(line["en"])))
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    if len(s.encode("utf-8")) > 100 * 1000 * 1000:
        raise SystemExit("the page alone would be too near GitHub's limit for one file")
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, "phaistos.html"), "w", encoding="utf-8").write(s)
    open(os.path.join(out_dir, SIDE), "wb").write(raw)
    print("Phaistos %s: %d bytes (was %d): six falls; the valley beside the page, %d bytes, %d of its pictures moved off purple, none left; "
          "%d line of What is new in eight languages" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8")), len(raw), changed[1], len(news)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

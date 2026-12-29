"""Phaistos 4.00 (29 December 2026): the Quiet Screen all round.

Her answer (29 December 2026), of how the Quiet Screen's places become navigable: "Views first, then 3D". This pass is Phaistos's own
copy of that work (each file beside it is Phaistos's own; nothing of another app is read):
  1. qs_ring400.py: the screen turns all the way round where its land is all round (the shaders, the turning, the mirrored picture).
  2. qs_spots400.py: the spots of a place all round: a small light on the water toward each, warm by Night and pale by Day, its name
     under the pointer; pressed, the view turns to it, comes closer, dips, and the boat is there; the spot kept for the place.
  3. places400.py: the lake's three spots in the places' wiring; the lake all round from each spot (by Night and by Day, 12288 wide,
     as WebP), carried beside the page (carried-ing-quiet-place-lake.txt, _lake_b.txt, _lake_c.txt); and the ancient cities by Day,
     in their blocks, where they have been rendered (none yet in 4.00: they come in the next build).
  4. The version 4.00, and What is new: one line, in each of Phaistos's eight languages (lines400.py).
The pictures come from Blender (the lake rendered all round from three spots; the cities rendered again by daylight).

usage: python3 phaistos400.py <phaistos.html as released, 3.99> <phaistos.html, 4.00> RINGS DAYS CARRIED_OUT
It reads nothing but the page it is given, the pictures named, and the files beside it."""
import json, os, re, runpy, subprocess, sys, tempfile, shutil

PREV, VER = "3.99", "4.00"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters a list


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


def main(src, dst, rings, art, carried):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0:
        raise SystemExit("the page given is not Phaistos " + PREV)
    tmp = tempfile.mkdtemp(prefix="phx400-")
    try:
        p = os.path.join(tmp, "page.html")
        shutil.copyfile(src, p)
        for part, extra in (("qs_ring400.py", []), ("qs_spots400.py", []), ("places400.py", [rings, art, carried])):
            r = subprocess.run([sys.executable, "-I", os.path.join(HERE, part), p] + extra, capture_output=True, text=True)
            if r.returncode != 0:
                raise SystemExit("%s stopped: %s" % (part, (r.stderr or r.stdout).strip()[-300:]))
            print("  " + r.stdout.strip().replace("\n", "\n  "))
        s = open(p, encoding="utf-8").read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    news = runpy.run_path(os.path.join(HERE, "lines400.py"))["NEWS"]
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    W = {"X": {}, "P": []}

    def mine(en):
        return True
    L = lists(s)
    added = 0
    for lang in reversed(ORDER):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        fx = (lambda v: re.sub(r" ([:;?!])", sp + r"\1", v)) if lang == "fr" else (lambda v: v)
        for line in news:
            if line["en"] in d["x"]:
                raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
            d["x"][line["en"]] = fx(line[lang])
        for en, tr in W["X"].items():
            if mine(en) and en not in d["x"]:
                d["x"][en] = fx(tr[lang]); added += 1
        have = {pr[0] for pr in d.setdefault("p", [])}
        for en, tr in W["P"]:
            if mine(en) and en not in have:
                d["p"].append([en, fx(tr[lang])]); added += 1
        s = s[:a] + dump(d) + s[b:]
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % re.escape(PREV), s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en),
        'var NEW=[' + ", ".join('["%s", "%s"]' % (VER, n["en"]) for n in news) + ', ["%s", "%s"' % (PREV, prev_en))
    for line in news:
        if s.count(line["en"]) != 1 + len(ORDER):
            raise SystemExit("a %s line of What is new stands %d times" % (VER, s.count(line["en"])))
    for need in ("function landRing()", "function spotsBuild()", "var SPOTS = ", 'id="ing-quiet-place-lake_b"', 'id="ing-quiet-place-lake_c"'):
        if need not in s:
            raise SystemExit("a part of the Quiet Screen all round is not whole in the page: " + need)
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the Quiet Screen all round" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 6:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5])

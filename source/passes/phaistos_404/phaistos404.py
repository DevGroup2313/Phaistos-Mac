"""Phaistos 4.04 (29 December 2026): Babylon refined, across the water on Home.

Her words, of the city she saw before: "Your preview is in the right direction so please continue to refine Babylon with richer houses,
moving the gardens and creating the night version of this beautiful sapphire city". The city was rendered again in Blender
(source/make/cities/babylon9.py, the same layout as before): richer houses (more colours of plaster, friezes of blue glazed brick,
painted door frames, ivy falling from the roofs, gardens and pergolas on them), and the sapphire night (a bluer moon; the gate, the
friezes and the tower's shrine glowing softly blue; the windows warm). This pass is Phaistos's own copy of that work:
  1. The city's six grey planes (pack_city.py) in place of those the page carries (window.PHX_CITY).
  2. The head's night sky over the city: the northern lights faint (0.15 where they were 0.35), so the stars, the shooting stars and
     the Milky Way lead; the Milky Way a little richer.
  3. The Quiet Screen: every colour it draws kept out of purple's hues in every light of the hour (in 4.03 the evening's rose glow
     over the photographed sky's blue gave a faint lavender).
  4. The version 4.04, and What is new: one line, in each of Phaistos's eight languages (lines404.py).

usage: python3 phaistos404.py <phaistos.html as released, 4.03> <phaistos.html, 4.04> CITYDIR
It reads nothing but the page it is given, the planes named, and the files beside it."""
import base64, json, os, re, runpy, sys

PREV, VER = "4.03", "4.04"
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


def city_block(cdir):
    meta = json.load(open(os.path.join(cdir, "city.json"), encoding="utf-8"))
    planes = {}
    for n in ("Y_day", "C_day", "Y_night", "C_night", "A", "D"):
        b = open(os.path.join(cdir, "city_%s.webp" % n), "rb").read()
        if len(b) < 4000 or b[:4] != b"RIFF" or b[8:12] != b"WEBP":
            raise SystemExit("the city's plane %s is missing, too small or not WebP" % n)
        planes[n] = "data:image/webp;base64," + base64.b64encode(b).decode("ascii")
    for k in ("lon", "latMin", "latMax", "H", "disp", "shore", "size"):
        if k not in meta:
            raise SystemExit("the city's measures lack " + k)
    return "window.PHX_CITY=" + json.dumps({"meta": meta, "planes": planes}, separators=(",", ":")) + ";"


def main(src, dst, cdir):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0:
        raise SystemExit("the page given is not Phaistos " + PREV)
    s = s0
    # 1. the city's planes
    if s.count("window.PHX_CITY=") != 1:
        raise SystemExit("the city's block stands %d times, not once" % s.count("window.PHX_CITY="))
    i = s.index("window.PHX_CITY="); j = s.index("};", i) + 2
    if s[j:j + 1] != "\n":
        raise SystemExit("the city's block does not end where it should")
    old = s[i:j]
    new = city_block(cdir)
    s = s[:i] + new + s[j:]
    print("  the city: its block %d KB (was %d KB)" % (len(new) // 1024, (j - i) // 1024))

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    # 2. the night sky over the city: the northern lights faint, the Milky Way richer
    rep("P.look(night(), pal(), CITYON ? 0.35 : false)", "P.look(night(), pal(), CITYON ? 0.15 : false)")
    rep("c+=cWay*band*(0.12+0.20*fbm(mq*2.3))*(1.0-0.7*lanes)*smoothstep(0.0,0.14,up)*(1.0-0.75*uAur);",
        "c+=cWay*band*(0.16+0.30*fbm(mq*2.3))*(1.0-0.7*lanes)*smoothstep(0.0,0.14,up)*(1.0-0.75*uAur);")
    # 3. the Quiet Screen: every colour it draws kept out of purple's hues, in every light of the hour (found 29 December 2026 in 4.03's
    #    own tests: in the evening light the hour's rose glow, added over the photographed sky's blue, gave a faint lavender), with the
    #    guard 4.03 gave its sky (noPurpleQ), now on the scene's and the sharp drawing's last colour, before their dithering
    if "vec3 noPurpleQ(" not in s:
        raise SystemExit("4.03's purple guard is not in the page")
    rep('''"  col+=(h21(gl_FragCoord.xy)-0.5)/255.0;",\n"  gl_FragColor=vec4(col,1.0);}"''',
        '''"  col=noPurpleQ(col);col+=(h21(gl_FragCoord.xy)-0.5)/255.0;",\n"  gl_FragColor=vec4(col,1.0);}"''')
    rep('''"  col+=(h21(gl_FragCoord.xy)-0.5)/255.0*A;",''', '''"  col=noPurpleQ(col);col+=(h21(gl_FragCoord.xy)-0.5)/255.0*A;",''')
    news = runpy.run_path(os.path.join(HERE, "lines404.py"))["NEWS"]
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
    for need in ("function landRing()", "function spotsBuild()", "var SPOTS = "):
        if need not in s:
            raise SystemExit("a part of the Quiet Screen all round is not whole in the page: " + need)
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    if s.count("window.PHX_CITY=") != 1 or old in s:
        raise SystemExit("the city's block was not replaced whole")
    print("Phaistos %s: %d bytes (was %d): Babylon refined" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2], sys.argv[3])

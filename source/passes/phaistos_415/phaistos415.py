"""Phaistos 4.15 (2 January 2027): the cities of the heads drawn anew, and every instrument on a stone stand of its city, in a warmer gold.

The owner's words (2 January 2027): "Please build these newly redesigned cities into the apps and commit and push them everywhere. I
don't want to be kept waiting to finally get the latest builds with all of the new designs and animations." and "I approve of them
after making my last edit requests"; the edits: "the red is still too intense" (the dusk is a soft charcoal one, with a faint warm
glow low down), and the blue kept vivid. The pictures were drawn in another working session, which was cut off before it could keep
its scenes; what she approved and sent is kept here (approved/), enlarged to twice its size and cleaned of purple (pictures/). This
pass is Phaistos's own work; nothing of another app is read:
  1. The version 4.15 (the Master edition, as 4.14).
  2. The heads (heads415.py): a look that has a picture of its city shows it, and draws no water; a drag, the keys, a pinch and a press
     on a building work as before, in the head and over the whole window; the lamps flicker, seven times a second at most.
     Babylon (Mentes), Alexandria (the Guide) and Athens (Settings) have all four looks. Alexandria by Day is made whole from the four
     approved checks that show it and the scene's other two pictures (alexandria_day415.py). Rome's Forum (Concordia) waits for its
     pictures and keeps the city of 4.14.
  3. The instruments (inst415.py): a stand of its city's stone under each, true shadows, a warmer gold, the cylinder seal made anew
     (relief415.py), and a still picture of each in its four looks, shown until it is drawn.
  4. What those pictures replace leaves the page (three cities' old planes and stills).
  5. What is new in the eight languages (lines415.py).
Phaistos Full is made from this page by tools/make_full.py in each build, as from 4.13.

usage: python3 phaistos415.py <phaistos.html as released, 4.14> <OUT_DIR>      writes OUT_DIR/phaistos.html"""
import base64, json, os, re, runpy, sys

PREV, VER = "4.14", "4.15"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"
STONES = ["t_lime", "t_marble", "t_porphyry", "t_granite", "t_granite2", "t_brick", "t_brick_r", "t_daisy", "t_daisy_r", "s_tablet", "s_lapis", "s_garnet", "s_height"]
INSTRUMENTS = ["seal", "waterclock", "armillary", "libra", "lyre", "bells", "pharos", "scroll", "disc", "winds", "sundial", "balance"]
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "make"))
import heads415 as HD   # noqa: E402
import inst415 as IN    # noqa: E402
import places415 as PL  # noqa: E402
import no_purple as NP  # noqa: E402


def uri(folder, name):
    raw = open(os.path.join(HERE, folder, name + ".webp"), "rb").read()
    n = NP.purple_pixels(raw)     # a picture's own saving moves a few of its darkest blues by a shade: no more than that is let through
    most = 0.05 if folder == "stills" else 0.015 if name.startswith(("t_", "s_")) else 0.006     # (the stills of 4.14 held up to 12 in a hundred: the lapis's deepest shades)
    if n[0] > n[1] * most:
        raise SystemExit("%s holds purple: %d of %d points" % (name, n[0], n[1]))
    return "data:image/webp;base64," + base64.b64encode(raw).decode("ascii")


def block(s, mark, f):
    """the one script that holds mark, changed by f"""
    if s.count(mark) != 1:
        raise SystemExit("%r stands %d times, not once" % (mark, s.count(mark)))
    i = s.index(mark)
    a, b = s.rfind("<script", 0, i), s.index("</script>", i)
    return s[:a] + f(s[a:b]) + s[b:]


def obj(s, start, f):
    """the JSON object after start, changed by f and written back as compactly as it stood"""
    if s.count(start) != 1:
        raise SystemExit("%r stands %d times, not once" % (start, s.count(start)))
    i = s.index(start) + len(start)
    o, n = json.JSONDecoder().raw_decode(s[i:i + 9000000])
    return s[:i] + json.dumps(f(o), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + s[i + n:]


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
    news = runpy.run_path(os.path.join(HERE, "lines415.py"))["NEWS"]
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
    # 2. and 3. the heads and the instruments
    if "phx-415-" in s or "picDraw" in s:
        raise SystemExit("the page already carries the heads of 4.15")
    s = block(s, "W.PhxPool = " if s.count("W.PhxPool = ") == 1 else "function cityOf(kind)", HD.patch)
    s = block(s, "W.PhxInst3D = ", IN.patch)
    meta = json.load(open(os.path.join(HERE, "pictures", "meta.json"), encoding="utf-8"))
    pics = {}
    for kind, looks in PL.PICS.items():
        for look, (name, view) in looks.items():
            m = meta[name]
            pics.setdefault(kind, {})[look] = dict(src=uri("pictures", name), top=m["top"], sky=m["sky"], lamps=m.get("lamps", []), f=view["f"], places=view["places"])
    add = ('<script id="phx-415-pics">/* PHAISTOS 4.15: the cities of the heads as their approved pictures, and the stones of the stands */(function(){var P='
           + json.dumps(pics, separators=(",", ":")) + ';Object.keys(P).forEach(function(k){if(window.PHX_CITIES&&PHX_CITIES[k])PHX_CITIES[k].pics=P[k];});window.PHX_ST415='
           + json.dumps({t: uri("pictures", t) for t in STONES}, separators=(",", ":")) + ';})();</script>')
    i = s.index("</script>", s.index("window.PHX_CITIES={")) + len("</script>")
    s = s[:i] + add + s[i:]
    rep('<style id="phx-inst-css">', '<style id="phx-415-css">' + HD.CSS + '</style><style id="phx-inst-css">')
    # 4. what the new pictures replace
    whole = [k for k in pics if len(pics[k]) == 4]

    def planes(o):
        for k in whole:
            if not o[k].pop("planes", None):
                raise SystemExit("the city of %s has no planes to leave" % k)
        return o
    s = obj(s, "window.PHX_CITIES=", planes)
    s = obj(s, "window.PHX_POOL_STILLS=", lambda o: {k: v for k, v in o.items() if k.split("_")[0] not in whole})
    want = [i + "_" + p + t for i in INSTRUMENTS for p in ("", "blush_") for t in ("day", "night")]

    def stills(o):
        if sorted(o) != sorted(i + "_" + t for i in INSTRUMENTS for t in ("day", "night")):
            raise SystemExit("the instruments' still pictures are not the ones expected")
        return {k: uri("stills", k) for k in want}
    s = obj(s, "window.PHX_INST_STILLS=" if s.count("window.PHX_INST_STILLS=") == 1 else "PHX_INST_STILLS=", stills)
    left = NP.check(HD.CSS)
    if left:
        raise SystemExit("purple is written in the heads' styles: %s" % left[:3])
    # 5. What is new: the lines in every list, then first in the page's list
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
    print("Phaistos %s: %d bytes (was %d): %d pictures of three cities, %d stones, %d still pictures of the instruments; %d lines of What is "
          "new in eight languages" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8")), sum(map(len, pics.values())), len(STONES), len(want), len(news)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

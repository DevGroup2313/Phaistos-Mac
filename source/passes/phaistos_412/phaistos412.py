"""Phaistos 4.12 (31 December 2026): the paid pages in three tiers named after a palace, Custodia among them, and Selling these pages
shown in Settings without an owner key while nothing is sold, where the owner key can be made or brought in.

The owner's words (30 and 31 December 2026): "I don't have the owner's key for Phaistos so I still can't see the selling switch, I want
that fixed." "I want the different packages and premium tiers to be grouped properly and named accodingly so that there is a theme and
organisation of the different tiers and what they bring instead of looking like random individual groupings." "Instead of saying
\"One page\" just offer the Vesta page and the other packages." "The \"Make my owner. key\" and \"Bring my owner key\" buttons are too
close to each other and the \"Not on this device yet\" card. Please fix that and reshape or redesign them". Of the previews: "I approve
of the previews, please build them into the app and commit and push them everywhere". This pass is Phaistos's own work (each file
beside it is Phaistos's own; nothing of another app is read):
  1. sellroom412.py: Selling these pages shown while nothing is sold; See Phaistos as a buyer without the key; Your owner key, its
     state and its two actions as tiles of their own.
  2. tiers412.py: Domus (your days: Vesta and Memoria), Villa (your work: Domus, with Ingenia and Adamas), Palatium (everything, kept
     safe: Villa, with Custodia); each page on its own; Your pages grouped by tier; the prices, Make a key and the keys by tier.
  3. owner412.py: which owner key counts; Make my owner key; Bring in my owner key; its public part; Custodia's ways back open to all.
  4. The words in Phaistos's seven other languages, What is new in all eight (lines412.py), and the version 4.12.

usage: python3 phaistos412.py <phaistos.html as released, 4.11> <phaistos.html, 4.12>
It reads nothing but the page it is given and the files beside it."""
import json, os, re, runpy, subprocess, sys

PREV, VER = "4.11", "4.12"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters a list
MARK = 'var TIERS = ["domus", "villa", "palatium"];'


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


def module_words(s):
    """every English line the paid pages module says: its L("...") lines, its tiers' lines, Custodia's line and the tiles' lines"""
    a = s.index("/* Phaistos's paid pages (Phaistos 3.95"); mod = s[a:s.index("</script>", a)]
    w = set(m.group(1) for m in re.finditer(r'\bL\("((?:[^"\\]|\\.)*)"', mod))
    for var in ("TWHAT", "TSUB"):
        m = re.search(r"var %s = (\{[^}]*\});" % var, mod)
        w |= set(json.loads(re.sub(r"(\w+):", r'"\1":', m.group(1))).values())
    tiles = re.findall(r'act\("\w+", ICO\.\w+, "([^"]+)", "([^"]+)"\)', mod)
    if len(tiles) != 2:
        raise SystemExit("the owner key's two tiles were not found")
    for pair in tiles:
        w |= set(pair)
    w.add(re.search(r'custodia: "([^"]+)"\n  \};', mod).group(1))
    return w


def main(src, dst):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0:
        raise SystemExit("the page given is not Phaistos " + PREV)
    if MARK in s0:
        raise SystemExit("the page already holds the 4.12 tiers")
    tmp, tmp2 = dst + ".work", dst + ".work2"
    try:
        for step, args in (("sellroom412.py", [src, tmp]), ("tiers412.py", [tmp, tmp2]), ("owner412.py", [tmp2])):
            r = subprocess.run([sys.executable, "-I", os.path.join(HERE, step)] + args, capture_output=True, text=True)
            sys.stdout.write(r.stdout)
            if r.returncode != 0:
                raise SystemExit("%s failed: %s" % (step, (r.stderr or r.stdout)[-600:]))
        s = open(tmp2, encoding="utf-8").read()
    finally:
        for f in (tmp, tmp2):
            if os.path.exists(f):
                os.remove(f)
    if s.count(MARK) != 1 or s.count("function trusted(k)") != 1 or s.count("function ownKeyHTML()") != 1:
        raise SystemExit("the 4.12 changes are not whole in the page")
    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    words = runpy.run_path(os.path.join(HERE, "lines412.py"))
    LINES, news = words["LINES"], words["NEWS"]
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    for en, vals in LINES.items():
        for v in [en] + vals:
            if "\u2014" in v or "\u2013" in v or re.search("(?i)" + NAME, v) or re.search(r"(?i)ingenium", v):
                raise SystemExit("a line holds a dash or a name it must not: " + en[:60])
    L = lists(s)
    for idx, lang in reversed(list(enumerate(ORDER))):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        fx = (lambda v: re.sub(r" ([:;?!])", sp + r"\1", v)) if lang == "fr" else (lambda v: v)
        for en, vals in LINES.items():
            if en in d["x"]:
                raise SystemExit("a 4.12 line is already in the %s list: %s" % (lang, en[:60]))
            d["x"][en] = fx(vals[idx])
        for line in news:
            if line["en"] in d["x"]:
                raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
            d["x"][line["en"]] = fx(line[lang])
        s = s[:a] + dump(d) + s[b:]
    # every line the module says now stands in every list
    need = module_words(s)
    L = lists(s)
    for lang in ORDER:
        gone = sorted(w for w in need if w not in L[lang][2]["x"])
        if gone:
            raise SystemExit("the %s list lacks %d of the paid pages' lines, first: %s" % (lang, len(gone), gone[0][:70]))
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
    if s.count("4.11 (30 December 2026): a true gold") != 1:
        raise SystemExit("the work of 4.11 is not whole in the page")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the tiers Domus, Villa and Palatium; Selling these pages without an owner key; %d lines in seven languages; %d module lines in every list"
          % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8")), len(LINES), len(need)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

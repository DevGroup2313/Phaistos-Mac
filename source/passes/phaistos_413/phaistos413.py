"""Phaistos 4.13 (31 December 2026): the Master edition and Phaistos Full.

The owner's words (30 December 2026): "Phaistos's Full and Master editions built and downloadable"; "I also still don't see the
different build editions for the Phaistos app and have no idea what the Full and Master edition of the Phaistos app looks like"; and
"I am supposed to be able to freely edit and make changes inside of the app and have full authorship and control of the entire app and
the edit and create diffferent versions and editions of the app for different audiences". This pass is Phaistos's own work (each file
beside it is Phaistos's own; nothing of another app is read):
  1. The page says which edition it is: window.PHX_EDITION and the phaistos-edition meta, "master" in the page this pass writes.
  2. Selling these pages shows in the Master edition (and wherever the owner key is), never in Phaistos Full.
  3. What is new in the eight languages (lines413.py), and the version 4.13.
  4. The Author Studio featured as Ingenium features its own (studio413.py): the Studio key between Display and About, kept there
     when the top bar is drawn again; Settings, Author Studio, and its card; a step of its own in the tour. Her words (31 December
     2026): "I want the Author Studio to be featured on the top bar of Phaistos and inside of the app in the same way that it is
     featured inside of Ingenium." All of it lives in the studio's own style and script, so Phaistos Full has none of it.
Phaistos Full is made from this page by make_full.py (beside this file; each repository keeps its own copy in tools/): the Author
Studio taken out whole, the edition's mark set to "full", and What is new without the lines about the Master edition's own parts.

usage: python3 phaistos413.py <phaistos.html as released, 4.12> <phaistos.html, 4.13>
It reads nothing but the page it is given and the files beside it."""
import json, os, re, runpy, sys

PREV, VER = "4.12", "4.13"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"
GATE_OLD = 'w.innerHTML = top + ((OWN || !SHEET.selling) ? ownHTML() : "");'
GATE_NEW = ('w.innerHTML = top + ((OWN || (!SHEET.selling && W.PHX_EDITION !== "full")) ? ownHTML() : "");   '
            '/* 4.13: Selling these pages in the Master edition, or wherever the owner key is; never in Phaistos Full */')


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


def main(src, dst):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0:
        raise SystemExit("the page given is not Phaistos " + PREV)
    if "PHX_EDITION" in s0:
        raise SystemExit("the page already says its edition")
    s = s0
    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    news = runpy.run_path(os.path.join(HERE, "lines413.py"))["NEWS"]
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    sp = re.search(r"mégaoctets(\s):", s).group(1)
    # 1. the edition's mark
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";window.PHX_EDITION="master";' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s"><meta name="phaistos-edition" content="master">' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    # 2. Selling these pages in the Master edition alone
    rep(GATE_OLD, GATE_NEW)
    # 4. the Author Studio featured as Ingenium features its own (studio413.py)
    st = runpy.run_path(os.path.join(HERE, "studio413.py"))
    box = [s]
    def rep4(a4, b4):
        if box[0].count(a4) != 1:
            raise SystemExit("step 4: found %d times, not once: %r" % (box[0].count(a4), a4[:80]))
        box[0] = box[0].replace(a4, b4)
    words4 = st["apply"](box, rep4, None)
    s = box[0]
    for en4, vals4 in words4.items():
        if len(vals4) != len(ORDER) or any("\u2014" in v or "\u2013" in v or re.search(r"(?i)ingenium", v) for v in [en4] + vals4):
            raise SystemExit("step 4: a line is not whole, holds a dash or names Ingenium: " + en4[:60])
    # 3. What is new: the lines in every list, then first in the page's list
    L = lists(s)
    for idx, lang in reversed(list(enumerate(ORDER))):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        for en4, vals4 in words4.items():
            if en4 in d["x"]:
                raise SystemExit("a 4.13 studio line is already in the %s list: %s" % (lang, en4[:60]))
            v4 = vals4[idx]
            d["x"][en4] = re.sub(r" ([:;?!])", sp + r"\1", v4) if lang == "fr" else v4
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
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the Master edition's mark; Selling these pages in the Master edition alone; %d lines of What is new in eight languages"
          % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8")), len(news)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

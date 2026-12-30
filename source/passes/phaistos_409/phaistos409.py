"""Phaistos 4.09 (30 December 2026): the name on the browser page in the logo's gold.

The owner's words (30 December 2026): "The Phaistos title is written in white on the web browser page instead of the gold colour of
the logo, please fix that". The name PHAISTOS beside the Phi at the head of the browser page took the strip's ink: near white by
Night, a deep blue by Day. It now takes the very gold of Phaistos's name beside the Phi in the side bar: the same gradient of the
metal's own colours (--phx-n-hi, --phx-n-face, --phx-n-edge, --phx-n-foot, so it follows the metal chosen in Display), laid on the
letters, with the same fine edge and the same soft shadow, in every palette, by Day and by Night. This pass is Phaistos's own work
(each file beside it is Phaistos's own; nothing of another app is read):
  1. The style below, laid at the foot of the page, after every rule that colours the name.
  2. The version 4.09, and What is new: one line, in each of Phaistos's eight languages (lines409.py).

usage: python3 phaistos409.py <phaistos.html as released, 4.08> <phaistos.html, 4.09>
It reads nothing but the page it is given and the files beside it."""
import json, os, re, runpy, sys

PREV, VER = "4.08", "4.09"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters a list
MARK = '<style id="phx-409-bname">'
STYLE = MARK + """
/* 4.09 (30 December 2026): the name on the browser page in the logo's gold, as Phaistos's name beside the Phi in the side bar. Her
   words: "The Phaistos title is written in white on the web browser page instead of the gold colour of the logo, please fix that". */
html body #page-browser .wb-bname:not(#phx-z):not(#phx-y){
  background-image:linear-gradient(180deg,var(--phx-n-hi) 0%,var(--phx-n-face) 34%,var(--phx-n-face) 72%,var(--phx-n-edge) 88%,var(--phx-n-foot) 100%) !important;
  -webkit-background-clip:text !important;background-clip:text !important;color:transparent !important;-webkit-text-fill-color:transparent !important;
  -webkit-text-stroke:.3px var(--phx-n-edge);text-shadow:none !important;filter:drop-shadow(0 1px 1.2px rgba(176,132,40,.16)) !important;
  /* the name stays a name, never a key: Phaistos marks a button whose face holds gold as a gold key (a border and a raised shadow),
     and the gold of these letters would have it read the name so */
  border:0 !important;box-shadow:none !important;border-radius:0 !important;padding:0 !important;background-color:transparent !important}
</style>
"""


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
    if MARK in s0:
        raise SystemExit("the page already holds the 4.09 style")
    s = s0
    kb = s.rfind("</body>")
    if kb < 0 or s[kb:].replace("\n", "").replace("\r", "").replace(" ", "") != "</body></html>":
        raise SystemExit("the page does not end with </body></html>")
    s = s[:kb] + STYLE + s[kb:]

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    news = runpy.run_path(os.path.join(HERE, "lines409.py"))["NEWS"]
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    L = lists(s)
    for lang in reversed(ORDER):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        fx = (lambda v: re.sub(r" ([:;?!])", sp + r"\1", v)) if lang == "fr" else (lambda v: v)
        for line in news:
            if line["en"] in d["x"]:
                raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
            d["x"][line["en"]] = fx(line[lang])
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
    if s.count(MARK) != 1 or s.count("#page-browser .wb-bname:not(#phx-z):not(#phx-y)") != 1:
        raise SystemExit("the 4.09 style is not whole in the page")
    if s.count('<style id="phx-408-keys">') != 1:
        raise SystemExit("the keys of 4.08 are not whole in the page")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the name on the browser page in the logo's gold"
          % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

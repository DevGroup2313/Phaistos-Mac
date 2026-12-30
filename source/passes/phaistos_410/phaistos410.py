"""Phaistos 4.10 (30 December 2026): the heads' instruments in the dark red palette's own colours, the armillary sphere set back and
moving, and Babylon's gate in the Quiet screen's blue.

The owner's words (30 December 2026): "The 3D instruments of Phaistos do no take the colour palette of the Blush/Dark red colour
theme ..."; then, of a first rose version by Day: "If there is no light blue variation then there should not be any blush version as
well. It looks cheap and weird in blush, please only keep the midnight blue and dark red colours for both Day and Night mode"; and:
"the Armillary sphere is too up close and is too rigid and zoomed in. The blue of the Babylon city gate looks off and a different shade
from the one of the Quiet Screen page." This pass is Phaistos's own work (each file beside it is Phaistos's own; nothing of another
app is read):
  1. inst410.py, inside the heads' live instruments: in the dark red palette the lapis becomes a deep garnet and the navy enamel a
     wine enamel, by Day and by Night alike; the water clock's water clearer, with a rippled surface and a meniscus; the armillary
     sphere framed further back, its rings drifting gently.
  2. gate410.py, in the heads' cities: Babylon's glazed blue (its gate, the blue bands of its walls, the shrine on its tower) moved by
     Day to the blue of the Quiet screen's walk in Babylon, as measured (hue 216, saturation 0.73), in Home's city and in Mentes's, and
     in their still pictures.
  3. The version 4.10, and What is new: three lines, in each of Phaistos's eight languages (lines410.py).

usage: python3 phaistos410.py <phaistos.html as released, 4.09> <phaistos.html, 4.10>
It reads nothing but the page it is given and the files beside it."""
import json, os, re, runpy, sys

PREV, VER = "4.09", "4.10"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters a list
MARK = "4.10 (30 December 2026): the instruments take the palette"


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
        raise SystemExit("the page already holds the 4.10 instruments")
    import subprocess, tempfile
    tmp = dst + ".work"
    open(tmp, "w", encoding="utf-8").write(s0)
    for step in ("inst410.py", "gate410.py"):
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, step), tmp], capture_output=True, text=True)
        sys.stdout.write(r.stdout)
        if r.returncode != 0:
            os.remove(tmp)
            raise SystemExit("%s failed: %s" % (step, (r.stderr or r.stdout)[-600:]))
    s = open(tmp, encoding="utf-8").read(); os.remove(tmp)
    if s.count(MARK) != 1:
        raise SystemExit("the 4.10 instruments are not whole in the page")
    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    news = runpy.run_path(os.path.join(HERE, "lines410.py"))["NEWS"]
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
    if s.count('<style id="phx-409-bname">') != 1:
        raise SystemExit("the name of 4.09 is not whole in the page")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the dark red palette's instruments, the armillary sphere, Babylon's gate"
          % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

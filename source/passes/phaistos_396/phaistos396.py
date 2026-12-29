"""Phaistos 3.96 (29 December 2026): the browser, quicker and surer.

Her list (29 December 2026): "Browsers in Ingenium and Phaistos: find why they are slow and sometimes fail to open sites, and fix it".
What was found, on GitHub's Mac and on a Windows machine (Ingenium's sites probe: the same tab host as Phaistos's): every front page
opened, one at a time, about as fast as a plain web view, on both; but twelve sites asked for at once took 38 seconds on the Mac until
the last was ready (each alone opens in 1 to 7), with some 2.4 GB of memory in their pages, and "Reopen them" asked for every tab left
open last time at once, up to forty. And a site typed by its name alone was only ever tried as https://, so a site with no secure
address could not be opened by its name.

What it does, each step checked or the pass stops:
  1. browser_typed396.py: a name typed without its beginning is tried as https:// first; if that fails before anything of it was shown,
     the plain address once, in the same tab, which the address bar marks as not secure. An address typed or followed with https:// is
     never turned into http://.
  2. browser_sleep396.py: the tabs from last time come back asleep, each with its name and logo, and a tab's page is opened only when
     the tab is first shown. A sleeping tab closed is a closed tab (it can be reopened); the session keeps sleeping tabs as open ones.
  3. The version 3.96, and What is new: two lines, in each of Phaistos's eight languages (lines396.py).

usage: python3 phaistos396.py <phaistos.html as released, 3.95> <phaistos.html, 3.96>
It reads nothing but the page it is given, and the files beside it."""
import json, os, re, runpy, subprocess, sys, tempfile, shutil

PREV, VER = "3.95", "3.96"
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


def main(src, dst):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0:
        raise SystemExit("the page given is not Phaistos " + PREV)
    # 1 and 2: the two fixes of the browser, each a script of its own that checks every change it makes
    tmp = tempfile.mkdtemp(prefix="phx396-")
    try:
        p = os.path.join(tmp, "page.html")
        shutil.copyfile(src, p)
        for part in ("browser_typed396.py", "browser_sleep396.py"):
            r = subprocess.run([sys.executable, "-I", os.path.join(HERE, part), p], capture_output=True, text=True)
            if r.returncode != 0:
                raise SystemExit("%s stopped: %s" % (part, (r.stderr or r.stdout).strip()[-300:]))
            print("  " + r.stdout.strip())
        s = open(p, encoding="utf-8").read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    # 3. What is new, two lines in the eight languages
    news = runpy.run_path(os.path.join(HERE, "lines396.py"))["NEWS"]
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
        for line in news:
            if line["en"] in d["x"]:
                raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
            v = line[lang]
            d["x"][line["en"]] = re.sub(r" ([:;?!])", sp + r"\1", v) if lang == "fr" else v
        s = s[:a] + dump(d) + s[b:]

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % re.escape(PREV), s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en),
        'var NEW=[["%s", "%s"], ["%s", "%s"], ["%s", "%s"' % (VER, news[0]["en"], VER, news[1]["en"], PREV, prev_en))
    for line in news:
        if s.count(line["en"]) != 1 + len(ORDER):
            raise SystemExit("a %s line of What is new stands %d times" % (VER, s.count(line["en"])))
    if s.count("fbTried") < 3 or s.count("addSleep") < 2:
        raise SystemExit("the browser's two fixes are not whole in the page")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the browser's typed addresses and its sleeping tabs" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

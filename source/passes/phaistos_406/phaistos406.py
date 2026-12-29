"""Phaistos 4.06 (29 December 2026): Blender 5.0, 5.1 and 5.2 on Opes, each its own copy beside the newest Blender, on a Mac with
Apple silicon.

Her words (21 December 2026): "I want you build Blender 5.0 to 5.3 into the Mac mini since it can run it". Asked whether Opes should keep
only 5.3.1, the newest, or also add 5.0, 5.1 and 5.2, her answer (29 December 2026): "I want all of them added and any other tool or
ressources, plugins, connectors or app that would further improve and enhance both the Opes pages". This pass is Phaistos's own copy of
that work (each file beside it is Phaistos's own; nothing of another app is read):
  1. opes_page406.py: three rows of their own on Opes's shelf, Blender 5.0, 5.1 and 5.2, listed only where the computer app offers them
     (blenders406.py, which release406.py applies to phaistos_app.py: a Mac with Apple silicon); each opened, rendered with, measured,
     kept up to date and removed as itself; their words (words406.py) in the seven other lists.
  2. The version 4.06, and What is new: one line, in each of Phaistos's eight languages (lines406.py).

usage: python3 phaistos406.py <phaistos.html as released, 4.05> <phaistos.html, 4.06>
It reads nothing but the page it is given and the files beside it."""
import json, os, re, runpy, shutil, subprocess, sys, tempfile

PREV, VER = "4.05", "4.06"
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
    tmp = tempfile.mkdtemp(prefix="phx406-")
    try:
        p = os.path.join(tmp, "page.html")
        shutil.copyfile(src, p)
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "opes_page406.py"), p], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit("opes_page406.py stopped: %s" % (r.stderr or r.stdout).strip()[-300:])
        print("  " + r.stdout.strip().replace("\n", "\n  "))
        s = open(p, encoding="utf-8").read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    news = runpy.run_path(os.path.join(HERE, "lines406.py"))["NEWS"]
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    W = runpy.run_path(os.path.join(HERE, "words406.py"))
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    for en, tr in W["X"].items():
        if en not in s:
            raise SystemExit("a line of the rows is not in the page in English: " + en[:60])
        for lang in ORDER:
            v = tr[lang]
            if not v.strip() or "\u2014" in v or "\u2013" in v or re.search(r"(?i)ingenium", v) or re.search("(?i)" + NAME, v):
                raise SystemExit("a %s line of the rows is empty, holds a dash or names something it must not" % lang)
            if re.findall(r"\d+(?:\.\d+)?", v) != re.findall(r"\d+(?:\.\d+)?", en):
                raise SystemExit("a %s line of the rows has other numbers than its English: %s" % (lang, v[:60]))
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
            if en not in d["x"]:
                d["x"][en] = fx(tr[lang]); added += 1
        have = {pr[0] for pr in d.setdefault("p", [])}
        for en, tr in W["P"]:
            if en not in have:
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
    for need in ("function shown908(", 'id:"blender50",kind:"prog"', 'id:"blender51",kind:"prog"', 'id:"blender52",kind:"prog"',
                 "function has904()", 'id:"gltf",kind:"prog"'):
        if need not in s:
            raise SystemExit("a part of Opes's Blenders is not whole in the page: " + need)
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): Blender 5.0, 5.1 and 5.2 on Opes (%d lines in the seven lists)"
          % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8")), added))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

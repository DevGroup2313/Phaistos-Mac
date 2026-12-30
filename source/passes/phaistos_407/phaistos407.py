"""Phaistos 4.07 (30 December 2026): the web search in Chat and Code, dependable.

Her words (30 December 2026), of the web search in the Chat and Code pages: "are stil giving me some issues and are not working properly.
Please make the fix for that really important problem". Found end to end on Phaistos's own code (the same as found on 30 December): a
follow-up searched by its own words alone, three snippets given to the model, a connection reset of DuckDuckGo's full page ending the
search, Wikipedia's failure alone putting a note on every reply, Wikipedia searched with the whole sentence, and the model asked to say
"an unvetted website" in each sentence. This pass:
  1. takes the Tools key ("Tools for this page (Opes)") out of the top bar, at her word of 30 December 2026: the key, its sheet, its
     icon and their styles; Opes in Chat (the tool and its cards) stays;
  2. puts search407.js (beside this file) at the end of the page, after everything it builds on, so it runs last;
  3. the version 4.07, and What is new: two lines, in each of Phaistos's eight languages (lines407.py).

usage: python3 phaistos407.py <phaistos.html as released, 4.06> <phaistos.html, 4.07>
It reads nothing but the page it is given and the files beside it."""
import base64, json, os, re, runpy, sys

PREV, VER = "4.06", "4.07"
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


def main(src, dst, cdir):
    s0 = open(src, encoding="utf-8").read()
    if '<meta name="phaistos-build" content="%s">' % PREV not in s0:
        raise SystemExit("the page given is not Phaistos " + PREV)
    s = s0

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    # 1. the Tools key out of the top bar. Her words (30 December 2026): "There is a weird Opes button interrupting the display of the top
    # bar that I never requested to be placed there that I want removed because it looks ugly and does not have benefits for being placed
    # there in the first place. I want it removed please." The key, its sheet, its icon and their styles go; Opes in Chat stays.
    def cut(a_mark, b_mark, keep_b, must):
        nonlocal s
        if s.count(a_mark) != 1 or s.count(b_mark) != 1:
            raise SystemExit("the Tools key's part is not in the page once: %r" % a_mark[:60])
        i = s.index(a_mark); j = s.index(b_mark) + (0 if keep_b else len(b_mark))
        if j <= i or any(m not in s[i:j] for m in must):
            raise SystemExit("the Tools key's part is not where it should be: %r" % a_mark[:60])
        s = s[:i] + s[j:]
    cut("#ingToolsKey svg{width:15px;height:15px}\n", "@media (prefers-reduced-motion:reduce){.op9-sheet .op9-item{transition:none}}\n", False, [".op9-sheet h3{"])
    i = s.index("var TOOLS_ICO='"); s = s[:i] + s[s.index("\n", i) + 1:]
    cut("/* ================= 3. the Tools key on every page ================= */\n", "/* ================= 4. start ================= */", True, ["function keyMake(){", "function sheet(){"])
    rep('function start(){var a=reg(),b=hookFill(),c=keyMake();if(!(a&&b&&c)){', 'function start(){var a=reg(),b=hookFill();if(!(a&&b)){')
    rep('cards:cardsFor,sheet:sheet,', 'cards:cardsFor,')
    for gone in ("keyMake", "ingToolsKey", "op9-sheet", "TOOLS_ICO"):
        if gone in s:
            raise SystemExit("the Tools key is not wholly gone: " + gone)
    # 2. the web search's mending, at the end
    mod = open(os.path.join(HERE, "search407.js"), encoding="utf-8").read().rstrip() + "\n"
    if "__phxSearch407" in s:
        raise SystemExit("the page already has the search of 4.07")
    for need in ("W.ddgSearch=function", "W.wikiSearch=function", "W.webSearch=function", "(function schAugment(", "(function focusHook(", "function searchQuery(", "function fetchPageText("):
        if s.count(need) != 1:
            raise SystemExit("a part the search builds on is not in the page once: " + need)
    if re.search(r"(?i)ingenium", mod):
        raise SystemExit("the search's text names another app")
    end = s.rfind("</body>")
    if end < 0 or s[end:].replace("\n", "") != "</body></html>":
        raise SystemExit("the page does not end as expected")
    s = s[:end] + mod + s[end:]
    news = runpy.run_path(os.path.join(HERE, "lines407.py"))["NEWS"]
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
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the web search in Chat and Code, dependable; no Tools key in the top bar" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


def main2(src, dst):
    return main(src, dst, None)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main2(sys.argv[1], sys.argv[2])

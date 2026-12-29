"""Phaistos 4.05 (29 December 2026): the Quiet Screen takes the light of the hour once its place has loaded.

Found while testing 4.04 (29 December 2026): opened for the very first time by Day, before its place's land had been unpacked, the Quiet
Screen chose the moon's light and the keys of the night, and kept them; it said Day (data-qsc-night 0) but drew the night. The scene
inside listened for the land's arrival ("qsc-land", which the page sends when a deferred land is unpacked) and redrew, but the part that
chooses the light (dress) did not. Night's keys left in a Day look go against her rule of Day and Night. This pass is Phaistos's own copy
of the Quiet Screen 5.3:
  1. When a land arrives and the screen is open, it chooses its light again, and redraws its scene if Day or Night changed.
  2. 5.2's robustness: the sky's block is looked for again until it is found, never given up; the Day sky's row is always offered.
  3. The version 4.05, and What is new: one line, in each of Phaistos's eight languages (lines405.py).

usage: python3 phaistos405.py <phaistos.html as released, 4.04> <phaistos.html, 4.05>
It reads nothing but the page it is given and the files beside it."""
import base64, json, os, re, runpy, sys

PREV, VER = "4.04", "4.05"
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
    i = s.find('<script id="qsc-js">'); j = s.find("</script>", i)
    if i < 0 or "QS53LAND" in s[i:j]:
        raise SystemExit("the Quiet Screen's block is missing, or already has 5.3")
    js = s[i:j]

    def jrep(old, new):
        nonlocal js
        if js.count(old) != 1:
            raise SystemExit("in the Quiet Screen, expected once, found %d: %r" % (js.count(old), old[:80]))
        js = js.replace(old, new)
    # 1. a land arriving late is a reason to choose the light again
    jrep('var lastSet={},dressKey="";', 'var lastSet={},dressKey="";\n  /* QS53LAND: a land arriving late is a reason to choose the light again (opened before it was unpacked, the screen took the moon\'s) */\n'
         '  try{window.addEventListener("qsc-land",function(){if(!root||!open)return;var was=dayNow;try{dress();}catch(e){}'
         'if(dayNow!==was&&scene){try{scene.reland();}catch(e){}}});}catch(e){}')
    # 2. 5.2's robustness
    jrep('function skyMeta(){if(SKY.m||SKY.bad)return SKY.m;try{var el=document.getElementById("qsc-sky-data"),D=el?JSON.parse(el.textContent):null;',
         'function skyMeta(){if(SKY.m||SKY.bad)return SKY.m;var el=document.getElementById("qsc-sky-data");if(!el)return null;try{var D=JSON.parse(el.textContent);')
    jrep('if(skyMeta())s4.appendChild(segRow(WORDS.skyDayL||"Day sky",', 's4.appendChild(segRow(WORDS.skyDayL||"Day sky",')
    s = s[:i] + js + s[j:]
    news = runpy.run_path(os.path.join(HERE, "lines405.py"))["NEWS"]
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
    print("Phaistos %s: %d bytes (was %d): the Quiet Screen takes the light of the hour once its place has loaded" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


def main2(src, dst):
    return main(src, dst, None)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main2(sys.argv[1], sys.argv[2])

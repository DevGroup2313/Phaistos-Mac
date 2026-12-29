"""Phaistos 4.01 (29 December 2026): the time and Clepsydra's countdown stay still at rest, and the tripod's fire asks for the
power-saving graphics chip.

The owner's words (28 December 2026): "Performance on every device: no heat, no fans, no battery drain, no lag (all apps)". All three
changes are for heat; none changes a look or a motion.

What it does, each step checked or the pass stops:
  1. The sky and the day (3.98): while Clepsydra runs, the time in the top bar is painted every second, and the panel then wrote
     the sky's small sign (its "hidden" and its sky) and the time's title again each time. Every write is a change to the page, and
     each part of the page that watches for changes woke for it, at rest too. Now each part is written only when it changes
     (page401.json, found exactly once in the panel's own script).
  2. Clepsydra's numbers: the minutes and seconds on its timer key (and the time on its own page) change every second while it runs,
     and the watcher of the whole page in Phaistos's own script set its whole pass going again for each change (the names, the keys,
     Home, the heads and the colour guard), at rest too. In 3.99 and 4.00 that pass, Home's refresher and the doors' watcher after it woke the
     page about 90 times in 30 seconds. Their changes are now passed over, and every other change is dressed as before (found exactly
     once, in Phaistos's own script).
  3. The held 3.96 pass (prepared on 29 December 2026 and kept until a release could carry it): the tripod's live fire (it burns in
     the simpler tripod, which Home shows where its 3D tripod cannot be drawn) asks for the power-saving chip with powerPreference
     "low-power", as every other 3D drawing in the page already does, and so do the
     two drawings that bake the beads of Fabrica's tree (kept in the page, not shown). It is a request to the browser only.
  4. Every WebGL context the page makes is then checked: a context made with its options written out carries the request, and so
     does each one made from a named set of options. A context made with no options is only the fallback after "webgl" fails, or
     the reading again of a context that already stands.
  5. The version 4.01, and What is new: two lines, in each of Phaistos's eight languages (lines401.py).

usage: python3 phaistos401.py <phaistos.html as released, 4.00> <phaistos.html, 4.01>
It reads nothing but the page it is given and the files beside it (page401.json, lines401.py, en_us401.json: Phaistos's own copy of
the American spellings)."""
import json, os, re, runpy, sys

PREV, VER = "4.00", "4.01"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists other than English
US = "en-US"
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares", "Clavis"]
NAME = "yan" + "nie"   # the owner's name never enters the page from here
OTHER = re.compile(r"(?i)\b(?:ingenium|clavis|lector|lakay)\b")
LP = 'powerPreference: "low-power"'
LP2 = 'powerPreference:"low-power"'

# the held 3.96 requests: (what stands in 4.00, what stands in 4.01), each found exactly once
SWAPS = [
    # the tripod's fire
    ('cv.getContext("webgl", { premultipliedAlpha: true, alpha: true, antialias: true })',
     'cv.getContext("webgl", { premultipliedAlpha: true, alpha: true, antialias: true, %s })' % LP),
    # Fabrica's beads: the gem's frames, and the glass bead's picture
    ('gl=c.getContext("webgl",{premultipliedAlpha:true,alpha:true,antialias:false,preserveDrawingBuffer:true})',
     'gl=c.getContext("webgl",{premultipliedAlpha:true,alpha:true,antialias:false,preserveDrawingBuffer:true,%s})' % LP2),
    ('gl=c.getContext("webgl",{premultipliedAlpha:true,alpha:true,preserveDrawingBuffer:true})',
     'gl=c.getContext("webgl",{premultipliedAlpha:true,alpha:true,preserveDrawingBuffer:true,%s})' % LP2),
]

# Clepsydra's numbers: the watcher of the whole page in Phaistos's own script passes over their changes (found exactly once, in that
# script; what stands in 4.00, then what stands in 4.01)
QUIET_OLD = "\n".join([
    '  function start() {',
    '    W.PHL.style(); all(null);',
    '    try {',
    '      new MutationObserver(function (ms) {',
    '        for (var i = 0; i < ms.length; i++) { var m = ms[i]; if (m.type === "characterData") Q.push(m.target); else for (var j = 0; j < m.addedNodes.length; j++) { Q.push(m.addedNodes[j]); dressNow(m.addedNodes[j]); } }',
    '        soon();',
    '      }).observe(D.body, { childList: true, subtree: true, characterData: true });',
])
QUIET_NEW = "\n".join([
    '  /* 4.01 (heat): Clepsydra\'s numbers (the minutes and seconds on its timer key, and the time on its own page) change every second while',
    '     it runs, and each change set this whole pass going again (the names, the keys, Home, the heads and the colour guard), at rest too.',
    '     Its numbers need none of it, so their changes are passed over; every other change is dressed as before */',
    '  function clepNum(n) { var p = n && n.parentNode; return !!p && (p.id === "horo-num" || p.id === "pomo-time"); }',
    '  function start() {',
    '    W.PHL.style(); all(null);',
    '    try {',
    '      new MutationObserver(function (ms) {',
    '        var any = false;',
    '        for (var i = 0; i < ms.length; i++) { var m = ms[i]; if (m.type === "characterData") { if (clepNum(m.target)) continue; Q.push(m.target); } else for (var j = 0; j < m.addedNodes.length; j++) { Q.push(m.addedNodes[j]); dressNow(m.addedNodes[j]); } any = true; }',
    '        if (any) soon();',
    '      }).observe(D.body, { childList: true, subtree: true, characterData: true });',
])


def lists(s):
    """each word list: (where its JSON starts, where it ends, its lines)"""
    out = {}
    for lang in ORDER + [US]:
        tag = '<script type="application/json" id="ing-lang-%s">' % lang
        if s.count(tag) != 1:
            raise SystemExit("the %s word list stands %d times, not once" % (lang, s.count(tag)))
        a = s.index(tag) + len(tag)
        b = s.index("</script>", a)
        out[lang] = (a, b, json.loads(s[a:b]))
    return out


def dump(d):
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\u0021--")


# ---- American English (Phaistos 3.94's rule, with this folder's copy of its spellings) ----
_US_WORD = re.compile(r"[A-Za-z]+")
_US_KEEP = re.compile(r"\u201c[^\u201d]*\u201d|\"[^\"\n]*\"|https?://\S+|\{[^{}]*\}")


def _us_part(s, spell, phrases):
    for a, b in phrases:
        s = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(a), lambda m, b=b: b, s)

    def one(m):
        w, a, b = m.group(0), m.start(), m.end()
        before, after = (s[a - 1] if a else ""), (s[b] if b < len(s) else "")
        if before and before in "/\\_@#.=" or after and after in "/\\_@=":
            return w
        if after == "." and b + 1 < len(s) and s[b + 1].isalpha():
            return w
        if len(w) > 1 and w.isupper():
            return w
        v = spell.get(w.lower())
        if v is None:
            return w
        if w == w.lower():
            return v
        if w == w[0] + w[1:].lower():
            return v[0].upper() + v[1:]
        return w
    return _US_WORD.sub(one, s)


def us_text(t, spell, phrases):
    out, last = [], 0
    for m in _US_KEEP.finditer(t):
        out.append(_us_part(t[last:m.start()], spell, phrases))
        out.append(m.group(0))
        last = m.end()
    out.append(_us_part(t[last:], spell, phrases))
    return "".join(out)


def contexts(s):
    """every WebGL context the page makes: (where, the call), and the ones that would go without the request"""
    calls, bare = [], []
    for m in re.finditer(r'getContext\(\s*"(webgl2?|experimental-webgl)"\s*(,\s*([^()]*?))?\)', s):
        arg = (m.group(3) or "").strip()
        calls.append((m.start(), m.group(0)))
        if m.group(1) == "experimental-webgl":
            continue   # the fallback, tried only when "webgl" fails
        if not arg:
            # the reading again of a context that stands (a canvas gives back the context it already holds), never a new one
            if "WEBGL_lose_context" not in s[m.start():m.start() + 200]:
                bare.append((m.start(), m.group(0), "no options, and not the reading again before a context is let go"))
            continue
        if arg.startswith("{"):
            if "low-power" not in arg:
                bare.append((m.start(), m.group(0), "its options lack the request"))
            continue
        if re.fullmatch(r"[A-Za-z_$][\w$]*", arg):
            before = s[max(0, m.start() - 2000):m.start()]
            j = before.rfind(arg + "={")
            if j < 0:
                bare.append((m.start(), m.group(0), "its named options were not found"))
                continue
            k = before.find("}", j)
            if k < 0 or "low-power" not in before[j:k]:
                bare.append((m.start(), m.group(0), "its named options lack the request"))
            continue
        bare.append((m.start(), m.group(0), "options this pass cannot read"))
    # a call the pattern above could not read (its options holding a bracket) would go unchecked: there must be none
    every = len(re.findall(r'getContext\(\s*"(?:webgl2?|experimental-webgl)"', s))
    if every != len(calls):
        bare.append((0, "%d calls, %d read" % (every, len(calls)), "a call this pass cannot read"))
    # a context asked for by a named kind: only the 3D library's own (it takes the options its one caller gives, below)
    named = [m.start() for m in re.finditer(r'getContext\(\s*[A-Za-z_$][\w$]*\s*,', s)]
    if len(named) != 1:
        bare.append((named[0] if named else 0, "%d calls by a named kind" % len(named), "not the 3D library's one call"))
    for m in re.finditer(r'WebGLRenderer\s*\(', s):
        if "low-power" not in s[m.start():m.start() + 200]:
            bare.append((m.start(), s[m.start():m.start() + 80], "a 3D library drawing without the request"))
    return calls, bare


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:100]))
        s = s.replace(a, b)

    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("the page given is not Phaistos " + PREV)
    NEWS = runpy.run_path(os.path.join(HERE, "lines401.py"))["NEWS"]
    U = json.load(open(os.path.join(HERE, "en_us401.json"), encoding="utf-8"))
    spell, phrases = U["spell"], [tuple(x) for x in U["phrases"]]
    patch = json.load(open(os.path.join(HERE, "page401.json"), encoding="utf-8"))["swaps"]
    # What is new, checked before anything is written
    for line in NEWS:
        if set(line) != {"en"} | set(ORDER):
            raise SystemExit("a line of What is new lacks a language, or has one too many")
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or "<" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if OTHER.search(v) or any(a in v for a in ABSENT) or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
            if "Phaistos" not in v or "Clepsydra" not in v and line is NEWS[0]:
                raise SystemExit("a line of What is new does not name what it is about: " + lang)
    # the change to the panel: inside its own script, and nothing else of the panel is touched
    a0 = s.find('<script id="phx-skyday-js">')
    if a0 < 0 or s.count('<script id="phx-skyday-js">') != 1:
        raise SystemExit("the sky and the day (3.98) is not in the page once")
    b0 = s.index("</script>", a0)
    for old, new in patch:
        if re.search(r"</script", new, re.I) or OTHER.search(new) or re.search("(?i)" + NAME, new) or "\u2013" in new or "\u2014" in new:
            raise SystemExit("the change would close its tag, names another app or the owner, or holds a dash")
        if s.count(old) != 1 or s[a0:b0].count(old) != 1:
            raise SystemExit("the panel's painting of the time is not found once, in its own script")
    # Clepsydra's numbers: the watcher stands once, in Phaistos's own script, and the two numbers it passes over stand where Clepsydra
    # writes them (its timer key's number, and the time on its own page)
    a1 = s.find('<script id="phaistos-run">')
    if a1 < 0 or s.count('<script id="phaistos-run">') != 1:
        raise SystemExit("Phaistos's own script is not in the page once")
    b1 = s.index("</script>", a1)
    if s.count(QUIET_OLD) != 1 or s[a1:b1].count(QUIET_OLD) != 1 or "clepNum" in s:
        raise SystemExit("the watcher of the whole page is not found once, in Phaistos's own script")
    if s.count('id="horo-num"') != 1 or s.count('id="pomo-time"') != 1 or s.count('ingNum(document.getElementById("horo-num"),pomoFmt(pomo.remaining))') != 1 \
            or s.count('var t=document.getElementById("pomo-time");ingNum(t,pomoFmt(pomo.remaining));') != 1:
        raise SystemExit("Clepsydra's two numbers are not written where this pass expects")
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    if sp not in ("\u00a0", "\u202f"):
        raise SystemExit("the French space before a colon was not found")
    fx = lambda v: re.sub(r" ([:;?!])", sp + r"\1", v)

    # 1. the time's painting
    for old, new in patch:
        rep(old, new)
    # 2. Clepsydra's numbers
    rep(QUIET_OLD, QUIET_NEW)
    # 3. the requests
    for a, b in SWAPS:
        if s.count(b) != 0:
            raise SystemExit("the page already carries a request of this pass: " + b[:80])
        rep(a, b)
    # 4. every context
    calls, bare = contexts(s)
    if bare:
        raise SystemExit("a WebGL context still goes without the request: %d %s (%s)" % bare[0])
    asked = sum(1 for _, c in calls if "low-power" in c)
    # 5. the eight lists take What is new, the last in the page first so that the places of the others hold
    L = lists(s)
    us_added = 0
    for lang in sorted(L, key=lambda k: L[k][0], reverse=True):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        x = d.setdefault("x", {})
        for line in NEWS:
            en = line["en"]
            if en in x:
                raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
            if lang == US:
                v = us_text(en, spell, phrases)
                if v != en:
                    x[en] = v
                    us_added += 1
            else:
                x[en] = fx(line[lang]) if lang == "fr" else line[lang]
        s = s[:a] + dump(d) + s[b:]
    # the version and What is new
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % re.escape(PREV), s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en),
        'var NEW=[' + ", ".join('["%s", "%s"]' % (VER, n["en"]) for n in NEWS) + ', ["%s", "%s"' % (PREV, prev_en))
    # the checks: each English line stands in What is new and as the key of each list (English (US) only when its spelling differs)
    for line in NEWS:
        want = 1 + len(ORDER) + (0 if us_text(line["en"], spell, phrases) == line["en"] else 1)
        if s.count(line["en"]) != want:
            raise SystemExit("a %s line of What is new stands %d times, not %d" % (VER, s.count(line["en"]), want))
    L = lists(s)
    for lang in ORDER:
        for line in NEWS:
            want = fx(line[lang]) if lang == "fr" else line[lang]
            if L[lang][2]["x"].get(line["en"]) != want:
                raise SystemExit("the %s list does not hold a %s line of What is new" % (lang, VER))
        if re.search("(?i)" + NAME, s[L[lang][0]:L[lang][1]]):
            raise SystemExit("the %s list names the owner" % lang)
    for old, new in patch:
        if s.count(old) != 0 or s.count(new) != 1:
            raise SystemExit("the change to the time's painting did not go in once")
    for a, b in SWAPS:
        if s.count(a) != 0 or s.count(b) != 1:
            raise SystemExit("a request did not go in once: " + b[:80])
    a1 = s.index('<script id="phaistos-run">')
    if s.count(QUIET_OLD) != 0 or s.count(QUIET_NEW) != 1 or s[a1:s.index("</script>", a1)].count(QUIET_NEW) != 1 or s.count("clepNum") != 2:
        raise SystemExit("the watcher of the whole page did not take its change once, in Phaistos's own script")
    if s.count('<script id="phx-skyday-js">') != 1 or s.count("W.PhxSkyDay={") != 1:
        raise SystemExit("the sky and the day is not whole, once")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s, len(calls), asked, us_added


def main(src, dst):
    s0 = open(src, encoding="utf-8").read()
    out, n, asked, us_added = make(s0)
    open(dst, "w", encoding="utf-8").write(out)
    print("  the time's painting: each part written only when it changes")
    print("  Clepsydra's numbers: their changes no longer set the page's whole dressing going")
    print("  the power-saving chip: %d requests made in this pass; %d WebGL calls in the page, %d of them with the request" % (len(SWAPS), n, asked))
    print("  What is new: 2 lines in the eight languages (%d American lines)" % us_added)
    print("Phaistos %s: %d bytes (was %d)" % (VER, len(out.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

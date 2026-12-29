"""Phaistos 3.98 (29 December 2026): the sky and the day, opened from the time in the top bar.

The owner's words (29 November 2026): "I want the Sky page and all of its functions to be added from Carpe Diem to Clavis and Ingenium.
I want you to make clicking on the live time to open up the Sky page panel instead of the Vesta page on both Ingenium and Clavis and
Phaistos". Her list (28 December 2026): "Wire in the Sky page: the live time opens the Sky and the day (Ingenium and Phaistos)". Of its
preview (29 December 2026): "The sky buttons should also be coloured, they look too plain as just white. Please make the fix and build
the previews into the app. I approve of all the previews", "I hate flat and motionless surfaces with light purple shading when I hover",
and "please make sure that the welcome line at the top actually matches the app and is not just using Carpe Diem's greetings".

This pass is Phaistos's own copy of that work. Every file beside it is Phaistos's own; nothing of another app is read:
  1. phx-skyday.css and phx-skyday.js: the panel, put in before the page's last </body>. Each sky key wears its own colours, in Sky
     and in Blush, by Day and by Night; every key rises under the pointer and seats when pressed, never flat and never light purple.
     The lines that greet her are Phaistos's own (the studio, the lamp, the stones and the hills). Clepsydra, the water clock, which
     the time opened since 3.8, is one key inside it ("Open Clepsydra"). Its names (PhxSkyDay, phxSkyPop, psky) are its own, so
     nothing of Phaistos's is replaced: PhxSky stays the starry night behind the 3D drawings.
  2. page398.json: three changes to the page, each found exactly once. The time no longer opens Clepsydra while the panel is there
     (the side keys of 3.8 test for it), and the day colour guard leaves the panel's own colours alone.
  3. The panel's words in Phaistos's seven other word lists (words398.py); a line a list already holds keeps its words. English (US)
     takes the American spellings the new lines need (en_us398.json: gray, cozy, colors), as whole lines.
  4. The version 3.98, and What is new: two lines, in each of Phaistos's eight languages (lines398.py).

usage: python3 phaistos398.py <phaistos.html as released, 3.97> <phaistos.html, 3.98>
It reads nothing but the page it is given, and the files beside it."""
import json, os, re, runpy, sys

PREV, VER = "3.97", "3.98"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists other than English
US = "en-US"
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters the module or a list
OTHER = re.compile(r"(?i)\b(?:ingenium|clavis|lector|lakay)\b")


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


# ---- American English (Phaistos 3.94's rule, with this folder's copy of the spellings its lines need) ----
_US_WORD = re.compile(r"[A-Za-z]+")
_US_KEEP = re.compile(r"\u201c[^\u201d]*\u201d|\"[^\"\n]*\"|https?://\S+|\{[^{}]*\}")


def _us_part(s, spell, phrases):
    for a, b in phrases:
        s = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(a), lambda m, b=b: b, s)

    def one(m):
        w = m.group(0)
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


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:100]))
        s = s.replace(a, b)

    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("the page given is not Phaistos " + PREV)
    for mark in ('id="phxSkyPop"', "PhxSkyDay", "phx-skyday", ".psky-"):
        if mark in s:
            raise SystemExit("this page already carries the sky and the day: " + mark)
    css = open(os.path.join(HERE, "phx-skyday.css"), encoding="utf-8").read()
    js = open(os.path.join(HERE, "phx-skyday.js"), encoding="utf-8").read()
    if re.search(r"</style", css, re.I) or re.search(r"</script", js, re.I):
        raise SystemExit("the module would close its own tag")
    for part in (css, js):
        if OTHER.search(part) or re.search("(?i)" + NAME, part) or "\u2013" in part or "\u2014" in part:
            raise SystemExit("the module names another app or the owner, or holds a dash")
    if js.count("W.PhxSkyDay={") != 1 or "W.PhxSky=" in js or "W.PhxSky " in js:
        raise SystemExit("the module's own name is not PhxSkyDay, once")
    W = runpy.run_path(os.path.join(HERE, "words398.py"))
    X, P = W["X"], W["P"]
    NEWS = runpy.run_path(os.path.join(HERE, "lines398.py"))["NEWS"]
    U = json.load(open(os.path.join(HERE, "en_us398.json"), encoding="utf-8"))
    spell, phrases = U["spell"], [tuple(x) for x in U["phrases"]]
    patch = json.load(open(os.path.join(HERE, "page398.json"), encoding="utf-8"))
    # every line given is one the module says, in each of the seven, with no dash, no escaping and no other app's name
    for en, tr in list(X.items()) + list(P):
        if set(tr) != set(ORDER):
            raise SystemExit("a line lacks a language: " + en[:80])
        fixed = [piece.strip(" ,") for piece in en.split("{#}") if piece.strip(" ,")]
        if not all(json.dumps(f, ensure_ascii=False)[1:-1] in js for f in fixed):
            raise SystemExit("a line given here is one the module does not say: " + en[:80])
        for lang, v in tr.items():
            if '"' in v or "\\" in v or "\u2013" in v or "\u2014" in v or not v.strip():
                raise SystemExit("a %s line would need escaping, is empty or holds a dash: %s" % (lang, v[:80]))
            if OTHER.search(v) or any(a in v for a in ABSENT) or re.search("(?i)" + NAME, v):
                raise SystemExit("a %s line names something it must not: %s" % (lang, v[:80]))
            if en.count("{#}") != v.count("{#}"):
                raise SystemExit("a %s line changes the place for its number: %s" % (lang, v[:80]))
    for line in NEWS:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if OTHER.search(v) or any(a in v for a in ABSENT) or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    if sp not in ("\u00a0", "\u202f"):
        raise SystemExit("the French space before a colon was not found")

    # 1. the module, before the last </body>
    at = s.rfind("</body>")
    if at < 0:
        raise SystemExit("the page has no </body>")
    s = s[:at] + '<style id="phx-skyday-css">\n' + css + '</style>\n<script id="phx-skyday-js">\n' + js + "</script>\n" + s[at:]
    # 2. the time opens the sky while the panel is there, and the day colour guard leaves the panel alone
    for a, b in patch:
        rep(a, b)
    # 3. the words: the lists are changed from the last in the page to the first, so the places of the others hold
    L = lists(s)
    added, us_added = 0, 0
    for lang in sorted(L, key=lambda k: L[k][0], reverse=True):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        x = d.setdefault("x", {})
        if lang == US:
            for en in list(X) + [n["en"] for n in NEWS]:
                v = us_text(en, spell, phrases)
                if v != en and en not in x:
                    x[en] = v
                    us_added += 1
        else:
            fx = (lambda v: re.sub(r" ([:;?!])", sp + r"\1", v)) if lang == "fr" else (lambda v: v)
            for line in NEWS:
                if line["en"] in x:
                    raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
                x[line["en"]] = fx(line[lang])
            for en, tr in X.items():
                if en not in x:
                    x[en] = fx(tr[lang])
                    added += 1
            have = {pr[0] for pr in d.setdefault("p", [])}
            for en, tr in P:
                if en not in have:
                    d["p"].append([en, fx(tr[lang])])
                    added += 1
        s = s[:a] + dump(d) + s[b:]
    # 4. the version and What is new
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % re.escape(PREV), s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en),
        'var NEW=[' + ", ".join('["%s", "%s"]' % (VER, n["en"]) for n in NEWS) + ', ["%s", "%s"' % (PREV, prev_en))
    # the checks
    for line in NEWS:
        want = 1 + len(ORDER) + (1 if us_text(line["en"], spell, phrases) != line["en"] else 0)
        if s.count(line["en"]) != want:
            raise SystemExit("a %s line of What is new stands %d times, not %d" % (VER, s.count(line["en"]), want))
    L = lists(s)
    for lang in ORDER:
        x = L[lang][2]["x"]
        lack = [en for en in X if en not in x]
        if lack:
            raise SystemExit("the %s list lacks a line of the panel: %s" % (lang, lack[0][:80]))
        part = s[L[lang][0]:L[lang][1]]
        if re.search("(?i)" + NAME, part):
            raise SystemExit("the %s list names the owner" % lang)
    for a, b in patch:
        if s.count(b) != 1:
            raise SystemExit("a change to the page did not hold: " + b[:80])
    if s.count('<script id="phx-skyday-js">') != 1 or s.count("W.PhxSkyDay={") != 1 or s.count('<style id="phx-skyday-css">') != 1:
        raise SystemExit("the module did not go in whole, once")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s, added, us_added


def main(src, dst):
    s0 = open(src, encoding="utf-8").read()
    out, added, us_added = make(s0)
    open(dst, "w", encoding="utf-8").write(out)
    print("  the sky and the day: %d words in the seven lists, %d American lines" % (added, us_added))
    print("Phaistos %s: %d bytes (was %d): the time opens the sky and the day" % (VER, len(out.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

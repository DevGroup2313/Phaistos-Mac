"""Phaistos 3.95 (29 December 2026): the paid pages, as approved, with selling off.

The owner's words (28 December 2026): "I want you to also add the the different payable tiers inside of Phaistos for its premium
features such as the Vesta, Ingenia, and Memoria pages as well as the Adamas pages." Her answers: each page on its own, Plus (Vesta and
Memoria) or Pro (all four), "I want a combination of Option A and C"; once to keep or each month, "Both"; keys she signs, the stores
and a checkout, "I want all three built-in for me to choose from". Of the preview (29 December 2026): "I approve of the previews,
please build them into the app", and "I want to possibly do a redesign or restructure of the paid pages later".

What it does, each step checked or the pass stops:
  1. The paid pages module (phx-pages.js and phx-pages.css, beside this file) goes in before the page's last </body>, with the sheet
     it follows (pages395.json: selling false, so no page is closed for anyone) and the public keys that check a key's signature: the
     ones the page already trusts for the owner's permissions, their id and public key only (each id checked against its key here).
     No name, no password and no private key enters the module.
  2. Every line the module says is given in Phaistos's seven other languages (lines395.py), or is already in all seven lists with
     its translation; the same places for names and numbers in each; a French colon, semicolon, question mark or exclamation mark
     takes the page's own space before it. A line that American English would spell otherwise is added to the English (US) list.
  3. The version 3.95, and What is new: one line, in each of Phaistos's eight languages (NEWS, in lines395.py).

usage: python3 phaistos395.py <phaistos.html as released, 3.94> <phaistos.html, 3.95>
It reads nothing but the page it is given and the files beside it (phx-pages.js, phx-pages.css, pages395.json, lines395.py,
en_us395.json)."""
import base64, hashlib, json, os, re, runpy, sys

PREV, VER = "3.94", "3.95"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
US = "en-US"
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters the module or a list
PLACE = re.compile(r"\{[a-z]+\}")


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


def said(js):
    """every line the module passes to L(...), and the four pages' sentences"""
    out = []
    for m in re.finditer(r'\bL\(\s*"((?:[^"\\]|\\.)*)"', js):
        v = json.loads('"%s"' % m.group(1))
        if v not in out:
            out.append(v)
    lede = re.search(r"var LEDE = \{(.*?)\n  \};", js, re.S)
    if not lede:
        raise SystemExit("the module's four page sentences were not found")
    for m in re.finditer(r'^\s*(focus|memoria|folders|build): "((?:[^"\\]|\\.)*)"', lede.group(1), re.M):
        v = json.loads('"%s"' % m.group(2))
        if v not in out:
            out.append(v)
    return out


def owner_keys(s):
    """the public keys the page trusts for the owner's permissions: id and public key only, each id checked against its key"""
    w = s.find("],WITHDRAWN=")
    if w < 0 or s.count("],WITHDRAWN=") != 1:
        raise SystemExit("the owner's permissions module was not found once")
    k = s.rfind("KEYS=[", 0, w)
    if k < 0 or w - k > 4000:
        raise SystemExit("the owner's public keys were not found")
    arr = json.loads(s[k + 5:w + 1])
    out = []
    for o in arr:
        j = o["jwk"]
        pub = {"crv": j["crv"], "kty": j["kty"], "x": j["x"], "y": j["y"]}
        if pub["crv"] != "P-256" or pub["kty"] != "EC" or not all(re.fullmatch(r"[A-Za-z0-9_-]{43}", pub[c]) for c in ("x", "y")):
            raise SystemExit("an owner key is not a P-256 public key")
        kid = base64.urlsafe_b64encode(hashlib.sha256(json.dumps(pub, sort_keys=True, separators=(",", ":")).encode()).digest()).decode().rstrip("=")[:22]
        if kid != o["kid"]:
            raise SystemExit("an owner key's id does not match its key")
        out.append({"kid": kid, "jwk": pub})
    if not out:
        raise SystemExit("the page trusts no owner key")
    return out


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:100]))
        s = s.replace(a, b)
    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("this is not Phaistos " + PREV)
    if 'id="phx-pages-js"' in s or "window.PhxPages" in s:
        raise SystemExit("this page already carries the paid pages")
    js = open(os.path.join(HERE, "phx-pages.js"), encoding="utf-8").read()
    css = open(os.path.join(HERE, "phx-pages.css"), encoding="utf-8").read()
    sheet = json.load(open(os.path.join(HERE, "pages395.json"), encoding="utf-8"))
    sheet.pop("_about", None)
    W = runpy.run_path(os.path.join(HERE, "lines395.py"))
    LINES, NEWS = W["LINES"], W["NEWS"]
    U = json.load(open(os.path.join(HERE, "en_us395.json"), encoding="utf-8"))
    spell, phrases = U["spell"], [tuple(x) for x in U["phrases"]]
    # the module and its sheet
    if re.search(r"</script", js, re.I) or re.search(r"</style", css, re.I):
        raise SystemExit("the module would close its own tag")
    if js.count("__PHX_PAGES_SHEET__") != 1 or js.count("__PHX_PAGES_OWNER__") != 1:
        raise SystemExit("the module's two places for the sheet and the keys are not there once each")
    if sheet.get("selling") is not False:
        raise SystemExit("3.95 sells nothing: the sheet must say selling false")
    if set(sheet["prices"]) != {"one", "plus", "pro"} or any(set(v) != {"once", "month"} or not all(0 < x < 100000 for x in v.values()) for v in sheet["prices"].values()):
        raise SystemExit("the sheet's prices are not whole")
    if not re.fullmatch(r"[A-Z]{3}", sheet.get("currency", "")) or sheet.get("ways", {}).get("keys") is not True:
        raise SystemExit("the sheet's currency or ways to pay are not right")
    keys = owner_keys(s)
    js = js.replace("__PHX_PAGES_SHEET__", json.dumps(sheet, separators=(",", ":"))).replace("__PHX_PAGES_OWNER__", json.dumps(keys, separators=(",", ":")))
    for part in (js, css):
        if re.search("(?i)" + NAME, part) or re.search(r"(?i)ingenium", part) or "\u2013" in part or "\u2014" in part:
            raise SystemExit("the module names the owner or Ingenium, or holds a dash")
    # the lines: each said line is given here in the seven, or the seven lists already hold it
    L = lists(s)
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    if sp not in ("\u00a0", "\u202f"):
        raise SystemExit("the French space before a colon was not found")
    lines = said(js)
    todo = {}
    for e in lines:
        if e in LINES:
            v = LINES[e]
            if len(v) != len(ORDER):
                raise SystemExit("a line lacks a language: " + e[:80])
            todo[e] = v
        elif not all(e in L[lang][2]["x"] for lang in ORDER):
            raise SystemExit("a line the module says is in no list and not given here: " + e[:80])
    extra = [e for e in LINES if e not in lines]
    if extra:
        raise SystemExit("a line is given here that the module does not say: " + extra[0][:80])
    for e, vs in list(todo.items()):
        out = []
        for lang, v in zip(ORDER, vs):
            if '"' in v or "\\" in v or "\u2013" in v or "\u2014" in v or not v.strip():
                raise SystemExit("a %s line would need escaping, is empty or holds a dash: %s" % (lang, v[:80]))
            if sorted(PLACE.findall(v)) != sorted(PLACE.findall(e.split("|", 1)[-1])):
                raise SystemExit("a %s line changes the places for names and numbers: %s" % (lang, v[:80]))
            if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or re.search("(?i)" + NAME, v):
                raise SystemExit("a %s line names something it must not: %s" % (lang, v[:80]))
            if lang == "fr":
                v = re.sub(r" ([:;?!])", sp + r"\1", v)
            out.append(v)
        todo[e] = out
    # What is new
    EN = NEWS["en"]
    for lang in ["en"] + ORDER:
        v = NEWS[lang]
        if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v:
            raise SystemExit("a line of What is new would need escaping, or holds a dash: " + lang)
        if re.search(r"(?i)ingenium", v) or any(a in v for a in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
            raise SystemExit("a line of What is new names something it must not: " + lang)
    news = {lang: (re.sub(r" ([:;?!])", sp + r"\1", NEWS[lang]) if lang == "fr" else NEWS[lang]) for lang in ORDER}
    # 1. the module, before the last </body>
    at = s.rfind("</body>")
    if at < 0:
        raise SystemExit("the page has no </body>")
    s = s[:at] + '<style id="phx-pages-css">\n' + css + '</style>\n<script id="phx-pages-js">\n' + js + "</script>\n" + s[at:]
    # 2. the seven lists take the lines and What is new, the last first so that the places of the others hold; then English (US)
    L = lists(s)
    for lang in reversed(ORDER + [US]):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        if lang == US:
            for e in list(todo) + [EN]:
                k = e.split("|", 1)[-1] if e.startswith(("state|", "make|")) else e
                v = us_text(k, spell, phrases)
                if v != k:
                    d["x"][k] = v
        else:
            i = ORDER.index(lang)
            for e, vs in todo.items():
                if e in d["x"] and d["x"][e] != vs[i]:
                    raise SystemExit("a %s line already stands in the %s list with other words" % (VER, lang))
                d["x"][e] = vs[i]
            if EN in d["x"]:
                raise SystemExit("the %s line of What is new is already in the %s list" % (VER, lang))
            d["x"][EN] = news[lang]
        s = s[:a] + dump(d) + s[b:]
    # 3. the version and What is new
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % PREV, s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en), 'var NEW=[["%s", "%s"], ["%s", "%s"' % (VER, EN, PREV, prev_en))
    # the checks
    if s.count(EN) != 1 + len(ORDER):
        raise SystemExit("the %s line of What is new stands %d times" % (VER, s.count(EN)))
    L = lists(s)
    for lang in ORDER:
        x = L[lang][2]["x"]
        missing = [e for e in lines if e not in x]
        if missing:
            raise SystemExit("the %s list lacks a line the module says: %s" % (lang, missing[0][:80]))
        if re.search(r"(?i)ingenium", s[L[lang][0]:L[lang][1]]) or re.search("(?i)" + NAME, s[L[lang][0]:L[lang][1]]):
            raise SystemExit("the %s list names Ingenium or the owner" % lang)
    m = re.search(r'<script id="phx-pages-js">\n(.*?)</script>\n', s, re.S)
    if not m or "__PHX_PAGES_" in m.group(1) or '"selling":false' not in m.group(1):
        raise SystemExit("the module did not go in whole, with selling off")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s, len(todo), keys


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out, n, keys = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("  the paid pages: %d new lines in seven languages; %d public keys of the owner (ids %s)" % (n, len(keys), ", ".join(k["kid"] for k in keys)))
    print("Phaistos %s: %d bytes (was %d): the paid pages, selling off" % (VER, len(out.encode("utf-8")), len(s.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

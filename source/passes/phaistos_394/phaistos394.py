"""Phaistos 3.94 (28 December 2026): English (UK) and English (US) in the language list.

The owner's words (28 December 2026): "British English and American English in every app's language chooser".

What it does, each step checked or the pass stops:
  1. The language list (LANGS, in the page's language script) names English English (UK), British English, and takes English (US),
     American English, second. English (UK) is still the language of a device set to English until a person chooses another, so
     Phaistos never changes by itself.
  2. The page's language script: lang() answers "en" for both Englishes, so every part of Phaistos that writes or reads English
     works as it did; code() answers which English is chosen. In English (US) a time stays as Phaistos writes it; a date in figures
     surely written in the British order ("28/12/2026, 19:05:33", "05/12/2026": a day past 12, a nought before a single figure, or a
     time after it) is written in the American order ("12/28/2026, 7:05:33 PM", "12/5/2026"), and a date that could be read either
     way (10/11/2026) is left as it is; no line is recorded as missing, since English (US) leaves every line it does not change as
     Phaistos writes it.
  3. The language key on the top bar, its list, the list on the doors and the one in Settings show which English is set, the flag
     of the United States for English (US) (from en_us394.json, drawn as the other flags are); nine rows stay in one column, as the
     list she approved; in English (US), as in English (UK), the other rows name their language in English below its own name.
  4. A word list of its own for English (US) (ing-lang-en-US): the lines, the lines with parts inside and the lines with changing
     parts that Phaistos's seven word lists know, each written in American English with en_us394.json, Phaistos's own copy of the
     spellings that differ (whole words only), of the few words the United States says otherwise ("period" for "full stop", "check"
     for "tick", read first) and of the American forms of a date (the month first). Only the lines that change are kept, with the
     lines with changing parts that write a date. A quotation, an address and the place kept for a name or a number keep their
     words; a word of a file's name, an address or code keeps its spelling, and so does a word in capitals. So, as in every other
     language, only Phaistos's own lines change: what a person writes, a model's reply, a file's name and code are never read.
  5. The version 3.94, and What is new: one line, in each of Phaistos's eight languages (words394.json).

usage: python3 phaistos394.py <phaistos.html as released, 3.93> <phaistos.html, 3.94>
It reads nothing but the page it is given, and en_us394.json and words394.json beside it."""
import json, os, re, sys

PREV, VER = "3.93", "3.94"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
US = "en-US"
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]


def lists(s):
    """each word list: (where its JSON starts, where it ends, its lines)"""
    out = {}
    for lang in ORDER:
        tag = '<script type="application/json" id="ing-lang-%s">' % lang
        if s.count(tag) != 1:
            raise SystemExit("the %s word list stands %d times, not once" % (lang, s.count(tag)))
        a = s.index(tag) + len(tag)
        b = s.index("</script>", a)
        out[lang] = (a, b, json.loads(s[a:b]))
    if [out[l][0] for l in ORDER] != sorted(out[l][0] for l in ORDER):
        raise SystemExit("the word lists do not stand in their order")
    return out


def dump(d):
    # as the lists are written: no space, the letters as they are, and nothing that could close the script
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\u0021--")


# ---- American English, as Phaistos writes it: a line of Phaistos in American spelling (step 4) ----
_US_WORD = re.compile(r"[A-Za-z]+")
_US_KEEP = re.compile(r"\u201c[^\u201d]*\u201d|\"[^\"\n]*\"|https?://\S+|\{[^{}]*\}")


def _us_part(s, spell, phrases):
    for a, b in phrases:
        s = re.sub(r"(?<![A-Za-z])%s(?![A-Za-z])" % re.escape(a), lambda m, b=b: b, s)

    def one(m):
        w, a, b = m.group(0), m.start(), m.end()
        before, after = (s[a - 1] if a else ""), (s[b] if b < len(s) else "")
        # a word of a file's name, an address or code keeps its spelling (colour.css, LICENCE, user_colour, #grey)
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
    """a line in American English; a quotation, an address and a placeholder keep their words as written"""
    out, last = [], 0
    for m in _US_KEEP.finditer(t):
        out.append(_us_part(t[last:m.start()], spell, phrases))
        out.append(m.group(0))
        last = m.end()
    out.append(_us_part(t[last:], spell, phrases))
    return "".join(out)


def us_list(U, L):
    """the English (US) word list, from the lines Phaistos's seven word lists know"""
    spell, phrases = U["spell"], [tuple(x) for x in U["phrases"]]
    xs, gs, ps = {}, {}, {}
    for lang in ORDER:
        d = L[lang][2]
        for k in d.get("x") or {}:
            xs.setdefault(k, 1)
        for k in d.get("g") or {}:
            gs.setdefault(k, 1)
        for pr in d.get("p") or []:
            ps.setdefault(pr[0], 1)
    x, g, p = {}, {}, []
    for k in xs:
        k = k.split("|", 1)[1] if k.startswith(("page|", "key|")) else k
        v = us_text(k, spell, phrases)
        if v != k:
            x.setdefault(k, v)
    for k in gs:
        v = us_text(k, spell, phrases)
        if v != k:
            g[k] = v
    for k in ps:
        v = us_text(k, spell, phrases)
        if v != k or "{d" in k:
            p.append([k, v])
    return {"us": 1, "x": x, "g": g, "p": p, "dates": U["dates"]}


# ---- the page's language script, its language key and lists (steps 1 to 3) ----
GBUS = ('var GBDT = /^(\\d{1,2})\\/(\\d{1,2})\\/(\\d{4})(?:,?\\s(\\d{1,2}):(\\d{2})(?::(\\d{2}))?)?$/;\n'
        '  function gbus(v) {\n'
        '    var m = GBDT.exec(v); if (!m || !DATA || !DATA.us) return null;\n'
        '    var d = +m[1], mo = +m[2];\n'
        '    if (mo < 1 || mo > 12 || d < 1 || d > 31) return null;\n'
        '    if (!(d > 12 || /^0\\d$/.test(m[1]) || /^0\\d$/.test(m[2]) || m[4] != null)) return null;\n'
        '    var out = mo + "/" + d + "/" + m[3];\n'
        '    if (m[4] != null) { var h = +m[4]; if (h > 23) return null; out += ", " + ((h % 12) || 12) + ":" + m[5] + (m[6] ? ":" + m[6] : "") + " " + (h < 12 ? "AM" : "PM"); }\n'
        '    return out;\n'
        '  }\n'
        '  function usdt(v) {')
LC = 'function lc(){try{return L.code?L.code():L.lang();}catch(e){return "en";}}\n'


def edits(flag):
    """(what the page holds once, what it holds after), in the order they are made"""
    E = [
        # 1. the list
        ('var LANGS = [{"c":"en","n":"English","e":"English","l":"en-GB","h":"en"},',
         'var LANGS = [{"c":"en","n":"English (UK)","e":"British English","l":"en-GB","h":"en"},'
         '{"c":"en-US","n":"English (US)","e":"American English","l":"en-US","h":"en-US"},'),
        # 2. the language script
        ("function known(c) { for (var i = 0; i < LANGS.length; i++) if (LANGS[i].c === c) return LANGS[i]; return null; }\n",
         "function known(c) { for (var i = 0; i < LANGS.length; i++) if (LANGS[i].c === c) return LANGS[i]; return null; }\n"
         '  function base(c) { return String(c || "en").split("-")[0]; }\n'),
        ("  function time(v) {\n", "  function time(v) {\n    if (DATA && DATA.us) return v;\n"),
        ("function usdt(v) {", GBUS),
        ("if (r == null) { var ud = usdt(k); if (ud != null) r = ud; }",
         "if (r == null) { var ud = usdt(k); if (ud != null) r = ud; }\n    if (r == null && DATA && DATA.us) { var gb = gbus(k); if (gb != null) r = gb; }"),
        ("var k = norm(s); if (!k || !/[A-Za-z]{2}/.test(k)) return null;",
         "var k = norm(s); if (!k) return null;\n    if (!/[A-Za-z]{2}/.test(k)) return DATA.us ? appOut(gbus(k)) : null;"),
        ("if (r == null) MISS[k] = (MISS[k] || 0) + 1;", "if (r == null && !DATA.us) MISS[k] = (MISS[k] || 0) + 1;"),
        ("if (to == null && T.texts > 1) MISS[", "if (to == null && T.texts > 1 && !DATA.us) MISS["),
        ("    lang: function () { return CUR; },\n", "    lang: function () { return base(CUR); },\n    code: function () { return CUR; },\n"),
        # 3. the language key and its list
        ("var F={\n  en:'", "var F={\n  \"en-US\":'" + flag + "',\n  en:'"),
        ('function info(c){return L.info(c)||{c:c,n:c,e:c,h:c};}\nfunction setFlag(',
         'function info(c){return L.info(c)||{c:c,n:c,e:c,h:c};}\n' + LC + 'function setFlag('),
        ("function flagKey(k){var c=L.lang();", "function flagKey(k){var c=lc();"),
        ('if(!k)return;var o=info(L.lang()),said=T("Language")+": "+o.n;flagKey(k);',
         'if(!k)return;var o=info(lc()),said=T("Language")+": "+o.n;flagKey(k);'),
        ('if(cur==="en")return e===o.n?"":e;', 'if(/^en(-|$)/.test(cur))return e===o.n?"":e;'),
        ("function rows(){var cur=L.lang(),list=L.langs(),cols=list.length>8?2:1;", "function rows(){var cur=lc(),list=L.langs(),cols=list.length>9?2:1;"),
        ("function subs(){var cur=L.lang(),ci=info(cur);", "function subs(){var cur=lc(),ci=info(cur);"),
        ("function choose(c){var was=L.lang();", "function choose(c){var was=lc();"),
        # the doors' list
        ('function dress(k){var o=info(L.lang()),said=T("Language")+": "+o.n;',
         'function dress(k){var o=info(L.code?L.code():L.lang()),said=T("Language")+": "+o.n;'),
        # Settings's list
        ('s.value=L.lang();\n  s.addEventListener("change",function(){var v=s.value;if(v===L.lang())return;L.set(v);',
         's.value=L.code?L.code():L.lang();\n  s.addEventListener("change",function(){var v=s.value;if(v===(L.code?L.code():L.lang()))return;L.set(v);'),
        ("function sync(){ALL.forEach(function(s){if(s.value!==L.lang()){s.value=L.lang();",
         "function sync(){var cc=L.code?L.code():L.lang();ALL.forEach(function(s){if(s.value!==cc){s.value=cc;"),
    ]
    return E


def news(s):
    i = s.find("var NEW=[[")
    j = s.find("]];", i)
    if i < 0 or j < 0:
        raise SystemExit("the page's What is new was not found")
    return [json.loads('"%s"' % x) for x in re.findall(r'\["\d+\.\d+", "((?:[^"\\]|\\.)*)"', s[i:j])]


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:100]))
        s = s.replace(a, b)
    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("this is not Phaistos " + PREV)
    if 'id="ing-lang-%s"' % US in s or '"c":"en-US"' in s:
        raise SystemExit("this page already offers English (US)")
    U = json.load(open(os.path.join(HERE, "en_us394.json"), encoding="utf-8"))
    W = json.load(open(os.path.join(HERE, "words394.json"), encoding="utf-8"))
    EN = W["en"]
    if not (U.get("spell") and U.get("phrases") and U.get("dates", {}).get("forms", {}).get("dmy") == "{M} {D}, {Y}"):
        raise SystemExit("en_us394.json is not whole")
    if not re.fullmatch(r'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 60 40">[^\']+</svg>', U.get("flag") or ""):
        raise SystemExit("the flag in en_us394.json is not a picture the key can hold")
    for lang in ["en"] + ORDER:
        lines = W[lang]
        if len(lines) != len(EN) or any('"' in x or "\\" in x or "\u2014" in x or "\u2013" in x for x in lines):
            raise SystemExit("a line would need escaping, or is missing, or holds a dash: " + lang)
        if any(re.search(r"(?i)ingenium", x) or any(a in x for a in ABSENT) or "Clavis" in x for x in lines):
            raise SystemExit("a line names Ingenium, Clavis or a thing Phaistos does not carry: " + lang)
    # 1 to 3. the list, the language script, the key and the lists
    for a, b in edits(U["flag"]):
        rep(a, b)
    # 5. the seven word lists take the line of What is new, the last first so that the places of the others hold
    L = lists(s)
    for lang in reversed(ORDER):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        for e, v in zip(EN, W[lang]):
            if e in d["x"]:
                raise SystemExit("a %s line is already in the %s list" % (VER, lang))
            d["x"][e] = v
        s = s[:a] + dump(d) + s[b:]
    # 4. English (US), from the lines the seven know, set after the last of them
    L = lists(s)
    us = us_list(U, L)
    end = L[ORDER[-1]][1] + len("</script>")
    if s[L[ORDER[-1]][1]:end] != "</script>":
        raise SystemExit("the last word list does not end where it should")
    s = s[:end] + '\n<script type="application/json" id="ing-lang-%s">' % US + dump(us) + "</script>" + s[end:]
    # the version and What is new
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % PREV, s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en), 'var NEW=[' + "".join('["%s", "%s"], ' % (VER, e) for e in EN) + '["%s", "%s"' % (PREV, prev_en))
    # the checks
    for e in EN:
        n_us = 1 if e in us["x"] else 0
        if s.count(e) != 1 + len(ORDER) + n_us:
            raise SystemExit("a %s line stands %d times" % (VER, s.count(e)))
    L = lists(s)
    every_news = news(s)
    for lang in ORDER:
        unread = [e for e in every_news if e not in L[lang][2]["x"]]
        if unread:
            raise SystemExit("the %s list lacks %d lines of What is new: %s" % (lang, len(unread), unread[0][:80]))
        if re.search(r"(?i)ingenium", s[L[lang][0]:L[lang][1]]):
            raise SystemExit("the %s list names Ingenium" % lang)
    tag = '<script type="application/json" id="ing-lang-%s">' % US
    if s.count(tag) != 1:
        raise SystemExit("the English (US) list stands %d times" % s.count(tag))
    a = s.index(tag) + len(tag)
    b = s.index("</script>", a)
    back = json.loads(s[a:b])
    if back != us or dump(back) != s[a:b]:
        raise SystemExit("the English (US) list does not read back as it was made")
    body = s[a:b]
    if re.search(r"(?i)ingenium", body) or "\u2013" in body or "\u2014" in body:
        raise SystemExit("the English (US) list names Ingenium, or holds a dash")
    keep = re.compile(r"\u201c[^\u201d]*\u201d|\"[^\"\n]*\"|https?://\S+|\{[^{}]*\}")
    for k, v in list(us["x"].items()) + list(us["g"].items()) + [tuple(e) for e in us["p"]]:
        if keep.findall(k) != keep.findall(v):
            raise SystemExit("a line's quotations, addresses or places for names and numbers changed: " + k[:80])
    m = re.search(r"var LANGS = (\[[^\n]*?\]);\n", s)
    langs = json.loads(m.group(1)) if m else []
    if [o["c"] for o in langs] != ["en", US] + ORDER or langs[0]["n"] != "English (UK)" or langs[1]["n"] != "English (US)":
        raise SystemExit("the language list is not English (UK), English (US) and the seven")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s, us


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out, us = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("  English (US): %d lines whole, %d with parts inside, %d with changing parts (%d of them a date)"
          % (len(us["x"]), len(us["g"]), len(us["p"]), sum(1 for k, v in us["p"] if "{d" in k)))
    print("Phaistos %s: %d bytes (was %d): English (UK) and English (US) in its language list" % (VER, len(out.encode("utf-8")), len(s.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

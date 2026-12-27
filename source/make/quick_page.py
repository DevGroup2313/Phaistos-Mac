"""A quick page for looking at a change (never shipped): the last full build of Phaistos with its design sheet, its runtime, its 3D tripod
and its pool (3.15) taken again from the sources, as make_phaistos.py writes them (the design sheet's notes left out and its night made navy;
the runtime's logo, words, emblems and gold carried over from the build). Seconds, where a full build takes nine minutes.

    python3 quick_page.py <built phaistos.html> <out.html>"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_phaistos as MP  # noqa: E402  (its main() does not run on import)


def block(s, tag, ident):
    a = s.index('<%s id="%s">' % (tag, ident))
    b = s.index("</%s>" % tag, a)
    return a + len('<%s id="%s">' % (tag, ident)), b


def main():
    src, out = sys.argv[1], sys.argv[2]
    s = open(src, encoding="utf-8").read()
    # the runtime: the built one's carried values, the source's code
    a, b = block(s, "script", "phaistos-run")
    built = s[a:b]
    i = built.index("var LOGO = ")
    dec = json.JSONDecoder()
    vals = {}
    pos = i + len("var LOGO = ")
    for name in ("LOGO", "WORD", "LEDE", "EMB", "GOLD"):
        if name != "LOGO":
            pos = built.index(name + " = ", pos) + len(name + " = ")
        v, end = dec.raw_decode(built, pos)
        vals[name] = v
        pos = end
    run = open(os.path.join(HERE, "runtime.js"), encoding="utf-8").read()
    run = (run.replace("/*PHX_LOGO*/null", json.dumps(vals["LOGO"])).replace('/*PHX_WORD*/""', json.dumps(vals["WORD"]))
           .replace('/*PHX_LEDE*/""', json.dumps(vals["LEDE"])).replace("/*PHX_EMB*/null", json.dumps(vals["EMB"], separators=(",", ":")))
           .replace("/*PHX_GOLD*/null", json.dumps(vals["GOLD"], separators=(",", ":"))))
    s = s[:a] + run.replace("</script", "<\\/script") + s[b:]
    # the design sheet, as the builder writes it
    nocom = lambda c: re.sub(r"/\*(?!PHX_)[\s\S]*?\*/", "", c)
    design = MP.blush_day(MP.blush_night(MP.navy_deep(MP.navy_night(nocom(open(os.path.join(HERE, "design.css"), encoding="utf-8").read())))))
    a, b = block(s, "style", "phaistos-design")
    s = s[:a] + design + s[b:]
    # the tripod and the sky
    a, b = block(s, "script", "phaistos-tripod")
    s = s[:a] + open(os.path.join(HERE, "tripod3d.js"), encoding="utf-8").read().replace("</script", "<\\/script") + s[b:]
    a, b = block(s, "script", "phaistos-sky")
    # 3.15: the heads are the pool (pool.js) over the land's heights, as make_phaistos.py lays them (the notes left out)
    import base64
    hraw = open(os.path.join(HERE, "renders", "land", "heights.webp"), "rb").read()
    skyjs = re.sub(r"/\*.*?\*/", "", open(os.path.join(HERE, "pool.js"), encoding="utf-8").read(), flags=re.S)
    skyjs = "window.PHX_HEIGHTS=" + json.dumps("data:image/webp;base64," + base64.b64encode(hraw).decode("ascii")) + ";\n" + skyjs
    skyjs = "window.PHX_POOL_STILLS=" + json.dumps(MP.pool_stills(), separators=(",", ":")) + ";\n" + skyjs   # 3.16
    s = s[:a] + skyjs.replace("</script", "<\\/script") + s[b:]
    open(out, "w", encoding="utf-8").write(s)
    print("quick page:", out, len(s))


if __name__ == "__main__":
    main()

# PHAISTOS | Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.
"""Phaistos Full: the Full edition's page, made from the Master edition's page (Phaistos 4.13, 31 December 2026).

The owner's words (30 December 2026): "Phaistos's Full and Master editions built and downloadable"; and "I have no idea what the
Full and Master edition of the Phaistos app looks like". The Master edition is the owner's own Phaistos: it keeps its Author Studio
and Selling these pages. Phaistos Full is the same page without them, for the people she gives Phaistos to:
  1. the Author Studio (its style phx-au-css and its script phx-au-js, which also puts its key in the top bar) is taken out whole;
  2. the edition's mark (window.PHX_EDITION and the phaistos-edition meta) says "full", so Selling these pages does not show;
  3. What is new keeps every line but those that speak of the Master edition's own parts (the Author Studio, Selling these pages,
     an owner key, seeing Phaistos as a buyer).
Each repository keeps its own copy of this file; each build makes Phaistos Full from its own phaistos.html, after the build's stamp.
    python3 make_full.py <phaistos.html, the Master edition> <phaistos.html, Phaistos Full>"""
import hashlib, json, re, sys

MASTER_ONLY = re.compile(r"Author Studio|Selling these pages|owner key|as a buyer")


def make(s):
    def once(a, what):
        if s.count(a) != 1:
            raise SystemExit("make_full: %s found %d times, not once" % (what, s.count(a)))
    if '<meta name="phaistos-build" content="' not in s[:400000]:
        raise SystemExit("make_full: this is not a Phaistos page")
    once('window.PHX_EDITION="master";', "the Master edition's mark")
    once('<meta name="phaistos-edition" content="master">', "the Master edition's meta")
    once('<style id="phx-au-css">', "the Author Studio's style")
    once('<script id="phx-au-js">', "the Author Studio's script")
    # 1. the Author Studio, whole: its style, then its script, as Phaistos 3.90 wrote them before the page's last </body>
    a = s.index('<style id="phx-au-css">')
    j = s.index('<script id="phx-au-js">')
    b = s.index("</script>", j) + len("</script>")
    if s[b:b + 1] == "\n":
        b += 1
    between = s[s.index("</style>", a) + len("</style>"):j]
    if between.strip():
        raise SystemExit("make_full: something stands between the Author Studio's style and its script")
    s = s[:a] + s[b:]
    # 2. the edition's mark
    s = s.replace('window.PHX_EDITION="master";', 'window.PHX_EDITION="full";', 1)
    s = s.replace('<meta name="phaistos-edition" content="master">', '<meta name="phaistos-edition" content="full">', 1)
    # 3. What is new, without the lines about the Master edition's own parts
    i = s.index("var NEW=[") + len("var NEW=")
    k = s.index("]];", i) + 2
    news = json.loads(s[i:k])
    kept = [n for n in news if not MASTER_ONLY.search(n[1])]
    s = s[:i] + "[" + ", ".join("[" + ", ".join(json.dumps(x, ensure_ascii=False) for x in n) + "]" for n in kept) + "]" + s[k:]
    for gone in ("phx-au-js", "phx-au-css", 'PHX_EDITION="master"'):
        if gone in s:
            raise SystemExit("make_full: still in the page: " + gone)
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("make_full: the page is not whole")
    return s, len(news) - len(kept)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src = open(sys.argv[1], encoding="utf-8").read()
    out, dropped = make(src)
    open(sys.argv[2], "w", encoding="utf-8").write(out)
    print("Phaistos Full: %d bytes (the Master edition's page: %d); the Author Studio taken out; %d lines of What is new about the Master "
          "edition's own parts left out; its fingerprint (SHA-256) %s" % (len(out.encode("utf-8")), len(src.encode("utf-8")), dropped,
                                                                         hashlib.sha256(out.encode("utf-8")).hexdigest()))

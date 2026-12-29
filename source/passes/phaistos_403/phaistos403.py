"""Phaistos 4.03 (29 December 2026): the Quiet Screen's real sky, and the Day sky choice.

Her words (29 December 2026): "the clouds are ugly and look fake"; and before (14 December 2026): "All of the clouds looks fake and not
cloud-like at all. I want real proper clouds that move about on the sky". From the preview she chose the app's own sky colours by Day,
then: "I want both options built in as choices for me to choose from at my leisure".

The Quiet Screen's sky becomes a real photograph of fair-weather cumulus (Kloofendal 48d Partly Cloudy, Pure Sky, by Poly Haven, CC0),
all round the horizon: by Day its clouds as photographed, its clear sky in Phaistos's own sky colours (the look's hue, with the
photograph's light and shade) or in the photograph's true colours, as she chooses in the screen's panel (Sky, Day sky); by Night the
same clouds in the look's moonlit colours, in front of the moon, hiding the stars behind them; drifting slowly; showers and rain still
lay the overcast sheet over it. Phaistos's own copy: the picture has no pixel in purple's hues (sky/no_purple_sky.py), and the screen's
drawing keeps every colour of its sky out of them (noPurpleQ), in all four looks. This pass:
  1. sky/patch_qs52_sky.py on the page (the shader, the stars' shader, the picture, the panel's Day sky), with sky/sky8192.webp.
  2. Phaistos's own sky colours by Day and the purple guard (below).
  3. The panel's Day sky words in Phaistos's eight languages.
  4. The version 4.03, and What is new: one line, in each of Phaistos's eight languages (lines403.py).

usage: python3 phaistos403.py <phaistos.html as released, 4.02> <phaistos.html, 4.03>
It reads nothing but the page it is given and the files beside it."""
import json, os, re, runpy, shutil, subprocess, sys, tempfile

PREV, VER = "4.02", "4.03"
HERE = os.path.dirname(os.path.abspath(__file__))
SKY = os.path.join(HERE, "sky")
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
NAME = "yan" + "nie"   # the owner's name never enters a list
# the panel's Day sky, in each language: its label, the app's colours, the photograph's true colours
DS = {"en": ("Showers", "Rain", "Day sky", "App colours", "True colours"),
      "fr": ("Averses", "Pluie", "Ciel de jour", "Couleurs de l’app", "Couleurs réelles"),
      "ht": ("Ti lapli", "Lapli", "Syèl lajounen", "Koulè app la", "Vrè koulè yo"),
      "es": ("Chubascos", "Lluvia", "Cielo de día", "Colores de la app", "Colores reales"),
      "pt": ("Pancadas de chuva", "Chuva", "Céu de dia", "Cores do app", "Cores reais"),
      "it": ("Rovesci", "Pioggia", "Cielo di giorno", "Colori dell’app", "Colori reali"),
      "nl": ("Buien", "Regen", "Lucht overdag", "Kleuren van de app", "Echte kleuren"),
      "de": ("Schauer", "Regen", "Himmel am Tag", "Farben der App", "Echte Farben")}
# Phaistos's purple guard for its sky: the hues 226 to 336 moved a little past the nearest edge of purple's (222, a blue; 342, a rose),
# so that the screen's final dithering cannot carry a near-grey back over the line
GUARD = ('"vec3 noPurpleQ(vec3 c){float mx=max(c.r,max(c.g,c.b)),mn=min(c.r,min(c.g,c.b)),ch=mx-mn;if(ch<0.006)return c;float h;",\n'
         '"  if(mx==c.r)h=mod((c.g-c.b)/ch,6.0);else if(mx==c.g)h=(c.b-c.r)/ch+2.0;else h=(c.r-c.g)/ch+4.0;h*=60.0;",\n'
         '"  if(h<226.0||h>336.0)return c;if(h<281.0)return vec3(mn,mn+ch*0.30,mx);return vec3(mx,mn,mn+ch*0.30);}",\n')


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
    names0 = len(re.findall(r"(?i)ingenium", s0))
    tmp = tempfile.mkdtemp(prefix="phx403-")
    try:
        p = os.path.join(tmp, "page.html")
        shutil.copyfile(src, p)
        r = subprocess.run([sys.executable, "-I", os.path.join(SKY, "patch_qs52_sky.py"), p, os.path.join(SKY, "sky8192.webp"),
                            os.path.join(SKY, "sky8192.json")], capture_output=True, text=True)
        if r.returncode != 0:
            raise SystemExit("the sky's patch stopped: " + (r.stderr or r.stdout).strip()[-300:])
        print("  " + r.stdout.strip())
        s = open(p, encoding="utf-8").read()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    def rep(old, new):
        nonlocal s
        if s.count(old) != 1:
            raise SystemExit("expected once, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    # 2. Phaistos's own sky colours by Day: the look's own hue, with the photograph's light and shade (its blue never mixed with the
    #    look's colours, which could pass through purple); and the purple guard on every colour the photograph gives
    rep('''"vec3 photo(float az,float up){return texture2D(tC,skyUV(az,up)).rgb*uSkp.w;}",''',
        '''"vec3 photo(float az,float up){return texture2D(tC,skyUV(az,up)).rgb*uSkp.w;}",\n''' + GUARD.rstrip("\n"))
    rep('''"  vec3 sk=mix(p,c,0.62*k),cl=mix(p,vec3(dot(p,vec3(0.299,0.587,0.114))),0.25*k)*(1.0+0.05*k);return mix(sk,cl,m);}",''',
        '''"  float lp=dot(p,vec3(0.2126,0.7152,0.0722)),lc=max(dot(c,vec3(0.2126,0.7152,0.0722)),0.05);",
"  vec3 sk=mix(p,c*(1.0+0.38*(lp-lc)/lc),k),cl=mix(p,vec3(dot(p,vec3(0.299,0.587,0.114))),0.25*k)*(1.0+0.05*k);return noPurpleQ(mix(sk,cl,m));}",''')
    rep('''col*=1.0+0.55*exp(-dm*3.0)*uCm.w;return mix(c,col,m*0.94);}",''', '''col*=1.0+0.55*exp(-dm*3.0)*uCm.w;return noPurpleQ(mix(c,col,m*0.94));}",''')
    rep('''"  return mix(c,dc,dk*smoothstep(0.004,0.05,w.y));}",''', '''"  return noPurpleQ(mix(c,dc,dk*smoothstep(0.004,0.05,w.y)));}",''')
    # 3. the panel's Day sky words, beside the weather's in each language
    for lang, (sh, rn, a, b, c) in DS.items():
        rep('"showers":"%s","rain":"%s"' % (sh, rn), '"showers":"%s","rain":"%s","skyDayL":"%s","skyApp":"%s","skyTrue":"%s"' % (sh, rn, a, b, c))
    # 4. What is new and the version
    news = runpy.run_path(os.path.join(HERE, "lines403.py"))["NEWS"]
    fr_sp = re.search(r"mégaoctets(\s):", s)
    sp = fr_sp.group(1) if fr_sp else "\u00a0"
    for line in news:
        for lang in ["en"] + ORDER:
            v = line[lang]
            if '"' in v or "\\" in v or "\u2014" in v or "\u2013" in v or not v.strip():
                raise SystemExit("a line of What is new would need escaping, is empty or holds a dash: " + lang)
            if re.search(r"(?i)ingenium", v) or any(x in v for x in ABSENT) or "Clavis" in v or re.search("(?i)" + NAME, v):
                raise SystemExit("a line of What is new names something it must not: " + lang)
    L = lists(s)
    for lang in reversed(ORDER):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        fx = (lambda v: re.sub(r" ([:;?!])", sp + r"\1", v)) if lang == "fr" else (lambda v: v)
        for line in news:
            if line["en"] in d["x"]:
                raise SystemExit("a %s line of What is new is already in the %s list" % (VER, lang))
            d["x"][line["en"]] = fx(line[lang])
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
    for need in ("function landRing()", "function spotsBuild()", "var SPOTS = ", 'id="qsc-sky-data"', "vec3 noPurpleQ(", '"skyTrue":"Echte Farben"'):
        if s.count(need) < 1:
            raise SystemExit("a part is not whole in the page: " + need)
    if len(re.findall(r"(?i)ingenium", s)) != names0:
        raise SystemExit("the pass would add a name Phaistos must not carry")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    open(dst, "w", encoding="utf-8").write(s)
    print("Phaistos %s: %d bytes (was %d): the Quiet Screen's real sky" % (VER, len(s.encode("utf-8")), len(s0.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

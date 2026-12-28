"""Phaistos 3.93 (28 December 2026): more of Phaistos in your language. Ingenia's folders (the drawer, each folder's notes and
timeline, and what Ingenia says as it makes folders and brings their notes up to date), Schedae's filters and the headings of its
days, the names of its papers, the headings of the chat lists, the Engine card and its keys, Memoria's plates, some keys of the
browser and the names of the rows in Display; and every line of What is new, from 3.92 back to the first version, in the seven
languages.

The owner's words (22 December 2026): "I want the apps to be fully translated, right now only some parts are translated to the 3
current languages, I want you to expand and deepen that please." And (23 December 2026): "Sure, for full parity and accessibility
let's also translate all of the "What's new" in the other languages as well."

What it does, each step checked or the pass stops:
  1. The seven word lists (French, Haitian Creole, Spanish, Portuguese, Italian, Dutch and German) take the lines of words393.json,
     Phaistos's own copy of them, kept in this folder: 394 lines whole (147 of them the lines of What is new that still read in
     English, from 3.92 back to the first version), 3 lines with parts set inside them and 121 lines with changing parts (a name,
     a number, a date). A line a list already holds keeps its translation there; nothing else in a list changes, and each list
     must read back exactly as it stands before anything is added. The new lines with changing parts come after the list's own,
     so the first that fits a line is still the one read.
  2. The lines were made by Phaistos's own rules for its word lists (make/make_phaistos.py, put_languages): each in Phaistos's
     words, as the page looks it up (the page reads each line through its own SAY before it looks for it: runtime.js); a line that
     names a thing Phaistos does not carry, still names the app it was first made from in any letters (a file's name, an address),
     names Clavis outside Phaistos's own What is new, or speaks of a purple thing is left out. One change to that last rule:
     Phaistos's own papers keep their names in every language (Lavender and Amethyst, Wisteria and Aubergine, Hydrangea and
     Twilight, Orchid and Mulberry, the papers of 30 November 2026, 3.9), and so do the lines of its own What is new. The pass
     checks these rules again on every line it adds.
  3. The version 3.93, and What is new: three lines, in each of Phaistos's eight languages.

usage: python3 phaistos393.py <phaistos.html as released, 3.92> <phaistos.html, 3.93>
It reads nothing but the page it is given and words393.json beside it."""
import json, os, re, sys

PREV, VER = "3.92", "3.93"
HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
NB = "\u00a0"   # French sets this space before a colon, as the page's French lines do

EN = [
    "Ingenia's folders now read in your language: the drawer, each folder's notes and timeline, and what Ingenia says as it makes "
    "folders and brings their notes up to date.",
    "More of Phaistos now reads in your language: Schedae's filters and the headings of its days, the names of its papers, the "
    "headings of the chat lists, the Engine card and its keys, Memoria's plates, some keys of the browser and the names of the rows "
    "in Display.",
    "All of this list now reads in your language, from 3.92 back to its first version, in French, Haitian Creole, Spanish, "
    "Portuguese, Italian, Dutch and German.",
]
WORDS = {
    "fr": ["Les dossiers d\u2019Ingenia se lisent désormais dans votre langue" + NB + ": le tiroir, les notes et la chronologie de "
           "chaque dossier, et ce qu\u2019affiche Ingenia en créant des dossiers et en mettant leurs notes à jour.",
           "Une plus grande partie de Phaistos se lit désormais dans votre langue" + NB + ": les filtres de Schedae et les titres de "
           "ses jours, les noms de ses papiers, les titres des listes de discussions, la carte Moteur et ses touches, les planches de "
           "Memoria, quelques touches du navigateur et les noms des rangées d\u2019Affichage.",
           "Toute cette liste se lit désormais dans votre langue, de 3.92 à sa première version, en français, en créole haïtien, en "
           "espagnol, en portugais, en italien, en néerlandais et en allemand."],
    "ht": ["Dosye Ingenia yo li nan lang ou kounye a: tiwa a, nòt ak kwonoloji chak dosye, ak sa Ingenia di pandan l ap fè dosye "
           "epi l ap mete nòt yo ajou.",
           "Plis pati nan Phaistos li nan lang ou kounye a: filt Schedae yo ak tit jou li yo, non papye li yo, tit lis chat yo, kat "
           "Motè a ak bouton li yo, planch Memoria yo, kèk bouton navigatè a ak non ranje yo nan Afichaj.",
           "Tout lis sa a li nan lang ou kounye a, depi 3.92 rive nan premye vèsyon li, an franse, an kreyòl ayisyen, an panyòl, an "
           "pòtigè, an italyen, an neyèlandè ak an alman."],
    "es": ["Las carpetas de Ingenia se leen ahora en tu idioma: el cajón, las notas y la cronología de cada carpeta, y lo que "
           "Ingenia dice al crear carpetas y poner al día sus notas.",
           "Más partes de Phaistos se leen ahora en tu idioma: los filtros de Schedae y los títulos de sus días, los nombres de sus "
           "papeles, los títulos de las listas de chats, la tarjeta Motor y sus botones, las láminas de Memoria, algunos botones del "
           "navegador y los nombres de las filas de Visualización.",
           "Toda esta lista se lee ahora en tu idioma, desde la 3.92 hasta su primera versión, en francés, criollo haitiano, español, "
           "portugués, italiano, neerlandés y alemán."],
    "pt": ["As pastas de Ingenia aparecem agora no seu idioma: a gaveta, as notas e a cronologia de cada pasta, e o que Ingenia "
           "diz ao criar pastas e atualizar as notas delas.",
           "Mais partes do Phaistos aparecem agora no seu idioma: os filtros do Schedae e os títulos dos seus dias, os nomes dos seus "
           "papéis, os títulos das listas de chats, o cartão Motor e os seus botões, as pranchas do Memoria, alguns botões do "
           "navegador e os nomes das linhas de Exibição.",
           "Toda esta lista aparece agora no seu idioma, da 3.92 até a primeira versão, em francês, crioulo haitiano, espanhol, "
           "português, italiano, holandês e alemão."],
    "it": ["Le cartelle di Ingenia si leggono ora nella tua lingua: il cassetto, le note e la cronologia di ogni cartella, e ciò "
           "che Ingenia dice mentre crea cartelle e ne aggiorna le note.",
           "Più parti di Phaistos si leggono ora nella tua lingua: i filtri di Schedae e i titoli dei suoi giorni, i nomi delle sue "
           "carte, i titoli degli elenchi delle chat, la scheda Motore e i suoi pulsanti, le tavole di Memoria, alcuni pulsanti del "
           "browser e i nomi delle righe di Visualizzazione.",
           "Tutto questo elenco si legge ora nella tua lingua, dalla 3.92 fino alla sua prima versione, in francese, creolo "
           "haitiano, spagnolo, portoghese, italiano, olandese e tedesco."],
    "nl": ["De mappen van Ingenia zijn nu in je taal te lezen: de la, de notities en de tijdlijn van elke map, en wat Ingenia zegt "
           "terwijl het mappen maakt en hun notities bijwerkt.",
           "Meer van Phaistos is nu in je taal te lezen: de filters van Schedae en de koppen van zijn dagen, de namen van zijn "
           "papieren, de koppen van de chatlijsten, de kaart Engine en zijn knoppen, de platen van Memoria, enkele knoppen van de "
           "browser en de namen van de rijen in Weergave.",
           "Deze hele lijst is nu in je taal te lezen, van 3.92 tot en met de eerste versie, in het Frans, Haïtiaans Creools, "
           "Spaans, Portugees, Italiaans, Nederlands en Duits."],
    "de": ["Die Ordner von Ingenia sind jetzt in deiner Sprache zu lesen: die Schublade, die Notizen und der Zeitstrahl jedes "
           "Ordners und was Ingenia beim Anlegen von Ordnern und beim Aktualisieren ihrer Notizen sagt.",
           "Mehr von Phaistos ist jetzt in deiner Sprache zu lesen: die Filter von Schedae und die Überschriften seiner Tage, die "
           "Namen seiner Papiere, die Überschriften der Chatlisten, die Karte Engine und ihre Tasten, die Tafeln von Memoria, einige "
           "Tasten des Browsers und die Namen der Zeilen unter Anzeige.",
           "Diese ganze Liste ist jetzt in deiner Sprache zu lesen, von 3.92 bis zur ersten Version, auf Französisch, "
           "Haitianisch-Kreolisch, Spanisch, Portugiesisch, Italienisch, Niederländisch und Deutsch."],
}

# Phaistos's own rules for its word lists (make/make_phaistos.py): the things it does not carry, and the purple words
ABSENT = ["Lector", "Lakay", "Career Studio", "Lares"]
PURPLE_WORD = re.compile(r"(?i)\b(?:purple|violet|violette|violets|violettes|lilac|lilas|lavender|lavande|mauve|mauves|amethyst|améthyste|"
                         r"indigo|orchid|orchidée|pourpre|vyolèt|lila|lavand|mov)\b")
PH = re.compile(r"\{(?:#\d*|n\d*|s\d*|w\d*|l\d*|q\d*|d\d*|t\d*|r\d*|\d+)\}")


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
    # as the lists are written (make/make_phaistos.py): no space, the letters as they are, and nothing that could close the script
    return json.dumps(d, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\u0021--")


def news(s):
    i = s.find("var NEW=[[")
    j = s.find("]];", i)
    if i < 0 or j < 0:
        raise SystemExit("the page's What is new was not found")
    return [json.loads('"%s"' % x) for x in re.findall(r'\["\d+\.\d+", "((?:[^"\\]|\\.)*)"', s[i:j])]


def check_words(W, s):
    """the rules of point 2 again, on every line the pass adds"""
    papers = {m.group(k) for m in re.finditer(r'\{id:"[a-z-]+", name:"([^"]+)", night:"([^"]+)"', s) for k in (1, 2)}
    own_news = set(news(s))
    items = [("x", k, v) for k, v in W["x"].items()] + [("g", k, v) for k, v in W["g"].items()] + [("p", k, v) for k, v in W["p"]]
    for kind, k, v in items:
        if sorted(v) != sorted(ORDER) or not all(v[l] for l in ORDER):
            raise SystemExit("a line lacks a language: " + k[:80])
        every = k + " " + " ".join(v[l] for l in ORDER)
        if re.search(r"(?i)ingenium", every):
            raise SystemExit("a line names Ingenium: " + k[:80])
        if any(w in every for w in ABSENT):
            raise SystemExit("a line names a thing Phaistos does not carry: " + k[:80])
        if "Clavis" in every and k not in own_news:
            raise SystemExit("a line names Clavis outside What is new: " + k[:80])
        if k not in own_news and k not in papers and (PURPLE_WORD.search(k) or any(PURPLE_WORD.search(v[l]) for l in ORDER)):
            raise SystemExit("a line speaks of a purple thing: " + k[:80])
        if "\u2013" in every or "\u2014" in every:
            raise SystemExit("a line holds a dash: " + k[:80])
        if kind != "x" and any(sorted(PH.findall(v[l])) != sorted(PH.findall(k)) for l in ORDER):
            raise SystemExit("a line's changing parts differ in a language: " + k[:80])
    return len(items)


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:100]))
        s = s.replace(a, b)
    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("this is not Phaistos " + PREV)
    W = json.load(open(os.path.join(HERE, "words393.json"), encoding="utf-8"))
    n_words = check_words(W, s)
    for lang in ORDER:
        lines = WORDS[lang]
        if len(lines) != len(EN) or any('"' in x or "\\" in x or "\u2014" in x or "\u2013" in x for x in lines):
            raise SystemExit("a line would need escaping, or is missing, or holds a dash: " + lang)
    if any('"' in e or "\\" in e or re.search(r"(?i)ingenium", e) for e in EN):
        raise SystemExit("a line of What is new would need escaping, or names Ingenium")
    # 1. the word lists, the last first so that the places of the others hold
    L = lists(s)
    added = {}
    for lang in reversed(ORDER):
        a, b, d = L[lang]
        if dump(d) != s[a:b]:
            raise SystemExit("the %s word list does not read back as it stands" % lang)
        x, g, p = d["x"], d.setdefault("g", {}), d.setdefault("p", [])
        n0 = (len(x), len(g), len(p))
        for e, v in zip(EN, WORDS[lang]):
            if e in x:
                raise SystemExit("a %s line is already in the %s list" % (VER, lang))
            x[e] = v
        for k, v in W["x"].items():
            x.setdefault(k, v[lang])
        for k, v in W["g"].items():
            g.setdefault(k, v[lang])
        have = {e[0] for e in p}
        for k, v in W["p"]:
            if k not in have:
                p.append([k, v[lang]])
                have.add(k)
        added[lang] = (len(x) - n0[0], len(g) - n0[1], len(p) - n0[2])
        s = s[:a] + dump(d) + s[b:]
    # 3. the version and What is new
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
        if s.count(e) != 1 + len(ORDER):
            raise SystemExit("a %s line stands %d times" % (VER, s.count(e)))
    L = lists(s)
    every_news = news(s)
    for lang in ORDER:
        d = L[lang][2]
        lost = [k for k in W["x"] if k not in d["x"]] + [k for k in W["g"] if k not in d["g"]]
        lost += [k for k, v in W["p"] if k not in {e[0] for e in d["p"]}]
        if lost:
            raise SystemExit("the %s list lacks %d of the lines: %s" % (lang, len(lost), lost[0][:80]))
        unread = [e for e in every_news if e not in d["x"]]
        if unread:
            raise SystemExit("the %s list still lacks %d lines of What is new: %s" % (lang, len(unread), unread[0][:80]))
        if re.search(r"(?i)ingenium", s[L[lang][0]:L[lang][1]]):
            raise SystemExit("the %s list names Ingenium" % lang)
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s, added, n_words, len(every_news)


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out, added, n_words, n_news = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    for lang in ORDER:
        print("  %s: %d lines whole, %d with parts inside, %d with changing parts added" % ((lang,) + added[lang]))
    print("Phaistos %s: %d bytes (was %d): %d lines in its seven languages, and all %d lines of What is new in each"
          % (VER, len(out.encode("utf-8")), len(s.encode("utf-8")), n_words, n_news))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

"""Phaistos 3.88 (27 December 2026): Phaistos no longer carries Ingenium's kit store.

The owner's rule of 27 December 2026: "I want my apps to not have any dependencies on any other apps, not even the ones that I make.
Everything should always be optional and the apps be self sustained." And, of this store: remove Ingenium's kits in Phaistos's next
release. Every Phaistos page carried the build files of Ingenium's own apps (about 4.9 MB), from the Ingenium edition Phaistos was first
made from. Phaistos has no page that builds, every reader of the store checks first that it is there, and the phone and tablet apps
already left it out (tools/app_page.py), so nothing a person sees or uses changes.

What it does, each change found exactly once or the pass stops:
  1. the kit store taken out (drop_ingenium_kits.py beside this script: its block and its text at the page's end);
  2. the version: 3.88 (PHX_VERSION, the version and phaistos-build tags);
  3. What is new: one line for 3.88, at the top of the list, and the same line in each of Phaistos's seven other languages
     (French, Haitian Creole, Spanish, Portuguese, Italian, Dutch, German), each set just before that language's first 3.87 line.
The files beside the page (carried-*.txt) are unchanged: the store was in the page itself.

usage: python3 phaistos388.py <phaistos.html as released, 3.87> <phaistos.html, 3.88>
It reads nothing but the page it is given and the script beside it."""
import importlib.util, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PREV, VER = "3.87", "3.88"
EN = "Phaistos is nearly five megabytes lighter: it no longer carries files it never used. Everything works as before."
# each language's word list, in the order the lists stand in the page, known by the start of its own 3.87 line
LISTS = [
    ("fr", "Mentes, Concordia, le Guide et les Réglages",
     "Phaistos est plus léger de près de cinq mégaoctets{c}: il ne transporte plus des fichiers dont il ne se servait jamais. "
     "Tout fonctionne comme avant."),
    ("ht", "Mentes, Concordia, Gid la ak Reglaj yo",
     "Phaistos vin pi lejè, prèske senk megaoktè: li pa pote ankò fichye li pa t janm sèvi. Tout bagay mache menm jan ak anvan."),
    ("es", "Mentes, Concordia, la Guía y los Ajustes",
     "Phaistos pesa casi cinco megabytes menos: ya no lleva consigo archivos que nunca usaba. Todo funciona como antes."),
    ("pt", "Mentes, Concordia, o Guia e as Configurações",
     "O Phaistos ficou quase cinco megabytes mais leve: ele não traz mais arquivos que nunca usava. Tudo funciona como antes."),
    ("it", "Mentes, Concordia, la Guida e le Impostazioni",
     "Phaistos è più leggero di quasi cinque megabyte: non porta più con sé file che non usava mai. Tutto funziona come prima."),
    ("nl", "Mentes, Concordia, de Gids en de Instellingen",
     "Phaistos is bijna vijf megabyte lichter: het draagt geen bestanden meer mee die het nooit gebruikte. Alles werkt zoals voorheen."),
    ("de", "Mentes, Concordia, die Anleitung und die Einstellungen",
     "Phaistos ist fast fünf Megabyte leichter: Es trägt keine Dateien mehr mit sich, die es nie benutzt hat. Alles funktioniert wie zuvor."),
]
ANCHOR = ("Mentes, Concordia, the Guide and Settings now open on their cities: Babylon, the Roman Forum, Alexandria and Athens, by Day "
          "and by Night. Drag to look along each city, come nearer, and press a building to read its name. The round key in each head’s "
          "top right corner holds the city’s keys and its places.")


def load_drop():
    spec = importlib.util.spec_from_file_location("drop_ingenium_kits", os.path.join(HERE, "drop_ingenium_kits.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("expected once, found %d: %r" % (n, a[:100]))
        s = s.replace(a, b)

    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("this is not Phaistos %s" % PREV)
    # 1. the kit store
    s, n = load_drop().apply(s)
    if n != 2:
        raise SystemExit("the kit store was expected as 2 blocks, found %d" % n)
    # 2. the version
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    # 3. What is new, in English
    rep('var NEW=[["%s", "%s"' % (PREV, ANCHOR), 'var NEW=[["%s", "%s"], ["%s", "%s"' % (VER, EN, PREV, ANCHOR))
    # ... and in each other language: the anchor stands as a key in each list ("<anchor>":"<its line>")
    key = '"%s":"' % ANCHOR
    at = [m.start() for m in re.finditer(re.escape(key), s)]
    if len(at) != len(LISTS):
        raise SystemExit("the first 3.87 line stands in %d word lists, not %d" % (len(at), len(LISTS)))
    # French sets a space before a colon: the same space as its own 3.87 line
    fr_line = s[at[0] + len(key):at[0] + len(key) + 200]
    m = re.search(r"leurs villes(\s):", fr_line)
    if not m:
        raise SystemExit("the French 3.87 line is not as expected")
    for pos, (lang, start, line) in reversed(list(zip(at, LISTS))):
        if not s.startswith(start, pos + len(key)):
            raise SystemExit("the %s list is not where it was expected" % lang)
        line = line.replace("{c}", m.group(1))
        if '"' in line or "\\" in line:
            raise SystemExit("a line would need escaping: " + lang)
        s = s[:pos] + '"%s":"%s",' % (EN, line) + s[pos:]
    # the checks
    if s.count(EN) != 1 + len(LISTS):
        raise SystemExit("the 3.88 line stands %d times" % s.count(EN))
    if re.search(r'<script id="(?:ing-tail:)?ingenium-kit-bundle"', s) or not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("Phaistos %s: %d bytes (was %d), the kit store out, What is new in eight languages" % (
        VER, len(out.encode("utf-8")), len(s.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

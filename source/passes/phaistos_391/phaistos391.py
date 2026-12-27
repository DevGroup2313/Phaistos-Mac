"""Phaistos 3.91 (27 December 2026): Settings's Sound card names Phaistos's own sounds, and Opes's astrolabe calmer.

The owner's rule: Phaistos names Ingenium only where Ingenium is a provider. Her words (27 December 2026): "please also make sure
that these new 3D animations and designs are not overheating my devices and making my fans go louder"; of calming Opes's astrolabe,
Vesta and the logo: "Yes, calm them".

What it does, each change found exactly once or the pass stops:
  1. Settings's Sound card wrote its state as "Ingenium's sounds on · nature sounds: quiet" (the card is the one Ingenium carries,
     modules/r313.js), and the list of what each person's profile keeps (modules/r331.js) said "what Ingenium remembers" and
     "Ingenium's sounds": they say Phaistos, as Phaistos's word lists already read them in its seven other languages.
  2. Opes's astrolabe (modules/r443.js, as Ingenium 8.95): while it is only seen it draws at most 24 pictures a second (20 on a screen
     that shows 60), as the heads' cities do; under the pointer, in a press or a drag, and while a part still turns, 30 as before. It
     still never rests while seen (her answer of 9 December, 3.36).
  3. The version 3.91, and What is new: two lines for 3.91, in each of Phaistos's eight languages, above 3.90's (its own Author
     Studio, released the same evening from another session).

usage: python3 phaistos391.py <phaistos.html as released, 3.90> <phaistos.html, 3.91>
It reads nothing but the page it is given."""
import re, sys

PREV, VER = "3.90", "3.91"
PREV_EN = None   # 3.90's first line, read from the page it is given
EN = [
    "The Sound card in Settings, and the list of what each person’s profile keeps, now name Phaistos itself, in each of the eight languages.",
    "While Opes’s astrolabe is only looked at, it draws fewer pictures each second, 20 to 24 against 30, so your computer works less; under the pointer, in a press or a drag, and while a part still turns, it draws 30 as before. It still never rests while it is seen.",
]
# {c}: the space French sets before a colon or a semicolon, the same as its own line of 3.89
WORDS = {
 "fr": ["La carte des sons des Réglages, et la liste de ce que garde le profil de chaque personne, nomment désormais Phaistos lui-même, dans chacune des huit langues.",
        "Tant que l’astrolabe d’Opes est seulement regardé, il dessine moins d’images par seconde, de 20 à 24 au lieu de 30, et votre ordinateur travaille moins{c}; sous le pointeur, pendant un appui ou un glissement, et tant qu’une pièce tourne encore, il en dessine 30 comme avant. Il ne s’arrête toujours jamais tant qu’on le voit."],
 "ht": ["Kat son yo nan Reglaj yo, ak lis sa pwofil chak moun kenbe a, nonmen Phaistos li menm kounye a, nan chak nan uit lang yo.",
        "Pandan w ap gade astwolab Opes la sèlman, li desine mwens imaj chak segonn, 20 a 24 olye de 30, kidonk òdinatè ou travay mwens; anba kurseur la, lè w peze oswa trennen, epi pandan yon pyès toujou ap vire, li desine 30 tankou anvan. Li toujou pa janm rete toutotan w ap wè l."],
 "es": ["La tarjeta de sonido de los Ajustes, y la lista de lo que guarda el perfil de cada persona, ahora nombran a Phaistos mismo, en cada uno de los ocho idiomas.",
        "Mientras el astrolabio de Opes solo se mira, dibuja menos imágenes por segundo, de 20 a 24 en lugar de 30, así que tu ordenador trabaja menos; bajo el puntero, al pulsar o arrastrar, y mientras una pieza aún gira, dibuja 30 como antes. Sigue sin detenerse nunca mientras se ve."],
 "pt": ["O cartão de som das Configurações, e a lista do que o perfil de cada pessoa guarda, agora nomeiam o próprio Phaistos, em cada um dos oito idiomas.",
        "Enquanto o astrolábio do Opes é apenas olhado, ele desenha menos imagens por segundo, de 20 a 24 em vez de 30, então seu computador trabalha menos; sob o ponteiro, ao pressionar ou arrastar, e enquanto uma peça ainda gira, ele desenha 30 como antes. Ele continua sem nunca parar enquanto é visto."],
 "it": ["La scheda dei suoni delle Impostazioni, e l’elenco di ciò che conserva il profilo di ciascuna persona, ora nominano Phaistos stesso, in ciascuna delle otto lingue.",
        "Mentre l’astrolabio di Opes viene solo guardato, disegna meno immagini al secondo, da 20 a 24 invece di 30, così il tuo computer lavora meno; sotto il puntatore, durante una pressione o un trascinamento, e finché un pezzo gira ancora, ne disegna 30 come prima. Continua a non fermarsi mai finché lo si vede."],
 "nl": ["De geluidskaart in Instellingen, en de lijst van wat het profiel van elke persoon bewaart, noemen nu Phaistos zelf, in elk van de acht talen.",
        "Zolang het astrolabium van Opes alleen bekeken wordt, tekent het minder beelden per seconde, 20 tot 24 in plaats van 30, zodat je computer minder werkt; onder de aanwijzer, bij een druk of een sleep, en zolang een onderdeel nog draait, tekent het er 30 zoals voorheen. Het staat nog steeds nooit stil zolang het te zien is."],
 "de": ["Die Klangkarte in den Einstellungen und die Liste dessen, was das Profil jeder Person behält, nennen jetzt Phaistos selbst, in jeder der acht Sprachen.",
        "Solange das Astrolabium von Opes nur angesehen wird, zeichnet es weniger Bilder pro Sekunde, 20 bis 24 statt 30, sodass dein Computer weniger arbeitet; unter dem Zeiger, bei einem Druck oder Ziehen und solange sich ein Teil noch dreht, zeichnet es wie bisher 30. Es hält weiterhin nie still, solange es zu sehen ist."],
}
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
NAMES = [('return "Ingenium\'s sounds "+(x?"on":"off")', 'return "Phaistos\'s sounds "+(x?"on":"off")'),
         ('"Its own chats, and what Ingenium remembers from them."', '"Its own chats, and what Phaistos remembers from them."'),
         ('"Day or night, motion, Ingenium\'s sounds, nature sounds."', '"Day or night, motion, Phaistos\'s sounds, nature sounds."')]
OPES = [
 ('  function loop(t) {\n    if (!running) return; if (!live()) { pause(); return; }',
  '  /* Phaistos 3.91 (the pass phaistos_391), as Ingenium 8.95: while it is only seen, the astrolabe draws at most 24 pictures a second\n'
  '     (20 on a screen that shows 60), as the heads\' cities do; under the pointer, in a press or a drag, and while a part still turns, 30 */\n'
  '  var HOT = 0;\n'
  '  function loop(t) {\n    if (!running) return; if (!live()) { pause(); return; }'),
 ('    if (t - lastDraw >= 1000 / 30 - 2) { lastDraw = t; draw(true); if (pace) pace.tick(t); placeLabel(); }',
  '    if (t - lastDraw >= (t - HOT < 1500 || (api && api.busy()) ? 1000 / 30 : 1000 / 24) - 2) { lastDraw = t; draw(true); if (pace) pace.tick(t); placeLabel(); }'),
 ('    cv.addEventListener("pointerdown", function (e) { if (!api || (e.button != null && e.button !== 0)) return;',
  '    cv.addEventListener("pointerdown", function (e) { HOT = performance.now(); if (!api || (e.button != null && e.button !== 0)) return;'),
 ('    cv.addEventListener("pointermove", function (e) { if (!api) return;',
  '    cv.addEventListener("pointermove", function (e) { HOT = performance.now(); if (!api) return;'),
]


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:90]))
        s = s.replace(a, b)
    # 1. the Sound card, and what a profile keeps
    for a, b in NAMES:
        rep(a, b)
    # 2. the astrolabe
    for a, b in OPES:
        rep(a, b)
    # 3. the version and What is new
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % PREV, s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    PREV_EN = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, PREV_EN), 'var NEW=[' + "".join('["%s", "%s"], ' % (VER, e) for e in EN) + '["%s", "%s"' % (PREV, PREV_EN))
    key = '"%s":"' % PREV_EN
    at = [m.start() for m in re.finditer(re.escape(key), s)]
    if len(at) != len(ORDER):
        raise SystemExit("the %s line stands in %d word lists, not %d" % (PREV, len(at), len(ORDER)))
    m = re.search(r"un groupe à elle pour le Web(\s):", s)
    if not m:
        raise SystemExit("the French line of 3.89 is not as expected")
    for pos, lang in reversed(list(zip(at, ORDER))):
        lines = [x.replace("{c}", m.group(1)) for x in WORDS[lang]]
        if any('"' in x or "\\" in x for x in lines):
            raise SystemExit("a line would need escaping: " + lang)
        s = s[:pos] + "".join('"%s":"%s",' % (e, x) for e, x in zip(EN, lines)) + s[pos:]
    for e in EN:
        if s.count(e) != 1 + len(ORDER):
            raise SystemExit("a %s line stands %d times" % (VER, s.count(e)))
    if "Ingenium's sounds" in s or "what Ingenium remembers" in s:
        raise SystemExit("the Sound card or a profile's list still names Ingenium")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("Phaistos %s: %d bytes (was %d): the Sound card names Phaistos, Opes's astrolabe calmer, What is new in eight languages" % (
        VER, len(out.encode("utf-8")), len(s.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

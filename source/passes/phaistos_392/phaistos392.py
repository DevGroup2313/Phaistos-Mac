"""Phaistos 3.92 (28 December 2026): Settings and the Guide without their gold, every page opening whole at once, cooler, heads across
the whole page and taller on larger screens, larger instruments that answer a press, the words over the cities stronger or on a
card of their own, Home's Write key in butter yellow, and Phaistos's own name in Settings.

The owner's words (27 and 28 December 2026):
- "I hate the overly gold look and design of the Settings and Guide page on the Phaistos app ... this is hideous and absolutely does
  not match the rest of the app in the slightest."
- "I also really hate how the old design of the pages show up on screen first and then the new designs take ages to load up ...
  This is also overheating my devices and having my fans run at full speed."
- "I want all of my apps to actually fill the bigger displays without looking weird and distorted, please make sure that both
  Phaistos and Ingenium especially ..." (of Phaistos's 3D header cards: only Opes's page "seems to somewhat fill" a larger screen).
- "The 3D instruments looks really small and barely clickable and interactive on Phaistos's 3D header cards, please fix that."
- "Also the words on the cards are ineligible." Of the two ways shown (stronger words, or the words on a card): "I want both options
  added into the app for me to toggle between and choose from at my leisure. I want the stronger words to be made the default with
  the card option provided as backup for users who have trouble seeing it and wish for a more accessible and legible option."
- "I also really dislike the shade of the yellow of the "Write" button from the Home page's 3D headers' textbox"; of the three shown:
  "I prefer the butter yellow, please build it into the app and push it everywhere."
- Her Settings read "Ingenium calls you" (the owner's rule: Phaistos names Ingenium only where Ingenium is a provider).

What it does, each change found exactly once or the pass stops:
  1. Settings and the Guide: the gold that 3.89 laid on them (its style "phx389-learn": gold rims, cream faces, gold tabs and discs,
     and a key sound of their own) is taken away, so they wear the cards, tabs and keys of Mentes and the other pages, by Day and by
     Night. Their heads keep the height 3.89 gave them.
  2. The heads (Home, Mentes, Concordia, the Guide, Settings) are as wide as the page beneath them, not 1180 pixels at most, and Home's
     page is no longer held to 1180 pixels: on a larger screen the heads no longer float narrow above wide cards. From a window 1301 pixels wide they grow taller with it (430 pixels
     at least, 640 at most, and never more than 58 hundredths of the window's height), so the city keeps its shape. The keys in each
     head's corner are 46 by 40 pixels (they were 34 by 28).
  3. A page opens whole at once. Each head showed the misty water of 3.16 first (its still picture was made before the cities came),
     and drew that water live until its city's pictures were in, then the city. Now each head's still picture is its own city, by
     Day and by Night (made from this page by stills392.js and laid in by embed392.py), placed where the live city will stand, and the
     live picture is shown only once its city is drawn; each instrument too shows its own still picture until it is first drawn. The
     first two measures of what a picture costs (which make the chip finish its work) wait a second and a half.
  4. Cooler (the heads still never rest while seen, her answer of 9 December, 3.36): left alone six seconds, the heads' clock draws
     15 pictures a second (it drew 24) and a city keeps within a tenth of the chip's time (it kept within a quarter); touched, 24 as
     before. While Phaistos's window is not in front, nothing in the heads is drawn, as the instruments since 3.89. The instruments
     rest by a timer between their pictures, not by asking the screen for every frame, and draw 15 a second when left alone.
  5. The instruments: on a computer each stands as tall as its head (its place was the medallion's, grown, and at most 96 hundredths of
     the head's height), kept clear of the head's right edge. A press anywhere near an instrument works its nearest part (before, only a press on a
     part did, and a press beside one only rocked it); the pointer shows a hand wherever a press would work.
  6. The words over the cities (each head's small line above its title, its title, its lines and hints, and the instrument's caption;
     Home's too): stronger by default, in a deeper ink by Day (an ivory by Night), the lines larger and heavier, with an outline the
     width of a hair in place of the wide glow. Settings, under Look and feel, offers "Words over the cities": Stronger words (the
     first) or On a card, where the words stand on a card of their own, flat, white by Day and navy by Night, the easiest to read.
     The choice is kept with the person's settings (and on the device), and holds in every language.
  7. Settings's "Who you are" line said "Ingenium calls you"; it says "Phaistos calls you", as its word lists already do.
  8. Home's Write key, a beige mustard, is a clean butter yellow by Day and a warm amber by Night (of the three shown: "I prefer the
     butter yellow").
  9. The version 3.92, and What is new: six lines, in each of Phaistos's eight languages.

usage: python3 phaistos392.py <phaistos.html as released, 3.91> <phaistos.html, 3.92>
It reads nothing but the page it is given."""
import re, sys

PREV, VER = "3.91", "3.92"
EN = [
    "Settings and the Guide look like the rest of Phaistos again: their gold panels, tabs and keys are gone, and they wear the cards and keys of Mentes and the other pages, by Day and by Night.",
    "Each page opens whole at once: the misty water that showed first is gone, and the head shows its own city from the start, by Day and by Night, as its instrument does.",
    "The heads stretch across the whole page and grow taller on larger screens, and their instruments are larger: a press anywhere near an instrument works it, and the keys in each head’s corner are larger too.",
    "The words over each city are stronger and easier to read; Settings, under Look and feel, can set them on a card of their own instead, the easiest to read, by Day and by Night.",
    "Home’s Write key is a clean butter yellow by Day, and a warm amber by Night.",
    "The heads draw 15 pictures a second when left alone, and none while Phaistos’s window is not in front, so your computer stays cooler; Settings now says Phaistos calls you by your name.",
]
# {c}: the space French sets before a colon or a semicolon, as in its own line of 3.89
WORDS = {
 "fr": ["Les Réglages et le Guide ressemblent de nouveau au reste de Phaistos{c}: leurs panneaux, onglets et touches dorés ont disparu, et ils portent les cartes et les touches de Mentes et des autres pages, de jour comme de nuit.",
        "Chaque page s’ouvre entière d’un coup{c}: l’eau brumeuse qui s’affichait d’abord a disparu, et l’en-tête montre sa propre ville dès le début, de jour comme de nuit, comme son instrument.",
        "Les en-têtes s’étendent sur toute la page et grandissent sur les grands écrans, et leurs instruments sont plus grands{c}: un appui n’importe où près d’un instrument le fait marcher, et les touches dans le coin de chaque en-tête sont plus grandes aussi.",
        "Les mots sur chaque ville sont renforcés et plus faciles à lire{c}; les Réglages, sous Apparence, peuvent les poser plutôt sur une carte à eux, la plus facile à lire, de jour comme de nuit.",
        "La touche Écrire de l’Accueil est d’un jaune beurre clair le jour, et d’un ambre chaud la nuit.",
        "Les en-têtes dessinent 15 images par seconde quand on les laisse, et aucune tant que la fenêtre de Phaistos n’est pas au premier plan, pour que votre ordinateur reste plus frais{c}; les Réglages disent maintenant que Phaistos vous appelle par votre nom."],
 "ht": ["Reglaj yo ak Gid la sanble ak rès Phaistos la ankò: panno, onglè ak bouton an lò yo ale, epi yo mete kat ak bouton Mentes ak lòt paj yo, lajounen kou lannwit.",
        "Chak paj louvri tou nèt touswit: dlo bwouyè ki te parèt anvan an ale, epi tèt paj la montre pwòp vil li depi nan kòmansman, lajounen kou lannwit, menm jan ak enstriman li.",
        "Tèt paj yo lonje sou tout paj la epi yo vin pi wo sou gwo ekran, epi enstriman yo pi gwo: yon peze nenpòt kote toupre yon enstriman fè l mache, epi bouton ki nan kwen chak tèt paj yo pi gwo tou.",
        "Mo yo sou chak vil pi fò epi pi fasil pou li; Reglaj yo, anba Aparans, ka mete yo sou yon kat pa yo pito, sa ki pi fasil pou li a, lajounen kou lannwit.",
        "Bouton Ekri sou Akèy la se yon jòn bè klè lajounen, ak yon koulè ambre cho lannwit.",
        "Tèt paj yo desinen 15 imaj pa segonn lè yo rete pou kont yo, epi okenn toutotan fenèt Phaistos la pa devan, konsa òdinatè ou rete pi fre; Reglaj yo di kounye a Phaistos rele w pa non w."],
 "es": ["Los Ajustes y la Guía vuelven a parecerse al resto de Phaistos: sus paneles, pestañas y teclas doradas han desaparecido, y llevan las tarjetas y las teclas de Mentes y de las demás páginas, de día y de noche.",
        "Cada página se abre entera de una vez: el agua brumosa que aparecía primero ha desaparecido, y la cabecera muestra su propia ciudad desde el principio, de día y de noche, como su instrumento.",
        "Las cabeceras se extienden por toda la página y crecen en las pantallas grandes, y sus instrumentos son más grandes: pulsar en cualquier lugar cerca de un instrumento lo pone en marcha, y las teclas de la esquina de cada cabecera también son más grandes.",
        "Las palabras sobre cada ciudad son más marcadas y más fáciles de leer; los Ajustes, en Aspecto, pueden ponerlas en cambio sobre una tarjeta propia, la más fácil de leer, de día y de noche.",
        "La tecla Escribir de Inicio es de un amarillo mantequilla claro de día, y de un ámbar cálido de noche.",
        "Las cabeceras dibujan 15 imágenes por segundo cuando se las deja quietas, y ninguna mientras la ventana de Phaistos no está al frente, así tu ordenador se mantiene más fresco; los Ajustes dicen ahora que Phaistos te llama por tu nombre."],
 "pt": ["As Configurações e o Guia voltam a parecer com o resto do Phaistos: seus painéis, abas e botões dourados se foram, e eles usam os cartões e os botões do Mentes e das outras páginas, de dia e de noite.",
        "Cada página abre inteira de uma vez: a água enevoada que aparecia primeiro se foi, e o cabeçalho mostra sua própria cidade desde o início, de dia e de noite, como o seu instrumento.",
        "Os cabeçalhos se estendem por toda a página e crescem nas telas grandes, e seus instrumentos são maiores: um toque em qualquer lugar perto de um instrumento o faz funcionar, e os botões no canto de cada cabeçalho também são maiores.",
        "As palavras sobre cada cidade estão mais fortes e mais fáceis de ler; as Configurações, em Aparência, podem colocá-las num cartão próprio, o mais fácil de ler, de dia e de noite.",
        "O botão Escrever do Início é de um amarelo manteiga claro de dia, e de um âmbar quente à noite.",
        "Os cabeçalhos desenham 15 imagens por segundo quando deixados em paz, e nenhuma enquanto a janela do Phaistos não está à frente, para o seu computador ficar mais fresco; as Configurações agora dizem que o Phaistos chama você pelo seu nome."],
 "it": ["Le Impostazioni e la Guida somigliano di nuovo al resto di Phaistos: i loro pannelli, schede e tasti dorati sono spariti, e portano le carte e i tasti di Mentes e delle altre pagine, di giorno e di notte.",
        "Ogni pagina si apre intera in una volta: l’acqua nebbiosa che compariva prima è sparita, e l’intestazione mostra la sua città fin dall’inizio, di giorno e di notte, come il suo strumento.",
        "Le intestazioni si estendono su tutta la pagina e crescono sugli schermi grandi, e i loro strumenti sono più grandi: una pressione in qualsiasi punto vicino a uno strumento lo fa funzionare, e anche i tasti nell’angolo di ogni intestazione sono più grandi.",
        "Le parole su ogni città sono più marcate e più facili da leggere; le Impostazioni, in Aspetto, possono invece metterle su una carta tutta loro, la più facile da leggere, di giorno e di notte.",
        "Il tasto Scrivi della Home è di un giallo burro chiaro di giorno, e di un ambra caldo di notte.",
        "Le intestazioni disegnano 15 immagini al secondo quando sono lasciate stare, e nessuna finché la finestra di Phaistos non è in primo piano, così il tuo computer resta più fresco; le Impostazioni ora dicono che Phaistos ti chiama per nome."],
 "nl": ["De Instellingen en de Gids lijken weer op de rest van Phaistos: hun gouden panelen, tabbladen en knoppen zijn weg, en ze dragen de kaarten en knoppen van Mentes en de andere pagina’s, overdag en ’s nachts.",
        "Elke pagina opent meteen helemaal: het nevelige water dat eerst verscheen is weg, en de kop toont vanaf het begin zijn eigen stad, overdag en ’s nachts, net als zijn instrument.",
        "De koppen strekken zich over de hele pagina uit en worden hoger op grotere schermen, en hun instrumenten zijn groter: een druk ergens dicht bij een instrument laat het werken, en de knoppen in de hoek van elke kop zijn ook groter.",
        "De woorden boven elke stad zijn krachtiger en makkelijker te lezen; de Instellingen kunnen ze onder Uiterlijk in plaats daarvan op een eigen kaart zetten, het makkelijkst te lezen, overdag en ’s nachts.",
        "De knop Schrijven op Home is overdag helder botergeel, en ’s nachts warm amber.",
        "De koppen tekenen 15 beelden per seconde als ze met rust worden gelaten, en geen enkel zolang het venster van Phaistos niet vooraan staat, zodat je computer koeler blijft; de Instellingen zeggen nu dat Phaistos je bij je naam noemt."],
 "de": ["Die Einstellungen und die Anleitung sehen wieder wie der Rest von Phaistos aus: Ihre goldenen Felder, Tabs und Tasten sind fort, und sie tragen die Karten und Tasten von Mentes und den anderen Seiten, bei Tag und bei Nacht.",
        "Jede Seite öffnet sich sofort ganz: Das neblige Wasser, das zuerst erschien, ist fort, und der Kopf zeigt von Anfang an seine eigene Stadt, bei Tag und bei Nacht, wie sein Instrument.",
        "Die Köpfe reichen über die ganze Seite und wachsen auf größeren Bildschirmen, und ihre Instrumente sind größer: Ein Druck irgendwo nahe einem Instrument setzt es in Gang, und die Tasten in der Ecke jedes Kopfes sind ebenfalls größer.",
        "Die Worte über jeder Stadt sind kräftiger und leichter zu lesen; die Einstellungen können sie unter Erscheinungsbild stattdessen auf eine eigene Karte setzen, am leichtesten zu lesen, bei Tag und bei Nacht.",
        "Die Taste Schreiben auf Home ist bei Tag ein helles Buttergelb, und bei Nacht ein warmes Bernstein.",
        "Die Köpfe zeichnen 15 Bilder pro Sekunde, wenn man sie in Ruhe lässt, und keines, solange das Fenster von Phaistos nicht vorn ist, damit Ihr Computer kühler bleibt; die Einstellungen sagen jetzt, dass Phaistos Sie bei Ihrem Namen nennt."],
}
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
# the setting's own words: its name, its hint, its two keys, and the sentences its list and its round key are read by
SET_EN = ["Words over the cities", "(on a card they are the easiest to read)", "Stronger words", "On a card"]
SET_WORDS = {
 "fr": ["Les mots sur les villes", "(sur une carte, ils se lisent le plus facilement)", "Mots renforcés", "Sur une carte"],
 "ht": ["Mo yo sou vil yo", "(sou yon kat, yo pi fasil pou li)", "Mo pi fò", "Sou yon kat"],
 "es": ["Las palabras sobre las ciudades", "(en una tarjeta se leen con más facilidad)", "Palabras más marcadas", "En una tarjeta"],
 "pt": ["As palavras sobre as cidades", "(num cartão, são lidas com mais facilidade)", "Palavras mais fortes", "Num cartão"],
 "it": ["Le parole sulle città", "(su una carta si leggono più facilmente)", "Parole più marcate", "Su una carta"],
 "nl": ["De woorden boven de steden", "(op een kaart zijn ze het makkelijkst te lezen)", "Krachtiger woorden", "Op een kaart"],
 "de": ["Die Worte über den Städten", "(auf einer Karte lesen sie sich am leichtesten)", "Kräftigere Worte", "Auf einer Karte"],
}
def set_pairs(lang):
    e, w = SET_EN, SET_WORDS[lang]
    return list(zip(e, w)) + [(e[0] + " " + e[1], w[0] + " " + w[1]), (e[0] + " " + e[1] + " " + e[2] + " " + e[3], w[0] + " " + w[1] + " " + w[2] + " " + w[3])]

# 6. the words over the cities: stronger by default (A); on a card of their own when Settings says so (C). The five heads, and the parts of
#    each that stand over its city
HD = ["#page-home .phx-hero", "#page-models .tr-head", "#page-blend .bx-head", "#page-guide > .phx-plaque", "#page-settings > .phx-plaque"]
WD = [".phx-eyebrow", ".phx-title", ".page-title", ".lede", ".phx-lede", ".rm-says", ".bx-hint", ".phx-hint", ".rm-hint", ".bx-count", ".phx-i3-say", ".phx-hint-city"]
BOX = [".phx-pl-words", ".tr-words", ".bx-words"]
OUT = [".bx-count", ".phx-hint-foot"]
def sel(pre, parts, post=""):
    return ",".join("%s %s:not(#q923):not(#q924) %s:not(#q925)%s" % (pre, h, w, post) for h in HD for w in parts)
A_DAY = 'html:not([data-phx-words="card"]) body:not([data-theme="night"])'
A_NIGHT = 'html:not([data-phx-words="card"]) body[data-theme="night"]'
A_BLUSH = 'html[data-phx-pal="blush"]:not([data-phx-words="card"]) body[data-theme="night"]'
C_ON = 'html[data-phx-words="card"] body'
C_DAY = 'html[data-phx-words="card"] body:not([data-theme="night"])'
C_NIGHT = 'html[data-phx-words="card"] body[data-theme="night"]'
TITLES = [w for w in WD if w not in (".phx-eyebrow",)]
WORDS_CSS = (
 '/* 3.92: the words over the cities (the owner\'s words of 28 December 2026: "Also the words on the cards are ineligible"; of the two ways\n'
 '   shown: "I want the stronger words to be made the default with the card option provided as backup for users who have trouble seeing it").\n'
 '   Stronger (the first): a deeper ink by Day and an ivory by Night, with an outline the width of a hair in place of the wide glow; the lines\n'
 '   larger and heavier. On a card (Settings, Look and feel): the words on a card of their own, flat, white by Day and navy by Night. */\n'
 + sel(A_DAY, TITLES) + '{color:#0c1a33 !important;-webkit-text-fill-color:#0c1a33 !important;text-shadow:0 0 1px #fff,0 0 2px #fff,0 0 3px rgba(255,255,255,.9),0 0 7px rgba(240,246,252,.55) !important}\n'
 + sel(A_DAY, [".phx-eyebrow"]) + '{color:#6b4c0e !important;-webkit-text-fill-color:#6b4c0e !important;font-weight:700 !important;text-shadow:0 0 1px #fff,0 0 2px #fff,0 0 4px rgba(255,255,255,.85) !important}\n'
 + sel(A_NIGHT, TITLES) + '{color:#fdf8ec !important;-webkit-text-fill-color:#fdf8ec !important;text-shadow:0 0 1px #020812,0 0 2px #020812,0 0 3px rgba(2,8,18,.95),0 0 9px rgba(2,8,18,.7) !important}\n'
 + sel(A_NIGHT, [".phx-eyebrow"]) + '{color:#f2cf7a !important;-webkit-text-fill-color:#f2cf7a !important;font-weight:700 !important;text-shadow:0 0 1px #020812,0 0 2px #020812,0 0 5px rgba(2,8,18,.9) !important}\n'
 + sel(A_BLUSH, WD) + '{text-shadow:0 0 1px #090101,0 0 2px #090101,0 0 3px rgba(9,1,1,.95),0 0 9px rgba(9,1,1,.7) !important}\n'
 + '@media (min-width:861px){' + sel('html:not([data-phx-words="card"]) body', [".lede", ".phx-lede"]) + '{font-size:17px !important;font-weight:600 !important;line-height:1.5 !important}'
 + sel('html:not([data-phx-words="card"]) body', [".rm-says", ".bx-count", ".phx-hint-foot", ".phx-hint-city"]) + '{font-weight:600 !important}\n'
 + sel(C_ON, BOX) + '{padding:20px 24px !important;border-radius:20px !important;max-width:600px !important;box-sizing:border-box !important;align-self:center}\n'
 + sel(C_ON, OUT) + '{padding:7px 14px !important;border-radius:999px !important;width:-webkit-max-content !important;width:max-content !important;max-width:calc(100% - 48px) !important;box-sizing:border-box !important}\n'
 + sel(C_DAY, BOX + OUT) + '{background:#fbfdff !important;box-shadow:inset 0 1px 0 #fff,0 1px 0 rgba(120,150,190,.35),0 12px 28px rgba(30,60,110,.16) !important}\n'
 + sel(C_NIGHT, BOX + OUT) + '{background:#0f1f43 !important;box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 1px 0 rgba(0,0,0,.4),0 14px 30px rgba(0,0,0,.45) !important}\n'
 + sel(C_ON, [w + " *" for w in BOX] + BOX + OUT) + '{text-shadow:none !important}}\n'
 + sel(C_DAY, [".phx-i3-say"]) + '{text-shadow:0 0 1px #fff,0 0 2px #fff,0 0 4px rgba(255,255,255,.9) !important;color:#3d2c08 !important}\n'
 + sel(C_NIGHT, [".phx-i3-say"]) + '{text-shadow:0 0 1px #020812,0 0 2px #020812,0 0 5px rgba(2,8,18,.9) !important;color:#f2cf7a !important}\n')
# the setting: kept with the person's settings (state.phxWords, as the instruments' choice) and on the device; Stronger words when none
WORDS_JS = ('<script>/* Phaistos 3.92: the words over the cities, Stronger words or On a card (Settings, Look and feel) */\n'
 '(function(){var W=window,D=document,K="phx-words";\n'
 ' function get(){var v="";try{v=(W.state&&W.state.phxWords)||localStorage.getItem(K)||"";}catch(e){}return v==="card"?"card":"strong";}\n'
 ' function apply(v){try{D.documentElement.setAttribute("data-phx-words",v);}catch(e){}}\n'
 ' function put(v){try{if(W.state){W.state.phxWords=v;if(typeof W.saveState==="function")W.saveState();}}catch(e){}try{localStorage.setItem(K,v);}catch(e){}apply(v);}\n'
 ' function sync(){var s=D.getElementById("setPhxWords"),v=get();apply(v);if(!s)return;if(s.value!==v){s.value=v;}\n'
 '   [].forEach.call((s.parentNode||D).querySelectorAll(".st-pill[data-v]"),function(b){var on=b.getAttribute("data-v")===v;b.setAttribute("aria-checked",on?"true":"false");b.tabIndex=on?0:-1;});}\n'
 ' function wire(){var s=D.getElementById("setPhxWords");if(!s||s.__w92)return;s.__w92=1;s.addEventListener("change",function(){put(s.value==="card"?"card":"strong");});sync();}\n'
 ' apply(get());if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",wire);else wire();\n'
 ' /* a profile chosen, or a backup brought in, may hold another choice: it is read again when the window comes back and when Settings opens */\n'
 ' W.addEventListener("focus",sync);D.addEventListener("click",function(e){if(e.target&&e.target.closest&&e.target.closest("[data-page=\\"settings\\"],#nav-settings"))setTimeout(sync,60);},true);\n'
 '})();</script>\n')

# 7. Home's Write key in butter yellow (of the three shown, her words of 28 December 2026: "I prefer the butter yellow")
BUTTER = ('/* 3.92: Home\'s Write key in a clean butter yellow by Day and a warm amber by Night (the owner\'s words of 28 December 2026: "please give\n'
          '   it a better shade of yellow that is more aesthetically pleasing on the page instead of this current ugly mustard yellow shade"; of the three\n'
          '   shown: "I prefer the butter yellow") */\n'
          'html body:not([data-theme="night"]) #page-home .phx-atrium .phx-chips>.phx-chip:nth-child(1):not(#q921):not(#q922){--hk-a:#fffbe6;--hk-b:#fff1b8;--hk-c:#ffe58a;--hk-rim:#e9c547;--hk-lip:#dcb73a;--hk-ink:#5c4700}\n'
          'html body[data-theme="night"] #page-home .phx-atrium .phx-chips>.phx-chip:nth-child(1):not(#q921):not(#q922){--hk-a:#7a5f12;--hk-b:#665010;--hk-c:#53400c;--hk-rim:rgba(255,222,120,.38);--hk-lip:#2e2304;--hk-ink:#fff0bf}\n')

# 1 and 2. the style that takes 3.89's place: no gold; the heads' width and height; the corner keys
H5 = ("html body #page-home .phx-plaque:not(#q921):not(#q922),html body #page-settings > .phx-plaque.phx-full:not(#q921):not(#q922),"
      "html body #page-guide > .phx-plaque.phx-full:not(#q921):not(#q922),html body #page-models .tr-head:not(#q921):not(#q922),"
      "html body #page-blend .bx-head:not(#q921):not(#q922)")
LG = ("html body #page-settings > .phx-plaque.phx-full:not(#q921):not(#q922),html body #page-guide > .phx-plaque.phx-full:not(#q921):not(#q922)")
STYLE = ('<style id="phx392">\n'
 '/* Phaistos 3.92 (the pass phaistos_392). The gold that 3.89 laid on Settings and the Guide is gone: they wear the cards, tabs and keys of\n'
 '   Mentes and the other pages, by Day and by Night (the owner\'s words of 27 December 2026: "I hate the overly gold look and design of the\n'
 '   Settings and Guide page"). Every head is as wide as the page beneath it, as tall as Mentes\'s at least, and taller on a larger screen\n'
 '   ("I want all of my apps to actually fill the bigger displays without looking weird and distorted"); the corner keys are larger. */\n'
 'html body .phx-plaque:not(#q921):not(#q922),html body #page-models .tr-head:not(#q921):not(#q922),html body #page-blend .bx-head:not(#q921):not(#q922){max-width:none !important}\n'
 'html body #page-home .phx-home.phx-atrium:not(#q921):not(#q922){max-width:none !important}\n'
 '@media (min-width:861px){' + H5 + '{min-height:430px !important}' + LG + '{align-items:center !important}}\n'
 '@media (min-width:1301px){' + H5 + '{min-height:clamp(430px,calc(24vw + 90px),max(430px,min(640px,58vh))) !important}}\n'
 'html body .phx-cv-well > .phx-cv-ck:not(#q921):not(#q922),html body .phx-cv-well > .phx-ic-ck:not(#q921):not(#q922){width:46px !important;height:40px !important}\n'
 'html body .phx-cv-well > .phx-cv-ck:not(#q921) svg,html body .phx-cv-well > .phx-ic-ck:not(#q921) svg{width:20px !important;height:20px !important}\n'
 + WORDS_CSS + BUTTER +
 '</style>\n' + WORDS_JS)

# 3. a page whole at once: the still where the live city will stand; the live picture only once its city is drawn
POOL = [
 ('function still() { var k = kind + "_" + pal() + "_" + (night() ? "night" : "day"); if (slot.__still === k) return; slot.__still = k;\n'
  '      var u = W.PHX_POOL_STILLS && W.PHX_POOL_STILLS[k]; slot.style.backgroundImage = u ? "url(" + u + ")" : ""; }',
  'function still() { var k = kind + "_" + pal() + "_" + (night() ? "night" : "day"), r = host.getBoundingClientRect(), w = Math.round(r.width), h = Math.round(r.height), sk = k + "|" + w + "x" + h + "|" + LINE;\n'
  '      if (slot.__still === sk) return; slot.__still = sk;\n'
  '      var u = W.PHX_POOL_STILLS && W.PHX_POOL_STILLS[k], A = W.PHX_POOL_STILLS_AT && W.PHX_POOL_STILLS_AT[kind]; slot.style.backgroundImage = u ? "url(" + u + ")" : "";\n'
  '      /* 3.92: the still stands where the live city will: as tall as the head (the eye\'s height of view is the same), and its city\'s\n'
  '         middle where the head puts it (clear), so the live picture takes its place without a change */\n'
  '      if (u && A && FREE && !LINE && !stage && h > 40 && w > h) { var sc = h / A.h, xc = clear(w, h); slot.style.backgroundSize = Math.round(A.w * sc) + "px " + h + "px"; slot.style.backgroundPosition = Math.round(xc - A.x * sc) + "px 0px"; }\n'
  '      else { slot.style.backgroundSize = ""; slot.style.backgroundPosition = ""; } }'),
 ('SH.owner = me; gen = SH.gen; look = ""; sizeKey = ""; medSrc = ""; shored = false; dirty = true; drawnAt = 0; P.clear();',
  'SH.owner = me; gen = SH.gen; look = ""; sizeKey = ""; medSrc = ""; shored = false; dirty = true; drawnAt = 0; P.clear();\n'
  '        /* 3.92: the canvas is shown again only once this head has drawn its own picture on it */\n'
  '        me.shown = false; try { SH.cv.style.visibility = "hidden"; } catch (e) {}'),
 ('if (CT) cityOn(P);\n      var lk = night() + pal() + CITYON; ',
  'if (CT) cityOn(P);\n'
  '      if (CT && !CITYON) return;   /* 3.92: no water without its city: until the city\'s pictures are in, its still stands */\n'
  '      var lk = night() + pal() + CITYON; '),
 ('if (FREE && CITYON && !st && drawnAt && !mv && (GOV.n < 2 || Date.now() - GOV.at > 20000))',
  'if (FREE && CITYON && !st && drawnAt && !mv && (GOV.n < 2 ? Date.now() - (GOV.from || (GOV.from = Date.now())) > 1500 : Date.now() - GOV.at > 20000))'),
 ('else if (FREE && pc.wait) P.timed(tt); else P.draw(tt);\n      drawnAt = Date.now(); dirty = false;',
  'else if (FREE && pc.wait) P.timed(tt); else P.draw(tt);\n      drawnAt = Date.now(); dirty = false;\n'
  '      if (!me.shown) { me.shown = true; try { SH.cv.style.visibility = ""; } catch (e) {} }'),
 # 4. a city within a tenth of the chip's time, 15 pictures a second, when left alone
 ('var top = big ? 2000000 : near ? 1600000 : 1250000, b = top, gap = 41, hold = false, c = GOV.c;',
  '/* 3.92 (heat; her words of 27 December 2026: "This is also overheating my devices and having my fans run at full speed"): left alone\n'
  '       six seconds, a city draws 15 pictures a second at most, within a tenth of the chip\'s time (it drew 24, within a quarter); touched,\n'
  '       within a sixth. It still never rests while seen (her answer of 9 December, 3.36) */\n'
  '    var calm = Date.now() - lastIn > 6000, top = big ? 2000000 : near ? 1600000 : 1250000, b = top, gap = calm ? 66 : 41, share = calm ? 0.10 : 0.17, hold = false, c = GOV.c;'),
 ('else if (c) { b = Math.min(top, 10.3 / c * 1e6); if (b < 550000) { b = 550000; gap = Math.max(41, c * 0.55 / 0.25);',
  'else if (c) { b = Math.min(top, share * gap / c * 1e6); if (b < 550000) { b = 550000; gap = Math.max(gap, c * 0.55 / share);'),
]
# 4. the heads' clock: 15 pictures a second when left alone; none while the window is not in front
CLOCK = [
 ('if (now - last >= 41) { last = now; why = "drawing"; var t = (now - t0) / 1000;',
  '/* 3.92 (heat): left alone six seconds, 15 frames a second; touched, 24 as before; and none while the window is not in front (behind\n'
  '         another window, or another app in use), as the instruments since 3.89: a touch, or the window brought back, wakes them at once */\n'
  '      if (!front() && now - touched > 2000) { why = "waiting: the window is not in front"; return; }\n'
  '      if (now - last >= (now - touched > 6000 ? 66 : 41)) { last = now; why = "drawing"; var t = (now - t0) / 1000;'),
]
# 4 and 5. the instruments
INST = [
 ('R.setPixelRatio(Math.min(2, W.devicePixelRatio || 1));',
  'R.setPixelRatio(Math.min(2, W.devicePixelRatio || 1)); try { R.debug.checkShaderErrors = false; } catch (e) {}   /* 3.92: the chip is not made to wait for each new drawing\'s report */'),
 ('side = Math.min(side, P.height * 0.96);',
  '/* 3.92: on a computer each instrument stands as tall as its head (the owner\'s words of 28 December 2026: "The 3D instruments looks really\n'
  '       small and barely clickable"), clear of the head\'s right edge */\n'
  '    if (!(Sr && Sr.height > 60) && P.width > 700 && P.height > 300) side = Math.max(side, P.height * 0.97);\n'
  '    side = Math.min(side, P.height * 0.97); if (P.width > 700) cx = Math.min(cx, P.width - side / 2 - 16);'),
 ('function hitAt(H, e) {',
  '/* 3.92: a press near an instrument works its nearest part: the part whose middle is nearest the press, within a third of the\n'
  '     instrument\'s place */\n'
  '  function near92(H, e) {\n'
  '    var ps = H.inst && H.inst.parts ? H.inst.parts() : []; if (!ps.length || !H.cam || !e) return null;\n'
  '    var r = H.stage.getBoundingClientRect(), best = null, bd = 1e9, v = new THREE.Vector3(), bx = new THREE.Box3();\n'
  '    ps.forEach(function (o) { try { bx.setFromObject(o); if (bx.isEmpty()) return; bx.getCenter(v); v.project(H.cam);\n'
  '      var x = r.left + (v.x + 1) / 2 * r.width, y = r.top + (1 - v.y) / 2 * r.height, dx = x - e.clientX, dy = y - e.clientY, d = Math.sqrt(dx * dx + dy * dy); if (d < bd) { bd = d; best = o; } } catch (x) {} });\n'
  '    return bd < Math.max(70, Math.min(r.width, r.height) / 3) ? best : null;\n'
  '  }\n'
  '  function hitAt(H, e) {'),
 ('if (o !== H.hov) { H.hov = o; H.stage.style.cursor = o ? "pointer" : "grab"; if (o && H.inst.hover) H.inst.hover(o, hh); }',
  'H.stage.style.cursor = o || near92(H, H.ptr) ? "pointer" : "grab"; if (o !== H.hov) { H.hov = o; if (o && H.inst.hover) H.inst.hover(o, hh); }'),
 ('if (o && H.inst.press) { if (o.userData.pop) o.userData.pop.v += 7; H.inst.press(o, h); } else { H.wob.v += (e.clientX < st.getBoundingClientRect().left + st.clientWidth / 2 ? 3 : -3); snd(); }',
  'if (!o) o = near92(H, e); if (o && H.inst.press) { if (o.userData.pop) o.userData.pop.v += 7; H.inst.press(o, h || null); } else { H.wob.v += (e.clientX < st.getBoundingClientRect().left + st.clientWidth / 2 ? 3 : -3); snd(); }'),
 # 3. each instrument's own still picture, until it is first drawn
 ('H.id = id; H.nt = night(); H.scene = new THREE.Scene();',
  'H.id = id; H.nt = night(); still92(H); H.scene = new THREE.Scene();'),
 ('function build(H) {',
  '/* 3.92: until an instrument is first drawn, its own still picture stands in its place (W.PHX_INST_STILLS, by Day and by Night), so a\n'
  '     page opens whole at once */\n'
  '  function still92(H) { try { var k = H.id + "_" + (H.nt ? "night" : "day"), u = W.PHX_INST_STILLS && W.PHX_INST_STILLS[k], b = H.box.style; if (H.drawn92 === k) return;\n'
  '    b.setProperty("background-image", u ? "url(" + u + ")" : "none", "important"); b.setProperty("background-size", "contain", "important"); b.setProperty("background-repeat", "no-repeat", "important"); b.setProperty("background-position", "center", "important"); } catch (e) {} }\n'
  '  function build(H) {'),
 ('r.shadowMap.enabled = !!H.inst.shadows || !H.nt; r.render(H.scene, H.cam);',
  'r.shadowMap.enabled = !!H.inst.shadows || !H.nt; r.render(H.scene, H.cam);\n'
  '    var dk = H.id + "_" + (H.nt ? "night" : "day"); if (H.drawn92 !== dk) { H.drawn92 = dk; try { H.box.style.setProperty("background-image", "none", "important"); } catch (e) {} }'),
 # 4. at rest, a timer between pictures, not a request for every frame of the screen
 ('if (Date.now() - INTER > 2000 && !(H.dirty > 0) && LAST && ts - LAST < 41) { RAF = requestAnimationFrame(loop); return; }',
  '/* 3.92 (heat): left alone, 15 pictures a second after six seconds (24 before), waited for by a timer rather than by asking the screen for\n'
  '       each of its frames */\n'
  '    var gap92 = Date.now() - INTER > 6000 ? 66 : 41;\n'
  '    if (Date.now() - INTER > 2000 && !(H.dirty > 0) && LAST && ts - LAST < gap92) { var w92 = Math.max(4, gap92 - (ts - LAST) - 6); TMR92 = setTimeout(function () { TMR92 = 0; if (!RAF) RAF = requestAnimationFrame(loop); }, w92); return; }'),
 ('function wake(H) { if (H) { H.live = true; H.dirty = Math.max(H.dirty || 0, 1); } if (!RAF) RAF = requestAnimationFrame(loop); }',
  'var TMR92 = 0;\n'
  '  function wake(H) { if (H) { H.live = true; H.dirty = Math.max(H.dirty || 0, 1); } if (TMR92) { clearTimeout(TMR92); TMR92 = 0; } if (!RAF) RAF = requestAnimationFrame(loop); }'),
]
# 6. the setting's row, under Motion in Look and feel; the app's own scripts give it keys as they give Motion
ROW = [('<select id="setMotion"><option value="full">Full</option><option value="calm">Calm</option><option value="minimal">Minimal</option></select></label>',
        '<select id="setMotion"><option value="full">Full</option><option value="calm">Calm</option><option value="minimal">Minimal</option></select></label>\n'
        '        <label class="field"><span>Words over the cities <span class="muted small">(on a card they are the easiest to read)</span></span><select id="setPhxWords"><option value="strong">Stronger words</option><option value="card">On a card</option></select></label>'),
       ('var PILLS={setTheme:1,setMotion:1};', 'var PILLS={setTheme:1,setMotion:1,setPhxWords:1};')]
# 7. Phaistos's own name
NAME = [('return (n?"Ingenium calls you "+n:"No name given yet")', 'return (n?"Phaistos calls you "+n:"No name given yet")')]


def make(s):
    def rep(a, b, within=None):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("found %d times, not once: %r" % (n, a[:100]))
        s = s.replace(a, b)
    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("this is not Phaistos " + PREV)
    # 1 and 2: 3.89's gold block (its style and its key sound) gives its place to 3.92's style
    i = s.find('<style id="phx389-learn">')
    j = s.find('</script>', s.find('</style>', i)) + len('</script>')
    if i < 0 or s.count('<style id="phx389-learn">') != 1 or 'IngSound.play("keys")' not in s[i:j] or j - i > 9000:
        raise SystemExit("3.89's gold block is not as expected")
    s = s[:i] + STYLE + s[j:]
    for a, b in POOL + CLOCK + INST + ROW + NAME:
        rep(a, b)
    # 7. the version and What is new
    m0 = re.search(r'var NEW=\[\["%s", "([^"]+)"' % PREV, s)
    if not m0:
        raise SystemExit("the page's What is new does not open with a line of " + PREV)
    prev_en = m0.group(1)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, prev_en), 'var NEW=[' + "".join('["%s", "%s"], ' % (VER, e) for e in EN) + '["%s", "%s"' % (PREV, prev_en))
    key = '"%s":"' % prev_en
    at = [m.start() for m in re.finditer(re.escape(key), s)]
    if len(at) != len(ORDER):
        raise SystemExit("the %s line stands in %d word lists, not %d" % (PREV, len(at), len(ORDER)))
    m = re.search(r"un groupe à elle pour le Web(\s):", s)
    if not m:
        raise SystemExit("the French line of 3.89 is not as expected")
    for pos, lang in reversed(list(zip(at, ORDER))):
        lines = [x.replace("{c}", m.group(1)) for x in WORDS[lang]]
        if len(lines) != len(EN) or any('"' in x or "\\" in x or "\u2014" in x or "\u2013" in x for x in lines):
            raise SystemExit("a line would need escaping, or is missing, or holds a dash: " + lang)
        pairs = list(zip(EN, lines)) + set_pairs(lang)
        if any('"' in a or '"' in b or "\\" in b for a, b in pairs):
            raise SystemExit("a word would need escaping: " + lang)
        s = s[:pos] + "".join('"%s":"%s",' % (e, x) for e, x in pairs) + s[pos:]
    for e in EN:
        if s.count(e) != 1 + len(ORDER):
            raise SystemExit("a %s line stands %d times" % (VER, s.count(e)))
    if "phx389-learn" in s or "--rg-rim" in s:
        raise SystemExit("3.89's gold is still in the page")
    for e in SET_EN:
        if s.count('"%s":"' % e) != len(ORDER):
            raise SystemExit("the setting's words stand in %d word lists, not %d: %s" % (s.count('"%s":"' % e), len(ORDER), e))
    if 'id="setPhxWords"' not in s or s.count('data-phx-words') < 3:
        raise SystemExit("the words' setting is not in the page")
    if "Ingenium calls you" in s:
        raise SystemExit("Settings still names Ingenium")
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("Phaistos %s: %d bytes (was %d): Settings and the Guide without their gold, the heads whole at once, wider and taller, cooler, "
          "larger instruments, Phaistos's own name, What is new in eight languages" % (VER, len(out.encode("utf-8")), len(s.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

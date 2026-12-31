"""Phaistos 4.13, step 4: the Author Studio featured as Ingenium features its own (31 December 2026).

The owner's words (31 December 2026): "I want the Author Studio to be featured on the top bar of Phaistos and inside of the app in the
same way that it is featured inside of Ingenium." Ingenium shows its studio as a Studio key on the top bar, between Display and About,
and as a room of Settings, Author Studio, whose card opens it. Phaistos's studio (3.90) put its key on the top bar once, 400 ms after
the page loaded, before Display; when the top bar was drawn again on entering the app, the key was gone for good. Now, all of it
Phaistos's own and all of it inside the studio's own style and script (so Phaistos Full, which leaves the studio out, has none of it):
  1. the Studio key, between Display and About, put back whenever the top bar is drawn again;
  2. Settings, Author Studio: the room (Phaistos's copy of the rooms keeps it for the Master edition) and its card, The Author Studio,
     with Open the Author Studio and Edit words on the page;
  3. a step of its own in the tour, under Settings.
The lines it adds are in WORDS below, in Phaistos's seven other languages."""
import re

ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]
ROOM_OLD = ('{k:"author",t:"Author Studio",i:"author",says:"Your master edition\'s Author Studio, the room behind the rooms: Ingenium\'s words, '
            'names and look, its checks and errors, your own parts and its own page, every change kept and undoable.",ids:["wsStudio"],\n      '
            'when:function(){try{return typeof ING_HAS!=="function"||ING_HAS("author");}catch(e){return true;}}}')
SAYS = "Your Master edition's Author Studio, the room behind the rooms: Phaistos's words, names and look on every page, every change kept, listed and undoable."
ROOM_NEW = ('{k:"author",t:"Author Studio",i:"author",says:"' + SAYS + '",ids:["wsStudio"],\n      '
            'when:function(){try{return typeof ING_HAS!=="function"||ING_HAS("author")||window.PHX_EDITION==="master";}catch(e){return true;}}}')
DOOR = ("The room behind the rooms. Every word Phaistos shows, its names and its look change there, on every page; each change is kept, "
        "listed and undoable, and the studio as it stands can be kept as a version.")
TOUR = ("In your Master edition, the Author Studio has a key on the top bar and a room of its own in Settings. Point at any part of a page "
        "and it lifts; press it to rewrite it, move it, colour it or add your own words after it. Every change is kept, listed and "
        "undoable, and a version can be kept and come back to. Chats, notes and your fields are never changed.")
WORDS = {
 SAYS: ["L’Atelier de l’auteur de votre édition Master, la pièce derrière les pièces : les mots, les noms et l’apparence de Phaistos sur chaque page, chaque changement gardé, listé et réversible.",
        "Atelye otè edisyon Master ou a, pyès ki dèyè pyès yo: mo, non ak aparans Phaistos sou chak paj, chak chanjman kenbe, nan yon lis, epi ou ka defèt li.",
        "El Estudio de autor de tu edición Master, la sala detrás de las salas: las palabras, los nombres y el aspecto de Phaistos en cada página, cada cambio guardado, listado y reversible.",
        "O Estúdio de autor da sua edição Master, a sala por trás das salas: as palavras, os nomes e a aparência do Phaistos em cada página, cada mudança guardada, listada e reversível.",
        "Lo Studio d’autore della tua edizione Master, la stanza dietro le stanze: le parole, i nomi e l’aspetto di Phaistos su ogni pagina, ogni modifica conservata, elencata e annullabile.",
        "De Auteursstudio van je Master-editie, de kamer achter de kamers: de woorden, namen en het uiterlijk van Phaistos op elke pagina, elke wijziging bewaard, vermeld en terug te draaien.",
        "Das Autorenstudio deiner Master-Ausgabe, der Raum hinter den Räumen: die Wörter, Namen und das Aussehen von Phaistos auf jeder Seite, jede Änderung aufbewahrt, aufgelistet und umkehrbar."],
 DOOR: ["La pièce derrière les pièces. Chaque mot que Phaistos affiche, ses noms et son apparence s’y changent, sur chaque page ; chaque changement est gardé, listé et réversible, et l’atelier tel qu’il est peut être gardé comme version.",
        "Pyès ki dèyè pyès yo. Chak mo Phaistos montre, non li yo ak aparans li chanje la a, sou chak paj; chak chanjman rete, nan yon lis, epi ou ka defèt li, e ou ka kenbe atelye a jan li ye a kòm yon vèsyon.",
        "La sala detrás de las salas. Cada palabra que muestra Phaistos, sus nombres y su aspecto se cambian allí, en cada página; cada cambio se guarda, se lista y se puede deshacer, y el estudio tal como está se puede guardar como versión.",
        "A sala por trás das salas. Cada palavra que o Phaistos mostra, seus nomes e sua aparência mudam ali, em cada página; cada mudança fica guardada, listada e pode ser desfeita, e o estúdio do jeito que está pode ser guardado como versão.",
        "La stanza dietro le stanze. Ogni parola che Phaistos mostra, i suoi nomi e il suo aspetto si cambiano lì, su ogni pagina; ogni modifica è conservata, elencata e annullabile, e lo studio così com’è si può conservare come versione.",
        "De kamer achter de kamers. Elk woord dat Phaistos toont, zijn namen en zijn uiterlijk verander je daar, op elke pagina; elke wijziging wordt bewaard, vermeld en kan ongedaan worden gemaakt, en de studio zoals hij is kun je als versie bewaren.",
        "Der Raum hinter den Räumen. Jedes Wort, das Phaistos zeigt, seine Namen und sein Aussehen änderst du dort, auf jeder Seite; jede Änderung wird aufbewahrt, aufgelistet und lässt sich rückgängig machen, und das Studio, wie es ist, lässt sich als Version aufbewahren."],
 TOUR: ["Dans votre édition Master, l’Atelier de l’auteur a une touche dans la barre du haut et une pièce à lui dans Réglages. Pointez n’importe quelle partie d’une page : elle se soulève ; appuyez pour la réécrire, la déplacer, la colorer ou ajouter vos propres mots après elle. Chaque changement est gardé, listé et réversible, et une version peut être gardée puis retrouvée. Les discussions, les notes et vos champs ne sont jamais changés.",
        "Nan edisyon Master ou a, Atelye otè a gen yon bouton nan ba anwo a ak pwòp pyès pa l nan Reglaj. Montre nenpòt pati nan yon paj: li leve; peze l pou reekri l, deplase l, ba l koulè oswa ajoute pwòp mo pa w apre l. Chak chanjman rete, nan yon lis, epi ou ka defèt li, e ou ka kenbe yon vèsyon pou retounen ladan l. Pale yo, nòt yo ak chan ou yo pa janm chanje.",
        "En tu edición Master, el Estudio de autor tiene una tecla en la barra superior y una sala propia en Ajustes. Señala cualquier parte de una página y se eleva; púlsala para reescribirla, moverla, darle color o añadir tus propias palabras después. Cada cambio se guarda, se lista y se puede deshacer, y se puede guardar una versión y volver a ella. Las conversaciones, las notas y tus campos nunca cambian.",
        "Na sua edição Master, o Estúdio de autor tem uma tecla na barra superior e uma sala própria em Configurações. Aponte para qualquer parte de uma página e ela se eleva; pressione-a para reescrevê-la, movê-la, colori-la ou acrescentar suas próprias palavras depois dela. Cada mudança fica guardada, listada e pode ser desfeita, e uma versão pode ser guardada e retomada. As conversas, as notas e seus campos nunca mudam.",
        "Nella tua edizione Master, lo Studio d’autore ha un tasto nella barra in alto e una stanza tutta sua in Impostazioni. Indica una parte qualsiasi di una pagina e si solleva; premila per riscriverla, spostarla, colorarla o aggiungere parole tue dopo di essa. Ogni modifica è conservata, elencata e annullabile, e una versione si può conservare e ritrovare. Le chat, le note e i tuoi campi non cambiano mai.",
        "In je Master-editie heeft de Auteursstudio een toets in de bovenste balk en een eigen kamer in Instellingen. Wijs een deel van een pagina aan en het komt omhoog; druk erop om het te herschrijven, te verplaatsen, te kleuren of er je eigen woorden achter te zetten. Elke wijziging wordt bewaard, vermeld en kan ongedaan worden gemaakt, en een versie kun je bewaren en later terughalen. Gesprekken, notities en je velden veranderen nooit.",
        "In deiner Master-Ausgabe hat das Autorenstudio eine Taste in der oberen Leiste und einen eigenen Raum in den Einstellungen. Zeige auf einen Teil einer Seite, und er hebt sich; drücke ihn, um ihn neu zu schreiben, zu verschieben, einzufärben oder eigene Wörter dahinter zu setzen. Jede Änderung wird aufbewahrt, aufgelistet und lässt sich rückgängig machen, und eine Version lässt sich aufbewahren und wieder aufrufen. Unterhaltungen, Notizen und deine Felder ändern sich nie."],
}
KEY_OLD = ('    var tools = D.getElementById("topTools"), disp = D.getElementById("displayBtn");\n'
           '    if (tools && !D.getElementById("phxAuKey")) {\n'
           '      var k = h("button.cl-key#phxAuKey", { type: "button", title: "Author Studio", "aria-label": "Author Studio", onclick: function () { if (P.open) close(); else open(); } }, [svg(PEN), "Author Studio"]);\n'
           '      tools.insertBefore(k, disp && disp.parentNode === tools ? disp : tools.firstChild);\n'
           '    }\n')
KEY_NEW = '    placeKey(); door(); tourStep();\n'
FUNCS = r'''  /* ---------- 4.13: featured as Ingenium features its studio: the Studio key between Display and About, kept there; Settings, Author
     Studio, and its card; a step of its own in the tour. Her words (31 December 2026): "I want the Author Studio to be featured on the top
     bar of Phaistos and inside of the app in the same way that it is featured inside of Ingenium." ---------- */
  function placeKey() {
    var tools = D.getElementById("topTools"); if (!tools) return;
    var k = D.getElementById("phxAuKey");
    if (!k) k = h("button.cl-key#phxAuKey", { type: "button", title: "Author Studio", "aria-label": "Author Studio", onclick: function () { if (P.open) close(); else open(); } }, [svg(PEN), h("span.phx-au-kt", null, "Studio")]);
    var about = D.getElementById("aboutBtn"), disp = D.getElementById("displayBtn");
    var before = about && about.parentNode === tools ? about : (disp && disp.parentNode === tools ? disp.nextSibling : null);
    if (k.parentNode !== tools || k.nextSibling !== before) tools.insertBefore(k, before);
  }
  var DOOR = "The room behind the rooms. Every word Phaistos shows, its names and its look change there, on every page; each change is kept, listed and undoable, and the studio as it stands can be kept as a version.";
  function door() {
    var sec = D.getElementById("page-settings"); if (!sec || D.getElementById("wsStudio")) return;
    sec.appendChild(h("div.card#wsStudio", null, [h("div.au-door", null, [
      h("div.t", null, [h("h2", null, "The Author Studio"), h("p", null, DOOR)]),
      h("div.k", null, [
        h("button.btn.primary", { type: "button", onclick: function () { if (!P.open) open(); } }, "Open the Author Studio"),
        h("button.btn", { type: "button", onclick: function () { P.room = "page"; if (P.open) paint(); else open(); } }, "Edit words on the page")])])]));
  }
  var TOUR = "In your Master edition, the Author Studio has a key on the top bar and a room of its own in Settings. Point at any part of a page and it lifts; press it to rewrite it, move it, colour it or add your own words after it. Every change is kept, listed and undoable, and a version can be kept and come back to. Chats, notes and your fields are never changed.";
  function tourStep() {
    try {
      var T = W.ING_TOUR; if (!Array.isArray(T) || T.some(function (s) { return s && s.phxAu; })) return;
      var at = -1; T.forEach(function (s, i) { if (s && s.chap === "Settings") at = i; });
      if (at < 0) return;
      T.splice(at + 1, 0, { phxAu: 1, chap: "Settings", ring: "#rmT-settings-author", t: "✒️ The Author Studio", b: TOUR,
        go: function () { go("settings"); setTimeout(function () { var t = D.getElementById("rmT-settings-author"); if (t) t.click(); }, 350); } });
    } catch (e) { }
  }
'''
JOIN_ANCHOR = "  function join() {\n"
WATCH_OLD = "    lay(); watch();\n  }\n"
WATCH_NEW = "    lay(); watch();\n    setInterval(function () { placeKey(); door(); tourStep(); }, 1200);   /* 4.13: the top bar and Settings may be drawn again: the key and the card come back */\n  }\n"
CSS = r'''
/* 4.13: the Studio key between Display and About, as Ingenium's; Settings, Author Studio, its card (the card and keys take the page's own
   Day and Night looks in both palettes) */
#phxAuKey { display: inline-flex; align-items: center; }
#wsStudio .au-door { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 18px; }
#wsStudio .au-door .t { flex: 1 1 380px; min-width: 0; }
#wsStudio .au-door h2 { margin: 0 0 2px; }
#wsStudio .au-door p { margin: 0; color: var(--ink-2); }
#wsStudio .au-door .k { display: flex; flex-wrap: wrap; gap: 8px; }
'''


def apply(s, rep, fx):
    """s: the page; rep(old, new) replaces exactly once; fx(lang, text) gives a line as the word list keeps it. Returns the page."""
    rep(ROOM_OLD, ROOM_NEW)
    a = s[0].index('<script id="phx-au-js">'); b = s[0].index("</script>", a)
    js = s[0][a:b]
    for old, new in ((KEY_OLD, KEY_NEW), (WATCH_OLD, WATCH_NEW), (JOIN_ANCHOR, FUNCS + JOIN_ANCHOR)):
        if js.count(old) != 1:
            raise SystemExit("the studio's script: found %d times, not once: %r" % (js.count(old), old[:70]))
        js = js.replace(old, new)
    s[0] = s[0][:a] + js + s[0][b:]
    c = s[0].index('<style id="phx-au-css">'); d = s[0].index("</style>", c)
    s[0] = s[0][:d] + CSS + s[0][d:]
    return WORDS

"""Phaistos 3.89 (27 December 2026): The web in the side bar, the instruments in antique gold and calmer, the scroll's paper painted
again, and Settings and the Guide raised in gold.

The owner's words (27 December 2026):
- "I really like the "the web" section that contains the Browser and Clavis pages in the Lakay app and I want it replicated and
  applied to Ingenium's and Phaistos's side navigation bar as well"; asked where: "Under Studio".
- "I also don't like how white and light and bright the 3D instruments of Phaistos' pages are, please fix it"; of the previews:
  "Gold, deeper fittings".
- "Phaistos' Settings and Guide headers are far too short and need to match the rest of the app, please actually redesign both
  pages so that they better reflect the Phaistos and Ingenium apps"; of the preview of raised gold panels: "Yes, build them in".
- "please also make sure that these new 3D animations and designs are not overheating my devices and making my fans go louder."

What it does, each change found exactly once or the pass stops:
  1. The web: a group of its own just under Studio's keys, the Browser first, then Clavis's own key, which opens the browser with
     Clavis's tab in front; the key lit is the one whose tab is in front; the group folds as the others do (Ingenium's fold, r431);
     the runtime keeps Clavis's key in view (KEEP); the group's name in Phaistos's eight languages.
  2. The instruments: the marble and the ivory are antique gold (a brushed, veined gold, darker than the fittings), the tower's painted
     ground with them; the gold fittings deeper (a warmer gold, mirroring the sky less) and the pale gold deeper still.
  3. Calmer: when untouched for two seconds, the instruments draw at most 24 pictures a second (they drew 33), as the cities do; and
     they hold still while the window is not in front (a window put behind another), as the cities do; a touch or the window brought
     back wakes them at once. They still never rest while seen (her answer of 9 December, 3.36).
  4. The scroll: the engine gives each part that answers a press a material of its own once the instrument is built; the scroll
     painted its parchment and the rooms' names on the first one, which nothing showed, so its paper stayed blank white. It paints on
     the material its sheet wears.
  5. Settings and the Guide: their heads as tall as Mentes's (430 pixels on a computer; the phone's stacked head as before), their
     instruments as large as Mentes's (grown 1.78 times their place, not 1.42), and their search bars, tabs, keys, cards and chapters
     raised in gold: a gold rim, a lit edge and a shadow beneath; the keys lift under the pointer and sink when pressed, with Phaistos's
     own key sound; the chosen tab gold. Each by Day and by Night; under Minimal motion nothing moves.
  6. The version 3.89, and What is new: four lines for 3.89, in each of Phaistos's eight languages.

usage: python3 phaistos389.py <phaistos.html as released, 3.88> <phaistos.html, 3.89>
It reads nothing but the page it is given."""
import re, sys

PREV, VER = "3.88", "3.89"
PREV_EN = "Phaistos is nearly five megabytes lighter: it no longer carries files it never used. Everything works as before."
EN = [
    "The side bar has a group of its own for the web: The web, just under Studio, holds the Browser and Clavis. Clavis’s key opens the browser with Clavis’s tab in front, and the group folds away as the others do.",
    "The twelve instruments are no longer white: their marble and ivory are antique gold now, and their gold fittings are deeper, by Day and by Night. The library scroll shows its parchment and the rooms’ names again; its paper had stayed blank.",
    "Settings and the Guide open on heads as tall as Mentes’s, with larger instruments, and their search bars, tabs, cards and chapters are raised in gold: each lifts under the pointer and sinks with a key’s sound when pressed.",
    "The heads’ instruments draw at most 24 pictures a second, as their cities do, and hold still while Phaistos’s window is not in front, so the computer stays cooler.",
]
# {c}: the space French sets before a colon or a semicolon, the same as its own 3.88 line
WORDS = {
 "fr": ["La barre latérale a un groupe à elle pour le Web{c}: Le Web, juste sous Atelier, réunit Internet et Clavis. La touche de Clavis ouvre le navigateur avec l’onglet de Clavis devant, et le groupe se replie comme les autres.",
        "Les douze instruments ne sont plus blancs{c}: leur marbre et leur ivoire sont désormais d’or ancien, et leurs garnitures d’or sont plus profondes, de jour comme de nuit. Le rouleau de la bibliothèque montre de nouveau son parchemin et le nom des salles{c}; son papier était resté vierge.",
        "Les Réglages et le Guide s’ouvrent sur des en-têtes aussi hauts que celui de Mentes, avec des instruments plus grands, et leurs barres de recherche, onglets, cartes et chapitres sont en relief d’or{c}: chacun se soulève sous le pointeur et s’enfonce avec le son d’une touche quand on appuie.",
        "Les instruments des en-têtes dessinent au plus 24 images par seconde, comme leurs villes, et restent immobiles tant que la fenêtre de Phaistos n’est pas au premier plan, pour que l’ordinateur reste plus frais."],
 "ht": ["Ba bò a gen yon gwoup pa li pou wèb la: Wèb la, jis anba Atelye, gen Entènèt ak Clavis. Bouton Clavis la louvri navigatè a ak onglè Clavis la devan, epi gwoup la pliye tankou lòt yo.",
        "Douz enstriman yo pa blan ankò: mab ak ivwa yo se lò ansyen kounye a, epi garni lò yo pi fon, lajounen kou lannwit. Woulo bibliyotèk la montre pakchemen li ak non sal yo ankò; papye li te rete vid.",
        "Reglaj yo ak Gid la louvri sou tèt paj ki wo menm jan ak pa Mentes, ak pi gwo enstriman, epi ba rechèch yo, onglè yo, kat yo ak chapit yo leve an lò: chak leve anba pwentè a epi desann ak son yon bouton lè w peze l.",
        "Enstriman tèt paj yo desinen pou pi plis 24 imaj pa segonn, tankou vil yo, epi yo rete trankil toutotan fenèt Phaistos la pa devan, konsa òdinatè a rete pi fre."],
 "es": ["La barra lateral tiene un grupo propio para la web: La web, justo debajo de Estudio, reúne el Navegador y Clavis. La tecla de Clavis abre el navegador con la pestaña de Clavis delante, y el grupo se pliega como los demás.",
        "Los doce instrumentos ya no son blancos: su mármol y su marfil son ahora de oro antiguo, y sus guarniciones de oro son más profundas, de día y de noche. El rollo de la biblioteca vuelve a mostrar su pergamino y los nombres de las salas; su papel se había quedado en blanco.",
        "Los Ajustes y la Guía se abren con cabeceras tan altas como la de Mentes, con instrumentos más grandes, y sus barras de búsqueda, pestañas, tarjetas y capítulos se alzan en oro: cada uno se eleva bajo el puntero y se hunde con el sonido de una tecla al pulsarlo.",
        "Los instrumentos de las cabeceras dibujan como mucho 24 imágenes por segundo, como sus ciudades, y se quedan quietos mientras la ventana de Phaistos no está al frente, para que el ordenador se mantenga más fresco."],
 "pt": ["A barra lateral tem um grupo próprio para a web: A web, logo abaixo de Estúdio, reúne o Navegador e o Clavis. O botão do Clavis abre o navegador com a aba do Clavis na frente, e o grupo se recolhe como os outros.",
        "Os doze instrumentos não são mais brancos: seu mármore e seu marfim agora são de ouro antigo, e seus acabamentos de ouro são mais profundos, de dia e de noite. O rolo da biblioteca volta a mostrar seu pergaminho e os nomes das salas; seu papel tinha ficado em branco.",
        "As Configurações e o Guia abrem com cabeçalhos tão altos quanto o de Mentes, com instrumentos maiores, e suas barras de busca, abas, cartões e capítulos ficam em relevo de ouro: cada um se ergue sob o ponteiro e afunda com o som de um botão ao ser pressionado.",
        "Os instrumentos dos cabeçalhos desenham no máximo 24 imagens por segundo, como suas cidades, e ficam parados enquanto a janela do Phaistos não está à frente, para o computador ficar mais fresco."],
 "it": ["La barra laterale ha un gruppo tutto suo per il web: Il web, subito sotto Studio, riunisce il Browser e Clavis. Il tasto di Clavis apre il browser con la scheda di Clavis davanti, e il gruppo si ripiega come gli altri.",
        "I dodici strumenti non sono più bianchi: il loro marmo e il loro avorio sono ora d’oro antico, e le loro finiture d’oro sono più profonde, di giorno e di notte. Il rotolo della biblioteca mostra di nuovo la sua pergamena e i nomi delle stanze; la sua carta era rimasta bianca.",
        "Le Impostazioni e la Guida si aprono su intestazioni alte quanto quella di Mentes, con strumenti più grandi, e le loro barre di ricerca, schede, carte e capitoli sono in rilievo d’oro: ognuno si solleva sotto il puntatore e affonda con il suono di un tasto quando lo premi.",
        "Gli strumenti delle intestazioni disegnano al massimo 24 immagini al secondo, come le loro città, e restano fermi finché la finestra di Phaistos non è in primo piano, così il computer resta più fresco."],
 "nl": ["De zijbalk heeft een eigen groep voor het web: Het web, vlak onder Studio, bevat de Browser en Clavis. De knop van Clavis opent de browser met het tabblad van Clavis vooraan, en de groep klapt in zoals de andere.",
        "De twaalf instrumenten zijn niet meer wit: hun marmer en ivoor zijn nu oud goud, en hun gouden beslag is dieper, overdag en ’s nachts. De bibliotheekrol toont weer zijn perkament en de namen van de kamers; het papier was blanco gebleven.",
        "De Instellingen en de Gids openen op koppen zo hoog als die van Mentes, met grotere instrumenten, en hun zoekbalken, tabbladen, kaarten en hoofdstukken staan verheven in goud: elk komt omhoog onder de aanwijzer en zakt met het geluid van een knop wanneer je erop drukt.",
        "De instrumenten van de koppen tekenen hoogstens 24 beelden per seconde, net als hun steden, en staan stil zolang het venster van Phaistos niet vooraan staat, zodat de computer koeler blijft."],
 "de": ["Die Seitenleiste hat eine eigene Gruppe für das Web: Das Web, direkt unter Studio, enthält den Browser und Clavis. Die Taste von Clavis öffnet den Browser mit dem Tab von Clavis vorn, und die Gruppe klappt sich ein wie die anderen.",
        "Die zwölf Instrumente sind nicht mehr weiß: Ihr Marmor und ihr Elfenbein sind jetzt Altgold, und ihre goldenen Beschläge sind tiefer, bei Tag und bei Nacht. Die Bibliotheksrolle zeigt wieder ihr Pergament und die Namen der Räume; ihr Papier war leer geblieben.",
        "Die Einstellungen und die Anleitung öffnen sich auf Köpfen, so hoch wie der von Mentes, mit größeren Instrumenten, und ihre Suchleisten, Tabs, Karten und Kapitel sind in Gold erhaben: Jedes hebt sich unter dem Zeiger und senkt sich beim Drücken mit dem Klang einer Taste.",
        "Die Instrumente der Köpfe zeichnen höchstens 24 Bilder pro Sekunde, wie ihre Städte, und stehen still, solange das Fenster von Phaistos nicht vorn ist, damit der Computer kühler bleibt."],
}
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page
WEB = {"fr": "Le Web", "ht": "Wèb la", "es": "La web", "pt": "A web", "it": "Il web", "nl": "Het web", "de": "Das Web"}

# 1. The web (Ingenium's own modules as Phaistos carries them: r428, the browser; r430, Clavis; r431, the fold; and the runtime)
WEB_NAV = ('var par=nb.parentNode,lab=par.querySelector(\':scope > .grp-label[data-web]\'),eng=par.querySelector(\':scope > .nav-btn[data-page="engine"]\');'
           'if(!lab){lab=mk("div","grp-label",T.web);lab.setAttribute("data-web","1");lab.setAttribute("data-r431","The web");}'
           'var end=nb.nextElementSibling;while(end&&!(end.classList.contains("grp-label")&&end!==lab))end=end.nextElementSibling;'
           'var want=[lab,b].concat(eng?[eng]:[]),inOrder=true;for(var i=0;i<want.length;i++){var nx=i+1<want.length?want[i+1]:end;if(want[i].parentNode!==par||want[i].nextElementSibling!==nx){inOrder=false;break;}}'
           'if(!inOrder){want.forEach(function(x){par.insertBefore(x,end||null);});}'
           'if(!b.__r428on){b.__r428on=1;try{if(sec&&sec.classList.contains("active"))b.classList.add("active");}catch(e){}}'
           'sideMark();}'
           'function sideMark(){var b=D.querySelector(\'.nav-btn[data-page="browser"]\'),k=D.querySelector(\'.nav-btn[data-page="engine"]\');if(!b||!k)return;'
           'var on=!!(sec&&sec.classList.contains("active")),e=on&&VIEW==="engine";if(b.classList.contains("active")!==(on&&!e))b.classList.toggle("active",on&&!e);'
           'if(k.classList.contains("active")!==e)k.classList.toggle("active",e);if(e)k.setAttribute("aria-current","page");else k.removeAttribute("aria-current");}')
WEB_KEY = ('var KEY_IC=\'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="8" cy="12" r="3.6"/><path d="M11.6 12H21M18 12v3.2M15.2 12v2.2"/></svg>\';'
           'function sideKey(){var b=D.querySelector(\'.nav-btn[data-page="browser"]\');if(!b||!ok())return false;var k=D.querySelector(\'.nav-btn[data-page="engine"]\');'
           'if(!k){k=D.createElement("button");k.className="nav-btn";k.type="button";k.setAttribute("data-page","engine");k.title=T.name;k.innerHTML=KEY_IC;k.appendChild(D.createTextNode(T.name));'
           'k.addEventListener("click",function(e){e.preventDefault();e.stopPropagation();var br=B();try{W.go("browser");}catch(x){}if(br&&br.engineShow)br.engineShow("");});}'
           'if(b.nextElementSibling!==k)b.parentNode.insertBefore(k,b.nextElementSibling);return true;}'
           '(function seat(n){if(!sideKey()&&n<200)setTimeout(function(){seat(n+1);},300);})(0);')
# 2 and 3. the finish (antique gold with deeper fittings) and the calmer pace, at the head of the instruments' engine
FIN = ('if (W.PhxInst3D) return;\n'
       '  /* Phaistos 3.89: antique gold for the marble and the ivory, the fittings deeper; and calmer (see the pass phaistos_389) */\n'
       '  var FB = { a: "#5e4116", b: "#a77b30", veins: "rgba(255,214,140,.16)", metal: 1, rough: 0.44, coat: 0.12, face: "#7d5a24" };\n'
       '  function finBody() { var f = FB;\n'
       '    return new THREE.MeshPhysicalMaterial({ map: canvasTex("fin-gold", 512, 512, function (g, w, h) { noiseFill(g, w, h, f.a, f.b, 900, 11, 26); var r = rnd(5);\n'
       '        g.strokeStyle = f.veins; for (var j = 0; j < 9; j++) { g.lineWidth = 0.6 + r() * 1.4; g.beginPath(); var x = r() * w, y = 0; g.moveTo(x, y); while (y < h) { x += (r() - 0.5) * 30; y += 12 + r() * 20; g.lineTo(x, y); } g.stroke(); } }, true),\n'
       '      metalness: f.metal, roughness: f.rough, clearcoat: f.coat, clearcoatRoughness: 0.3 }); }\n'
       '  var AWAY = false; W.addEventListener("blur", function () { AWAY = true; });\n'
       '  W.addEventListener("focus", function () { AWAY = false; try { if (ACTIVE) wake(ACTIVE); } catch (e) {} });')
Z = ":not(#rg1):not(#rg2):not(#rg3):not(#rg4)"
P = ("html body #page-settings", "html body #page-guide")
def both(sel): return ",".join(p + " " + s + Z for p in P for s in sel.split("|"))
LEARN = ('<style id="phx389-learn">\n'
 '/* Phaistos 3.89: Settings and the Guide raised in gold (the owner\'s words: "please actually redesign both pages"; of the preview: "Yes, build them in") */\n'
 'html body #page-settings,html body #page-guide{--rg-rim:linear-gradient(135deg,#f6e2a4 0%,#c99a3e 22%,#8a5f1f 46%,#e9c878 64%,#b07f30 82%,#f3d999 100%);'
 '--rg-face:linear-gradient(180deg,#fffdf8,#f7efdd);--rg-face2:linear-gradient(180deg,#fdf6e6,#eddcb9);--rg-on:linear-gradient(180deg,#f6dc98,#c99a3e);--rg-ink:#3a2a12;--rg-onink:#2a1c06;'
 '--rg-hi:inset 0 1px 0 rgba(255,255,255,.8);--rg-drop:0 2px 0 rgba(122,84,24,.45),0 12px 26px rgba(60,44,20,.14);--rg-lift:0 3px 0 rgba(122,84,24,.55),0 16px 30px rgba(60,44,20,.22);'
 '--rg-sink:inset 0 2px 5px rgba(60,40,10,.3),0 1px 0 rgba(122,84,24,.45)}\n'
 'html body[data-theme="night"] #page-settings,html body[data-theme="night"] #page-guide{--rg-face:linear-gradient(180deg,#132650,#0b1833);--rg-face2:linear-gradient(180deg,#1a2f5e,#0f1f42);'
 '--rg-on:linear-gradient(180deg,#e9c878,#a97a2c);--rg-ink:#f3e6c4;--rg-onink:#1d1404;--rg-hi:inset 0 1px 0 rgba(255,236,190,.18);--rg-drop:0 2px 0 rgba(0,0,0,.45),0 14px 30px rgba(0,0,0,.42);'
 '--rg-lift:0 3px 0 rgba(0,0,0,.5),0 18px 34px rgba(0,0,0,.5),0 0 18px rgba(233,200,120,.16);--rg-sink:inset 0 2px 6px rgba(0,0,0,.55),0 1px 0 rgba(0,0,0,.4)}\n'
 '@media (min-width:861px){' + both(">.phx-plaque.phx-full") + '{min-height:430px !important;align-items:center !important}}\n'
 + both("#setConsole|.rm-bar:not(#setConsole .rm-bar)|.card|.gt2|.gt2-start|.ih-entrylv") + '{border:1.5px solid transparent !important;background:var(--rg-face) padding-box,var(--rg-rim) border-box !important;box-shadow:var(--rg-hi),var(--rg-drop) !important}\n'
 + both(".rm-tab|.rm-allkey|.dx-tab|.tour-entry-chap|.st-tile.rm-shut") + '{border:1px solid transparent !important;background:var(--rg-face2) padding-box,var(--rg-rim) border-box !important;color:var(--rg-ink) !important;'
 'box-shadow:var(--rg-hi),var(--rg-drop) !important;transition:transform .2s cubic-bezier(.34,1.4,.64,1),box-shadow .2s ease !important}\n'
 + both(".rm-tab:hover|.rm-allkey:hover|.dx-tab:hover|.tour-entry-chap:hover|.st-tile.rm-shut:hover") + '{transform:translateY(-2px) !important;box-shadow:var(--rg-hi),var(--rg-lift) !important}\n'
 + both(".rm-tab:active|.rm-allkey:active|.dx-tab:active|.tour-entry-chap:active|.st-tile.rm-shut:active") + '{transform:translateY(1px) scale(.99) !important;box-shadow:var(--rg-sink) !important}\n'
 + both('.rm-tab[aria-selected="true"]|.rm-tab.on|.dx-tab[aria-selected="true"]|.dx-tab.on') + '{background:var(--rg-on) padding-box,var(--rg-rim) border-box !important;color:var(--rg-onink) !important}\n'
 + both(".st-disc") + '{background:radial-gradient(circle at 35% 30%,#fff3cf,#e2b85c 55%,#9a6b22) !important;box-shadow:inset 0 1px 0 rgba(255,255,255,.6),0 2px 4px rgba(60,40,10,.3) !important;color:#2a1c06 !important}\n'
 'body[data-motion="minimal"] #page-settings *,body[data-motion="minimal"] #page-guide *{transition:none !important}\n'
 '@media (prefers-reduced-motion:reduce){#page-settings *,#page-guide *{transition:none !important}}\n'
 '</style>\n'
 '<script>(function(){var W=window,D=document;D.addEventListener("pointerdown",function(e){var k=e.target&&e.target.closest&&e.target.closest("#page-settings .rm-tab,#page-guide .rm-tab,#page-settings .rm-allkey,#page-guide .rm-allkey,#page-settings .st-th,#page-guide .tour-entry-chap");'
 'if(!k)return;try{if(W.IngSound&&IngSound.play)IngSound.play("keys");}catch(x){}},true);})();</script>\n')


def make(s):
    def rep(a, b):
        nonlocal s
        n = s.count(a)
        if n != 1:
            raise SystemExit("expected once, found %d: %r" % (n, a[:100]))
        s = s.replace(a, b)
    if '<meta name="phaistos-build" content="%s">' % PREV not in s:
        raise SystemExit("this is not Phaistos %s" % PREV)
    # 1. The web
    rep("if(nb.nextSibling!==b){nb.parentNode.insertBefore(b,nb.nextSibling);try{if(sec&&sec.classList.contains(\"active\"))b.classList.add(\"active\");}catch(e){}}}", WEB_NAV)
    rep('function paint(){if(!sec)return;renderTabs();renderRow();renderFavBar();renderView();layout();}', 'function paint(){if(!sec)return;renderTabs();renderRow();renderFavBar();renderView();layout();try{sideMark();}catch(e){}}')
    rep('var r=og.apply(this,arguments);try{seen();}catch(e){}return r;};', 'var r=og.apply(this,arguments);try{seen();}catch(e){}try{sideMark();}catch(e){}return r;};')
    rep('var T={name:"Browser",', 'var T={web:"The web",name:"Browser",')
    rep('W.IngClavisEngine={state:function(){return state;}', WEB_KEY + 'W.IngClavisEngine={state:function(){return state;}')
    # last in the fold's list: its second entry is Learn, which orders Learn's keys under its own name (order(), GROUPS[1])
    rep('{name:"Your models",re:/^\\s*your models\\s*$/i,key:"modelsFolded",box:"dockModels"}];', '{name:"Your models",re:/^\\s*your models\\s*$/i,key:"modelsFolded",box:"dockModels"},{name:"The web",re:/^\\s*the web\\s*$/i,key:"webFolded"}];')
    rep('var KEEP = { home: 1, chat: 1, code: 1, browser: 1, models: 1, blend: 1, guide: 1, settings: 1, instrumenta: 1 };', 'var KEEP = { home: 1, chat: 1, code: 1, browser: 1, engine: 1, models: 1, blend: 1, guide: 1, settings: 1, instrumenta: 1 };')
    # 2. the finish
    rep('if (W.PhxInst3D) return;', FIN)
    rep('marble: function () { return new THREE.MeshPhysicalMaterial({ map: canvasTex("marble"', 'marble: function () { if (FB) return finBody(); return new THREE.MeshPhysicalMaterial({ map: canvasTex("marble"')
    rep('ivory: function () { return new THREE.MeshPhysicalMaterial({ color: 0xeee2c8', 'ivory: function () { if (FB) return finBody(); return new THREE.MeshPhysicalMaterial({ color: 0xeee2c8')
    rep('pale: function () { return new THREE.MeshPhysicalMaterial({ color: 0xf5cf86', 'pale: function () { return new THREE.MeshPhysicalMaterial({ color: 0xb98232')
    rep('gold: function (r) { return new THREE.MeshPhysicalMaterial({ color: 0xffb54a, metalness: 1, roughness: r == null ? 0.22 : r, clearcoat: 0.25, clearcoatRoughness: 0.2 }); },',
        'gold: function (r) { return new THREE.MeshPhysicalMaterial({ color: 0xd8963a, metalness: 1, roughness: r == null ? 0.3 : r, clearcoat: 0.25, clearcoatRoughness: 0.2, envMapIntensity: 0.75 }); },')
    rep('x.fillStyle = "#f1ede4"; x.fillRect(0, 0, W0, H0);', 'x.fillStyle = FB.face; x.fillRect(0, 0, W0, H0);')
    # 3. calmer
    rep('if (Date.now() - INTER > 2000 && !(H.dirty > 0) && LAST && ts - LAST < 30) { RAF = requestAnimationFrame(loop); return; }',
        'if (Date.now() - INTER > 2000 && !(H.dirty > 0) && LAST && ts - LAST < 41) { RAF = requestAnimationFrame(loop); return; }')
    rep('RAF = 0; var H = ACTIVE; if (!H || !H.seen || D.hidden) return;', 'RAF = 0; var H = ACTIVE; if (!H || !H.seen || D.hidden) return; if (AWAY && Date.now() - INTER > 2000) { LAST = 0; return; }')
    # 4. the scroll
    rep('function paint() { var nm = roomNames(ctx.pg), k = nm.join("|") + "|" + cur; if (tex && tex.__k === k) return; names = nm;',
        'function paint() { var nm = roomNames(ctx.pg), k = nm.join("|") + "|" + cur, wear = (sheet && sheet.material) || pap; if (tex && tex.__k === k) { if (wear.map !== tex) { wear.map = tex; wear.needsUpdate = true; } return; } names = nm;')
    rep('tex.__k = k; pap.map = tex; pap.needsUpdate = true; }', 'tex.__k = k; pap.map = tex; pap.needsUpdate = true; if (wear !== pap) { wear.map = tex; wear.needsUpdate = true; } }')
    # 5. Settings and the Guide
    rep('guide: { head: ".phx-plaque", spot: ".phx-pl-art", list: ["pharos", "scroll", "disc"], kind: "rooms", grow: 1.42 }', 'guide: { head: ".phx-plaque", spot: ".phx-pl-art", list: ["pharos", "scroll", "disc"], kind: "rooms", grow: 1.78 }')
    rep('settings: { head: ".phx-plaque", spot: ".phx-pl-art", list: ["winds", "sundial", "balance"], kind: "rooms", grow: 1.42 }', 'settings: { head: ".phx-plaque", spot: ".phx-pl-art", list: ["winds", "sundial", "balance"], kind: "rooms", grow: 1.78 }')
    i = s.rfind("</body>")
    if i < 0 or s.count("</body>") < 1:
        raise SystemExit("the page has no end of its body")
    s = s[:i] + LEARN + s[i:]
    # 6. the version and What is new
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, PREV_EN), 'var NEW=[' + "".join('["%s", "%s"], ' % (VER, e) for e in EN) + '["%s", "%s"' % (PREV, PREV_EN))
    key = '"%s":"' % PREV_EN
    at = [m.start() for m in re.finditer(re.escape(key), s)]
    if len(at) != len(ORDER):
        raise SystemExit("the 3.88 line stands in %d word lists, not %d" % (len(at), len(ORDER)))
    m = re.search(r"mégaoctets(\s):", s[at[0] + len(key):at[0] + len(key) + 200])
    if not m:
        raise SystemExit("the French 3.88 line is not as expected")
    for pos, lang in reversed(list(zip(at, ORDER))):
        lines = [x.replace("{c}", m.group(1)) for x in WORDS[lang]]
        if any('"' in x or "\\" in x for x in lines):
            raise SystemExit("a line would need escaping: " + lang)
        s = s[:pos] + "".join('"%s":"%s",' % (e, x) for e, x in zip(EN, lines)) + s[pos:]
    # ... and The web's own name, set in each list before its line "In your order:"
    k2 = '"In your order:":"'
    at = [m2.start() for m2 in re.finditer(re.escape(k2), s)]
    if len(at) != len(ORDER):
        raise SystemExit("'In your order:' stands in %d word lists, not %d" % (len(at), len(ORDER)))
    for pos, lang in reversed(list(zip(at, ORDER))):
        s = s[:pos] + '"The web":"%s",' % WEB[lang] + s[pos:]
    # the checks
    for e in EN:
        if s.count(e) != 1 + len(ORDER):
            raise SystemExit("a 3.89 line stands %d times" % s.count(e))
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("Phaistos %s: %d bytes (was %d): The web, the instruments in antique gold and calmer, the scroll, Settings and the Guide raised in gold, What is new in eight languages" % (
        VER, len(out.encode("utf-8")), len(s.encode("utf-8"))))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

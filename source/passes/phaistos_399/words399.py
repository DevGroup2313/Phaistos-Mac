"""The words of Opes's programs beside Blender (9.04; Phaistos 3.99), in French, Haitian Creole (a best effort), Spanish, Portuguese,
Italian, Dutch and German, in each list's own voice (vous; tú; você; tu; je; du).
X: whole lines. P: lines with parts that change ({#} a number, {w} words kept as written, {s} words translated in turn, {d} a date)."""
L = ("fr", "ht", "es", "pt", "it", "nl", "de")
NB = "\u00a0"


def w(*a):
    assert len(a) == 7, a
    return dict(zip(L, a))


X = {
    "From KDE's own server, download.kde.org, which sends each download on to one of KDE's mirrors: its size and fingerprint, written into Opes from KDE's own list, decide. On a Mac, KDE's signature is checked too.": w(
        "Depuis le serveur de KDE, download.kde.org, qui confie chaque téléchargement à l’un de ses miroirs" + NB + ": sa taille et son empreinte, écrites dans Opes d’après la liste de KDE, décident. Sur un Mac, la signature de KDE est aussi vérifiée.",
        "Soti nan sèvè KDE a, download.kde.org, ki voye chak telechajman bay youn nan miwa KDE yo: gwosè li ak anprent li, ki ekri nan Opes dapre lis KDE a, se yo ki deside. Sou yon Mac, yo verifye siyati KDE a tou.",
        "Desde el servidor de KDE, download.kde.org, que pasa cada descarga a uno de sus espejos: su tamaño y su huella, escritos en Opes según la lista de KDE, deciden. En un Mac también se comprueba la firma de KDE.",
        "Do servidor da KDE, download.kde.org, que passa cada download a um dos seus espelhos: o tamanho e a impressão digital, escritos no Opes a partir da lista da KDE, decidem. Num Mac, a assinatura da KDE também é verificada.",
        "Dal server di KDE, download.kde.org, che affida ogni scaricamento a uno dei suoi mirror: decidono la dimensione e l’impronta, scritte in Opes dall’elenco di KDE. Su un Mac si controlla anche la firma di KDE.",
        "Van de eigen server van KDE, download.kde.org, die elke download doorgeeft aan een van de spiegels van KDE: de grootte en de vingerafdruk, in Opes geschreven uit de eigen lijst van KDE, beslissen. Op een Mac wordt ook de handtekening van KDE gecontroleerd.",
        "Vom eigenen Server von KDE, download.kde.org, der jeden Download an einen der Spiegel von KDE weitergibt: Größe und Fingerabdruck, in Opes aus der eigenen Liste von KDE geschrieben, entscheiden. Auf einem Mac wird auch die Signatur von KDE geprüft."),
    "From Inkscape's own server, media.inkscape.org, checked against the fingerprint Inkscape lists beside each file. On a Mac, Inkscape's signature is checked too; on Windows, Windows's own installer unpacks Inkscape's signed package into Opes's folder, and nothing is installed.": w(
        "Depuis le serveur d’Inkscape, media.inkscape.org, vérifié avec l’empreinte qu’Inkscape publie à côté de chaque fichier. Sur un Mac, la signature d’Inkscape est aussi vérifiée" + NB + "; sous Windows, l’installateur de Windows déballe le paquet signé d’Inkscape dans le dossier d’Opes, et rien n’est installé.",
        "Soti nan sèvè Inkscape a, media.inkscape.org, verifye ak anprent Inkscape pibliye bò chak fichye. Sou yon Mac, yo verifye siyati Inkscape a tou; sou Windows, enstalatè Windows la menm debale pakè siyen Inkscape a nan dosye Opes la, e anyen pa enstale.",
        "Desde el servidor de Inkscape, media.inkscape.org, comprobado con la huella que Inkscape publica junto a cada archivo. En un Mac también se comprueba la firma de Inkscape; en Windows, el propio instalador de Windows desempaqueta el paquete firmado de Inkscape en la carpeta de Opes, y no se instala nada.",
        "Do servidor do Inkscape, media.inkscape.org, verificado com a impressão digital que o Inkscape publica ao lado de cada arquivo. Num Mac, a assinatura do Inkscape também é verificada; no Windows, o próprio instalador do Windows desempacota o pacote assinado do Inkscape na pasta do Opes, e nada é instalado.",
        "Dal server di Inkscape, media.inkscape.org, controllato con l’impronta che Inkscape pubblica accanto a ogni file. Su un Mac si controlla anche la firma di Inkscape; su Windows, il programma di installazione di Windows stesso apre il pacchetto firmato di Inkscape nella cartella di Opes, e non si installa nulla.",
        "Van de eigen server van Inkscape, media.inkscape.org, gecontroleerd met de vingerafdruk die Inkscape naast elk bestand vermeldt. Op een Mac wordt ook de handtekening van Inkscape gecontroleerd; op Windows pakt het eigen installatieprogramma van Windows het ondertekende pakket van Inkscape uit in de map van Opes, en wordt er niets geïnstalleerd.",
        "Vom eigenen Server von Inkscape, media.inkscape.org, geprüft mit dem Fingerabdruck, den Inkscape neben jeder Datei angibt. Auf einem Mac wird auch die Signatur von Inkscape geprüft; unter Windows packt das eigene Installationsprogramm von Windows das signierte Paket von Inkscape in den Ordner von Opes aus, und nichts wird installiert."),
    "FFmpeg's makers publish its source only. On a Mac, Opes gets the build signed by Martin Riedl, for Apple silicon and Intel; on Windows, the build by gyan.dev, which FFmpeg's own page names. Each is checked against its builder's fingerprint.": w(
        "Les auteurs de FFmpeg ne publient que son code source. Sur un Mac, Opes prend la version signée par Martin Riedl, pour Apple silicon et Intel" + NB + "; sous Windows, celle de gyan.dev, que la page de FFmpeg nomme. Chacune est vérifiée avec l’empreinte de celui qui l’a construite.",
        "Moun ki fè FFmpeg yo pibliye sèlman kòd sous li. Sou yon Mac, Opes pran vèsyon Martin Riedl siyen an, pou Apple silicon ak Intel; sou Windows, vèsyon gyan.dev la, ke paj FFmpeg la menm nonmen. Yo verifye chak ak anprent moun ki konstwi l la.",
        "Los autores de FFmpeg solo publican su código fuente. En un Mac, Opes toma la compilación firmada por Martin Riedl, para Apple silicon e Intel; en Windows, la de gyan.dev, que la propia página de FFmpeg nombra. Cada una se comprueba con la huella de quien la compiló.",
        "Os autores do FFmpeg publicam só o código-fonte. Num Mac, o Opes pega a compilação assinada por Martin Riedl, para Apple silicon e Intel; no Windows, a do gyan.dev, que a própria página do FFmpeg cita. Cada uma é verificada com a impressão digital de quem a compilou.",
        "Gli autori di FFmpeg pubblicano solo il codice sorgente. Su un Mac, Opes prende la versione firmata da Martin Riedl, per Apple silicon e Intel; su Windows, quella di gyan.dev, che la pagina stessa di FFmpeg indica. Ognuna è controllata con l’impronta di chi l’ha compilata.",
        "De makers van FFmpeg publiceren alleen de broncode. Op een Mac haalt Opes de door Martin Riedl ondertekende versie, voor Apple silicon en Intel; op Windows die van gyan.dev, die de eigen pagina van FFmpeg noemt. Elk wordt gecontroleerd met de vingerafdruk van wie hem bouwde.",
        "Die Macher von FFmpeg veröffentlichen nur den Quellcode. Auf einem Mac holt Opes den von Martin Riedl signierten Build, für Apple Silicon und Intel; unter Windows den von gyan.dev, den die eigene Seite von FFmpeg nennt. Jeder wird mit dem Fingerabdruck seines Erstellers geprüft."),
    "From npm's own registry, run by Node.js from nodejs.org, which Opes keeps for it alone, in its folder. Node.js is checked against its makers' fingerprint list, and npm checks each package against the registry's.": w(
        "Depuis le registre de npm, lancé par Node.js de nodejs.org, qu’Opes garde pour lui seul, dans son dossier. Node.js est vérifié avec la liste d’empreintes de ses auteurs, et npm vérifie chaque paquet avec celle du registre.",
        "Soti nan rejis npm la, li mache ak Node.js ki soti nan nodejs.org, ke Opes kenbe pou li sèlman, nan dosye li. Yo verifye Node.js ak lis anprent moun ki fè l yo, e npm verifye chak pakè ak anprent rejis la.",
        "Desde el registro de npm, ejecutado por Node.js de nodejs.org, que Opes guarda solo para él, en su carpeta. Node.js se comprueba con la lista de huellas de sus autores, y npm comprueba cada paquete con la del registro.",
        "Do registro do npm, executado pelo Node.js de nodejs.org, que o Opes guarda só para ele, na sua pasta. O Node.js é verificado com a lista de impressões digitais dos seus autores, e o npm verifica cada pacote com a do registro.",
        "Dal registro di npm, eseguito da Node.js di nodejs.org, che Opes tiene solo per lui, nella sua cartella. Node.js è controllato con l’elenco delle impronte dei suoi autori, e npm controlla ogni pacchetto con quella del registro.",
        "Uit het eigen register van npm, uitgevoerd door Node.js van nodejs.org, dat Opes alleen daarvoor bewaart, in de eigen map. Node.js wordt gecontroleerd met de lijst met vingerafdrukken van de makers, en npm controleert elk pakket met die van het register.",
        "Aus der eigenen Registry von npm, ausgeführt von Node.js von nodejs.org, das Opes allein dafür in seinem Ordner behält. Node.js wird mit der Fingerabdruckliste seiner Macher geprüft, und npm prüft jedes Paket mit der der Registry."),
    "Models made lighter for live pages: their meshes packed, their textures made WebP.": w(
        "Des modèles allégés pour les pages vivantes" + NB + ": leurs maillages compactés, leurs textures en WebP.",
        "Modèl ki vin pi lejè pou paj vivan yo: maya yo konprese, teksti yo an WebP.",
        "Modelos más ligeros para las páginas vivas: sus mallas compactadas, sus texturas en WebP.",
        "Modelos mais leves para as páginas vivas: as malhas compactadas, as texturas em WebP.",
        "Modelli più leggeri per le pagine vive: le loro mesh compattate, le loro texture in WebP.",
        "Modellen lichter gemaakt voor levende pagina’s: hun meshes ingepakt, hun texturen als WebP.",
        "Modelle leichter gemacht für lebendige Seiten: ihre Meshes gepackt, ihre Texturen als WebP."),
    "GIMP comes in a later build. Krita already paints and retouches photos in Opes.": w(
        "GIMP viendra dans une version ultérieure. Krita peint et retouche déjà les photos dans Opes.",
        "GIMP ap vini nan yon vèsyon pita. Krita deja pentire e retouche foto nan Opes.",
        "GIMP llegará en una versión posterior. Krita ya pinta y retoca fotos en Opes.",
        "O GIMP vem numa versão posterior. O Krita já pinta e retoca fotos no Opes.",
        "GIMP arriverà in una versione successiva. Krita già dipinge e ritocca le foto in Opes.",
        "GIMP komt in een latere versie. Krita schildert en retoucheert al foto’s in Opes.",
        "GIMP kommt in einem späteren Build. Krita malt und retuschiert in Opes schon Fotos."),
    "Open Krita": w("Ouvrir Krita", "Louvri Krita", "Abrir Krita", "Abrir o Krita", "Apri Krita", "Krita openen", "Krita öffnen"),
    "Open Inkscape": w("Ouvrir Inkscape", "Louvri Inkscape", "Abrir Inkscape", "Abrir o Inkscape", "Apri Inkscape", "Inkscape openen", "Inkscape öffnen"),
    "Make a drawing a picture": w("Faire d’un dessin une image", "Fè yon desen tounen yon imaj", "Convertir un dibujo en imagen", "Transformar um desenho em imagem", "Fare di un disegno un’immagine", "Een tekening een afbeelding maken", "Aus einer Zeichnung ein Bild machen"),
    "Make a film in Made in Opes": w("Faire un film dans Fait dans Opes", "Fè yon fim nan Fèt nan Opes", "Hacer una película en Hecho en Opes", "Fazer um filme em Feito no Opes", "Fai un film in Fatto in Opes", "Een film maken in Gemaakt in Opes", "Einen Film machen (In Opes gemacht)"),
    "Make a model lighter": w("Alléger un modèle", "Fè yon modèl vin pi lejè", "Aligerar un modelo", "Deixar um modelo mais leve", "Alleggerire un modello", "Een model lichter maken", "Ein Modell leichter machen"),
    "The picture is beside the drawing.": w("L’image est à côté du dessin.", "Imaj la bò desen an.", "La imagen está junto al dibujo.", "A imagem está ao lado do desenho.", "L’immagine è accanto al disegno.", "De afbeelding staat naast de tekening.", "Das Bild liegt neben der Zeichnung."),
    "It could not be made.": w("Elle n’a pas pu être faite.", "Li pa t ka fèt.", "No se pudo hacer.", "Não foi possível fazê-la.", "Non è stato possibile farla.", "Het kon niet worden gemaakt.", "Es konnte nicht gemacht werden."),
    "Open a work that has both its pictures, then press A film from Day to Night.": w(
        "Ouvrez une œuvre qui a ses deux images, puis appuyez sur Un film du Jour à la Nuit.",
        "Louvri yon travay ki gen de imaj li yo, epi peze Yon fim soti Jou rive Nwit.",
        "Abre una obra que tenga sus dos imágenes y pulsa Una película del Día a la Noche.",
        "Abra uma obra que tenha as duas imagens e pressione Um filme do Dia para a Noite.",
        "Apri un’opera che abbia entrambe le immagini, poi premi Un film dal Giorno alla Notte.",
        "Open een werk met beide afbeeldingen en druk dan op Een film van Dag naar Nacht.",
        "Öffne ein Werk mit beiden Bildern und drück dann Ein Film vom Tag zur Nacht."),
    "It was not made lighter.": w("Il n’a pas été allégé.", "Li pa t vin pi lejè.", "No se aligeró.", "Não ficou mais leve.", "Non è stato alleggerito.", "Het is niet lichter gemaakt.", "Es wurde nicht leichter gemacht."),
    "Where it comes from": w("D’où il vient", "Kote li soti", "De dónde viene", "De onde vem", "Da dove viene", "Waar het vandaan komt", "Woher es kommt"),
    "See the film": w("Voir le film", "Gade fim nan", "Ver la película", "Ver o filme", "Vedi il film", "De film bekijken", "Den Film ansehen"),
    "Make the film again": w("Refaire le film", "Refè fim nan", "Hacer la película de nuevo", "Fazer o filme de novo", "Rifai il film", "De film opnieuw maken", "Den Film neu machen"),
    "A film from Day to Night": w("Un film du Jour à la Nuit", "Yon fim soti Jou rive Nwit", "Una película del Día a la Noche", "Um filme do Dia para a Noite", "Un film dal Giorno alla Notte", "Een film van Dag naar Nacht", "Ein Film vom Tag zur Nacht"),
    "FFmpeg is making the film…": w("FFmpeg fait le film…", "FFmpeg ap fè fim nan…", "FFmpeg está haciendo la película…", "O FFmpeg está fazendo o filme…", "FFmpeg sta facendo il film…", "FFmpeg maakt de film…", "FFmpeg macht den Film…"),
    "The film is made: it is beside the work's pictures.": w(
        "Le film est fait" + NB + ": il est à côté des images de l’œuvre.", "Fim nan fèt: li bò imaj travay la.", "La película está hecha: está junto a las imágenes de la obra.",
        "O filme está pronto: está ao lado das imagens da obra.", "Il film è fatto: è accanto alle immagini dell’opera.", "De film is gemaakt: hij staat naast de afbeeldingen van het werk.",
        "Der Film ist fertig: Er liegt neben den Bildern des Werks."),
    "It was not made.": w("Il n’a pas été fait.", "Li pa t fèt.", "No se hizo.", "Não foi feito.", "Non è stato fatto.", "Het is niet gemaakt.", "Er wurde nicht gemacht."),
    "A film needs both its pictures, by Day and by Night.": w(
        "Un film demande ses deux images, de Jour et de Nuit.", "Yon fim bezwen de imaj li yo, Lajounen ak Lannwit.", "Una película necesita sus dos imágenes, de Día y de Noche.",
        "Um filme precisa das duas imagens, de Dia e de Noite.", "Un film ha bisogno di entrambe le immagini, di Giorno e di Notte.", "Een film heeft beide afbeeldingen nodig, overdag en ’s nachts.",
        "Ein Film braucht beide Bilder, bei Tag und bei Nacht."),
    "Open in Krita": w("Ouvrir dans Krita", "Louvri nan Krita", "Abrir en Krita", "Abrir no Krita", "Apri in Krita", "Openen in Krita", "In Krita öffnen"),
    "Krita opens the picture.": w("Krita ouvre l’image.", "Krita ap louvri imaj la.", "Krita abre la imagen.", "O Krita abre a imagem.", "Krita apre l’immagine.", "Krita opent de afbeelding.", "Krita öffnet das Bild."),
    "It could not be shown.": w("Il n’a pas pu être montré.", "Li pa t ka montre.", "No se pudo mostrar.", "Não foi possível mostrá-lo.", "Non è stato possibile mostrarlo.", "Het kon niet worden getoond.", "Es konnte nicht gezeigt werden."),
}
P = [
    ("Remove {w} from this computer? Its folder goes with it.", w(
        "Retirer {w} de cet ordinateur" + NB + "? Son dossier part avec lui.", "Retire {w} sou òdinatè sa a? Dosye li ale avè l.", "¿Quitar {w} de este ordenador? Su carpeta se va con él.",
        "Remover {w} deste computador? A pasta vai junto.", "Togliere {w} da questo computer? La sua cartella se ne va con lui.", "{w} van deze computer verwijderen? De map gaat mee.",
        "{w} von diesem Computer entfernen? Sein Ordner geht mit.")),
    ("{w} opens in its own window.", w("{w} s’ouvre dans sa propre fenêtre.", "{w} ap louvri nan pwòp fenèt li.", "{w} se abre en su propia ventana.", "O {w} abre na própria janela.",
                                       "{w} si apre nella sua finestra.", "{w} opent in een eigen venster.", "{w} öffnet sich in seinem eigenen Fenster.")),
    ("{w} is not kept on this computer yet: press Get it.", w(
        "{w} n’est pas encore gardé sur cet ordinateur" + NB + ": appuyez sur L’obtenir.", "{w} poko sou òdinatè sa a: peze Jwenn li.", "{w} aún no está en este ordenador: pulsa Conseguirlo.",
        "O {w} ainda não está neste computador: pressione Obter.", "{w} non è ancora su questo computer: premi Prendilo.", "{w} staat nog niet op deze computer: druk op Ophalen.",
        "{w} ist noch nicht auf diesem Computer: Drück Holen.")),
    ("{w} comes to this computer app in a coming build.", w(
        "{w} arrive dans l’app de l’ordinateur dans une prochaine version.", "{w} ap vini nan app òdinatè a nan yon pwochen vèsyon.", "{w} llega a la app del ordenador en una próxima versión.",
        "O {w} chega ao app do computador numa próxima versão.", "{w} arriva nell’app del computer in una prossima versione.", "{w} komt naar de computer-app in een volgende versie.",
        "{w} kommt in einem nächsten Build in die Computer-App.")),
    ("The lighter model is beside the first one: {#}% of its size.", w(
        "Le modèle allégé est à côté du premier" + NB + ": {#}" + NB + "% de sa taille.", "Modèl ki pi lejè a bò premye a: {#}% gwosè li.", "El modelo más ligero está junto al primero: {#} % de su tamaño.",
        "O modelo mais leve está ao lado do primeiro: {#}% do tamanho.", "Il modello più leggero è accanto al primo: {#}% della sua dimensione.", "Het lichtere model staat naast het eerste: {#}% van de grootte.",
        "Das leichtere Modell liegt neben dem ersten: {#} % seiner Größe.")),
    ("Made by FFmpeg on {d}.", w("Fait par FFmpeg le {d}.", "FFmpeg fè l {d}.", "Hecho por FFmpeg el {d}.", "Feito pelo FFmpeg em {d}.", "Fatto da FFmpeg il {d}.", "Gemaakt door FFmpeg op {d}.", "Gemacht von FFmpeg am {d}.")),
    ("It could not be made: {s}", w("Elle n’a pas pu être faite" + NB + ": {s}", "Li pa t ka fèt: {s}", "No se pudo hacer: {s}", "Não foi possível fazê-la: {s}", "Non è stato possibile farla: {s}", "Het kon niet worden gemaakt: {s}", "Es konnte nicht gemacht werden: {s}")),
    ("It was not made lighter: {s}", w("Il n’a pas été allégé" + NB + ": {s}", "Li pa t vin pi lejè: {s}", "No se aligeró: {s}", "Não ficou mais leve: {s}", "Non è stato alleggerito: {s}", "Het is niet lichter gemaakt: {s}", "Es wurde nicht leichter gemacht: {s}")),
    ("It was not made: {s}", w("Il n’a pas été fait" + NB + ": {s}", "Li pa t fèt: {s}", "No se hizo: {s}", "Não foi feito: {s}", "Non è stato fatto: {s}", "Het is niet gemaakt: {s}", "Er wurde nicht gemacht: {s}")),
    ("It could not be shown: {s}", w("Il n’a pas pu être montré" + NB + ": {s}", "Li pa t ka montre: {s}", "No se pudo mostrar: {s}", "Não foi possível mostrá-lo: {s}", "Non è stato possibile mostrarlo: {s}", "Het kon niet worden getoond: {s}", "Es konnte nicht gezeigt werden: {s}")),
]
G = {}
for k, v in X.items():
    assert all(v[c].strip() for c in L) and "\u2014" not in k + "".join(v.values()) and "\u2013" not in k + "".join(v.values()), k
for k, v in P:
    import re
    ph = sorted(re.findall(r"\{[#wsdt]\d*\}", k))
    for c in L:
        assert sorted(re.findall(r"\{[#wsdt]\d*\}", v[c])) == ph, (k, c)

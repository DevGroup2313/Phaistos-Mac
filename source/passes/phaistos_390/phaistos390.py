"""Phaistos 3.90 (27 December 2026): Phaistos's own Author Studio.

The owner's words (27 December 2026): "I want each app to have their own independant Author Studio that just works and behaves in the
same manner as the one from the Author Studio", and "I want my apps to not have any dependencies on any other apps". Phaistos had no
studio: Ingenium's is its master edition's alone and stays out of the Gift edition Phaistos was made from. Of the preview of this one
(nine pictures, by Day, by Night and in French): "Build Phaistos studio".

What it adds, all of it Phaistos's own and read from this folder only:
  1. The studio (phx-studio.js and phx-studio.css, beside this file), written into the page before its last </body>: a key in the top
     bar, among Display, About and Help; a panel beside Phaistos's floating keys with three rooms, The page (point at a part and it
     lifts; press it, and a bar beside it rewrites it, copies, cuts or pastes it, deletes it, moves it, adds the owner's own words after
     it, or changes its look in antique gold, lapis blue, ink or soft ink), Changes (each change with its time and Take back; Undo; take
     back every change) and Versions (keep the studio as it stands, come back to it; the last twelve). Its changes are data kept on the
     device (localStorage phx_author_v1), checked field by field, laid on each page as Phaistos shows it, and holding in every language.
     Chats, notes, fields and the apps inside Phaistos are never changed. Day: ivory slabs and antique gold; Night: the navy slabs, the
     silver seal and the night's gold.
  2. The studio's own lines in the seven word lists (WORDS below), the words the lists already have being left as they are.
  3. The version, and two lines of What is new in the eight languages.

usage: python3 phaistos390.py <phaistos.html 3.89> <phaistos.html 3.90>
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PREV, VER = "3.89", "3.90"
# the first of 3.89's What is new lines: it stands once in What is new and once in each word list
PREV_EN = "The side bar has a group of its own for the web: The web, just under Studio, holds the Browser and Clavis. Clavis’s key opens the browser with Clavis’s tab in front, and the group folds away as the others do."
ORDER = ["fr", "ht", "es", "pt", "it", "nl", "de"]   # the word lists, in the order they stand in the page

EN = [
    "Phaistos has its own Author Studio, opened by its key in the top bar. Point at any part of a page and it lifts; press it, and a bar beside it rewrites it, copies, cuts or pastes it, deletes it, moves it, adds your own words after it, or changes its look in antique gold, lapis blue, ink or soft ink, by Day and by Night.",
    "The studio lists every change, page by page, with a key to take each back, and keeps versions to come back to. Its changes stay on this device and hold in every language; chats, notes and fields are never changed.",
]
# {c}: the space French sets before a colon, a semicolon or a question mark, as its own lines have it
NEWS = {
 "fr": ["Phaistos a son propre Atelier de l’auteur, ouvert par sa touche dans la barre du haut. Pointez n’importe quelle partie d’une page{c}: elle se soulève{c}; appuyez dessus, et une barre à côté la réécrit, la copie, la coupe ou la colle, la supprime, la déplace, ajoute vos propres mots après elle, ou change son apparence en or ancien, bleu lapis, encre ou encre douce, de jour comme de nuit.",
        "L’atelier liste chaque changement, page par page, avec une touche pour reprendre chacun, et garde des versions pour y revenir. Ses changements restent sur cet appareil et tiennent dans toutes les langues{c}; les discussions, les notes et les champs ne sont jamais modifiés."],
 "ht": ["Phaistos gen pwòp Atelye otè pa l, ou louvri ak bouton li nan ba anwo a. Montre nenpòt pati nan yon paj: li leve; peze l, epi yon ba bò kote l reekri l, kopye l, koupe l oswa kole l, efase l, deplase l, ajoute pwòp mo pa w apre l, oswa chanje aparans li an lò ansyen, ble lapis, lank oswa lank dous, lajounen kou lannwit.",
        "Atelye a montre chak chanjman, paj pa paj, ak yon bouton pou retire chak, epi li kenbe vèsyon pou retounen ladan yo. Chanjman li yo rete sou aparèy sa a epi yo kenbe nan tout lang; diskisyon, nòt ak chan yo pa janm chanje."],
 "es": ["Phaistos tiene su propio Estudio de autor, que se abre con su tecla en la barra superior. Señala cualquier parte de una página y se eleva; púlsala, y una barra a su lado la reescribe, la copia, la corta o la pega, la elimina, la mueve, añade tus propias palabras después de ella o cambia su aspecto en oro antiguo, azul lapislázuli, tinta o tinta suave, de día y de noche.",
        "El estudio enumera cada cambio, página por página, con una tecla para retirar cada uno, y guarda versiones a las que volver. Sus cambios se quedan en este dispositivo y se mantienen en todos los idiomas; los chats, las notas y los campos nunca se modifican."],
 "pt": ["O Phaistos tem o seu próprio Estúdio de autor, aberto pela sua tecla na barra superior. Aponte para qualquer parte de uma página e ela se eleva; pressione-a, e uma barra ao lado a reescreve, copia, recorta ou cola, exclui, move, acrescenta as suas próprias palavras depois dela ou muda a sua aparência em ouro antigo, azul-lápis, tinta ou tinta suave, de dia e de noite.",
        "O estúdio lista cada mudança, página por página, com uma tecla para retirar cada uma, e guarda versões para voltar a elas. As suas mudanças ficam neste dispositivo e valem em todos os idiomas; as conversas, as notas e os campos nunca são alterados."],
 "it": ["Phaistos ha il suo Studio d’autore, che si apre con il suo tasto nella barra in alto. Indica una parte qualsiasi di una pagina e si solleva; premila, e una barra accanto la riscrive, la copia, la taglia o la incolla, la elimina, la sposta, aggiunge le tue parole dopo di essa o ne cambia l’aspetto in oro antico, blu lapislazzuli, inchiostro o inchiostro tenue, di giorno e di notte.",
        "Lo studio elenca ogni modifica, pagina per pagina, con un tasto per riprenderla, e conserva versioni a cui tornare. Le sue modifiche restano su questo dispositivo e valgono in ogni lingua; le chat, le note e i campi non vengono mai cambiati."],
 "nl": ["Phaistos heeft een eigen Auteursstudio, die je opent met de knop in de bovenbalk. Wijs een deel van een pagina aan en het komt omhoog; druk erop, en een balk ernaast herschrijft het, kopieert, knipt of plakt het, verwijdert het, verplaatst het, zet je eigen woorden erachter of verandert het uiterlijk in oud goud, lapisblauw, inkt of zachte inkt, overdag en 's nachts.",
        "De studio toont elke wijziging, pagina voor pagina, met een knop om ze terug te nemen, en bewaart versies om naar terug te gaan. De wijzigingen blijven op dit apparaat en gelden in elke taal; gesprekken, notities en velden worden nooit veranderd."],
 "de": ["Phaistos hat ein eigenes Autorenstudio, das sich mit seiner Taste in der oberen Leiste öffnet. Zeige auf einen Teil einer Seite, und er hebt sich; drücke ihn, und eine Leiste daneben schreibt ihn neu, kopiert ihn, schneidet ihn aus oder fügt ihn ein, löscht ihn, verschiebt ihn, setzt deine eigenen Worte dahinter oder ändert sein Erscheinungsbild in Altgold, Lapisblau, Tinte oder sanfter Tinte, bei Tag und bei Nacht.",
        "Das Studio listet jede Änderung auf, Seite für Seite, mit einer Taste, um jede zurückzunehmen, und bewahrt Versionen, zu denen man zurückkehren kann. Seine Änderungen bleiben auf diesem Gerät und gelten in jeder Sprache; Chats, Notizen und Felder werden nie verändert."],
}
# The studio's own lines: [fr, ht, es, pt, it, nl, de]. The words the lists already have in all seven (Author Studio, Done, Undo, Copy,
# Paste, Delete, Look, Changes, Remove, Size, Move up, Move down, Smaller, Larger, Largest, Your words, the languages' names) are left as
# they are. ("Bold" stands once already, in the code that embeds fonts in PDF files, not in a word list: so each line is counted before and
# after the pass.)
WORDS = {
 "This device would not keep the change.": ["Cet appareil n’a pas pu garder le changement.", "Aparèy sa a pa t ka kenbe chanjman an.", "Este dispositivo no pudo guardar el cambio.", "Este dispositivo não conseguiu guardar a mudança.", "Questo dispositivo non ha potuto conservare la modifica.", "Dit apparaat kon de wijziging niet bewaren.", "Dieses Gerät konnte die Änderung nicht bewahren."],
 "Heading": ["Titre", "Tit", "Título", "Título", "Titolo", "Kop", "Überschrift"],
 "Paragraph": ["Paragraphe", "Paragraf", "Párrafo", "Parágrafo", "Paragrafo", "Alinea", "Absatz"],
 "Line": ["Ligne", "Liy", "Línea", "Linha", "Riga", "Regel", "Zeile"],
 "Key": ["Touche", "Bouton", "Tecla", "Tecla", "Tasto", "Knop", "Taste"],
 "Card": ["Carte", "Kat", "Tarjeta", "Cartão", "Scheda", "Kaart", "Karte"],
 "Tile": ["Tuile", "Mozayik", "Mosaico", "Bloco", "Riquadro", "Tegel", "Kachel"],
 "Section": ["Section", "Seksyon", "Sección", "Seção", "Sezione", "Sectie", "Abschnitt"],
 "Picture": ["Image", "Imaj", "Imagen", "Imagem", "Immagine", "Afbeelding", "Bild"],
 "Part": ["Partie", "Pati", "Parte", "Parte", "Parte", "Deel", "Teil"],
 "The page holds {n} changes, its most. Take some back to make more.": ["La page garde {n} changements, son maximum. Reprenez-en pour en faire d’autres.", "Paj la kenbe {n} chanjman, se maksimòm li. Retire kèk pou fè lòt.", "La página guarda {n} cambios, su máximo. Retira algunos para hacer más.", "A página guarda {n} mudanças, o seu máximo. Retire algumas para fazer mais.", "La pagina conserva {n} modifiche, il suo massimo. Riprendine alcune per farne altre.", "De pagina bewaart {n} wijzigingen, het hoogste aantal. Neem er enkele terug om meer te maken.", "Die Seite hält {n} Änderungen, ihr Höchstmaß. Nimm einige zurück, um weitere zu machen."],
 "The studio cannot change this part.": ["L’atelier ne peut pas changer cette partie.", "Atelye a pa ka chanje pati sa a.", "El estudio no puede cambiar esta parte.", "O estúdio não pode mudar esta parte.", "Lo studio non può cambiare questa parte.", "De studio kan dit deel niet veranderen.", "Das Studio kann diesen Teil nicht ändern."],
 "Kept on this device.": ["Gardé sur cet appareil.", "Kenbe sou aparèy sa a.", "Guardado en este dispositivo.", "Guardado neste dispositivo.", "Conservato su questo dispositivo.", "Bewaard op dit apparaat.", "Auf diesem Gerät bewahrt."],
 "Nothing to undo.": ["Rien à annuler.", "Pa gen anyen pou defèt.", "No hay nada que deshacer.", "Não há nada para desfazer.", "Niente da annullare.", "Er is niets om ongedaan te maken.", "Nichts rückgängig zu machen."],
 "The last change is taken back.": ["Le dernier changement est repris.", "Dènye chanjman an retire.", "El último cambio se ha retirado.", "A última mudança foi retirada.", "L’ultima modifica è stata ripresa.", "De laatste wijziging is teruggenomen.", "Die letzte Änderung ist zurückgenommen."],
 "Taken back.": ["Repris.", "Retire.", "Retirado.", "Retirado.", "Ripreso.", "Teruggenomen.", "Zurückgenommen."],
 "Take back every change on the page? Every page goes back to how Phaistos builds it.": ["Reprendre tous les changements de la page{c}? Chaque page revient telle que Phaistos la construit.", "Retire tout chanjman sou paj la? Chak paj retounen jan Phaistos bati l.", "¿Retirar todos los cambios de la página? Cada página vuelve a ser como Phaistos la construye.", "Retirar todas as mudanças da página? Cada página volta a ser como o Phaistos a constrói.", "Riprendere tutte le modifiche della pagina? Ogni pagina torna com’è costruita da Phaistos.", "Alle wijzigingen op de pagina terugnemen? Elke pagina wordt weer zoals Phaistos hem bouwt.", "Alle Änderungen auf der Seite zurücknehmen? Jede Seite wird wieder so, wie Phaistos sie baut."],
 "Around it": ["Autour", "Sa ki antoure l", "Alrededor", "Em volta", "Intorno", "Eromheen", "Darum herum"],
 "Choose the part around this one": ["Choisir la partie qui entoure celle-ci", "Chwazi pati ki antoure sa a", "Elegir la parte que rodea a esta", "Escolher a parte que envolve esta", "Scegli la parte che contiene questa", "Het deel kiezen dat dit omvat", "Den Teil wählen, der diesen umgibt"],
 "Rewrite": ["Réécrire", "Reekri", "Reescribir", "Reescrever", "Riscrivi", "Herschrijven", "Neu schreiben"],
 "Cut": ["Couper", "Koupe", "Cortar", "Recortar", "Taglia", "Knippen", "Ausschneiden"],
 "Add after": ["Ajouter après", "Ajoute apre", "Añadir después", "Acrescentar depois", "Aggiungi dopo", "Erachter toevoegen", "Danach einfügen"],
 "Change this part": ["Changer cette partie", "Chanje pati sa a", "Cambiar esta parte", "Mudar esta parte", "Cambia questa parte", "Dit deel veranderen", "Diesen Teil ändern"],
 "This is the largest part here.": ["C’est la plus grande partie ici.", "Sa a se pi gwo pati isit la.", "Esta es la parte más grande aquí.", "Esta é a maior parte aqui.", "Questa è la parte più grande qui.", "Dit is hier het grootste deel.", "Das ist hier der größte Teil."],
 "Cut. Choose a part, then press Paste to place it after.": ["Coupé. Choisissez une partie, puis appuyez sur Coller pour la placer après.", "Koupe. Chwazi yon pati, epi peze Kole pou mete l apre.", "Cortado. Elige una parte y pulsa Pegar para ponerla después.", "Recortado. Escolha uma parte e pressione Colar para colocá-la depois.", "Tagliato. Scegli una parte, poi premi Incolla per metterla dopo.", "Geknipt. Kies een deel en druk op Plakken om het erachter te zetten.", "Ausgeschnitten. Wähle einen Teil und drücke Einfügen, um ihn dahinter zu setzen."],
 "Copied. Choose a part, then press Paste to place the copy after it.": ["Copié. Choisissez une partie, puis appuyez sur Coller pour placer la copie après elle.", "Kopye. Chwazi yon pati, epi peze Kole pou mete kopi a apre l.", "Copiado. Elige una parte y pulsa Pegar para poner la copia después de ella.", "Copiado. Escolha uma parte e pressione Colar para colocar a cópia depois dela.", "Copiato. Scegli una parte, poi premi Incolla per mettere la copia dopo di essa.", "Gekopieerd. Kies een deel en druk op Plakken om de kopie erachter te zetten.", "Kopiert. Wähle einen Teil und drücke Einfügen, um die Kopie dahinter zu setzen."],
 "Copy or cut a part first.": ["Copiez ou coupez d’abord une partie.", "Kopye oswa koupe yon pati anvan.", "Primero copia o corta una parte.", "Primeiro copie ou recorte uma parte.", "Prima copia o taglia una parte.", "Kopieer of knip eerst een deel.", "Kopiere oder schneide zuerst einen Teil aus."],
 "This part is already first.": ["Cette partie est déjà la première.", "Pati sa a deja premye.", "Esta parte ya es la primera.", "Esta parte já é a primeira.", "Questa parte è già la prima.", "Dit deel staat al vooraan.", "Dieser Teil steht schon zuerst."],
 "This part is already last.": ["Cette partie est déjà la dernière.", "Pati sa a deja dènye.", "Esta parte ya es la última.", "Esta parte já é a última.", "Questa parte è già l’ultima.", "Dit deel staat al achteraan.", "Dieser Teil steht schon zuletzt."],
 "These words come from your own work or from the moment, so the studio leaves them as they are. Phaistos's own words can be rewritten.": ["Ces mots viennent de votre travail ou du moment{c}: l’atelier les laisse tels quels. Les mots de Phaistos, eux, peuvent être réécrits.", "Mo sa yo soti nan pwòp travay ou oswa nan moman an, kidonk atelye a kite yo jan yo ye. Mo pa Phaistos yo menm ka reekri.", "Estas palabras vienen de tu propio trabajo o del momento, así que el estudio las deja como están. Las palabras propias de Phaistos sí pueden reescribirse.", "Estas palavras vêm do seu próprio trabalho ou do momento, por isso o estúdio as deixa como estão. As palavras do próprio Phaistos podem ser reescritas.", "Queste parole vengono dal tuo lavoro o dal momento, quindi lo studio le lascia come sono. Le parole proprie di Phaistos si possono riscrivere.", "Deze woorden komen uit je eigen werk of uit het moment, dus de studio laat ze zoals ze zijn. De eigen woorden van Phaistos kun je herschrijven.", "Diese Wörter stammen aus deiner eigenen Arbeit oder aus dem Augenblick, darum lässt das Studio sie, wie sie sind. Phaistos’ eigene Wörter lassen sich neu schreiben."],
 "Choose the words themselves to rewrite them.": ["Choisissez les mots eux-mêmes pour les réécrire.", "Chwazi mo yo menm pou reekri yo.", "Elige las propias palabras para reescribirlas.", "Escolha as próprias palavras para reescrevê-las.", "Scegli le parole stesse per riscriverle.", "Kies de woorden zelf om ze te herschrijven.", "Wähle die Wörter selbst, um sie neu zu schreiben."],
 "Write your words, then press Enter": ["Écrivez vos mots, puis appuyez sur Entrée", "Ekri mo pa w yo, epi peze Antre", "Escribe tus palabras y pulsa Intro", "Escreva suas palavras e pressione Enter", "Scrivi le tue parole, poi premi Invio", "Schrijf je woorden en druk op Enter", "Schreibe deine Worte und drücke die Eingabetaste"],
 "As built": ["D’origine", "Jan li te ye", "Original", "Original", "Originale", "Origineel", "Original"],
 "Larger still": ["Plus grand encore", "Pi gwo toujou", "Aún más grande", "Ainda maior", "Ancora più grande", "Nog groter", "Noch größer"],
 "Weight": ["Graisse", "Epesè", "Grosor", "Peso", "Spessore", "Dikte", "Stärke"],
 "Regular": ["Normal", "Nòmal", "Normal", "Normal", "Normale", "Normaal", "Normal"],
 "Bold": ["Gras", "Gra", "Negrita", "Negrito", "Grassetto", "Vet", "Fett"],
 "Alignment": ["Alignement", "Aliyman", "Alineación", "Alinhamento", "Allineamento", "Uitlijning", "Ausrichtung"],
 "Left": ["Gauche", "Goch", "Izquierda", "Esquerda", "Sinistra", "Links", "Links"],
 "Centre": ["Centre", "Mitan", "Centro", "Centro", "Centro", "Midden", "Mitte"],
 "Right": ["Droite", "Dwat", "Derecha", "Direita", "Destra", "Rechts", "Rechts"],
 "Colour": ["Couleur", "Koulè", "Color", "Cor", "Colore", "Kleur", "Farbe"],
 "Antique gold": ["Or ancien", "Lò ansyen", "Oro antiguo", "Ouro antigo", "Oro antico", "Oud goud", "Altgold"],
 "Lapis blue": ["Bleu lapis", "Ble lapis", "Azul lapislázuli", "Azul-lápis", "Blu lapislazzuli", "Lapisblauw", "Lapisblau"],
 "Ink": ["Encre", "Lank", "Tinta", "Tinta", "Inchiostro", "Inkt", "Tinte"],
 "Soft ink": ["Encre douce", "Lank dous", "Tinta suave", "Tinta suave", "Inchiostro tenue", "Zachte inkt", "Sanfte Tinte"],
 "Rewritten: {part} ({lang})": ["Réécriture{c}: {part} ({lang})", "Reekri: {part} ({lang})", "Reescrito: {part} ({lang})", "Reescrito: {part} ({lang})", "Riscritto: {part} ({lang})", "Herschreven: {part} ({lang})", "Neu geschrieben: {part} ({lang})"],
 "Moved up: {part}": ["Déplacement vers le haut{c}: {part}", "Monte: {part}", "Hacia arriba: {part}", "Para cima: {part}", "Spostato su: {part}", "Omhoog gezet: {part}", "Nach oben verschoben: {part}"],
 "Moved down: {part}": ["Déplacement vers le bas{c}: {part}", "Desann: {part}", "Hacia abajo: {part}", "Para baixo: {part}", "Spostato giù: {part}", "Omlaag gezet: {part}", "Nach unten verschoben: {part}"],
 "Deleted: {part}": ["Suppression{c}: {part}", "Efase: {part}", "Eliminado: {part}", "Excluído: {part}", "Eliminato: {part}", "Verwijderd: {part}", "Gelöscht: {part}"],
 "Your words after {part}": ["Vos mots après {part}", "Mo pa w apre {part}", "Tus palabras después de {part}", "Suas palavras depois de {part}", "Le tue parole dopo {part}", "Je woorden na {part}", "Deine Worte nach {part}"],
 "A copy after {part}": ["Une copie après {part}", "Yon kopi apre {part}", "Una copia después de {part}", "Uma cópia depois de {part}", "Una copia dopo {part}", "Een kopie na {part}", "Eine Kopie nach {part}"],
 "A new look: {part}": ["Nouvelle apparence{c}: {part}", "Nouvo aparans: {part}", "Nuevo aspecto: {part}", "Nova aparência: {part}", "Nuovo aspetto: {part}", "Nieuw uiterlijk: {part}", "Neues Erscheinungsbild: {part}"],
 "Kreyòl": ["Créole haïtien", "Kreyòl", "Criollo haitiano", "Crioulo haitiano", "Creolo haitiano", "Haïtiaans Creools", "Haitianisch-Kreolisch"],
 "The page": ["La page", "Paj la", "La página", "A página", "La pagina", "De pagina", "Die Seite"],
 "Versions": ["Versions", "Vèsyon", "Versiones", "Versões", "Versioni", "Versies", "Versionen"],
 "The apps inside Phaistos keep their own words. Choose another page in the side bar.": ["Les applis à l’intérieur de Phaistos gardent leurs propres mots. Choisissez une autre page dans la barre latérale.", "Aplikasyon ki anndan Phaistos yo kenbe pwòp mo pa yo. Chwazi yon lòt paj nan ba bò kote a.", "Las aplicaciones dentro de Phaistos conservan sus propias palabras. Elige otra página en la barra lateral.", "Os aplicativos dentro do Phaistos mantêm as suas próprias palavras. Escolha outra página na barra lateral.", "Le app dentro Phaistos tengono le proprie parole. Scegli un’altra pagina nella barra laterale.", "De apps in Phaistos houden hun eigen woorden. Kies een andere pagina in de zijbalk.", "Die Apps in Phaistos behalten ihre eigenen Wörter. Wähle eine andere Seite in der Seitenleiste."],
 "Point at a part to lift it; press it to choose it. The bar beside it holds every change.": ["Pointez une partie pour la soulever{c}; appuyez dessus pour la choisir. La barre à côté porte chaque changement.", "Montre yon pati pou leve l; peze l pou chwazi l. Ba bò kote l la gen chak chanjman.", "Señala una parte para elevarla; púlsala para elegirla. La barra a su lado reúne cada cambio.", "Aponte para uma parte para elevá-la; pressione-a para escolhê-la. A barra ao lado reúne cada mudança.", "Indica una parte per sollevarla; premila per sceglierla. La barra accanto raccoglie ogni modifica.", "Wijs een deel aan om het op te tillen; druk erop om het te kiezen. De balk ernaast bevat elke wijziging.", "Zeige auf einen Teil, um ihn anzuheben; drücke ihn, um ihn zu wählen. Die Leiste daneben hält jede Änderung bereit."],
 "Bring back": ["Remettre", "Remete", "Devolver", "Trazer de volta", "Rimetti", "Terugzetten", "Zurückholen"],
 "Parts of this page": ["Les parties de cette page", "Pati paj sa a", "Las partes de esta página", "As partes desta página", "Le parti di questa pagina", "Delen van deze pagina", "Teile dieser Seite"],
 "Take back": ["Reprendre", "Retire", "Retirar", "Retirar", "Riprendi", "Terugnemen", "Zurücknehmen"],
 "No change on this page yet.": ["Aucun changement sur cette page pour l’instant.", "Poko gen chanjman sou paj sa a.", "Todavía no hay cambios en esta página.", "Ainda não há mudanças nesta página.", "Ancora nessuna modifica in questa pagina.", "Nog geen wijziging op deze pagina.", "Noch keine Änderung auf dieser Seite."],
 "Changes on this page": ["Les changements de cette page", "Chanjman paj sa a", "Los cambios de esta página", "As mudanças desta página", "Le modifiche di questa pagina", "Wijzigingen op deze pagina", "Änderungen auf dieser Seite"],
 "Every change made on the page, page by page, newest first. Each can be taken back.": ["Chaque changement fait sur la page, page par page, le plus récent d’abord. Chacun peut être repris.", "Chak chanjman ki fèt sou paj la, paj pa paj, sa ki pi nouvo an premye. Ou ka retire chak.", "Cada cambio hecho en la página, página por página, el más reciente primero. Cada uno puede retirarse.", "Cada mudança feita na página, página por página, a mais recente primeiro. Cada uma pode ser retirada.", "Ogni modifica fatta sulla pagina, pagina per pagina, la più recente prima. Ognuna si può riprendere.", "Elke wijziging op de pagina, pagina voor pagina, de nieuwste eerst. Elke wijziging kan worden teruggenomen.", "Jede Änderung auf der Seite, Seite für Seite, die neueste zuerst. Jede lässt sich zurücknehmen."],
 "No change yet: every page is as Phaistos builds it.": ["Aucun changement pour l’instant{c}: chaque page est telle que Phaistos la construit.", "Poko gen chanjman: chak paj jan Phaistos bati l.", "Todavía no hay cambios: cada página está como Phaistos la construye.", "Ainda não há mudanças: cada página está como o Phaistos a constrói.", "Ancora nessuna modifica: ogni pagina è come Phaistos la costruisce.", "Nog geen wijzigingen: elke pagina is zoals Phaistos hem bouwt.", "Noch keine Änderung: Jede Seite ist so, wie Phaistos sie baut."],
 "Undo the last change": ["Annuler le dernier changement", "Defèt dènye chanjman an", "Deshacer el último cambio", "Desfazer a última mudança", "Annulla l’ultima modifica", "De laatste wijziging ongedaan maken", "Letzte Änderung rückgängig machen"],
 "Take back every change": ["Tout reprendre", "Retire tout", "Retirar todos los cambios", "Retirar todas as mudanças", "Riprendi tutte le modifiche", "Alle wijzigingen terugnemen", "Alle Änderungen zurücknehmen"],
 "Keep the studio as it stands, to come back to it later. Phaistos keeps the last twelve.": ["Gardez l’atelier tel qu’il est, pour y revenir plus tard. Phaistos garde les douze derniers.", "Kenbe atelye a jan l ye a, pou retounen ladan l pita. Phaistos kenbe douz dènye yo.", "Guarda el estudio tal como está, para volver a él más tarde. Phaistos guarda los doce últimos.", "Guarde o estúdio como está, para voltar a ele mais tarde. O Phaistos guarda os doze últimos.", "Conserva lo studio così com’è, per tornarci più tardi. Phaistos conserva gli ultimi dodici.", "Bewaar de studio zoals hij nu is, om er later naar terug te gaan. Phaistos bewaart de laatste twaalf.", "Bewahre das Studio so, wie es ist, um später dorthin zurückzukehren. Phaistos bewahrt die letzten zwölf."],
 "Keep this version": ["Garder cette version", "Kenbe vèsyon sa a", "Guardar esta versión", "Guardar esta versão", "Conserva questa versione", "Deze versie bewaren", "Diese Version bewahren"],
 "No version kept yet.": ["Aucune version gardée pour l’instant.", "Poko gen vèsyon ki kenbe.", "Todavía no hay ninguna versión guardada.", "Ainda não há versão guardada.", "Ancora nessuna versione conservata.", "Nog geen versie bewaard.", "Noch keine Version bewahrt."],
 "1 change": ["1 changement", "1 chanjman", "1 cambio", "1 mudança", "1 modifica", "1 wijziging", "1 Änderung"],
 "{n} changes": ["{n} changements", "{n} chanjman", "{n} cambios", "{n} mudanças", "{n} modifiche", "{n} wijzigingen", "{n} Änderungen"],
 "Come back to it": ["Y revenir", "Retounen ladan l", "Volver a ella", "Voltar a ela", "Tornarci", "Ernaar teruggaan", "Dorthin zurückkehren"],
 "This version is kept.": ["Cette version est gardée.", "Vèsyon sa a kenbe.", "Esta versión está guardada.", "Esta versão está guardada.", "Questa versione è conservata.", "Deze versie is bewaard.", "Diese Version ist bewahrt."],
 "Before coming back": ["Avant le retour", "Anvan retou a", "Antes de volver", "Antes de voltar", "Prima di tornare", "Voor het teruggaan", "Vor der Rückkehr"],
 "The studio is as it was in that version.": ["L’atelier est tel qu’il était dans cette version.", "Atelye a jan l te ye nan vèsyon sa a.", "El estudio está como estaba en esa versión.", "O estúdio está como estava nessa versão.", "Lo studio è com’era in quella versione.", "De studio is zoals hij in die versie was.", "Das Studio ist so, wie es in dieser Version war."],
}
# the words the lists already have, as the studio says them: each must stand once in every list
HAVE = ["Author Studio", "Done", "Undo", "Copy", "Paste", "Delete", "Look", "Changes", "Remove", "Size", "Move up", "Move down", "Smaller", "Larger", "Largest", "Your words",
        "English", "French", "Spanish", "Portuguese", "Italian", "Dutch", "German"]


def blanks(s):
    return sorted(re.findall(r"\{(\w+)\}", s.replace("{c}", "")))


def make(s):
    js = open(os.path.join(HERE, "phx-studio.js"), encoding="utf-8").read()
    css = open(os.path.join(HERE, "phx-studio.css"), encoding="utf-8").read()
    if "</script" in js.lower() or "</style" in css.lower():
        raise SystemExit("the studio's files would end the page's script or style")
    if 'id="phx-au-js"' in s:
        raise SystemExit("the page already has the studio")
    # every line the studio says is in WORDS or HAVE, and every line of WORDS is said by the studio
    said = set(re.findall(r'"((?:[^"\\]|\\.)*)"', js))
    for k in WORDS:
        if k not in said:
            raise SystemExit("the studio does not say: " + k)
        if len(WORDS[k]) != len(ORDER):
            raise SystemExit("not seven words for: " + k)
        for x in WORDS[k]:
            if blanks(x) != blanks(k):
                raise SystemExit("the blanks differ in: " + k)
            if '"' in x or "\\" in x or '"' in k:
                raise SystemExit("a line would need escaping: " + k)
    for k in HAVE:
        if k not in said:
            raise SystemExit("the studio does not say: " + k)
        if s.count('"%s":"' % k) < len(ORDER):
            raise SystemExit("the lists do not all have: " + k)
    before = {k: s.count('"%s":"' % k) for k in WORDS}
    for k in WORDS:
        if before[k] >= len(ORDER):
            raise SystemExit("the lists already have: " + k)
    # 1. the studio, before the page's last </body>
    i = s.rfind("</body>")
    if i < 0:
        raise SystemExit("the page has no end of its body")
    s = s[:i] + '<style id="phx-au-css">\n' + css + '</style>\n<script id="phx-au-js">\n' + js + '</script>\n' + s[i:]
    # 2. the version and What is new
    def rep(a, b):
        nonlocal s
        if s.count(a) != 1:
            raise SystemExit("%d times, not once: %s" % (s.count(a), a[:90]))
        s = s.replace(a, b)
    rep('window.PHX_VERSION="%s";' % PREV, 'window.PHX_VERSION="%s";' % VER)
    rep('<meta name="version" content="%s">' % PREV, '<meta name="version" content="%s">' % VER)
    rep('<meta name="phaistos-build" content="%s">' % PREV, '<meta name="phaistos-build" content="%s">' % VER)
    rep('var NEW=[["%s", "%s"' % (PREV, PREV_EN), 'var NEW=[' + "".join('["%s", "%s"], ' % (VER, e) for e in EN) + '["%s", "%s"' % (PREV, PREV_EN))
    # 3. the lines in each word list, before 3.89's first line there
    key = '"%s":"' % PREV_EN
    at = [m.start() for m in re.finditer(re.escape(key), s)]
    if len(at) != len(ORDER):
        raise SystemExit("3.89's first line stands in %d word lists, not %d" % (len(at), len(ORDER)))
    m = re.search(r"mégaoctets(\s):", s)
    if not m:
        raise SystemExit("the French space before a colon was not found")
    c = m.group(1)
    for pos, lang in reversed(list(zip(at, ORDER))):
        n = ORDER.index(lang)
        lines = [(e, x.replace("{c}", c)) for e, x in zip(EN, NEWS[lang])] + [(k, v[n].replace("{c}", c)) for k, v in WORDS.items()]
        if any('"' in x or "\\" in x for _, x in lines):
            raise SystemExit("a line would need escaping: " + lang)
        s = s[:pos] + "".join('"%s":"%s",' % (e, x) for e, x in lines) + s[pos:]
    # the checks
    for e in EN:
        if s.count(e) != 1 + len(ORDER):
            raise SystemExit("a 3.90 line stands %d times" % s.count(e))
    for k in WORDS:
        if s.count('"%s":"' % k) - before[k] != len(ORDER):
            raise SystemExit("a studio line was added %d times, not %d: %s" % (s.count('"%s":"' % k) - before[k], len(ORDER), k))
    if not s.rstrip().endswith("</html>"):
        raise SystemExit("the page is not whole after the pass")
    return s


def main(src, dst):
    s = open(src, encoding="utf-8").read()
    out = make(s)
    open(dst, "w", encoding="utf-8").write(out)
    print("Phaistos %s: %d bytes (was %d): its own Author Studio, %d lines in the seven word lists, What is new in eight languages" % (
        VER, len(out.encode("utf-8")), len(s.encode("utf-8")), len(WORDS)))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

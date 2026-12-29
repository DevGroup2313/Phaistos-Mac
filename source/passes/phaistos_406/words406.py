"""Phaistos 4.06: the words of Blender 5.0, 5.1 and 5.2 on Opes (opes_page406.py), for Phaistos's seven word lists ("x": whole lines).
Each language keeps the words its list already uses: fr puce Apple, réglages, extensions, L’obtenir (vous); ht chip Apple, reglaj,
ekstansyon, Jwenn li (ou); es chip de Apple, ajustes, complementos, Conseguirlo (tú); pt chip da Apple, configurações, complementos,
Obter (você); it chip Apple, impostazioni, estensioni, Prendilo (tu); nl Apple-chip, instellingen, add-ons, Ophalen (je); de Apple-Chip,
Einstellungen, Add-ons, Holen (du). The notice an earlier row already gives (its own copy on each computer) read in English until now:
it is here too, so every part of these rows reads in her language."""
NB = "\u00a0"


def what(n):
    return ("Blender 5.%s, kept as its own copy beside the newest Blender, so a scene made in 5.%s opens in the Blender that made it. "
            "It keeps its own folder, its own settings and its own add-ons, so no two Blenders mix." % (n, n))


W = {
    "fr": lambda n: "Blender 5.%s, gardé comme une copie à part à côté du Blender le plus récent%s: une scène faite avec 5.%s s’ouvre ainsi dans le Blender qui l’a faite. Il garde son propre dossier, ses propres réglages et ses propres extensions, pour que deux Blender ne se mélangent jamais." % (n, NB, n),
    "ht": lambda n: "Blender 5.%s, yo kenbe kòm yon kopi apa bò kote Blender ki pi nouvo a, konsa yon sèn yo fè ak 5.%s louvri nan Blender ki te fè l la. Li gen pwòp dosye pa li, pwòp reglaj pa li ak pwòp ekstansyon pa li, konsa de Blender pa janm melanje." % (n, n),
    "es": lambda n: "Blender 5.%s, guardado como copia propia junto al Blender más reciente, para que una escena hecha en 5.%s se abra en el Blender que la hizo. Tiene su propia carpeta, sus propios ajustes y sus propios complementos, así que dos Blender nunca se mezclan." % (n, n),
    "pt": lambda n: "Blender 5.%s, guardado como cópia própria ao lado do Blender mais recente, para que uma cena feita no 5.%s abra no Blender que a fez. Ele tem a própria pasta, as próprias configurações e os próprios complementos, para que dois Blender nunca se misturem." % (n, n),
    "it": lambda n: "Blender 5.%s, tenuto come copia a sé accanto al Blender più recente, così una scena fatta con la 5.%s si apre nel Blender che l’ha fatta. Ha la propria cartella, le proprie impostazioni e le proprie estensioni, così due Blender non si mescolano mai." % (n, n),
    "nl": lambda n: "Blender 5.%s, bewaard als eigen kopie naast de nieuwste Blender, zodat een scène die in 5.%s is gemaakt, opent in de Blender die hem maakte. Hij heeft een eigen map, eigen instellingen en eigen add-ons, zodat twee Blenders nooit door elkaar raken." % (n, n),
    "de": lambda n: "Blender 5.%s, als eigene Kopie neben dem neuesten Blender aufbewahrt, damit sich eine in 5.%s gemachte Szene in dem Blender öffnet, der sie gemacht hat. Er hat einen eigenen Ordner, eigene Einstellungen und eigene Add-ons, damit sich zwei Blender nie vermischen." % (n, n)}

TOAST = "Opes keeps this Blender on a Mac with Apple silicon only. On your other computers, Opes offers Blender and Blender 4.5 LTS."
T = {
    "fr": "Opes garde ce Blender uniquement sur un Mac à puce Apple. Sur vos autres ordinateurs, Opes propose Blender et Blender 4.5 LTS.",
    "ht": "Opes kenbe Blender sa a sèlman sou yon Mac ki gen chip Apple. Sou lòt òdinatè ou yo, Opes ofri Blender ak Blender 4.5 LTS.",
    "es": "Opes guarda este Blender solo en un Mac con chip de Apple. En tus otros ordenadores, Opes ofrece Blender y Blender 4.5 LTS.",
    "pt": "O Opes guarda este Blender só em um Mac com chip da Apple. Nos seus outros computadores, o Opes oferece o Blender e o Blender 4.5 LTS.",
    "it": "Opes tiene questo Blender solo su un Mac con chip Apple. Sugli altri tuoi computer, Opes offre Blender e Blender 4.5 LTS.",
    "nl": "Opes bewaart deze Blender alleen op een Mac met Apple-chip. Op je andere computers biedt Opes Blender en Blender 4.5 LTS aan.",
    "de": "Opes bewahrt diesen Blender nur auf einem Mac mit Apple-Chip auf. Auf deinen anderen Computern bietet Opes Blender und Blender 4.5 LTS an."}

OWN = "Each of your computers keeps its own copy: open the app there and press Get it."
O = {
    "fr": "Chacun de vos ordinateurs garde sa propre copie%s: ouvrez l’app sur celui-ci et appuyez sur L’obtenir." % NB,
    "ht": "Chak òdinatè ou yo kenbe pwòp kopi pa yo: louvri app la sou li epi peze Jwenn li.",
    "es": "Cada uno de tus ordenadores guarda su propia copia: abre la app en él y pulsa Conseguirlo.",
    "pt": "Cada um dos seus computadores guarda a própria cópia: abra o app nele e pressione Obter.",
    "it": "Ciascuno dei tuoi computer tiene la propria copia: apri l’app su quel computer e premi Prendilo.",
    "nl": "Elk van je computers bewaart een eigen kopie: open de app daar en druk op Ophalen.",
    "de": "Jeder deiner Computer bewahrt seine eigene Kopie auf: Öffne die App dort und drücke Holen."}

X = {}
for _n in "012":
    X[what(_n)] = {code: f(_n) for code, f in W.items()}
X[TOAST] = dict(T)
X[OWN] = dict(O)
P = []

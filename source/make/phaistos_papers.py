"""Phaistos's THIRD_PARTY_NOTICES.txt and the licences it points to, written into the four Phaistos repositories (3.25).

Until 3.25 Phaistos's notices named six parts (the engines, the Android view, the models, the desktop window, three.js) and the
night land's tiles, though its page and its apps carry more: the picture reader, the documents' fonts, the code editor, the
emoji pictures for Windows 10, git's protocol and the sealing library in the desktop apps, the preview's database, the citation
processor and styles, and Clavis with the work of others Clavis carries. Here Phaistos's own six (notices_base.txt, kept as they
were) are followed by each of those parts, its licence text taken word for word from the notices of the page Phaistos is made
from (THIRD_PARTY_NOTICES.txt at the root of the repository that holds these sources), under headings written for Phaistos.
Phaistos names no other app of the family but Clavis, which it carries: the script stops if the word it must not carry is left.

    INGENIUM_REPO=<Ingenium-Mac-Mini> python3 -I phaistos_papers.py   writes the papers into ../../../Phaistos-Mac, -Windows, -Fire-Tab and -IOS
    python3 -I phaistos_papers.py check      fails if any of them differs from what would be written
"""
import os
import sys
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # Phaistos-Mac, which holds these sources since 27 December 2026
PARENT = os.path.dirname(ROOT)
REPOS = [os.path.join(PARENT, r) for r in ("Phaistos-Mac", "Phaistos-Windows", "Phaistos-Fire-Tab", "Phaistos-IOS")]
# The papers are made from Ingenium's notices (until 27 December 2026 these tools lived in Ingenium's repository, beside them). Making them
# again is the same kind of optional step as make_phaistos.py's: it reads Ingenium's repository, named by INGENIUM_REPO. Each Phaistos
# repository keeps the papers it was given, and needs nothing more.
SRC = os.path.join(os.environ.get("INGENIUM_REPO", os.path.join(PARENT, "Ingenium-Mac-Mini")), "THIRD_PARTY_NOTICES.txt")
BASE = os.path.join(HERE, "notices_base.txt")
RULE = "-" * 74
NOT_SAID = "ngenium"     # the family's other app, never named in Phaistos's papers (its licence and terms included)


def head(n, text):
    """A heading in the file's own form: the number, then lines of at most 78 characters, the next lines under the words."""
    lead = "%d. " % n
    return textwrap.fill(text, 78, initial_indent=lead, subsequent_indent=" " * len(lead),
                         break_long_words=False, break_on_hyphens=False)


def sections(src):
    """The source's numbered parts, found by their first words, each as its lines up to the next part."""
    L = src.split("\n")
    starts = {
        "eyes": "6. Ingenium's eyes (the picture reader",
        "fonts": "7. The fonts of Lector's documents",
        "codemirror": "8. CodeMirror 6 (the code editor",
        "fluent": "9. Fluent Emoji (the pictures on the side keys",
        "pako": "10. pako 1.0.11",
        "dulwich": "11. dulwich 0.22.8",
        "urllib3": "12. urllib3 (inside the Mac and Windows apps",
        "qr": "13. QR Code Generator",
        "crypto": "14. cryptography 48.0.1",
        "terser": "15. Terser 5.51.2",
        "fakeidb": "16. fake-indexeddb 6.2.8",
        "apache_end": "(The Apache License above is fake-indexeddb's",
        "citeproc": "17. citeproc-js, by Frank Bennett",
        "csl": "18. The Citation Style Language styles and locales",
        "clavis": "19. Clavis, the search engine and browser",
        "after": "20. three.js, release r128",   # 8.44: ends Clavis's part (three.js is Phaistos's own number 6)
    }
    at = {}
    for k, s in starts.items():
        hits = [i for i, l in enumerate(L) if l.startswith(s)]
        if len(hits) != 1:
            sys.exit("phaistos_papers: '%s' found %d times in %s" % (s, len(hits), SRC))
        at[k] = hits[0]
    order = sorted(at.items(), key=lambda kv: kv[1])
    out = {}
    for j, (k, i) in enumerate(order):
        end = order[j + 1][1] if j + 1 < len(order) else len(L)
        out[k] = L[i:end]
    return out


def body(lines):
    """A part's lines from its first rule on (its licence), trimmed of blank lines at the end."""
    for i, l in enumerate(lines):
        if l == RULE:
            b = lines[i:]
            while b and not b[-1].strip():
                b.pop()
            return b
    sys.exit("phaistos_papers: a part has no licence block under its heading")


def after_title(lines, n_title_lines):
    b = lines[n_title_lines:]
    while b and not b[-1].strip():
        b.pop()
    return b


STREET = """
    three.js, release 0.187.0, https://github.com/mrdoob/three.js. Its code
    is unchanged. It is under the MIT License, whose text is given in 6
    above, with this copyright line:
        Copyright (c) 2010-2026 three.js authors

    fflate 0.8.2, https://github.com/101arrowz/fflate. Its code is
    unchanged. It is under the MIT License, whose text is given in 6
    above, with this copyright line:
        Copyright (c) 2023 Arjun Barrett

    three-mesh-bvh 0.9.1, https://github.com/gkjohnson/three-mesh-bvh (it
    keeps the walker on the ground and out of the walls). Its code is
    unchanged. It is under the MIT License, whose text is given in 6
    above, with this copyright line:
        Copyright (c) 2018 Garrett Johnson

    N8AO 2.1.2, https://github.com/N8python/n8ao (the soft shade where
    walls meet the ground). Its code is unchanged. It is given to the
    public domain under the Creative Commons CC0 1.0 dedication,
    https://creativecommons.org/publicdomain/zero/1.0/.

    From Poly Haven, https://polyhaven.com, all given to the public domain
    under the Creative Commons CC0 1.0 dedication, and all changed (cut,
    toned and made smaller for the web):
      textures: Clay Plaster, Clay Block Wall and Red Sandstone Pavement by
        Amal Kumar; Cracked Concrete Wall by Dimitrios Savva, with Rico
        Cilliers; Brown Planks 03 and Dry Ground Rocks by Rob Tuytel;
        Forest Ground 06 and Leafy Grass by Charlotte Baglioni;
      the bushes: Searsia Burchellii by James Ray Cock and Jenelle van
        Heerden;
      the sky: Kloofendal 48d Partly Cloudy (Pure Sky) by Greg Zaal, its
        sky edited by Jarod Guest. Its clouds are cut from its blue and
        drift over a clear sky.
    CC0 asks for no credit; it is given all the same, with thanks.

    The palms: "Realistic HD Date palm (16/78)" by PlantCatalog, on
      Sketchfab, https://sketchfab.com/3d-models/realistic-hd-date-palm-1678-2f34e3f54bef40eb8d94ca6507c2f822
      (PlantCatalog: https://sketchfab.com/PlantCatalog), under the
      Creative Commons Attribution 4.0 International licence (CC BY 4.0,
      https://creativecommons.org/licenses/by/4.0/). It was changed: its
      trunk made anew, round, after the model's own girth, and set to four
      heights; its crown kept in three copies with fewer faces for the
      distance (in the two farther copies each leaflet one flat, wider
      piece); its pictures made smaller; and it sways in the wind. As its
      author asks: This work is based on "Realistic HD Date palm (16/78)"
      (https://sketchfab.com/3d-models/realistic-hd-date-palm-1678-2f34e3f54bef40eb8d94ca6507c2f822)
      by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under
      CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/).

    The trees of the Hanging Gardens: four models by PlantCatalog, on
      Sketchfab (PlantCatalog: https://sketchfab.com/PlantCatalog), each
      under the Creative Commons Attribution 4.0 International licence
      (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/):
        "Realistic HD French tamarisk (15/20)",
          https://sketchfab.com/3d-models/realistic-hd-french-tamarisk-1520-8b947e2199d44b148238bb7d7b13961c
        "Realistic HD French tamarisk (20/20)",
          https://sketchfab.com/3d-models/realistic-hd-french-tamarisk-2020-22a1d762dbb048b6b8d2221d6635b298
        "Realistic HD Lombardy poplar (2/75)",
          https://sketchfab.com/3d-models/realistic-hd-lombardy-poplar-275-538e02e6536e431d8a0fc9b764a4157d
        "Realistic HD Black poplar (2/105)",
          https://sketchfab.com/3d-models/realistic-hd-black-poplar-2105-645ca858c68d4bd589fa1f274dc315f2
      They were changed: each leaf or spray made a flat card of its own,
      fewer of them drawn further off; their bark made lighter in three
      levels; their leaf pictures set side by side in one picture for each
      kind, made smaller and their colour turned a little; their heights
      set for the city; and they sway in the wind. As their author asks:
      This work is based on "Realistic HD French tamarisk (15/20)"
      (https://sketchfab.com/3d-models/realistic-hd-french-tamarisk-1520-8b947e2199d44b148238bb7d7b13961c)
      by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under
      CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/).
      This work is based on "Realistic HD French tamarisk (20/20)"
      (https://sketchfab.com/3d-models/realistic-hd-french-tamarisk-2020-22a1d762dbb048b6b8d2221d6635b298)
      by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under
      CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/).
      This work is based on "Realistic HD Lombardy poplar (2/75)"
      (https://sketchfab.com/3d-models/realistic-hd-lombardy-poplar-275-538e02e6536e431d8a0fc9b764a4157d)
      by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under
      CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/).
      This work is based on "Realistic HD Black poplar (2/105)"
      (https://sketchfab.com/3d-models/realistic-hd-black-poplar-2105-645ca858c68d4bd589fa1f274dc315f2)
      by PlantCatalog (https://sketchfab.com/PlantCatalog) licensed under
      CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/).

    The sky by Night, as it stood over Babylon about 575 BC:
      the stars: each a star of the Yale Bright Star Catalogue, 5th revised
        edition (D. Hoffleit and W. H. Warren Jr., 1991), as the
        Harvard-Smithsonian Center for Astrophysics's Telescope Data Center
        gives it (http://tdc-www.harvard.edu/catalogs/bsc5.html), each
        moved to where it stood then;
      the Milky Way: from NASA's Scientific Visualization Studio, "Deep
        Star Maps 2020" (its Milky Way background), visualizations by Ernie
        Wright (USRA), https://svs.gsfc.nasa.gov/4851, made from the
        Hipparcos-2, Tycho-2 and Gaia Data Release 2 (ESA) star catalogues,
        with help from the Yale Bright Star Catalogue, UCAC3 and XHIP;
      the moon: from NASA's Scientific Visualization Studio, "CGI Moon
        Kit", by Ernie Wright (USRA), with Noah Petro (NASA/GSFC),
        https://svs.gsfc.nasa.gov/4720, its colour map made from the
        Lunar Reconnaissance Orbiter Camera's wide-angle pictures (LROC,
        NASA and Arizona State University).
      NASA is acknowledged as the source, as NASA's media guidelines ask
      (https://www.nasa.gov/nasa-brand-center/images-and-media/). All three
      were changed: turned and set for the city's sky and made smaller.

(Number 18 was added in Phaistos 3.47, 17 December 2026, for the street of
Babylon, and written anew in Phaistos 3.55, 19 December 2026, for the whole
city that took the street's place in Phaistos 3.54. The palms and the sky
by Night were added to the city on 23 December 2026, and Palm Bark, no
longer carried, taken out. The trees of the Hanging Gardens were added in
Phaistos 3.78, 24 December 2026, and Island Tree 01, Island Tree 02 and
Othonna Cerarioides, no longer carried, taken out. The city carries none
of the street's head scans, bodies or passages.)"""


def quiet_pictures(src):
    """3.55: the Quiet Screen's pictures made from the work of others (the gull, the filmed falls, the mountain's ground), which
    phaistos.html carries with the Quiet Screen: the source's own entries, word for word, from the first under its heading to
    the note that closes it."""
    L = src.split("\n")
    hits = [i for i, l in enumerate(L) if l.startswith("23. The Quiet Screen's pictures made from the work of others")]
    if len(hits) != 1:
        sys.exit("phaistos_papers: the Quiet Screen's pictures were found %d times in %s" % (len(hits), SRC))
    i = hits[0]
    while i < len(L) and not L[i].startswith('    "'):
        i += 1
    j = i
    while j < len(L) and not L[j].startswith("(Number 23 was added"):
        j += 1
    if i >= len(L) or j >= len(L) or not L[i].startswith('    "Seagull" by Dayvable'):
        sys.exit("phaistos_papers: the Quiet Screen's pictures are not as expected")
    b = L[i:j]
    while b and not b[-1].strip():
        b.pop()
    # 3.57 (21 December 2026): the clouds' sky named as Phaistos numbers the street (18), as the repositories' notices have said since
    sky = [k for k, l in enumerate(b) if l == "      the street of Babylon's). Only its clouds are carried, as one grey"]
    if len(sky) != 1:
        sys.exit("phaistos_papers: the clouds' line in the Quiet Screen's pictures is not as expected")
    b[sky[0]] = "      Babylon's, in 18 above). Only its clouds are carried, as one grey"
    return b


def quiet_visit(src):
    """3.61: La Citadelle up close, the Quiet Screen's visit, whose pictures phaistos.html carries (kept beside it in the repositories):
    the source's own entries, word for word, from the first under its heading to the note that closes it, the SRTM's number said
    as Phaistos numbers it (19, not the source's 23)."""
    L = src.split("\n")
    hits = [i for i, l in enumerate(L) if l.startswith("24. La Citadelle up close, the Quiet Screen's visit")]
    if len(hits) != 1:
        sys.exit("phaistos_papers: La Citadelle's visit was found %d times in %s" % (len(hits), SRC))
    i = hits[0]
    while i < len(L) and not L[i].startswith("    The ground's heights:"):
        i += 1
    j = i
    while j < len(L) and not L[j].startswith("(Number 24 was added"):
        j += 1
    if i >= len(L) or j >= len(L) or L[i] != "    The ground's heights: NASA's SRTM, as in number 23.":
        sys.exit("phaistos_papers: La Citadelle's visit is not as expected")
    b = L[i:j]
    while b and not b[-1].strip():
        b.pop()
    b[0] = "    The ground's heights: NASA's SRTM, as in number 19."
    return b


def notices():
    src = open(SRC, encoding="utf-8").read().replace("\r\n", "\n")
    base = open(BASE, encoding="utf-8").read().replace("\r\n", "\n").rstrip("\n")
    S = sections(src)
    parts = []
    # 7. the picture reader: its heading's first line rewritten, the second line said of Phaistos (the same length), the rest whole
    eyes = S["eyes"][:]
    eyes[0] = "7. The picture reader (inside phaistos.html)"
    if not eyes[1].startswith("   Ingenium looks at a picture"):
        sys.exit("phaistos_papers: the picture reader's second line is not as expected")
    eyes[1] = eyes[1].replace("Ingenium looks", "Phaistos looks")
    parts.append("\n".join(after_title(eyes, 0)))
    fonts = S["fonts"][:]
    fonts[0] = "8. The fonts of the documents you write (inside phaistos.html)"
    parts.append("\n".join(after_title(fonts, 0)))
    cm = S["codemirror"][:]
    if not cm[0].startswith("8. CodeMirror 6 (the code editor inside ingenium.html, from 6.3), with its"):
        sys.exit("phaistos_papers: CodeMirror's heading is not as expected")
    cm[0] = "9. CodeMirror 6 (the code editor inside phaistos.html), with its"
    parts.append("\n".join(after_title(cm, 0)))
    parts.append(head(10, "Fluent Emoji (the pictures on the side keys on Windows 10, inside phaistos.html), eight of "
                          "Microsoft's flat drawings, unchanged https://github.com/microsoft/fluentui-emoji")
                 + "\n" + "\n".join(body(S["fluent"])))
    parts.append(head(11, "dulwich 0.22.8 (inside the Mac and Windows apps: it brings repositories from GitHub with git's "
                          "own protocol), https://pypi.org/project/dulwich/")
                 + "\n" + "\n".join(body(S["dulwich"])))
    parts.append(head(12, "urllib3 (inside the Mac and Windows apps, which dulwich uses to reach GitHub), "
                          "https://pypi.org/project/urllib3/")
                 + "\n" + "\n".join(body(S["urllib3"])))
    parts.append(head(13, "cryptography 48.0.1, by the Python Cryptographic Authority and individual contributors (inside "
                          "the Mac and Windows apps: what passes between your devices is sealed with it), "
                          "https://pypi.org/project/cryptography/")
                 + "\n" + "\n".join(body(S["crypto"])))
    apache = body(S["fakeidb"])
    if apache and apache[-1] == RULE:      # the closing rule before the source's own note on the Apache text
        apache = apache[:-1]
    while apache and not apache[-1].strip():
        apache.pop()
    parts.append(head(14, "fake-indexeddb 6.2.8 (inside phaistos.html: an app in the preview keeps its database through "
                          "it), https://github.com/dumbmatter/fakeIndexedDB") + "\n"
                 + "    Changed in two places: how the next task is queued, and one call written\n    for older browsers.\n"
                 + "\n".join(apache) + "\n" + RULE + "\n(The Apache License above is fake-indexeddb's, number 14.)")
    cite_body = body(S["citeproc"])
    parts.append(head(15, "citeproc-js, by Frank Bennett and contributors (inside phaistos.html: it formats your references "
                          "and their citations): the file citeproc_commonjs.js of the package citeproc, version 2.4.63, as "
                          "published at https://www.npmjs.com/package/citeproc (inside it, the citation processor gives its "
                          "own version as 1.4.61). Its code is unchanged: four lines are added before it and one after it, "
                          "only so that it loads in a page. It is offered under either the Common Public Attribution "
                          "License, version 1 or later, or the GNU Affero General Public License, version 3 or later. The "
                          "full texts of both are at https://opensource.org/licenses/ and https://www.gnu.org/licenses/.")
                 + "\n" + "\n".join(cite_body))
    csl = S["csl"]
    li = [l for l in csl if l.startswith("    - ") or l.startswith("      ")]
    if not li:
        sys.exit("phaistos_papers: the citation styles' list was not found")
    parts.append(head(16, "The Citation Style Language styles and locales (inside phaistos.html: the citation styles), "
                          "unchanged, from https://github.com/citation-style-language/styles and "
                          "https://github.com/citation-style-language/locales, under the Creative Commons "
                          "Attribution-ShareAlike 3.0 Unported licence (https://creativecommons.org/licenses/by-sa/3.0/). "
                          "Each file names its own authors in its <info> block:") + "\n" + "\n".join(li))
    parts.append(head(17, "Clavis, the search engine and browser made by Yannie D. Forest, carried inside Phaistos. Clavis "
                          "is under its own licence, reproduced in licences/Clavis-LICENCE.txt. The work of others that "
                          "Clavis carries is listed, with each licence word for word, in Clavis's own notices, reproduced "
                          "in licences/Clavis-THIRD_PARTY_NOTICES.txt: WordNet 3.0 (Princeton University); SCOWL (Kevin "
                          "Atkinson); citeproc-js and the Citation Style Language styles and locales (15 and 16 above); "
                          "PDF.js 3.11.174 with core-js 3.32.2 (Apache License 2.0 and MIT License); Fluent Emoji (10 "
                          "above); the airports of OurAirports (public domain); and the fonts Cormorant Garamond, Cinzel, "
                          "Inter and Atkinson Hyperlegible (SIL Open Font License, Version 1.1)."))
    # 3.47 (17 December 2026): the street of Babylon, live, which Phaistos carries beside its page (its own copy, graded off purple)
    # 3.55 (19 December 2026): written anew for the whole city that took the street's place in 3.54
    parts.append(head(18, "Babylon, live (carried with phaistos.html, kept beside it in these repositories as "
                          "carried-ing-scene-babylon.txt, and opened from the Quiet Screen's Walk in Babylon key). Since "
                          "Phaistos 3.54 it is a whole city to walk through. It carries the work of others listed "
                          "here.") + "\n" + STREET)
    # 3.55 (19 December 2026): the Quiet Screen's gull (CC BY 4.0), filmed falls and mountain, which phaistos.html carries
    parts.append(head(19, "The Quiet Screen's pictures made from the work of others (inside phaistos.html, with the "
                          "Quiet Screen):") + "\n" + "\n".join(quiet_pictures(src))
                 + "\n\n(Number 19 was added in Phaistos 3.55, 19 December 2026; its clouds in\nPhaistos 3.57, 21 December 2026.)")
    # 3.61 (22 December 2026): La Citadelle up close, the Quiet Screen's visit: its two pictures, by Day and by Night, which Phaistos
    # carries beside its page, their faint cool tint moved off purple's hues to the blue beside them (visit_blue.py)
    parts.append(head(20, "La Citadelle up close, the Quiet Screen's visit (carried with phaistos.html, kept beside it in "
                          "these repositories as carried-ing-scene-citadelle.txt, and opened from the Quiet Screen's Visit "
                          "La Citadelle key): two pictures of the fortress on its mountain, by Day and by Night, made for "
                          "this app with Blender's path tracer (Blender was used as a tool only; nothing of it is carried), "
                          "their faint cool tint moved from purple's hues to the blue beside them, and a map of where the "
                          "wind bends its plants. They were made from:") + "\n" + "\n".join(quiet_visit(src))
                 + "\n\n(Number 20 was added in Phaistos 3.61, 22 December 2026.)")
    text = base + "\n\n" + "\n\n".join(parts) + "\n"
    # the same length, so the licence blocks keep their lines: "Ingenium uses it under" becomes "Phaistos uses it under"
    text = text.replace("Ingenium uses it", "Phaistos uses it")
    # 3.86 (26 December 2026): the note on the film no longer carried names the version by which it went, in Phaistos's own numbers
    # (Ingenium 8.91 was made into Phaistos 3.85); the same length, so the lines keep their place
    text = text.replace("(Until 8.91 the elven valley", "(Until 3.85 the elven valley")
    if NOT_SAID in text.lower():
        bad = [l for l in text.split("\n") if NOT_SAID in l.lower()]
        sys.exit("phaistos_papers: Phaistos's notices would name the other app: " + " / ".join(bad[:3]))
    return text


def licences():
    """The licence files the notices point to: Clavis's two, and those of the desktop apps' git and sealing libraries."""
    src_lic = os.path.join(ROOT, "licences")
    files = {
        "Clavis-LICENCE.txt": os.path.join(ROOT, "source", "licence", "LICENCE_clavis.txt"),
        "Clavis-THIRD_PARTY_NOTICES.txt": os.path.join(ROOT, "source", "build", "apps", "builtin", "clavis_notices.txt"),
        "dulwich-COPYING.txt": os.path.join(src_lic, "dulwich-COPYING.txt"),
        "cryptography-LICENSE.APACHE.txt": os.path.join(src_lic, "cryptography-LICENSE.APACHE.txt"),
        "cryptography-LICENSE.BSD.txt": os.path.join(src_lic, "cryptography-LICENSE.BSD.txt"),
    }
    out = {}
    for name, p in files.items():
        if not os.path.exists(p):
            sys.exit("phaistos_papers: %s is missing" % p)
        t = open(p, encoding="utf-8").read()
        if NOT_SAID in t.lower():
            sys.exit("phaistos_papers: %s names the other app" % name)
        out[name] = t
    return out


def main():
    check = sys.argv[1:] == ["check"]
    want = {"THIRD_PARTY_NOTICES.txt": notices()}
    for n, t in licences().items():
        want[os.path.join("licences", n)] = t
    bad = 0
    for repo in REPOS:
        if not os.path.isdir(repo):
            print("not here:", repo)
            continue
        for rel, t in want.items():
            p = os.path.join(repo, rel)
            old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
            if old == t:
                continue
            if check:
                print("differs:", p)
                bad += 1
            else:
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(t)
                print("written:", p)
    if bad:
        sys.exit(1)
    print("Phaistos's papers:", len(want), "files in each of", len(REPOS), "repositories")


if __name__ == "__main__":
    main()

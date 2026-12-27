# Phaistos's own emblems, one for each of its pages (28 November 2026). Her words: "I was very clear about not wanting Phaistos to be a
# replica of Ingenium with no unique designs"; its colour "gold to match the logo colour with some light pastel yellow colour accents and
# white acrylic design weaved into it". So each page carries an object of its own in the logo's polished gold, made as the logo is made
# (logos3.py, phl.js): layers back to front, each at its own depth on one 120 by 120 plan, a solid part with slices of its own body behind
# its face so its edge shows as it turns, lit from the upper left. No purple, and none of Ingenium's drawings.
#   chat       two tablets of speech, the nearer one engraved with three lines
#   code       a gold tablet with raised brackets
#   models     a gold medallion struck with two heads in profile (Mentes: the minds that answer, kept and chosen)
#   blend      two rings linked (Concordia: minds in agreement)
#   guide      an open book with its ribbon
#   settings   a dial with a knurled rim
#     python3 emblems.py   (writes emblems.json beside it)
import json, math, os

def lin(gid, stops, x1=0, y1=0, x2=1, y2=0):
    return '<linearGradient id="%s" x1="%s" y1="%s" x2="%s" y2="%s">%s</linearGradient>' % (
        gid, x1, y1, x2, y2, "".join('<stop offset="%s" stop-color="%s"/>' % (o, c) for o, c in stops))

def rad(gid, stops, cx=.5, cy=.5, r=.5, fx=None, fy=None):
    f = (' fx="%s" fy="%s"' % (fx, fy)) if fx is not None else ""
    return '<radialGradient id="%s" cx="%s" cy="%s" r="%s"%s>%s</radialGradient>' % (
        gid, cx, cy, r, f, "".join('<stop offset="%s" stop-color="%s"/>' % (o, c) for o, c in stops))

GOLD = [(0, "#fff6d6"), (.16, "#f4d985"), (.42, "#ddb44f"), (.68, "#b8892a"), (.86, "#d9b257"), (1, "#8a6214")]       # a gold face, lit from the upper left
GOLD_ROUND = [(0, "#6f4e0e"), (.12, "#a57a1d"), (.28, "#f2d27a"), (.38, "#fff6d6"), (.48, "#eccb6c"), (.66, "#b8892a"), (.8, "#8a6214"), (.92, "#d6ad4e"), (1, "#6a4a0c")]
GOLD_SOFT = [(0, "#fffbea"), (.35, "#fbeab0"), (.75, "#eed08a"), (1, "#d9b25a")]                                          # pastel gold, for a face that is lighter
EDGE = "#5c400a"            # the gold's own edge, seen as a part turns
EDGE2 = "#7a5711"
SHINE = "#fffbe8"

def svg(body, defs=""):
    return '<svg viewBox="0 0 120 120" aria-hidden="true"><defs>%s</defs>%s</svg>' % (defs, body)

def slices(shape_body, n=5, z0=-.06, z1=-.008, colour=EDGE):
    """the solid's edge: copies of its outline behind its face, each a little deeper"""
    out = []
    for i in range(n):
        z = z0 + (z1 - z0) * i / max(1, n - 1)
        c = colour if i < n - 1 else EDGE2
        out.append({"z": round(z, 4), "flat": True, "svg": svg(shape_body.replace("FILL", c))})
    return out

def rrect(x, y, w, h, r):
    return "M%.2f %.2fH%.2fA%.2f %.2f 0 0 1 %.2f %.2fV%.2fA%.2f %.2f 0 0 1 %.2f %.2fH%.2fA%.2f %.2f 0 0 1 %.2f %.2fV%.2fA%.2f %.2f 0 0 1 %.2f %.2fZ" % (
        x + r, y, x + w - r, r, r, x + w, y + r, y + h - r, r, r, x + w - r, y + h, x + r, r, r, x, y + h - r, y + r, r, r, x + r, y)

def bubble(x, y, w, h, r, tail_left=True):
    """a speech tablet: a rounded tablet with a small tail at its foot"""
    if tail_left:
        tx = x + w * .22
        t = "M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (tx, y + h - 1, tx - 6, y + h + 11, tx + 13, y + h - 1)
    else:
        tx = x + w * .78
        t = "M%.2f %.2fL%.2f %.2fL%.2f %.2fZ" % (tx + 1, y + h - 1, tx + 6, y + h + 11, tx - 12, y + h - 1)
    return rrect(x, y, w, h, r) + " " + t

E = {}

# ---------------- chat: two tablets of speech ----------------
def chat():
    back = bubble(14, 18, 62, 44, 12, True)
    front = bubble(42, 44, 64, 46, 12, False)
    L = []
    L += slices('<path d="%s" fill="FILL"/>' % back, 4, -.07, -.035)
    L.append({"z": -.03, "svg": svg('<path d="%s" fill="url(#cb)"/><path d="M26 20.6H64" stroke="%s" stroke-width="1.2" stroke-linecap="round" opacity=".9"/>' % (back, SHINE),
                                    lin("cb", [(0, "#fbe9b0"), (.4, "#e2bd62"), (1, "#a87a1e")], 0, 0, .35, 1))})
    L += slices('<path d="%s" fill="FILL"/>' % front, 5, -.022, -.002)
    L.append({"z": 0, "svg": svg('<path d="%s" fill="url(#cf)"/><path d="M55 46.6H93" stroke="%s" stroke-width="1.3" stroke-linecap="round"/>' % (front, SHINE),
                                 lin("cf", GOLD, 0, 0, .4, 1))})
    lines = "".join('<path d="M%d %.1fH%d" stroke="url(#cl)" stroke-width="4.2" stroke-linecap="round"/><path d="M%d %.1fH%d" stroke="%s" stroke-width="1" stroke-linecap="round" opacity=".9"/>' % (
        54, y, x2, 54.5, y + 2.4, x2 - .5, SHINE) for y, x2 in ((58, 94), (67.5, 94), (77, 80)))
    L.append({"z": .018, "flat": True, "svg": svg(lines, lin("cl", [(0, "#8a6214"), (1, "#6f4e0e")], 0, 0, 0, 1))})
    return {"root": "Two tablets of speech", "layers": L}
E["chat"] = chat()

# ---------------- code: a tablet with raised brackets ----------------
def code():
    t = rrect(16, 24, 88, 72, 16)
    L = []
    L += slices('<path d="%s" fill="FILL"/>' % t, 6, -.07, -.006)
    L.append({"z": 0, "svg": svg('<path d="%s" fill="url(#tf)"/><path d="%s" fill="none" stroke="#fff6d6" stroke-width="1.4" opacity=".85"/>'
                                 '<path d="%s" fill="url(#tw)" opacity=".55"/>' % (t, rrect(19.5, 27.5, 81, 65, 13), rrect(26, 34, 68, 52, 10)),
                                 lin("tf", GOLD, 0, 0, .35, 1) + lin("tw", [(0, "#8a6214"), (1, "#c99a33")], 0, 0, 0, 1))})
    glyph = ('<path d="M46 46L33 60L46 74" fill="none" stroke="url(#gg)" stroke-width="7.4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M74 46L87 60L74 74" fill="none" stroke="url(#gg)" stroke-width="7.4" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M65 42L55 78" fill="none" stroke="url(#gg)" stroke-width="7" stroke-linecap="round"/>')
    shine = ('<path d="M44.6 47.6L34.8 58.6" stroke="%s" stroke-width="1.5" stroke-linecap="round"/><path d="M75.4 47.6L85.2 58.6" stroke="%s" stroke-width="1.5" stroke-linecap="round" opacity=".7"/>'
             '<path d="M63.4 44L56.6 69" stroke="%s" stroke-width="1.4" stroke-linecap="round" opacity=".9"/>' % (SHINE, SHINE, SHINE))
    L.append({"z": .02, "flat": True, "svg": svg(glyph.replace("url(#gg)", EDGE))})
    L.append({"z": .045, "svg": svg(glyph + shine, lin("gg", [(0, "#fff3c4"), (.35, "#efcd6e"), (.75, "#c0922c"), (1, "#8c6617")], 0, 0, .3, 1))})
    return {"root": "A tablet with raised brackets", "layers": L}
E["code"] = code()

# ---------------- models (Mentes): a medallion struck with two heads in profile, side by side ----------------
# Mentes is "minds": the page where the minds that answer are kept and chosen. Ancient coins of Phaistos bore heads in profile, and
# two heads struck side by side (jugate) are the old way to show more than one; so two minds on a gold medallion with a beaded rim.
HEAD = ("M52 90L50.6 80.4C44.6 79.6 38.6 73.4 37.4 64.6C36.2 55.4 37.6 45.4 43.2 37.8C48.6 30.6 56.6 27.4 64.4 28.2"
        "C72.6 29 78.4 34.6 79.6 42.4L80.4 47.4L87 57.2C87.6 58.2 87.2 59.2 86 59.4L81.8 60.2C82.6 61.4 82.8 62.4 82 63.4"
        "C82.8 64.6 82.6 65.8 81.4 66.6C82 69 81.2 71.6 78.6 73.2C76.4 74.4 73.2 74.8 71 75.6L69.6 80.6L70.4 90Z")
def mind():
    rim = '<circle cx="60" cy="60" r="50" fill="FILL"/>'
    L = []
    L += slices(rim, 5, -.07, -.016)
    beads = "".join('<circle cx="%.2f" cy="%.2f" r="1.35" fill="#b8892a"/>' % (60 + 44.6 * math.cos(math.radians(a)), 60 + 44.6 * math.sin(math.radians(a))) for a in range(0, 360, 9))
    L.append({"z": -.01, "svg": svg('<circle cx="60" cy="60" r="50" fill="url(#mr)"/><circle cx="60" cy="60" r="42.4" fill="url(#mf)"/>'
                                    '<circle cx="60" cy="60" r="42.4" fill="none" stroke="#8a6214" stroke-width="1.4" opacity=".55"/>' + beads +
                                    '<path d="M22 44A40 40 0 0 1 52 18" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round" opacity=".9"/>' % SHINE,
                                    lin("mr", GOLD, 0, 0, .35, 1) + rad("mf", [(0, "#fffbea"), (.55, "#f6e3a6"), (1, "#d9b257")], .4, .34, .72))})
    # the further head, a little behind and above: struck in a deeper gold
    back = '<g transform="translate(-7.5 -3.4)"><path d="%s" fill="url(#hb)"/></g>' % HEAD
    L.append({"z": .006, "svg": svg(back, lin("hb", [(0, "#e2b955"), (.6, "#a87a1e"), (1, "#7a5711")], 0, 0, .3, 1))})
    L.append({"z": .016, "flat": True, "svg": svg('<path d="%s" fill="%s"/>' % (HEAD, EDGE))})
    detail = ('<path d="M75.6 47.8C74.2 46.8 72.4 46.8 71 47.8C72.4 48.8 74.2 48.8 75.6 47.8Z" fill="#6f4e0e"/>'                       # the eye
              '<path d="M71 42.6C73 41.6 75.6 41.6 77.6 42.8" stroke="#8a6214" stroke-width="1.1" fill="none" stroke-linecap="round"/>'  # the brow
              '<path d="M57.6 50.6C55.4 51 54.4 53.2 54.8 55.6C55.2 57.8 57 59 58.8 58.4" stroke="#8a6214" stroke-width="1.3" fill="none" stroke-linecap="round"/>'  # the ear
              '<path d="M45 52C43.6 45 46.4 38 52 34.4M49.6 60C46.6 53.4 47.4 45.6 53 40.4M41.6 66C40.4 62.6 40.6 58.6 42 55" stroke="#9c741c" stroke-width="1.2" fill="none" stroke-linecap="round" opacity=".8"/>'  # the hair
              '<path d="M44.2 40.6C52 34.4 62 32 71.8 34.2" stroke="#fff4cc" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".9"/>'  # a band in the hair, lit
              '<path d="M64 29.6C71.6 30.2 77 35 78.4 42" stroke="%s" stroke-width="1.5" fill="none" stroke-linecap="round"/>' % SHINE)  # light on the brow
    L.append({"z": .026, "svg": svg('<path d="%s" fill="url(#hf)"/>' % HEAD + detail, lin("hf", [(0, "#fff6d6"), (.22, "#f4d985"), (.55, "#d8ae48"), (.82, "#b8892a"), (1, "#8a6214")], 0, 0, .45, 1))})
    return {"root": "Two minds, struck on a gold medallion", "layers": L}

# ---------------- blend (Concordia): two rings linked ----------------
def rings():
    def ring(cx):
        return '<circle cx="%s" cy="60" r="25" fill="none" stroke="STROKE" stroke-width="11"/>' % cx
    a, b = ring(46), ring(74)
    defs = lin("ra", GOLD, 0, 0, .3, 1) + lin("rb", [(0, "#fffbea"), (.3, "#f2d27a"), (.62, "#c4952f"), (1, "#7d5912")], 0, 0, .3, 1)
    shine_a = '<path d="M27.6 49A21 21 0 0 1 46 39" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round"/>' % SHINE
    shine_b = '<path d="M55.6 49A21 21 0 0 1 74 39" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round"/>' % SHINE
    L = []
    for z in (-.05, -.04, -.03, -.02):
        L.append({"z": z, "flat": True, "svg": svg((a + b).replace("STROKE", EDGE))})
    # the link: ring b passes under ring a where they cross at the foot, over it where they cross at the top; it is cut in two at its
    # widest points (left and right), where it touches nothing, and its two halves stand almost at one depth, so no seam shows as it turns
    lower = '<clipPath id="lo"><rect x="0" y="60" width="120" height="60"/></clipPath>'
    upper = '<clipPath id="up"><rect x="0" y="0" width="120" height="60"/></clipPath>'
    L.append({"z": -.004, "svg": svg('<g clip-path="url(#lo)">%s</g>' % b.replace("STROKE", "url(#rb)"), defs + lower)})
    L.append({"z": 0, "svg": svg(a.replace("STROKE", "url(#ra)") + shine_a, defs)})
    L.append({"z": .004, "svg": svg('<g clip-path="url(#up)">%s</g>' % (b.replace("STROKE", "url(#rb)") + shine_b), defs + upper)})
    return {"root": "Two rings linked", "layers": L}
E["blend"] = rings()

# ---------------- guide: an open book with its ribbon ----------------
def book():
    cover = "M60 34C46 27 28 26 12 30V92C28 88 46 89 60 96C74 89 92 88 108 92V30C92 26 74 27 60 34Z"
    left = "M58 36C46 30 31 29 17 32V87C31 84 46 85 58 91Z"
    right = "M62 36C74 30 89 29 103 32V87C89 84 74 85 62 91Z"
    L = []
    L += slices('<path d="%s" fill="FILL"/>' % cover, 4, -.06, -.02)
    L.append({"z": -.012, "svg": svg('<path d="%s" fill="url(#bc)"/>' % cover, lin("bc", GOLD, 0, 0, .3, 1))})
    pages = '<path d="%s" fill="url(#pl)"/><path d="%s" fill="url(#pr)"/><path d="M60 35V92" stroke="#c99a33" stroke-width="1.2"/>' % (left, right)
    text = "".join('<path d="M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f" stroke="#b8892a" stroke-width="1.5" stroke-linecap="round" fill="none" opacity=".75"/>' % (
        23, y, 33, y - 2.2, 44, y - 1.6, 53, y + 1.6) for y in (43, 51, 59, 67, 75))
    text += "".join('<path d="M%.1f %.1fC%.1f %.1f %.1f %.1f %.1f %.1f" stroke="#b8892a" stroke-width="1.5" stroke-linecap="round" fill="none" opacity=".75"/>' % (
        67, y + 1.6, 76, y - 1.6, 87, y - 2.2, 97, y) for y in (43, 51, 59, 67))
    L.append({"z": .004, "svg": svg(pages + text, lin("pl", [(0, "#fffdf4"), (.7, "#fbefc6"), (1, "#eed08a")], 0, 0, 1, 0) + lin("pr", [(0, "#eed08a"), (.3, "#fbefc6"), (1, "#fffdf4")], 0, 0, 1, 0))})
    ribbon = '<path d="M64 34V100L68.5 95.4L73 100V34Z" fill="url(#rr)"/><path d="M65.2 36V97" stroke="#fff6d6" stroke-width=".9" opacity=".8"/>'
    L.append({"z": .03, "svg": svg(ribbon, lin("rr", [(0, "#f4d985"), (.5, "#d6a843"), (1, "#8a6214")], 0, 0, 1, 0))})
    return {"root": "An open book with its ribbon", "layers": L}
E["guide"] = book()

# ---------------- settings: a dial with a knurled rim ----------------
def dial():
    n = 36
    pts = []
    for i in range(n * 2):
        a = math.pi * 2 * i / (n * 2) - math.pi / 2
        r = 47 if i % 2 == 0 else 44.2
        pts.append("%.2f %.2f" % (60 + r * math.cos(a), 60 + r * math.sin(a)))
    rim = "M" + "L".join(pts) + "Z"
    L = []
    L += slices('<path d="%s" fill="FILL"/>' % rim, 5, -.07, -.012)
    L.append({"z": 0, "svg": svg('<path d="%s" fill="url(#dr)"/>' % rim, lin("dr", GOLD, 0, 0, .35, 1))})
    face = ('<circle cx="60" cy="60" r="36" fill="url(#df)"/><circle cx="60" cy="60" r="36" fill="none" stroke="#b8892a" stroke-width="1.2"/>'
            + "".join('<path d="M%.2f %.2fL%.2f %.2f" stroke="#a87a1e" stroke-width="%s" stroke-linecap="round"/>' % (
                60 + 31 * math.cos(a), 60 + 31 * math.sin(a), 60 + (26 if k % 3 == 0 else 28.4) * math.cos(a), 60 + (26 if k % 3 == 0 else 28.4) * math.sin(a), 2 if k % 3 == 0 else 1.2)
                for k, a in ((k, math.radians(-225 + k * 22.5)) for k in range(13))))
    L.append({"z": .01, "svg": svg(face, rad("df", [(0, "#fffdf2"), (.6, "#fbefc6"), (1, "#ecd28c")], .42, .38, .7))})
    knob = ('<circle cx="60" cy="60" r="16" fill="url(#dk)"/><path d="M60 60L77 43" stroke="#5c400a" stroke-width="4.4" stroke-linecap="round"/>'
            '<path d="M60 60L77 43" stroke="#f4d985" stroke-width="1.4" stroke-linecap="round"/><circle cx="60" cy="60" r="5" fill="#8a6214"/>'
            '<path d="M50 52A13 13 0 0 1 60 46" stroke="%s" stroke-width="1.5" fill="none" stroke-linecap="round"/>' % SHINE)
    L.append({"z": .035, "svg": svg(knob, lin("dk", GOLD_ROUND, 0, 0, 1, 1))})
    return {"root": "A dial with a knurled rim", "layers": L}
E["settings"] = dial()

# ---------------- three ideas for Mentes, for her to choose (28 November 2026): the lamp and the medallion of two heads were refused ----------------
def owl():
    """Athena's owl, as the old Athenian coins struck it, with her olive sprig: wisdom, the mind that answers. Her words of the first
    drawing: "it looks a bit creepy. Please redraw it and make it look a bit better": so its eyes are smaller, amber and softly lidded,
    its face a gentle heart, its wings laid over its sides, and it stands on an olive branch"""
    body = ("M41 19C47 23 53 24 60 24C67 24 73 23 79 19C80.4 26 83.6 34 84 44C84.2 51 82.6 56 84.2 63C87.6 80 78 96 60 96"
            "C42 96 32.4 80 35.8 63C37.4 56 35.8 51 36 44C36.4 34 39.6 26 41 19Z")
    L = []
    L += slices('<path d="%s" fill="FILL"/>' % body, 5, -.07, -.012)
    chest = "".join('<path d="M%.1f %.1fq3.2 3.4 6.4 0" stroke="#b8892a" stroke-width="1.3" fill="none" stroke-linecap="round" opacity=".85"/>' % (x, y)
                    for y, xs in ((68, (50.6, 57, 63.4)), (74.5, (47.4, 53.8, 60.2, 66.6)), (81, (50.6, 57, 63.4)), (87.5, (53.8, 60.2))) for x in xs)
    L.append({"z": 0, "svg": svg('<path d="%s" fill="url(#ob)"/>' % body + chest +
                                 '<path d="M43 25C48 27.4 54 28.4 60 28.4" stroke="%s" stroke-width="1.5" fill="none" stroke-linecap="round" opacity=".9"/>' % SHINE,
                                 lin("ob", GOLD, 0, 0, .35, 1))})
    wingl = "M36.6 54C33 62 33 76 38 86C41 91 45.4 93.6 49 93.4C44 86 41.4 74 42.2 62C42.6 57 40.6 54 36.6 54Z"
    wingr = "M83.4 54C87 62 87 76 82 86C79 91 74.6 93.6 71 93.4C76 86 78.6 74 77.8 62C77.4 57 79.4 54 83.4 54Z"
    quills = ('<path d="M38.6 66C38.4 74 40.4 82 44.4 88M40 60.6C39.6 68 41 76 44 82" stroke="#8a6214" stroke-width="1" fill="none" stroke-linecap="round" opacity=".7"/>'
              '<path d="M81.4 66C81.6 74 79.6 82 75.6 88M80 60.6C80.4 68 79 76 76 82" stroke="#8a6214" stroke-width="1" fill="none" stroke-linecap="round" opacity=".7"/>')
    L.append({"z": .008, "svg": svg('<path d="%s" fill="url(#ow)"/><path d="%s" fill="url(#ow)"/>' % (wingl, wingr) + quills,
                                    lin("ow", [(0, "#f2d27a"), (.5, "#c99a33"), (1, "#8a6214")], 0, 0, .4, 1))})
    face = "M60 37C55.4 31.6 44.6 30.4 41.6 38.6C38.8 46.6 45.4 55.6 60 58.4C74.6 55.6 81.2 46.6 78.4 38.6C75.4 30.4 64.6 31.6 60 37Z"
    L.append({"z": .014, "svg": svg('<path d="%s" fill="url(#of)"/><path d="%s" fill="none" stroke="#c99a33" stroke-width="1.2"/>' % (face, face),
                                    rad("of", [(0, "#fffdf4"), (.65, "#fbf0cf"), (1, "#ecd28c")], .5, .42, .62))})
    def eye(cx):
        # an open, kind eye: amber, a soft catch of light, and only the top of it under a gently arched lid
        return ('<circle cx="%s" cy="44.4" r="6.6" fill="#a87a1e"/><circle cx="%s" cy="44.6" r="5.4" fill="url(#oi)"/><circle cx="%s" cy="45.2" r="2.8" fill="#3a2a06"/>'
                '<circle cx="%.1f" cy="43.6" r="1.25" fill="#fffdf2"/><circle cx="%.1f" cy="46.6" r=".6" fill="#fffdf2" opacity=".8"/>'
                '<path d="M%.2f 41.8A6.8 6.8 0 0 1 %.2f 41.8C%.1f 40.2 %.1f 40.2 %.2f 41.8Z" fill="url(#ol)"/>'
                '<path d="M%.2f 41.9C%.1f 40.3 %.1f 40.3 %.2f 41.9" stroke="#8a6214" stroke-width="1" fill="none" stroke-linecap="round"/>') % (
            cx, cx, cx, cx - 1.7, cx + 1.4, cx - 5.6, cx + 5.6, cx + 3, cx - 3, cx - 5.6, cx - 5.6, cx - 3, cx + 3, cx + 5.6)
    beak = '<path d="M60 49C61.8 49 62.6 50.4 62 52.2L60 57.2L58 52.2C57.4 50.4 58.2 49 60 49Z" fill="url(#ok)"/><path d="M59.4 50.4L58.8 53" stroke="%s" stroke-width=".9" stroke-linecap="round"/>' % SHINE
    L.append({"z": .024, "svg": svg(eye(51) + eye(69) + beak, rad("oi", [(0, "#f6d27a"), (.6, "#d49a2e"), (1, "#9c6a14")], .45, .4, .6) +
                                    lin("ol", [(0, "#fffdf4"), (1, "#f6e3a6")], 0, 0, 0, 1) + lin("ok", [(0, "#f4d985"), (1, "#a87a1e")], 0, 0, 1, 1))})
    # the olive branch it stands on, with its leaves and one olive; its feet over it
    leaves = "".join('<g transform="translate(%.1f %.1f) rotate(%.0f)"><path d="M0 0C3.6 -3.4 9.4 -3.8 13 -.6C9.4 2.4 3.6 2.6 0 0Z" fill="url(#lv)"/>'
                     '<path d="M1 0C5 -.9 8.6 -1 12 -.6" stroke="#8a6214" stroke-width=".6" fill="none"/></g>' % (x, y, r)
                     for x, y, r in ((24, 96, -150), (30, 99, 160), (90, 97, -30), (96, 94, 20), (84, 100, 30)))
    branch = ('<path d="M18 98C40 94 80 94 104 98" stroke="url(#br)" stroke-width="3.6" fill="none" stroke-linecap="round"/>' + leaves +
              '<ellipse cx="101" cy="101.4" rx="3.2" ry="2.5" fill="url(#lv)"/>'
              '<path d="M50 92.6C49 95.6 51 97 52.6 95.6M54 93C53.4 96 55.4 97.2 56.8 95.6M63.2 93C64.6 96.4 66.6 96.4 67 95.2M67 92.6C68.6 95.6 70.6 95.4 71 94.4" '
              'stroke="#8a6214" stroke-width="1.8" fill="none" stroke-linecap="round"/>')
    L.append({"z": .03, "svg": svg(branch, lin("br", [(0, "#d6a843"), (1, "#8a6214")], 0, 0, 0, 1) + lin("lv", [(0, "#fff3c4"), (.5, "#e2b955"), (1, "#8c6617")], 0, 0, 1, 1))})
    return {"root": "Athena's owl, on her olive branch", "layers": L}

def kept():
    """the minds, kept: a gold stand holding three stamped discs; the one in use stands forward"""
    def disc(cx, cy, r, gid):
        spiral = []
        a, rr = 0.0, r * .78
        pts = []
        while rr > r * .12:
            pts.append("%.2f %.2f" % (cx + rr * math.cos(a), cy + rr * math.sin(a)))
            a += .38; rr -= r * .0165
        stamps = "".join('<circle cx="%.2f" cy="%.2f" r="%.2f" fill="#8a6214" opacity=".7"/>' % (cx + r * .52 * math.cos(math.radians(t)), cy + r * .52 * math.sin(math.radians(t)), r * .07) for t in range(0, 360, 45))
        return ('<circle cx="%s" cy="%s" r="%s" fill="url(#%s)"/><circle cx="%s" cy="%s" r="%s" fill="none" stroke="#a87a1e" stroke-width="1.3"/>' % (cx, cy, r, gid, cx, cy, r * .86) +
                '<path d="M%s" stroke="#9c741c" stroke-width="1.1" fill="none" stroke-linecap="round" opacity=".85"/>' % "L".join(pts) + stamps +
                '<path d="M%.2f %.2fA%.2f %.2f 0 0 1 %.2f %.2f" stroke="%s" stroke-width="1.4" fill="none" stroke-linecap="round"/>' % (cx - r * .8, cy - r * .3, r * .85, r * .85, cx - r * .1, cy - r * .84, SHINE))
    base = rrect(14, 86, 92, 12, 6)
    L = []
    L += slices('<path d="%s" fill="FILL"/>' % base, 3, -.06, -.04)
    L.append({"z": -.035, "svg": svg('<path d="%s" fill="url(#sb)"/><path d="M20 87.6H100" stroke="%s" stroke-width="1.2" stroke-linecap="round"/>' % (base, SHINE), lin("sb", GOLD, 0, 0, 0, 1))})
    for cx, z, gid in ((33, -.03, "d1"), (87, -.03, "d3")):
        L.append({"z": z - .006, "flat": True, "svg": svg('<circle cx="%s" cy="66" r="19" fill="%s"/>' % (cx, EDGE))})
        L.append({"z": z, "svg": svg(disc(cx, 66, 19, gid), lin(gid, [(0, "#f6e3a6"), (.5, "#d6a843"), (1, "#8a6214")], 0, 0, .3, 1))})
    L += slices('<circle cx="60" cy="58" r="25" fill="FILL"/>', 4, -.012, .008)
    L.append({"z": .016, "svg": svg(disc(60, 58, 25, "d2"), lin("d2", GOLD, 0, 0, .35, 1))})
    return {"root": "The minds, kept", "layers": L}

def laurel():
    """the laurel: the classical sign of wisdom and of learning"""
    def leaf(x, y, ang, s=1.0):
        return ('<g transform="translate(%.2f %.2f) rotate(%.1f) scale(%.2f)"><path d="M0 0C4 -5 12 -6 17 -1C12 3 4 4 0 0Z" fill="url(#lf)"/>'
                '<path d="M1 0C6 -1.4 11 -1.6 15.6 -1" stroke="#8a6214" stroke-width=".7" fill="none"/></g>' % (x, y, ang, s))
    leaves = []
    for side in (-1, 1):
        for i in range(8):
            t = math.radians(110 + i * 24) if side < 0 else math.radians(70 - i * 24)
            r = 36
            x, y = 60 + r * math.cos(t), 62 + r * math.sin(t) * 1.0
            tang = math.degrees(t) + (90 if side > 0 else -90)
            out = math.degrees(t) + (180 if side < 0 else 0)
            leaves.append(leaf(x, y, tang - 30 * side + (180 if side < 0 else 0), 1.08 - i * .03))
            leaves.append(leaf(x, y, tang + 40 * side + (180 if side < 0 else 0), .95 - i * .03))
    stems = ('<path d="M54 98C34 92 22 76 24 56C25 44 30 35 38 28" stroke="url(#ls)" stroke-width="3" fill="none" stroke-linecap="round"/>'
             '<path d="M66 98C86 92 98 76 96 56C95 44 90 35 82 28" stroke="url(#ls)" stroke-width="3" fill="none" stroke-linecap="round"/>')
    tie = '<path d="M52 94L68 94L64 100L56 100Z" fill="url(#lt)"/><path d="M56 99L50 108L55 107L58 101Z M64 99L70 108L65 107L62 101Z" fill="url(#lt)"/>'
    defs = lin("lf", [(0, "#fff3c4"), (.45, "#e2b955"), (1, "#8c6617")], 0, 0, 1, 1) + lin("ls", [(0, "#d6a843"), (1, "#8a6214")], 0, 0, 1, 1) + lin("lt", GOLD, 0, 0, 0, 1)
    L = [{"z": -.03, "flat": True, "svg": svg(stems.replace("url(#ls)", EDGE) + "".join(leaves).replace("url(#lf)", EDGE), defs)},
         {"z": -.018, "flat": True, "svg": svg(stems.replace("url(#ls)", EDGE2) + "".join(leaves).replace("url(#lf)", EDGE2), defs)},
         {"z": 0, "svg": svg(stems + "".join(leaves), defs)},
         {"z": .02, "svg": svg(tie, defs)}]
    return {"root": "The laurel", "layers": L}

E["models_owl"] = owl()
E["models_kept"] = kept()
E["models_laurel"] = laurel()
E["models"] = E["models_owl"]   # her choice for Mentes (28 November): "I would choose the Athena owl design ... Please redraw it and make it look a bit better"

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "emblems.json")
    json.dump(E, open(out, "w", encoding="utf-8"), separators=(",", ":"))
    print("emblems.json:", ", ".join("%s (%d layers)" % (k, len(v["layers"])) for k, v in E.items()), os.path.getsize(out), "bytes")

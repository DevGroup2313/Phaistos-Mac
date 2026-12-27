"""Phaistos (28 November 2026): her app for her parents, made from Ingenium's Gift edition.

Her words: "I want to make a simplified version of Ingenium for my parents that contains less features and pages and just has the chat
pages and the mentes and possibly the Concordia page"; "Phastos is the baby of Ingenium. It is a lighter and much more simplified and
user-friendly version"; "I don't want any mention of Ingenium, this is an entirely new app with its own look and identity"; "I want for
Phaistos to have a sign-in/sign-out system that Ingenium has but redesigned and repurposed for Phaistos. Please give me full and exact
parity with Ingenium"; "it needs its own unique sign-in page that is not the same Orbit as Ingenium".

The Gift edition carries nothing of its owner's (no plans, rules, devices, apps or owner functions), so Phaistos carries nothing of hers
either. What this adds, at build time and nothing more:
  - its colours: the white and lemon mist she loved, a true soft yellow (look.css; every purple of the page moved to that palette by its
    lightness, the lettering a plain dark grey), by day and by night;
  - its name, its icons and its layered 3D logo (logos3.json, phl.js), its wordmark (wordmark.svg);
  - its pages (Chat and Code, Mentes and Concordia, the Guide and Settings; the Guide's chapters its own), its welcome words;
  - its own sign-in, the Courtyard (court.css): the same sign-in, sign-out, profiles, guest, record and second person as Ingenium's,
    drawn as Phaistos's own; window.ING_ORBIT_ADD gives the second person's tablet.

  - no purple anywhere (2): her words, "I don't want to see any purple inside of Phaistos, please take this seriously!"
    no_purple.py reads every colour the page writes, in every notation, and every picture it carries, and moves each purple to
    Phaistos's palette; guard.js does the same for what is drawn on a canvas as the app runs; the build stops if a purple is left;
  - its logo wherever the page it is made from showed its own seal (2): the first picture while the app opens, the window's icons
    by day and by night, the seals drawn on canvases, the layered seal and the flat crest; all from icons/<logo>/ (make_icons.js).

    python3 make_phaistos.py --ingenium <Ingenium-Mac-Mini/source/build> <ingenium_gift.html> <phaistos.html> [logo key, default tripod]

    (27 December 2026: an optional step now, the one that takes in a newer Ingenium; see ../README.md)
"""
import base64, gzip, hashlib, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import no_purple as NP  # noqa: E402

# 27 December 2026, the owner's rule that each app stands on its own ("I want my apps to not have any dependencies on any other apps, not
# even the ones that I make. Everything should always be optional and the apps be self sustained"): these tools moved from Ingenium's
# repository (source/build/phaistos) to Phaistos's own (source/make in Phaistos-Mac). Phaistos is changed now by passes on its own page
# (../passes), which need nothing of Ingenium. Running this whole build again is the step that takes in a newer Ingenium, never a
# required one: it reads Ingenium's Gift edition and Ingenium's build folder (its languages and editions, three of its modules, its Quiet
# Screen's places, palettes and La Citadelle's pictures, its Cambridge recording, the Phi of Opes and the Clavis it carries), named by
# --ingenium or INGENIUM_BUILD. Nothing else in Phaistos reads that folder.
ING_BUILD = os.environ.get("INGENIUM_BUILD", "")


def ing(*parts):
    """a path in Ingenium's build folder, for the optional step that takes in a newer Ingenium"""
    if not ING_BUILD or not os.path.isdir(ING_BUILD):
        sys.exit("make_phaistos.py: this step takes in a newer Ingenium and reads Ingenium's build folder: give it with "
                 "--ingenium <Ingenium-Mac-Mini/source/build> or INGENIUM_BUILD (Phaistos's own passes, in ../passes, need neither)")
    return os.path.join(ING_BUILD, *parts)
import send_gold as SG  # noqa: E402  (3.56: the medallions in the Send key's gold)
VERSION = "3.87"  # (3.20 withdrawn) the version she sees in About and in What is new, and the one each build stamps (refresh_apps.py)
LEDE = "Your quiet place on this device to talk, write code and choose the minds that help you."
# (the lettering a neutral charcoal: a brown-black turned olive by night on the large dark surfaces it also coloured)
INK, INK2, INK3, SHADE = "#252525", "#555452", "#625f5b", "60,50,30"  # 3.76: INK3 deeper (#868480 read 3.7 to 1 on white; #625f5b reads 6.35), so that every small grey word by Day reads
# her words (28 November): "gold to match the logo colour with some light pastel yellow colour accents and white acrylic design weaved into it":
# a warm white ground, white acrylic surfaces, pastel yellow accents, and the logo's own polished gold (logos3.py's GOLD_FLAT)
# (the pastel is champagne, cut from the logo's own gold hue, so every yellow agrees with the gold; by night, black lacquer)
# (28 November, her words: "make give me a preview of Phaistos in the same colour as Carpe Diem's sticky notes' Primrose pastel yellow colour, it is
# the closest to what I want the colour to be": Primrose is #fbf3cf to #f2e6a8; the ground white; by night black and gold)
# (28 November, later: "Why would you just give me a harsh yellow background and white keys???": the yellow is no longer the ground. The
# ground is near white with Primrose light at two corners, as Ingenium's is lit with lilac; Primrose is the heads' desk, the page you are on
# and the keys' underside; the main key is gold; the dark tones are neutral, never brown)
# 3.7: the gold is the 3D drawings' gold, measured on the Carved Phi (its body #927c55, its lit face #ba9e69, its glint #eeda96): her words,
# "the gold colour of the buttons inside of Phaistos is far too bright and intense and does not match the gold shade of the 3D gold designs"
P = dict(bg="#fdfdfc", side="#ffffff", top="#ffffff", card="#ffffff", key="#fbf3cf", edge="#cdb98a", gold="#ba9e69", deep="#8a7344")


NIGHT = {"bg": "#0b1626"}   # 3.8: the night sky over Phaistos


def navy_night(css):
    """3.8: inside every rule for the night, a black, a grey or a dark brown becomes the night's navy at its own depth, and a cream or
    tan lettering a cool ivory; the gold stays gold, and a rule that names --phx-own (Schedae's night papers) keeps its colours. Her
    words (30 November 2026): "its just this weird black and tan look that I think looks hideous and disgusting"."""
    import colorsys

    def conv(r, g, b):
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        deg = h * 360
        if l < 0.5 and (sat < 0.18 or (15 <= deg <= 65 and l < 0.3)):
            l2 = min(0.5, max(l, 0.05) * 1.12 + 0.025)                      # a touch lighter, so a black reads as the night's navy
            s2 = 0.5 - 0.2 * min(1, max(0, (l - 0.15) / 0.35))              # deep ones a true navy, the lighter greys a quiet slate
            nr, ng, nb = colorsys.hls_to_rgb(214 / 360, l2, s2)
            return round(nr * 255), round(ng * 255), round(nb * 255)
        if l >= 0.55 and 25 <= deg <= 62 and 0.1 <= sat <= 0.75 and not (sat >= 0.45 and 0.5 <= l <= 0.82):
            nr, ng, nb = colorsys.hls_to_rgb(214 / 360, l, 0.32)
            return round(nr * 255), round(ng * 255), round(nb * 255)
        return r, g, b

    def hx(m):
        t = m.group(0)[1:]
        if len(t) == 3:
            t = "".join(c * 2 for c in t)
        return "#%02x%02x%02x" % conv(int(t[0:2], 16), int(t[2:4], 16), int(t[4:6], 16))

    def rg(m):
        return "%s(%d,%d,%d" % ((m.group(1),) + conv(int(m.group(2)), int(m.group(3)), int(m.group(4))))

    def rule(m):
        sel, body = m.group(1), m.group(2)
        bare = re.sub(r':not\([^()]*night[^()]*\)', "", sel)   # 3.9: a rule for the day ("not night") is never a night rule
        # (3.76: whichever way the rule names the night, :not([data-tc-night="1"]) as much as :not([data-theme="night"]), as blush_night
        # has read it since 3.16: the Thoughts' small close mark by Day was taken for a night rule, and its grey made the night's slate)
        if "sticky-note" in sel or "data-sn-col" in sel or "data-paper-dot" in sel:
            return m.group(0)   # 3.9: Schedae's notes keep Ingenium's own template, by day and by night (her words: "You need to match Ingenium's template and format")
        if "--phx-own" in body or not re.search(r'data-theme="night"|data-theme=night|\.night\b|ib-night|ild-night|night="1"|-night\b|-dark\b', bare):
            return m.group(0)
        body = re.sub(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])|#[0-9a-fA-F]{3}(?![0-9a-fA-F])", hx, body)
        body = re.sub(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", rg, body)
        return sel + "{" + body + "}"

    return re.sub(r"([^{}]+)\{([^{}]*)\}", rule, css)


def navy_deep(css):
    """3.11: the night's navy deeper and richer (her words, 1 December 2026, of the night palettes: "Make it a darker and deeper red, make it a
    wine red or a similar dark red shade. Do the same for the navy shade"): inside every rule for the night, each navy (its surfaces, its
    edges, its shadows' casts) is taken a little darker and a good deal fuller, a true midnight blue rather than a greyed slate; the light
    blues, the creams, the gold and every paper of Schedae keep their own colours."""
    import colorsys

    def conv(r, g, b):
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        deg = h * 360
        if 198 <= deg <= 236 and sat >= 0.18 and l <= 0.42:
            nr, ng, nb = colorsys.hls_to_rgb(219 / 360, l * 0.88, min(0.8, sat * 1.3 + 0.03))
            return round(nr * 255), round(ng * 255), round(nb * 255)
        return r, g, b

    def hx(m):
        t = m.group(0)[1:]
        if len(t) == 3:
            t = "".join(c * 2 for c in t)
        return "#%02x%02x%02x" % conv(int(t[0:2], 16), int(t[2:4], 16), int(t[4:6], 16))

    def rg(m):
        return "%s(%d,%d,%d" % ((m.group(1),) + conv(int(m.group(2)), int(m.group(3)), int(m.group(4))))

    def rule(m):
        sel, body = m.group(1), m.group(2)
        if sel.lstrip().startswith("@"):
            return m.group(0)
        bare = re.sub(r':not\([^()]*night[^()]*\)', "", sel)   # (3.76: a rule for the day, however it names the night, as in navy_night)
        if "sticky-note" in sel or "data-sn-col" in sel or "data-paper-dot" in sel or "data-sn-paper" in sel or "--phx-keep" in body:
            return m.group(0)   # 3.35: a rule marked --phx-keep (the Home head's keys, each its own colour) keeps its colours in every look
        if not re.search(r'data-theme="night"|data-theme=night|\.night\b|ib-night|ild-night|night="1"|-night\b|-dark\b', bare):
            return m.group(0)
        body = re.sub(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])|#[0-9a-fA-F]{3}(?![0-9a-fA-F])", hx, body)
        body = re.sub(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", rg, body)
        return sel + "{" + body + "}"

    return re.sub(r"([^{}]+)\{([^{}]*)\}", rule, css)


def blush_night(css):
    """3.11: Blush's own night. Her words (1 December 2026): "the Blush colour option on the Display panel of Phaistos does not have a Night
    mode look it only has a Day mode look. I want you give it one, perhaps the plum Night mode look from Clavis or some variation of that to
    match the Day mode's light blue's midnight navy blue Night mode companion." Every rule of the night whose surfaces are the night's navy
    gets a twin for Blush, written just after it, the navy turned to a deep wine plum at the same depth (Clavis's Aubergine night, warmed
    to the rose side so no purple comes into Phaistos: its hue stays clear of the purples the builder keeps out). The gold, the creams, the
    whites and every paper of Schedae keep their own colours."""
    import colorsys
    HUE = 356 / 360      # and then: "make the red even more deepen and darker than that like dark blood red"
    # (a dark blood red: almost no blue in it, deep)      # 3.11, her words (1 December 2026): "Make it a darker and deeper red, make it a wine red or a similar dark red shade";
                         # then: "I want the red to be deeper and darker and not brighter, I want it to be close to crimson or some darker red"

    def conv(r, g, b):
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        deg = h * 360
        if 190 <= deg <= 248 and sat >= 0.1:
            # the night's navies a deep wine red, a little darker than the navy and as full; its light blues (hairlines, the light keys, the
            # cool ivory) a rose at their own lightness
            if l <= 0.62:
                nr, ng, nb = colorsys.hls_to_rgb(HUE, l * 0.56, min(0.82, sat * 1.2))
            else:
                nr, ng, nb = colorsys.hls_to_rgb(HUE, l, min(0.45, sat * 0.7))
            return round(nr * 255), round(ng * 255), round(nb * 255)
        return r, g, b

    def hx(m):
        t = m.group(0)[1:]
        if len(t) == 3:
            t = "".join(c * 2 for c in t)
        return "#%02x%02x%02x" % conv(int(t[0:2], 16), int(t[2:4], 16), int(t[4:6], 16))

    def rg(m):
        return "%s(%d,%d,%d" % ((m.group(1),) + conv(int(m.group(2)), int(m.group(3)), int(m.group(4))))

    def sels(sel):
        out, depth, cur = [], 0, ""
        for ch in sel:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            if ch == "," and depth == 0:
                out.append(cur)
                cur = ""
            else:
                cur += ch
        out.append(cur)
        res = []
        for q in out:
            q = q.strip()
            if not q:
                continue
            if q.startswith("html"):
                q = 'html[data-phx-pal="blush"]' + q[4:]
            elif q.startswith(":root"):
                q = ':root[data-phx-pal="blush"]' + q[5:]
            else:
                q = 'html[data-phx-pal="blush"] ' + q
            res.append(q)
        return ",".join(res)

    def rule(m):
        sel, body = m.group(1), m.group(2)
        if sel.lstrip().startswith("@") or "data-phx-pal" in sel:
            return m.group(0)
        bare = re.sub(r':not\([^()]*night[^()]*\)', "", sel)
        if "sticky-note" in sel or "data-sn-col" in sel or "data-paper-dot" in sel or "data-sn-paper" in sel or "--phx-keep" in body:
            return m.group(0)   # 3.35: and a rule marked --phx-keep has no wine red twin (the Home head's keys keep their own colours)
        # 3.16: the night is named in other ways too, and each was left navy in Blush: the Thoughts' cards and popups (data-tc-night, her
        # words, 2 December 2026: "The "Thoughts" panels and popups only have a navy blue night mode look and still show up as navy blue
        # when the app is set to the blush's dark red night mode look"), the sky page's steps (data-sc-night), the lock and profile doors
        # (ild-night, r344-night) and the model card's own night (dmc-night)
        if not re.search(r'data-theme="night"|data-theme=night|data-tc-night="?1"?|data-sc-night="?1"?|\.ild-night\b|\.r344-night\b|\.dmc-night\b', bare):
            return m.group(0)
        b2 = re.sub(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])|#[0-9a-fA-F]{3}(?![0-9a-fA-F])", hx, body)
        b2 = re.sub(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", rg, b2)
        if b2 == body:
            return m.group(0)
        lead = re.match(r"\s*", sel).group(0)
        return m.group(0) + lead + sels(sel) + "{" + b2 + "}"

    return re.sub(r"([^{}]+)\{([^{}]*)\}", rule, css)


def blush_day(css):
    """3.16: Blush's own day. Her words (2 December 2026): "The models cards on the Health section on the Mentes page are blue when the app
    is set to "Blush" mode please fix that. Also, The entire screen of the app gets this really intense pink tint on Blush Day mode and I hate
    it. I want you to remove the tint and match the Blush shade to the Light blue one on Day mode." Phaistos's own sheets were written in
    Light blue and Blush took only its own keys, so many of Light blue's surfaces (the Health cards, the welcome's text box, its chips, the
    browser, the panels) stayed blue under Blush. Every rule of the day, or of day and night alike, whose colours are Light blue's gets a
    twin for Blush, written just after it and kept to the day: each blue a rose at its own lightness, a little softer than the blue was (a
    rose reads stronger than a blue of the same depth), its hue clear of the purples the builder keeps out. The gold, the creams, the whites,
    the greys, the palette chooser and every paper of Schedae keep their own colours."""
    import colorsys
    HUE = 350 / 360
    NIGHT = re.compile(r'data-theme="night"|data-theme=night|data-tc-night="?1"?|data-sc-night="?1"?|\.ild-night\b|\.r344-night\b|\.dmc-night\b|\.ib-night\b|#sioStage\.night\b')
    DAY = ':not([data-theme="night"])'

    def conv(r, g, b):
        h, l, sat = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
        if 190 <= h * 360 <= 248 and sat >= 0.12:
            ns = sat * 0.55 if l >= 0.80 else (min(0.55, sat * 0.75) if l >= 0.45 else min(0.6, sat * 0.85))
            nr, ng, nb = colorsys.hls_to_rgb(HUE, l, ns)
            return round(nr * 255), round(ng * 255), round(nb * 255)
        return r, g, b

    def hx(m):
        t = m.group(0)[1:]
        if len(t) == 3:
            t = "".join(c * 2 for c in t)
        return "#%02x%02x%02x" % conv(int(t[0:2], 16), int(t[2:4], 16), int(t[4:6], 16))

    def rg(m):
        return "%s(%d,%d,%d" % ((m.group(1),) + conv(int(m.group(2)), int(m.group(3)), int(m.group(4))))

    def one(q):
        q = q.strip()
        if q.startswith("html body" + DAY):
            return 'html[data-phx-pal="blush"] body' + DAY + q[len("html body" + DAY):]
        if q.startswith("html body"):
            return 'html[data-phx-pal="blush"] body' + DAY + q[len("html body"):]
        if q.startswith(":root"):
            return ':root[data-phx-pal="blush"]' + q[5:]   # (by night the body's own colours stand over the root's)
        if q.startswith("html:root"):
            return 'html:root[data-phx-pal="blush"]' + q[9:]
        if q.startswith("html"):
            return 'html[data-phx-pal="blush"]' + q[4:] if q[4:5] in ("", " ", ".", ":", "[", ">") else None
        if q.startswith("body"):
            return 'html[data-phx-pal="blush"] body' + DAY + q[4:] if q[4:5] in ("", " ", ".", ":", "[", ">", "#") else None
        return 'html[data-phx-pal="blush"] body' + DAY + " " + q

    def sels(sel):
        out, depth, cur = [], 0, ""
        for ch in sel:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
            if ch == "," and depth == 0:
                out.append(cur)
                cur = ""
            else:
                cur += ch
        out.append(cur)
        res = [one(q) for q in out if q.strip()]
        return None if not res or any(r is None for r in res) else ",".join(res)

    def rule(m):
        sel, body = m.group(1), m.group(2)
        if sel.lstrip().startswith("@") or "data-phx-pal" in sel or ".phx-pal" in sel:
            return m.group(0)
        if "sticky-note" in sel or "data-sn-col" in sel or "data-paper-dot" in sel or "data-sn-paper" in sel or "--phx-keep" in body:
            return m.group(0)   # 3.35: and a rule marked --phx-keep has no rose twin (the sea blue and sky keys stay blue under Blush)
        bare = re.sub(r':not\([^()]*night[^()]*\)', "", sel)
        if NIGHT.search(bare):
            return m.group(0)
        b2 = re.sub(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])|#[0-9a-fA-F]{3}(?![0-9a-fA-F])", hx, body)
        b2 = re.sub(r"(rgba?)\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", rg, b2)
        if b2 == body:
            return m.group(0)
        q = sels(sel)
        if not q:
            return m.group(0)
        lead = re.match(r"\s*", sel).group(0)
        return m.group(0) + lead + q + "{" + b2 + "}"

    return re.sub(r"([^{}]+)\{([^{}]*)\}", rule, css)


def boot_rules(css):
    """3.74: take the loading screen's rules (each top-level rule whose selector names #ing-boot) out of a sheet, in their order, for the
    head. design.css stands near the end of the page, and the loading screen is shown while the page is still being read, so the colours
    design.css gives it (Blush's rose by Day and wine by Night, the midnight of 3.71) came only at the very end of the wait. A rule of
    the loading screen inside an @-block, or one whose selectors also name something else, cannot be moved whole, so it stops the build."""
    keep, boot, i, n = [], [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            keep.append(css[i:])
            break
        depth, k = 0, j
        while k < n:
            if css[k] == "{":
                depth += 1
            elif css[k] == "}":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        rule, pre = css[i:k + 1], css[i:j].strip()
        if "#ing-boot" in pre and not pre.startswith("@"):
            parts, d, a = [], 0, 0   # the selectors, split at the commas outside any brackets (:is(...), :not(...), [...])
            for q, ch in enumerate(pre):
                d += (ch in "([") - (ch in ")]")
                if ch == "," and d == 0:
                    parts.append(pre[a:q])
                    a = q + 1
            parts.append(pre[a:])
            if any("#ing-boot" not in part for part in parts):
                sys.exit("make_phaistos.py: a rule of the loading screen also names something else (%s): give it a rule of its own" % pre[:80])
            boot.append(pre + rule[j - i:].strip())
        else:
            if pre.startswith("@") and "#ing-boot" in rule:
                sys.exit("make_phaistos.py: a rule of the loading screen stands inside %s: write it at the top level" % pre[:40])
            keep.append(rule)
        i = k + 1
    return "".join(keep), "\n".join(boot)


def pool_stills():
    """3.16: the heads' still pictures (renders/pool, made by pool_stills.js from pool.js itself): every head, in each palette, by day and by
    night; each read again for purple and recoloured where one is found, as every picture in Phaistos is"""
    pd = os.path.join(HERE, "renders", "pool")
    meta = json.load(open(os.path.join(pd, "stills.json"), encoding="utf-8"))["stills"]
    out = {}
    for kind in ("hearth", "summit", "ridge2", "sea", "ridge"):
        for pal in ("sky", "blush"):
            for tm in ("day", "night"):
                name = "%s_%s_%s" % (kind, pal, tm)
                if name not in meta:
                    sys.exit("make_phaistos.py: renders/pool: %s is missing (run node pool_stills.js)" % name)
                blob, mime = open(os.path.join(pd, name + ".webp"), "rb").read(), "image/webp"
                fx = NP.recolour_picture(blob, mime)
                if fx:
                    blob, mime = fx
                out[name] = "data:%s;base64,%s" % (mime, base64.b64encode(blob).decode("ascii"))
    return out


def navy_enamel(raw):
    """3.8: by night a medallion's face is navy enamel, not black: each dark neutral pixel of its glaze takes the night's navy at its own
    depth, its reflections and the gold untouched (the renders were painted with a black face, as the night was then)"""
    import numpy as np
    from PIL import Image
    a = np.asarray(Image.open(io.BytesIO(raw)).convert("RGBA")).astype(np.float64) / 255
    rgb, al = a[..., :3], a[..., 3:]
    mx, mn = rgb.max(-1), rgb.min(-1)
    L = (mx + mn) / 2
    sat = np.where(mx - mn < 1e-6, 0, (mx - mn) / np.maximum(1e-6, 1 - np.abs(2 * L - 1)))

    def ss(e0, e1, x):
        t = np.clip((x - e0) / (e1 - e0), 0, 1)
        return t * t * (3 - 2 * t)
    w = (1 - ss(0.20, 0.40, L)) * (1 - ss(0.16, 0.36, sat))
    tint = np.clip(rgb * np.array([0.92, 1.55, 2.45]) + np.array([0.004, 0.018, 0.045]), 0, 1)
    out = np.concatenate([rgb + (tint - rgb) * w[..., None], al], -1)
    b = io.BytesIO()
    Image.fromarray((np.clip(out, 0, 1) * 255 + .5).astype(np.uint8), "RGBA").save(b, "WEBP", lossless=True, quality=100, method=4)
    return b.getvalue()


def navy_page(s, log):
    """3.8: the same navy night in the page's own sheets (its <style> blocks), where its night was written in greys and creams"""
    out, k, n = [], 0, 0
    for m in re.finditer(r"(?:(?<=\n)|(?<=>)|(?<=^))(<style[^>]*>)([\s\S]*?)(</style>)", s):
        if re.search(r"function\s*\(|<script|\bvar\s|=>", m.group(2)):
            continue   # (a "<style" written inside a script is not a sheet)
        out.append(s[k:m.start(2)])
        c = blush_night(navy_deep(navy_night(m.group(2))))   # 3.11: and Blush's own night beside the navy
        if c != m.group(2):
            n += 1
        out.append(c)
        k = m.end(2)
    out.append(s[k:])
    log("  the night made navy in the page's own sheets: %d of them" % n)
    return "".join(out)


def rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def rgbs(h):
    return "%d,%d,%d" % rgb(h)
def mix(a, b, t):
    a, b = rgb(a), rgb(b); return "#%02x%02x%02x" % tuple(max(0, min(255, round(a[i] + (b[i] - a[i]) * t))) for i in range(3))


def variables(p):
    W, bg, card, key, edge, gold, deep = "#ffffff", p["bg"], p["card"], p["key"], p["edge"], p["gold"], p["deep"]
    # (the family's own serif for titles and sections, as Ingenium's: the old sans in its place made every title plain)
    d = {"accent": deep, "accent-deep": "#6e5a36", "accent-bright": gold,
         "accent-soft": "rgba(217,196,140,0.32)", "accent-softer": "rgba(217,196,140,0.18)", "accent-line-rgb": rgbs(edge),
         "fill-hi": "#f1e4bb", "fill-mid": "#dcc690", "fill-lo": "#bfa56e",
         "bg": bg, "bg-2": "#f6f1e3", "card": card, "card-hi": W, "card-lo": "#fbf8ef", "cl-solid": "#fffdf8",
         "ink-1": INK, "ink-2": INK2, "ink-3": INK3, "ink-body": INK, "hairline": "rgba(150,112,30,0.14)", "hairline-soft": "rgba(150,112,30,0.08)",
         "glass": "rgba(255,255,255,0.74)", "glass-strong": "rgba(255,255,255,0.92)", "glass-border": "rgba(150,112,30,0.12)",
         "input-bg": "rgba(255,255,255,0.8)", "input-bg-hi": W, "face-a": W, "face-b": "#fdfaf1",
         "rim-a": "rgba(255,255,255,.95)", "rim-m": "rgba(150,112,30,.10)", "rim-b": "rgba(150,112,30,.18)", "glint": "rgba(255,255,255,.95)",
         "glint-lo": "rgba(150,112,30,.05)", "well-a": "rgba(150,112,30,.08)", "well-b": "rgba(255,255,255,.8)", "cast-rgb": SHADE, "fam-rgb": SHADE,
         "jewel-a": "#fbf3dc", "jewel-m": "#dcc68f", "jewel-b": gold, "jewel-rim-a": "rgba(255,255,255,.9)", "jewel-rim-b": "rgba(110,80,16,.35)",
         "gold-ink": deep, "gold-line": edge, "gold-ring": "rgba(186,158,105,.45)", "gold-soft": "rgba(217,196,140,.25)",
         "ph-key": key, "ph-keyhi": "#fff8dc", "ph-keylo": "#fde9a6", "ph-edge": "#a58b5c", "ph-keyink": "#3d2c06", "ph-word": INK, "ph-acc": deep,
         "ph-top": "rgba(255,255,255,.78)", "ph-side": "rgba(255,255,255,.62)"}
    # 3.8: by night the night sky over Phaistos: deep navy, the 3D gold, lettering in a cool ivory; never black and tan (her words,
    # 30 November 2026: "I really hate everything about Phaistos' Night mode look, it does not even match the Day mode light
    # blue/white/gold look, its just this weird black and tan look that I think looks hideous and disgusting")
    nbg = NIGHT["bg"]
    # 3.51 (18 December 2026): by night the golds are the title's own, from the metal she chose (design.css, the --phx-n-* family on
    # :root), never the pale champagne yellow they wore before. Her words (14 December 2026): "The yellow colour of the side navigation
    # highlighted selections as well as some parts of the app do not match the darker and deeper golden colour of the Phaistos title
    # and app logo from the header of the app. I want you to fix that and make the gold the same shade and colours inside of the app for
    # cohesiveness and consistency." Small words take --phx-n-word, the metal's tone that stays at least 4.5 to 1 on the night cards.
    n = {"accent": "var(--phx-n-face)", "accent-deep": "var(--phx-n-word)", "accent-bright": "var(--phx-n-hi)", "accent-soft": "rgba(var(--phx-n-rgb),0.18)",
         "accent-softer": "rgba(var(--phx-n-rgb),0.09)", "accent-line-rgb": "var(--phx-n-rgb)", "fill-hi": "var(--phx-n-hi)", "fill-mid": "var(--phx-n-face)",
         "fill-lo": "var(--phx-n-foot)", "bg": nbg, "bg-2": "#0e1a2c", "card": "#111f33",
         "card-hi": "#15253c", "card-lo": "#0d1828", "cl-solid": "#13223a", "ink-1": "#eef3fa", "ink-2": "#c4d1e2", "ink-3": "#93a6bd", "ink-body": "#e6edf6",
         "hairline": "rgba(156,195,230,0.16)", "hairline-soft": "rgba(156,195,230,0.09)", "glass": "rgba(14,26,44,0.86)", "glass-strong": "rgba(14,26,44,0.96)",
         "glass-border": "rgba(156,195,230,0.16)", "input-bg": "rgba(5,12,24,0.45)", "input-bg-hi": "rgba(5,12,24,0.6)", "face-a": "#15253c", "face-b": "#101d31",
         "cast-rgb": "2,8,18", "fam-rgb": "2,8,18", "ph-key": "#15253c", "ph-keyhi": "#1a2c46", "ph-keylo": "#13223a", "ph-edge": "#a58b5c", "ph-keyink": "#eef3fa",
         "ph-word": "#eef3fa", "ph-acc": "var(--phx-n-face)", "ph-top": "rgba(11,22,38,.9)", "ph-side": "#0c1828"}
    return d, n


def fixed(p):
    """the purples the page uses most, moved first: its jewel purple to the logo's deep gold, its purple-tinted shades to warm ones,
    its pale lilacs to white and pastel yellow"""
    W, key, edge, bg, card, gold, deep = "#ffffff", p["key"], p["edge"], p["bg"], p["card"], p["gold"], p["deep"]
    return [("#6a3fb5", deep), ("#6A3FB5", deep), ("106,63,181", rgbs(edge)), ("106, 63, 181", rgbs(edge)), ("#4e2c8a", INK), ("#8a63d2", gold),
            ("#7348be", gold), ("#5d37a1", deep), ("#4b2a86", INK), ("#3a2070", INK), ("#9a7ddc", "#e2bd62"),
            ("#7a56c8", gold), ("179,155,234", rgbs("#f2d27a")), ("#b39bea", "#f2d27a"), ("42,20,80", SHADE), ("40,22,68", SHADE), ("34,26,46", SHADE),
            ("60,30,110", SHADE), ("59,32,102", SHADE), ("71,43,127", SHADE), ("#221a2e", INK), ("#2b2438", INK), ("#4a4358", INK2), ("#6c6579", INK3),
            ("#f5f3f7", bg), ("#efeaf4", "#f6f1e3"), ("#faf8fc", card), ("#eee8f4", "#fbf8ef"), ("#f4f0fa", card), ("#f9f7fc", "#fffdf8"),
            ("#fbfafd", W), ("#efe9f7", key), ("#f3eefb", "#fffaea")] + KEEP_INK3_378


# 3.78 (24 December 2026): the page Phaistos is made from (Ingenium 8.81, r454) gives the third ink of Adamas, Vesta, Fabrica, Opes,
# Memoria and Concordia a deeper grey by Day (#564f64) and a lighter one by Night (#bbb0d1). Phaistos's own third ink already reads on
# each of them since 3.76 (INK3, 6.35 to 1 on white; by Night the light grey that #a99cc1 becomes). Taken as they are, they would turn to
# a cold grey by Day nearly as deep as Phaistos's second ink (#5a5a5a beside #555452), and the order of its three inks would be lost; so
# Phaistos keeps its own: the Day grey becomes INK3, and the Night grey the lilac it replaced, which no_purple.py turns to the same light
# grey as before (#b0afad). Read on every page of the dock in both palettes and both looks: these inks are the only words r454 would
# have changed in Phaistos (on Concordia, three small lines), and with this they read exactly as in 3.77.
KEEP_INK3_378 = [("#564f64", INK3), ("#bbb0d1", "#a99cc1")]


def by_lightness(p, L):
    """a purple of this lightness, in Phaistos's palette: white, then pastel yellow, then the logo's gold; a dark one a neutral grey
    (a dark gold reads as brown, and brown is not wanted)"""
    W = "#ffffff"
    if L >= 0.92: return mix("#fffdf8", W, min(1, (L - 0.92) / 0.08))
    if L >= 0.80: return mix(p["key"], "#fffdf8", (L - 0.80) / 0.12)
    if L >= 0.62: return mix("#d9c48c", p["key"], (L - 0.62) / 0.18)   # 3.7: the 3D gold, never the bright yellow gold
    if L >= 0.45: return mix(p["gold"], "#d9c48c", (L - 0.45) / 0.17)
    return mix(NIGHT["bg"], "#4b5d78", L / 0.45)   # 3.8: a dark one is the night's navy, never black or brown


def once(s, old, new, what):
    n = s.count(old)
    if n != 1:
        sys.exit("make_phaistos.py: %s: found %d times, not once" % (what, n))
    return s.replace(old, new)


def in_head(s, old, new, what):
    """once, in the page's own head (the same line can stand again further on, inside a copy the page keeps of itself)"""
    k = s.find("</head>")
    n = s[:k].count(old)
    if n != 1:
        sys.exit("make_phaistos.py: %s: found %d times in the head, not once" % (what, n))
    return s[:k].replace(old, new) + s[k:]


def pictures_of(key):
    """Phaistos's own pictures for this logo, at the sizes the page needs (from icons/<key>/, made by make_icons.js)"""
    from PIL import Image
    d = os.path.join(HERE, "icons", key)
    for f in ("icon_1024.png", "logo_1024.png"):
        if not os.path.exists(os.path.join(d, f)):
            sys.exit("make_phaistos.py: icons/%s/%s is missing: run  node make_icons.js %s" % (key, f, key))
    icon = Image.open(os.path.join(d, "icon_1024.png")).convert("RGBA")
    logo = Image.open(os.path.join(d, "logo_1024.png")).convert("RGBA")
    rd = os.path.join(HERE, "renders", key)
    if os.path.exists(os.path.join(rd, "logo_1024.png")):
        # the logo in real gold (gold_render.py), the same everywhere; the iPhone and iPad tile is Primrose with the gold logo on it
        logo = Image.open(os.path.join(rd, "logo_1024.png")).convert("RGBA")
        from PIL import ImageDraw
        tile = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
        grad = Image.new("RGBA", (1024, 1024))
        top, bot = (251, 243, 207), (242, 230, 168)
        for y in range(1024):
            t = y / 1023; c = tuple(round(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,)
            ImageDraw.Draw(grad).line([(0, y), (1023, y)], fill=c)
        maskt = Image.new("L", (1024, 1024), 0); ImageDraw.Draw(maskt).rounded_rectangle((0, 0, 1023, 1023), 228, fill=255)
        tile.paste(grad, (0, 0), maskt)
        small = logo.resize((820, 820), Image.LANCZOS); tile.alpha_composite(small, (102, 96))
        icon = tile

    def url(im, n, kind="PNG"):
        b = io.BytesIO()
        x = im.resize((n, n), Image.LANCZOS)
        # its own pictures too are read for purple: an edge where the gold meets nothing can leave a stray tinted pixel
        import numpy as np
        clean = NP.recolour_array(np.asarray(x.convert("RGBA")).copy())
        if clean is not None:
            x = Image.fromarray(clean, "RGBA")
        if kind == "PNG":
            x.save(b, "PNG", optimize=True)
        else:
            x.save(b, "WEBP", lossless=True, quality=100, method=6)
        return "data:image/%s;base64,%s" % (kind.lower(), base64.b64encode(b.getvalue()).decode("ascii"))
    return dict(icon64=url(logo, 64), icon180=url(icon, 180), icon512=url(logo, 512), logo208=url(logo, 208), logo512=url(logo, 512),
                logo700=url(logo, 700, "WEBP"), tile512=url(icon, 512))


B64 = r"[A-Za-z0-9+/]+={0,2}"


def swap(s, rx, new, what, log):
    """Ingenium's own picture of itself, given way to Phaistos's: every place it stands (the page keeps copies of some parts)"""
    s, n = re.subn(rx, new, s)
    log("  %-58s %d" % (what, n))
    if n == 0:
        sys.exit("make_phaistos.py: %s: not found" % what)
    return s


def own_pictures(s, pic, log):
    log("Phaistos's logo in the places Ingenium's seal stood:")
    s = swap(s, r'var I=\{"day": \["data:image/png;base64,' + B64 + r'", "data:image/png;base64,' + B64 + r'"\], "night": \["data:image/png;base64,'
             + B64 + r'", "data:image/png;base64,' + B64 + r'"\]\}',
             lambda m: 'var I=' + json.dumps({"day": [pic["icon64"], pic["icon180"]], "night": [pic["icon64"], pic["icon180"]]}),
             "the window's first icons, by day and by night", log)
    s = swap(s, r'(<img alt="" width="104" height="104" src=")data:image/png;base64,' + B64 + r'(" data-night=")data:image/png;base64,' + B64 + '"',
             lambda m: m.group(1) + pic["logo208"] + m.group(2) + pic["logo208"] + '"', "the picture while the app opens", log)
    s = swap(s, r'var ICON=\{"day": "data:image/png;base64,' + B64 + r'", "night": "data:image/png;base64,' + B64 + r'"\}',
             lambda m: 'var ICON=' + json.dumps({"day": pic["logo512"], "night": pic["logo512"]}), "the seal drawn on canvases (and the window's icons)", log)
    for k in ("ingenium", "ingeniumN"):
        s = swap(s, r'"%s":\[\{"z":0,"src":"data:image/png;base64,' % k + B64 + r'"\}(?:,\{"z":[0-9.]+,"src":"data:image/png;base64,' + B64 + r'"\})*\]',
                 lambda m: '"%s":[{"z":0,"src":"%s"}]' % (k, pic["logo512"]), "the layered seal (%s)" % k, log)
        s = swap(s, r'"%s":"data:image/webp;base64,' % k + B64 + '"', lambda m: '"%s":"%s"' % (k, pic["logo700"]), "the flat crest (%s)" % k, log)
    return s


# words that speak of purple, and names of purple things, where Phaistos shows them
WORDS = [("Not sure what to do? Press the large purple key.", "Not sure what to do? Press the large yellow key."),
         # 3.27: the Guide's line on a Code session still named a purple key
         ("the purple key in the message box stops it", "the yellow key in the message box stops it"),
         ('OWN=["Trained in Mentes","Amethyst",', 'OWN=["Trained in Mentes","Onyx",'),
         ('["DeepSeek","Indigo",', '["DeepSeek","Slate",'),
         # 3.31: Custodia's caption named the lamps by Ingenium's colour; in Phaistos the lamps with a way back are gold
         ('<b>Violet</b> has a way back; <b>amber</b> has none yet.', '<b>Gold</b> has a way back; <b>amber</b> has none yet.'),
         # 3.7: the name on the loading page, and wherever the page it is made from still wrote its own name in its markup
         ('<h1 class="ib-name">Ingenium</h1>', '<h1 class="ib-name">Phaistos</h1>'),
         ('<div class="intro-word">Ingenium</div>', '<div class="intro-word">Phaistos</div>'),
         ('<span id="footName">Ingenium</span>', '<span id="footName">Phaistos</span>'),
         # 3.8: About tells of Phaistos alone (her words: "Phaistos' About panel mentions Tabula and the other mini apps from Ingenium
         # that Phaistos does not carry, please rewrite the About panel to actually reflect the Phaistos app")
         ('<p class="small">Your own studio for local AI models. It runs on this device and keeps your work here. The phone, tablet and computer apps carry their own engine (llama.cpp) and built-in models; the page in a web browser uses the engine inside the page. It reaches the internet only when you ask for it: a connection, web search, research, or a copy of an app sent online.</p>',
          '<p class="small">Phaistos is your quiet place on this device to talk, write code and choose the minds that help you. It runs here, with its own engine (llama.cpp) and its own models, and keeps everything here: your conversations, the minds you keep and your settings. It goes online only when you ask it to: to bring in a model, or to open a link.</p>'),
         ('<p class="small">Schedae minds the quick notes, Clepsydra pours the hours with Custodia watching the long stretches, Tabula writes, and Abacus reckons.</p>',
          '<p class="small">Chat and Code are where you work with a mind; Mentes keeps the minds, and Concordia asks several of them at once. Down the right side, Schedae keeps your quick notes, Clepsydra keeps the time while you work, and the bell keeps your reminders.</p>'),
         ('<p class="small muted" id="rmProbe"></p><p class="small muted">The right click panel: right click any text field. If it does not appear, this line counts what arrived; copy it when reporting.</p>',
          '<p class="small muted" id="rmProbe" hidden></p>'),
         ('<p class="small muted" id="deskProbe"></p>', '<p class="small muted" id="deskProbe" hidden></p>'),
         # 3.8: a thought parked waits in Phaistos itself (runtime.js keeps it in the side key's own panel; Phaistos has no Vesta)
         ('var note=el("div","small muted","It waits on the Vesta page until you are ready.");', 'var note=el("div","small muted","It waits here, under the thought bubble, until you are ready.");'),
         ('note.textContent="Parked. "+n+" waiting on the Vesta page.";', 'note.textContent="Parked. "+n+" waiting under the thought bubble.";')]
# 3.8: Schedae's papers are Phaistos's own, with their own names by day and by night (her words: "I want the sticky notes to have their
# own colour shades and their own pointer colour shade names and their own Night mode colour palette"). The ids stay, so every note
# kept keeps its paper. By day: the sea, marble, gold leaf, a morning haze, a blush, an olive leaf; by night each its own deep shade.
PAPERS = [  # id, day name, night name, day top, day foot, night face, night edge
    ("violet", "Aegean", "Night sea", "#e6f1fc", "#d2e5f7", "#183252", "#0f2139"),
    ("ivory", "Parian marble", "Basalt", "#fdfdfb", "#eeeeeb", "#2a323e", "#1b212a"),
    # 3.11: its night is dark bronze, as every other paper's night is dark (her words, 1 December 2026: "The new "Lamplight" sticky notes colour
    # shade looks absolutely horrible on Night mode and needs to be removed immediately. It is entirely too light against the dark surface")
    ("gold", "Gilded", "Bronze", "#f8efd3", "#ecdeb3", "#3b2f19", "#281f0f"),
    ("sky", "Morning haze", "Deep harbour", "#e8f6f8", "#d3ebf0", "#163a44", "#0e272e"),
    ("rose", "Blush", "Wine-dark", "#fceef1", "#f5dce3", "#401c24", "#2a1217"),
    ("sage", "Olive leaf", "Olive grove", "#eef2e4", "#dfe7cf", "#2c3522", "#1d2416"),
    # 3.9: four more, from her other apps, as many as Inkwell's (her words, 30 November 2026: "I want a lavender colour added to Phaistos'
    # sticky notes colour shades with its own Night mode colour, add the purple colour shades from Ingenium's sticky notes. I want the
    # Wisteria shade and the Aubergine or dark plum from Clavis to also be added ... while keeping Phaistos' own colour palette at its core")
    ("lavender", "Lavender", "Amethyst", "#eee6fa", "#e1d5f5", "#2f2545", "#1f182e"),
    ("wisteria", "Wisteria", "Aubergine", "#ebe2f5", "#dccdee", "#34203b", "#221527"),
    ("hydrangea", "Hydrangea", "Twilight", "#e3e5f8", "#d2d5f1", "#222845", "#151a2e"),
    ("orchid", "Orchid", "Mulberry", "#f5e2f0", "#eacfe4", "#3b1e37", "#271324"),
    # 3.48: four plain shades (her words, 14 December 2026: "I want you to add a white, light grey, dark grey, and black colour shades to the
    # sticky notes colour shades on all of my apps's Schedae panel ... I want those colour shades shown on both Day and Night mode inside of
    # my apps"). She first chose B on the preview (each keeps its day shade by night); on 17 December she asked instead: "please only
    # show the dark colour shades of the sticky notes on Night mode and keep the light ones on Day mode." So by night each turns to its
    # own dark twin, as every other paper does (the preview's choice A): White becomes Moonstone, Light grey Pewter and Dark grey
    # Graphite, and Black stays a true black. The writing on each is set by the page it is made from and by design.css (by day White and
    # Light grey dark, Dark grey and Black light; by night all four light). The same day, her words: "The white sticky notes do not look
    # white at all.", "Neither does the black sticky notes." and "the white and black colours look tinted and off": White's foot and edge
    # are pale and neutral; Black is a true black, #0d0d0d; Moonstone is a neutral grey, with no tint.
    ("white", "White", "Moonstone", "#ffffff", "#fafafa", "#464646", "#2d2d2d"),
    ("lightgrey", "Light grey", "Pewter", "#e3e5e8", "#d4d7dc", "#34373d", "#212327"),
    ("darkgrey", "Dark grey", "Graphite", "#4b4f56", "#3e4249", "#27292e", "#18191c"),
    ("black", "Black", "Black", "#0d0d0d", "#000000", "#0d0d0d", "#000000")]
# 3.48: the four's night twins go only on a note or a paper dot, never on another white or grey gradient in a menu or panel (k:1)
KEEP_SHADE = ("white", "lightgrey", "darkgrey", "black")
# 3.48: Moonstone and Black by night take a neutral lit edge, with no warm cast (l:1; the note dress reads it, build_page.py 8.56)
NEUTRAL_LIT = ("white", "black")
# 3.48: the light a paper dot catches by night, where it is not the night papers' own: Black's keeps only a faint gleam (as Ingenium's
# build_page.py 8.56)
GLEAM = {"black": "radial-gradient(circle at 34% 28%,rgba(255,255,255,.12) 0%,rgba(255,255,255,.04) 38%,rgba(255,255,255,0) 58%,rgba(0,0,0,.3) 100%)"}
PURPLE_OK = ("lavender", "wisteria", "hydrangea", "orchid")   # the papers she asked for in purple's hues, by name


def papers(s, log):
    def rgbt(h):
        return ",".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))
    cols = "var STICKY_COLORS=[\n" + ",\n".join('  {id:"%s", name:"%s", night:"%s", bg:"linear-gradient(180deg, %s, %s)"}' % (i, a, b, t, f) for i, a, b, t, f, _, _ in PAPERS) + "];"
    s, n1 = re.subn(r"var STICKY_COLORS=\[[\s\S]*?\];", lambda m: cols, s, count=1)
    flat = "var STICKY_FLAT={" + ",".join('%s:"%s"' % (i, t) for i, _, _, t, _, _, _ in PAPERS) + "};"
    s, n2 = re.subn(r"var STICKY_FLAT=\{[^}]*\};", lambda m: flat, s, count=1)
    # 3.48: the four plain shades are marked (k:1), so the night dress takes their twins only on a note or a paper dot
    day = "var DAY = {\n" + ",\n".join("    '%s': { p:'%s', e:'%s', n:'%s'%s%s%s }" % (rgbt(t), p_, e, b, ", k:1" if i in KEEP_SHADE else "",
                                                                                  ", l:1" if i in NEUTRAL_LIT else "",
                                                                                  ", g:'%s'" % GLEAM[i] if i in GLEAM else "")
                                        for i, a, b, t, f, p_, e in PAPERS) + "\n  };"
    s, n3 = re.subn(r"var DAY = \{\n    '[0-9,]+': \{ p:[\s\S]*?\n  \};", lambda m: day, s, count=1)
    night = {i: p_ for i, _, _, _, _, p_, _ in PAPERS}
    found = set()
    def nightrule(m):
        found.add(m.group(2))
        return m.group(1) + "--phx-own:1;background:" + night.get(m.group(2), "#183252") + m.group(3)
    s, n4 = re.subn(r'(body\[data-theme="night"\] \[data-sn-col="(\w+)"\],body\[data-theme="night"\] \[data-paper-dot="\2"\]\{)background:#[0-9a-fA-F]{6}( !important\})', nightrule, s)
    # 3.9: the papers she asked for in purple's hues stay as they are (their exact colours only); every other night paper is never in
    # purple's hues, or the builder would move it
    for i_, _, _, t, f, p_, e in PAPERS:
        for c in (t, f, p_, e):
            rgb = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
            if i_ in PURPLE_OK:
                NP.ALLOW.add(rgb)
            elif i_ not in PURPLE_OK and c in (p_, e) and NP.is_purple(*rgb):
                sys.exit("make_phaistos.py: the night paper %s is a purple" % c)
    # every paper is a note's own colour, kept when the app opens again (the page knew only its first six)
    ids = "var VALID_NOTE_IDS={" + ",".join("%s:1" % x[0] for x in PAPERS) + "};"
    s, n5 = re.subn(r"var VALID_NOTE_IDS=\{[^}]*\};", lambda m: ids, s, count=1)
    # the new papers' night faces, beside the first six's
    extra = "".join('body[data-theme="night"] [data-sn-col="%s"],body[data-theme="night"] [data-paper-dot="%s"]{--phx-own:1;background:%s !important}' % (i_, i_, p_)
                    for i_, _, _, _, _, p_, _ in PAPERS if i_ not in found)   # (the papers the page it is made from has no night rule for)
    k = s.find("</head>")
    s = s[:k] + '<style id="phaistos-papers">' + extra + "</style>\n" + s[k:]
    if (n1, n2, n3, n5) != (1, 1, 1, 1) or n4 < 6 or not {"violet", "ivory", "gold", "sky", "rose", "sage"} <= found:
        sys.exit("make_phaistos.py: Schedae's papers were not all found (%d %d %d %d %d)" % (n1, n2, n3, n4, n5))
    log("  Schedae's papers: Phaistos's own six, four from her other apps and four plain shades (%d in all), named by day and by night" % len(PAPERS))
    return s
# colours chosen one by one, where moving by lightness alone would lose a difference that matters
CHOSEN = [('color:"#708"', 'color:"#1e3a8a"'),                     # the code's keywords: navy (CodeMirror's own were purple)
          ('color:"#219"', 'color:"#8a6100"'),                     # its atoms, true and false, links: dark gold
          ('color:"#30a"', 'color:"#0b5d7a"'),                     # its local names: dark sea blue
          ('backgroundColor:"#ff00ff8a"', 'backgroundColor:"#f2c94c8a"'),   # the chosen search match: gold, not magenta
          ('background:"#75d"', 'background:"#d4a62a"'),           # a changed line's mark
          ('.ic-ingenium .tok-propertyName{color:#8b2f6f}', '.ic-ingenium .tok-propertyName{color:#8a4b14}'),
          ('.ic-ingenium.ic-dark .tok-propertyName{color:#f0a6d8}', '.ic-ingenium.ic-dark .tok-propertyName{color:#f0c08a}'),
          ('["#f3c9d6","#d9a2c9","#5b2147"]', '["#f6d5c6","#e2a98c","#6b301a"]'),   # a profile's colour: terracotta for mauve
          ('["#b0578f","#f0b3d8"]', '["#b8693a","#f3c9a6"]')]                       # copper for berry


# 3.51 (18 December 2026): two small fixes in the page's own code, each found exactly once or the build stops.
#   - The browser's start page ("Pick up where you left off"): each tile's mark tells its colour by number (data-ink), so Blush gives the
#     marks its own rose by day and wine by night (design.css, 3.51). Her words (14 December 2026): "The "Pick-up from where you left
#     off" card has the same light blue colours of the ltitle symbols in light blue on Blush/Dark red mode and does not seem to have a
#     Blush mode Day and Dark mode look unlike the light pastel blue/Dark Midnight blue mode on Phaistos. Please make the fix and give it
#     its own look on the Blush theme for both Day and Night mode."
#   - The Engine panel's resting line read "Pages load undefined when they need it" when the chosen model had no name of her own; it
#     names the model the way the Load key beside it does.
FIXES_351 = [('e.style.background=INKS[s%INKS.length];return e;}',
              'e.style.background=INKS[s%INKS.length];e.setAttribute("data-ink",s%INKS.length);return e;}'),
             ('fine.textContent=ch?("Pages load "+ch.customName+" when they need it, or press Load."):',
              'fine.textContent=ch?("Pages load "+(ch.customName||ch.name||"the model")+" when they need it, or press Load."):')]


def fixes_351(s, log):
    for a, b in FIXES_351:
        n = s.count(a)
        if n == 0 and s.count(b) == 1:   # 8.65: the page it is made from carries this mend already (modules/r374.js)
            log("  3.51: %-60s already in the page" % a[:60])
            continue
        if n != 1:
            sys.exit("make_phaistos.py: a 3.51 fix was found %d times: %s" % (n, a[:70]))
        s = s.replace(a, b)
        log("  3.51: %-60s %d" % (a[:60], n))
    return s


def boot_hold(s, log):
    """3.74: the loading screen lets go only once Phaistos's own script has run. Until 3.73 it let go as soon as the page it is made from was
    ready (window.__ingReady), at about 40 MB of the page, while Phaistos's sheet and script stand at its very end: on a fast computer the
    page then showed for two to three seconds what it came with (its terms under the other name, the door half dressed), and for longer on
    a tablet. Its tick now also waits for window.__phxRun, set just after Phaistos's script (build, below), or else for the page to have
    been read to its end (document.readyState). The three lines it says when it is slow or starts again name Phaistos."""
    k = s.find("function tick(){if(finished)return;")
    a = s.rfind("<script", 0, k) if k >= 0 else -1
    b = s.find("</script>", k) if k >= 0 else -1
    if k < 0 or a < 0 or b < 0:
        sys.exit("make_phaistos.py: the loading screen's script was not found")
    seg = s[a:b]
    for old, new in (('if(window.__ingReady===true){done();return;}',
                      'if(window.__ingReady===true&&(window.__phxRun===true||document.readyState!=="loading")){done();return;}'),
                     ("press Refresh to start Ingenium again.", "press Refresh to start Phaistos again."),
                     ('say("Ingenium did not finish starting.', 'say("Phaistos did not finish starting.'),
                     ('"Starting Ingenium again. Your work is saved."', '"Starting Phaistos again. Your work is saved."')):
        n = seg.count(old)
        if n != 1:
            sys.exit("make_phaistos.py: the loading screen: %r found %d times, not once" % (old[:44], n))
        seg = seg.replace(old, new)
    if "Ingenium" in seg:
        sys.exit("make_phaistos.py: the loading screen's script still names Ingenium")
    log("  the loading screen: it waits for Phaistos's own script, and its words name Phaistos")
    return s[:a] + seg + s[b:]


EARLY_CHOICES = "(function(h){var g=function(k){try{return localStorage.getItem(k);}catch(e){return null;}};"


def choices_early(s, log):
    """3.74: Phaistos's own choices (its colour, its metal, its Home keys and its side bar dots) are read as the page starts under the names
    they are kept by. The page keeps its small store under its edition's name (the script ing-own-store puts "ing-gift:" before every name)
    and each person's under their own (ing-profiles-boot puts "@p..." after it, for every person but the first). The page's first line,
    which stands before both, asked for the bare "phx-pal" and found nothing, so every start began in the light blue palette with the royal
    gold, and a person who chose Blush saw it only when Phaistos's own script ran, at the very end of the page. The reading now stands right
    after those two scripts, so it asks through them, as Phaistos's own script does when it keeps a choice (choose, in runtime.js)."""
    head = s[:s.find("</head>")]
    a = head.find('<script id="phaistos-boot">')
    z = head.find("</script>", a) if a >= 0 else -1
    k0 = head.find(EARLY_CHOICES, a) if a >= 0 else -1
    end = "})(document.documentElement);"
    k1 = head.find(end, k0) if k0 >= 0 else -1
    o = head.find('<script id="ing-own-store">')
    p = head.find('<script id="ing-profiles-boot">')
    q = head.find("</script>", p) if p >= 0 else -1
    if min(a, z, k0, k1, o, p, q) < 0 or not (a < k0 < k1 < z < o < p < q):
        sys.exit("make_phaistos.py: the first line's choices, or the store's two scripts after it, are not where they were")
    early = head[k0:k1 + len(end)]
    if early.count("localStorage") != 1 or 'data-phx-pal' not in early or "</script" in early:
        sys.exit("make_phaistos.py: the first line's choices are not the reading they were")
    s = s[:k0] + s[k1 + len(end):]
    ins = q - len(early) + len("</script>")
    s = s[:ins] + '\n<script id="phaistos-choices">' + early + "</script>" + s[ins:]
    log("  the choices (colour, metal, Home keys, side bar dots) read after the store's own two scripts, under the names they are kept by")
    return s


def replace_each(s, pairs, what, log):
    for a, b in pairs:
        n = s.count(a)
        if n:
            s = s.replace(a, b)
        log("  %s: %-60s %d" % (what, a[:60], n))
    return s


# 3.27 (5 December 2026): the languages (lang/lingua.js and lang/<code>.json, from Ingenium 8.36). Her words: "I want Ingenium and
# Phaistos to be translated to French, Haitian Creole, Spanish, Portuguese, Italian, Dutch and German." The Gift edition carries each
# language's lines keyed by their English, in the name it came with. Phaistos speaks of itself alone, so its lines are made again here
# from the same files, and the blocks the Gift edition carries are set aside before any of Phaistos's own words are written (a word
# changed in the page must never be changed inside a translation, which would then say what the page no longer says):
#   - a line that names Ingenium names Phaistos, in its English and in each language (French writes "de Phaistos" where it wrote
#     "d'Ingenium": the file's "elide"); the language layer knows the app by that name (APP0), and runtime.js reads each line as Phaistos
#     says it (IngLang.pre), so a line the page still writes in the old name, or of an orb or a desk, is looked for in Phaistos's words;
#   - a line that names a thing Phaistos does not carry is left out, as each edition leaves them out (lang_build.WATCH);
#   - Clavis is named only in the lines of the module that carries it at her word (modules/r430.js);
#   - a line that speaks of a purple thing is left out: Phaistos shows none, so no translation of one stands in its page.
LANG_BLOCK = re.compile(r'<script type="application/json" id="ing-lang-([A-Za-z-]+)">.*?</script>', re.S)
PURPLE_WORD = re.compile(r"(?i)\b(?:purple|violet|violette|violets|violettes|lilac|lilas|lavender|lavande|mauve|mauves|amethyst|améthyste|"
                         r"indigo|orchid|orchidée|pourpre|vyolèt|lila|lavand|mov)\b")


def lift_languages(s):
    """the language blocks the Gift edition carries, each set aside in a mark of its own (put back, as Phaistos's, by put_languages)"""
    codes = []

    def cut(m):
        codes.append(m.group(1))
        return "<!--PHX_LANG_%s-->" % m.group(1)
    return LANG_BLOCK.sub(cut, s), codes


# 3.72: the pictures runtime.js (SAY) draws in their place, the same in every language: no green picture in Phaistos
GREEN_PICTURE = re.compile("[\U0001F331\U0001F33F\U0001F332\U0001F333\U0001F340\U0001F343\U0001F49A\U0001F7E2\U0001F96C]")


def to_phaistos(t, elide=None):
    for a, b in elide or []:
        t = t.replace(a + "Ingenium", b + "Ingenium")
    # 3.79: German and Dutch write the app's possessive as one word ("in Ingeniums eigenem Ordner"), which the rename below did not
    # reach, so the line still named the app, fit() left it out, and it read in English (in German, the line of 3.41 on getting
    # Blender). A name that ends in s takes an apostrophe there instead: "in Phaistos’ eigenem Ordner"
    t = re.sub(r"\bIngeniums\b", "Phaistos\u2019", t)
    t = GREEN_PICTURE.sub("\u2726", t).replace("\u2705", "\u2713")
    return re.sub(r"\bINGENIUM\b", "PHAISTOS", re.sub(r"\bIngenium\b", "Phaistos", t))


def put_languages(s, codes, log):
    sys.path.insert(0, ing())
    import lang_build as LB
    r430 = open(os.path.join(ing(), "modules", "r430.js"), encoding="utf-8").read()
    own = sorted({w.strip().rstrip(":").strip() for w in re.findall(r'"([^"\\]*Clavis[^"\\]*)"', r430)} - {"Clavis"}, key=len, reverse=True)
    named = LB._named(s)
    absent = [w for w in LB.WATCH if w not in named and w != "Clavis"] + ["Ingenium", "INGENIUM"]
    # 3.75: Ingenium's What is new is not Phaistos's (whats_new has put Phaistos's own in its place), so a line of it that Phaistos's
    # page holds nowhere is left out: until 3.74 some 50 of them travelled, unseen, in each language (lang_build.unseen_news). And a
    # line of Phaistos's own What is new keeps its translation though it names Clavis: Phaistos shows it, so until 3.74 the line of
    # Clavis 209 read in English in every language
    own_news = {x[1] for x in json.load(open(os.path.join(HERE, "whats_new.json"), encoding="utf-8"))["lines"]}
    asked = set()
    for code in codes:
        asked |= set((LB.load(code) or {}).get("x") or {})
    # 3.86: the Gift edition says Reader for Lector (lang_build.said_for), so a line that names Lector travels as Phaistos's page says it
    said = LB.said_for(s)
    unseen = LB.unseen_news(s, said=lambda t: said(to_phaistos(t)), only=asked)

    def fit(k, v, el):
        """the line as Phaistos carries it, or None"""
        k2, v2 = said(to_phaistos(k)), said(to_phaistos(v, el))
        if k2 in unseen and k2 not in own_news:
            return None
        if not LB._keep(k2 + v2, absent) or PURPLE_WORD.search(k2) or PURPLE_WORD.search(v2):
            return None
        # a line that still names it in other letters (a file's name, ingenium.html) is one Phaistos's page never shows: left out,
        # so no translation of it can name the app
        if re.search(r"(?i)ingenium", k2 + v2):
            return None
        if ("Clavis" in k2 or "Clavis" in v2) and k2 not in own_news and not any(
                k2 == o or k2.startswith(o + " ") or k2.startswith(o + ":") for o in own):
            return None
        return k2, v2
    for code in codes:
        d = LB.load(code)
        if d is None:
            sys.exit("make_phaistos.py: the Gift edition carries lang/%s.json, which is not there" % code)
        LB.check(code, d)
        el = d.get("elide")
        out = {"x": {}, "g": {}, "p": []}
        left = 0
        # Phaistos's own lines (those of the files that name Phaistos) stand over a line renamed to the same English
        for mine in (False, True):
            for part in ("x", "g"):
                for k, v in (d.get(part) or {}).items():
                    if ("Phaistos" in k) != mine:
                        continue
                    kv = fit(k, v, el)
                    if kv:
                        out[part][kv[0]] = kv[1]
                    else:
                        left += 1
        pats, seen = [], set()
        for mine in (True, False):   # (the first pattern that fits a line is the one read: Phaistos's own first)
            for k, v in d.get("p") or []:
                if ("Phaistos" in k) != mine:
                    continue
                kv = fit(k, v, el)
                if not kv:
                    left += 1
                elif kv[0] not in seen:
                    seen.add(kv[0])
                    pats.append(list(kv))
        out["p"] = pats
        # 3.63: and the word that joins the last two names of a list ("et", "ak", "y"): until 3.62 Phaistos left it behind, so a list read
        # "Clavis, Lares and Inkwell" inside a French line
        for k in ("num", "time", "dates", "pad", "elide", "dnum", "and", "andBefore"):
            if k in d:
                out[k] = d[k]
        j = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
        if re.search(r"(?i)ingenium", j):
            sys.exit("make_phaistos.py: lang/%s.json: a line still names Ingenium in Phaistos's words" % code)
        j = j.replace("</", "<\\/").replace("<!--", "<\\u0021--")
        mark = "<!--PHX_LANG_%s-->" % code
        s = once(s, mark, '<script type="application/json" id="ing-lang-%s">%s</script>' % (code, j), "the place of the %s lines" % code)
        log("  the %s lines in Phaistos's words: %d whole, %d in pieces, %d with changing parts (%d left out)"
            % (code, len(out["x"]), len(out["g"]), len(out["p"]), left))
    return s


def home_help(s, log):
    """3.10: Help on Home speaks of Phaistos's own Home (the welcome card's box, its keys, the four rooms, where you left off, the Golden
    Tripod), each "Show me" pointing at it. The page it is made from spoke of its own Home, hidden in Phaistos: rooms and apps Phaistos does
    not carry (Build and Focus; Tabula, Abacus, Imago, Scriba and Fontes), and every "Show me" pointed at a part that is not shown."""
    rx = (r'dos:\[\["Take your next step","The large key: bring in a model, load it, or start a chat\.","#heroNext"\],\s*'
          r'\["Open a room","Chat, Code, (?:Build and Focus|Adamas and Vesta) each have a key\.","\.hx-work, \.hx-key"\],\s*'  # 3.72: the editions name Adamas and Vesta (8.79)
          r'\["Pick up where you left off","Your latest conversations, apps and documents, one press away\.","\.hx-recent"\],\s*'
          r'\["Open an app","Tabula, Abacus, Imago, Scriba and Fontes open on the Desk inside Ingenium\. Each can also open in a window of its own\.","\.hx-appsec, \.hx-app"\]\]')
    new = ('dos:[["Write to a mind","Write in the welcome card\'s box and press Enter: the conversation opens in Chat. Write, Explain, Code and Plan start your message for you.",".phx-ask"],'
           '["Take your next step","The keys under the box: bring in a mind, take the guided tour, or read the short guide.",".phx-keys"],'
           '["Open a room","Chat, Code, Mentes and Concordia each have a key under the welcome card.",".phx-rooms"],'
           '["Pick up where you left off","Your latest conversations, a press away.",".phx-left"],'
           '["Light the fire","Press the Golden Tripod, and its fire answers.",".phx-t3d"]]')
    s, n = re.subn(rx, lambda m: new, s)
    if n != 1:
        sys.exit("make_phaistos.py: Home's help was found %d times, not once" % n)
    s = once(s, 'plain:"If you ever feel lost, come back here: the large key at the top always points to one small next step.",',
             'plain:"If you ever feel lost, come back here: the welcome card always has one small next step for you.",', "Home's help, in plain words")
    s = once(s, '"Not sure what to do? Press the large purple key. It always points to one small step."',
             '"Not sure what to do? Write a few words in the welcome card\'s box and press Enter."', "Home's first tip")
    log("  Help on Home: Phaistos's own Home, each Show me on its own part      %d" % n)
    return s


# 3.27 (5 December 2026): the Quiet Screen of version 3.2 with its cities (from Ingenium 8.35): a paper lantern on the water and, across it, a
# city rendered in 3D. Phaistos shows it in its own colours, the elven night in navy and pale gold (thoughts/quiet_v3/palettes.js, the same
# lists Carpe Diem's and the Forge's builds read), and first the Minoan town across the bay (Phaistos was a Minoan palace); every other city is
# in the list. The starlit city brings its own sky, whose colours the page writes as colours (and so are moved off purple with the rest); its
# northern lights also mix in two colours the shader writes as numbers (a rose-lilac lower edge and an indigo top), which no reading of the
# page's colours finds: here a warm champagne and a clear blue, and every colour a shader writes is then read for purple (quiet_check).
QUIET_CALL = 'var QS=QuietScreen.create({id:"ingQuiet",night:night,still:still,tc:inbox,world:"starlit",places:places,place:"city",'
AURORA = (("vec3(1.0,0.76,0.97)", "vec3(1.0,0.90,0.70)"), ("vec3(0.36,0.33,0.98)", "vec3(0.30,0.46,0.86)"))
VEC3 = re.compile(r"vec3\(\s*([0-9]*\.?[0-9]+)\s*,\s*([0-9]*\.?[0-9]+)\s*,\s*([0-9]*\.?[0-9]+)\s*\)")


# 3.61 (22 December 2026): La Citadelle up close, the Quiet Screen's visit. Her words (19 December 2026), of its two pictures: "I approve of
# the Citadelle previews, it finally looks right on Day mode. Please build it into the app and commit and push it everywhere on all of my
# apps"; "I approve of the Citadelle previews on Night mode, everything looks great." (22 December 2026): "please finally build the new
# Citadelle design into the app and commit and push". The Gift edition carries the two pictures and their motion map as the block
# ing-scene-citadelle (build_page.py). Phaistos carries its own copy: their faint cool tint (the grey of the stone, the noise of the sky,
# hue about 231 to 240, a few points of chroma) moved off purple's hues to the blue beside them (visit_blue.py), since the pass below
# would turn those pixels gold: the clouds went yellow, the sky was speckled and the Night rock kept gold patches. The motion map holds
# its data in red and green alone, so it is never purple and is carried as it is. The block goes beside the page (carried.py, at the end
# of build()), as the street and the flowers do.
def visits():
    """La Citadelle's pictures, in Ingenium's Quiet Screen (read only when the step that takes in a newer Ingenium runs)"""
    return ing("thoughts", "quiet_v3", "visit")


def visit(s, log):
    VISITS = visits()
    sys.path.insert(0, ing("thoughts", "quiet_v3"))
    import places as QP   # noqa: E402  (the same places.py build_page.py writes the block with)
    import visit_blue as VB   # noqa: E402
    if QP.visit_ready(VISITS) != ["citadelle"]:
        sys.exit("make_phaistos.py: thoughts/quiet_v3/visit: La Citadelle's pictures are not all there")
    gift = QP.visit_blocks("ing-scene", VISITS)
    if s.count(gift) != 1:
        sys.exit("make_phaistos.py: the Gift edition does not carry La Citadelle's visit, as its pictures make it, once")
    pics, said = {}, []
    for lk in ("day", "night"):
        b, n, big = VB.picture(open(os.path.join(VISITS, "citadelle_%s.jpg" % lk), "rb").read())
        if NP.purple_pixels(b)[0] or NP.recolour_picture(b, "image/webp") is not None:
            sys.exit("make_phaistos.py: La Citadelle's %s picture still has purple in it" % lk)
        pics[lk] = (b, "image/webp")
        said.append("by %s %d pixels moved, none by more than %d of 255 (%d KB)" % ("Day" if lk == "day" else "Night", n, big, len(b) // 1024))
    own = QP.visit_blocks("ing-scene", VISITS, {"citadelle": pics})
    log("  La Citadelle up close: Phaistos's own two pictures, their cool tint moved off purple to blue: " + "; ".join(said))
    return s.replace(gift, own)


def quiet(s, log):
    pj = open(os.path.join(ing(), "thoughts", "quiet_v3", "palettes.js"), encoding="utf-8").read()
    order = json.loads(re.search(r"var QSC_ORDER = (\[[^\]]*\])", pj).group(1))
    m = re.search(r"phaistos:\s*\{\s*night:\s*qscLook\((\[[^\]]*\])\),\s*day:\s*qscLook\((\[[^\]]*\])\)", pj)
    if not m:
        sys.exit("make_phaistos.py: thoughts/quiet_v3/palettes.js has no look for Phaistos")
    night, day = (json.loads(m.group(k)) for k in (1, 2))
    if len(night) != len(order) or len(day) != len(order):
        sys.exit("make_phaistos.py: Phaistos's Quiet Screen look does not have its %d colours" % len(order))
    look = json.dumps({"night": dict(zip(order, night)), "day": dict(zip(order, day))}, separators=(",", ":"))
    s = once(s, QUIET_CALL, QUIET_CALL.replace('world:"starlit",places:places,place:"city",',
                                               'look:%s,world:"elven",places:places,place:"minoan",' % look), "the Quiet Screen's call")
    for a, b in AURORA:
        s = once(s, a, b, "a colour of the northern lights (%s)" % a)
    log("  the Quiet Screen in Phaistos's navy and pale gold, the Minoan town first; the northern lights' own two colours off purple   3")
    return s


def quiet_check(s):
    """every colour the Quiet Screen's shaders write as numbers (vec3 of three values from 0 to 1), read for purple"""
    i, j = s.find('<style id="qsc-css">'), s.find("window.QuietScreen={create:create")
    if i < 0 or j < i or s.count('<style id="qsc-css">') != 1:
        sys.exit("make_phaistos.py: the Quiet Screen's module was not found once in the page")
    bad = []
    for m in VEC3.finditer(s, i, j):
        v = [float(x) for x in m.groups()]
        if max(v) <= 1.0 and NP.is_purple(*(round(x * 255) for x in v)):
            bad.append((m.group(0), m.start()))
    return bad


def whats_new(s, log):
    """3.7: Phaistos's own What is new (whats_new.json) in place of the list the Gift edition carries (which spoke of another app's
    versions and had stopped long before); nothing is made when this version has no line, or a line names a later version. Her words
    (29 November 2026): "I can't check the Guide and the "What's new" panel because it hasn't been updated in the past 10 builds"."""
    L = json.load(open(os.path.join(HERE, "whats_new.json"), encoding="utf-8"))["lines"]
    key = lambda v: tuple(int(n) for n in str(v).split("."))
    vs = [x[0] for x in L]
    if VERSION not in vs:
        sys.exit("make_phaistos.py: whats_new.json has no line for Phaistos %s: write what this version changes there first" % VERSION)
    later = sorted({v for v in vs if key(v) > key(VERSION)}, key=key)
    if later:
        sys.exit("make_phaistos.py: whats_new.json speaks of %s, later than Phaistos %s" % (", ".join(later), VERSION))
    # 3.59: Ingenium is named only where she asked for it (21 December 2026: "adding Ingenium into Phaistos' provider list"), written
    # with an invisible word joiner inside the name (Inge\u2060nium), as modules/r449.js writes it, so runtime.js leaves it; the name
    # written plainly would be turned into Phaistos's on screen, and is still refused here
    if any(re.search(r"ingenium", x[1], re.I) for x in L):
        sys.exit("make_phaistos.py: a line of whats_new.json names Ingenium")
    # 3.72: no line names a page Phaistos does not carry (two lines of 3.69 named Vocatio, a page of the master and full editions only)
    for word, page in (("Vocatio", "career"), ("Career Studio", "career"), ("Lector", "lector")):
        if 'id="page-%s"' % page in s:
            continue
        named = sorted({x[0] for x in L if re.search(r"\b%s\b" % re.escape(word), x[1])}, key=key)
        if named:
            sys.exit("make_phaistos.py: whats_new.json names %s, a page Phaistos does not carry (%s)" % (word, ", ".join(named)))
    body = json.dumps([[x[0], x[1]] for x in L], ensure_ascii=False)
    n = 0
    out, k = [], 0
    while True:
        i = s.find("var NEW=[", k)
        if i < 0:
            break
        j = s.find("]];", i)
        if j < 0:
            sys.exit("make_phaistos.py: the end of What is new was not found")
        out.append(s[k:i]); out.append("var NEW=" + body[:-1] + "];"); k = j + 3; n += 1
    out.append(s[k:])
    if not n:
        sys.exit("make_phaistos.py: What is new (var NEW=[...]) was not found in the page")
    log("  What is new: Phaistos's own, %d lines (%d for %s), in %d place(s)" % (len(L), vs.count(VERSION), VERSION, n))
    return "".join(out)


# 3.47 (17 December 2026): the street of Babylon, live, opened from the Quiet Screen. Her words (14 December): "finally push the live
# interactive 3D rendition of Babylon and everything else from your latest previews into the app, I am tired of waiting and want it
# built into the app as you continue to work and refine it for my apps". The Gift edition carries the key (modules/r447.js), which does
# nothing until the page names the street. Phaistos carries its own copy (scenes/babylon.html.gz, checked against scenes/babylon.json):
# graded so that it shows no purple, by Day and by Night (its last pass moves each colour in purple's hues to navy or to warm earth, and
# its stills and portraits were graded the same way), and naming no other app. The page names it here, just before the module that reads
# it; the copy itself goes beside phaistos.html as carried-ing-scene-babylon.txt (carried.py, at the end of build()), since the page and
# the street together would pass GitHub's limit for one file, and every build of Phaistos puts it back (the Mac and Windows specs, and
# tools/app_page.py in the iPhone and Fire apps).
def street(s, log):
    d = os.path.join(HERE, "scenes")
    sj = json.load(open(os.path.join(d, "babylon.json"), encoding="utf-8"))
    raw = gzip.decompress(open(os.path.join(d, "babylon.html.gz"), "rb").read())
    if len(raw) != sj["size"] or hashlib.sha256(raw).hexdigest() != sj["sha256"]:
        sys.exit("make_phaistos.py: scenes/babylon.html.gz is not the street scenes/babylon.json names")
    t = raw.decode("utf-8")
    if 'window.STREET_GRADE="nopurple"' not in t[:4000]:
        sys.exit("make_phaistos.py: the street is not Phaistos's own copy (it does not ask for its grade)")
    if re.search(r"(?i)ingenium", re.sub(r"[A-Za-z0-9+/]{100,}={0,2}", "", t)):
        sys.exit("make_phaistos.py: the street names the other app")
    left = NP.check(t)
    # 3.54 (18 December 2026): Babylon made anew as a whole city (Urbs). Its surfaces carry pictures that are never shown as they are: normal
    # maps (whose colours are directions, by nature in blue and purple), barks, leaves and the light maps of its clouds. Each reaches the
    # screen only through the city's grade, which turns every colour in purple's hues to navy or to warm earth in four places: in each
    # surface's haze, in its tone curve and in a last pass over the whole finished picture (npShown over tScreen). So these pictures
    # (between ",tex:{" and "},stills:{" in URBS_DATA) are let through only when all four marks of that grade are in the file; the stills,
    # the one pictures shown as they are where 3D cannot be drawn, and every colour written in the page are checked as before.
    marks = ('npShown(texture2D(tScreen', 'gl_FragColor.rgb = npShown( gl_FragColor.rgb );',
             'color = npDec( npShown( npEnc( color ) ) );')
    ta, tb = t.find(",tex:{"), t.find("},stills:{")
    if left and 0 < ta < tb and all(t.count(k) == 1 for k in marks):
        through = [(w, at) for w, at in left if ta < at < tb and w.startswith("a picture (")]
        left = [(w, at) for w, at in left if (w, at) not in through]
        log("  the street's own surface pictures seen only through its grade (normal maps, barks, leaves, cloud light): %d let through"
            % len(through))
    if left:
        for what, at in left[:20]:
            log("  purple left in the street: %s at %d: %s" % (what, at, re.sub(B64, "<b64>", t[max(0, at - 80):at + 60]).replace("\n", " ")[:200]))
        sys.exit("make_phaistos.py: %d purples left in the street; Phaistos is not written" % len(left))
    css = '<style id="r447-css">'
    if s.count(css) != 1:
        sys.exit("make_phaistos.py: the street's key (modules/r447.js) is not in the Gift edition once")
    if 'id="ing-scene-babylon"' in s:
        sys.exit("make_phaistos.py: the Gift edition names a street already")
    i = s.find(css)
    place = ('<script type="text/plain" id="ing-scene-babylon" data-size="%d" data-sha256="%s" data-carried-from="babylon.html.gz"></script>\n'
             % (sj["size"], sj["sha256"]))
    log("  the street of Babylon: Phaistos's own copy (%d KB, %d KB compressed), no purple in it by Day or by Night, named before its key"
        % (len(raw) // 1024, len(open(os.path.join(d, "babylon.html.gz"), "rb").read()) // 1024))
    return s[:i] + place + s[i:]


def build(gift, out, key="phi", log=print):
    # 3.13: the Carved Phi is Phaistos's logo wherever it stands (3.8), and its gold art is in renders/phi. 3.12 was made without the third
    # word, so with the old default "tripod": its loading door showed the tripod picture and Home's doors had no gold at all (renders/tripod
    # does not exist). The key is the Phi's alone now, and the gold is counted before anything is written.
    if key != "phi":
        sys.exit("make_phaistos.py: Phaistos is made with the Carved Phi (phi), not %r" % key)
    s = open(gift, encoding="utf-8").read()
    m = re.search(r'var ING_EDITION="(\w+)"', s)
    if not m or m.group(1) != "gift":
        sys.exit("make_phaistos.py: Phaistos is made from the Gift edition alone (this page is %r)" % (m.group(1) if m else None))
    v = re.search(r'var ING_VERSION="([0-9.]+)"', s).group(1)
    # 3.70 (24 December 2026): What is new measured against Phaistos's own version. Ingenium 8.61 added a line "Nothing changes in this
    # edition" when no line is numbered as the page's version; read against the Gift edition's 8.x, Phaistos's 3.x lines never were, so
    # from 3.55 to 3.69 its list began with that line, numbered 8.x, and the Guide's key showed 8.x. Ingenium 8.77's modules/r222.js reads
    # PHX_VERSION first; a Gift edition older than 8.77 is given the same reading here.
    _nn_old = 'av=String(typeof ING_VERSION!=="undefined"?ING_VERSION:"");'
    _nn_new = 'av=String(W.PHX_VERSION||(typeof ING_VERSION!=="undefined"?ING_VERSION:""));'
    if s.count(_nn_old) == 1 and _nn_new not in s:
        s = s.replace(_nn_old, _nn_new)
        log("  What is new measured against Phaistos's own version (the Gift edition's reading of 8.61 to 8.76 corrected)")
    elif s.count(_nn_new) == 1 and _nn_old not in s:
        log("  What is new measured against Phaistos's own version (as the Gift edition gives it)")
    else:
        sys.exit("make_phaistos.py: What is new's newNow() is in neither form known; Phaistos's list would start with a line numbered as Ingenium")
    # 3.27: the languages set aside before any word of the page is changed (put back as Phaistos's own by put_languages, at the end)
    s, lang_codes = lift_languages(s)
    if lang_codes:
        s = once(s, 'var APP0 = "Ingenium";', 'var APP0 = "Phaistos";', "the language layer's name for the app")
    log("  the languages set aside, to be written again in Phaistos's words: %s" % (", ".join(lang_codes) or "none (a Gift edition older than 8.36)"))
    # 3.37 (9 December 2026): Opes's astrolabe in 3D (Ingenium's modules/r443.js) carries Phaistos's Phi on the seal of its drum, and not
    # Ingenium's seal: the seal's two pictures leave the page and the Phi (opes/phi.png, the Carved Phi's gold, 320 pixels) takes their place
    mo_ = re.search(r"/\*ING_OPES_PICS\*/(\{.*?\})/\*END_OPES_PICS\*/", s, re.S)
    if mo_:
        op_ = json.loads(mo_.group(1))
        op_.pop("sealDay", None); op_.pop("sealNight", None)
        phb = open(os.path.join(ing(), "opes", "phi.png"), "rb").read()
        if len(phb) < 4000 or phb[:8] != b"\x89PNG\r\n\x1a\n":
            sys.exit("make_phaistos.py: opes/phi.png is missing or not a PNG picture")
        op_["phi"] = "data:image/png;base64," + base64.b64encode(phb).decode("ascii")
        s = s[:mo_.start(1)] + json.dumps(op_, separators=(",", ":")) + s[mo_.end(1):]
        log("  Opes's astrolabe: the Phi on its seal, %d KB" % (len(phb) // 1024))
    else:
        print("make_phaistos.py: this Gift edition (%s) is older than 8.44: Opes keeps its golden disc" % v)
    # 3.26 (5 December 2026): from Ingenium 8.34 the Gift edition names Clavis nowhere, not even in its code (editions._no_clavis): the
    # stores a backup leaves out, the reason it gives for each, and the browser's private tab. Phaistos carries Clavis at her word (r430,
    # below), so these three come back as the editions that carry Clavis have them, and what Clavis keeps stays on the device, out of
    # every backup, as in 3.25.
    sys.path.insert(0, ing())
    import editions as _ed
    back = [e for e in _ed._no_clavis("gift") if e[2] in ("the backup's stores without Clavis's", "the backup's reasons without Clavis's store",
                                                          "the browser's private tab without Clavis's view")]
    if len(back) != 3:
        sys.exit("make_phaistos.py: editions.py no longer names the Gift edition's three Clavis keys")
    for old, new, label, _times in back:
        if s.count(old) == 1:
            continue   # a Gift edition older than 8.34 still has it (the reasons' shorter form is part of the longer)
        if s.count(new) != 1:
            sys.exit("make_phaistos.py: %s: neither form found once in the Gift edition" % label)
        s = s.replace(new, old)
    log("  Clavis's keys back in the backup's stores and reasons and in the browser's private tab   3")
    if "ING_ORBIT_ADD" not in s:
        print("make_phaistos.py: this Gift edition (%s) is older than 8.13: no tablet for a second person yet" % v)
    logos = json.load(open(os.path.join(HERE, "logos3.json"), encoding="utf-8"))
    if key not in logos:
        sys.exit("make_phaistos.py: no logo named %r (%s)" % (key, ", ".join(logos)))
    pic = pictures_of(key)
    # its own pictures first, then its words, then every colour and every picture moved off purple
    s = own_pictures(s, pic, log)
    # the window's icons stay the ones set in its head (the logo alone; the tile only for an iPhone or iPad's home screen): the page's own
    # redrawing of them, at each change of theme, stands aside in Phaistos
    n = s.count("function ingSyncIcons(){try{")
    if not n:
        sys.exit("make_phaistos.py: the page's icon redrawing was not found")
    s = s.replace("function ingSyncIcons(){try{", 'function ingSyncIcons(){if(window.ING_APP==="phaistos")return;try{')
    log("  the icons kept as set (the page's redrawing stands aside)        %d" % n)
    s = home_help(s, log)
    s = replace_each(s, WORDS, "words", log)
    s = papers(s, log)
    s = whats_new(s, log)
    s = quiet(s, log)
    s = visit(s, log)
    # 3.7: About shows Phaistos's own version (it showed the number of the edition Phaistos is made from, so Phaistos read as a version
    # of another app); the build number beside it is Phaistos's own too (refresh_apps.py stamps 3.7.<day>.<run>)
    vl = 'function ingVersionLine(){var n=ingBuildNo();return "Version "+ING_VERSION+'
    if not s.count(vl):
        sys.exit("make_phaistos.py: the version line was not found")
    s = s.replace(vl, 'function ingVersionLine(){var n=ingBuildNo();return "Version "+(window.PHX_VERSION||ING_VERSION)+')
    s = replace_each(s, CHOSEN, "colours", log)
    s = fixes_351(s, log)
    for a, b in fixed(P):
        s = s.replace(a, b)
    pal = NP.Palette(lambda L: by_lightness(P, L))
    s = NP.text(s, pal)
    s, changed = NP.pictures(s, pal, log)
    log("pictures moved off purple: %d SVG, %d PNG/WebP/JPEG" % tuple(changed))
    d, n = variables(P)
    css = "html:root{" + ";".join("--%s:%s" % kv for kv in d.items()) + "}" + 'html body[data-theme="night"]{' + ";".join("--%s:%s" % kv for kv in n.items()) + "}"
    # 3.51: in Blush by night the page Phaistos is made from sets its own night colours at a higher rank (its Blush copy,
    # html[data-phx-pal="blush"] body[data-theme="night"]), so the small gold words and the fills' highlight stayed a pale champagne
    # (#e1cf9c, #dac58d) there. They take the title's gold too, above that rank; Blush keeps its own rose accent.
    css += 'html[data-phx-pal="blush"][data-phx-metal] body[data-theme="night"]{--accent-deep:var(--phx-n-word);--fill-hi:var(--phx-n-hi)}'
    look = open(os.path.join(HERE, "look.css"), encoding="utf-8").read()
    court = open(os.path.join(HERE, "court.css"), encoding="utf-8").read()
    L = logos[key]
    word = open(os.path.join(HERE, "wordmark.svg"), encoding="utf-8").read().strip()
    phl = open(os.path.join(HERE, "phl.js"), encoding="utf-8").read()
    run = open(os.path.join(HERE, "runtime.js"), encoding="utf-8").read()
    emb = json.load(open(os.path.join(HERE, "emblems.json"), encoding="utf-8"))
    rd = os.path.join(HERE, "renders", key)
    def uri(f, mime):
        raw = open(os.path.join(rd, f), "rb").read()
        if re.search(r"_n\.webp$", f):
            raw = navy_enamel(raw)       # 3.8: a medallion's face by night is navy enamel, never black
        g = re.match(r"(?:emblem|house)_[A-Za-z]+(_b|_n|_bn)?\.webp$", f)
        if g:   # 3.56: the medallions' gold is the Send key's own (send_gold.py): by Day its lit gold, by Night its fire-lit bronze; silver stays silver
            raw = SG.send_gold(raw, night=bool(g.group(1) and g.group(1).endswith("n")))
        clean = NP.recolour_picture(raw, mime)          # the renders too are read for a stray tinted pixel at an edge
        if clean is not None:
            raw, mime = clean
        return "data:%s;base64,%s" % (mime, base64.b64encode(raw).decode("ascii"))
    # the gold painted as Vocatio's compass is painted (medal_render.py): the logos (the Carved Phi; the Golden Tripod, her backup, whose drawn flame
    # gives way to a live fire in the app), each page's medallion and Mentes's houses; in two metals (champagne gold; the silver look, her second
    # choice: suffix _s) and with a face for each palette (pale-blue porcelain; rose pearl for Blush: _b; black enamel by night: _n)
    def setof(fmt, keys):
        out = {}
        for m in ("", "_s"):
            for f in ("", "_b", "_n", "_bn"):
                d = {k: uri(fmt % (k, m + f), "image/webp") for k in keys if os.path.exists(os.path.join(rd, fmt % (k, m + f)))}
                if d:
                    out[m + f] = d
        return out
    EMB = ("chat", "code", "models", "blend", "guide", "settings")
    frames = {}
    for nm, fn in (("phi", "logo_frames%s.webp"), ("tripod", "tripod_frames%s.webp")):
        d = {m: uri(fn % m, "image/webp") for m in ("", "_s") if os.path.exists(os.path.join(rd, fn % m))}
        if d:
            frames[nm] = d
    # 3.31: the Phi in polished gold, turned in true 3D, one sheet for each of her three golds (phi_sleek.py: 41 frames from one side to the
    # other); every one there, or nothing is made
    # 3.64: and each gold its own Night sheet (phi3n_<gold>.webp), lit for a dark ground: her words (23 December 2026), "The Phaistos
    # title and logo looks blurry still. I want it to be more crisp and defined", and her standing rule, a Day look and a Night look
    # 3.74: the loop's name is "face"; from 3.64 to 3.73 it was "look", which overwrote the text of look.css read just above, so the head
    # carried a bare "_n" in its place: the top bar showed Ingenium's seal and words beside Phaistos's own (the name twice), and the loading
    # screen showed the page's plain white or flat navy until design.css arrived, near the end of the page
    phi3 = {}
    for tone in ("royal", "champagne", "antique"):
        for face, f3 in (("", "phi3_%s.webp" % tone), ("_n", "phi3n_%s.webp" % tone)):
            if not os.path.exists(os.path.join(rd, f3)):
                sys.exit("make_phaistos.py: the turned Phi is not all there (renders/%s/%s)" % (key, f3))
            phi3[tone + face] = uri(f3, "image/webp")
    phi3.update({"n": 41, "mid": 20, "cols": 21})   # 480-pixel frames, sharp on a Retina screen, in two rows of 21
    # 3.31: the introduction door's profile circles: the face's engine-turned pattern (no gold rim: she asked for the rims to go)
    ring = {}
    for nm in ("guil",):
        fr = "ring_%s.webp" % nm
        if not os.path.exists(os.path.join(rd, fr)):
            sys.exit("make_phaistos.py: the door's medallion is not all there (renders/%s/%s)" % (key, fr))
        ring[nm] = uri(fr, "image/webp")
    gold = {"frames": frames, "phi3": phi3, "ring": ring, "n": 32, "sweep": 24, "emblems": setof("emblem_%s%s.webp", EMB), "houses": setof("house_%s%s.webp", "VSMFO"),
            "flame": logos["tripod"]["layers"][2]["svg"] if "tripod" in logos else ""}
    # 3.13: every picture of the gold there, in both metals and every face, or nothing is made (3.12 went out with none: blank doors on Home)
    lack = [nm for nm in ("phi", "tripod") if not all(m in frames.get(nm, {}) for m in ("", "_s"))]
    for kind, keys in (("emblems", EMB), ("houses", "VSMFO")):
        for face in ("", "_b", "_n", "_bn", "_s", "_s_b", "_s_n", "_s_bn"):
            got = gold[kind].get(face, {})
            lack += ["%s%s %s" % (kind, face, k) for k in keys if k not in got]
    if lack:
        sys.exit("make_phaistos.py: the gold is not all there (renders/%s): %s" % (key, ", ".join(lack[:12])))
    design = open(os.path.join(HERE, "design.css"), encoding="utf-8").read()
    # the sheets go in without their notes: what she said while it was made stays in the builder, never in the app she gives
    nocom = lambda c: re.sub(r"/\*(?!PHX_)[\s\S]*?\*/", "", c)
    design, look, court = nocom(design), nocom(look), nocom(court)
    design, look, court = navy_night(design), navy_night(look), navy_night(court)   # 3.8: the night navy, never black and tan
    design, look, court = navy_deep(design), navy_deep(look), navy_deep(court)      # 3.11: deeper, a true midnight blue
    design, look, court = blush_night(design), blush_night(look), blush_night(court)   # 3.11: Blush's own night, a deep wine plum
    design, look, court = blush_day(design), blush_day(look), blush_day(court)   # 3.16: and Blush's own day: no Light blue left under Blush
    design, boot = boot_rules(design)   # 3.74: the loading screen's rules go in the head, so it wears its own colours from its first frame
    log("  the loading screen: %d rules of design.css moved to the head" % boot.count("{"))
    s = navy_page(s, log)
    run = (run.replace("/*PHX_LOGO*/null", json.dumps(L)).replace('/*PHX_WORD*/""', json.dumps(word)).replace('/*PHX_LEDE*/""', json.dumps(LEDE))
           .replace("/*PHX_EMB*/null", json.dumps(emb, separators=(",", ":"))).replace("/*PHX_GOLD*/null", json.dumps(gold, separators=(",", ":"))))
    # its name, its icons, its colour in the window's frame
    s = once(s, "document.write('<link rel=\"icon\" type=\"image/png\" sizes=\"64x64\" href=\"'+I[0]+'\"><link rel=\"apple-touch-icon\" sizes=\"180x180\" href=\"'+I[1]+'\">');",
             "", "Ingenium's own icons")
    icons = ('<link rel="icon" type="image/png" sizes="64x64" href="%s"><link rel="icon" type="image/png" sizes="512x512" href="%s">'
             '<link rel="apple-touch-icon" sizes="180x180" href="%s">' % (pic["icon64"], pic["icon512"], pic["icon180"]))
    k = s.find("</head>")
    head, n = re.subn(r'<meta name="theme-color" content="[^"]*">', '<meta name="theme-color" content="%s">' % P["bg"], s[:k])
    if n != 1:
        sys.exit("make_phaistos.py: the window's colour: found %d times in the head, not once" % n)
    s = head + s[k:]
    s = in_head(s, '<meta name="apple-mobile-web-app-title" content="Ingenium">', '<meta name="apple-mobile-web-app-title" content="Phaistos">', "the home screen's name")
    s = in_head(s, '<meta name="application-name" content="Ingenium">', '<meta name="application-name" content="Phaistos">', "the app's name")
    s = in_head(s, "<title>Ingenium</title>", "<title>Phaistos</title>", "the title")
    s = boot_hold(s, log)
    s = in_head(s, '<meta name="ingenium-build" content="">',
             '<meta name="ingenium-build" content=""><meta name="version" content="%s"><meta name="phaistos-build" content="%s">' % (VERSION, VERSION) + icons, "the build's mark")
    # before anything of the page runs: what it is, and that it asks for the second person's tablet
    stops = json.dumps([by_lightness(P, i / 100) for i in range(101)])
    guard = open(os.path.join(HERE, "guard.js"), encoding="utf-8").read().replace("/*PHX_STOPS*/[]", stops)
    s = in_head(s, '<meta charset="utf-8">', '<meta charset="utf-8">\n<script id="phaistos-boot">window.ING_APP="phaistos";window.PHX_VERSION=' + json.dumps(VERSION) + ';window.ING_ORBIT_ADD=true;(function(h){var g=function(k){try{return localStorage.getItem(k);}catch(e){return null;}};h.setAttribute("data-phx-pal",g("phx-pal")==="blush"?"blush":"sky");var m=g("phx-metal");h.setAttribute("data-phx-metal",/^(royal|champagne|antique|silver)$/.test(m||"")?m:"royal");h.setAttribute("data-phx-keys",g("phx-keys")==="garden"?"garden":"fresco");h.setAttribute("data-phx-dots",g("phx-dots")==="gold"?"gold":"blue");h.setAttribute("data-phx-logo","phi");})(document.documentElement);\n'
                + guard.replace("</script", "<\\/script") + '</script>', "the page's first line")
    s = choices_early(s, log)
    # 3.74: look.css must reach the head whole (from 3.64 to 3.73 a bare "_n" stood there instead, unseen by every check)
    if ".ph-brand{" not in look or "#ing-boot" not in look or "#ing-boot" not in boot or re.search(r"(?m)^_n$", look):
        sys.exit("make_phaistos.py: the head's look is not all there (look.css's top bar or loading screen, or design.css's loading screen)")
    i = s.find("</head>")
    s = s[:i] + '<style id="phaistos-look">' + css + "\n" + look + "\n" + court + "\n" + boot + "</style>\n" + s[i:]
    i = s.rfind("</body>")
    # 3.9: Cambridge winter nights in the nature sounds (her words, 30 November 2026: "Cambridge Winter nights is missing from Phaistos nature
    # sounds from the Display panel, this needs to be fixed"): her own recording, which the Gift edition leaves out, carried here at her word,
    # checked against nature/nature.json as the master edition checks it
    # (never by importing build_page.py: importing it runs a whole build of the other app's page)
    r423 = open(os.path.join(ing(), "modules", "r423.js"), encoding="utf-8").read()
    if r423.count('/*ING_CAMBRIDGE*/""') != 1:
        sys.exit("make_phaistos.py: modules/r423.js: its place for the recording is not there once")
    nj = json.load(open(os.path.join(ing(), "nature", "nature.json"), encoding="utf-8"))["cambridge"]
    nb = open(os.path.join(ing(), "nature", nj["file"]), "rb").read()
    if len(nb) != nj["bytes"] or hashlib.sha256(nb).hexdigest() != nj["sha256"]:
        sys.exit("make_phaistos.py: nature/%s: its size or fingerprint does not match nature.json" % nj["file"])
    r423 = r423.replace('/*ING_CAMBRIDGE*/""', '"' + base64.b64encode(nb).decode("ascii") + '"', 1)
    r423 = r423.replace("Your own recording in Cambridge: a strong winter wind", "Recorded in Cambridge: a strong winter wind")
    s = s[:i] + r423 + "\n" + s[i:]
    i = s.rfind("</body>")
    log("  Cambridge winter nights: carried in the nature sounds")
    # 3.8: the Golden Tripod in true 3D (tripod3d.js) and the library that draws it (three.js r128, MIT licence, kept whole with its notice)
    three = open(os.path.join(HERE, "vendor", "three.min.js"), encoding="utf-8").read()
    t3d = open(os.path.join(HERE, "tripod3d.js"), encoding="utf-8").read()
    if "SPDX-License-Identifier: MIT" not in three[:400]:
        sys.exit("make_phaistos.py: vendor/three.min.js has lost its licence notice")
    # 3.15: the heads are Vesta's pool made Phaistos's own (pool.js), and the far shore is the real outline of the land, read from a grid of
    # heights round the palace (land_dem.py: renders/land/heights.webp, public elevation data); the old land pictures and sky.js are gone
    skyjs = open(os.path.join(HERE, "pool.js"), encoding="utf-8").read()
    hraw = open(os.path.join(HERE, "renders", "land", "heights.webp"), "rb").read()
    if len(hraw) < 20000:
        sys.exit("make_phaistos.py: renders/land/heights.webp is missing or too small")
    skyjs = re.sub(r"/\*.*?\*/", "", skyjs, flags=re.S)   # (its notes stay in the source; the app carries the code alone)
    skyjs = "window.PHX_HEIGHTS=" + json.dumps("data:image/webp;base64," + base64.b64encode(hraw).decode("ascii")) + ";\n" + skyjs
    log("  the pool: the land's heights, %d KB" % (len(hraw) // 1024))
    # 3.16: each head's still picture (pool_stills.js: renders/pool), shown where the live water cannot be drawn, so no head is ever blank
    stills = pool_stills()
    skyjs = "window.PHX_POOL_STILLS=" + json.dumps(stills, separators=(",", ":")) + ";\n" + skyjs
    log("  the pool's still pictures: %d, %d KB" % (len(stills), sum(len(v) for v in stills.values()) * 3 // 4 // 1024))
    # 3.35: Babylon across the water (her words, 7 December 2026, her first request: the heads with the ancient cities' navigable landscapes;
    # and "real depth and real buildings"). The city is rendered in Blender (tools/babylon/babylon7.py) by day and by night, and packed by
    # pack_city.py into renders/city: its lightness by day and by night (Y), its colour by day and by night (C), its edge against the sky (A)
    # and its depth (D), each a grey picture; pool.js draws it behind the water and the tripod, and moves it only when she drags it.
    cdir = os.path.join(HERE, "renders", "city")
    cmeta = json.load(open(os.path.join(cdir, "city.json"), encoding="utf-8"))
    cplanes = {}
    for n in ("Y_day", "C_day", "Y_night", "C_night", "A", "D"):
        b = open(os.path.join(cdir, "city_%s.webp" % n), "rb").read()
        if len(b) < 4000:
            sys.exit("make_phaistos.py: renders/city/city_%s.webp is missing or too small" % n)
        cplanes[n] = "data:image/webp;base64," + base64.b64encode(b).decode("ascii")
    skyjs = "window.PHX_CITY=" + json.dumps({"meta": cmeta, "planes": cplanes}, separators=(",", ":")) + ";\n" + skyjs
    log("  Babylon across the water: %d KB" % (sum(len(v) for v in cplanes.values()) * 3 // 4 // 1024))
    # 3.37: from Ingenium 8.44 the page carries three.js once already, just before Opes's astrolabe (r443, <script id="ing-three">, the same
    # r128 file); the tripod and the pool draw with that copy, and none is added here
    if s.count('<script id="ing-three">') == 1:
        three_tag = ""
        log("  three.js: the page's own copy, before Opes's astrolabe (one copy, r128)")
    else:
        three_tag = '<script id="phaistos-three">' + three.replace("</script", "<\\/script") + '</script>\n'
    s = (s[:i] + three_tag + '<script id="phaistos-tripod">' + t3d.replace("</script", "<\\/script") + '</script>\n'
         + '<script id="phaistos-sky">' + skyjs.replace("</script", "<\\/script") + '</script>\n' + s[i:])
    i = s.rfind("</body>")
    # 3.14, her words (1 December 2026): "I also want for Clavis' search engine to be wired into both apps and their web browsers so that
    # Clavis becomes truly embedded in their ecosystems", and: "You can add Clavis to the Phaistos' full edition, you can exempt my rule."
    # Phaistos is one edition today, its full one; when it has a Standard edition beside it, Clavis rides with the Full alone.
    # Clavis's own page (the copy the master edition carries: apps/builtin, from apps/clavis_bring.py), checked here against builtin.json and
    # carried with its size and fingerprint, for the browser to check again before it opens it; its astrolabe laid flat, small (64 pixels),
    # by day and by night, for its tab; and modules/r430.js, which brings it into the browser's place for a search engine (r428)
    import gzip as _gz
    from PIL import Image
    bi = os.path.join(ing(), "apps", "builtin")
    cm = json.load(open(os.path.join(bi, "builtin.json"), encoding="utf-8"))["clavis"]
    cgz = open(os.path.join(bi, "clavis.html.gz"), "rb").read()
    craw = _gz.decompress(cgz)
    if len(craw) != cm["size"] or hashlib.sha256(craw).hexdigest() != cm["sha256"]:
        sys.exit("make_phaistos.py: apps/builtin/clavis.html.gz: its size or fingerprint does not match builtin.json")
    seal = json.load(open(os.path.join(bi, "clavis_mark.json"), encoding="utf-8"))["seal"]

    def small(b64):
        im = Image.open(io.BytesIO(base64.b64decode(b64))).convert("RGBA").resize((64, 64), Image.LANCZOS)
        o = io.BytesIO(); im.save(o, "PNG", optimize=True); blob = o.getvalue()
        fx = NP.recolour_picture(blob, "image/png")   # 3.15: no purple in Phaistos, not even in Clavis's small tab mark
        if fx:
            blob = fx[0]
        return "data:image/png;base64," + base64.b64encode(blob).decode("ascii")
    r430 = open(os.path.join(ing(), "modules", "r430.js"), encoding="utf-8").read()
    if "IngBrowser" not in r430 or 'id="wb-clavis-page"' in r430:
        sys.exit("make_phaistos.py: modules/r430.js is not the module that brings Clavis into the browser")
    s = (s[:i] + '<script type="text/plain" id="wb-clavis-page" data-size="%d" data-sha256="%s" data-version="%s">' % (cm["size"], cm["sha256"], cm["version"])
         + base64.b64encode(cgz).decode("ascii") + '</script>\n<script type="application/json" id="wb-clavis-seal">'
         + json.dumps({"day": small(seal["day"]["b64"]), "night": small(seal["night"]["b64"])}) + '</script>\n' + r430 + "\n" + s[i:])
    i = s.rfind("</body>")
    log("  Clavis %s: carried for the browser's search (%d KB), checked against builtin.json" % (cm["version"], len(cgz) // 1024))
    s = (s[:i] + '<style id="phaistos-design">' + design + '</style>\n<script id="phaistos-phl">' + phl.replace("</", "<\\/") + "</script>\n<script id=\"phaistos-run\">"
         + run.replace("</script", "<\\/script") + "</script>\n"
         # 3.74: Phaistos's script has run (or stopped): the loading screen may let go (boot_hold)
         + '<script id="phaistos-ready">window.__phxRun=true;</script>\n' + s[i:])
    s = put_languages(s, lang_codes, log)
    # 3.25 (4 December 2026): until 3.24 this guard took away every run of letters and digits before it looked (B64 matches any word),
    # so it could never find a name. Base64 is now taken away only in runs of 100 characters or more, as the pictures and packed files
    # are. Lakay is looked for in any letters; Clavis by its name as a person reads it (Clavis, CLAVIS), since the browser's own code
    # keys what it keeps for Clavis under that word (clavis:1, t.internal!=="clavis"), where Phaistos carries Clavis at her word.
    LONG64 = r"[A-Za-z0-9+/]{100,}={0,2}"
    bare = re.sub(LONG64, "", s).lower()
    # 3.14: Clavis is named where Phaistos carries it at her word (its page and astrolabe, r430, and What is new), and nowhere else
    allowed = re.sub(r'<script type="text/plain" id="wb-clavis-page"[^>]*>[^<]*</script>|<script type="application/json" id="wb-clavis-seal">[^<]*</script>'
                     r'|<style id="r430-css">[\s\S]*?\["p430"\]="running";\}catch\(_\)\{\}\s*</script>|var NEW=\[[\s\S]*?\]\];'
                     r'|<script type="application/json" id="ing-lang-[A-Za-z-]+">[\s\S]*?</script>', "", s)   # 3.27: r430's own lines, translated
    bare_c = re.sub(LONG64, "", allowed)
    for w, rx, src in (("Lakay", r"(?<![a-z0-9+/])lakay", bare), ("Clavis", r"(?<![A-Za-z0-9+/])(?:Clavis|CLAVIS)", bare_c)):
        hit = re.search(rx, src)
        if hit:
            sys.exit("make_phaistos.py: %s is named in the app (%r); Phaistos carries nothing of hers"
                     % (w, src[max(0, hit.start() - 60):hit.start() + 40]))
    s = street(s, log)
    # 3.87: the heads of Mentes, Concordia, the Guide and Settings stand before their cities, their keys folded into one corner key, and
    # each carries the instrument chosen of three of Phaistos's own, drawn live (heads/heads_build.py); put in before the checks below, so
    # that their words, colours and pictures are checked as the rest of the page is
    sys.path.insert(0, os.path.join(HERE, "heads"))
    import heads_build   # noqa: E402
    s = heads_build.heads_into(s, os.path.join(HERE, "pool.js"), log)
    gl = quiet_check(s)
    if gl:
        for what, at in gl[:20]:
            log("  purple left in a shader: %s at %d" % (what, at))
        sys.exit("make_phaistos.py: %d purples left in the shaders; Phaistos is not written" % len(gl))
    left = NP.check(s)
    if left:
        for what, at in left[:40]:
            log("  purple left: %s at %d: %s" % (what, at, re.sub(B64, "<b64>", s[max(0, at - 80):at + 60]).replace("\n", " ")[:200]))
        sys.exit("make_phaistos.py: %d purples left; Phaistos is not written" % len(left))
    log("no purple left: every colour written and every picture read again")
    # 3.47: the page in the repositories' form, the street beside it (carried.py); the page the apps carry is the two made whole again,
    # and that is the page whose fingerprint is printed (BUILD_INFO's), as every Phaistos build before 3.47 printed its one page's
    import importlib.util as _iu   # (carried.py beside this file: Phaistos's own copy of the code that keeps a page's large blocks beside it,
    _sp = _iu.spec_from_file_location("phaistos_carried", os.path.join(HERE, "carried.py"))   # loaded from here even when Ingenium's
    CR = _iu.module_from_spec(_sp)   # build folder, which holds a carried.py of its own, is on the path)
    _sp.loader.exec_module(CR)
    # 3.61: and its own copy of Clavis (wb-clavis-page, for the browser's search: modules/r430.js fetches it with ingFill before it reads
    # it), beside the page too: with Clavis 207 inside it, the page alone was 101,209,959 bytes, past the guard below. The apps carry the
    # page whole as before (each repository's tools/carried.py puts back every block that names its file, whatever its name)
    # 3.86: and the Quiet Screen's three largest lands, the elven valley's and Velaris's with their filmed falls and the quiet scenes' lake
    # (ing-quiet-place-vale, -city and -lake: the screen's wiring fetches each with ingFill the first time it is wanted, places.py); with them
    # inside it and the translations of Ingenium 8.90 and 8.91, the page alone would pass 101 MB
    LANDS_BESIDE = ("ing-quiet-place-vale", "ing-quiet-place-city", "ing-quiet-place-lake")
    rep, files = CR.split(s, base=os.path.join(HERE, "scenes"), also=("wb-clavis-page",) + LANDS_BESIDE)
    # 3.57: and the Quiet Screen's flowers (their pictures, ing-scene-qsc-flowers), beside the page too: the page alone would pass
    # GitHub's limit for one file with them inside it
    # 3.61: and La Citadelle's visit (its pictures, ing-scene-citadelle)
    if sorted(n for n, _ in files) != ["carried-ing-quiet-place-city.txt", "carried-ing-quiet-place-lake.txt", "carried-ing-quiet-place-vale.txt",
                                       "carried-ing-scene-babylon.txt", "carried-ing-scene-citadelle.txt", "carried-ing-scene-qsc-flowers.txt",
                                       "carried-wb-clavis-page.txt"]:
        sys.exit("make_phaistos.py: the page would carry beside it %s, not the street, the visit, the flowers, three lands and Clavis alone" % [n for n, _ in files])
    if len(rep.encode("utf-8")) > 100 * 1000 * 1000:
        sys.exit("make_phaistos.py: the page alone is %d bytes, too near GitHub's limit for one file" % len(rep.encode("utf-8")))
    # 27 December 2026 (her rule: each app stands on its own): the Gift edition carries Ingenium's kit store (the builder's: the build
    # files of Ingenium's own apps). Phaistos shows no page that builds, so it is left out, as ../passes/phaistos_388/drop_ingenium_kits.py
    # leaves it out of the page released before this rule (the same pattern, the same checks)
    rep, _kits = re.subn(r'\n?<script id="(?:ing-tail:)?ingenium-kit-bundle"[^>]*>[\s\S]*?</script>', "", rep)
    if re.search(r'<script id="(?:ing-tail:)?ingenium-kit-bundle"', rep) or not rep.rstrip().endswith("</html>"):
        sys.exit("make_phaistos.py: Ingenium's kit store could not be left out cleanly; Phaistos is not written")
    log("Ingenium's kit store left out (%d blocks): Phaistos has no builder" % _kits)
    whole = CR.whole(rep, dict(files))
    open(out, "w", encoding="utf-8").write(rep)
    CR.write(os.path.dirname(os.path.abspath(out)), files)
    h = hashlib.sha256(whole.encode("utf-8")).hexdigest()
    log("  the page %d bytes, with beside it %s; made whole, %d bytes"
        % (len(rep.encode("utf-8")), ", ".join("%s (%d bytes)" % (n, len(t)) for n, t in files), len(whole.encode("utf-8"))))
    print("Phaistos %s from the Gift edition of Ingenium %s: %s, %d bytes whole, sha256 %s, logo %s" % (VERSION, v, out, len(whole.encode("utf-8")), h, L["name"]))
    return h


if __name__ == "__main__":
    A = sys.argv[1:]
    if "--ingenium" in A:   # Ingenium's build folder, for this optional step (see ING_BUILD above)
        i = A.index("--ingenium")
        ING_BUILD = A[i + 1]
        del A[i:i + 2]
    if len(A) < 2:
        sys.exit(__doc__)
    build(A[0], A[1], A[2] if len(A) > 2 else "phi")

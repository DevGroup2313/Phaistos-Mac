"""Phaistos 4.11, the heads' instruments (Phaistos's own module, THE HEADS' INSTRUMENTS, LIVE): a true gold and a true dark red, and the
water clock made anew in Blender, built in. Her words (30 December 2026):
  "Please build the new water clock into the Phaistos app but you are regressing the other designs. The gold and the overall cards are
   all crappy looking and I am getting annoyed at how progressively worse they are getting. The gold is too faded and the red is now
   pink what even is this???"
Why the gold was faded and the red pink: the instruments' renderer is of the older kind that reads a colour written in hex as light
itself, not as a colour seen on a screen. So the gold written 0xd8963a was shown far paler than written, its clear coat laid a white
glaze over it, and the wine written 0x4a0d1e was shown as a raspberry pink; the garnet stone, though right, turned pink under the
bright sky's sheen on its glossy coat. Now:
  1. Every metal's colour (the gold, the pale gold, the bronze) and the dark red palette's wine enamel are read as the colours they are
     written as; the gold has no white coat and mirrors its surroundings fully, so it reads as worked gold, deep and warm.
  2. The dark red palette's garnet is a deeper red, with less gloss, so the sky's sheen never lifts it into pink, by Day or by Night.
  3. The water clock is the one made in Blender (make/heads/instruments/previews/ipv_waterclock2.py), which she approved: real glass
     and real water, the city seen through them. It is drawn ahead at each of its six levels (none, one, two, three, four, five or more
     models), in the blue palettes and the dark red one, by Day and by Night, and the picture of its level stands in the instrument's
     place. Pressing it runs the stream harder (its level rises by one while the stream runs) and names your model, as before.
usage: python3 inst411.py <page.html> <pictures.json>   (patched in place; each change found exactly once, or nothing is written)"""
import json, sys

MOD = "<script>/* PHAISTOS · THE HEADS' INSTRUMENTS, LIVE (3.87"


def once(s, old, new, what):
    if s.count(old) != 1:
        raise SystemExit("%s: expected once, found %d" % (what, s.count(old)))
    return s.replace(old, new)


def main(p, pics):
    page = open(p, encoding="utf-8").read()
    if page.count(MOD) != 1:
        raise SystemExit("the instruments' module stands %d times" % page.count(MOD))
    i = page.index(MOD); j = page.index("</script>", i)
    s = page[i:j]
    if "4.11 (30 December 2026)" in s:
        raise SystemExit("the page already holds 4.11's instruments")
    # 1. the metals' colours read as written; the gold without its white coat
    s = once(s, '''    gold: function (r) { return new THREE.MeshPhysicalMaterial({ color: 0xd8963a, metalness: 1, roughness: r == null ? 0.3 : r, clearcoat: 0.25, clearcoatRoughness: 0.2, envMapIntensity: 0.75 }); },
    pale: function () { return new THREE.MeshPhysicalMaterial({ color: 0xb98232, metalness: 1, roughness: 0.28 }); },
    bronze: function () { return new THREE.MeshPhysicalMaterial({ color: 0xc8793a, metalness: 1, roughness: 0.34 }); },''',
             '''    /* 4.11 (30 December 2026): a true gold. The colours are read as written (this renderer reads hex as light itself, so the gold
       written here was shown far paler than written); no white coat on the gold, and it mirrors its surroundings fully. */
    gold: function (r) { return new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0xd9a441).convertSRGBToLinear(), metalness: 1, roughness: r == null ? 0.26 : Math.max(0.16, r), envMapIntensity: 1.0 }); },
    pale: function () { return new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0xe2bb63).convertSRGBToLinear(), metalness: 1, roughness: 0.26, envMapIntensity: 1.0 }); },
    bronze: function () { return new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0xc27a3c).convertSRGBToLinear(), metalness: 1, roughness: 0.32 }); },''',
             "the metals")
    # 2. the dark red palette: a deeper garnet with less gloss; the wine enamel read as written
    s = once(s, '''canvasTex("garnet410", 512, 256, function (g, w, h) {
        noiseFill(g, w, h, "#4b0f20", "#7c2a40", 900, 7, 22); var r = rnd(9), i, j, x, y;
        g.globalAlpha = 0.24; g.strokeStyle = "#c06a82";''', '''canvasTex("garnet411", 512, 256, function (g, w, h) {
        noiseFill(g, w, h, "#3f0610", "#5e0d1d", 900, 7, 22); var r = rnd(9), i, j, x, y;
        g.globalAlpha = 0.22; g.strokeStyle = "#2a030a";''', "the garnet's colours")
    s = once(s, '''        g.strokeStyle = "rgba(240,206,214,.2)"; g.lineWidth = 1.2;
        for (i = 0; i < 6; i++) { g.beginPath(); x = r() * w; y = r() * h; g.moveTo(x, y); for (j = 0; j < 8; j++) { x += (r() - 0.5) * 40; y += (r() - 0.3) * 18; g.lineTo(x, y); } g.stroke(); } }, true),
      metalness: 0.05, roughness: 0.32, clearcoat: 0.35, clearcoatRoughness: 0.25 }); };''', '''        g.strokeStyle = "rgba(150,40,58,.22)"; g.lineWidth = 1.2;
        for (i = 0; i < 6; i++) { g.beginPath(); x = r() * w; y = r() * h; g.moveTo(x, y); for (j = 0; j < 8; j++) { x += (r() - 0.5) * 40; y += (r() - 0.3) * 18; g.lineTo(x, y); } g.stroke(); } }, true),
      metalness: 0.05, roughness: 0.42, clearcoat: 0.12, clearcoatRoughness: 0.3, envMapIntensity: 0.5 }); };''', "the garnet's gloss")
    s = once(s, '''return new THREE.MeshPhysicalMaterial({ color: 0x4a0d1e, metalness: 0.1, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.08 }); };''',
             '''return new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0x4a0d1e).convertSRGBToLinear(), metalness: 0.1, roughness: 0.24, clearcoat: 0.6, clearcoatRoughness: 0.12, envMapIntensity: 0.6 }); };''',
             "the wine enamel")
    # 3. the water clock made in Blender: its picture at its level stands in its place
    a = s.index("  MAKE.waterclock = function (ctx) {"); b = s.index("  /* Concordia, 1: the Roman balance */", a)
    s = s[:a] + '''  /* Mentes, 2: the water clock. 4.11 (30 December 2026): the water clock made anew in Blender (real glass and real water, the city seen
     through them), which she approved ("Please build the new water clock into the Phaistos app"): drawn ahead at each of its six levels,
     in the blue palettes and the dark red one, by Day and by Night (W.PHX_WC411), the picture of its level standing in its place. What
     is drawn live is only a clear shape over it, so the pointer and a press still find it. */
  MAKE.waterclock = function (ctx) {
    var root = new THREE.Group();
    var proxy = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.62, 2.5, 24), new THREE.MeshBasicMaterial({ transparent: true, opacity: 0, depthWrite: false, colorWrite: false }));
    proxy.position.y = 0.0; proxy.userData.own = true; root.add(proxy);
    var until = 0, shown = "";   /* (the stream runs three and a half seconds of the clock, however slowly the pictures come) */
    function level() { return Math.min(5, models().length); }
    function key(k) { return (palNow() === "blush" ? "blush" : "sky") + "_" + (ctx.night ? "night" : "day") + "_" + k; }
    function show(k) { var kk = key(k), u = W.PHX_WC411 && W.PHX_WC411[kk], b = ctx.box && ctx.box.style; if (!u || !b || shown === kk) return; shown = kk;
      try { b.setProperty("background-image", "url(" + u + ")", "important"); b.setProperty("background-size", "contain", "important"); b.setProperty("background-repeat", "no-repeat", "important");
        b.setProperty("background-position", "center", "important"); } catch (e) {} }
    show(level());
    return { root: root, size: 3.6, picture: true,
      tick: function (tt, dt, calm) { var on = Date.now() < until; show(Math.min(5, level() + (on ? 1 : 0))); return on || !calm; },
      parts: function () { return [proxy]; },
      hover: function () {},
      press: function () { snd(); until = Date.now() + 3500; var ms = models(); ctx.say(ms.length ? t("model") + ": " + ms[0] : t("none")); } };
  };

''' + s[b:]
    # the module hands the instrument its own box, and never clears a picture instrument's picture once drawn
    s = once(s, "var ctx = { pg: H.pg, night: H.nt, say: function (s) {", "var ctx = { pg: H.pg, night: H.nt, box: H.box, say: function (s) {", "the instrument's box")
    s = once(s, '''if (H.drawn92 !== dk) { H.drawn92 = dk; try { H.box.style.setProperty("background-image", "none", "important"); } catch (e) {} }''',
             '''if (H.drawn92 !== dk) { H.drawn92 = dk; try { if (!H.inst.picture) H.box.style.setProperty("background-image", "none", "important"); } catch (e) {} }''',
             "the still's clearing")
    page = page[:i] + s + page[j:]
    # the pictures, before the module; the water clock's stills (the first picture before the module runs) set to the new clock
    P = json.load(open(pics, encoding="utf-8"))
    if sorted(P) != sorted("%s_%s_%d" % (pal, lk, n) for pal in ("sky", "blush") for lk in ("day", "night") for n in range(6)):
        raise SystemExit("the water clock's pictures are not whole")
    tag = "<script>window.PHX_WC411=" + json.dumps(P, separators=(",", ":")) + ";</script>\n"
    page = page[:i] + tag + page[i:]
    k = page.index("window.PHX_INST_STILLS="); e = page.index("};", k)
    ST = json.loads(page[k + len("window.PHX_INST_STILLS="): e + 1])
    if "waterclock_day" not in ST or "waterclock_night" not in ST:
        raise SystemExit("the water clock's stills are missing")
    ST["waterclock_day"] = P["sky_day_2"]; ST["waterclock_night"] = P["sky_night_2"]
    page = page[:k + len("window.PHX_INST_STILLS=")] + json.dumps(ST, separators=(",", ":")) + page[e + 1:]
    open(p, "w", encoding="utf-8").write(page)
    print("4.11 instruments: a true gold, a true dark red, the water clock made in Blender (%d pictures)" % len(P))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])

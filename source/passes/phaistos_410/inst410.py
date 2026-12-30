"""Phaistos 4.10, the instruments drawn live (Phaistos's own module, THE HEADS' INSTRUMENTS, LIVE): they take the palette, the water
clock's water is made real, and the armillary sphere stands back and moves as a living thing. Her words (30 December 2026):
  "The 3D instruments of Phaistos do no take the colour palette of the Blush/Dark red colour theme and also everything is just dark red
   on Night mode with no variations or colour contrasts unlike the Light blue/Midnight blue colour theme."
  "The water inside of the water clock on the Mentes page for Phaistos look really fake and doe sno tlook real and refined enough and
   the Armillary sphere is too up close and is too rigid and zoomed in."
usage: python3 inst410.py <page.html>   (patched in place; each change found exactly once, or nothing is written)"""
import sys

ADD = r'''
  /* 4.10 (30 December 2026): the instruments take the palette. In Blush the lapis becomes a deep garnet of Phaistos's own (its darker
     bands and gold flecks as the lapis has them) and the navy enamel a wine enamel, by Day and by Night alike, as Sky keeps its midnight
     blue by Day and by Night; Sky and Peach keep their lapis and their navy. And the water clock's water made real: clear, deepening
     toward the floor, a rippled surface and a bright meniscus where it meets the glass, cut at its level by the glass's own shape (it no
     longer stands wider than the glass when it is low). Her words: "The 3D instruments of Phaistos do no take the colour palette of the
     Blush/Dark red colour theme ..."; "The water inside of the water clock ... look really fake". */
  function palNow() { return D.documentElement.getAttribute("data-phx-pal") || "sky"; }
  var M410 = { lapis: M.lapis, navy: M.navy };
  /* (her words, the same day, of a rose version by Day: "If there is no light blue variation then there should not be any blush version as
     well. It looks cheap and weird in blush, please only keep the midnight blue and dark red colours for both Day and Night mode": as
     Sky keeps its midnight blue lapis by Day and by Night, Blush keeps its dark red by Day and by Night, never a pink) */
  M.lapis = function () { if (palNow() !== "blush") return M410.lapis();
    return new THREE.MeshPhysicalMaterial({ map: canvasTex("garnet410", 512, 256, function (g, w, h) {
        noiseFill(g, w, h, "#4b0f20", "#7c2a40", 900, 7, 22); var r = rnd(9), i, j, x, y;
        g.globalAlpha = 0.24; g.strokeStyle = "#c06a82";
        for (i = 0; i < 14; i++) { g.lineWidth = 2 + r() * 5; g.beginPath(); y = r() * h; g.moveTo(0, y); for (x = 0; x <= w; x += 32) g.lineTo(x, y + Math.sin(x / 40 + i) * 8 + (r() - 0.5) * 6); g.stroke(); }
        g.globalAlpha = 1;
        for (i = 0; i < 260; i++) { g.fillStyle = "rgba(255,206,110," + (0.5 + r() * 0.5) + ")"; g.fillRect(r() * w, r() * h, 1 + r() * 2, 1 + r() * 2); }
        g.strokeStyle = "rgba(240,206,214,.2)"; g.lineWidth = 1.2;
        for (i = 0; i < 6; i++) { g.beginPath(); x = r() * w; y = r() * h; g.moveTo(x, y); for (j = 0; j < 8; j++) { x += (r() - 0.5) * 40; y += (r() - 0.3) * 18; g.lineTo(x, y); } g.stroke(); } }, true),
      metalness: 0.05, roughness: 0.32, clearcoat: 0.35, clearcoatRoughness: 0.25 }); };
  M.navy = function () { if (palNow() !== "blush") return M410.navy();
    return new THREE.MeshPhysicalMaterial({ color: 0x4a0d1e, metalness: 0.1, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.08 }); };
  M.water = function () { var nt = night();
    return new THREE.MeshPhysicalMaterial({ map: canvasTex("water410-" + (nt ? "n" : "d"), 16, 256, function (g, w, h) { var gr = g.createLinearGradient(0, 0, 0, h);
        gr.addColorStop(0, nt ? "#a4cbd6" : "#eaf7fa"); gr.addColorStop(0.45, nt ? "#5a97ab" : "#b4e0ea"); gr.addColorStop(1, nt ? "#1f4f63" : "#62acc0"); g.fillStyle = gr; g.fillRect(0, 0, w, h); }, true),
      metalness: 0, roughness: 0.04, transparent: true, opacity: nt ? 0.42 : 0.36, envMapIntensity: 1.3, depthWrite: false, clearcoat: 1, clearcoatRoughness: 0.03, side: THREE.DoubleSide }); };
  function ripples410() { return canvasTex("ripple410", 256, 256, function (g, w, h) {
      var im = g.createImageData(w, h), d = im.data, hgt = new Float32Array(w * h), x, y, k;
      for (y = 0; y < h; y++) for (x = 0; x < w; x++) { var u = x / w * 6.283, v = y / h * 6.283;
        hgt[y * w + x] = Math.sin(u * 3 + Math.sin(v * 2) * 1.3) * 0.5 + Math.sin(v * 5 + u * 2 + 1.7) * 0.3 + Math.sin((u - v) * 7 + 0.4) * 0.15 + Math.sin((u + v) * 11) * 0.06; }
      for (y = 0; y < h; y++) for (x = 0; x < w; x++) { var dx = hgt[y * w + (x + 1) % w] - hgt[y * w + (x + w - 1) % w], dy = hgt[((y + 1) % h) * w + x] - hgt[((y + h - 1) % h) * w + x];
        var nx = -dx * 2.2, ny = -dy * 2.2, nz = 1, L = Math.sqrt(nx * nx + ny * ny + nz * nz); k = 4 * (y * w + x);
        d[k] = (nx / L * 0.5 + 0.5) * 255; d[k + 1] = (ny / L * 0.5 + 0.5) * 255; d[k + 2] = (nz / L * 0.5 + 0.5) * 255; d[k + 3] = 255; }
      g.putImageData(im, 0, 0); }, false); }
  function waterTop410() { var nt = night(), nm = ripples410();
    return new THREE.MeshPhysicalMaterial({ color: nt ? 0x8dbccc : 0xf2fbfd, metalness: 0, roughness: 0.02, transparent: true, opacity: nt ? 0.62 : 0.5, envMapIntensity: 1.7,
      depthWrite: false, clearcoat: 1, clearcoatRoughness: 0.01, normalMap: nm, normalScale: new THREE.Vector2(0.32, 0.32) }); }

'''
EDITS = [
    # the palette's materials, made before the instruments that use them
    ("  /* ================= the instruments ================= */", ADD + "  /* ================= the instruments ================= */"),
    # the water clock: its water cut at its level by a plane (clear of the glass's shape), its surface and meniscus; the stream its own
    ("    var wm = lathe([[0, 0.024], [0.276, 0.024], [0.316, 0.25], [0.396, 0.70], [0.474, 1.15], [0.52, 1.40], [0, 1.40]], 72, wa, water);",
     "    var wm = lathe([[0, 0.024], [0.276, 0.024], [0.316, 0.25], [0.396, 0.70], [0.474, 1.15], [0.52, 1.40], [0, 1.40]], 72, wa, water);\n"
     "    var clip410 = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0.6), lp410 = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0.6); wa.clippingPlanes = [clip410]; wa.clipShadows = true;\n"
     "    try { renderer().localClippingEnabled = true; } catch (e) {}\n"
     "    var WR410 = [[0.024, 0.276], [0.25, 0.316], [0.70, 0.396], [1.15, 0.474], [1.40, 0.52]];\n"
     "    function wr410(y) { for (var i = 1; i < WR410.length; i++) if (y <= WR410[i][0]) { var a = WR410[i - 1], b = WR410[i], t = (y - a[0]) / (b[0] - a[0]); return a[1] + (b[1] - a[1]) * t; } return WR410[WR410.length - 1][1]; }\n"
     "    var top410 = waterTop410(), surf410 = mesh(new THREE.CircleGeometry(1, 72), top410, root); surf410.castShadow = false;\n"
     "    var men410 = mesh(new THREE.TorusGeometry(1, 0.011, 8, 96), new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.5, roughness: 0.04, metalness: 0, envMapIntensity: 2.2, depthWrite: false }), root); men410.castShadow = false;"),
    ("    var stream = cyl(0.008, 1, wa, root, 8);", "    var stream = cyl(0.008, 1, M.water(), root, 8);"),
    ("var y = 0.024 + lvl.x * 1.36; water.scale.y = Math.max(0.02, (y - 0.024) / 1.376); water.rotation.z = slosh.x * 0.05; water.rotation.x = slosh.x * 0.03;",
     "var y = 0.024 + lvl.x * 1.36; water.scale.y = 1; water.rotation.set(0, 0, 0);\n"
     "        root.updateMatrixWorld(true); lp410.constant = y; var cps = (wm.material && wm.material.clippingPlanes) || [clip410]; cps[0].copy(lp410).applyMatrix4(root.matrixWorld);\n"
     "        var rr410 = wr410(y) - 0.003, tx = slosh.x * 0.035, tz = slosh.x * 0.05;\n"
     "        surf410.position.y = y; surf410.scale.set(rr410, rr410, 1); surf410.rotation.set(-Math.PI / 2 + tx, 0, tz);\n"
     "        men410.position.y = y; men410.scale.set(rr410, rr410, 1); men410.rotation.set(Math.PI / 2 + tx, 0, tz);\n"
     "        if (top410.normalMap) { top410.normalMap.offset.set((tt * 0.018) % 1, (tt * 0.011 + slosh.x * 0.06) % 1); }"),
    # the instruments are made again when the palette changes, as they are when Day turns to Night
    ("var id = chosen(H.pg); if (H.inst && H.id === id && H.nt === night()) return;", "var id = chosen(H.pg); if (H.inst && H.id === id && H.nt === night() && H.pal === palNow()) return;"),
    ("H.id = id; H.nt = night();", "H.id = id; H.nt = night(); H.pal = palNow();"),
    ('var mo = new MutationObserver(function () { if (H.nt !== night()) { build(H); } paintPicker(H); wake(H); });',
     'var mo = new MutationObserver(function () { if (H.nt !== night() || H.pal !== palNow()) { build(H); } paintPicker(H); wake(H); });'),
    ('mo.observe(D.body, { attributes: true, attributeFilter: ["data-theme", "data-motion"] });',
     'mo.observe(D.body, { attributes: true, attributeFilter: ["data-theme", "data-motion"] }); mo.observe(D.documentElement, { attributes: true, attributeFilter: ["data-phx-pal"] });'),
]


def waterclock(s):
    """the water clock framed a little further back (its glass stood against the card's top edge)"""
    a = s.index("MAKE.waterclock = function"); b = s.index("MAKE.", a + 30); f = s[a:b]
    old, new = "return { root: root, size: 3.0,", "return { root: root, size: 3.6,"
    if f.count(old) != 1:
        raise SystemExit("the water clock: expected once, found %d" % f.count(old))
    return s[:a] + f.replace(old, new) + s[b:]


def armillary(s):
    """the armillary sphere: framed further back, and its rings and the whole sphere drifting gently, so it lives and is never rigid"""
    a = s.index("MAKE.armillary = function"); b = s.index("MAKE.", a + 30); f = s[a:b]
    for old, new in (("return { root: root, size: 3.0,", "return { root: root, size: 4.1,"),
                     ("else spring(s, Math.round(s.x / Math.PI) * Math.PI, dt, 10, 2.2);",
                      "else spring(s, Math.round(s.x / Math.PI) * Math.PI + (calm ? 0 : 0.17 * Math.sin(tt * (0.19 + 0.045 * i) + i * 1.7)), dt, 5, 2.4);"),
                     ("spring(wob, 0, dt, 30, 3); root.position.y = wob.x * 0.04;",
                      "spring(wob, 0, dt, 30, 3); root.position.y = wob.x * 0.04; root.userData.rz = calm ? 0 : 0.035 * Math.sin(tt * 0.23);")):
        if f.count(old) != 1:
            raise SystemExit("the armillary: expected once, found %d: %r" % (f.count(old), old[:70]))
        f = f.replace(old, new)
    return s[:a] + f + s[b:]


MOD = "<script>/* PHAISTOS · THE HEADS' INSTRUMENTS, LIVE (3.87"


def main(p):
    page = open(p, encoding="utf-8").read()
    if "function palNow()" in page:
        raise SystemExit("the page already holds the 4.10 instruments")
    if page.count(MOD) != 1:
        raise SystemExit("the instruments' module stands %d times, not once" % page.count(MOD))
    i = page.index(MOD); j = page.index("</script>", i)
    s = page[i:j]      # every change is made inside the instruments' own module, and nowhere else
    for old, new in EDITS:
        if s.count(old) != 1:
            raise SystemExit("expected once in the module, found %d: %r" % (s.count(old), old[:80]))
        s = s.replace(old, new)
    s = armillary(s)
    s = waterclock(s)
    open(p, "w", encoding="utf-8").write(page[:i] + s + page[j:])
    print("4.10 instruments: the palette's materials, the water clock's water, the armillary sphere")


if __name__ == "__main__":
    main(sys.argv[1])

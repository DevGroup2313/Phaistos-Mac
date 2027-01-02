"""inst415.py : the heads' instruments (Phaistos 4.15, 2 January 2027): each stands on a real stone stand of its city, in a warmer gold, lit from
the side its city's picture is lit from; Mentes's cylinder seal is made anew (a lapis roller, garnet in the dark red palette, on gold rails
before a tablet that keeps its relief). Babylon: pale limestone, daisies and the gate's glazed brick; Rome: blue grey marble, porphyry in the
dark red palette; Alexandria: grey granite, or red; Athens: steps of pale marble. Every change is found once, or the pass stops."""

STAND = r"""
  /* ---------- 4.15 (2 January 2027): the stands. Each instrument had floated before its city ("the instrument is the weak point: it floats");
     it stands now on stone, in the owner's approved stones (W.PHX_ST415), the head's foot cutting the stand as a sill would ---------- */
  var IMG415 = {};
  function img415(k, mirror) { var key = k + (mirror ? "m" : ""); if (IMG415[key]) return IMG415[key]; var tx = new THREE.Texture(), im = new Image(); tx.encoding = THREE.sRGBEncoding; tx.anisotropy = 4; tx.wrapS = tx.wrapT = mirror ? THREE.MirroredRepeatWrapping : THREE.RepeatWrapping;
    tx.image = im; im.onload = function () { tx.needsUpdate = true; Object.keys(HEADS).forEach(function (p) { HEADS[p].dirty = 2; }); try { if (ACTIVE) wake(ACTIVE); } catch (e) {} }; im.src = (W.PHX_ST415 || {})[k] || ""; return (IMG415[key] = tx); }
  function dusk415(t0) { t0 = t0 || [1, 1, 1]; var re = palNow() === "blush"; if (!night()) return re ? [t0[0] * 0.98, t0[1] * 0.85, t0[2] * 0.70] : t0; var q = re ? [0.52, 0.44, 0.38] : [0.33, 0.43, 0.49]; return [t0[0] * q[0], t0[1] * q[1], t0[2] * q[2]]; }
  function stone415(k, rough, coat, tint) { tint = dusk415(tint); return new THREE.MeshPhysicalMaterial({ map: img415(k, true), color: new THREE.Color(tint[0], tint[1], tint[2]), metalness: 0, roughness: rough, clearcoat: coat || 0, clearcoatRoughness: 0.25, envMapIntensity: 0.75 }); }
  /* a block whose faces carry their stone at one size, u units of the scene to a tile */
  function block415(w, h, d, u, mat, parent, v) { var g = new THREE.BoxGeometry(w, h, d), a = g.attributes.uv, S = [[d, h], [d, h], [w, d], [w, d], [w, h], [w, h]];
    for (var f = 0; f < 6; f++) for (var i = 0; i < 4; i++) { var n = f * 4 + i; a.setXY(n, a.getX(n) * S[f][0] / u, a.getY(n) * (v ? 1 : S[f][1] / u)); } return mesh(g, mat, parent); }
  function drum415(prof, u, mat, parent) { var R0 = prof[1][0], m = lathe(prof.slice().reverse(), 72, mat, parent), a = m.geometry.attributes.uv, p = m.geometry.attributes.position; for (var i = 0; i < a.count; i++) { var r = Math.sqrt(p.getX(i) * p.getX(i) + p.getZ(i) * p.getZ(i)); a.setXY(i, a.getX(i) * 6.2832 * R0 / u, (p.getY(i) + r) / u); } return m; }
  /* the soft dark where the instrument meets its stone */
  function touch415(w, d, parent) { var t0 = canvasTex("touch415", 128, 128, function (g) { var q = g.createRadialGradient(64, 64, 8, 64, 64, 62); q.addColorStop(0, "rgba(6,8,14,.62)"); q.addColorStop(0.55, "rgba(6,8,14,.30)"); q.addColorStop(1, "rgba(6,8,14,0)"); g.fillStyle = q; g.fillRect(0, 0, 128, 128); });
    var m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ map: t0, transparent: true, depthWrite: false })); m.rotation.x = -Math.PI / 2; m.position.y = 0.004; m.renderOrder = 1; parent.add(m); }
  var FOOT415 = { seal: [3.05, 1.35], waterclock: [1.56, 1.56], armillary: [1.62, 1.62], libra: [0.86], lyre: [0.80], bells: [3.30, 1.10], pharos: [2.12, 2.12], scroll: [3.30, 1.00], disc: [1.66, 1.20], winds: [2.0, 2.0], sundial: [1.9, 1.5], balance: [2.9, 1.5] };
  function stand415(H) {
    var F = FOOT415[H.id] || [1.6, 1.6], w = F[0], d = F[1], red = palNow() === "blush", G = new THREE.Group(), g = M.gold(0.24), y = 0;
    if (H.pg === "models") {
      block415(w, 0.15, d, 1.3, stone415("t_lime", 0.72, 0, [1.06, 1.03, 0.98]), G).position.y = -0.075;
      block415(w - 0.10, 0.028, d - 0.10, 1, g, G).position.y = -0.164;
      var fc = dusk415(), fr = new THREE.MeshPhysicalMaterial({ map: img415(red ? "t_daisy_r" : "t_daisy"), color: new THREE.Color(fc[0], fc[1], fc[2]), metalness: 0, roughness: 0.26, clearcoat: 0.5, clearcoatRoughness: 0.2, envMapIntensity: 0.8 });
      block415(w - 0.12, 0.30, d - 0.12, 0.62, fr, G, true).position.y = -0.328;
      block415(w - 0.10, 0.028, d - 0.10, 1, g, G).position.y = -0.492;
      block415(w - 0.13, 2.6, d - 0.13, 1.5, stone415(red ? "t_brick_r" : "t_brick", 0.3, 0.5, red ? [0.95, 0.90, 0.95] : [1.15, 1.32, 1.62]), G).position.y = -1.806;
    } else if (H.pg === "blend") {
      var mb = stone415(red ? "t_porphyry" : "t_marble", 0.46, 0.18, red ? [0.90, 0.60, 0.50] : [0.78, 0.85, 0.90]);
      if (d == null) { drum415([[0, 0], [w, 0], [w + 0.015, -0.03], [w, -0.10], [w - 0.05, -0.14], [w - 0.09, -0.20], [w - 0.09, -2.9], [0, -2.9]], 1.25, mb, G); var rg = torus(w - 0.085, 0.014, g, G, 96); rg.rotation.x = Math.PI / 2; rg.position.y = -0.30; }
      else { block415(w, 0.13, d, 1.25, mb, G).position.y = -0.065; block415(w - 0.10, 2.8, d - 0.10, 1.25, mb, G).position.y = -1.53; block415(w - 0.08, 0.024, d - 0.08, 1, g, G).position.y = -0.27; }
    } else if (H.pg === "guide") {
      var gr = stone415(red ? "t_granite2" : "t_granite", 0.30, 0.4, red ? [0.84, 0.70, 0.58] : [1.10, 1.15, 1.17]);
      block415(w, 0.14, d, 0.92, gr, G).position.y = -0.07; block415(w - 0.13, 2.8, d - 0.13, 0.92, gr, G).position.y = -1.54; block415(w - 0.11, 0.026, d - 0.11, 1, g, G).position.y = -0.30;
    } else {
      var wm = stone415("t_marble", 0.5, 0.12, red ? [1.26, 1.14, 1.0] : [1.14, 1.15, 1.18]);
      [0, 1, 2, 3].forEach(function (k) { var b = block415(w + k * 0.34, k === 3 ? 2.4 : 0.17, d + k * 0.34, 1.4, wm, G); b.position.y = -0.085 - k * 0.17 - (k === 3 ? 1.115 : 0); });
      block415(w - 0.06, 0.018, d + 0.006, 1, g, G).position.y = -0.045;
    }
    touch415(d == null ? w * 1.7 : w * 0.96, d == null ? w * 1.7 : d * 0.98, G); return G;
  }
"""

SEAL = r"""  MAKE.seal = function (ctx) {
    /* 4.15: made anew: the roller stands on its gold rails before a tablet leaned back on the stand, and rolls along it; the figures it
       carries stand out of the tablet's stone as they would once rolled */
    var root = new THREE.Group(), g = M.gold(0.18), red = palNow() === "blush", TW = 2.50, TH = 1.16, RR = 0.345, RH = 1.20;
    var lean = new THREE.Group(); lean.rotation.x = -0.30; lean.position.y = 0.02; root.add(lean);
    var hm = img415("s_height").clone(); hm.encoding = THREE.LinearEncoding; hm.wrapS = THREE.RepeatWrapping; hm.__k = 1; function ready() { var i = img415("s_height").image; if (i && i.complete && i.naturalWidth && hm.__k) { hm.__k = 0; hm.image = i; hm.needsUpdate = true; } }
    var tm = new THREE.MeshPhysicalMaterial({ map: img415("s_tablet"), color: (function (c) { return new THREE.Color(c[0], c[1], c[2]); })(dusk415([0.84, 0.73, 0.58])), bumpMap: hm, bumpScale: 0.035, metalness: 0, roughness: 0.78, envMapIntensity: 0.7 }), sd = stone415("t_lime", 0.8, 0);
    var tablet = mesh(new THREE.BoxGeometry(TW, TH, 0.12), [sd, sd, sd, sd, tm, sd], lean);
    var ledge = box(TW + 0.14, 0.07, 0.40, g, lean); ledge.position.set(0, -TH / 2 - 0.045, 0.14);
    [1, -1].forEach(function (s) { var y = s > 0 ? TH / 2 + 0.07 : -TH / 2 + 0.02, z = s > 0 ? 0.16 : 0.44, rail = cyl(0.03, TW + 0.34, g, lean, 20); rail.rotation.z = Math.PI / 2; rail.position.set(0, y, z);
      [1, -1].forEach(function (e) { at(ball(0.058, g, lean), e * (TW / 2 + 0.19), y, z); tube([[e * (TW / 2 + 0.11), y, z], [e * (TW / 2 + 0.11), y - 0.02, z * 0.5], [e * (TW / 2 + 0.05), y - (s > 0 ? 0.05 : 0.03), 0]], 0.021, g, lean, 14); }); });
    [1, -1].forEach(function (e) { tube([[e * 0.98, -0.60, 0.16], [e * 1.0, -0.74, 0.22], [e * 1.0, -0.86, 0.22]], 0.05, g, root, 14); at(lathe([[0, 0], [0.15, 0], [0.145, 0.03], [0.09, 0.055], [0.05, 0.08], [0, 0.085]], 32, g, root), e * 1.0, -0.90, 0.22);
      tube([[e * 0.86, 0.30, -0.20], [e * 0.90, -0.36, -0.40], [e * 0.92, -0.88, -0.48]], 0.032, g, root, 14); });
    var rollG = new THREE.Group(); rollG.position.z = 0.06 + RR + 0.012; lean.add(rollG); var spin = new THREE.Group(); rollG.add(spin);
    var lap = new THREE.MeshPhysicalMaterial({ map: img415(red ? "s_garnet" : "s_lapis"), color: (function (c) { return new THREE.Color(c[0], c[1], c[2]); })(red ? [0.70, 0.46, 0.42] : ctx.night ? [0.62, 0.84, 0.90] : [0.60, 0.83, 0.93]), bumpMap: hm, bumpScale: 0.03, metalness: 0.02, roughness: 0.26, clearcoat: red ? 0.45 : 0.7, clearcoatRoughness: 0.14, envMapIntensity: 0.85 });
    var sealM = mesh(new THREE.CylinderGeometry(RR, RR, RH - 0.06, 128, 1, true), lap, spin), caps = [];
    [1, -1].forEach(function (s) { var cap = lathe([[0, 0], [RR + 0.012, 0], [RR + 0.026, 0.016], [RR + 0.018, 0.045], [RR - 0.06, 0.062], [0.10, 0.076], [0, 0.078]], 64, g, spin); if (s < 0) cap.rotation.x = Math.PI; cap.position.y = s * (RH / 2 - 0.035); caps.push(cap);
      var bi = new THREE.InstancedMesh(new THREE.SphereGeometry(0.0125, 8, 6), g, 46), m4 = new THREE.Matrix4(); for (var k = 0; k < 46; k++) { var a = 2 * Math.PI * k / 46; m4.makeTranslation((RR + 0.02) * Math.cos(a), s * (RH / 2 - 0.02), (RR + 0.02) * Math.sin(a)); bi.setMatrixAt(k, m4); } spin.add(bi); });
    var pin = cyl(0.05, 0.20, g, rollG, 20); pin.position.y = -RH / 2 - 0.10; at(ball(0.06, g, rollG), 0, -RH / 2 - 0.19, 0); at(ball(0.05, g, rollG), 0, RH / 2 + 0.07, 0);
    var x = { x: 0.56, v: 0 }, hop = { x: 0, v: 0 }, dir = -1, figures = 4, held = 0;
    return { root: root, size: 3.0, look: [0.17, -0.20], shadows: true,
      tick: function (tt, dt, calm) { ready(); if (calm) x.v *= Math.max(0, 1 - dt * 3); else if (Date.now() > held) x.v += (dir * 0.075 - x.v) * Math.min(1, dt * 0.9); else x.v *= Math.max(0, 1 - dt * 1.4);
        x.x += x.v * dt; if (x.x > 0.86) { x.x = 0.86; x.v = -Math.abs(x.v) * 0.3; dir = -1; } if (x.x < -0.86) { x.x = -0.86; x.v = Math.abs(x.v) * 0.3; dir = 1; }
        rollG.position.x = x.x; spin.rotation.y = x.x / RR; spring(hop, 0, dt, 60, 7); rollG.position.y = Math.max(0, hop.x) * 0.05; return Math.abs(x.v) > 0.004 || Math.abs(hop.v) > 0.01 || !calm; },
      parts: function () { return [sealM, tablet].concat(caps); },
      drag: function (dx) { held = Date.now() + 2600; x.v = Math.max(-3.2, Math.min(3.2, dx * 46)); if (x.v) dir = x.v > 0 ? 1 : -1; },
      hover: function (o) { if (o === sealM && Date.now() > held) x.v += dir * 0.16; },
      press: function (o, hit) { snd(); held = Date.now() + 1800; if (o === tablet) { hop.v += 3; return; } if (caps.indexOf(o) >= 0) { x.v += dir * 1.5; return; }
        x.v += dir * 1.1; hop.v += 1.2; var u = hit && hit.uv ? ((hit.uv.x % 1) + 1) % 1 : 0, i = Math.min(figures - 1, Math.floor(u * figures)), ms = models(); ctx.say(ms.length ? t("model") + ": " + ms[i % ms.length] : t("none")); } };
  };
"""


def once(s, a, b, what):
    n = s.count(a)
    if n != 1:
        raise SystemExit("inst415: %s found %d times, not once" % (what, n))
    return s.replace(a, b)


def patch(s):
    # the gold: warmer and truer, its streaks those of brushed metal rather than of dark wood
    s = once(s, 'var FB = { a: "#5e4116", b: "#a77b30", veins: "rgba(255,214,140,.16)", metal: 1, rough: 0.44, coat: 0.12, face: "#7d5a24" };',
             'var FB = { a: "#a87a2b", b: "#d3a044", veins: "rgba(255,226,160,.12)", metal: 1, rough: 0.40, coat: 0.06, face: "#a97c33" };   /* 4.15: warmer and lighter */', "the antique gold")
    s = once(s, "color: new THREE.Color(0xd9a441).convertSRGBToLinear(), metalness: 1, roughness: r == null ? 0.26 : Math.max(0.16, r), envMapIntensity: 1.0 }", "color: new THREE.Color(0xdfa640).convertSRGBToLinear(), metalness: 1, roughness: r == null ? 0.25 : Math.max(0.17, r), envMapIntensity: 1.12 }", "the gold")
    # the sky the metal mirrors: with the warm stone of the cities low in it, by Day
    s = once(s, 'gr.addColorStop(0.5, "#eef3f6"); gr.addColorStop(0.56, "#b9ab90"); gr.addColorStop(1, "#6d6250"); }', 'gr.addColorStop(0.5, "#f6f1e4"); gr.addColorStop(0.56, "#cdb486"); gr.addColorStop(1, "#7d6640"); }', "the sky the gold mirrors")
    s = once(s, "sun.position.set(-2.6, 4.0, 3.2); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.radius = 3;",
             "sun.position.set(-2.9, 4.0, 3.4); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); sun.shadow.radius = 4; sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.02;   /* 4.15: from the left, as each city's sun */", "the sun")
    s = once(s, 'sun = new THREE.DirectionalLight(0xfff4e2, 2.1);', 'sun = new THREE.DirectionalLight(palNow() === "blush" ? 0xffd9a8 : 0xfff2dc, palNow() === "blush" ? 2.0 : 2.25);   /* the evening\'s sun in the dark red palette */', "the sun's colour")
    s = once(s, "var moon = new THREE.DirectionalLight(0xb8cbff, 0.9);", "var moon = new THREE.DirectionalLight(0xa9cdf0, 0.9);", "the moon's light")
    s = once(s, "L.add(new THREE.HemisphereLight(0x22355c, 0x0a0f1a, 0.35));", "L.add(new THREE.HemisphereLight(palNow() === \"blush\" ? 0x3a2c22 : 0x1c3a56, 0x0a0f14, 0.35));", "the night's sky light")
    s = once(s, 'noiseFill(g, w, h, "#0a1f63", "#2a4fa8", 900, 7, 22);', 'noiseFill(g, w, h, "#06255a", "#17509f", 900, 7, 22);', "the lapis")
    # the lighthouse's beam fades as light does, where it had ended in a hard grey edge
    s = once(s, "var beamM = new THREE.MeshBasicMaterial({ color: 0xffd9a0, transparent: true, opacity: 0.0,", "var beamM = new THREE.MeshBasicMaterial({ color: 0xffd9a0, transparent: true, opacity: 0.0, alphaMap: canvasTex(\"beam415\", 4, 128, function (c, w, h) { var q = c.createLinearGradient(0, 0, 0, h); q.addColorStop(0, \"#ffffff\"); q.addColorStop(0.35, \"#6a6a6a\"); q.addColorStop(0.8, \"#101010\"); q.addColorStop(1, \"#000000\"); c.fillStyle = q; c.fillRect(0, 0, w, h); }),", "the lighthouse's beam")
    s = once(s, "navy: function () { return new THREE.MeshPhysicalMaterial({ color: 0x07163f,", "navy: function () { return new THREE.MeshPhysicalMaterial({ color: 0x051c3e,", "the navy")
    s = once(s, "L.add(new THREE.HemisphereLight(0xdfeaf7, 0x9c8d70, 0.75));", "L.add(palNow() === \"blush\" ? new THREE.HemisphereLight(0xeacfae, 0x6b5138, 0.60) : new THREE.HemisphereLight(0xdfeaf7, 0x9c8d70, 0.75));", "the sky's light")
    s = once(s, "sc.left = sc.bottom = -2.2; sc.right = sc.top = 2.2; sc.near = 0.5; sc.far = 12;", "sc.left = sc.bottom = -2.6; sc.right = sc.top = 2.6; sc.near = 0.5; sc.far = 13;", "the sun's shadow")
    a = "  var MAKE = {};\n"
    s = once(s, a, STAND + a, "the makers")
    i = s.index("  MAKE.seal = function (ctx) {\n"); j = s.index("  /* Mentes, 2: the water clock */", i)
    s = s[:i] + SEAL + "\n" + s[j:]
    # the water clock's own pictures: as high as the instruments stand, its foot on the stand
    s = once(s, "b = ctx.box && ctx.box.style; if (!u || !b || shown === kk) return; shown = kk;", "b = face415(); if (!u || !b || shown === kk) return; shown = kk;", "the water clock's own place")
    s = once(s, 'b.setProperty("background-size", "contain", "important"); b.setProperty("background-repeat", "no-repeat", "important");\n        b.setProperty("background-position", "center", "important"); } catch (e) {} }\n    show(level());',
             'b.setProperty("background-size", "100% 100%", "important"); b.setProperty("background-repeat", "no-repeat", "important"); } catch (e) {} }\n'
             '    /* 4.15: its picture stands on its stone, so it lies before the drawing of the stone; its foot at the middle of the stone */\n'
             '    function face415() { var o = ctx.box && ctx.box.querySelector(".phx-wc415"); if (ctx.box && !o) { o = D.createElement("div"); o.className = "phx-wc415"; o.style.cssText = "position:absolute;left:.2%;top:-6.4%;width:99.6%;height:99.6%;pointer-events:none;z-index:1"; ctx.box.appendChild(o); } return o && o.style; }\n    show(level());', "the water clock's picture")
    s = once(s, "return { root: root, size: 3.6, picture: true,", "return { root: root, size: 3.6, look: [0.16, 0.16], base: -1.2, top: 1.25,", "the water clock's measure")
    s = once(s, "    if (H.scene) { H.scene.traverse(function (o) { if (o.geometry) o.geometry.dispose(); }); }\n", "    if (H.scene) { H.scene.traverse(function (o) { if (o.geometry) o.geometry.dispose(); }); }\n    var wc415 = H.box.querySelector(\".phx-wc415\"); if (wc415 && id !== \"waterclock\") wc415.remove();\n", "leaving the water clock")
    # the scales' column in the same gold as the rest, its grooves darker; the disc in the sand of Crete
    s = once(s, "var groove = new THREE.MeshStandardMaterial({ color: 0x8c8679, roughness: 0.6 })", "var groove = new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0x6e4713).convertSRGBToLinear(), metalness: 1, roughness: 0.46 })", "the scales' grooves")
    s = once(s, 'noiseFill(c, w, h, "#7b4424", "#9b6038", 1600, 21, 16);', 'noiseFill(c, w, h, "#c89c64", "#e2bf8a", 1600, 21, 16);', "the disc's clay")
    s = once(s, "[new THREE.MeshPhysicalMaterial({ color: 0x8a4c2a, roughness: 0.9 }), cl, cl]", "[new THREE.MeshPhysicalMaterial({ color: new THREE.Color(0xc39a64).convertSRGBToLinear(), roughness: 0.9 }), cl, cl]", "the disc's edge")
    # the camera: the instrument in the upper part of the view, its stand filling the rest down to the head's foot
    i = s.index("  function frame(box, inst) {"); j = s.index("  /* 3.92: until an instrument is first drawn", i)
    s = s[:i] + r"""  /* 4.15: the instrument takes the upper three quarters of the view and its stand the rest, down to the head's own foot */
  var SHARE415 = 0.775;
  function frame(box, inst, asp) { var lk = inst.look || [0.18, 0.35], m = inst.m415, tall = m.top - m.base, S = Math.max(tall / SHARE415, m.wide / (0.95 * (asp || 1))), up = 0.055 + 0.40 * (SHARE415 - tall / S);
    var cam = new THREE.PerspectiveCamera(22, asp || 1, 0.1, 60), y = m.top + up * S - S / 2, d = S / (2 * Math.tan(11 * Math.PI / 180)) + m.deep * 0.35; cam.position.set(Math.sin(lk[1]) * d, y + Math.sin(lk[0]) * d, Math.cos(lk[1]) * Math.cos(lk[0]) * d); cam.lookAt(0, y, 0); return cam; }
  function measure415(inst) { if (inst.m415) return inst.m415; var b = new THREE.Box3(), v = new THREE.Box3(); inst.root.updateMatrixWorld(true);
    inst.root.traverse(function (o) { if (!o.isMesh || o.isInstancedMesh || !o.geometry) return; if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); v.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld); b.union(v); });
    return (inst.m415 = { base: inst.base == null ? b.min.y : inst.base, top: inst.top == null ? b.max.y : inst.top, wide: Math.max(Math.abs(b.min.x), Math.abs(b.max.x)) * 2, deep: b.max.z - b.min.z }); }
""" + s[j:]
    a = "    H.inst = MAKE[id](ctx); H.ctx = ctx; H.scene.add(H.inst.root);\n"
    s = once(s, a, a + "    try { var m415 = measure415(H.inst), st415 = stand415(H); H.asp = m415.wide / (m415.top - m415.base) > 1.05 ? 1.2 : 1; st415.position.y = m415.base; H.inst.root.add(st415); H.stand = st415; } catch (e) { try { console.warn(\"Phaistos: a stand\", e && e.message || e); } catch (x) {} }\n", "the making of an instrument")
    s = once(s, "    H.cam = frame(H.box, H.inst); H.box.setAttribute", "    H.cam = frame(H.box, H.inst, H.asp); if (H.seated) seat(H); H.box.setAttribute", "the camera's making")
    s = once(s, "    if (!H.nt && H.inst.shadows === undefined) { H.lights.userData.sun && (H.lights.userData.sun.castShadow = false); }\n", "", "the shadows by Day")
    # the seat: as tall as the head and down to its foot, so the stand is cut by the head's edge alone
    s = once(s, "    side = Math.min(side, P.height * 0.97); if (P.width > 700) cx = Math.min(cx, P.width - side / 2 - 16); cy = Math.min(Math.max(cy, side / 2 + 2), P.height - side / 2 - 2);",
             "    side = Math.min(side, P.height * 0.97); if (P.width > 700) cx = Math.min(cx, P.width - side / 2 - 16); cy = Math.min(Math.max(cy, side / 2 + 2), P.height - side / 2 - 2);\n"
             "    var wide = side; if (Sr && Sr.height > 60) { cy = P.height - side / 2; wide = Math.min(P.width, side * (H.asp || 1)); } else if (P.width > 700 && P.height > 300) { side = P.height; wide = side * (H.asp || 1); cy = P.height / 2; cx = Math.min(cx, P.width - wide / 2 - (H.asp > 1 ? 18 : 40)); } else cy = P.height - side / 2;   /* 4.15 */ H.seated = true;\n", "the seat")
    s = once(s, 'H.box.style.left = Math.round(cx - side / 2) + "px"; H.box.style.top = Math.round(cy - side / 2) + "px"; H.box.style.width = H.box.style.height = Math.round(side) + "px";', 'H.box.style.left = Math.round(cx - wide / 2) + "px"; H.box.style.top = Math.round(cy - side / 2) + "px"; H.box.style.width = Math.round(wide) + "px"; H.box.style.height = Math.round(side) + "px";', "the seat's size")
    # the still picture shown until an instrument is first drawn: the new ones, in each palette, standing exactly where the live one will
    s = once(s, 'var k = H.id + "_" + (H.nt ? "night" : "day"), u = W.PHX_INST_STILLS && W.PHX_INST_STILLS[k], b = H.box.style; if (H.drawn92 === k) return;',
             'var k = H.id + "_" + (H.pal === "blush" ? "blush_" : "") + (H.nt ? "night" : "day"), u = W.PHX_INST_STILLS && W.PHX_INST_STILLS[k], b = H.box.style; if (H.drawn92 === k) return;', "the still pictures")
    s = once(s, 'var dk = H.id + "_" + (H.nt ? "night" : "day"); if (H.drawn92 !== dk)', 'var dk = H.id + "_" + (H.pal === "blush" ? "blush_" : "") + (H.nt ? "night" : "day"); if (H.drawn92 !== dk)', "the still pictures' leaving")
    return s

"""heads415.py : the heads' new cities (Phaistos 4.15, 2 January 2027). Each look of a head that has a picture of its city (CT.pics, by
palette and hour: sky_day, sky_night, blush_day the evening, blush_night the dusk) shows that picture; the head draws no water then, so
it costs the device almost nothing. All a reader could do stays: a drag looks along it, the keys, a pinch or a double press come nearer,
a press on a building goes to it and says its name, and the last key opens it over the whole window. The lamps and fires of the dark
pictures flicker softly (not under Minimal or reduced motion, nor while the app rests or its window is behind). A look with no picture
yet keeps the city of 4.14. Every change is found once, or the pass stops."""

STATE = """    /* 4.15: this look's picture of the city (1127 by 470 of its own points, whatever its fineness), and where it stands on the card */
    var PN = null, PAREA = null, PIN = null, PIMG = null, PSEEN = "", PKR = 1127 / (44 * D2R);
    function picNow() { return FREE && CT.pics ? CT.pics[pal() + "_" + (night() ? "night" : "day")] || null : null; }
    function pview() {
      var w = host.clientWidth, h = host.clientHeight, top = 0, sp = !stage && host.classList.contains("phx-cv-phone") ? host.querySelector(".phx-cv-spacer.phx-cv-strip") || host.querySelector(".phx-cv-spacer") : null;
      if (sp && VW.tz > 1.02) sp = null;   /* come nearer on a phone, the picture takes the whole head */
      if (sp && sp.offsetHeight > 60) top = Math.max(0, sp.offsetTop - 54);   /* a phone: in the strip beneath the words, its sky fading up into them */
      var hh = Math.max(60, h - top), k = Math.max(w / 1127, hh / 470), vw = w / k / 2, vh = hh / k / 2, f = PN.f, tx = stage || sp ? w / 2 : clear(w, h);
      return { w: w, h: h, top: top, hh: hh, k: k, phone: !!sp, x: Math.max(vw, Math.min(1127 - vw, f[0] - (tx - w / 2) / k)), y: Math.max(vh, Math.min(470 - vh, f[1])) };
    }
    function pmid(g) { var k = g.k * VW.z, vw = g.w / k / 2, vh = g.hh / k / 2; return [Math.max(vw, Math.min(1127 - vw, g.x + VW.a * PKR)), Math.max(vh, Math.min(470 - vh, g.y - VW.e * PKR)), k]; }
    function pat(px, py) { var g = pview(), m = pmid(g); return [m[0] + (px - g.w / 2) / m[2], m[1] + (py - g.top - g.hh / 2) / m[2]]; }
    function pplaces() {
      if (PN.list) return PN.list; var all = CT.meta.places || [], o = [];
      all.forEach(function (p) { var r = PN.places[p.id]; if (!r) return; var q = {}; for (var k in p) q[k] = p[k]; q.r = r; q.az = (r[0] + r[2]) / 2; o.push(q); }); return (PN.list = o);
    }
    /* the lamps and fires of a dark picture flicker, seven times a second at most, only while the head is seen and the app is awake */
    var LT = 0;
    function lampsGo() { if (LT || !PN || !(PN.lamps || []).length) return; LT = setInterval(function () {
      if (!PN || !(PN.lamps || []).length || !host.isConnected) { clearInterval(LT); LT = 0; return; }
      if (D.hidden || !host.offsetParent || D.documentElement.classList.contains("phx-away") || D.body.classList.contains("ing-rest") || D.body.getAttribute("data-motion") === "minimal") return;
      try { if (W.matchMedia("(prefers-reduced-motion: reduce)").matches) return; } catch (e) {}
      var t = Date.now() / 1000; [].forEach.call(PIN.querySelectorAll("i"), function (e, i) { var a = i * 1.7, v = 0.28 + 0.09 * Math.sin(t * (4.1 + i % 5 * 0.7) + a) + 0.06 * Math.sin(t * (9.3 + i % 3) + a * 2); e.style.opacity = v.toFixed(3); });
    }, 150); }
    /* draws nothing but where the picture stands; true while this look has one */
    function picDraw() {
      var was = PN; PN = picNow();
      if (!PN) { if (was) { host.classList.remove("phx-pic"); if (PAREA) PAREA.style.display = "none"; slot.style.backgroundColor = ""; slot.__still = null; CITYON = false; VW.a = VW.ta = VW.e = VW.te = 0; VW.z = VW.tz = 1; look = ""; sizeKey = ""; dirty = true; place(null); if (UI && UI.relist) UI.relist(); } return false; }
      if (STAGE && !stage) return true;
      if (SH.owner === me) { SH.owner = null; try { if (SH.cv && SH.cv.parentNode === slot) slot.removeChild(SH.cv); } catch (e) {} }
      if (!PAREA) { PAREA = D.createElement("div"); PAREA.className = "phx-hp"; PIN = D.createElement("div"); PIN.className = "phx-hp-in"; PIMG = D.createElement("img"); PIMG.alt = ""; PIMG.draggable = false; PIMG.decoding = "async"; PIN.appendChild(PIMG); PAREA.appendChild(PIN); slot.appendChild(PAREA); }
      if (was !== PN) {
        PAREA.style.display = ""; slot.style.backgroundImage = PN.sky ? "linear-gradient(180deg," + PN.sky + "," + PN.top + " 62%)" : "none"; slot.style.backgroundSize = ""; slot.style.backgroundPosition = ""; slot.style.backgroundColor = PN.top; PIMG.src = PN.src; PSEEN = "";
        [].slice.call(PIN.querySelectorAll("i")).forEach(function (e) { e.remove(); });
        (PN.lamps || []).forEach(function (l, i) { var e = D.createElement("i"); e.style.cssText = "left:" + l[0] + "px;top:" + l[1] + "px;width:" + l[2] * 2 + "px;height:" + l[2] * 2 + "px;margin:" + -l[2] + "px 0 0 " + -l[2] + "px"; PIN.appendChild(e); }); lampsGo();
        VW.from = null; if (was || stage) { VW.a = VW.ta = VW.e = VW.te = 0; VW.z = VW.tz = 1; if (was) place(null); }
        CITYON = true; try { host.classList.add("phx-city", "phx-free", "phx-pic"); if (!UI) UI = W.PhxCityUI ? W.PhxCityUI(host, api, CT, !!stage) : null; else if (UI.relist) UI.relist(); } catch (e) {}
      }
      var st = false; try { st = W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) {}
      step(st); var g = pview(), m = pmid(g), sg = [g.top, g.hh, g.phone, m[0].toFixed(2), m[1].toFixed(2), m[2].toFixed(4), g.w].join("|"); dirty = false;
      if (sg !== PSEEN) { PSEEN = sg; PAREA.style.top = g.top + "px"; PAREA.style.height = g.hh + "px"; PAREA.classList.toggle("phx-hp-fade", g.phone);
        PIN.style.transform = "translate(" + (g.w / 2 - m[0] * m[2]).toFixed(2) + "px," + (g.hh / 2 - m[1] * m[2]).toFixed(2) + "px) scale(" + m[2].toFixed(5) + ")"; }
      return true;
    }
"""

CSS = """
/* 4.15 (2 January 2027): a head's city as its picture (heads415.py): the owner's approved cities, by Day and by Night in the blue palettes,
   at evening and at dusk in the dark red one; the lamps of the dark pictures flicker softly */
html body .phx-pool-slot .phx-hp{position:absolute;left:0;right:0;top:0;height:100%;overflow:hidden;pointer-events:none;background:none}
html body .phx-pool-slot .phx-hp-in{position:absolute;left:0;top:0;width:1127px;height:470px;transform-origin:0 0;background:none}
html body .phx-pool-slot .phx-hp-in img{position:absolute;left:0;top:0;width:1127px;height:470px;max-width:none;display:block;border-radius:0;-webkit-user-select:none;user-select:none}
html body .phx-pool-slot .phx-hp-fade{-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 92px);mask-image:linear-gradient(180deg,transparent 0,#000 92px)}
html body .phx-pool-slot .phx-hp-in i{position:absolute;display:block;border-radius:50%;opacity:.26;background:radial-gradient(circle,rgba(255,206,128,.9) 0,rgba(255,158,66,.42) 34%,rgba(255,132,44,0) 70%)}
/* nothing softens a picture behind the words, as the owner approved it; a city still drawn live is softened behind the words alone */
html body .phx-city.phx-pic :is(.phx-pl-words,.tr-words,.bx-words)::before{content:none}
/* the Guide's and Settings's words stand at the head's top, on the open sky, as Mentes's do: no building runs behind them */
html body .phx-city.phx-pic:not(.phx-cv-phone) .phx-pl-words:not(#phx-z){align-self:flex-start !important;margin-top:14px !important}
html body .phx-city:not(.phx-pic) :is(.phx-pl-words,.tr-words,.bx-words)::before{right:14%;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 24px,#000 64%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 24px,#000 64%,transparent 100%)}
"""


def once(s, a, b, what):
    n = s.count(a)
    if n != 1:
        raise SystemExit("heads415: %s found %d times, not once" % (what, n))
    return s.replace(a, b)


def patch(s):
    """the page's own script of the heads (pool.js and city_ui.js as 4.14 carries them), with the picture of a look"""
    a = "    function night() { return D.body.getAttribute(\"data-theme\") === \"night\"; }\n    function pal() {"
    s = once(s, a, STATE + a, "the head's look")
    a = "    function bounds(z) {\n"
    s = once(s, a, a + "      if (PN) { var g4 = pview(), vw = g4.w / g4.k / z / 2, vh = g4.hh / g4.k / z / 2; return { lo: Math.min(0, (vw - g4.x) / PKR), hi: Math.max(0, (1127 - vw - g4.x) / PKR), dn: Math.min(0, (g4.y + vh - 470) / PKR), up: Math.max(0, (g4.y - vh) / PKR) }; }\n", "the ends of the view")
    a = "    function nearer(k, px, py) {\n"
    s = once(s, a, a + "      if (PN) { var g5 = pview(), z5 = Math.max(1, Math.min(stage ? 3.4 : 3, VW.tz * k)); if (px == null) { px = g5.w / 2; py = g5.top + g5.hh * 0.45; } var q5 = pat(px, py), k5 = g5.k * z5;\n"
                          "        if (VW.place && z5 < VW.tz) place(null); aim((q5[0] - (px - g5.w / 2) / k5 - g5.x) / PKR, -(q5[1] - (py - g5.top - g5.hh / 2) / k5 - g5.y) / PKR, z5); return; }\n", "coming nearer")
    a = "    function placeAt(px, py) {\n"
    s = once(s, a, a + "      if (PN) { var q6 = pat(px, py), b6 = null, s6 = 1e9; pplaces().forEach(function (p) { var r = p.r, z = (r[2] - r[0]) * (r[3] - r[1]); if (q6[0] >= r[0] && q6[0] <= r[2] && q6[1] >= r[1] && q6[1] <= r[3] && z < s6) { s6 = z; b6 = p; } }); return b6; }\n", "the place under the pointer")
    a = "    function goTo(p) {\n"
    s = once(s, a, a + "      if (PN) { if (!p || !p.r) return; var g7 = pview(), r7 = p.r, z7 = 0.64 * Math.min(g7.w / g7.k / (r7[2] - r7[0]), g7.hh / g7.k / (r7[3] - r7[1])); place(p); aim(((r7[0] + r7[2]) / 2 - g7.x) / PKR, -((r7[1] + r7[3]) / 2 - g7.y) / PKR, Math.max(1.3, Math.min(3, z7))); return; }\n", "going to a place")
    s = once(s, "        var s = CAM ? CAM.s : 0.0012; aim(", "        if (PN && !stage && VW.tz < 1.25) { var b9 = bounds(VW.tz); if (b9.hi - b9.lo < 0.04) aim(VW.ta, VW.te, 1.25); }\n        var s = PN ? 1 / (PKR * pview().k * VW.z) : CAM ? CAM.s : 0.0012; aim(", "the drag")
    s = once(s, "        var ry = CAM && rayAt(CAM, q[0], q[1]), P = mine();", "        var ry = !PN && CAM && rayAt(CAM, q[0], q[1]), P = mine();", "a press on the water")
    a = "    function draw(t) {\n      still(); if (STAGE && !stage) return;\n"
    s = once(s, a, "    function draw(t) {\n      if (picDraw()) return;\n      still(); if (STAGE && !stage) return;\n", "the drawing")
    s = once(s, "    function needs() { return ", "    function needs() { if (PN && PN === picNow()) return dirty; return ", "what is still to draw")
    s = once(s, "places: function () { return CT ? CT.meta.places || [] : []; }", "places: function () { return PN ? pplaces() : CT ? CT.meta.places || [] : []; }", "the list of places")
    # the city's panel: its list of places made again when the picture changes (the gate's by Day, the tower's at evening)
    a = "    return ui;\n  };\n})(window);"
    s = once(s, a, "    ui.relist = function () { if (!list || !list.parentNode) return; var n = placeKeys(); list.parentNode.replaceChild(n, list); list = n; shown = null; };\n" + a, "the panel's end")
    return s

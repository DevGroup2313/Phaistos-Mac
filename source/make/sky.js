/* PHAISTOS · THE NIGHT BEHIND THE 3D DRAWINGS (3.9, 30 November 2026)
   By night, behind the Golden Tripod on Home: the real land seen from the palace of Phaistos, rendered from elevation data and lit by the
   moon (night_render.py): north over the Messara plain, lying in mist, to Mount Ida with snow on its summit. Over it, the sky lives: stars
   that twinkle, the Milky Way, a young moon above the mountain, now and then a falling star, a mist drifting slowly over the plain between
   the far land and the near, and the lamps of the villages flickering where the villages are. Behind the medallions of the Guide,
   Settings, Mentes and Concordia, the same night, each its own view from the palace: the Gulf of Messara and the sea with the moon's light
   on the water, the Asterousia mountains to the south, the stars over a low horizon, the plain running east between two ranges.
   A 2D canvas: the still layers are laid down once for each size, and each frame draws only what moves, about twelve times a second, in
   the fire's own loop, so it rests when the fire rests. Every colour is a night blue, a white or a warm gold.
   PhxSky.make(host, kind, seed) -> {el, cv, draw(t), busy()}; kind: "hearth", "sea", "ridge", "ridge2", "stars"
   The land's pictures and their measures come in window.PHX_NIGHT (make_phaistos.py). */
(function (W) {
  "use strict";
  var D = W.document;
  function rng(seed) {
    var s = (Math.imul((seed | 0) + 101, 2654435761) >>> 0) || 1;
    return function () { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
  }
  function sm(a, b, x) { var t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  function gauss(r) { return (r() + r() + r() + r() - 2) * 1.732; }
  function cnv(w, h) { var c = D.createElement("canvas"); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; }
  function rgba(h, a) { var v = parseInt(h.slice(1), 16); return "rgba(" + (v >> 16 & 255) + "," + (v >> 8 & 255) + "," + (v & 255) + "," + a + ")"; }

  /* a bright star: its soft light and its four fine rays */
  var SPR = {};
  function sprite(col) {
    if (SPR[col]) return SPR[col];
    var n = 64, h = n / 2, c = cnv(n, n), x = c.getContext("2d"), g = x.createRadialGradient(h, h, 0, h, h, h);
    g.addColorStop(0, "rgba(255,255,255,1)"); g.addColorStop(0.07, rgba(col, 1)); g.addColorStop(0.2, rgba(col, 0.22)); g.addColorStop(0.5, rgba(col, 0.05)); g.addColorStop(1, rgba(col, 0));
    x.fillStyle = g; x.fillRect(0, 0, n, n);
    x.globalCompositeOperation = "lighter";
    [[1, 0], [0, 1]].forEach(function (d) {
      var lg = x.createLinearGradient(h - h * d[0], h - h * d[1], h + h * d[0], h + h * d[1]);
      lg.addColorStop(0, rgba(col, 0)); lg.addColorStop(0.5, rgba(col, 0.6)); lg.addColorStop(1, rgba(col, 0)); x.fillStyle = lg;
      if (d[0]) x.fillRect(0, h - 0.6, n, 1.2); else x.fillRect(h - 0.6, 0, 1.2, n);
    });
    return (SPR[col] = c);
  }
  var LAMP = null;
  function lampSprite() {
    if (LAMP) return LAMP;
    var n = 24, h = n / 2, c = cnv(n, n), x = c.getContext("2d"), g = x.createRadialGradient(h, h, 0, h, h, h);
    g.addColorStop(0, "rgba(255,240,205,1)"); g.addColorStop(0.12, "rgba(255,206,130,.95)"); g.addColorStop(0.35, "rgba(255,170,80,.22)"); g.addColorStop(1, "rgba(255,160,70,0)");
    x.fillStyle = g; x.fillRect(0, 0, n, n); return (LAMP = c);
  }
  /* a glint of the moon on the water: soft at both ends */
  var GLINT = null;
  function glintSprite() {
    if (GLINT) return GLINT;
    var c = cnv(32, 8), x = c.getContext("2d"), g = x.createRadialGradient(16, 4, 0, 16, 4, 16);
    g.addColorStop(0, "rgba(236,242,255,1)"); g.addColorStop(0.45, "rgba(214,226,246,.55)"); g.addColorStop(1, "rgba(214,226,246,0)");
    x.setTransform(1, 0, 0, 0.25, 0, 3); x.fillStyle = g; x.fillRect(0, -12, 32, 32); return (GLINT = c);
  }
  var COLS = ["#ffffff", "#ffffff", "#ffffff", "#e8efff", "#e8efff", "#d6e3ff", "#d6e3ff", "#fff3da", "#ffe2b0"];

  /* the land's pictures, made once and shared by every card that shows them */
  var LAND = {}, WAITING = [];
  function land(name) {
    var N = W.PHX_NIGHT && W.PHX_NIGHT[name];
    if (!N) return null;
    if (LAND[name]) return LAND[name];
    var o = LAND[name] = { meta: N.meta, far: new Image(), near: new Image(), n: 0 };
    function done() { if (++o.n === 2) WAITING.splice(0).forEach(function (f) { try { f(); } catch (e) {} }); }
    o.far.onload = done; o.near.onload = done; o.far.src = N.far; o.near.src = N.near;
    return o;
  }
  /* where each view's land stands in its card: the degrees of land the drawing's height spans, the point of the view set beside the
     drawing (Ida's highest crest just left of the tripod; elsewhere the view's middle under the medallion), and the horizon's height */
  var PLACE = {
    hearth: { img: "hearth", deg: 20, crest: true, x: -0.02, x1: 0.2, y: 0.66 },
    /* 3.11: each header's land is a whole landscape, as Home's is (her words, 1 December 2026: "give the other 3D headers their own 3D
       landscape designs to match the Home page"): larger, its horizon a third of the way up the medallion's place, its own ground below */
    sea: { img: "sea", deg: 15, crest: false, x: 0.5, x1: 0.5, y: 0.66 },
    ridge: { img: "ridge", deg: 13, crest: false, x: 0.5, x1: 0.5, y: 0.68 },
    ridge2: { img: "ridge2", deg: 13, crest: false, x: 0.5, x1: 0.5, y: 0.68 },
    /* Mentes: from the Nida plateau, high on Ida, up to the summit; the summit just left of the medallion */
    summit: { img: "summit", deg: 30, crest: true, x: -0.08, x1: 0.22, y: 0.9 },
    stars: { img: "ridge", deg: 30, crest: false, x: 0.35, x1: 0.35, y: null }
  };

  /* 3.11: the Hearth's land is laid at the Golden Tripod's own eye: its horizon where the tripod's camera sees the horizon, a degree of land
     as large as a degree of the tripod's picture (her words, 1 December 2026: "the tripod looks fake against its real darker 3D landscape
     look"): the tripod, its sand and the land are then seen from one place, as in one photograph */
  function t3eye(host, el) {
    var t = host.querySelector(".phx-t3d"), t3 = t && t.__t3d, cv = t && t.querySelector("canvas");
    if (!t3 || !t3.horizonPx || !cv || !t.offsetParent) return null;
    var cr = cv.getBoundingClientRect(), hr = el.getBoundingClientRect(); if (cr.height < 20 || cr.width < 20) return null;
    var hz = cr.top - hr.top + t3.horizonPx(), ppd = t3.pxPerDeg(); if (!isFinite(hz) || !(ppd > 0)) return null;
    return { hz: hz, ppd: ppd };
  }
  function make(host, kind, seed) {
    var el = D.createElement("i"), cv = D.createElement("canvas");
    el.className = "phx-sky"; el.setAttribute("aria-hidden", "true"); el.setAttribute("data-sky", kind);
    el.appendChild(cv); host.insertBefore(el, host.firstChild);
    var c = cv.getContext("2d"), L = null, key = "", met = null, nextMet = 4 + (seed % 5), lastDraw = -9;
    var P = PLACE[kind] || PLACE.stars, LD = land(P.img);
    if (LD && LD.n < 2) WAITING.push(function () { key = ""; });

    function measure() {
      var hr = el.getBoundingClientRect(); if (hr.width < 24 || hr.height < 24) return null;
      var art = host.querySelector(".phx-pl-art"), ar = art && art.getBoundingClientRect();
      if (!ar || ar.width < 10) ar = { left: hr.right - hr.width * 0.4, top: hr.top + hr.height * 0.1, width: hr.width * 0.34, height: hr.height * 0.8 };
      return { w: Math.round(hr.width), h: Math.round(hr.height), ax: Math.round(ar.left - hr.left), ay: Math.round(ar.top - hr.top),
        aw: Math.round(ar.width), ah: Math.round(ar.height), dpr: Math.min(1.5, W.devicePixelRatio || 1), eye: kind === "hearth" ? t3eye(host, el) : null };
    }

    function layout(m) {
      var r = rng(seed), w = m.w, h = m.h, ax = m.ax, ay = m.ay, aw = m.aw, ah = m.ah, dpr = m.dpr, one = ax < w * 0.22, i;
      cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
      /* the land: its picture's scale, the point of its view and its horizon in this card */
      var M = LD && LD.n === 2 ? LD.meta : null, s = 0, left = 0, top = 0, hzY;
      if (M) {
        s = m.eye ? m.eye.ppd / M.ppd : Math.max(ah, 120) / (P.deg * M.ppd);
        var px = P.crest ? M.anchor_x : M.w / 2, ptX = ax + aw * (one ? P.x1 : P.x);
        hzY = m.eye ? m.eye.hz : P.y == null ? h - Math.max(16, h * 0.035) : ay + ah * P.y;
        left = ptX - px * s; top = hzY - M.horizon_y * s;
        /* never a gap at a side of the card: the view slides, its point a little off, rather than leave one */
        var iw = M.w * s; if (left > 0) left = 0; if (left + iw < w) left = w - iw;
      } else hzY = P.y == null ? h - 16 : ay + ah * P.y;
      var bg = cnv(w * dpr, h * dpr), b = bg.getContext("2d"); b.setTransform(dpr, 0, 0, dpr, 0, 0);
      /* the sky: deep at the top, clearer towards the horizon; below it the dark of the near ground */
      var g = b.createLinearGradient(0, 0, 0, Math.max(hzY, 40));
      g.addColorStop(0, "#040b17"); g.addColorStop(0.5, "#08152a"); g.addColorStop(0.86, "#13284a"); g.addColorStop(1, "#1e385e");
      b.fillStyle = g; b.fillRect(0, 0, w, hzY + 1);
      var gd = b.createLinearGradient(0, hzY, 0, hzY + Math.max(24, ah * 0.1));
      gd.addColorStop(0, "#1e385e"); gd.addColorStop(1, "#09131f");
      b.fillStyle = gd; b.fillRect(0, hzY, w, h - hzY);
      /* the Milky Way: a soft band of light, its dark lanes and its dust of faint stars */
      var way = kind === "hearth" ? [[w * 0.02, -h * 0.06], [ax - aw * 0.05, h * 0.1], [ax + aw * 1.05, hzY - ah * 0.12]]
        : kind === "sea" ? [[w * 0.05, -h * 0.05], [ax + aw * 0.3, h * 0.08], [ax + aw * 1.1, hzY - ah * 0.1]]
        : kind === "stars" ? [[w * 0.0, h * 0.75], [ax - aw * 0.1, -h * 0.05], [w * 1.02, h * 0.55]]
        : [[ax - aw * 0.9, -h * 0.05], [ax + aw * 0.4, h * 0.25], [ax + aw * 1.15, -h * 0.02]];
      (function band(p0, p1, p2) {
        function Pt(t) { var u = 1 - t; return [u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0], u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]]; }
        function N(t) { var u = 1 - t, dx = 2 * u * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0]), dy = 2 * u * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1]), l = Math.sqrt(dx * dx + dy * dy) || 1; return [-dy / l, dx / l]; }
        var rich = kind === "stars", wd = Math.max(26, Math.min(w, h) * (rich ? 0.2 : 0.16)), k, t, p, nv, o, cx, cy, rad, gg;
        b.save(); b.beginPath(); b.rect(0, 0, w, hzY); b.clip();
        for (k = 0; k < 26; k++) {
          t = r(); p = Pt(t); nv = N(t); o = gauss(r) * wd * 0.18; cx = p[0] + nv[0] * o; cy = p[1] + nv[1] * o; rad = wd * (0.55 + r() * 0.6);
          gg = b.createRadialGradient(cx, cy, 0, cx, cy, rad); gg.addColorStop(0, "rgba(190,210,242," + ((rich ? 0.075 : 0.055) * (0.6 + r() * 0.7)).toFixed(3) + ")"); gg.addColorStop(1, "rgba(190,210,242,0)");
          b.fillStyle = gg; b.fillRect(cx - rad, cy - rad, rad * 2, rad * 2);
        }
        for (k = 0; k < 11; k++) {
          t = r(); p = Pt(t); nv = N(t); o = (r() - 0.35) * wd * 0.3; cx = p[0] + nv[0] * o; cy = p[1] + nv[1] * o; rad = wd * (0.18 + r() * 0.22);
          gg = b.createRadialGradient(cx, cy, 0, cx, cy, rad); gg.addColorStop(0, "rgba(4,10,22,.22)"); gg.addColorStop(1, "rgba(4,10,22,0)");
          b.fillStyle = gg; b.fillRect(cx - rad, cy - rad, rad * 2, rad * 2);
        }
        var dots = Math.round((rich ? 1.5 : 1) * Math.min(1600, w * h / 260));
        for (k = 0; k < dots; k++) {
          t = r(); p = Pt(t); nv = N(t); o = gauss(r) * wd * 0.3; cx = p[0] + nv[0] * o; cy = p[1] + nv[1] * o;
          var dr = 0.35 + r() * 0.5; b.fillStyle = "rgba(222,232,255," + (0.07 + r() * 0.28).toFixed(2) + ")"; b.fillRect(cx, cy, dr, dr);
        }
        b.restore();
      })(way[0], way[1], way[2]);
      /* the stars: most of them still, painted once; a quarter of them, and every bright one, twinkle (the land, laid over them, hides
         those behind the mountains) */
      var moon = kind === "hearth" ? { x: ax + aw * (one ? 0.18 : 0.07), y: ay + ah * (one ? 0.1 : 0.075), r: Math.max(5.5, ah * 0.024) }
        : kind === "sea" ? { x: ax - aw * (one ? -0.15 : 0.15), y: ay + ah * 0.2, r: Math.max(5.5, ah * 0.03) } : null;
      var tw = [], ns = Math.min(kind === "stars" ? 440 : 360, Math.round(w * hzY / (kind === "stars" ? 1250 : 1500)));
      for (i = 0; i < ns; i++) {
        var sx = r() * w, sy = Math.pow(r(), 1.15) * hzY, u = r(), big = u < 0.055, sz = big ? 9 + r() * 10 : (u < 0.25 ? 0.9 + r() * 0.5 : 0.5 + r() * 0.45);
        if (sy > hzY - 2) continue;
        var col = COLS[(r() * COLS.length) | 0], al = (big ? 0.8 + r() * 0.2 : 0.45 + r() * 0.5) * (0.3 + 0.7 * sm(0, 46, hzY - sy));
        if (moon) { var dm = Math.sqrt((sx - moon.x) * (sx - moon.x) + (sy - moon.y) * (sy - moon.y)); al *= sm(moon.r * 2.2, moon.r * 7, dm); }
        if (big || u < 0.25 || r() < 0.22) tw.push({ x: sx, y: sy, s: sz, c: col, a: al, big: big, sp: 0.8 + r() * 2.6, ph: r() * 6.2832, ph2: r() * 6.2832 });
        else { b.fillStyle = rgba(col, al.toFixed(2)); b.fillRect(sx - sz / 2, sy - sz / 2, sz, sz); }
      }
      tw.sort(function (p, q) { return p.c < q.c ? -1 : p.c > q.c ? 1 : 0; });
      /* a young moon: its crescent, the ashen light of the rest of its face, and its halo */
      if (moon) {
        var mr = moon.r, hg = b.createRadialGradient(moon.x, moon.y, mr * 0.8, moon.x, moon.y, mr * 7);
        hg.addColorStop(0, "rgba(214,226,246,.2)"); hg.addColorStop(0.3, "rgba(200,216,242,.06)"); hg.addColorStop(1, "rgba(200,216,242,0)");
        b.fillStyle = hg; b.fillRect(moon.x - mr * 7, moon.y - mr * 7, mr * 14, mr * 14);
        var mc = cnv(mr * 4 * dpr, mr * 4 * dpr), mx = mc.getContext("2d"); mx.setTransform(dpr, 0, 0, dpr, 0, 0);
        mx.fillStyle = "rgba(196,210,232,.13)"; mx.beginPath(); mx.arc(mr * 2, mr * 2, mr, 0, 6.2832); mx.fill();
        var lit = cnv(mr * 4 * dpr, mr * 4 * dpr), lx = lit.getContext("2d"); lx.setTransform(dpr, 0, 0, dpr, 0, 0);
        var lg = lx.createRadialGradient(mr * 2.3, mr * 1.8, 0, mr * 2, mr * 2, mr); lg.addColorStop(0, "#fffaf0"); lg.addColorStop(1, "#eee6d2");
        lx.fillStyle = lg; lx.beginPath(); lx.arc(mr * 2, mr * 2, mr, 0, 6.2832); lx.fill();
        lx.globalCompositeOperation = "destination-out"; lx.beginPath(); lx.arc(mr * 2 - mr * 0.52, mr * 2 - mr * 0.1, mr * 0.96, 0, 6.2832); lx.fill();
        mx.setTransform(1, 0, 0, 1, 0, 0); mx.drawImage(lit, 0, 0);
        b.drawImage(mc, moon.x - mr * 2, moon.y - mr * 2, mr * 4, mr * 4);
      }
      /* the land, far and near, laid down once at this size */
      var farC = null, nearC = null, lamps = [], mistC = null, mh = 0, mistY = 0;
      if (M) {
        farC = cnv(w * dpr, h * dpr); nearC = cnv(w * dpr, h * dpr);
        [[farC, LD.far], [nearC, LD.near]].forEach(function (pr) {
          var x = pr[0].getContext("2d"); x.imageSmoothingEnabled = true; try { x.imageSmoothingQuality = "high"; } catch (e) {}
          x.setTransform(dpr, 0, 0, dpr, 0, 0); x.drawImage(pr[1], left, top, M.w * s, M.h * s);
        });
        (M.lamps || []).forEach(function (q) {
          var lx2 = left + q[0] * s, ly2 = top + q[1] * s;
          if (lx2 < 2 || lx2 > w - 2 || ly2 < 2 || ly2 > h - 2) return;
          lamps.push({ x: lx2, y: ly2, s: (1.1 + 1.5 * (q[2] || 0.5)) * Math.min(1.4, Math.max(0.7, s * 1.6)), sp: 0.6 + r() * 1.6, ph: r() * 6.2832 });
        });
        /* the mist that drifts over the plain, between the far land and the near */
        mh = Math.max(8, 1.6 * M.ppd * s); mistY = hzY + 0.9 * M.ppd * s;
        mistC = cnv(w * dpr, mh * dpr); var m2 = mistC.getContext("2d"); m2.setTransform(dpr, 0, 0, dpr, 0, 0);
        for (i = 0; i < 40; i++) {
          var bx = r() * w, by = mh / 2 + gauss(r) * mh * 0.12, brx = 40 + r() * 130, al2 = 0.07 * (0.35 + r() * 0.65);
          [bx - w, bx, bx + w].forEach(function (cx3) {
            m2.save(); m2.translate(cx3, by); m2.scale(1, mh / 2 / brx * 0.9);
            var g3 = m2.createRadialGradient(0, 0, 0, 0, 0, brx); g3.addColorStop(0, "rgba(132,162,204," + al2.toFixed(3) + ")"); g3.addColorStop(1, "rgba(132,162,204,0)");
            m2.fillStyle = g3; m2.fillRect(-brx, -brx, brx * 2, brx * 2); m2.restore();
          });
        }
      }
      /* the moon's light on the sea: a path of glints under it, on the water between the horizon and the shore */
      var glints = [];
      if (kind === "sea" && moon && M) {
        var y0 = hzY + 0.04 * M.ppd * s, y1 = hzY + 0.5 * M.ppd * s;
        for (i = 0; i < 46; i++) {
          var gk = Math.pow(r(), 0.9), gy2 = y0 + gk * (y1 - y0), gw = 3 + aw * 0.05 * (0.3 + gk);
          glints.push({ x: moon.x + gauss(r) * gw * 0.5, y: gy2, l: 1.5 + r() * gw * 0.45, sp: 1.2 + r() * 3, ph: r() * 6.2832 });
        }
      }
      /* where the night shows strongest: behind the drawing; softer behind the words */
      var mask = one ? "linear-gradient(180deg,#000 " + Math.round(ay + ah * 0.92) + "px,rgba(0,0,0,.55) " + Math.round(ay + ah + 150) + "px)"
        : "linear-gradient(90deg,rgba(0,0,0,.5) " + Math.max(0, Math.round(ax - aw * 1.15)) + "px,#000 " + Math.max(1, Math.round(ax - aw * 0.08)) + "px)";
      el.style.webkitMaskImage = mask; el.style.maskImage = mask;
      /* 3.10: the Golden Tripod's terrace (its own picture, over this one) is softened behind the words exactly as the land is */
      try { host.style.setProperty("--phx-skymask", mask); } catch (e) {}
      /* 3.10: the hearth's fire warms the ground round the tripod's feet and the near land (drawn each frame, with the flames' own flicker) */
      var warm = null;
      if (kind === "hearth") {
        var gw = Math.max(80, aw * 1.15), gh = Math.max(30, ah * 0.36), wc = cnv(gw * 2 * dpr, gh * 2 * dpr), wx = wc.getContext("2d");
        wx.setTransform(dpr, 0, 0, dpr, 0, 0); wx.translate(gw, gh); wx.scale(1, gh / gw);
        var wg = wx.createRadialGradient(0, 0, 0, 0, 0, gw);
        wg.addColorStop(0, "rgba(255,168,84,.34)"); wg.addColorStop(0.35, "rgba(255,150,70,.14)"); wg.addColorStop(0.7, "rgba(255,140,60,.04)"); wg.addColorStop(1, "rgba(255,140,60,0)");
        wx.fillStyle = wg; wx.fillRect(-gw, -gw, gw * 2, gw * 2);
        warm = { c: wc, x: ax + aw * 0.5 - gw, y: ay + ah * 0.97 - gh, w: gw * 2, h: gh * 2 };
      }
      return { w: w, h: h, dpr: dpr, bg: bg, far: farC, near: nearC, mist: mistC, mh: mh, mistY: mistY, tw: tw, lamps: lamps, glints: glints, hz: hzY, warm: warm };
    }

    function draw(t) {
      var m = measure(); if (!m) return;
      var k = [m.w, m.h, m.ax, m.ay, m.aw, m.ah, m.dpr, LD ? LD.n : 0, m.eye ? Math.round(m.eye.hz) + "/" + m.eye.ppd.toFixed(2) : ""].join(",");
      if (k !== key) { key = k; L = layout(m); lastDraw = -9; }
      if (!met && t - lastDraw < 0.075) return;   /* about twelve frames a second; a falling star is drawn at the fire's own pace */
      lastDraw = t;
      var w = L.w, h = L.h, i, s;
      c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = "source-over";
      c.drawImage(L.bg, 0, 0);
      c.setTransform(L.dpr, 0, 0, L.dpr, 0, 0);
      /* the stars twinkle: each its own pace, never all together */
      var lastCol = "";
      for (i = 0; i < L.tw.length; i++) {
        s = L.tw[i]; var tk = 0.62 + 0.38 * Math.sin(t * s.sp + s.ph) * Math.sin(t * s.sp * 0.61 + s.ph2);
        c.globalAlpha = Math.max(0, Math.min(1, s.a * tk));
        if (s.big) { var z = s.s * (0.85 + 0.25 * tk); c.drawImage(sprite(s.c), s.x - z / 2, s.y - z / 2, z, z); }
        else { if (s.c !== lastCol) { c.fillStyle = s.c; lastCol = s.c; } c.fillRect(s.x - s.s / 2, s.y - s.s / 2, s.s, s.s); }
      }
      c.globalAlpha = 1;
      /* now and then a falling star, quick and thin, above the land (the land, laid over it, hides it behind the mountains) */
      if (!met && t > nextMet && t < 1e6) {
        var dir = Math.random() < 0.5 ? -1 : 1, ang = (0.3 + Math.random() * 0.35), sx = w * (0.3 + Math.random() * 0.6), sy = Math.max(6, L.hz * (0.05 + Math.random() * 0.4));
        met = { t0: t, x: sx, y: sy, dx: Math.cos(ang) * dir, dy: Math.sin(ang), d: Math.min(w, 520) * (0.22 + Math.random() * 0.14), len: 46 + Math.random() * 60, dur: 0.75 + Math.random() * 0.35 };
      }
      if (met) {
        var q = (t - met.t0) / met.dur;
        if (q >= 1 || q < 0) { met = null; nextMet = t + 9 + Math.random() * 14; }
        else {
          var e = 1 - Math.pow(1 - q, 2), hx = met.x + met.dx * met.d * e, hy = met.y + met.dy * met.d * e, tl = met.len * Math.min(1, q / 0.25), a = Math.sin(Math.PI * q);
          c.save(); c.beginPath(); c.rect(0, 0, w, L.hz); c.clip();
          var mg2 = c.createLinearGradient(hx - met.dx * tl, hy - met.dy * tl, hx, hy); mg2.addColorStop(0, "rgba(220,232,255,0)"); mg2.addColorStop(1, "rgba(236,243,255," + (0.85 * a).toFixed(3) + ")");
          c.strokeStyle = mg2; c.lineWidth = 1.2; c.lineCap = "round"; c.beginPath(); c.moveTo(hx - met.dx * tl, hy - met.dy * tl); c.lineTo(hx, hy); c.stroke();
          c.globalAlpha = a; c.drawImage(sprite("#e8efff"), hx - 5, hy - 5, 10, 10); c.globalAlpha = 1;
          c.restore();
        }
      }
      c.setTransform(1, 0, 0, 1, 0, 0);
      if (L.far) c.drawImage(L.far, 0, 0);
      c.setTransform(L.dpr, 0, 0, L.dpr, 0, 0);
      /* the mist drifts slowly along the plain */
      if (L.mist) { var ox = (t * 4.5) % w; c.drawImage(L.mist, ox - w, L.mistY - L.mh / 2, w, L.mh); c.drawImage(L.mist, ox, L.mistY - L.mh / 2, w, L.mh); }
      c.setTransform(1, 0, 0, 1, 0, 0);
      if (L.near) c.drawImage(L.near, 0, 0);
      c.setTransform(L.dpr, 0, 0, L.dpr, 0, 0);
      if (L.warm) {
        var fk = 0.7; try { fk = parseFloat(getComputedStyle(host).getPropertyValue("--phx-flick")) || 0.7; } catch (e) {}
        c.globalAlpha = Math.max(0.35, Math.min(1, 0.45 + 0.55 * fk)); c.drawImage(L.warm.c, L.warm.x, L.warm.y, L.warm.w, L.warm.h); c.globalAlpha = 1;
      }
      /* the lamps of the villages, flickering a little, as oil lamps do */
      for (i = 0; i < L.lamps.length; i++) {
        s = L.lamps[i]; var lk = 0.7 + 0.18 * Math.sin(t * s.sp * 3.1 + s.ph) + 0.12 * Math.sin(t * s.sp * 7.3 + s.ph * 2);
        c.globalAlpha = Math.max(0.3, Math.min(1, lk)); c.drawImage(lampSprite(), s.x - s.s * 2, s.y - s.s * 2, s.s * 4, s.s * 4);
      }
      /* the moon's light glitters on the sea */
      if (L.glints.length) {
        var gs = glintSprite();
        for (i = 0; i < L.glints.length; i++) {
          s = L.glints[i]; var gl = 0.5 + 0.5 * Math.sin(t * s.sp + s.ph); c.globalAlpha = 0.08 + 0.7 * gl * gl * gl;
          c.drawImage(gs, s.x - s.l + Math.sin(t * 0.7 + s.ph) * 1.5, s.y - 1, s.l * 2, 2.4);
        }
      }
      c.globalAlpha = 1;
    }
    return { el: el, cv: cv, draw: draw, busy: function () { return !!met; } };
  }

  /* ---------- 3.11: the same land by day, behind the Golden Tripod (her words, 1 December 2026: "I want you to give the Hearth 3D header design its
     own landscape look on Day mode to match its Night mode look the same way it is done with the Vesta and Adamas page on Ingenium"): a clear
     Cretan morning over Mount Ida, the sun behind the eye on the right, a few high clouds over the summits, the plain in a light haze. It is a
     still picture: laid once for each size of the card and never drawn again until the card changes, so the day costs the computer nothing.
     The land's pictures come in window.PHX_DAY (night_render.py --day, make_phaistos.py). ---------- */
  var DAYLAND = {};
  function landDay(name) {
    var N = W.PHX_DAY && W.PHX_DAY[name]; if (!N) return null;
    if (DAYLAND[name]) return DAYLAND[name];
    var o = DAYLAND[name] = { meta: N.meta, far: new Image(), near: new Image(), n: 0, cbs: [] };
    function done() { if (++o.n === 2) o.cbs.splice(0).forEach(function (f) { try { f(); } catch (e) {} }); }
    o.far.onload = done; o.near.onload = done; o.far.src = N.far; o.near.src = N.near;
    return o;
  }
  function makeDay(host, kind) {
    var el = D.createElement("i"), cv = D.createElement("canvas");
    el.className = "phx-sky phx-sky-day"; el.setAttribute("aria-hidden", "true"); el.setAttribute("data-sky", kind + "-day");
    el.appendChild(cv); host.insertBefore(el, host.firstChild);
    var c = cv.getContext("2d"), key = "", P = PLACE[kind] || PLACE.hearth, LD = landDay(P.img);
    if (LD && LD.n < 2) LD.cbs.push(function () { key = ""; draw(); });
    function draw() {
      var hr = el.getBoundingClientRect(); if (hr.width < 24 || hr.height < 24) return;
      var art = host.querySelector(".phx-pl-art"), ar = art && art.getBoundingClientRect();
      if (!ar || ar.width < 10) ar = { left: hr.right - hr.width * 0.4, top: hr.top + hr.height * 0.1, width: hr.width * 0.34, height: hr.height * 0.8 };
      var w = Math.round(hr.width), h = Math.round(hr.height), ax = Math.round(ar.left - hr.left), ay = Math.round(ar.top - hr.top), aw = Math.round(ar.width), ah = Math.round(ar.height);
      var eye = kind === "hearth" ? t3eye(host, el) : null;
      var dpr = Math.min(1.5, W.devicePixelRatio || 1), k = [w, h, ax, ay, aw, ah, dpr, LD ? LD.n : 0, eye ? Math.round(eye.hz) + "/" + eye.ppd.toFixed(2) : ""].join(",");
      if (k === key) return; key = k;
      cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); c.setTransform(dpr, 0, 0, dpr, 0, 0);
      var r = rng(29), one = ax < w * 0.22, M = LD && LD.n === 2 ? LD.meta : null, s = 0, left = 0, top = 0, hzY = eye ? eye.hz : ay + ah * P.y;
      if (M) {
        s = eye ? eye.ppd / M.ppd : Math.max(ah, 120) / (P.deg * M.ppd);
        var px = P.crest ? M.anchor_x : M.w / 2, ptX = ax + aw * (one ? P.x1 : P.x);
        left = ptX - px * s; top = hzY - M.horizon_y * s;
        var iw = M.w * s; if (left > 0) left = 0; if (left + iw < w) left = w - iw;
      }
      /* the sky: a deep clear blue overhead, paler to the horizon, and the morning's warmth on the side of the sun */
      var g = c.createLinearGradient(0, 0, 0, Math.max(hzY, 40));
      g.addColorStop(0, "#4f8fcd"); g.addColorStop(0.45, "#7fb2e2"); g.addColorStop(0.85, "#b7d2ec"); g.addColorStop(1, "#cbddee");
      c.fillStyle = g; c.fillRect(0, 0, w, hzY + 1);
      var sx_ = kind === "hearth" ? -w * 0.02 : w * 1.02;   /* 3.11: the afternoon's sun stands behind on the left over Home's land */
      var sg = c.createRadialGradient(sx_, hzY * 0.15, 0, sx_, hzY * 0.15, Math.max(w, h) * 0.75);
      sg.addColorStop(0, "rgba(255,247,228,.55)"); sg.addColorStop(0.4, "rgba(255,247,228,.16)"); sg.addColorStop(1, "rgba(255,247,228,0)");
      c.fillStyle = sg; c.fillRect(0, 0, w, hzY + 1);
      /* a few high clouds, soft, over the summits and across the sky */
      for (var i = 0; i < 7; i++) {
        var cx = w * (0.08 + r() * 0.9), cy = hzY * (0.12 + r() * 0.42), cw = Math.max(60, w * (0.08 + r() * 0.1)), ch = cw * (0.16 + r() * 0.1);
        for (var j = 0; j < 7; j++) {
          var bx = cx + (r() - 0.5) * cw, by = cy + (r() - 0.5) * ch * 0.7, br = ch * (0.6 + r() * 0.8);
          c.save(); c.translate(bx, by); c.scale(1, 0.55);
          var cg = c.createRadialGradient(0, 0, 0, 0, 0, br * 1.6); cg.addColorStop(0, "rgba(255,255,255,.55)"); cg.addColorStop(0.55, "rgba(255,255,255,.22)"); cg.addColorStop(1, "rgba(255,255,255,0)");
          c.fillStyle = cg; c.fillRect(-br * 1.6, -br * 1.6, br * 3.2, br * 3.2); c.restore();
        }
      }
      /* below the horizon, the sunlit plain where the near land gives way to the eye's own ground */
      var gd = c.createLinearGradient(0, hzY, 0, h); gd.addColorStop(0, "#b8ae88"); gd.addColorStop(1, "#a99f7a");
      c.fillStyle = gd; c.fillRect(0, hzY, w, h - hzY);
      if (M) { c.drawImage(LD.far, left, top, M.w * s, M.h * s); c.drawImage(LD.near, left, top, M.w * s, M.h * s); }
      /* a light morning haze along the plain */
      var hz = c.createLinearGradient(0, hzY - ah * 0.05, 0, hzY + ah * 0.12);
      hz.addColorStop(0, "rgba(226,234,242,0)"); hz.addColorStop(0.5, "rgba(226,234,242,.28)"); hz.addColorStop(1, "rgba(226,234,242,0)");
      c.fillStyle = hz; c.fillRect(0, hzY - ah * 0.05, w, ah * 0.17);
      /* softer behind the words, as by night; the tripod's ground (its own picture, over this one) is softened the same way */
      var mask = one ? "linear-gradient(180deg,#000 " + Math.round(ay + ah * 0.92) + "px,rgba(0,0,0,.55) " + Math.round(ay + ah + 150) + "px)"
        : "linear-gradient(90deg,rgba(0,0,0,.5) " + Math.max(0, Math.round(ax - aw * 1.15)) + "px,#000 " + Math.max(1, Math.round(ax - aw * 0.08)) + "px)";
      el.style.webkitMaskImage = mask; el.style.maskImage = mask;
      try { host.style.setProperty("--phx-skymask", mask); } catch (e) {}
    }
    try { if (W.ResizeObserver) new W.ResizeObserver(function () { draw(); }).observe(el); } catch (e) {}
    return { el: el, cv: cv, draw: draw };
  }

  W.PhxSky = { make: make, makeDay: makeDay };
})(window);

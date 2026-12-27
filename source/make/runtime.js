/* ============ PHAISTOS: its own name, pages, logo, Guide and courtyard, over the page it is made from (28 November 2026) ============
   Phaistos is made from Ingenium's Gift edition (nothing of the owner's in it) for her parents: "Phastos is the baby of Ingenium. It is a
   lighter and much more simplified and user-friendly version"; "I don't want any mention of Ingenium, this is an entirely new app with its
   own look and identity"; its pages: Chat and Code, Mentes and Concordia, the Guide and Settings. Every part here is kept in place as the
   page draws and redraws itself (a watcher on the page, never a timer that stops). */
(function (W) {
  "use strict";
  var D = W.document;
  var LOGO = /*PHX_LOGO*/null, WORD = /*PHX_WORD*/"", LEDE = /*PHX_LEDE*/"", EMB = /*PHX_EMB*/null, GOLD = /*PHX_GOLD*/null;
  var KEEP = { home: 1, chat: 1, code: 1, browser: 1, models: 1, blend: 1, guide: 1, settings: 1, instrumenta: 1 };   /* 3.12: the browser (8.22); 3.19: Instrumenta (r433) */
  /* Home's four doors, each with its own gold emblem (emblems.py) */
  var TILES = [["chat", "Chat", "Talk with a mind on this device, in your own words.", "Start a conversation"],
    ["code", "Code", "Make and change small apps, with a mind beside you.", "Open Code"],
    ["models", "Mentes", "Choose the minds that answer, and keep them on this device.", "Choose a mind"],
    ["blend", "Concordia", "Ask several minds at once, and see where they agree.", "Start a blend"]];
  var ROMAN = { "I": "1", "II": "2", "III": "3", "IV": "4" };
  var HIDE_CH = { "Home": 1, "Vesta": 1, "Your devices": 1, "Making things": 1, "Ingenia": 1, "Scholarship": 1 };   /* 3.8: the side buttons are Phaistos's too */
  /* its own words where the page it is made from speaks of a desk, an orb or the name it came with */
  var SAY = [[/\bPress your orb to enter\./g, "Choose your name to come in."], [/\bPress your orb\./g, "Choose your name."],
    [/\bopens your desk again\b/g, "opens Phaistos again"], [/\bopens your desk\b/g, "opens Phaistos"],
    [/Everything is sealed until its profile signs in again\./g, "Everything stays locked until its person signs in again."],
    [/Each profile opens as its owner chose\./g, "Each person's space opens as its owner chose."],
    [/\bstep I\b/g, "step 1"], [/\bstep II\b/g, "step 2"], [/\bstep III\b/g, "step 3"], [/\bstep IV\b/g, "step 4"],
    [/\bIngenium\b/g, "Phaistos"], [/\bINGENIUM\b/g, "PHAISTOS"], [/\bthe leaf opens the quiet screen\b/g, "the dove opens the quiet screen"],
    [/[\u{1F331}\u{1F33F}\u{1F332}\u{1F333}\u{1F340}\u{1F343}\u{1F49A}\u{1F7E2}\u{1F96C}]/gu, "\u2726"], [/\u2705/g, "\u2713"]];   /* no green, even in a small picture */
  function say(v) { for (var i = 0; i < SAY.length; i++) v = v.replace(SAY[i][0], SAY[i][1]); return v; }
  /* 3.27: the languages (lang/lingua.js): each line is read as Phaistos says it before it is looked for, so a line the page still writes
     in the name it came with, or of an orb or a desk, is found in Phaistos's own words (its lines are made in them: make_phaistos.py) */
  try { if (W.IngLang && typeof W.IngLang.pre === "function") W.IngLang.pre(say); } catch (e) {}
  var TEST = /Ingenium|INGENIUM|the leaf opens|Press your orb|your desk|sealed until its profile|Each profile opens|\bstep (?:I|II|III|IV)\b|[\u{1F331}\u{1F33F}\u{1F332}\u{1F333}\u{1F340}\u{1F343}\u{1F49A}\u{1F7E2}\u{1F96C}\u2705]/u;
  function skip(n) {
    for (var p = n.parentNode; p && p.nodeType === 1; p = p.parentNode) {
      var t = p.tagName; if (t === "SCRIPT" || t === "STYLE" || t === "TEXTAREA" || t === "svg" || t === "CODE" || t === "PRE") return true;
      if (p.classList && (p.classList.contains("msg") || p.classList.contains("cc-msg") || p.isContentEditable)) return true;  /* what people write stays theirs */
    }
    return false;
  }
  function fixText(n) { var v = n.nodeValue; if (v && TEST.test(v) && !skip(n)) { var w = say(v); if (w !== v) n.nodeValue = w; } }
  function rename(root) {
    if (!root) return;
    if (root.nodeType === 3) { fixText(root); return; }
    if (root.nodeType !== 1) return;
    var w = D.createTreeWalker(root, NodeFilter.SHOW_TEXT, null), n; while ((n = w.nextNode())) fixText(n);
    var els = root.querySelectorAll ? root.querySelectorAll("[title],[aria-label],[placeholder]") : [];
    [].forEach.call(els, function (e) { ["title", "aria-label", "placeholder"].forEach(function (a) { var v = e.getAttribute(a); if (v && TEST.test(v)) e.setAttribute(a, say(v)); }); });
  }
  function logo(host, size, cls) { var e = W.PHL.make(LOGO, { host: host, size: size || 0, cls: cls || "" }); e.classList.add("ph-lamp"); return e; }
  /* ---------- the logo in real gold (gold_render.py), and the pages' emblems: living keys, as Ingenium's seals are ----------
     Her words: "I want to keep its signature look intact and have it be animated and clickable like Ingenium's logo button. I want
     Phaistos' logo buttons to be interactive and amusing in the same way that Ingenium's logo buttons are thoughout the app".
     Under the pointer it lifts and leans toward it, and the light runs across it; pressed, it sinks; let go, it does one of its
     small turns (a hop, a twirl, a wobble, a bow, a spin); at rest the light passes over it now and then. Never a glow at rest. */
  var FX = ["hop", "twirl", "wobble", "bow", "spin"], lastFx = "";
  function still() { try { return W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) { return false; } }
  function shine(el) { if (!el.__sweep || still()) return; if (el.classList.contains("phx-p3")) { if (!el.classList.contains("phx-hov")) sway3(el, (Math.random() < .5 ? -1 : 1) * 7); return; } el.classList.remove("phx-shine"); void el.offsetWidth; el.classList.add("phx-shine"); clearTimeout(el.__st); el.__st = setTimeout(function () { el.classList.remove("phx-shine"); }, 1250); }
  function flourish(el) {
    if (still()) return;
    var k; do { k = FX[Math.floor(Math.random() * FX.length)]; } while (k === lastFx && FX.length > 1); lastFx = k;
    if (k === "twirl" && el.classList.contains("phx-p3")) { sway3(el, (Math.random() < .5 ? -1 : 1) * GOLD.phi3.mid, 420); try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {} return; }
    FX.forEach(function (f) { el.classList.remove("phx-fx-" + f); }); void el.offsetWidth; el.classList.add("phx-fx-" + k);
    clearTimeout(el.__ft); el.__ft = setTimeout(function () { el.classList.remove("phx-fx-" + k); }, 1000);
    try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {}
    shine(el);
  }
  /* 3.7: pressed, the tripod's fire flares: it rises and brightens for a moment, its light spreads over the bowl and the card, a few sparks go
     up, and it settles; the tripod itself only seats a little in its place, as something heavy and standing does */
  function flare(el) {
    el.classList.remove("phx-flare"); void el.offsetWidth; el.classList.add("phx-flare");
    clearTimeout(el.__fl); el.__fl = setTimeout(function () { el.classList.remove("phx-flare"); }, 1600);
    try { Fire.flare(); } catch (e) {}
    try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {}
    shine(el);
  }
  /* 3.31: the sharp Phi's frames sit in rows (a WebP picture can be at most 16383 pixels wide): its column and row from its number */
  function setFi(el, fi) { var c = (GOLD.phi3 && GOLD.phi3.cols) || 41; el.style.setProperty("--fi", fi); el.style.setProperty("--fx", fi % c); el.style.setProperty("--fy", Math.floor(fi / c)); }
  function turn3(el) {
    if (el.__sp || !GOLD.phi3) return;
    var n = GOLD.phi3.n, mid = GOLD.phi3.mid, last = 0;
    if (el.__f == null) el.__f = mid; if (el.__aim == null) el.__aim = mid; el.__v = el.__v || 0;
    function step(ts) {
      if (!el.isConnected || D.hidden) { el.__sp = 0; return; }
      if (last && ts - last < 32) { el.__sp = W.requestAnimationFrame(step); return; }
      var dt = last ? Math.min(.05, (ts - last) / 1000) : .033; last = ts;
      el.__v += ((el.__aim - el.__f) * 46 - el.__v * 8.2) * dt; el.__f += el.__v * dt;   /* weighted: it leans, overshoots a little, settles */
      var fi = Math.max(0, Math.min(n - 1, Math.round(el.__f))); if (fi !== el.__fi) { el.__fi = fi; setFi(el, fi); }
      if (Math.abs(el.__aim - el.__f) < .25 && Math.abs(el.__v) < .4) { el.__f = el.__aim; el.__v = 0; el.__fi = Math.round(el.__aim); setFi(el, el.__fi); el.__sp = 0; return; }
      el.__sp = W.requestAnimationFrame(step);
    }
    el.__sp = W.requestAnimationFrame(step);
  }
  function sway3(el, amt, hold) {
    if (still() || !GOLD.phi3) return; var mid = GOLD.phi3.mid;
    el.__aim = mid + amt; turn3(el); clearTimeout(el.__sw);
    el.__sw = setTimeout(function () { if (!el.classList.contains("phx-hov")) { el.__aim = mid; turn3(el); } }, hold || 360);
  }
  function wireGold(el) {
    el.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") { el.classList.add("phx-hov"); shine(el); } });
    el.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse" || still()) return; var r = el.getBoundingClientRect(); if (!r.width) return;
      if (el.__t3d) { el.__t3d.look(0.32 + ((e.clientX - r.left) / r.width - 0.5) * 0.36, 0.24 - ((e.clientY - r.top) / r.height - 0.5) * 0.12); return; }
      if (el.classList.contains("phx-p3")) {   /* the cast Phi turns toward her in true 3D, and tips a little */
        var m3 = GOLD.phi3.mid; clearTimeout(el.__sw); el.__aim = m3 + Math.max(-1, Math.min(1, ((e.clientX - r.left) / r.width - .5) * 2.2)) * m3 * .9; turn3(el);
        el.style.setProperty("--ry", "0deg"); el.style.setProperty("--rx", (-((e.clientY - r.top) / r.height - .5) * 12).toFixed(1) + "deg"); return;
      }
      var k = el.__calm ? .3 : 1;   /* 3.7: a burning tripod only leans a little toward the pointer */
      el.style.setProperty("--ry", (((e.clientX - r.left) / r.width - .5) * 26 * k).toFixed(1) + "deg");
      el.style.setProperty("--rx", (-((e.clientY - r.top) / r.height - .5) * 22 * k).toFixed(1) + "deg");
    });
    el.addEventListener("pointerleave", function () { el.classList.remove("phx-hov", "phx-down"); el.style.setProperty("--rx", "0deg"); el.style.setProperty("--ry", "0deg"); if (el.__t3d) el.__t3d.look(0.32, 0.24);
      if (el.classList.contains("phx-p3")) { el.__aim = GOLD.phi3.mid; turn3(el); } });
    el.addEventListener("pointerdown", function () { el.classList.add("phx-down"); });
    el.addEventListener("pointerup", function () { el.classList.remove("phx-down"); (el.__calm ? flare : flourish)(el); });
    el.addEventListener("pointercancel", function () { el.classList.remove("phx-down", "phx-hov"); });
    el.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") (el.__calm ? flare : flourish)(el); });
  }
  /* ---------- her three choices (29 November 2026), kept on this device: Colour (Light blue, Blush), Metal (Gold, Silver: "I want the silver
     look built-in as a second option"), Logo (the Carved Phi, and the Golden Tripod: "I want the fire tripod logo added in as a backup option
     and I want the fire inside of the tripod to be made real and 3D and to be animated and look like a real fire") ---------- */
  function opt(name, ok, def) { var v = D.documentElement.getAttribute("data-phx-" + name); return ok.indexOf(v) >= 0 ? v : def; }
  function metalSuf() { return opt("metal", ["royal", "champagne", "antique", "silver"], "royal") === "silver" ? "_s" : ""; }
  /* 3.31: which of her three golds, or "" for silver */
  function goldTone() { var m = opt("metal", ["royal", "champagne", "antique", "silver"], "royal"); return m === "silver" ? "" : m; }
  /* 3.15: by night the medallions' enamel is navy with Light blue and deep red with Blush (her words, 1 December 2026: "Please make the fills
     in of the gold medallions navy blue and red instead of black") */
  function faceSuf() { var b = opt("pal", ["sky", "blush"], "sky") === "blush"; return D.body && D.body.getAttribute("data-theme") === "night" ? (b ? "_bn" : "_n") : (b ? "_b" : ""); }
  function artUrl(kind, k) { var set = GOLD[kind] || {}, m = metalSuf(), f = faceSuf(); return (set[m + f] || set[f] || set[""] || {})[k]; }
  function logoKey() { return "phi"; }   /* 3.8: the Carved Phi alone, wherever the logo stands */
  function logoUrl(k) { var L = GOLD.frames[k || logoKey()] || GOLD.frames.phi; return L[metalSuf()] || L[""]; }
  /* 3.31: the Phi as a cast antique gold object, turned in true 3D (her words, 8 December 2026: "I want to look like a real antique but real
     and vibrant weighted gold curved Phi and not some digitally generated stand-in for the real", and "remove the dark stripes on the gold 3D
     Phaistos logo"): its frames turn it from one side to the other, so under the pointer it turns toward her, and it sways and settles with
     its weight; in silver it stays the silver Phi */
  /* 3.64: by Night its own sheet, lit for a dark ground (a fine lit rim, a deeper edge); by Day a fine deeper edge that keeps it crisp
     on a pale ground. dressAll dresses every logo again as the theme turns, so it follows Auto, and the app at rest, at once */
  function phi3(k) { var t = goldTone(), P3 = GOLD.phi3; if ((k || logoKey()) !== "phi" || !t || !P3 || !P3[t]) return "";
    return (D.body && D.body.getAttribute("data-theme") === "night" && P3[t + "_n"]) || P3[t]; }
  function goldLogo(size, label, tag, fixed, calm) {
    /* never a <button>: a page's own rules paint every button (by night, a dark square round the logo); it is a plain element that acts as a key */
    var el = D.createElement("span");
    if (tag === "span") el.setAttribute("role", "img"); else { el.setAttribute("role", "button"); el.setAttribute("tabindex", "0"); }
    el.className = "phx-gold phx-gold-logo"; el.setAttribute("aria-label", label || "Phaistos"); el.style.setProperty("--g", size + "px");
    el.innerHTML = '<span class="phx-gold-tilt"><span class="phx-gold-img"></span></span>';
    if (fixed) el.setAttribute("data-phx-fixed", fixed);
    if (calm) { el.__calm = true; el.classList.add("phx-calm"); el.insertAdjacentHTML("afterbegin", '<i class="phx-fire-light" aria-hidden="true"></i>'); }
    el.__sweep = true; wireGold(el); dressLogo(el); return el;
  }
  function dressLogo(el) {
    var key = el.getAttribute("data-phx-fixed") || logoKey(), p3 = phi3(key);
    var im = el.querySelector(".phx-gold-img"), u = "url(" + (p3 || logoUrl(key)) + ")"; if (im && im.style.backgroundImage !== u) im.style.backgroundImage = u;
    if (el.classList.contains("phx-p3") !== !!p3) { el.classList.toggle("phx-p3", !!p3); if (p3) { el.__f = el.__aim = GOLD.phi3.mid; el.__fi = GOLD.phi3.mid; setFi(el, GOLD.phi3.mid); el.style.setProperty("--ry", "0deg"); } }
    var tilt = el.querySelector(".phx-gold-tilt"), f = tilt && tilt.querySelector(".phx-fire"), want = key === "tripod";
    if (want && !f && tilt) { f = Fire.make(); tilt.insertBefore(f, tilt.firstChild); }
    if (!want && f) { Fire.drop(f); }
  }
  /* ---------- 3.8: the Golden Tripod as a true 3D model (tripod3d.js, drawn by three.js): a cauldron turned on a lathe with a beaded rim,
     two ring handles, three legs, in the same champagne gold and the same light as the other 3D drawings, by day and by night; its live fire
     burns in the bowl and its light falls on the gold. Under the pointer it turns a little toward her; pressed, its fire flares. Her words
     (30 November 2026): "The 3D design of the tripod and fire look very fake and not realistic at all", then, of the model she chose: "Bring
     back this design and commit and push it everywhere. It is the best looking one there" ---------- */
  /* 3.31: the Golden Tripod never goes missing. Her words (8 December 2026): "The live fire furnace tripod is missing from Phaistos' 3D
     header from the home page, please fix it", with two pictures from her Mac: Home's water, and no tripod, no fire and no reflection.
     Found: the tripod had none of the safeguards the water beside it has had since 3.16. It was drawn only by the fire's loop, so while the
     loop rested (the app untouched, or its window not the one in front) a tripod just made stood as an empty place; a 3D drawing the
     graphics lost (as a Mac may lose one after sleep, under memory pressure, or when it changes graphics chip) was never made again; and a
     picture that came out blank (a drawing program the graphics chip refuses) stayed blank, with nothing in its place. Now the tripod draws
     its first picture as it is made, so it is never an empty place, even at rest; a 3D drawing that is lost is made again on a fresh canvas;
     a picture that comes out blank is made again in a simpler form (no shadows), and if that is blank too, the flat gold tripod with its live
     fire stands in its place. About's "What is running" says which (with the fire's loop), so her Mac can tell what its graphics did. */
  var T3W = { state: "", why: "", remade: 0, simple: false };
  function t3make(cv, size, simple) {
    var t3 = null;
    try { t3 = W.PhxTripod.make(cv, { w: size, h: Math.round(size * 1.07), ratio: Math.min(1.25, W.devicePixelRatio || 1), night: D.body.getAttribute("data-theme") === "night", dist: W.PhxPool ? 8.3 : 7.5, keep: !!W.PhxPool, simple: !!simple }); }
    catch (e) { T3W.why = "its 3D drawing could not be made (" + String(e && e.message || e).slice(0, 80) + ")"; return null; }
    if (!t3) return null;
    /* in the water (pool.js) the tripod's own ground and shadow are hidden, as the pool hides them: here at once, for its first picture */
    if (W.PhxPool) { t3.__pool = 1; try { t3.scene.traverse(function (o) { if (o.isMesh && o.geometry && o.geometry.type === "PlaneGeometry" && o.material && o.material.isMeshBasicMaterial) o.visible = false; }); } catch (e) {} }
    return t3;
  }
  function t3failed(t3) {
    try { if (t3.renderer.getContext().isContextLost()) return "its 3D drawing was lost"; } catch (e) {}
    try { var bad = (t3.renderer.info.programs || []).filter(function (p) { return p.diagnostics && !p.diagnostics.runnable; });
      if (bad.length) return "the graphics chip refused " + bad.length + " of its drawing programs"; } catch (e) {}
    return "";
  }
  function t3blank(cv) {
    /* read just after a picture is drawn, while its drawing is whole: does it hold anything? (about a sixth of it does) */
    try { var c = t3blank.c || (t3blank.c = D.createElement("canvas")); c.width = 24; c.height = 26; var x = c.getContext("2d"); x.clearRect(0, 0, 24, 26); x.drawImage(cv, 0, 0, 24, 26);
      var d = x.getImageData(0, 0, 24, 26).data, n = 0; for (var i = 3; i < d.length; i += 4) if (d[i] > 24) n++; return n < 6; } catch (e) { return false; }
  }
  function t3watch(el, t3, cv, size) {
    /* its third picture is looked at, once; after that the watch costs nothing */
    var base = t3.render, n = 0;
    t3.render = function (t) { base.call(t3, t); n++; if (el.__t3d === t3) el.__t3n = n;
      if (n === 3 && el.__t3d === t3) { var why = t3failed(t3) || (t3blank(cv) ? "its picture came out blank" : "");
        if (why) setTimeout(function () { t3again(el, size, why); }, 0); else T3W.state = "live"; } };
    cv.addEventListener("webglcontextlost", function (e) { try { e.preventDefault(); } catch (x) {} if (el.__t3d !== t3) return;
      clearTimeout(el.__t3lt); el.__t3lt = setTimeout(function () { t3again(el, size, "its 3D drawing was lost"); }, 1200); }, false);
    /* given back by the graphics before the fresh one is made: a fresh one all the same (the gold's reflections are not given back) */
    cv.addEventListener("webglcontextrestored", function () { if (el.__t3d !== t3) return; clearTimeout(el.__t3lt); t3again(el, size, "its 3D drawing was lost"); }, false);
  }
  function t3first(el) { var t3 = el && el.__t3d; if (!t3 || el.__t3n) return; try { t3.render((Date.now() % 100000) / 1000); } catch (e) {} }
  function t3again(el, size, why) {
    if (el.__t3busy) return; el.__t3busy = 1;
    var old = el.__t3d, oc = el.querySelector("canvas"), tries = (el.__t3tries || 0) + 1; el.__t3tries = tries;
    T3W.why = why; T3W.remade++;
    var simple = tries >= 2 || /blank|refused/.test(why), nt = null, cv = null;
    if (tries <= 3) { cv = D.createElement("canvas"); cv.width = size; cv.height = Math.round(size * 1.07); nt = t3make(cv, size, simple); }
    try { if (old) old.renderer.dispose(); } catch (e) {}
    el.__t3busy = 0;
    if (!nt) { t3flat(el, why); return; }
    if (oc) oc.replaceWith(cv); else el.appendChild(cv);
    el.__t3d = nt; el.__t3n = 0; el.__wide = ""; T3W.simple = simple;
    t3watch(el, nt, cv, size); Fire.add3d(cv, nt);
    try { var n0 = D.body.getAttribute("data-theme") === "night"; el.__t3dN = n0; nt.setNight(n0); } catch (e) {}
    try { wideT3d(el); } catch (e) {}
    t3first(el); try { Fire.once(); } catch (e) {}
  }
  function t3flat(el, why) {
    var f = goldLogo(210, "The Golden Tripod. Press it, and its fire answers.", null, "tripod", true);
    try { el.replaceWith(f); } catch (e) {}
    T3W.state = "shown flat (" + why + ")";
  }
  function t3say() {
    var el = D.querySelector("#page-home .phx-t3d");
    if (T3W.state === "live") return "drawn live in 3D" + (T3W.simple ? ", in its simpler form (no shadows)" : "") + (T3W.remade ? "; made again " + T3W.remade + (T3W.remade > 1 ? " times" : " time") + " (" + T3W.why + ")" : "");
    if (T3W.state) return T3W.state;
    if (!el) return D.querySelector("#page-home .phx-pl-art .phx-gold") ? "shown flat" : "not made yet";
    return "made; drawn " + (el.__t3n || 0) + ((el.__t3n || 0) === 1 ? " time" : " times") + " so far";
  }
  function tripod3d(size) {
    if (!W.THREE || !W.PhxTripod) { T3W.state = "shown flat (" + (W.THREE ? "its 3D code is missing" : "three.js is missing") + ")"; return null; }
    var el = D.createElement("span"), cv = D.createElement("canvas"), t3;
    el.className = "phx-gold phx-gold-logo phx-calm phx-t3d"; el.setAttribute("role", "button"); el.setAttribute("tabindex", "0");
    el.setAttribute("aria-label", "The Golden Tripod. Press it, and its fire answers."); el.style.setProperty("--g", size + "px");
    cv.width = size; cv.height = Math.round(size * 1.07); el.appendChild(cv);
    t3 = t3make(cv, size, false);
    if (!t3) { T3W.state = "shown flat (" + (T3W.why || "its 3D drawing could not be made") + ")"; return null; }
    el.__t3d = t3; el.__calm = true; wireGold(el); t3watch(el, t3, cv, size); Fire.add3d(cv, t3);
    setTimeout(function () { t3first(el); }, 0);
    return el;
  }
  function emblem(k, size) {
    var el = D.createElement("span"); el.className = "phx-gold phx-emb"; el.setAttribute("aria-hidden", "true"); el.style.setProperty("--g", size + "px"); el.setAttribute("data-k", k);
    el.innerHTML = '<span class="phx-gold-tilt"><img class="phx-gold-pic" alt="" draggable="false" data-phx-art="emblems" data-phx-k="' + k + '"><i class="phx-glint" aria-hidden="true"></i></span>';
    el.style.setProperty("--md-d", (Math.random() * 6).toFixed(1) + "s"); wireGold(el); dressArt(el); return el;
  }
  function dressArt(root) { [].forEach.call((root || D).querySelectorAll("img[data-phx-art]"), function (im) { var u = artUrl(im.getAttribute("data-phx-art"), im.getAttribute("data-phx-k")); if (u && im.getAttribute("src") !== u) im.src = u; }); }
  /* 3.10: by night the tripod stands on the terrace (tripod3d.js), and its picture is the whole welcome card, edge to edge, under the words
     too (her words: "fill it in the entire card of the Welcome text so that it reads as one design"); the tripod keeps its own size and
     place, and the words stand over it. By day its own box, as before. */
  function wideT3d(el) {
    var t3 = el && el.__t3d, cv = el && el.querySelector("canvas"); if (!t3 || !cv || !t3.frame) return;
    var card = W.PhxPool ? null : el.closest(".phx-plaque");   /* 3.15: in the pool the tripod is drawn in its own box only (lighter), the pool fills the card */
    if (!card || !el.offsetParent) {
      if (el.__wide) { el.__wide = ""; cv.style.left = cv.style.top = cv.style.width = cv.style.height = ""; t3.frame(null); }
      return;
    }
    var er = el.getBoundingClientRect(), cr = card.getBoundingClientRect();
    if (er.width < 20 || er.height < 20) return;
    var L = Math.max(0, er.left - cr.left - 1), R = Math.max(0, cr.right - er.right - 1), T = Math.max(0, er.top - cr.top - 1), B = Math.max(0, cr.bottom - er.bottom - 1);   /* inside the card's own ring */
    var sig = [Math.round(L), Math.round(R), Math.round(T), Math.round(B), Math.round(er.width), Math.round(er.height)].join(",");
    if (el.__wide === sig) return; el.__wide = sig;
    cv.style.left = (-L) + "px"; cv.style.top = (-T) + "px"; cv.style.width = (er.width + L + R) + "px"; cv.style.height = (er.height + T + B) + "px";
    t3.frame({ x0: L, y0: T, W0: er.width, H0: er.height });
    setTimeout(daySky, 40);   /* 3.11: the day's land is laid again at the tripod's eye, now that its picture has its room */
  }
  /* 3.31: the door's medallions take the gold she chooses (design.css paints them from these two pictures) */
  function ringVars() { var R = GOLD.ring; if (!R) return; var H = D.documentElement, g = "url(" + R.guil + ")";
    if (H.style.getPropertyValue("--phx-guil") !== g) H.style.setProperty("--phx-guil", g); }
  function dressAll() { try { ringVars(); } catch (e) {} dressArt(D); [].forEach.call(D.querySelectorAll(".phx-gold-logo:not(.phx-t3d)"), dressLogo);
    var nt = D.body.getAttribute("data-theme") === "night"; [].forEach.call(D.querySelectorAll(".phx-t3d"), function (el) { if (el.__t3d && el.__t3dN !== nt) { el.__t3dN = nt; try { el.__t3d.setNight(nt); } catch (e) {} } try { wideT3d(el); } catch (e) {} });
    if (dressAll.__nt !== nt) { dressAll.__nt = nt; try { Fire.again(); Fire.once(); } catch (e) {} setTimeout(daySky, 60); } }
  /* 3.9: the starry night behind a 3D drawing (sky.js): behind the tripod on Home and the medallions of the Guide, Settings, Mentes and
     Concordia, by night only */
  var DAYSKY = [];
  function sky(host, kind, seed) {
    /* 3.15: each head is Vesta's pool made Phaistos's own (pool.js): still water filling the card behind the words, the sky, the real outline
       of the land from the palace, and the page's instrument standing in the water or mirrored in it (her words, 1 December 2026: "I want
       full and absolute parity with Ingenium's pages"; of the preview: "Everything else looks great, commit and push it to the app please") */
    if (host && W.PhxPool && W.PhxPool.head) { if (host.querySelector(":scope > .phx-pool")) return; try { var hd = W.PhxPool.head(host, kind); if (hd) Fire.addSky(hd); } catch (e) {} return; }
    if (!host || !W.PhxSky || host.querySelector(":scope > .phx-sky")) return;
    try { Fire.addSky(W.PhxSky.make(host, kind, seed)); } catch (e) {}
    /* 3.11: every header's land by day too (sky.js makeDay): a still picture, laid again only when its card changes size (her words,
       1 December 2026: "give the other 3D headers their own 3D landscape designs to match the Home page") */
    if (W.PhxSky.makeDay) try { var dk = W.PhxSky.makeDay(host, kind); DAYSKY.push(dk); setTimeout(daySky, 60); } catch (e) {}
  }
  function daySky() { if (D.body.getAttribute("data-theme") === "night") return; DAYSKY.forEach(function (d) { try { d.draw(); } catch (e) {} }); }
  /* ---------- the tripod's fire: a real flame, drawn by the graphics chip as it burns (rising turbulence, a licking tip, a white-hot heart);
     it stands behind the bowl's rim, so the bowl holds it; deep orange at its edge, never red, so it never turns violet where it meets a pale
     blue; still under Minimal motion; where the chip cannot draw it, the drawn flame of the logo flickers in its place ---------- */
  var Fire = (function () {
    var VS = "attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
    var FS = "precision mediump float;uniform vec2 R;uniform float T;uniform float B;" +
      "float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}" +
      "float n(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),u.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),u.x),u.y);}" +
      "float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n(p);p*=2.03;a*=.5;}return v;}" +
      "float tongue(vec2 p,float t,float s){float d=fbm(vec2(p.x*2.2+s,p.y*2.6-t));float d2=fbm(vec2(p.x*4.1+3.1+s,p.y*4.6-t*1.8));" +
      "float w=mix(.7,.05,pow(clamp(p.y,0.,1.),.8));float x=p.x+(d-.5)*.62*p.y+(d2-.5)*.16;" +
      "float body=1.-smoothstep(w*.45,w,abs(x));float top=1.-smoothstep(.48+d*.46,1.,p.y);return body*top*(.7+.6*d2);}" +
      /* 3.7: B, the flare when she presses the tripod: the flame stands taller, burns brighter and quicker, its light spreads */
      "void main(){vec2 uv=gl_FragCoord.xy/R;vec2 p=vec2((uv.x-.5)*2.,uv.y/(1.+.42*B));float t=T*(1.55+.9*B);" +
      "float base=smoothstep(0.,.06,p.y);" +
      /* the flame: a main tongue and a second, smaller one that leans and dances beside it */
      "float f=tongue(p,t,0.)*base;float f2=tongue(vec2((p.x-.16*sin(T*1.3))*1.35,p.y*1.25),t*1.2,7.)*base*.8;f=max(f,f2);" +
      /* its white-hot heart, low in the flame */
      "float core=(1.-smoothstep(.05,.42,abs(p.x+(fbm(vec2(p.y*3.,t))-.5)*.2)))*(1.-smoothstep(.1,.6,p.y))*base;" +
      /* sparks rising from it, now and then */
      "float sp=0.;for(int i=0;i<4;i++){float fi=float(i);float k=fract(T*.35+h(vec2(fi,3.7)));vec2 c=vec2((h(vec2(fi,1.1))-.5)*.5+.08*sin(T*2.+fi*2.),.35+k*.7);" +
      "sp+=(1.-k)*smoothstep(.035,0.,length((p-c)*vec2(1.,.7)));}" +
      /* the colour: deep orange at the edge, gold inside, near white at the heart (no red: no violet where it meets a pale blue) */
      "vec3 c=mix(vec3(1.,.55,.14),vec3(1.,.8,.32),smoothstep(.1,.5,f));c=mix(c,vec3(1.,.97,.86),clamp(core*1.3,0.,1.));" +
      "float fa=clamp((f*1.75+core*.4)*(1.+.5*B),0.,1.);" +
      /* the light it gives: a soft warm glow round it */
      "float g=exp(-length(vec2(p.x*1.5,(p.y-.32)*1.15))*3.4)*(.2+.22*B);vec3 gc=vec3(1.,.72,.32);" +
      "float sa=clamp(sp,0.,1.);vec3 sc=vec3(1.,.86,.5);" +
      "vec3 rgb=c*fa+gc*g*(1.-fa);float a=fa+g*(1.-fa);rgb=rgb*(1.-sa)+sc*sa;a=max(a,sa);" +
      "gl_FragColor=vec4(rgb,a);}";
    var live = [], raf = 0, t0 = Date.now();
    function still() { try { return W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) { return false; } }
    function gl(cv) {
      var g = null; try { g = cv.getContext("webgl", { premultipliedAlpha: true, alpha: true, antialias: true }) || cv.getContext("experimental-webgl"); } catch (e) {} if (!g) return null;
      function sh(type, src) { var s = g.createShader(type); g.shaderSource(s, src); g.compileShader(s); return g.getShaderParameter(s, g.COMPILE_STATUS) ? s : null; }
      var v = sh(g.VERTEX_SHADER, VS), f = sh(g.FRAGMENT_SHADER, FS); if (!v || !f) return null;
      var pr = g.createProgram(); g.attachShader(pr, v); g.attachShader(pr, f); g.linkProgram(pr); if (!g.getProgramParameter(pr, g.LINK_STATUS)) return null;
      g.useProgram(pr); var b = g.createBuffer(); g.bindBuffer(g.ARRAY_BUFFER, b); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), g.STATIC_DRAW);
      var loc = g.getAttribLocation(pr, "a"); g.enableVertexAttribArray(loc); g.vertexAttribPointer(loc, 2, g.FLOAT, false, 0, 0);
      return { g: g, R: g.getUniformLocation(pr, "R"), T: g.getUniformLocation(pr, "T"), B: g.getUniformLocation(pr, "B") };
    }
    function draw(x, t) {
      if (x.sky) { x.sky.draw(t); return; }   /* 3.9: the night sky behind a drawing (sky.js), at its own gentler pace */
      if (x.t3d) { x.t3d.render(t); var hh = x.host || (x.host = x.cv.closest(".phx-gold")), fk = flick(t).toFixed(3); if (hh) hh.style.setProperty("--phx-flick", fk);
        var pq = x.card || (x.card = x.cv.closest(".phx-plaque")); if (pq) pq.style.setProperty("--phx-flick", fk); return; }
      var cv = x.cv, r = cv.getBoundingClientRect(), dpr = Math.min(1.5, W.devicePixelRatio || 1), w = Math.max(8, Math.round(r.width * dpr)), h = Math.max(8, Math.round(r.height * dpr));
      if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; }
      var g = x.ctx.g; g.viewport(0, 0, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT); g.uniform2f(x.ctx.R, w, h); g.uniform1f(x.ctx.T, t); g.uniform1f(x.ctx.B, boost()); g.drawArrays(g.TRIANGLE_STRIP, 0, 4);
      /* the light it gives the gold round it, flickering with it (a few slow and quick waves, never steady) */
      var host = x.host || (x.host = cv.closest(".phx-gold")); if (host) host.style.setProperty("--phx-flick", flick(t).toFixed(3));
    }
    /* 3.7 (heat): the fire rests. It drew about thirty frames a second for as long as the app was open, out of sight or not, with no one
       there; now it burns at 24 frames a second while she is at the app, holds still after 40 seconds without a touch, a key or the
       pointer (3.22; before, it burned on at 8), and draws nothing while the window is hidden or not the one in front, or no fire is in
       view; the first touch wakes it. It is drawn at the screen's own sharpness only up to 1.5. */
    /* 3.22 (heat, at its root): the fire no longer sets and clears the app's rest mark (html.phx-rest; the rest below keeps it, after 40
       seconds without a touch or with the window away). It set the mark whenever no fire was in view and cleared it at each touch, so on
       every page but Home each movement of the pointer changed the page's root twice, and the whole page worked out its styles again each
       time. And a fire out of view is looked for by one look at a time: before, each touch on such a page began a new look that went on
       every 1.5 seconds for ever, so their number grew all day as she worked. None is made while the app rests (the first touch looks) */
    var last = 0, touched = Date.now(), IDLE = 40000, flareAt = 0, look = 0;
    function boost() { var a = (Date.now() - flareAt) / 1000; return a < 0 || a > 2.2 ? 0 : (a < .18 ? a / .18 : Math.exp(-(a - .18) * 2.1)); }
    function flick(t) { return Math.max(.35, Math.min(1, .72 + .12 * Math.sin(t * 6.1) + .08 * Math.sin(t * 13.7 + 1.3) + .06 * Math.sin(t * 23.3 + .4) + .35 * boost())); }
    function flare() { flareAt = Date.now(); live.forEach(function (x) { if (x.t3d) try { x.t3d.flare((flareAt - t0) / 1000); } catch (e) {} }); wake(); }
    function front() { try { return !D.hidden && (typeof D.hasFocus !== "function" || D.hasFocus()); } catch (e) { return true; } }
    /* a head on the screen: some part of its canvas inside the window */
    function inView(cv) { try { var r = cv.getBoundingClientRect(); return r.width > 0 && r.bottom > 0 && r.right > 0 && r.top < (W.innerHeight || 1e5) && r.left < (W.innerWidth || 1e5); } catch (e) { return true; } }
    function wake() { touched = Date.now(); if (!raf && live.length) ask(); }
    /* 3.74 (heat): a head under a cover that fills the window cannot be seen, so it is not drawn: the loading screen while it is wholly up,
       and the door where a person chooses their name. Until 3.73 the Home page's heads (the sky, the water, the tripod and its fire) drew
       24 frames a second behind the door for as long as it stood open, and behind the loading screen while the page was still being read.
       The heads still never rest while they can be seen (3.36, below) */
    function fills(el) {
      if (!el || el.hidden) return false; var r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      return r.left <= 0 && r.top <= 0 && r.right >= (W.innerWidth || 0) - 1 && r.bottom >= (W.innerHeight || 0) - 1 && cs.visibility !== "hidden" && +cs.opacity >= 1;
    }
    function covered() {
      try {
        var b = D.getElementById("ing-boot"); if (b && !b.classList.contains("ib-done") && !b.classList.contains("ib-gone") && fills(b)) return true;
        if (D.body && D.body.classList.contains("intro-open") && fills(D.getElementById("introDoor"))) return true;
      } catch (e) {}
      return false;
    }
    /* 3.38 (her words, 9 December 2026: "The home page header card is motionless and does not look 3D AT ALL. THE PICTURE DOES NOT MOVE";
       her Mac's About said: "The fire's loop: not started yet"). This loop asked for its first frame, that frame never came, and every
       later ask was skipped while it waited for it (raf stayed set), so the water, the sky, the tripod and the fire were each drawn once
       and held. Now every ask goes through ask(), which keeps the time it asked: a frame that has not come within a second while the
       window is shown is asked for again, and after two such the loop is given its frames by a timer (at its own 24 a second) until the
       screen answers again (it is asked every five seconds). About says which (state) */
    var askedAt = 0, missed = 0, missRun = 0, byTimer = false, tmr = 0, probe = 0;
    function ask() {
      if (raf) return; askedAt = Date.now();
      if (byTimer) { raf = -1; tmr = setTimeout(function () { tmr = 0; if (raf === -1) { raf = 0; loop(); } }, 41);
        if (Date.now() - probe > 5000) { probe = Date.now(); try { requestAnimationFrame(function () { byTimer = false; missRun = 0; }); } catch (e) {} } return; }
      raf = requestAnimationFrame(function () { missRun = 0; loop(); });
    }
    /* a look that itself came late found the page busy, not the screen silent: it waits for the next look */
    var lookedAt = Date.now();
    /* 3.83: this look keeps its own clock while the app rests (the gate before the page's scripts holds the others): the heads go on
       while they are seen, at rest too, and a screen that stops giving frames is found at once */
    (W.IngGate ? W.IngGate.every : setInterval)(function () {
      var n = Date.now(), lag = n - lookedAt - 1000; lookedAt = n;
      if (!raf || D.hidden || n - askedAt < 1000 || lag > 300) return;
      missed++; if (++missRun >= 2) byTimer = true;
      if (raf === -1) { clearTimeout(tmr); tmr = 0; } else { try { cancelAnimationFrame(raf); } catch (e) {} }
      raf = 0; ask();
    }, 1000);
    ["pointerdown", "pointermove", "keydown", "wheel", "touchstart", "focus"].forEach(function (ev) { W.addEventListener(ev, wake, { passive: true, capture: true }); });
    D.addEventListener("visibilitychange", function () { if (!D.hidden) wake(); });
    function loop() {
      raf = 0; var now = Date.now();
      live = live.filter(function (x) { return x && x.cv && x.cv.isConnected; });
      if (!live.length) { why = "nothing to draw"; return; }
      /* 3.36: the heads never rest (her answer, 9 December 2026: "Never rest"): a head is drawn for as long as it can be seen, untouched or
         not; nothing is drawn while the window is hidden or no head is on the screen (scrolled away, or on another page) */
      var seen = live.some(function (x) { return x.ctx && x.cv.offsetParent && inView(x.cv); });
      /* 3.16: a head shown again whose one canvas has gone to another head is drawn again (pool.js needs()) */
      if (still()) { why = "still (Reduce motion or Minimal motion): each drawing drawn once"; live.forEach(function (x) { if (x.ctx && x.cv.offsetParent && (!x.stillDrawn || (x.sky && x.sky.needs && x.sky.needs()))) { x.stillDrawn = 1; try { draw(x, 1.3); } catch (e) {} } }); return; }
      /* 3.74: under a cover (covered, above) each head is drawn once, so that it stands ready when the cover goes, and then not again until
         it goes: the loop looks four times a second (a few lookups, no drawing) and draws again at once when it has gone */
      if (seen && !D.hidden && covered()) { why = "covered: the loading screen or the door fills the window";
        var tc = (now - t0) / 1000;
        live.forEach(function (x) { if (x.ctx && !x.coverDrawn && x.cv.offsetParent && inView(x.cv)) { x.coverDrawn = 1; try { draw(x, tc); } catch (e) {} } });
        if (!look) look = setTimeout(function () { look = 0; if (!raf) ask(); }, 250);
        return;
      }
      if (D.hidden || !seen) { why = !seen ? "nothing in view" : "waiting: the window is hidden";
        /* hidden, behind another window, or no fire in view: nothing is drawn; a fire out of view is looked for again now and then (one
           look at a time; at rest, none: the first touch looks) */
        if (!seen && !D.hidden && !look) look = setTimeout(function () { look = 0; if (!raf) ask(); }, 1500);
        return;
      }
      /* 3.7: while she is at the app it burns at 24 frames a second. 3.22 (heat, at its root): after 40 seconds without a touch it no
         longer burns on at 8 frames a second, which kept the drawing busy for as long as the window stayed in front (measured here, in a
         browser that draws on the processor, about two fifths of a core on the Home page with nothing touched). It holds its last frame,
         as Phaistos's other moving parts rest, the starry night and the tripod with it, and the first touch, key or pointer movement wakes
         it where it was (wake) */
      /* and it rests the moment the app's rest rule does (IngStill, carried from Ingenium: 30 seconds without a touch on a computer, 12 on a
         phone or tablet, or the window not in use), so a phone is spared sooner; the first touch wakes both */
      /* 3.36: no rest after 40 seconds untouched any more, nor with the app's rest rule (IngStill): she asked that the heads never rest. They
         burn at 24 frames a second (under her ceiling of 30), each only while on the screen */
      if (now - last >= 41) { last = now; why = "drawing"; var t = (now - t0) / 1000;
        live.forEach(function (x) { if (x.ctx && x.cv.offsetParent && inView(x.cv)) try { draw(x, t); } catch (e) {} }); }
      ask();
    }
    function make() {
      var wrap = D.createElement("span"); wrap.className = "phx-fire"; var cv = D.createElement("canvas"); wrap.appendChild(cv);
      var ctx = gl(cv);
      if (!ctx) { wrap.innerHTML = GOLD.flame || ""; wrap.classList.add("phx-fire-drawn"); return wrap; }
      live.push({ cv: cv, ctx: ctx }); if (!raf) ask(); return wrap;
    }
    function drop(wrap) { var cv = wrap.querySelector("canvas"); live = live.filter(function (x) { return x.cv !== cv; }); try { var c = cv && cv.getContext("webgl"); var e = c && c.getExtension("WEBGL_lose_context"); if (e) e.loseContext(); } catch (e) {} wrap.remove(); }
    /* 3.8: the Golden Tripod in 3D (tripod3d.js) burns in the same loop, at the same pace, resting as the fire rests */
    function add3d(cv, t3d) { live.push({ cv: cv, ctx: true, t3d: t3d }); if (!raf) ask(); }
    /* 3.9: the starry night (sky.js) is drawn in the same loop: only while it can be seen (by night, on the page in view), resting as the
       fire rests; under Minimal motion it is drawn once, still, and again when the window's size or the night changes */
    function addSky(sk) { live.push({ cv: sk.cv, ctx: true, sky: sk }); if (!raf) ask(); }
    function again() { live.forEach(function (x) { x.stillDrawn = 0; }); wake(); }
    /* 3.31: one picture of every drawing in view, now, whatever the loop is doing. Her picture of 8 December showed the day's water behind
       the night's words: when day turned to night (or the palette changed, or a page was shown) while the loop rested, the heads kept the
       other mode's last picture until the first touch. Now they follow at once (one picture each; the rest rule is kept) */
    var onceRaf = 0, why = "";
    function once() { if (onceRaf) return; onceRaf = requestAnimationFrame(function () { onceRaf = 0; var st = still(), t = st ? 1.3 : (Date.now() - t0) / 1000;
      live = live.filter(function (x) { return x.cv.isConnected; });
      live.forEach(function (x) { if (x.ctx && x.cv.offsetParent) { if (st) x.stillDrawn = 1; try { draw(x, t); } catch (e) {} } }); }); }
    W.addEventListener("resize", again);
    W.addEventListener("resize", function () { [].forEach.call(D.querySelectorAll(".phx-t3d"), function (el) { el.__wide = "x"; try { wideT3d(el); } catch (e) {} }); setTimeout(daySky, 80); });
    return { make: make, drop: drop, flare: flare, add3d: add3d, addSky: addSky, again: again, once: once, state: function () { var s = why || (raf ? "asked for its first frame, which has not come yet" : "");
      if (s && byTimer) s += " (its frames given by a timer: the screen stopped giving them)";
      if (s && missed) s += " (a frame that never came was asked for again " + missed + (missed === 1 ? " time)" : " times)"); return s; } };
  })();
  /* 3.7 (heat): the whole app rests after 40 seconds without a touch, a key or the pointer, and while its window is hidden or not the one
     in front: Phaistos's own moving parts (the logo's sway and passing light, the medallions, the fire) wait, still, and the first touch
     wakes them (html.phx-rest, design.css). A reply being written goes on as it is. */
  (function () {
    var t = Date.now(), H = D.documentElement;
    /* 3.22 (heat): the mark is set or cleared only when it changes (a class added that is there already, or taken away that is not, is
       still a change to every watcher of the page; this ran at each movement of the pointer) */
    function on() { t = Date.now(); if (H.classList.contains("phx-rest")) H.classList.remove("phx-rest"); }
    ["pointerdown", "pointermove", "keydown", "wheel", "touchstart", "focus", "click"].forEach(function (ev) { W.addEventListener(ev, on, { passive: true, capture: true }); });
    /* 3.76: a click wakes the app as a touch does, in this rest and in the rest of the page Phaistos is made from (body.ing-rest), which
       holds every moving part where it stands. A click that comes alone, with no touch, key or movement of the pointer before it, opened its
       page while the page's own entrance (a fade from nothing) was held at its first frame, so the page stayed blank until the pointer moved.
       The waking runs before the click reaches its key (capture), so the page that opens enters as it should. */
    W.addEventListener("click", function () { try { if (W.IngStill && W.IngStill.on()) W.IngStill.touched(); } catch (e) {} }, { passive: true, capture: true });
    setInterval(function () {
      var away = D.hidden || (typeof D.hasFocus === "function" && !D.hasFocus());
      /* 3.83 (heat): and as soon as the whole page rests (IngStill: 30 seconds without a touch on a computer, 12 on a phone or tablet) */
      var rests = false; try { rests = !!(W.IngStill && W.IngStill.on()); } catch (e) {}
      if ((away || rests || Date.now() - t > 40000) && !H.classList.contains("phx-rest")) H.classList.add("phx-rest");
    }, 2000);
  })();
  /* at rest, now and then, the light passes over the logo where it can be seen */
  setInterval(function () {
    if (still() || D.hidden || D.documentElement.classList.contains("phx-rest") || (W.IngStill && W.IngStill.on())) return;  /* 3.7: and not while the app rests (3.22: by either rest) */
    [].forEach.call(D.querySelectorAll(".phx-gold-logo"), function (el) { if (el.offsetParent && !el.classList.contains("phx-hov") && Math.random() < .55) shine(el); });
  }, 7000);
  function brand() {
    var b = D.querySelector(".topbar .brand");
    if (b && !b.querySelector(".ph-brand")) {
      var s = D.createElement("span"); s.className = "ph-brand"; s.appendChild(goldLogo(28, "Phaistos", "span")); s.insertAdjacentHTML("beforeend", '<span class="phx-brandname">Phaistos</span>'); b.appendChild(s);
      b.title = "Phaistos"; b.setAttribute("aria-label", "Phaistos: open the welcome");
    }
    var seal = D.getElementById("introSeal");
    if (seal && !seal.querySelector(".phx-gold")) { [].forEach.call(seal.children, function (c) { c.style.display = "none"; }); var sw = Math.round(seal.getBoundingClientRect().width) || 96; seal.appendChild(goldLogo(sw, "Phaistos", "span")); }
  }
  /* ---------- the courtyard's head: the logo, the wordmark, the day and the words, kept in step with the sign-in's own ---------- */
  var DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
    MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  /* 3.7: the day in Latin, as the family writes its dates and as Phaistos names its pages (her words: "please rewrite the live English date
     on Phaistos to either Latin or Ancient Greek to match the visuals and identity of the app"): the day of the week, the day of the month
     in Roman numerals and the month in the genitive, Dies Solis · XXIX Novembris; the English date stays under the pointer */
  function roman(n) { var v = [[1000, "M"], [900, "CM"], [500, "D"], [400, "CD"], [100, "C"], [90, "XC"], [50, "L"], [40, "XL"], [10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]], s = ""; v.forEach(function (p) { while (n >= p[0]) { s += p[1]; n -= p[0]; } }); return s; }
  function todayEn() { var d = new Date(); return DAYS[d.getDay()] + ", " + d.getDate() + " " + MONTHS[d.getMonth()]; }
  /* 3.7, her words (30 November 2026): "I want the latin date to be in Roman numerals, not written out": the day, the month and the year in
     Roman numerals, as a date is cut in stone (XXX · XI · MMXXVI) */
  /* 3.17, her words (2 December 2026): "I want both apps to match the same template, I want the latin date written the same way for both apps.
     I want it to be the same format as the latin date from all of my other apps": the day and the year in Roman numerals and the month's
     name in Latin capitals between them, as Inkwell, The Forge and Carpe Diem write it (II · DECEMBRIS · MMXXVI) */
  var LAT_MON = ["IANVARII", "FEBRVARII", "MARTII", "APRILIS", "MAII", "IVNII", "IVLII", "AVGVSTI", "SEPTEMBRIS", "OCTOBRIS", "NOVEMBRIS", "DECEMBRIS"];
  function today() { var d = new Date(); return roman(d.getDate()) + " · " + LAT_MON[d.getMonth()] + " · " + roman(d.getFullYear()); }
  /* 3.16: the browser's head carries Phaistos's own gold Phi, never Ingenium's seal. The head (r428) asked for its logo before Phaistos had lent
     it, and took Ingenium's (her words, 2 December 2026: "Phaistos' web browser has Ingenium's engine logo button next to its title in the
     web browser header"); whatever stands there that is not Phaistos's own is put away and the gold Phi laid in its place */
  function browserMark() {
    var sl = D.querySelector("#page-browser .wb-brand .wb-bseal"); if (!sl) return;
    if (sl.querySelector(".phx-gold-logo") && sl.children.length === 1) return;
    while (sl.firstChild) sl.removeChild(sl.firstChild);
    var nm = D.querySelector("#page-browser .wb-brand .wb-bname"), tip = (nm && nm.title) || "Phaistos's browser: its Home";
    sl.appendChild(goldLogo(34, tip));
  }
  /* 3.31: Custodia's dial carries Phaistos's own gold Phi at its heart, never Ingenium's seal. Her words (8 December 2026): "Custodia should
     not have Ingenium's logo on the dial". The dial (r408) sets Ingenium's own seal in its face, drawn by its code (its ring, star and heart),
     so the pictures make_phaistos.py swaps never reached it; whatever stands there that is not Phaistos's own is put away and the gold Phi
     laid in its place, within the dial's engraved ring (design.css hides anything else there, so the seal never shows, even for a moment) */
  function custodiaMark() {
    var sb = D.querySelector("#page-custodia .cu-sealbox"); if (!sb) return;
    if (sb.querySelector(".phx-gold-logo") && sb.children.length === 1) return;
    while (sb.firstChild) sb.removeChild(sb.firstChild);
    sb.appendChild(goldLogo(Math.round(sb.getBoundingClientRect().width) || 88, "Phaistos"));
  }
  /* 3.65 (23 December 2026): the foot of every page carries the same gold Phi as the top bar and the door. Her words: "The gold colour of
     the Phaistos title and the logo looks different at the footer of Phaistos' pages, please fix that." Found: the colophon (modules/r189.js)
     draws its seal on a canvas from the older gold picture (logo_1024), in one gold whatever the metal chosen in Display, and the same by
     Day and by Night, while the top bar and the door show the cast Phi (renders/phi), in the chosen metal, with its own drawing by Night.
     The canvas is put away (design.css hides it, so the older picture never shows, even for a moment) and the cast Phi laid in its place;
     dressAll dresses it again as the theme or the metal turns, so it follows Auto at once. The name under it takes the door's polished
     gold (design.css, 3.65), as one sharp face with nothing under it (the second copy of the word that once lay under it doubled every edge) */
  function colophonMark() {
    var f = D.getElementById("ingColophon"); if (!f) return;
    var cv = f.querySelector(":scope > .icol-seal"); if (!cv) return;
    var have = f.querySelector(":scope > .phx-col-phi"); if (have && have.nextElementSibling === cv) return;
    if (have) have.remove();
    var g = goldLogo(46, "Phaistos", "span"); g.classList.add("phx-col-phi"); g.setAttribute("aria-hidden", "true"); f.insertBefore(g, cv);
  }
  /* 3.56: PHAISTOS on the door, cast in the Phi's gold and alive (design.css, 3.56): each letter its face, the metal's thickness under it
     and its place in the hop; the shadow of the whole word on the door; the Phi's own shadow beneath it. Pressed, the letters hop one
     after another and the Phi bows; the Phi pressed, the letters ripple. Never a <button>: a page's own rules paint every button.
     3.64 (22 December 2026): no light runs along the letters any more, at rest or under the pointer (her words: "I also want you to
     remove the weird flash that goes across the apps title"), so the word no longer carries the class that started it */
  function wordmark(mk, phi) {
    var w = D.createElement("span"); w.className = "phx-wl"; w.setAttribute("role", "button"); w.setAttribute("tabindex", "0");
    w.setAttribute("aria-label", "Phaistos. Press it for fun.");
    var t = D.createElement("span"); t.className = "phx-wl-tilt"; t.setAttribute("aria-hidden", "true");
    var cast = D.createElement("span"); cast.className = "phx-wl-cast"; cast.textContent = "PHAISTOS"; t.appendChild(cast);
    var row = D.createElement("span"); row.className = "phx-wl-row";
    "PHAISTOS".split("").forEach(function (ch, i) {
      var l = D.createElement("i"); l.className = "phx-wl-l"; l.style.setProperty("--i", i);
      var s = D.createElement("b"); s.className = "phx-wl-s"; s.textContent = ch;
      var f = D.createElement("b"); f.className = "phx-wl-f"; f.textContent = ch;
      l.appendChild(s); l.appendChild(f); row.appendChild(l);
    });
    t.appendChild(row); w.appendChild(t);
    function play(cls, ms) { if (still()) return; w.classList.remove(cls); void w.offsetWidth; w.classList.add(cls); clearTimeout(w["__" + cls]);
      w["__" + cls] = setTimeout(function () { w.classList.remove(cls); }, ms); }
    function bow() { if (!phi || still()) return; phi.classList.remove("phx-fx-bow"); void phi.offsetWidth; phi.classList.add("phx-fx-bow");
      clearTimeout(phi.__wb); phi.__wb = setTimeout(function () { phi.classList.remove("phx-fx-bow"); }, 1000); }
    function press() { play("phx-wl-hop", 1300); bow(); try { if (W.IngSound && typeof W.IngSound.play === "function") W.IngSound.play("keys"); } catch (e) {} }
    w.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") w.classList.add("phx-wl-hov"); });
    w.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse" || still()) return; var r = w.getBoundingClientRect(); if (!r.width) return;
      w.style.setProperty("--ry", (((e.clientX - r.left) / r.width - .5) * 14).toFixed(1) + "deg");
      w.style.setProperty("--rx", (-((e.clientY - r.top) / r.height - .5) * 18).toFixed(1) + "deg");
    });
    w.addEventListener("pointerleave", function () { w.classList.remove("phx-wl-hov", "phx-wl-down"); w.style.setProperty("--rx", "0deg"); w.style.setProperty("--ry", "0deg"); });
    w.addEventListener("pointerdown", function () { w.classList.add("phx-wl-down"); });
    w.addEventListener("pointerup", function () { if (!w.classList.contains("phx-wl-down")) return; w.classList.remove("phx-wl-down"); press(); });
    w.addEventListener("pointercancel", function () { w.classList.remove("phx-wl-down", "phx-wl-hov"); });
    w.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); press(); } });
    if (phi) {
      var ripple = function () { setTimeout(function () { play("phx-wl-ripple", 1100); }, 120); };
      phi.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") mk.classList.add("phx-phi-hov"); });
      phi.addEventListener("pointerleave", function () { mk.classList.remove("phx-phi-hov", "phx-phi-down"); });
      phi.addEventListener("pointerdown", function () { mk.classList.add("phx-phi-down"); });
      phi.addEventListener("pointerup", function () { mk.classList.remove("phx-phi-down"); ripple(); });
      phi.addEventListener("pointercancel", function () { mk.classList.remove("phx-phi-down", "phx-phi-hov"); });
      phi.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") ripple(); });
    }
    /* as the door opens, the Phi and then the letters rise into place */
    if (!still()) { mk.classList.add("phx-wl-rising"); w.classList.add("phx-wl-rise");
      setTimeout(function () { mk.classList.remove("phx-wl-rising"); w.classList.remove("phx-wl-rise"); }, 2000); }
    return w;
  }
  function court() {
    var st = D.getElementById("sioStage"); if (!st) return;
    var head = st.querySelector(".sio-head"); if (!head) return;
    var mk = head.querySelector(".phx-mark");
    if (!mk) {
      mk = D.createElement("div"); mk.className = "phx-mark";
      var key = goldLogo(96, "Phaistos. Press it for fun.");
      mk.appendChild(key);
      /* 3.56: the name cast in the Phi's gold and alive (wordmark, above), the Phi's own shadow on the door beneath it */
      var pc = D.createElement("i"); pc.className = "phx-wl-phicast"; pc.setAttribute("aria-hidden", "true"); mk.appendChild(pc);
      mk.appendChild(wordmark(mk, key));
      var dy = D.createElement("div"); dy.className = "phx-day"; var h = D.createElement("h1"); h.className = "phx-hello"; var p = D.createElement("p"); p.className = "phx-sub";
      head.insertBefore(mk, head.firstChild); head.appendChild(dy); head.appendChild(h); head.appendChild(p);
    }
    var set = function (sel, t) { var e = head.querySelector(sel); if (e && e.textContent !== t) e.textContent = t; };
    set(".phx-day", today());
    set(".phx-hello", say((head.querySelector(".sio-hello") || {}).textContent || ""));
    set(".phx-sub", say((head.querySelector(".sio-sub") || {}).textContent || ""));
    /* the portraits stand under the words, wherever the words end */
    try { var hb = Math.round(head.getBoundingClientRect().bottom); if (hb > 0 && st.__hb !== hb) { st.__hb = hb; st.style.setProperty("--phx-hb", hb + "px"); } } catch (e) {}
  }
  /* ---------- Phaistos's own pages: Home, and a plaque with its emblem at the head of each ---------- */
  function setText(root, sel, t) { var e = root.querySelector(sel); if (e && e.textContent !== t) e.textContent = t; }
  function go(page) { var b = D.querySelector('.dock .nav-btn[data-page="' + page + '"]'); if (b) b.click(); }
  function greet() { var h = new Date().getHours(); return h < 12 ? "Good morning" : h < 18 ? "Good afternoon" : "Good evening"; }
  function art(host, k, size) {
    if (!host || host.querySelector(":scope > .phx-pl-art")) return;
    var a = D.createElement("div"); a.className = "phx-pl-art"; a.appendChild(emblem(k, size || 132)); host.appendChild(a);
  }
  function eyebrow(words, t) { if (!words || words.querySelector(":scope > .phx-eyebrow")) return; var e = D.createElement("div"); e.className = "phx-eyebrow"; e.textContent = t; words.insertBefore(e, words.firstChild); }
  /* ---------- 3.9: Home, the Atrium, with the Hearth's tripod (her choice of the previews, 30 November 2026: "I prefer the 3D tripod Hearth
     design but I want the 3D header card design and page design of the Atrium option. The only thing that I want for is for the "Write,
     Explain, Code and Plan" buttons to be popped out 3D animated, I don't want any flat surfaces on the Phaistos app display"): the welcome
     card holds the date, the greeting and a message box that starts a conversation from Home; the Golden Tripod burns at its right, large,
     its firelight warming the card; below, where you left off (the latest conversations) and your minds (the models kept, the one in use),
     then the four rooms as raised keys numbered in small Greek numerals. Everything raised: no flat surface. ---------- */
  var GREEK = ["Α′", "Β′", "Γ′", "Δ′"];
  var STARTS = [["Write", "Help me write "], ["Explain", "Explain to me "], ["Code", "Help me with this code: "], ["Plan", "Help me plan "]];
  function chatsNow() {
    var L = []; try { L = (W.state && W.state.chats) || []; } catch (e) {}
    function when(c) { var t = 0; (c.messages || []).forEach(function (m) { var x = m && (m.done || m.at || 0); if (x > t) t = x; }); return t || c.at || 0; }
    return L.filter(function (c) { return c && (c.messages || []).some(function (m) { return m && (m.role === "me" || m.role === "bot") && (m.text || m.content); }); })
      .map(function (c) { return { c: c, t: when(c) }; }).sort(function (x, y) { return y.t - x.t; }).slice(0, 3);
  }
  function whenWords(t) {
    if (!t) return ""; var d = new Date(t), n = new Date(), day = 864e5, d0 = new Date(n.getFullYear(), n.getMonth(), n.getDate()).getTime();
    var hm = d.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
    if (t >= d0) return "Today, " + hm; if (t >= d0 - day) return "Yesterday";
    if (t >= d0 - 6 * day) return d.toLocaleDateString([], { weekday: "long" });
    return d.toLocaleDateString([], { day: "numeric", month: "long" });
  }
  function titleOf(c) {
    var t = String(c.title || "").trim();
    if (!t || /^(new (conversation|chat)|untitled)$/i.test(t)) { var m = (c.messages || []).filter(function (x) { return x && x.role === "me"; })[0]; t = m ? String(m.text || m.content || "") : "A conversation"; }
    t = t.replace(/\s+/g, " "); return t.length > 60 ? t.slice(0, 58) + "…" : t;
  }
  function openConv(c) {
    try { var cs = typeof W.ccState === "function" ? W.ccState() : null; if (cs) { if (c.kind === "code") cs.activeCode = c.id; else cs.activeChat = c.id; } } catch (e) {}
    try { W.state.activeChat = c.id; if (typeof W.saveState === "function") W.saveState(); } catch (e) {}
    try { go(c.kind === "code" ? "code" : "chat"); } catch (e) {} try { if (typeof W.renderChat === "function") W.renderChat(); } catch (e) {}
  }
  function mindsNow() {
    var L = []; try { L = (W.state && W.state.models) || []; } catch (e) {}
    var act = (W.state && W.state.activeModelId) || null;
    L = L.filter(function (m) { return m && m.id; });
    L.sort(function (a, b) { return (b.id === act) - (a.id === act); });
    return { list: L.slice(0, 3), act: act };
  }
  function row(dot, words, when, onPress, label, kind) {
    var li = D.createElement("li"), k = D.createElement("button"); k.type = "button"; k.className = "phx-row";
    k.innerHTML = '<i class="phx-sw" aria-hidden="true"></i><span class="phx-row-t"></span><small></small>';
    k.querySelector(".phx-sw").style.background = dot; k.querySelector(".phx-sw").setAttribute("data-k", kind || "");   /* 3.51: the dot's kind, for Blush's own colours (design.css) */
    k.querySelector(".phx-row-t").textContent = words; k.querySelector("small").textContent = when || "";
    k.setAttribute("aria-label", label || (words + (when ? ", " + when : ""))); k.addEventListener("click", onPress); li.appendChild(k); return li;
  }
  function emptyRow(words, key, to) {
    var li = D.createElement("li"); li.className = "phx-empty";
    li.innerHTML = '<span></span><button type="button" class="btn phx-key"></button>'; li.querySelector("span").textContent = words;
    var b = li.querySelector("button"); b.textContent = key; b.addEventListener("click", function () { go(to); }); return li;
  }
  /* 3.11: each message written on the welcome card starts a conversation of its own in Chat (her words, 1 December 2026: "I want it to open up
     a new conversation in the chat pages inside of Phaistos when I type in a message to send instead of opening the old message thread on the
     chat or code pages ... I want you to make every new typed in message on the Home page's welcome card to start its own thread") */
  function askSend(box) {
    var ta = box.querySelector(".phx-ask-in"), text = (ta.value || "").trim(); if (!text) { ta.focus(); return; }
    var ci = D.getElementById("chatInput"); if (!ci) return;
    try {
      var st = W.state, c = { id: "c" + Date.now().toString(36) + Math.random().toString(36).slice(2, 4), title: "New conversation", messages: [] };
      st.chats = st.chats || []; st.chats.push(c); st.activeChat = c.id;
      try { if (typeof W.ccState === "function") { var cs = W.ccState(); cs.activeChat = c.id; if (cs.mode) cs.mode = "chat"; } } catch (e) {}
      try { W.saveState(); } catch (e) {}
    } catch (e) {}
    try { go("chat"); } catch (e) {}
    try { if (typeof W.renderChat === "function") W.renderChat(); } catch (e) {}
    ci.value = text; try { ci.dispatchEvent(new Event("input", { bubbles: true })); } catch (e) {}
    ta.value = ""; box.querySelector(".phx-ask").classList.remove("phx-has");
    setTimeout(function () { try { if (typeof W.sendChat === "function") W.sendChat(); else { var sb = D.getElementById("chatSend"); if (sb) sb.click(); } } catch (e) {} }, 180);
  }
  function home() {
    var pg = D.getElementById("page-home"), hx = D.getElementById("hx"); if (!pg || !hx) return;
    var box = pg.querySelector(".phx-home");
    if (!box) {
      box = D.createElement("section"); box.className = "phx-home phx-atrium";
      box.innerHTML = '<div class="phx-plaque phx-hero phx-hearth"><i class="phx-hearth-light" aria-hidden="true"></i><div class="phx-pl-words"><div class="phx-eyebrow"></div><h1 class="phx-title"></h1>' +
        '<div class="phx-ask"><textarea class="phx-ask-in" rows="2" placeholder="What shall we work on?" aria-label="Write to a mind: Enter sends it to Chat"></textarea>' +
        '<div class="phx-ask-bar"><span class="phx-chips"></span><button type="button" class="btn primary phx-ask-send" title="Send it to Chat" aria-label="Send it to Chat">↑</button></div></div>' +
        '<div class="phx-keys"></div></div>' +
        '<div class="phx-pl-art"></div><p class="phx-hint phx-hint-foot">Press the golden tripod, and its fire answers.<span class="phx-hint-city"> Drag to look along Babylon.</span></p></div>' +
        '<div class="phx-cols"><div class="phx-card phx-left"><h2 class="phx-card-t">Where you left off</h2><ul></ul></div><div class="phx-card phx-minds"><h2 class="phx-card-t">Your minds</h2><ul></ul></div></div>' +
        '<div class="phx-rooms" role="list"></div>';
      box.querySelector(".phx-pl-art").appendChild(tripod3d(360) || goldLogo(210, "The Golden Tripod. Press it, and its fire answers.", null, "tripod", true));
      var chips = box.querySelector(".phx-chips"), ta = box.querySelector(".phx-ask-in"), ask = box.querySelector(".phx-ask");
      STARTS.forEach(function (st) {
        var k = D.createElement("button"); k.type = "button"; k.className = "phx-chip"; k.textContent = st[0]; k.setAttribute("aria-label", st[0] + ": start the message with “" + st[1].trim() + "”");
        /* 3.67 (23 December 2026): the words a chip starts the message with are written in the language the app is set to. Her words:
           "there are still large sections of both apps that are still showing up in English when the app is set to another language,
           please fix that". Until 3.66 each chip put its English start into the box in every language. */
        var startOf = function () {
          var en = st[1].trim();
          try { if (W.IngLang && W.IngLang.lang() !== "en" && W.IngLang.has(en)) return W.IngLang.t(en) + " "; } catch (e) {}
          return st[1];
        };
        k.addEventListener("click", function () { var v = ta.value || "", s1 = startOf(); ta.value = (v.indexOf(s1) === 0 || v.indexOf(st[1]) === 0) ? v : s1 + v; ta.focus(); try { ta.setSelectionRange(ta.value.length, ta.value.length); } catch (e) {} ask.classList.add("phx-has");
          k.classList.remove("phx-pop"); void k.offsetWidth; k.classList.add("phx-pop"); });
        chips.appendChild(k);
      });
      ta.addEventListener("input", function () { ask.classList.toggle("phx-has", !!ta.value.trim()); });
      ta.addEventListener("keydown", function (e) { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); askSend(box); } });
      box.querySelector(".phx-ask-send").addEventListener("click", function () { askSend(box); });
      /* 3.62: the usage key in the ask bar, beside the chips (modules/r451.js): how much of the answering service's limit is used, one press
         away. Her words (22 December 2026): "in a small little section drop down panel from the chat textboxes and other locations where it
         makes the most sense." */
      (function usageKey(n) { try { if (W.IngUsage && typeof W.IngUsage.addKey === "function") { W.IngUsage.addKey(box.querySelector(".phx-ask-bar"), box.querySelector(".phx-ask-send")); return; } } catch (e) { return; }
        if (n < 40) setTimeout(function () { usageKey(n + 1); }, 500); })(0);
      /* 3.16: the whole box answers the hand: under the pointer it rises (design.css); pressed, it sinks a little and puts the cursor in the
         box, as a text box does (her words, 2 December 2026: "I want the whole textbox card to be animated upon hover and be clickable") */
      ask.addEventListener("pointerdown", function (e) { if (e.target && e.target.closest && e.target.closest("button")) return; ask.classList.add("phx-ask-down"); });
      ["pointerup", "pointerleave", "pointercancel"].forEach(function (ev) { ask.addEventListener(ev, function () { ask.classList.remove("phx-ask-down"); }); });
      ask.addEventListener("click", function (e) { if ((e.target && e.target.closest && e.target.closest("button")) || e.target === ta) return; try { ta.focus(); } catch (x) {} });
      var rooms = box.querySelector(".phx-rooms");
      TILES.forEach(function (t, i) {
        var b = D.createElement("button"); b.type = "button"; b.className = "phx-room"; b.setAttribute("role", "listitem"); b.setAttribute("data-room", t[0]); b.title = t[2];
        b.appendChild(emblem(t[0], 50));
        /* (3.10: no small letters in the keys' corners; her words, 30 November 2026: "I want the little letters that are on the top right
           corners of the "Chat, Code, Mentes and Concordia" buttons on the Home page to be removed") */
        b.insertAdjacentHTML("beforeend", '<span class="phx-room-name"></span>');
        b.querySelector(".phx-room-name").textContent = t[1]; b.setAttribute("aria-label", t[1] + ": " + t[2]);
        b.addEventListener("click", function () { go(t[0]); }); rooms.appendChild(b);
      });
      /* (3.9: no "On this device" card: her words, "the "On this device" card from the Home page makes no sense there and is just flat and
         motionless, please remove it") */
      hx.parentNode.insertBefore(box, hx);
      sky(box.querySelector(".phx-hero"), "hearth", 11);
    }
    try { var t3el = box.querySelector(".phx-t3d"); if (t3el) wideT3d(t3el); } catch (e) {}
    setTimeout(daySky, 80);
    setText(box, ".phx-eyebrow", today());
    var eb = box.querySelector(".phx-eyebrow"); if (eb && eb.title !== todayEn()) { eb.title = todayEn(); eb.setAttribute("lang", "la"); }
    var hello = say((D.getElementById("hxHello") || {}).textContent || "").trim();
    setText(box, ".phx-title", hello || greet());
    /* the next step is the page's own (it changes as a model is fetched): its keys, mirrored here */
    var nx = hx.querySelector(".hx-next"), keys = box.querySelector(".phx-keys");
    /* 3.35: the short guide is not among them, as on Ingenium's Home. Her words (8 December 2026): "Please match Ingenium's home page remove
       the Short guide button from the home page's header card of Phaistos" (the guide is still in the side bar and in the next step below) */
    var src = nx ? [].filter.call(nx.querySelectorAll("button"), function (b) { return !b.hidden && b.style.display !== "none" && b.id !== "hxGuide" && b.textContent.trim(); }) : [];
    var sig = src.map(function (b) { return b.textContent.trim(); }).join("|");
    if (keys.__sig !== sig) {
      keys.__sig = sig; keys.innerHTML = "";
      src.slice(0, 3).forEach(function (b, i) {
        var k = D.createElement("button"); k.type = "button"; k.className = "phx-key btn" + (i === 0 ? " gold primary" : ""); var full = say(b.textContent.trim());
        k.innerHTML = '<span class="phx-kf"></span><span class="phx-ks" aria-hidden="true"></span>'; k.querySelector(".phx-kf").textContent = full; k.querySelector(".phx-ks").textContent = SHORT[full] || full;
        k.setAttribute("aria-label", full); k.addEventListener("click", function () { b.click(); }); keys.appendChild(k);
      });
    }
    fitKeys(keys);
    /* where you left off, and your minds: drawn again only when they change */
    var cs = chatsNow(), csig = cs.map(function (x) { return x.c.id + ":" + x.t + ":" + titleOf(x.c); }).join("|"), ul = box.querySelector(".phx-left ul");
    if (ul.__sig !== csig) {
      ul.__sig = csig; ul.innerHTML = "";
      if (!cs.length) ul.appendChild(emptyRow("No conversation yet: write one above, or open Chat.", "Start a conversation", "chat"));
      /* 3.74: every dot of this card in gold (the owner's words, 24 December 2026: "I also want the little light blue symbol on the \"Where
         you left off\" card to be made gold"); design.css draws it in the chosen metal's gold in each look, and this is only its first colour */
      cs.forEach(function (x) { ul.appendChild(row("#c9a04a", titleOf(x.c), whenWords(x.t), function () { openConv(x.c); }, "Open " + titleOf(x.c), x.c.kind === "code" ? "code" : "chat")); });
    }
    var mn = mindsNow(), live = !!(D.getElementById("enginePill") && D.getElementById("enginePill").classList.contains("live"));
    var msig = mn.list.map(function (m) { return m.id + (m.id === mn.act ? "*" : "") + (m.fileState || ""); }).join("|") + (live ? "L" : ""), um = box.querySelector(".phx-minds ul");
    if (um.__sig !== msig) {
      um.__sig = msig; um.innerHTML = "";
      if (!mn.list.length) um.appendChild(emptyRow("No mind yet: bring one onto this device.", "Bring in a mind", "models"));
      mn.list.forEach(function (m) {
        /* 3.74: a mind's own name is kept as customName (as the side bar shows it); without it, the card showed the short code the mind is kept
           under, such as "lineup-minicpm5-2b" */
        var on = m.id === mn.act, name = say(String(m.customName || m.name || m.label || m.title || m.id));
        um.appendChild(row(on ? (live ? "#2ea05a" : "#d08a1e") : "#9fb6cf", name, on ? (live ? "In use" : "Chosen") : (m.fileState === "ready" ? "Ready" : ""), function () { go("models"); }, name + (on ? ", the mind in use" : ""), on ? (live ? "live" : "chosen") : "mind"));
      });
    }
  }
  /* 3.9: Home's keys stay in one row (her words, 30 November 2026: "I really detest the stacked column look for Phaistos' pages"): where the
     row is tight, each key says it in fewer words, then a little smaller; never a second row */
  var SHORT = { "Bring in your first model": "Bring in a model", "Take the guided tour": "Guided tour", "Read the short guide": "Short guide",
    "Start a conversation": "Start a chat", "Bring in another model": "Another model" };
  function fitKeys(keys) {
    if (!keys || !keys.offsetParent) return;
    keys.classList.remove("phx-tight", "phx-tighter");
    if (keys.scrollWidth > keys.clientWidth + 1) keys.classList.add("phx-tight");
    if (keys.scrollWidth > keys.clientWidth + 1) keys.classList.add("phx-tighter");
  }
  /* 3.9: a row of room tabs (Mentes, Settings, the Guide, Concordia) stays one row and slides sideways when it is wider than the page
     (design.css .rm-tabs): its ends fade where more waits, a small raised arrow key there moves it along, and the tab chosen is brought
     into view */
  function slideState(t) {
    var l = t.scrollLeft > 2, r = t.scrollLeft + t.clientWidth < t.scrollWidth - 2, a = t.__phxA;
    if (t.classList.contains("phx-more-l") !== l) t.classList.toggle("phx-more-l", l);
    if (t.classList.contains("phx-more-r") !== r) t.classList.toggle("phx-more-r", r);
    if (!a) return;
    a[0].classList.toggle("phx-on", l); a[1].classList.toggle("phx-on", r);
    /* placed from the tabs' own box, against whatever box holds the keys (on a phone the row itself has none) */
    var op = (l ? a[0] : r ? a[1] : null), ob = op && op.offsetParent; if (!ob) return;
    var tr = t.getBoundingClientRect(), orr = ob.getBoundingClientRect(), top = Math.round(tr.top - orr.top + ob.scrollTop + (tr.height - 30) / 2) + "px";
    a[0].style.left = Math.round(tr.left - orr.left + ob.scrollLeft - 4) + "px"; a[1].style.left = Math.round(tr.right - orr.left + ob.scrollLeft - 26) + "px";
    a[0].style.top = top; a[1].style.top = top;
  }
  function bringIn(t, k) {
    var kr = k.getBoundingClientRect(), tr = t.getBoundingClientRect(), m = 44;
    if (kr.left < tr.left + m) t.scrollLeft -= tr.left + m - kr.left; else if (kr.right > tr.right - m) t.scrollLeft += kr.right - (tr.right - m);
  }
  function slides() {
    [].forEach.call(D.querySelectorAll(".rm-tabs"), function (t) {
      if (!t.offsetParent || !t.parentNode) return;
      if (!t.__phxA) {
        t.__phxA = ["\u2039", "\u203A"].map(function (g, i) {
          var k = D.createElement("button"); k.type = "button"; k.className = "phx-slide " + (i ? "phx-slide-r" : "phx-slide-l"); k.textContent = g; k.tabIndex = -1;
          k.setAttribute("aria-label", i ? "More tabs" : "The first tabs");
          k.addEventListener("click", function () { var d = Math.max(120, t.clientWidth * 0.7) * (i ? 1 : -1); try { t.scrollBy({ left: d, behavior: "smooth" }); } catch (e) { t.scrollLeft += d; } });
          t.parentNode.appendChild(k); return k;
        });
        t.addEventListener("scroll", function () { slideState(t); }, { passive: true });
        t.addEventListener("click", function (e) { var k = e.target && e.target.closest && e.target.closest(".rm-tab"); if (k) bringIn(t, k); });
        var on = t.querySelector('.rm-tab[aria-pressed="true"],.rm-tab[aria-selected="true"],.rm-tab.on,.rm-tab.active'); if (on) bringIn(t, on);
      }
      slideState(t);
    });
  }
  var fitT = 0;
  W.addEventListener("resize", function () { clearTimeout(fitT); fitT = setTimeout(function () { try { slides(); fitKeys(D.querySelector("#page-home .phx-keys")); } catch (e) {} }, 120); });
  function plaque(page, k, brow) {
    var sec = D.getElementById("page-" + page); if (!sec) return;
    var h = sec.querySelector(":scope > .page-title"), l = sec.querySelector(":scope > .lede"), pq = sec.querySelector(":scope > .phx-plaque");
    if (!pq) {
      /* 3.7: the Guide's and Settings's heads stand as tall as every other page's, their medallions as large (236, as Mentes's and
         Concordia's), swaying under the pointer and answering a press as theirs do (her words: "give the Guide and Settings page their own
         3D headers ... consistent with the other pages' 3D headers ... animated and clickable") */
      pq = D.createElement("div"); pq.className = "phx-plaque phx-full";
      pq.innerHTML = '<div class="phx-pl-words"><div class="phx-eyebrow"></div><h1 class="phx-title"></h1><p class="phx-lede"></p></div>';
      art(pq, k, 236); sec.insertBefore(pq, h || sec.firstChild);
      sky(pq, page === "guide" ? "sea" : "ridge", page === "guide" ? 23 : 37);
    }
    setText(pq, ".phx-eyebrow", brow); setText(pq, ".phx-title", h ? h.textContent.trim() : ""); setText(pq, ".phx-lede", l ? say(l.textContent.trim()) : "");
  }
  function hello(page, k) {
    var sec = D.getElementById("page-" + page); if (!sec) return;
    [].forEach.call(sec.querySelectorAll("*"), function (e) {
      if (e.children.length || e.closest(".phx-hello-art,.msg,.cm-editor,textarea")) return;
      var t = (e.textContent || "").trim();
      if (!t || t.length > 3 || /[A-Za-z0-9]/.test(t) && t !== "</>") return;
      var r = e.getBoundingClientRect(); if (!r.width || r.top > 700) return;
      var nx = e.nextElementSibling; if (!nx || !/^Good (morning|afternoon|evening)/.test((nx.textContent || "").trim())) return;
      if (e.style.display !== "none") e.style.display = "none";
      if (!e.previousElementSibling || !e.previousElementSibling.classList.contains("phx-hello-art")) {
        var a = D.createElement("div"); a.className = "phx-hello-art"; a.appendChild(emblem(k, 84)); e.parentNode.insertBefore(a, e);
      }
    });
  }
  function heads() {
    var tm = D.querySelector("#page-models .tr-head"); if (tm) { art(tm, "models", 236); eyebrow(D.querySelector("#page-models .tr-words"), "The Observatory"); sky(tm, "summit", 51); }
    var tb = D.querySelector("#page-blend .bx-head"); if (tb) { art(tb, "blend", 236); eyebrow(D.querySelector("#page-blend .bx-words"), "The Observatory"); sky(tb, "ridge2", 67); }
    [].forEach.call(D.querySelectorAll("#page-blend .bx-steps li *"), function (e) { if (e.children.length) return; var n = ROMAN[(e.textContent || "").trim()]; if (n) e.textContent = n; });
    plaque("guide", "guide", "Learn"); plaque("settings", "settings", "Learn");
    /* (the chat box keeps its own small star: no gold drawing in it, at her word) */
  }
  function welcome() {
    var c = D.querySelector("#introDoor .intro-card"); if (!c) return;
    var l = c.querySelector(".intro-lede"); if (l && LEDE && l.textContent !== LEDE) l.textContent = LEDE;
  }
  /* 3.32, her words (8 December 2026): "I want you to rename the sections for Phaistos' side navigation's bar section as well."
     Then, the same day: "While I like the new Latin names but I think that the new section names should be in English instead of
     Latin to make navigating the app easier." The groups take the English names Ingenium's take: Studio (Chat, Code and the Browser,
     the name this group has in Ingenium; it read Talk), Council (Mentes, Concordia and Opes, as in Ingenium; it read Minds) and Guidance
     (the Guide and Settings; it read Help). The headings that name a group (heads() below) say the same. */
  /* 3.34, her words (8 December 2026): "I want you to rename the "Council" section from Phaistos' side navigation bar ... I also want you to
     make it foldable from view the same way that it is Ingenium and also reorder it to match Ingenium's order as well with Opes moved to
     the top and the others going down by one ... I also want the "Guidance" section renamed and made foldable to match Ingenium." Of the
     names offered she chose The Observatory, for Ingenium's group too (modules/r431.js). The group holds Opes, then Mentes, then
     Concordia, as Ingenium's does; Guidance takes Ingenium's name, Learn. Both fold as Ingenium's groups do (modules/r431.js: a key with its
     chevron, a gold dot for each page folded away, the choice kept, the page in hand never hidden). */
  var MINDS = ["instrumenta", "models", "blend"];
  function groups() {
    var dock = D.querySelector(".dock"); if (!dock) return;
    [].forEach.call(dock.querySelectorAll(".nav-btn[data-page]"), function (b) { var v = KEEP[b.getAttribute("data-page")] ? "" : "none"; if (b.style.display !== v) b.style.display = v; });
    [].forEach.call(dock.querySelectorAll(".grp-label"), function (l) {
      if (l.classList.contains("ing-fold2")) return;
      var t = (l.getAttribute("data-r431") || l.textContent).trim();
      if (t === "Talk") l.textContent = "Studio";
      else if (t === "Help" || t === "Guidance") { l.textContent = "Learn"; l.setAttribute("data-r431", "Learn"); }
    });
    /* Home stands first, above the groups */
    var hm = dock.querySelector('.nav-btn[data-page="home"]'), fl = dock.querySelector(".grp-label");
    if (hm && fl && hm.compareDocumentPosition(fl) & Node.DOCUMENT_POSITION_PRECEDING) fl.parentNode.insertBefore(hm, fl);
    var keys = MINDS.map(function (p) { return dock.querySelector('.nav-btn[data-page="' + p + '"]'); }).filter(Boolean), lab = dock.querySelector(".ph-minds");
    if (keys.length && !lab) {
      lab = D.createElement("div"); lab.className = "grp-label ph-minds"; lab.setAttribute("data-r431", "Minds"); lab.textContent = "The Observatory";
      keys[0].parentNode.insertBefore(lab, keys[0]);
    }
    if (lab && keys.length) {
      var first = keys.reduce(function (a, k) { return a.compareDocumentPosition(k) & Node.DOCUMENT_POSITION_PRECEDING ? k : a; }, keys[0]);
      if (lab.nextElementSibling !== first && (lab.compareDocumentPosition(first) & Node.DOCUMENT_POSITION_PRECEDING || lab.parentNode !== first.parentNode)) first.parentNode.insertBefore(lab, first);
      var after = lab;
      keys.forEach(function (k) { if (k.parentNode !== lab.parentNode) return; if (after.nextElementSibling !== k) lab.parentNode.insertBefore(k, after.nextSibling); after = k; });
    }
    /* the fold, Ingenium's own (modules/r431.js), told of this group once */
    var F = W.IngFold2;
    if (F && F.groups && !F.groups.some(function (g) { return g.key === "mindsFolded"; })) {
      F.groups.push({ name: "Minds", re: /^\s*minds\s*$/i, key: "mindsFolded" });
      try { F.all(); } catch (e) {}
    }
    [].forEach.call(dock.querySelectorAll(".grp-label"), function (l) {
      /* 3.36: the models list folds away (her words, 9 December 2026: "I want the models list on Phaistos side navigation bar to be foldable
         from view"). Its label, Your models, holds Ingenium's own fold (modules/r431.js: the key, its chevron, a dot in each model's own
         colour while folded, the choice kept); it was hidden here with the empty groups, as no page key stands under it */
      if (l.id === "modelsGroupLabel") { var dm = D.getElementById("dockModels"), vm = dm && dm.querySelector(".model-pill,[data-model],button") ? "" : "none"; if (l.style.display !== vm) l.style.display = vm; return; }
      var e = l.nextElementSibling, seen = false;
      while (e && !e.classList.contains("grp-label")) { if (e.style.display !== "none" && e.classList.contains("nav-btn") && e.getAttribute("data-page")) seen = true; e = e.nextElementSibling; }
      var v = seen ? "" : "none"; if (l.style.display !== v) l.style.display = v;
    });
    /* 3.8: the side keys stand again, every one with its work (the bell, Day or night, Clepsydra, Schedae, a thought caught, the quiet screen),
       in Phaistos's own dress (design.css), at her word: "I want you to add the side emoji buttons and all of their functions and Schedae's
       sticky notes and Clepsydra's timer with full and absolute parity" */
  }
  function guide() {
    var g = D.getElementById("page-guide"); if (!g) return; var n = 0;
    [].forEach.call(g.querySelectorAll(".tour-entry-chap"), function (c) {
      var s = c.querySelectorAll("span"), name = s.length > 1 ? s[1].textContent.trim() : "";
      if (HIDE_CH[name]) { if (c.style.display !== "none") c.style.display = "none"; } else { n++; if (s[0] && s[0].textContent !== String(n)) s[0].textContent = String(n); }
    });
    var cnt = g.querySelector(".gt2-count");
    if (cnt && n) { var sm = /^(\d+) of \d+ seen$/.exec(cnt.textContent), want = sm ? Math.min(n, +sm[1]) + " of " + n + " seen" : n + " chapters"; if (cnt.textContent !== want) cnt.textContent = want; }
    /* 3.10: the tour's own words count Phaistos's chapters, as the list beside them does (they said 13, the list 7) */
    if (n) [].forEach.call(g.querySelectorAll("p"), function (p) { if (p.children.length) return; var t = p.textContent, t2 = t.replace(/\bin \d+ short chapters\b/, "in " + n + " short chapters"); if (t2 !== t) p.textContent = t2; });
    [].forEach.call(g.querySelectorAll(".rm-tab"), function (t) { if (/Making and study/.test(t.textContent)) t.style.display = "none"; });
  }
  /* ---------- 3.8: the side keys, as Ingenium's, every one with its work (her words, 30 November 2026: "I want you to add the side emoji
     buttons and all of their functions and Schedae's sticky notes and Clepsydra's timer with full and absolute parity"). Two of them spoke of
     a page Phaistos does not have (Vesta): the thought bubble's Inbox no longer offers Steps (they live on Vesta), and the time on the top bar
     opens Clepsydra ---------- */
  function clockKey(e) { if (e) { e.preventDefault(); e.stopPropagation(); } var f = D.getElementById("fabTimer"); if (f) f.click(); }
  function side() {
    var q = D.querySelector("#fabQuiet > span"); if (q && q.textContent !== "\uD83D\uDD4A\uFE0F") q.textContent = "\uD83D\uDD4A\uFE0F";
    try { var P = W.IngInbox && W.IngInbox.places; if (P) for (var i = P.length - 1; i >= 0; i--) if (P[i] && P[i].key === "task") P.splice(i, 1); } catch (e) {}
    var c = D.getElementById("clockPill");
    if (c) { if (c.onclick !== clockKey) c.onclick = clockKey;
      if (c.__phx !== 1) { c.__phx = 1; c.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") clockKey(e); }, true); }
      var tt = "The time. Press it for Clepsydra, the water clock."; if (c.title !== tt) c.title = tt; }
  }
  var KT = 0, ACC = { k: "", v: "" };
  function accent() {
    var acc = getComputedStyle(D.documentElement).getPropertyValue("--accent").trim(); if (!acc) return "";
    if (ACC.k !== acc) { var d = D.createElement("i"); d.style.color = acc; D.body.appendChild(d); ACC.v = getComputedStyle(d).color; d.remove(); ACC.k = acc; }
    return ACC.v;
  }
  /* 3.10: a root (what was just added, or a page just shown) is marked at once, before the screen is drawn, so no key is ever seen in its old
     colours first (her words: "The buttons on Phaistos also flashes briefly to their olf colour designs on the screen ... find the cause and
     fix it at the root"); the whole page is looked over again only now and then */
  /* 3.48: nor a paper dot (a note's menu, the Schedae list): each wears its own paper, never a key's dress. Before, by night an empty dot
     took the menu's white lettering, so it was marked as a key: it wore a key's edge and raised shadow (its own colour held only by its
     inline style), and if the menu was still open when Day came, every dot turned the palette's blue or pink */
  function keys(root) {
    if (!root) { var now = Date.now(); if (now - KT < 1200) return; KT = now; }
    var A = accent(); if (!A) return;
    var list = root ? [].slice.call(root.querySelectorAll ? root.querySelectorAll("button,[role=button],a.btn,.chip,.rm-tab,.rm-step") : []) : D.querySelectorAll("button,[role=button],a.btn,.chip,.rm-tab,.rm-step");
    if (root && root.matches && root.matches("button,[role=button],a.btn,.chip,.rm-step")) list = [root].concat(list);
    [].forEach.call(list, function (e) {
      if (!e.offsetParent || e.classList.contains("ph-keyfix") || e.classList.contains("rm-tab") || e.closest(".sio-orb,.phl,#sioStage,.brand,.phx-gold,.sticky-note,.tc-el,.rail-btn,.chat-grip,.phx-slide,.phx-atrium .phx-chips,.phx-atrium .phx-keys,.phx-pal,.qsc-screen,.sn-dot,.sch-dot,[data-sn-col],[data-paper-dot]")) return;   /* 3.8: never the logo, a note, the thought bubble's bar or a side key; 3.40: nor the Quiet Screen, which wears Phaistos's own look already (its corner key, white by day, had been painted as a raised pale key, and its panel's switches by night, where her words, 10 December 2026, asked for the key "blended into the landscape and not stick out") */
      var cs = getComputedStyle(e);
      if (cs.backgroundColor === A || (cs.backgroundImage || "").indexOf(A) >= 0 || cs.color === "rgb(255, 255, 255)") e.classList.add("ph-keyfix");
    });
  }
  function bar() {
    var d = D.getElementById("statusDot"); var pill = d && (d.closest("button") || d.parentElement);
    if (pill && /At the/.test(pill.textContent)) pill.style.display = "none";
    [].forEach.call(D.querySelectorAll(".topbar button"), function (x) { if (x.textContent.trim() === "›") x.style.display = "none"; });
  }
  function type() {
    [].forEach.call(D.querySelectorAll("h1,h2,h3,h4,.page-title,.sec,[class*=hello],[class*=greet],[class*=title]"), function (e) {
      if (e.__phx || e.closest("#sioStage")) return; e.__phx = 1;
      if (/Cormorant|Setup Serif|Iowan|Palatino|Georgia/i.test(getComputedStyle(e).fontFamily)) { e.style.fontFamily = '-apple-system,BlinkMacSystemFont,"Segoe UI",Inter,"Helvetica Neue",Arial,sans-serif'; e.style.fontWeight = "600"; e.style.letterSpacing = "-.01em"; }
    });
  }
  /* ---------- its colours (29 November 2026): the palette chosen (lemon until she chooses), and the Display chooser ---------- */
  /* (29 November: her choice, "I choose the light blue colour but I want the blush colour as backup": Light blue, and Blush beside it) */
  var PALS = [["sky", "Light blue", "linear-gradient(135deg,#dfeefb 50%,#8dbbe4 50%)"], ["blush", "Blush", "linear-gradient(135deg,#fde7ea 50%,#e9a6b6 50%)"]];
  var CHOICE = { pal: { def: "sky", list: PALS, label: "Colour" },
    /* 3.31: her three golds (her words, 8 December 2026: "I want all three gold options added into the app for me to choose from"): Royal,
       Champagne and Antique, each the polished turned Phi in its own gold and the gold of the lines and writing; Silver stays, her second metal */
    metal: { def: "royal", label: "Metal", list: [["royal", "Royal gold", "radial-gradient(circle at 35% 30%,#fdedc0,#e8c162 42%,#a87a22)"], ["champagne", "Champagne gold", "radial-gradient(circle at 35% 30%,#f9efd6,#e3cb93 42%,#a88a52)"],
      ["antique", "Antique gold", "radial-gradient(circle at 35% 30%,#f5e0b0,#d4a24a 42%,#8c5a17)"], ["silver", "Silver", "radial-gradient(circle at 35% 30%,#ffffff,#e2ddd4 45%,#a9a296)"]] },
    logo: { def: "phi", label: "Logo", list: [["phi", "The Carved Phi", "#ffffff"], ["tripod", "The Golden Tripod", "#ffffff"]] },
    /* 3.35: the Home head's keys, each its own colour (her words, 8 December 2026: "I don't like how all of the buttons below at the textbox
       are all the same colours, please fix it"); of the two schemes she was shown she chose both, Fresco first and Garden beside it, chosen
       here (design.css, html[data-phx-keys]; each swatch shows its scheme's colours, by day and by night) */
    keys: { def: "fresco", label: "Home keys", list: [["fresco", "Fresco", "var(--phx-keys-fresco)"], ["garden", "Garden", "var(--phx-keys-garden)"]] },
    /* 3.36: the side bar's dots (one for each page folded away under The Observatory and Learn). Her words (9 December 2026): "I want the
       little dots on the sections such as "The Observatory" to be made light blue instead of that weird cream colour ... I also want you to
       provide me with the gold colour of the send button as an option for me to choose from." Light blue first; the send key's own gold
       beside it (design.css, html[data-phx-dots]; each swatch in its look's own colours, by day and by night) */
    dots: { def: "blue", label: "Side bar dots", list: [["blue", "Light blue", "var(--phx-dots-blue)"], ["gold", "Gold, as the send key", "var(--phx-dots-gold)"]] } };
  function choose(name, v) { var c = CHOICE[name], ok = c.list.map(function (x) { return x[0]; });
    try { if (v) localStorage.setItem("phx-" + name, v); v = v || localStorage.getItem("phx-" + name) || c.def; } catch (e) { v = v || c.def; }
    if (ok.indexOf(v) < 0) v = c.def;
    if (D.documentElement.getAttribute("data-phx-" + name) !== v) D.documentElement.setAttribute("data-phx-" + name, v);
    [].forEach.call(D.querySelectorAll('.phx-pal[data-c="' + name + '"] button'), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-v") === v ? "true" : "false"); });
    try { dressAll(); } catch (e) {} }
  function pal(v) { choose("pal", v); }
  W.__phaistosPalette = pal; W.__phaistosChoose = choose;
  function chooser() {
    var t = D.getElementById("dpTheme"); if (!t || D.getElementById("phxPal")) return; var row = t.closest(".dp-row"); if (!row) return; var at = row;
    ["pal", "metal", "keys", "dots"].forEach(function (name) { var c = CHOICE[name];   /* 3.8: no Logo choice; the Carved Phi alone (the tripod burns on Home) */
      var r = D.createElement("div"); r.className = "dp-row"; r.innerHTML = '<div class="dp-label"></div><div class="phx-pal" role="group"></div>';
      r.querySelector(".dp-label").textContent = c.label; var g = r.querySelector(".phx-pal"); g.setAttribute("data-c", name); g.setAttribute("aria-label", "Phaistos's " + c.label.toLowerCase()); if (name === "pal") g.id = "phxPal";
      c.list.forEach(function (p) { var b = D.createElement("button"); b.type = "button"; b.setAttribute("data-v", p[0]); b.title = p[1]; b.setAttribute("aria-label", p[1]);
        if (name === "logo") { b.className = "phx-logo-pick"; b.style.backgroundImage = "url(" + ((GOLD.frames[p[0]] || GOLD.frames.phi)[""]) + ")"; } else b.style.background = p[2];
        b.addEventListener("click", function () { choose(name, p[0]); }); g.appendChild(b); });
      at.parentNode.insertBefore(r, at.nextSibling); at = r; choose(name); });
  }
  /* by day no dark mustard: a key or a word painted from Ingenium's violet (a dark gold now) takes the palette */
  function rgbs(str) { var out = [], re = /rgba?\(([^)]+)\)/g, m; while ((m = re.exec(str || ""))) { var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat); if (p.length >= 3 && (p.length < 4 || p[3] > .3)) out.push(p); } return out; }
  function hl(c) { var r = c[0] / 255, g = c[1] / 255, b = c[2] / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn, h = 0, s = 0;
    if (d > 1e-6) { s = l > .5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; if (h < 0) h += 360; } return [h, l, s]; }
  function mustard(c) { var x = hl(c); return x[0] >= 28 && x[0] <= 62 && x[2] >= .28 && x[1] <= .62 && x[1] >= .1; }
  /* 3.7: a cream where Ingenium has a lavender (the builder moves each light purple to the old Primrose): by day it takes the palette's own
     light colour, light blue in Light blue (her words: "apply the light blue or gold colours to the buttons in Phaistos that are amethyst or
     lavender inside of Ingenium"; design.css, .phx-lav); by night nothing changes (black and gold) */
  function cream(c) { var x = hl(c); return x[0] >= 30 && x[0] <= 62 && x[2] >= .80 && x[2] <= .965 && x[1] >= .25; }
  var GSEEN = new WeakSet(), GT = 0;
  function guard(root, most) {
    if (D.body.getAttribute("data-theme") === "night") return;
    root = root || D.querySelector(".page.active") || D.body; if (!root || root.nodeType !== 1) return;
    var w = D.createTreeWalker(root, NodeFilter.SHOW_ELEMENT, null), e = root, n = 0, lim = most || 4000;
    do {
      if (GSEEN.has(e)) continue; var tg = e.tagName; if (tg === "SCRIPT" || tg === "STYLE" || tg === "IMG" || tg === "CANVAS" || tg === "svg" || tg === "path" || tg === "INPUT" || tg === "TEXTAREA") continue;
      if (e.closest && e.closest(".phx-gold,.phx-plaque .phx-pl-art,#sioStage,.sticky-note,.tc-el,.brand,.phx-atrium .phx-chips,.phx-atrium .phx-keys,.phx-pal,.qsc-screen")) continue;   /* 3.40: and the Quiet Screen (above) */   /* 3.8: a note's ink and the thought bubble's bar are their own; 3.35: and the Home head's keys, each its own colour (its saffron and lemon are not a cream to move), and the Display panel's swatches: each shows its own colours (found 9 December 2026: the Metal swatches, golds, were painted as palette keys, and the Home keys swatches as the palette's light colour) */
      /* 3.8: a status's own colour is never moved (the engine's dot green or amber, a model's swatch): it is its meaning, not a purple */
      if (/(^|\s)(dot|swatch|sw|sch-dot|ld|led|st-dot)(\s|$)/.test(String(e.className || "")) || (e.offsetWidth <= 14 && e.offsetHeight <= 14)) continue;
      if (!e.offsetParent && e !== D.body) continue; GSEEN.add(e); if (++n > lim) break;
      var cs = getComputedStyle(e), c = rgbs(cs.color)[0];
      if (c && mustard(c) && e.childNodes.length && [].some.call(e.childNodes, function (x) { return x.nodeType === 3 && x.nodeValue.trim(); })) e.classList.add("phx-acc-t");
      var bg = rgbs(cs.backgroundImage).concat(rgbs(cs.backgroundColor));
      if (bg.some(mustard)) {
        var key = tg === "BUTTON" || (tg === "A" && /btn|k\b|key/.test(e.className)) || e.getAttribute("role") === "button";
        e.classList.add(key ? "ph-keyfix" : "phx-acc-bg");
      } else if (bg.some(cream)) e.classList.add("phx-lav");
      var bd = rgbs(cs.borderTopColor)[0]; if (bd && mustard(bd) && parseFloat(cs.borderTopWidth) > 0) e.classList.add("phx-acc-bd");
    } while ((e = w.nextNode()));
  }
  /* Mentes: the turret's cartridges, made again as Phaistos's own house medallions (their initial raised in gold on pearl; black enamel by night) */
  var HOUSE = { "lu-velox": "V", "lu-scriba": "S", "lu-magister": "M", "lu-faber": "F", "lu-oracle": "O" };
  function carts() {
    if (!GOLD.houses) return;
    if (!carts.__seen) { carts.__seen = 1; try { new MutationObserver(function () { dressAll(); }).observe(D.body, { attributes: true, attributeFilter: ["data-theme"] }); } catch (e) {} }
    [].forEach.call(D.querySelectorAll("#page-models .tm-stage,#page-models .tm-key"), function (k) {
      if (k.querySelector(".phx-cart")) return; var t = k.closest(".lu-tile"), ch = null;
      if (t) for (var c in HOUSE) if (t.classList.contains(c)) ch = HOUSE[c];
      var d = D.createElement("img"); d.alt = ""; d.className = "phx-cart"; d.draggable = false;
      d.setAttribute("data-phx-art", ch ? "houses" : "emblems"); d.setAttribute("data-phx-k", ch || "models"); k.appendChild(d); dressArt(k);
    });
  }
  function all(q) {
    try { brand(); } catch (e) {} try { court(); } catch (e) {} try { welcome(); } catch (e) {} try { groups(); } catch (e) {}
    try { home(); } catch (e) {} try { heads(); } catch (e) {}
    try { if (q) q.forEach(rename); else rename(D.body); } catch (e) {}
    try { guide(); } catch (e) {} try { keys(); } catch (e) {} try { bar(); } catch (e) {} try { chooser(); } catch (e) {} try { carts(); } catch (e) {} try { side(); } catch (e) {}
    try { slides(); } catch (e) {} try { fitKeys(D.querySelector("#page-home .phx-keys")); } catch (e) {}
    try { var now = Date.now(); if (q && q.length) q.forEach(function (x) { if (x && x.nodeType === 1) guard(x); }); if (!q || now - GT > 2500) { GT = now; guard(null); } } catch (e) {}   /* (its titles keep their serif now: the old turning of serif titles into sans is gone) */
    if (D.title !== "Phaistos") D.title = "Phaistos";
  }
  var Q = [], due = 0;
  function soon() { if (due) return; due = setTimeout(function () { due = 0; var q = Q; Q = []; all(q.length > 400 ? null : q); }, 120); }
  /* 3.10: Help, laid out as tiles (design.css): the first six things most people do, the rest a press away */
  function helpTiles(root) {
    var ol = (root || D).querySelector ? (root || D).querySelector("#ihPanel ol.ih-dos") : null; if (!ol || ol.__phx === ol.children.length) return;
    var lis = [].filter.call(ol.children, function (li) { return !li.classList.contains("phx-help-more-li"); });
    var old = ol.querySelector(".phx-help-more-li"); if (old) old.remove();
    if (lis.length > 6) {
      lis.forEach(function (li, i) { li.classList.toggle("phx-more-hid", i >= 6); });
      var li = D.createElement("li"); li.className = "phx-help-more-li"; li.style.gridColumn = "1 / -1"; li.style.display = "flex"; li.style.justifyContent = "center";
      var k = D.createElement("button"); k.type = "button"; k.className = "phx-help-more"; k.textContent = "Show all " + lis.length;
      k.addEventListener("click", function () { lis.forEach(function (x) { x.classList.remove("phx-more-hid"); }); li.remove(); ol.__phx = ol.children.length; });
      li.appendChild(k); ol.appendChild(li);
    }
    ol.__phx = ol.children.length;
  }
  /* 3.10: what is drawn new is dressed before the screen shows it: the colour guard and the keys on the nodes just added, at once (a
     MutationObserver's answer comes before the next frame is drawn), and on a page or a panel just shown */
  /* 3.11: a key's gold follows its state (her words: "it does not matter what room I am on it always stays stuck and looks selected and I can't
     remove it the selection even if I click on another room ... The Models and AI's room tabs have the same issue on the Settings page").
     Found: a key chosen at the moment it was dressed was marked gold for good, and its mark stayed when another was chosen. Now, whenever a key
     is chosen or let go, its row is looked at again: the marks come off and go back on the key that is chosen now. (A change of the mark
     itself is not a change of the key, so this never runs in a circle.) */
  var KEYSEL = "button,[role=button],[role=tab],a.btn,.chip,.rm-step", REK = [], REKT = 0;
  function bare(c) { return String(c || "").replace(/(^|\s)(ph-keyfix|ing-done|phx-acc-t|phx-acc-bg|phx-acc-bd|phx-lav|phx-hov|phx-down|phx-notr)(?=\s|$)/g, " ").replace(/\s+/g, " ").trim(); }
  function reKey(t) {
    var g = t.parentElement; if (!g) return;
    var sibs = [].filter.call(g.children, function (x) { return x.matches && x.matches(KEYSEL); });
    if (!sibs.some(function (x) { return x.classList.contains("ph-keyfix"); })) return;
    /* (read with their transitions held, or a key still fading from its old colour reads as that colour) */
    sibs.forEach(function (x) { x.classList.add("phx-notr"); x.classList.remove("ph-keyfix"); });
    void g.offsetWidth;
    keys(g);
    sibs.forEach(function (x) { x.classList.remove("phx-notr"); });
  }
  function reKeySoon(t) { if (REK.indexOf(t) < 0) REK.push(t); if (REKT) return;
    REKT = W.requestAnimationFrame(function () { REKT = 0; var l = REK.splice(0), done = []; l.forEach(function (x) { var g = x.parentElement; if (!g || done.indexOf(g) >= 0) return; done.push(g); try { reKey(x); } catch (e) {} }); }); }
  function dressNow(n) {
    if (!n || n.nodeType !== 1 || n.closest && n.closest(".phx-sky,canvas")) return;
    try { guard(n, 12000); } catch (e) {}
    try { keys(n); } catch (e) {}
    try { if (n.id === "ihPanel" || n.id === "ihBody" || (n.closest && n.closest("#ihPanel")) || (n.querySelector && n.querySelector("#ihPanel"))) helpTiles(D); } catch (e) {}
  }
  function start() {
    W.PHL.style(); all(null);
    try {
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) { var m = ms[i]; if (m.type === "characterData") Q.push(m.target); else for (var j = 0; j < m.addedNodes.length; j++) { Q.push(m.addedNodes[j]); dressNow(m.addedNodes[j]); } }
        soon();
      }).observe(D.body, { childList: true, subtree: true, characterData: true });
      /* a page, a room, a panel or a sheet shown (its class or hidden changed): dressed before it is seen; 3.11: a key that is chosen or let go
         (a tab, a room, a choice), its row's gold worked out again (see reKey) */
      new MutationObserver(function (ms) {
        for (var i = 0; i < ms.length; i++) { var m = ms[i], t = m.target; if (!t || t.nodeType !== 1) continue;
          if (m.attributeName !== "class" && m.attributeName !== "hidden" && m.attributeName !== "open") { if (t.matches && t.matches(KEYSEL)) reKeySoon(t); continue; }
          if (m.attributeName === "class" && t.matches && t.matches(KEYSEL)) { if (bare(m.oldValue) !== bare(t.getAttribute("class"))) reKeySoon(t); continue; }
          if (t.matches && t.matches("section.section,.page,.rm-panel,#ihPanel,#displayPanel,#modalRoot,.modal,aside,dialog,[role=dialog],.st-tile")) dressNow(t);
          /* 3.16: a page shown wakes the heads' loop, so its head is drawn at once, under Minimal motion too */
          if (t.matches && t.matches("section.section") && t.classList.contains("active")) { try { Fire.again(); Fire.once(); } catch (e) {} } }
      }).observe(D.body, { subtree: true, attributes: true, attributeOldValue: true, attributeFilter: ["class", "hidden", "open", "aria-selected", "aria-pressed", "aria-checked", "aria-current"] });
    } catch (e) {}
    /* 3.31: a new palette (or metal) is drawn at once in every head in view, even at rest */
    try { new MutationObserver(function () { try { Fire.once(); } catch (e) {} }).observe(D.documentElement, { attributes: true, attributeFilter: ["data-phx-pal", "data-phx-metal"] }); } catch (e) {}
    /* the sign-in's own words change without new nodes now and then (a greeting at a new hour): the head is read again each second */
    /* 3.82 (heat, at its root): this look woke the page twice a second for ever, at rest too. While Phaistos rests (IngStill, 30 seconds
       without a touch on a computer, 12 on a phone or tablet) or is hidden, it looks once every 30 seconds, so a greeting at a new hour
       still turns at rest, and at once on the first touch (IngStill.wake) or when the window is shown again */
    var markT = 0;
    function marks() { try { court(); } catch (e) {} try { browserMark(); } catch (e) {} try { custodiaMark(); } catch (e) {} try { colophonMark(); } catch (e) {} }
    function markTick() {
      markT = 0; marks();
      var rest = D.hidden || !!(W.IngStill && IngStill.on());
      if (rest && W.IngStill) { try { IngStill.wake(markSoon); } catch (e) {} }
      markT = setTimeout(markTick, rest ? 30000 : 500);
    }
    function markSoon() { if (markT) clearTimeout(markT); markTick(); }
    markTick();
    D.addEventListener("visibilitychange", function () { if (!D.hidden) markSoon(); });
    W.addEventListener("resize", function () { try { court(); } catch (e) {} });
    /* 3.33: a ring round a key only while the keyboard is in use: Tab turns the rings on, the pointer or a finger turns them off
       (design.css). Her rule: no rings round a key in use. The terms sheet put its chosen tab in focus as it opened, and the browser
       drew a gold ring round it */
    var H = D.documentElement;
    D.addEventListener("keydown", function (e) { if (e.key === "Tab" && !H.hasAttribute("data-phx-kb")) H.setAttribute("data-phx-kb", ""); }, true);
    D.addEventListener("pointerdown", function () { if (H.hasAttribute("data-phx-kb")) H.removeAttribute("data-phx-kb"); }, true);
  }
  if (D.body) start(); else D.addEventListener("DOMContentLoaded", start);
  W.PhxLogoKey = function (size, label) { return goldLogo(size || 34, label || "Phaistos"); };   /* 3.14: the browser's head (r428) */
  /* 3.16: About's "What is running" names the heads' water: running (drawn live), or shown as still pictures, and why; so a PC on which the
     heads were blank can say what its graphics did (copied with the rest by "Copy these details") */
  (function () {
    var og = W.ingDiagLines; if (typeof og !== "function" || og.__phx) return;
    var ng = function () { var d = og.apply(this, arguments);
      try { if (d && d.parts && W.PhxPool && W.PhxPool.state) { var st = W.PhxPool.state(); d.parts.push("The heads' water: " + (/^live/.test(st) ? "running" : st)); } } catch (e) {}
      /* 3.38: a line is shown in red unless it ends "running" (her list of 9 December showed the tripod, drawn live, in red beside the fault);
         a part that works says "running", with what it does in brackets, and only a fault is red. And the frames: from the screen, or given
         by a timer where the screen stopped giving them (modules/r391.js) */
      try { if (d && d.parts) {
        var ts = t3say(); d.parts.push(/^drawn live/.test(ts) ? "The golden tripod (" + ts + "): running" : "The golden tripod: " + ts);
        var fs = Fire.state() || "not started yet";
        /* 3.74: under the loading screen or the door (covered, in the loop) it is resting as it should, not at fault */
        d.parts.push(/^(drawing|nothing in view|nothing to draw|waiting: the window is hidden|covered)/.test(fs) ? "The fire's loop (" + fs + "): running" : "The fire's loop: " + fs);
        if (W.IngCool && IngCool.frames) { var fr = IngCool.frames();
          d.parts.push("The frames (" + (fr.mode === "timer" ? "given by a timer: the screen stopped giving them" : "from the screen") + (fr.late ? "; " + fr.late + " came late and were given by a timer" : "") + "): running"); }
      } } catch (e) {}
      return d; };
    ng.__phx = true; W.ingDiagLines = ng; try { ingDiagLines = ng; } catch (e) {}
  })();
  /* 3.21: on a Mac the browser lays the page over the live site and makes it clear where the site shows (r428: html.wb-clear); it paints
     the page's ground round the site (#wbGround) from the body's own ground at that moment, and again when day turns to night. Phaistos's
     ground is its palette's too (Light blue or Blush), so the ground round the site is painted again when the palette changes. The body's
     ground fades over 0.3 s from one colour to the next, so it is read with the fade held (else it reads as the clear page it fades from) */
  (function () {
    function reground() {
      var h = D.documentElement, b = D.body, g = D.getElementById("wbGround");
      if (!g || !b || !h.classList.contains("wb-clear")) return;
      var tv = b.style.getPropertyValue("transition"), tp = b.style.getPropertyPriority("transition");
      b.style.setProperty("transition", "none", "important");
      h.classList.remove("wb-clear");
      var cs = W.getComputedStyle(b);
      g.style.backgroundColor = cs.backgroundColor; g.style.backgroundImage = cs.backgroundImage;
      g.style.backgroundSize = cs.backgroundSize; g.style.backgroundPosition = cs.backgroundPosition;
      h.classList.add("wb-clear");
      void W.getComputedStyle(b).backgroundColor;   /* the clear page settled while the fade is held, so no fade starts when it returns */
      if (tv) b.style.setProperty("transition", tv, tp); else b.style.removeProperty("transition");
    }
    try { new MutationObserver(reground).observe(D.documentElement, { attributes: true, attributeFilter: ["data-phx-pal"] }); } catch (e) {}
  })();
  W.__phaistos = { all: function () { all(null); }, say: say };
})(window);

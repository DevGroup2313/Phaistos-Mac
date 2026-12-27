/* PHAISTOS | Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.
   Phaistos's own Author Studio (Phaistos 3.90, 27 December 2026, at the owner's word on its preview, "Build Phaistos studio"): its first studio, written for Phaistos alone and kept in its own
   repository, working as the owner's other studios do (the Offline Project's first). Opened from the top bar's key. Three rooms:
   The page (point at a part and it lifts; press it, and a bar beside it rewrites it, copies, cuts or pastes it, deletes it, moves
   it, adds the owner's own words after it, or changes its look in Phaistos's antique gold and lapis blue, by day and by night),
   Changes (each change with its time, Undo, Take back) and Versions (keep the studio as it stands, and come back to it).
   Every change is data, never code: a short list kept on this device (localStorage phx_author_v1), checked field by field, and
   laid on each page as Phaistos shows it. A part is known by its English words (Phaistos's language system gives a part's English
   whatever language is on the screen), so a deletion, a move or a look holds in all eight languages; rewritten words show in the
   language they were written in; the owner's own words show in every language. Chats, notes, fields and the apps inside Phaistos
   are never changed. No sounds; nothing moves by itself; flat at rest, raised under the pointer, sunk when pressed. */
(function () {
  "use strict";
  if (window.PhxAuthor) return;
  var D = document, W = window, KEY = "phx_author_v1", MAX = 400, VMAX = 12;
  var PART = 'h1,h2,h3,h4,h5,h6,p,li,blockquote,figure,section,article,aside,header,footer,button,[class*="card"],[class*="tile"],.phx-au-add,.phx-au-copy';
  /* what The page goes around, to the part that holds it: fields, pictures drawn live, the apps inside Phaistos, the owner's chats and notes */
  var REC = 'input,textarea,select,option,canvas,video,iframe,svg,[contenteditable="true"],[contenteditable="plaintext-only"],.msg,.bubble,.chat-log,.messages,.note,.notes-list,[data-hers]';
  var SKIP = { tabula: 1, abacus: 1 };
  var KINDS = ["heading", "paragraph", "line", "key", "card", "tile", "section", "picture", "addition", "copy", "part"];
  var LOOK = { size: ["0.85", "1.15", "1.3", "1.5"], weight: ["400", "700"], align: ["left", "center", "right"], color: ["gold", "blue", "ink", "soft"] };
  var SNAP = ["div", "span", "p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li", "strong", "em", "b", "i", "small", "section", "article", "header", "footer", "figure", "figcaption", "blockquote"];
  var RX = { page: /^[a-z][a-z0-9-]{1,20}$/, step: /^[a-z][a-z0-9-]{0,20}(#[A-Za-z][A-Za-z0-9_-]{0,59})?:\d{1,4}$/, id: /^[a-z0-9]{6,16}$/, cls: /^[a-z][a-z0-9_-]{0,40}$/ };
  var MARKS = { fr: ["«\u00a0", "\u00a0»"], es: ["«", "»"], pt: ["«", "»"], it: ["«", "»"], de: ["„", "“"] };
  var own = Object.prototype.hasOwnProperty;
  var P = W.PhxAuthor = { open: false, room: "page", pg: "", up: null, ch: null, bar: null, look: null, dock: null, clip: null, edit: null, mo: null, moRoot: null, undo: [], toast: null };

  /* ---------- Phaistos's languages: its words are written in English, and its language system gives each in the language chosen ---------- */
  function lang() { try { return W.IngLang && IngLang.lang ? IngLang.lang() : "en"; } catch (e) { return "en"; } }
  function L(s, v) { var r = s; try { if (W.IngLang && IngLang.t) r = IngLang.t(s) || s; } catch (e) { } if (v) Object.keys(v).forEach(function (k) { r = r.split("{" + k + "}").join(v[k]); }); return r; }
  function enOf(n) { try { return W.IngLang && IngLang.en ? IngLang.en(n) : (n.nodeValue || ""); } catch (e) { return n.nodeValue || ""; } }
  function shownOf(n) { try { return W.IngLang && IngLang.native ? IngLang.native.text(n) : n.nodeValue; } catch (e) { return n.nodeValue || ""; } }
  function q(s) { var m = MARKS[lang()] || ["“", "”"]; return m[0] + s + m[1]; }
  function clip(s, n) { return (typeof s === "string" ? s : "").replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, "").slice(0, n); }
  function short(s, n) { s = String(s || ""); return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, "") + "…" : s; }
  function copy(x) { return JSON.parse(JSON.stringify(x)); }
  function uid() { return (Date.now().toString(36) + Math.random().toString(36).slice(2, 8)).replace(/[^a-z0-9]/g, "").slice(0, 14); }
  function h(spec, attrs, kids) {
    var m = /^([a-z0-9]+)((?:[.#][A-Za-z0-9_-]+)*)$/.exec(spec), el = D.createElement(m ? m[1] : "div");
    if (m && m[2]) m[2].replace(/([.#])([A-Za-z0-9_-]+)/g, function (_, t, v) { if (t === "#") el.id = v; else el.classList.add(v); return ""; });
    if (attrs) Object.keys(attrs).forEach(function (k) { var v = attrs[k]; if (v == null) return; if (k === "onclick") el.addEventListener("click", v); else el.setAttribute(k, v); });
    (Array.isArray(kids) ? kids : kids == null ? [] : [kids]).forEach(function (c) { if (c == null) return; el.appendChild(typeof c === "string" ? D.createTextNode(c) : c); });
    return el;
  }
  function svg(path) { var ns = "http://www.w3.org/2000/svg", s = D.createElementNS(ns, "svg"), p = D.createElementNS(ns, "path"); s.setAttribute("viewBox", "0 0 24 24"); s.setAttribute("aria-hidden", "true"); s.setAttribute("class", "phx-au-ico"); p.setAttribute("d", path); s.appendChild(p); return s; }
  var PEN = "M4 20h4l10.5-10.5a2.1 2.1 0 0 0-4-4L4 16v4zM13.5 6.5l4 4";

  /* ---------- the store, checked field by field: only what the studio knows, only text, within limits ---------- */
  function okPath(p) { return typeof p === "string" && p.length > 0 && p.length <= 900 && p.split("/").length <= 40 && p.split("/").every(function (s) { return RX.step.test(s); }); }
  function cleanSnap(n, depth, count) {
    if (!n || typeof n !== "object" || depth > 8 || ++count.n > 300) return null;
    if (n.g === undefined) { var x = clip(n.x, 600); return x ? { x: x } : null; }
    if (n.g !== "key" && SNAP.indexOf(n.g) < 0) return null;
    var o = { g: n.g };
    if (typeof n.c === "string") { var cs = n.c.split(/\s+/).filter(function (c) { return RX.cls.test(c) && c.indexOf("phx-au-") !== 0; }).slice(0, 8); if (cs.length) o.c = cs.join(" "); }
    if (Array.isArray(n.k)) { var k = []; for (var i = 0; i < n.k.length && i < 80; i++) { var s = cleanSnap(n.k[i], depth + 1, count); if (s) k.push(s); } if (k.length) o.k = k; }
    return o;
  }
  function cleanOps(arr) {
    var out = []; if (!Array.isArray(arr)) return out;
    arr.slice(0, MAX).forEach(function (o) {
      if (!o || typeof o !== "object" || ["text", "hide", "move", "add", "paste", "look"].indexOf(o.t) < 0) return;
      if (typeof o.pg !== "string" || !RX.page.test(o.pg) || !okPath(o.path)) return;
      var c = { t: o.t, pg: o.pg, path: o.path, sig: clip(o.sig, 160), kd: KINDS.indexOf(o.kd) >= 0 ? o.kd : "part", w: clip(o.w, 80), at: typeof o.at === "number" && isFinite(o.at) && o.at > 0 ? Math.round(o.at) : 0 };
      if (o.t === "text") { if (!/^[a-z]{2}$/.test(o.lang || "")) return; c.lang = o.lang; c.to = clip(o.to, 400).replace(/\s+/g, " ").trim(); if (!c.to) return; }
      else if (o.t === "move") { if (o.dir !== 1 && o.dir !== -1) return; c.dir = o.dir; }
      else if (o.t === "add") { if (!RX.id.test(o.id || "")) return; c.id = o.id; c.text = clip(o.text, 2000).trim(); if (!c.text) return; }
      else if (o.t === "paste") { if (!RX.id.test(o.id || "")) return; c.id = o.id; c.snap = cleanSnap(o.snap, 0, { n: 0 }); if (!c.snap || !c.snap.g) return; }
      else if (o.t === "look") { var st = {}, s = o.style && typeof o.style === "object" ? o.style : {}; Object.keys(LOOK).forEach(function (k) { if (LOOK[k].indexOf(s[k]) >= 0) st[k] = s[k]; }); if (!Object.keys(st).length) return; c.style = st; }
      out.push(c);
    });
    return out;
  }
  function load() {
    var raw = null; try { raw = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { raw = null; }
    var o = { v: 1, page: [], versions: [] }; if (!raw || typeof raw !== "object") return o;
    o.page = cleanOps(raw.page);
    if (Array.isArray(raw.versions)) raw.versions.slice(0, VMAX).forEach(function (v) { if (v && typeof v === "object" && typeof v.at === "number" && isFinite(v.at)) o.versions.push({ at: Math.round(v.at), name: clip(v.name, 80), page: cleanOps(v.page) }); });
    return o;
  }
  var S = load();
  function store() { try { localStorage.setItem(KEY, JSON.stringify(S)); return true; } catch (e) { say(L("This device would not keep the change."), "bad"); return false; } }
  function list() { return copy(S.page); }

  /* ---------- reading a page: its parts, their English words, and the words as shown ---------- */
  function root() { return D.querySelector("section.section.active"); }
  function pageOf(sec) { return sec && sec.id ? sec.id.replace(/^page-/, "") : ""; }
  function rec(el) { return !!(el && el.closest && el.closest(REC)); }
  function walk(el, fn) { (function w(n) { for (var c = n.firstChild; c; c = c.nextSibling) { if (c.nodeType === 3) fn(c); else if (c.nodeType === 1 && c.getAttribute("aria-hidden") !== "true" && !c.hasAttribute("data-phx-hidden") && !c.classList.contains("phx-au-was")) w(c); } })(el); }
  function words(el) { var out = []; walk(el, function (t) { out.push(enOf(t)); }); return out.join(" ").replace(/\s+/g, " ").trim(); }
  function shown(el) { var out = []; walk(el, function (t) { out.push(shownOf(t)); }); return out.join(" ").replace(/\s+/g, " ").trim(); }
  function sig(el) {
    if (!el) return "";
    var a = el.getAttribute("data-phx-sig"); if (a) return a;
    if (el.id && /^[A-Za-z][A-Za-z0-9_-]{0,59}$/.test(el.id)) return "#" + el.id;
    var w = words(el); if (!w) return "";
    if (!/\d/.test(w)) return "en:" + w.slice(0, 150);
    /* a part that shows figures or the time is known by the fixed name of a part inside it, or by its heading */
    var inner = el.querySelector("[id]");
    if (inner && /^[A-Za-z][A-Za-z0-9_-]{0,59}$/.test(inner.id) && !inner.closest("[data-phx-add]")) return "has:#" + inner.id;
    var hd = el.querySelector("h1,h2,h3,h4,h5,h6,strong"); if (hd) { var hw = words(hd); if (hw && !/\d/.test(hw)) return "in:" + hw.slice(0, 150); }
    return w.slice(0, 80);
  }
  function kind(el) {
    var g = el.tagName.toLowerCase(), c = String(el.getAttribute("class") || "");
    if (el.classList.contains("phx-au-add")) return "addition"; if (el.classList.contains("phx-au-copy")) return "copy";
    if (/^h[1-6]$/.test(g)) return "heading"; if (g === "p") return "paragraph"; if (g === "li") return "line"; if (g === "button") return "key";
    if (/card/.test(c)) return "card"; if (/tile/.test(c)) return "tile"; if (g === "figure") return "picture"; return "section";
  }
  var KNAME = { heading: "Heading", paragraph: "Paragraph", line: "Line", key: "Key", card: "Card", tile: "Tile", section: "Section", picture: "Picture", addition: "Your words", copy: "Copy", part: "Part" };
  function partName(el) { var w = shown(el); return L(KNAME[kind(el)]) + (w ? " " + q(short(w, 40)) : ""); }
  function pathOf(el) {
    var v = root(), a = [];
    while (el && el !== v) { var p = el.parentElement; if (!p) return ""; var i = 0, s = el.previousElementSibling; while (s) { i++; s = s.previousElementSibling; } a.unshift(el.tagName.toLowerCase() + (el.id && /^[A-Za-z][A-Za-z0-9_-]{0,59}$/.test(el.id) ? "#" + el.id : "") + ":" + i); el = p; }
    var path = el === v ? a.join("/") : ""; return okPath(path) ? path : "";
  }
  function find(path) {
    var el = root(); if (!el || !okPath(path)) return null;
    var parts = path.split("/");
    for (var i = 0; i < parts.length; i++) { var m = /^([a-z][a-z0-9-]*)(#[^:]*)?:(\d+)$/.exec(parts[i]); if (!m) return null; var c = el.children[+m[3]]; if (!c || c.tagName.toLowerCase() !== m[1] || (m[2] && "#" + c.id !== m[2])) return null; el = c; }
    return el;
  }
  function partOf(target) {
    var v = root(); if (!P.open || !v || SKIP[P.pg] || !target || !target.closest || !v.contains(target)) return null;
    var e = target.closest(PART);
    while (e && e !== v && v.contains(e) && (rec(e) || e.hasAttribute("data-phx-hidden"))) e = e.parentElement ? e.parentElement.closest(PART) : null;
    return e && e !== v && v.contains(e) ? e : null;
  }
  function textNode(el) { var found = []; walk(el, function (t) { if (t.nodeValue.trim()) found.push(t); }); return found.length === 1 ? found[0] : null; }

  /* ---------- copies: a part's shape and its English words, drawn again (Phaistos's language system gives them in the language chosen) ---------- */
  function snapOf(el, depth, count) {
    depth = depth || 0; count = count || { n: 0 }; if (depth > 8 || count.n > 300) return null;
    if (el.nodeType === 3) { var x = enOf(el).replace(/\s+/g, " "); return x.trim() ? { x: x } : (x ? { x: " " } : null); }
    if (el.nodeType !== 1 || el.hasAttribute("data-phx-hidden") || el.classList.contains("phx-au-was") || rec(el)) return null;
    var g = el.tagName.toLowerCase(); if (g === "button") g = "key"; if (g !== "key" && SNAP.indexOf(g) < 0) return null;
    count.n++;
    var o = { g: g }, cls = String(el.getAttribute("class") || "").split(/\s+/).filter(function (c) { return RX.cls.test(c) && c.indexOf("phx-au-") !== 0; });
    if (cls.length) o.c = cls.slice(0, 8).join(" ");
    var kids = []; for (var c = el.firstChild; c; c = c.nextSibling) { var s = snapOf(c, depth + 1, count); if (s) kids.push(s); }
    if (kids.length) o.k = kids; return o;
  }
  function build(n) {
    if (n.g === undefined) return D.createTextNode(n.x);
    var el = n.g === "key" ? h("span.phx-au-inert") : D.createElement(n.g);
    if (n.c) n.c.split(" ").forEach(function (c) { el.classList.add(c); });
    (n.k || []).forEach(function (m) { el.appendChild(build(m)); });
    return el;
  }

  /* ---------- laying the changes on a page, as Phaistos shows it and as its parts arrive ---------- */
  function unrewrite(el) {
    var was = el.querySelector(":scope > .phx-au-was, .phx-au-was"), mine = el.querySelector(".phx-au-own.phx-au-rw");
    if (mine) mine.remove();
    if (was) { var tn = was.firstChild; if (tn) was.parentNode.replaceChild(tn, was); else was.remove(); }
  }
  function rewriteOn(el, to) {
    var mine = el.querySelector(".phx-au-own.phx-au-rw"), was = el.querySelector(".phx-au-was");
    if (mine && was) {
      /* words Phaistos or its language system put back beside the rewriting go with the words kept aside */
      var stray = []; (function w(n) { for (var c = n.firstChild; c; c = c.nextSibling) { if (c === mine || c === was) continue; if (c.nodeType === 3 && c.nodeValue.trim()) stray.push(c); else if (c.nodeType === 1 && c.getAttribute("aria-hidden") !== "true") w(c); } })(el);
      stray.forEach(function (t) { was.appendChild(t); });
      if (mine.textContent !== to) mine.textContent = to; return true;
    }
    if (mine) mine.remove();
    var tn = textNode(el); if (!tn) return false;
    var was = h("span.phx-au-was"); tn.parentNode.insertBefore(was, tn); was.appendChild(tn);
    was.parentNode.insertBefore(h("span.phx-au-own.phx-au-rw", null, to), was.nextSibling);
    return true;
  }
  function lookOn(el, st) {
    ["font-size", "font-weight", "text-align", "color"].forEach(function (p) { el.style.removeProperty(p); });
    el.removeAttribute("data-phx-look"); if (!st) return;
    if (st.size) { var base = parseFloat(getComputedStyle(el).fontSize) || 16; el.style.setProperty("font-size", (base * parseFloat(st.size)).toFixed(1) + "px", "important"); }
    if (st.weight) el.style.setProperty("font-weight", st.weight, "important");
    if (st.align) el.style.setProperty("text-align", st.align, "important");
    if (st.color) el.style.setProperty("color", "var(--phxau-" + st.color + ")", "important");
    el.setAttribute("data-phx-look", "1");
  }
  function opKey(o) { return o.t + "|" + o.at + "|" + o.path; }
  function one(o) {
    var el = find(o.path); if (!el || (o.sig && sig(el) !== o.sig)) return false;
    if (o.t === "text") { if (!el.getAttribute("data-phx-sig")) el.setAttribute("data-phx-sig", o.sig); if (o.lang === lang()) rewriteOn(el, o.to); else unrewrite(el); }
    else if (o.t === "hide") el.setAttribute("data-phx-hidden", "1");
    else if (o.t === "move") {
      var p = el.parentElement, key = opKey(o), done = false;
      Array.prototype.forEach.call(p.children, function (c) { if (c.__phxMv && c.__phxMv[key]) done = true; });
      if (done) return true;
      var s = el; do { s = o.dir < 0 ? s.previousElementSibling : s.nextElementSibling; } while (s && s.hasAttribute("data-phx-hidden"));
      if (!s) return false;
      if (!el.__phxHome) el.__phxHome = { parent: p, next: el.nextElementSibling };
      p.insertBefore(el, o.dir < 0 ? s : s.nextSibling); el.__phxMv = el.__phxMv || {}; el.__phxMv[key] = 1;
    }
    else if (o.t === "add" || o.t === "paste") {
      var ex = root().querySelector('[data-phx-add="' + o.id + '"]');
      if (ex) { if (o.t === "add" && ex.textContent !== o.text) ex.textContent = o.text; return true; }
      var n = o.t === "add" ? h("p.phx-au-add.phx-au-own", null, o.text) : build(o.snap);
      if (o.t === "paste") n.classList.add("phx-au-copy");
      n.setAttribute("data-phx-add", o.id); n.setAttribute("data-phx-sig", "add:" + o.id);
      el.parentElement.insertBefore(n, el.nextSibling);
    }
    else if (o.t === "look") lookOn(el, o.style);
    return true;
  }
  function lay() {
    var v = root(); if (!v || P.edit) return;
    P.pg = pageOf(v); if (SKIP[P.pg]) return;
    S.page.forEach(function (o) { if (o.pg === P.pg) { try { one(o); } catch (e) { } } });
    if (P.mo) P.mo.takeRecords();
  }
  function watch() {
    var v = root(); if (!v || !W.MutationObserver) return;
    if (P.mo && P.moRoot === v) return; if (P.mo) P.mo.disconnect();
    var timer = 0; P.mo = new MutationObserver(function () { clearTimeout(timer); timer = setTimeout(lay, 90); });
    P.mo.observe(v, { childList: true, subtree: true }); P.moRoot = v;
  }
  function shownPage() { endEdit(false); unchoose(); lift(null); lay(); watch(); if (P.dock) paint(); }

  /* ---------- keeping a change ---------- */
  function say(text, tone) {
    if (P.toast && P.toast.parentNode) P.toast.remove();
    var t = h("div.phx-au-toast" + (tone ? "." + tone : ""), { role: tone === "bad" ? "alert" : "status" }, text); D.body.appendChild(t); P.toast = t;
    setTimeout(function () { if (t.parentNode) t.remove(); }, tone === "bad" ? 6000 : 3200);
  }
  function keep(next, msg) {
    if (next.length > MAX) { say(L("The page holds {n} changes, its most. Take some back to make more.", { n: MAX })); return false; }
    var before = list(); S.page = cleanOps(next);
    if (!store()) { S.page = before; return false; }
    P.undo.push(before); if (P.undo.length > 60) P.undo.shift();
    if (msg) say(msg, "good"); if (P.dock) paint(); return true;
  }
  function base(el, ty) { return { t: ty, pg: P.pg, path: pathOf(el), sig: sig(el), kd: kind(el), w: short(words(el), 80), at: Date.now() }; }
  function samePart(a, b) { return a.pg === b.pg && a.path === b.path && a.sig === b.sig; }
  function record(o) {
    if (!o.path) { say(L("The studio cannot change this part.")); return false; }
    var next = list();
    if (o.t === "look") next = next.filter(function (x) { return !(x.t === "look" && samePart(x, o)); });
    if (!(o.t === "look" && !Object.keys(o.style || {}).length)) next.push(o);
    var ok = keep(next, L("Kept on this device.")); if (ok) lay(); return ok;
  }
  function undo() {
    var prev;
    if (P.undo.length) prev = P.undo.pop();
    else { var all = list(); if (!all.length) { say(L("Nothing to undo.")); return; } var last = 0; all.forEach(function (o, i) { if (o.at >= all[last].at) last = i; }); all.splice(last, 1); prev = all; }
    var hadMove = S.page.some(function (o) { return o.t === "move"; });
    S.page = cleanOps(prev); store(); say(L("The last change is taken back."), "good");
    resetPage(hadMove); if (P.dock) paint();
  }
  function takeBack(i) {
    var next = list(); if (i < 0 || i >= next.length) return;
    var hadMove = next[i].t === "move"; next.splice(i, 1);
    S.page = cleanOps(next); store(); say(L("Taken back."), "good"); resetPage(hadMove); if (P.dock) paint();
  }
  function takeAll() {
    if (!S.page.length) return;
    if (!W.confirm(L("Take back every change on the page? Every page goes back to how Phaistos builds it."))) return;
    var hadMove = S.page.some(function (o) { return o.t === "move"; });
    P.undo.push(list()); S.page = []; store(); say(L("Taken back."), "good"); resetPage(hadMove); if (P.dock) paint();
  }
  /* a page laid again: what the studio added goes, what it set aside comes back, its looks and words are Phaistos's own again;
     a part moved goes back when Phaistos draws the page again, so the page is shown again first */
  function resetPage(hadMove) {
    endEdit(false); unchoose();
    D.querySelectorAll("section.section [data-phx-add]").forEach(function (x) { x.remove(); });
    D.querySelectorAll("section.section [data-phx-hidden]").forEach(function (x) { x.removeAttribute("data-phx-hidden"); });
    D.querySelectorAll("section.section [data-phx-look]").forEach(function (x) { lookOn(x, null); });
    D.querySelectorAll("section.section .phx-au-rw").forEach(function (x) { var p = x.parentElement; if (p) unrewrite(p); });
    if (hadMove) {
      D.querySelectorAll("section.section *").forEach(function (x) {
        if (!x.__phxMv || !x.__phxHome) return;
        var hm = x.__phxHome; if (hm.parent && hm.parent.isConnected) hm.parent.insertBefore(x, hm.next && hm.next.parentNode === hm.parent ? hm.next : null);
        x.__phxMv = null;
      });
    }
    lay();
  }

  /* ---------- lifting and choosing ---------- */
  function lift(e) { if (P.up === e) return; if (P.up) P.up.classList.remove("phx-au-up"); P.up = e || null; if (e) e.classList.add("phx-au-up"); }
  function choose(e) { if (P.ch) P.ch.classList.remove("phx-au-ch"); P.ch = e || null; closeLook(); if (e) { e.classList.add("phx-au-ch"); bar(); place(); } else if (P.bar) P.bar.hidden = true; }
  function unchoose() { choose(null); }
  var KEYS = [["around", "Around it", "Choose the part around this one"], ["rewrite", "Rewrite"], ["copy", "Copy"], ["cut", "Cut"], ["paste", "Paste"], ["delete", "Delete"],
    ["up", "↑", "Move up"], ["down", "↓", "Move down"], ["add", "Add after"], ["look", "Look"], ["done", "Done"]];
  function bar() {
    if (P.bar && P.bar.getAttribute("data-lang") !== lang()) { P.bar.remove(); P.bar = null; }
    if (!P.bar) {
      P.bar = h("div#phxAuBar.phx-au-bar", { role: "toolbar", "aria-label": L("Change this part"), "data-lang": lang() }, [h("span.phx-au-what")].concat(KEYS.map(function (k) {
        var label = k[1] === "↑" || k[1] === "↓" ? k[1] : L(k[1]), tip = k[2] ? L(k[2]) : label;
        return h("button.phx-au-k", { type: "button", "data-a": k[0], title: tip, "aria-label": tip, onclick: function (ev) { ev.preventDefault(); ev.stopPropagation(); act(k[0]); } }, label);
      })));
      D.body.appendChild(P.bar);
    }
    P.bar.hidden = false; P.bar.querySelector(".phx-au-what").textContent = P.ch ? partName(P.ch) : "";
    return P.bar;
  }
  function right() { return P.dock ? P.dock.getBoundingClientRect().left : W.innerWidth; }
  function place() {
    if (!P.bar || P.bar.hidden || !P.ch || !P.ch.isConnected) return;
    var lim = right(); P.bar.style.maxWidth = Math.max(240, lim - 24) + "px";
    var r = P.ch.getBoundingClientRect(), bh = P.bar.offsetHeight || 48, bw = P.bar.offsetWidth || 520;
    var y = r.top - bh - 12; if (y < 48) y = Math.min(W.innerHeight - bh - 8, r.bottom + 12);
    var v = root(), left = v ? Math.max(8, v.getBoundingClientRect().left) : 8;
    var x = Math.max(left, Math.min(lim - bw - 12, r.left)); if (x + bw > lim - 4) x = Math.max(8, lim - bw - 12);
    P.bar.style.top = Math.round(y) + "px"; P.bar.style.left = Math.round(x) + "px";
    if (P.look) placeLook();
  }
  function act(a) {
    var el = P.ch; if (!el || !el.isConnected) { unchoose(); return; }
    var v = root();
    if (a === "done") { unchoose(); return; }
    if (a === "around") {
      var up = el.parentElement ? el.parentElement.closest(PART) : null;
      while (up && up !== v && v.contains(up) && rec(up)) up = up.parentElement ? up.parentElement.closest(PART) : null;
      if (!up || up === v || !v.contains(up)) { say(L("This is the largest part here.")); return; }
      choose(up); return;
    }
    if (a === "rewrite") { rewrite(el); return; }
    if (a === "copy" || a === "cut") {
      var snap = snapOf(el); if (!snap || !snap.g) { say(L("The studio cannot change this part.")); return; }
      P.clip = { snap: snap };
      if (a === "cut") { if (record(base(el, "hide"))) { say(L("Cut. Choose a part, then press Paste to place it after.")); unchoose(); } }
      else say(L("Copied. Choose a part, then press Paste to place the copy after it."));
      return;
    }
    if (a === "paste") { if (!P.clip) { say(L("Copy or cut a part first.")); return; } var o = base(el, "paste"); o.id = uid(); o.snap = copy(P.clip.snap); record(o); return; }
    if (a === "delete") { if (record(base(el, "hide"))) unchoose(); return; }
    if (a === "up" || a === "down") {
      var s = el; do { s = a === "up" ? s.previousElementSibling : s.nextElementSibling; } while (s && s.hasAttribute("data-phx-hidden"));
      if (!s) { say(L(a === "up" ? "This part is already first." : "This part is already last.")); return; }
      if (!el.__phxHome) el.__phxHome = { parent: el.parentElement, next: el.nextElementSibling };
      var m = base(el, "move"); m.dir = a === "up" ? -1 : 1; record(m); place(); return;
    }
    if (a === "add") { addAfter(el); return; }
    if (a === "look") { if (P.look) closeLook(); else openLook(el); }
  }

  /* ---------- rewriting where it stands, and the owner's own words after a part: Enter keeps them, Escape gives them back ---------- */
  function editKeys(box) {
    box.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); e.stopPropagation(); endEdit(true); } else if (e.key === "Escape") { e.preventDefault(); e.stopPropagation(); endEdit(false); } });
    setTimeout(function () { try { box.focus(); var r = D.createRange(); r.selectNodeContents(box); var s = getSelection(); s.removeAllRanges(); s.addRange(r); } catch (e) { } }, 20);
  }
  function rewrite(el) {
    var mine = el.classList.contains("phx-au-add");
    var w = words(el);
    if (!mine && (/\d/.test(w) || rec(el))) { say(L("These words come from your own work or from the moment, so the studio leaves them as they are. Phaistos's own words can be rewritten.")); return; }
    var target = mine ? el : (el.querySelector(".phx-au-own.phx-au-rw") || null), path = pathOf(el);
    if (!path) { say(L("The studio cannot change this part.")); return; }
    var start;
    if (!target) { var tn = textNode(el); if (!tn) { say(L("Choose the words themselves to rewrite them.")); return; } start = shownOf(tn).trim(); rewriteOn(el, start); target = el.querySelector(".phx-au-own.phx-au-rw"); }
    else start = target.textContent;
    target.setAttribute("contenteditable", "plaintext-only"); target.setAttribute("spellcheck", "true"); target.classList.add("phx-au-editing");
    P.edit = { el: el, box: target, was: start, sig: sig(el), path: path, kd: kind(el), w: short(w, 80), mine: mine, fresh: !mine && !el.__phxRw };
    if (P.bar) P.bar.hidden = true; editKeys(target);
  }
  function addAfter(el) {
    var anchor = base(el, "add"); if (!anchor.path) { say(L("The studio cannot change this part.")); return; }
    var box = h("p.phx-au-add.phx-au-own.phx-au-new", { contenteditable: "plaintext-only", spellcheck: "true", "data-ph": L("Write your words, then press Enter") });
    el.parentElement.insertBefore(box, el.nextSibling); P.edit = { el: el, box: box, add: anchor }; if (P.bar) P.bar.hidden = true; editKeys(box);
  }
  function endEdit(keepIt) {
    var ed = P.edit; if (!ed) return; P.edit = null;
    var to = ed.box.textContent.replace(/\s+/g, " ").trim();
    ed.box.removeAttribute("contenteditable"); ed.box.classList.remove("phx-au-editing");
    if (ed.add) { if (ed.box.parentNode) ed.box.parentNode.removeChild(ed.box); if (keepIt && to) { var o = ed.add; o.id = uid(); o.text = to; o.at = Date.now(); record(o); } if (P.mo) P.mo.takeRecords(); return; }
    if (P.mo) P.mo.takeRecords();
    if (P.ch === ed.el && P.bar) { P.bar.hidden = false; place(); }
    if (!keepIt || !to || to === ed.was) {
      if (ed.mine) ed.box.textContent = ed.was;
      else { /* the words as they were: Phaistos's own, or the rewriting kept before */ var had = S.page.some(function (x) { return x.t === "text" && x.pg === P.pg && x.path === ed.path && x.lang === lang(); }); if (had) ed.box.textContent = ed.was; else unrewrite(ed.el); }
      return;
    }
    var next = list();
    if (ed.mine) { var id = ed.el.getAttribute("data-phx-add"); next.forEach(function (x) { if (x.t === "add" && x.id === id) x.text = to; }); keep(next, L("Kept on this device.")); return; }
    if (!ed.el.getAttribute("data-phx-sig")) ed.el.setAttribute("data-phx-sig", ed.sig);
    var op = { t: "text", pg: P.pg, path: ed.path, sig: ed.sig, kd: ed.kd, w: ed.w, lang: lang(), to: to, at: Date.now() };
    next = next.filter(function (x) { return !(x.t === "text" && samePart(x, op) && x.lang === op.lang); }); next.push(op);
    keep(next, L("Kept on this device.")); lay();
  }

  /* ---------- the look: size, weight, alignment and colour, in Phaistos's antique gold and lapis blue, by day and by night ---------- */
  function lookOf(el) { var me = { pg: P.pg, path: pathOf(el), sig: sig(el) }, st = {}; S.page.forEach(function (x) { if (x.t === "look" && samePart(x, me)) st = x.style || {}; }); return st; }
  function closeLook() { if (P.look) { P.look.remove(); P.look = null; } }
  function openLook(el) {
    closeLook(); var cur = lookOf(el);
    function row(label, k, opts) {
      return h("div.phx-au-row", null, [h("span.phx-au-lab", null, L(label))].concat(opts.map(function (x) {
        var on = (cur[k] || "") === x[0];
        return h("button.phx-au-k" + (on ? ".on" : ""), { type: "button", "aria-pressed": String(on), "data-k": k, "data-v": x[0], onclick: function (ev) { ev.preventDefault(); ev.stopPropagation(); setLook(el, k, x[0]); } },
          k === "color" && x[0] ? [h("span.phx-au-sw.phx-au-sw-" + x[0], { "aria-hidden": "true" }), L(x[1])] : L(x[1]));
      })));
    }
    P.look = h("div#phxAuLook.phx-au-look", { role: "group", "aria-label": L("Look") }, [
      row("Size", "size", [["0.85", "Smaller"], ["", "As built"], ["1.15", "Larger"], ["1.3", "Larger still"], ["1.5", "Largest"]]),
      row("Weight", "weight", [["", "As built"], ["400", "Regular"], ["700", "Bold"]]),
      row("Alignment", "align", [["", "As built"], ["left", "Left"], ["center", "Centre"], ["right", "Right"]]),
      row("Colour", "color", [["", "As built"], ["gold", "Antique gold"], ["blue", "Lapis blue"], ["ink", "Ink"], ["soft", "Soft ink"]])]);
    D.body.appendChild(P.look); placeLook();
  }
  function setLook(el, k, v) {
    var st = copy(lookOf(el)); if (v) st[k] = v; else delete st[k];
    var o = base(el, "look"); o.style = st;
    if (record(o)) { lookOn(el, Object.keys(st).length ? st : null); openLook(el); place(); }
  }
  /* the panel opens on the side of the bar away from the part; where there is no room there, past the part; never over the bar's keys */
  function placeLook() {
    if (!P.look || !P.bar || P.bar.hidden) return;
    var r = P.bar.getBoundingClientRect(), pr = P.ch ? P.ch.getBoundingClientRect() : r, hgt = P.look.offsetHeight, w = P.look.offsetWidth, lim = right(), top = 48, bot = W.innerHeight - 8, y = null;
    var tries = r.bottom <= pr.top + 1 ? [r.top - hgt - 8, pr.bottom + 8, r.bottom + 8] : [r.bottom + 8, pr.top - hgt - 8, r.top - hgt - 8];
    for (var i = 0; i < tries.length && y === null; i++) if (tries[i] >= top && tries[i] + hgt <= bot) y = tries[i];
    if (y === null) y = Math.max(8, bot - hgt);
    P.look.style.top = Math.round(y) + "px"; P.look.style.left = Math.round(Math.max(8, Math.min(lim - w - 12, r.left))) + "px";
  }

  /* ---------- the studio's panel: The page, Changes and Versions, beside the page ---------- */
  function pageName(pg) {
    var b = D.querySelector('nav.dock .nav-btn[data-page="' + pg + '"]'); var w = b ? words(b) : "";
    return w ? L(w) : (pg.charAt(0).toUpperCase() + pg.slice(1));
  }
  function outer(box) {
    var out = [];
    (function scan(n, depth) { for (var c = n.firstElementChild; c && out.length < 40; c = c.nextElementSibling) { if (rec(c) || c.classList.contains("phx-au-was")) continue; if (c.matches(PART)) { if (words(c) || c.hasAttribute("data-phx-hidden")) out.push(c); } else if (depth < 6) scan(c, depth + 1); } })(box, 0);
    return out;
  }
  function topParts() {
    var v = root(); if (!v) return [];
    var parts = outer(v);
    for (var g = 0; g < 4 && parts.length < 4; g++) {
      var big = null; parts.forEach(function (p) { if (!p.hasAttribute("data-phx-hidden") && (!big || p.getBoundingClientRect().height > big.getBoundingClientRect().height)) big = p; });
      var inner = big ? outer(big) : []; if (inner.length < 2) break;
      var i = parts.indexOf(big); parts = parts.slice(0, i).concat(inner, parts.slice(i + 1));
    }
    return parts.slice(0, 40);
  }
  function opPart(o) {
    var sg = o.sig || "", w = "";
    if (/^en:/.test(sg)) w = L(sg.slice(3)); else if (/^in:/.test(sg)) w = L(sg.slice(3));
    else if (/^#/.test(sg)) { var e = D.getElementById(sg.slice(1)); w = e ? shown(e) : L(o.w || ""); }
    else if (/^has:#/.test(sg)) { var e2 = D.getElementById(sg.slice(5)); w = e2 ? shown(e2) : (o.w || ""); }
    else w = o.w || "";
    return L(KNAME[o.kd || "part"]) + (w ? " " + q(short(String(w), 40)) : "");
  }
  function opWhat(o) {
    var part = opPart(o);
    if (o.t === "text") return L("Rewritten: {part} ({lang})", { part: part, lang: langName(o.lang) });
    if (o.t === "move") return L(o.dir < 0 ? "Moved up: {part}" : "Moved down: {part}", { part: part });
    return L({ hide: "Deleted: {part}", add: "Your words after {part}", paste: "A copy after {part}", look: "A new look: {part}" }[o.t], { part: part });
  }
  var LNAMES = { en: "English", fr: "French", ht: "Kreyòl", es: "Spanish", pt: "Portuguese", it: "Italian", nl: "Dutch", de: "German" };
  function langName(c) { try { var i = IngLang.info(c); if (i && (i.n || i.name)) return i.n || i.name; } catch (e) { } return L(LNAMES[c] || c); }
  function when(at) { try { return new Date(at).toLocaleString(W.IngLang && IngLang.loc ? IngLang.loc() : undefined, { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" }); } catch (e) { return ""; } }
  function paint() {
    var d = P.dock; if (!d) return; U(d);
    var skip = !!SKIP[P.pg];
    d.appendChild(h("div.phx-au-dh", null, [h("span.phx-au-seal", { "aria-hidden": "true" }, svg(PEN)), h("div.phx-au-dt", null, [h("h2", null, L("Author Studio")), h("p.phx-au-pg", null, pageName(P.pg))]),
      h("button.phx-au-k.primary#phxAuDone", { type: "button", onclick: close }, L("Done"))]));
    var tabs = h("div.phx-au-tabs", { role: "tablist" }, [["page", "The page"], ["changes", "Changes"], ["versions", "Versions"]].map(function (x) {
      return h("button.phx-au-tab", { type: "button", role: "tab", "aria-selected": String(P.room === x[0]), "data-r": x[0], onclick: function () { P.room = x[0]; paint(); } }, L(x[1]));
    }));
    d.appendChild(tabs);
    if (P.room === "page") {
      d.appendChild(h("p.phx-au-hint", null, skip ? L("The apps inside Phaistos keep their own words. Choose another page in the side bar.") : L("Point at a part to lift it; press it to choose it. The bar beside it holds every change.")));
      d.appendChild(h("div.phx-au-dk", null, [h("button.phx-au-k#phxAuUndo", { type: "button", disabled: P.undo.length || S.page.length ? null : "", onclick: undo }, L("Undo"))]));
      if (skip) return;
      var ol = h("ol.phx-au-parts#phxAuParts");
      topParts().forEach(function (p) {
        var hidden = p.hasAttribute("data-phx-hidden");
        ol.appendChild(h("li" + (hidden ? ".off" : ""), null, [
          h("button.phx-au-name", { type: "button", disabled: hidden ? "" : null, onclick: function () { try { p.scrollIntoView({ block: "center" }); } catch (e) { } choose(p); } }, partName(p)),
          h("span.phx-au-pk", null, hidden ? h("button.phx-au-k.sm", { type: "button", onclick: function () { bringBack(p); } }, L("Bring back")) : [
            h("button.phx-au-k.sm", { type: "button", title: L("Move up"), "aria-label": L("Move up"), onclick: function () { choose(p); act("up"); } }, "↑"),
            h("button.phx-au-k.sm", { type: "button", title: L("Move down"), "aria-label": L("Move down"), onclick: function () { choose(p); act("down"); } }, "↓"),
            h("button.phx-au-k.sm", { type: "button", onclick: function () { choose(p); act("delete"); } }, L("Delete"))])]));
      });
      d.appendChild(h("section.phx-au-blk", null, [h("h3", null, L("Parts of this page")), ol]));
      var cl = h("ol.phx-au-log#phxAuLog"), n = 0;
      S.page.forEach(function (o, i) { if (o.pg !== P.pg) return; n++; cl.insertBefore(h("li", null, [h("span.phx-au-lw", null, opWhat(o)), h("button.phx-au-k.sm", { type: "button", onclick: function () { takeBack(i); } }, L("Take back"))]), cl.firstChild); });
      if (!n) cl.appendChild(h("li.phx-au-none", null, L("No change on this page yet.")));
      d.appendChild(h("section.phx-au-blk", null, [h("h3", null, L("Changes on this page")), cl]));
    } else if (P.room === "changes") {
      var all = S.page;
      d.appendChild(h("p.phx-au-hint", null, L("Every change made on the page, page by page, newest first. Each can be taken back.")));
      if (!all.length) d.appendChild(h("p.phx-au-none", null, L("No change yet: every page is as Phaistos builds it.")));
      var seen = []; all.forEach(function (o) { if (seen.indexOf(o.pg) < 0) seen.push(o.pg); });
      seen.forEach(function (pg) {
        var ol2 = h("ol.phx-au-log");
        all.forEach(function (o, i) { if (o.pg !== pg) return; ol2.insertBefore(h("li", null, [h("span.phx-au-lw", null, opWhat(o)), h("span.phx-au-lt", null, o.at ? when(o.at) : ""), h("button.phx-au-k.sm", { type: "button", onclick: function () { takeBack(i); } }, L("Take back"))]), ol2.firstChild); });
        d.appendChild(h("section.phx-au-blk", null, [h("h3", null, h("button.phx-au-name", { type: "button", onclick: function () { try { W.go(pg); } catch (e) { } } }, pageName(pg))), ol2]));
      });
      d.appendChild(h("div.phx-au-dk", null, [h("button.phx-au-k#phxAuUndoLast", { type: "button", disabled: all.length ? null : "", onclick: undo }, L("Undo the last change")),
        h("button.phx-au-k.danger#phxAuTakeAll", { type: "button", disabled: all.length ? null : "", onclick: takeAll }, L("Take back every change"))]));
    } else {
      d.appendChild(h("p.phx-au-hint", null, L("Keep the studio as it stands, to come back to it later. Phaistos keeps the last twelve.")));
      d.appendChild(h("div.phx-au-dk", null, [h("button.phx-au-k.primary#phxAuKeepV", { type: "button", onclick: keepVersion }, L("Keep this version"))]));
      var vl = h("ol.phx-au-log#phxAuVersions");
      if (!S.versions.length) vl.appendChild(h("li.phx-au-none", null, L("No version kept yet.")));
      S.versions.forEach(function (v, i) {
        vl.appendChild(h("li", null, [h("span.phx-au-lw", null, (v.name || when(v.at)) + " · " + L(v.page.length === 1 ? "1 change" : "{n} changes", { n: v.page.length })),
          h("button.phx-au-k.sm", { type: "button", onclick: function () { comeBack(i); } }, L("Come back to it")), h("button.phx-au-k.sm", { type: "button", onclick: function () { S.versions.splice(i, 1); store(); paint(); } }, L("Remove"))]));
      });
      d.appendChild(h("section.phx-au-blk", null, [h("h3", null, L("Versions")), vl]));
    }
  }
  function U(n) { while (n.firstChild) n.removeChild(n.firstChild); }
  function keepVersion() { S.versions.unshift({ at: Date.now(), name: when(Date.now()), page: list() }); S.versions = S.versions.slice(0, VMAX); store(); say(L("This version is kept."), "good"); paint(); }
  function comeBack(i) {
    var v = S.versions[i]; if (!v) return;
    var hadMove = S.page.some(function (o) { return o.t === "move"; });
    S.versions.unshift({ at: Date.now(), name: L("Before coming back") + " · " + when(Date.now()), page: list() }); S.versions = S.versions.slice(0, VMAX);
    P.undo.push(list()); S.page = cleanOps(v.page); store(); say(L("The studio is as it was in that version."), "good"); resetPage(hadMove || v.page.some(function (o) { return o.t === "move"; })); paint();
  }
  function bringBack(p) { var me = { pg: P.pg, path: pathOf(p), sig: sig(p) }, i = -1; S.page.forEach(function (x, j) { if (x.t === "hide" && samePart(x, me)) i = j; }); if (i >= 0) takeBack(i); }

  /* ---------- opening and closing ---------- */
  function over(e) { if (!P.edit) lift(partOf(e.target)); }
  function out(e) { var v = root(); if (!e.relatedTarget || !v || !v.contains(e.relatedTarget)) lift(null); }
  function hold(e) { var v = root(); if (!v || !v.contains(e.target) || (P.edit && P.edit.box.contains(e.target))) return; e.preventDefault(); e.stopPropagation(); }
  function press(e) {
    var v = root(); if (!v || !v.contains(e.target)) return;
    if (P.edit && P.edit.box.contains(e.target)) return;
    e.preventDefault(); e.stopPropagation(); if (e.type !== "click") return;
    if (P.edit) { endEdit(true); return; }
    var p = partOf(e.target); if (p) choose(p); else unchoose();
  }
  function key(e) { if (e.key !== "Escape" || P.edit) return; if (P.look) closeLook(); else if (P.ch) unchoose(); else return; e.preventDefault(); e.stopPropagation(); }
  var EV = [["mouseover", over], ["mouseout", out], ["mousedown", hold], ["click", press], ["dblclick", press], ["submit", hold], ["keydown", key]];
  function open() {
    if (P.open) return; P.open = true; D.documentElement.classList.add("phx-au-on");
    EV.forEach(function (x) { D.addEventListener(x[0], x[1], true); });
    W.addEventListener("scroll", place, { passive: true }); W.addEventListener("resize", place);
    P.dock = h("aside#phxAu.phx-au", { "aria-label": L("Author Studio") }); D.body.appendChild(P.dock);
    P.pg = pageOf(root()); lay(); watch(); paint();
  }
  function close() {
    if (!P.open) return; endEdit(false); unchoose(); lift(null);
    P.open = false; D.documentElement.classList.remove("phx-au-on");
    EV.forEach(function (x) { D.removeEventListener(x[0], x[1], true); });
    W.removeEventListener("scroll", place); W.removeEventListener("resize", place);
    if (P.dock) { P.dock.remove(); P.dock = null; } if (P.bar) { P.bar.remove(); P.bar = null; }
  }
  P.start = open; P.stop = close; P.list = list; P.undoLast = undo; P.takeBack = takeBack; P.store = function () { return copy(S); };

  /* ---------- joining Phaistos: the top bar's key, each page as it is shown, each language as it is chosen ---------- */
  function join() {
    try { if (W.IngLang && IngLang.skip) IngLang.skip(".phx-au-own, .phx-au-own *"); } catch (e) { }
    var tools = D.getElementById("topTools"), disp = D.getElementById("displayBtn");
    if (tools && !D.getElementById("phxAuKey")) {
      var k = h("button.cl-key#phxAuKey", { type: "button", title: "Author Studio", "aria-label": "Author Studio", onclick: function () { if (P.open) close(); else open(); } }, [svg(PEN), "Author Studio"]);
      tools.insertBefore(k, disp && disp.parentNode === tools ? disp : tools.firstChild);
    }
    if (typeof W.go === "function" && !W.go.__phxAu) {
      var og = W.go; W.go = function () { var r = og.apply(this, arguments); setTimeout(shownPage, 0); return r; }; W.go.__phxAu = 1;
      Object.keys(og).forEach(function (k2) { if (!(k2 in W.go)) W.go[k2] = og[k2]; });
    }
    if (W.IngLang && typeof IngLang.set === "function" && !IngLang.set.__phxAu) {
      var os = IngLang.set; IngLang.set = function () { var r = os.apply(this, arguments); setTimeout(function () { lay(); if (P.dock) paint(); if (P.ch) bar(); }, 60); return r; }; IngLang.set.__phxAu = 1;
    }
    /* a language chosen by Phaistos's own menus: the page's language mark changes */
    if (W.MutationObserver) new MutationObserver(function () { setTimeout(function () { lay(); if (P.dock) paint(); }, 60); }).observe(D.documentElement, { attributes: true, attributeFilter: ["lang"] });
    lay(); watch();
  }
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", function () { setTimeout(join, 400); }); else setTimeout(join, 400);
})();

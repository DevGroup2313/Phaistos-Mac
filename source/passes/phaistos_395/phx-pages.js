/* Phaistos's paid pages (Phaistos 3.95, 29 December 2026).
   The owner's words (28 December 2026): "I want you to also add the the different payable tiers inside of Phaistos for its premium
   features such as the Vesta, Ingenia, and Memoria pages as well as the Adamas pages." Her answers: each page on its own, or Plus
   (Vesta and Memoria), or Pro (all four, for less): "I want a combination of Option A and C"; once to keep or each month: "Both";
   keys she signs, the stores and a checkout: "I want all three built-in for me to choose from". Of the preview (29 December 2026):
   "I approve of the previews, please build them into the app", and "I want to possibly do a redesign or restructure of the paid pages
   later".

   What it does:
   - Nothing is sold until the owner says so. The sheet this version carries (SHEET, from pages395.json) says selling is off, so every
     page stays open for everyone, as before. A version built with selling on closes Vesta, Memoria, Ingenia and Adamas on a device
     that holds no key opening them; a device that holds the owner key stays open.
   - A closed page shows the plaque approved on 29 December in place of its contents (its 3D head rests meanwhile): the page alone,
     Plus where the page is in it, and Pro; once to keep or each month; then the ways to pay that are switched on, or a key.
   - A key is a small file signed with the owner key (ECDSA P-256 over the canonical form of its body, as the owner's permissions are),
     checked on the device with the public keys this page carries (OWNER). Nothing is sent anywhere.
   - Settings, in its Ownership room: Your pages (what is open, the keys on this device); and, only where the owner key was brought in
     (its own file, opened once with its password, kept in this app's own store), Selling these pages: See Phaistos as a buyer, the
     prices kept as a draft on the device, the ways to pay, and Make a key (for a name, what it opens, for good or until a date),
     signed and saved as a file to give.
   - The stores need the owner's developer accounts and each app's own purchase code: their row says so and cannot be switched on yet.
     A checkout on the web opens the owner's checkout in the browser; she then sends the buyer a key.
   Each look has its own colours (Sky and Blush, by Day and by Night). Calm at rest, raised under the pointer, seated when pressed.
   window.PhxPages: state(), locked(page), check(file), paint() */
(function () {
  "use strict";
  var W = window, D = document;
  if (W.PhxPages) return;
  var SHEET = __PHX_PAGES_SHEET__;
  var OWNER = __PHX_PAGES_OWNER__;
  var PAGES = ["focus", "memoria", "folders", "build"], PLUS = ["focus", "memoria"];
  var NAMES = { focus: "Vesta", memoria: "Memoria", folders: "Ingenia", build: "Adamas" };
  var LEDE = {
    focus: "One step at a time, time you can see, a calm screen when you need it, and clear words.",
    memoria: "What Phaistos knows about you, and what it remembers from your chats, all kept on this device.",
    folders: "A folder for each of your apps: how you like to work on it, where you left off, and its conversations.",
    build: "Write a page and watch it run beside your code, fully offline."
  };
  var KIND = "phaistos-pages-key", OKIND = "offline-project-owner-key", REC = "phx-pages-owner";
  var VALID = [], OWN = null, SIGNER = null, SIGNER_AT = 0, BUYER = false, READY = { keys: false, owner: false };
  var VIEW = {}, SET = { view: "home" }, MADE_OPEN = false;

  /* ---------- words: Phaistos's words are written in English, and its language system gives each in the language chosen ---------- */
  function L(s, v) {
    var r = s;
    try { if (W.IngLang && IngLang.t) r = IngLang.t(s) || s; } catch (e) { }
    var bar = s.indexOf("|");
    if (r === s && bar > 0) r = s.slice(bar + 1);   /* a word with its context ("state|Open"): English shows the word alone */
    if (v) Object.keys(v).forEach(function (k) { r = r.split("{" + k + "}").join(v[k]); });
    return r;
  }
  function loc() { try { return W.IngLang && IngLang.loc ? IngLang.loc() : undefined; } catch (e) { return undefined; } }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function day(d) { d = d || new Date(); return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  var ISO = /^(\d{4})-(\d\d)-(\d\d)$/;
  function said(iso) {
    var m = ISO.exec(iso || ""); if (!m) return "";
    try { return new Date(+m[1], +m[2] - 1, +m[3]).toLocaleDateString(loc(), { day: "numeric", month: "long", year: "numeric" }); } catch (e) { return iso; }
  }
  function cur() { return (SHEET && SHEET.currency) || "GBP"; }
  function money(n) {
    try { return new Intl.NumberFormat(loc(), { style: "currency", currency: cur() }).format(n); } catch (e) { return cur() + " " + Number(n).toFixed(2); }
  }
  function symbol() {
    try { var p = new Intl.NumberFormat(loc(), { style: "currency", currency: cur() }).formatToParts(1); for (var i = 0; i < p.length; i++) if (p[i].type === "currency") return p[i].value; } catch (e) { }
    return cur();
  }
  function name(pg) { return NAMES[pg] || pg; }   /* her page names stay as they are in every language */
  function join(list) {
    list = list.slice();
    if (list.length < 2) return list.join("");
    var last = list.pop(), r = L("{a} and {b}", { a: list.join(", "), b: last });
    try { if (/^es/.test(IngLang.lang()) && /^(i|hi)(?!e)/i.test(last)) r = r.replace(/ y (?=\S+$)/, " e "); } catch (e) { }   /* Spanish: "e" before an i sound */
    return r;
  }
  function toast(t) { try { (W.ingToast || W.toast)(t); } catch (e) { } }
  function $(id) { return D.getElementById(id); }

  /* ---------- the pictures: the side bar's own icon for each page, Phaistos's line icons for the rest ---------- */
  var SV = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"';
  var ICO = {
    key: '<svg ' + SV + '><circle cx="8" cy="12" r="3.6"/><path d="M11.6 12H21"/><path d="M17.5 12v3"/><path d="M20.5 12v2.2"/></svg>',
    tick: '<svg ' + SV + ' stroke-width="2.4"><path d="M5.5 12.5l4 4 9-9.5"/></svg>',
    chev: '<svg class="pt-chev" ' + SV + '><path d="M9.5 6l6 6-6 6"/></svg>',
    card: '<svg ' + SV + '><rect x="3" y="5.5" width="18" height="13" rx="2.2"/><path d="M3 10h18"/><path d="M7 15h3"/></svg>',
    file: '<svg ' + SV + '><path d="M7 3.5h7l4 4V20a.5.5 0 0 1-.5.5h-10.5A.5.5 0 0 1 6.5 20V4a.5.5 0 0 1 .5-.5z"/><path d="M14 3.5V8h4"/><circle cx="10.5" cy="14" r="1.8"/><path d="M12.3 14H16"/></svg>',
    seal: '<svg ' + SV + '><path d="M12 3l2.2 2.2 3.1-.4.4 3.1L20 10l-1.6 2.7.6 3.1-3 .9-1.4 2.8L12 18.4 9.4 19.5 8 16.7l-3-.9.6-3.1L4 10l2.3-2.1.4-3.1 3.1.4z"/><path d="M9 11.8l2 2 4-4.2"/></svg>',
    restore: '<svg ' + SV + '><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4.5V9h4.5"/></svg>',
    lockS: '<svg ' + SV + '><rect x="5.5" y="10.5" width="13" height="9.5" rx="2"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></svg>',
    warn: '<svg ' + SV + '><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5v5.5"/><path d="M12 16.4v.1"/></svg>',
    back: '<svg ' + SV + '><path d="M14.5 6l-6 6 6 6"/></svg>'
  };
  var FALL = {
    focus: '<svg ' + SV + '><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/></svg>',
    memoria: '<svg ' + SV + '><path d="M12 4c-4 0-7 2.6-7 6.2 0 2.2 1.2 3.9 3 5V19l3-1.6h1c4 0 7-2.6 7-6.2S16 4 12 4z"/></svg>',
    folders: '<svg ' + SV + '><path d="M3.5 7.5a2 2 0 0 1 2-2h4l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/></svg>',
    build: '<svg ' + SV + '><path d="M8 6l-6 6 6 6"/><path d="M16 6l6 6-6 6"/></svg>'
  };
  function icon(pg) {
    var s = D.querySelector('.nav-btn[data-page="' + pg + '"] svg');
    if (s) { var c = s.cloneNode(true); c.removeAttribute("width"); c.removeAttribute("height"); c.removeAttribute("class"); c.setAttribute("aria-hidden", "true"); return c.outerHTML; }
    return FALL[pg];
  }
  function disc(inner, cls) { return '<span class="pt-disc' + (cls ? " " + cls : "") + '">' + inner + "</span>"; }

  /* ---------- what is kept: keys in Phaistos's own state (so they travel with its backups); the owner key in this app's own store ---------- */
  function kept() {
    var s = null; try { s = W.state && state.phxPages; } catch (e) { }
    if (!s || typeof s !== "object") s = {};
    if (!Array.isArray(s.keys)) s.keys = [];
    if (!Array.isArray(s.made)) s.made = [];
    if (!s.draft || typeof s.draft !== "object") s.draft = null;
    return s;
  }
  function keep(s) { try { if (W.state) { state.phxPages = s; saveState(); return true; } } catch (e) { } toast(L("This device would not keep the change.")); return false; }

  /* the sheet in force: the one this version carries, or, for the owner looking as a buyer, her own draft over it */
  function sheet() {
    var s = JSON.parse(JSON.stringify(SHEET));
    if (BUYER && OWN) {
      var d = kept().draft;
      if (d) {
        ["one", "plus", "pro"].forEach(function (k) { ["once", "month"].forEach(function (p) { var v = d.prices && d.prices[k] && +d.prices[k][p]; if (v > 0 && v < 100000) s.prices[k][p] = v; }); });
        s.ways.web = !!d.web; s.web = typeof d.addr === "string" ? d.addr : "";
      }
    }
    return s;
  }

  /* ---------- signatures (Web Crypto; the canonical form is PermitCore's, as the owner's permissions use it) ---------- */
  var TE = new TextEncoder();
  function b64u(u8) { var s = ""; for (var i = 0; i < u8.length; i++) s += String.fromCharCode(u8[i]); return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
  function unb64u(s) { s = String(s || "").replace(/-/g, "+").replace(/_/g, "/"); while (s.length % 4) s += "="; var b = atob(s), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; }
  function canon(v) { return W.PermitCore && PermitCore.canon ? PermitCore.canon(v) : JSON.stringify(v); }
  function subtle() { var c = W.crypto && W.crypto.subtle; if (!c) throw new Error("nocrypto"); return c; }
  function ownerOf(kid) { for (var i = 0; i < OWNER.length; i++) if (OWNER[i].kid === kid) return OWNER[i]; return null; }
  function verify(body, sig, jwk) {
    return subtle().importKey("jwk", { kty: jwk.kty, crv: jwk.crv, x: jwk.x, y: jwk.y, ext: true }, { name: "ECDSA", namedCurve: "P-256" }, false, ["verify"])
      .then(function (k) { return subtle().verify({ name: "ECDSA", hash: "SHA-256" }, k, unb64u(sig), TE.encode(canon(body))); });
  }
  function shapeOk(b) {
    if (!b || typeof b !== "object" || typeof b.n !== "string" || !/^[A-Za-z0-9_-]{8,32}$/.test(b.n)) return false;
    if (typeof b["for"] !== "string" || !b["for"].trim() || b["for"].length > 80) return false;
    if (!Array.isArray(b.opens) || !b.opens.length || b.opens.length > 4 || b.opens.some(function (p) { return PAGES.indexOf(p) < 0; })) return false;
    if (b.from != null && !ISO.test(b.from)) return false;
    if (b.until != null && !ISO.test(b.until)) return false;
    return true;
  }
  /* a key file: {kind, v, kid, key: {n, for, opens, plan, from, until, made, app}, sig} */
  function check(f) {
    try {
      if (!f || f.kind !== KIND || !shapeOk(f.key) || typeof f.sig !== "string") return Promise.resolve({ ok: false, why: "notkey" });
      var o = ownerOf(f.kid); if (!o) return Promise.resolve({ ok: false, why: "foreign" });
      return verify(f.key, f.sig, o.jwk).then(function (good) {
        if (!good) return { ok: false, why: "foreign" };
        var t = day(), k = f.key;
        if (k.from && t < k.from) return { ok: false, why: "notyet", d: k.from, key: k };
        if (k.until && t > k.until) return { ok: false, why: "ended", d: k.until, key: k };
        return { ok: true, key: k };
      }, function () { return { ok: false, why: "foreign" }; });
    } catch (e) { return Promise.resolve({ ok: false, why: "unread" }); }
  }
  function why(r) {
    if (r.why === "foreign") return L("Its signature does not match: it was changed, or it is not from the owner of Phaistos.");
    if (r.why === "ended") return L("It ended on {d}.", { d: said(r.d) });
    if (r.why === "notyet") return L("It begins on {d}.", { d: said(r.d) });
    if (r.why === "notkey") return L("This is not a key for Phaistos’s pages.");
    return L("This file could not be read.");
  }
  /* the keys kept here, checked again (their signatures once a start; their dates at every look) */
  function recheck() {
    var files = kept().keys.slice();
    return Promise.all(files.map(function (f) { return check(f).then(function (r) { return { f: f, r: r }; }); })).then(function (rs) {
      VALID = rs.filter(function (x) { return x.r.ok || x.r.why === "ended" || x.r.why === "notyet"; }).map(function (x) { return { file: x.f, key: x.f.key }; });
      READY.keys = true; after();
    }, function () { READY.keys = true; after(); });
  }
  function openBy(pg) {
    var t = day(), best = null;
    VALID.forEach(function (v) {
      var k = v.key; if (k.opens.indexOf(pg) < 0) return;
      if (k.from && t < k.from) return;
      if (k.until && t > k.until) return;
      if (!best || (best.until && (!k.until || k.until > best.until))) best = k;
    });
    return best;
  }
  function ownerLoad() {
    /* a store that does not answer (some private windows) never keeps the pages waiting: after four seconds, no owner key */
    setTimeout(function () { if (!READY.owner) { READY.owner = true; after(); } }, 4000);
    try {
      if (!W.PermitCore || !PermitCore._) { READY.owner = true; after(); return; }
      PermitCore._.get(REC).then(function (k) {
        OWN = (k && k.kind === OKIND && k.enc && ownerOf(k.kid)) ? k : null; READY.owner = true; after();
      }, function () { OWN = null; READY.owner = true; after(); });
    } catch (e) { READY.owner = true; after(); }
  }

  /* ---------- which pages are closed ---------- */
  function locked(pg) {
    if (PAGES.indexOf(pg) < 0) return false;
    if (BUYER && OWN) return !openBy(pg);
    if (!SHEET.selling) return false;
    if (!READY.keys || !READY.owner) return true;   /* while the keys are read, nothing paid shows for a moment */
    if (OWN) return false;
    return !openBy(pg);
  }
  function selling() { return !!SHEET.selling || (BUYER && !!OWN); }
  function activePage() { for (var i = 0; i < PAGES.length; i++) { var s = $("page-" + PAGES[i]); if (s && s.classList.contains("active")) return PAGES[i]; } return ""; }

  /* ---------- the plaque on a closed page ---------- */
  function head(sec) { return sec.querySelector(":scope > .tr-head, :scope > .ph-head, :scope > [class*='-head-wrap']") || sec.querySelector(":scope > .page-title"); }
  /* the plaque stands among the page's own children, after its title; the rooms leave it where it is (data-rm-skip), and it is
     brought back if anything else moves it */
  function home(sec, w) { var a = head(sec); if (a && a.parentNode === sec && a.nextSibling) sec.insertBefore(w, a.nextSibling); else sec.insertBefore(w, sec.firstChild); }
  function mount(pg) {
    var sec = $("page-" + pg); if (!sec) return;
    var w = sec.querySelector(".pt-root.pt-lockw");
    if (!w) {
      w = D.createElement("div"); w.className = "pt-root pt-lockw"; w.setAttribute("data-rm-skip", "");
      VIEW[pg] = { view: "plans", per: "once", plan: PLUS.indexOf(pg) >= 0 ? "plus" : "pro", pg: pg, restore: false, res: null };
    }
    if (w.parentNode !== sec) home(sec, w);
    sec.classList.add("phx-pg-locked");
    if (!w.firstChild) draw(w, VIEW[pg], "page");
    [300, 1200].forEach(function (ms) { setTimeout(function () { if (sec.classList.contains("phx-pg-locked") && w.isConnected && w.parentNode !== sec) home(sec, w); }, ms); });
  }
  function unmount(pg) {
    var sec = $("page-" + pg); if (!sec) return false;
    var w = sec.querySelector(".pt-root.pt-lockw"), was = sec.classList.contains("phx-pg-locked");
    if (w) w.remove();
    sec.classList.remove("phx-pg-locked");
    delete VIEW[pg];
    return was;
  }
  function gate(pg) {
    pg = pg || activePage();
    PAGES.forEach(function (p) { if (p !== pg) unmount(p); });
    if (!pg) return;
    if (locked(pg)) mount(pg);
    else if (unmount(pg)) { try { W.go(pg); } catch (e) { } }   /* opened: the page paints itself again, its head included */
  }

  /* ---------- the sheets: plans, ways to pay, a key, the keys kept here (on a page, and in Settings) ---------- */
  function planOf(c) { return c.plan === "one" ? [c.pg] : c.plan === "plus" ? PLUS.slice() : PAGES.slice(); }
  function planName(c) { return c.plan === "one" ? name(c.pg) : c.plan === "plus" ? "Plus" : "Pro"; }
  function whatOf(pages, short) {   /* short: the plan's name alone, where a plan covers the pages */
    var s = pages.slice().sort(function (a, b) { return PAGES.indexOf(a) - PAGES.indexOf(b); });
    if (s.length === 4) return short ? "Pro" : L("{plan}: {pages}", { plan: "Pro", pages: L("Vesta, Memoria, Ingenia and Adamas") });
    if (s.join() === PLUS.join()) return short ? "Plus" : L("{plan}: {pages}", { plan: "Plus", pages: L("Vesta and Memoria") });
    return join(s.map(name));
  }
  function plansHTML(c) {
    var sh = sheet(), list = PLUS.indexOf(c.pg) >= 0 ? ["one", "plus", "pro"] : ["one", "pro"];
    return '<div class="pt-plans pt-n' + list.length + '">' + list.map(function (k) {
      var on = k === c.plan, pr = sh.prices[k][c.per === "month" ? "month" : "once"];
      var cl = k === "one" ? '<span class="pt-cluster">' + disc(icon(c.pg)) + "</span>"
        : k === "plus" ? '<span class="pt-cluster">' + disc(icon("focus")) + disc(icon("memoria")) + "</span>"
          : '<span class="pt-cluster">' + PAGES.map(function (p) { return disc(icon(p), "pt-sm"); }).join("") + "</span>";
      return '<button type="button" class="pt-plan' + (on ? " pt-on" : "") + '" role="radio" aria-checked="' + on + '" data-plan="' + k + '">' +
        (k === "pro" ? '<span class="pt-tag">' + esc(L("All four, for less")) + "</span>" : "") + '<span class="pt-tick">' + ICO.tick + "</span>" + cl +
        '<span class="pt-name">' + esc(k === "one" ? name(c.pg) : k === "plus" ? "Plus" : "Pro") + '</span><span class="pt-sub">' +
        esc(k === "one" ? L("This page on its own") : k === "plus" ? L("Vesta and Memoria") : L("Vesta, Memoria, Ingenia and Adamas")) +
        '</span><span class="pt-price">' + esc(money(pr)) + '</span><span class="pt-per">' + esc(c.per === "month" ? L("each month, stop at any time") : L("once, yours to keep")) + "</span></button>";
    }).join("") + "</div>";
  }
  function backKey() { return '<button type="button" class="btn ghost pt-back" data-do="back">' + ICO.back + esc(L("Back")) + "</button>"; }
  function sheetHTML(c, where) {
    var v = c.view;
    if (v === "plans") {
      return '<div class="pt-plaque pt-center">' + disc(icon(c.pg), "pt-lg") +
        '<p class="pt-eyebrow">' + esc(PLUS.indexOf(c.pg) >= 0 ? L("Part of Plus and Pro") : L("Part of Pro")) + '</p><h2 class="pt-title">' + esc(L("Open {page}", { page: name(c.pg) })) + "</h2>" +
        '<p class="pt-lede">' + esc(L(LEDE[c.pg])) + " " + esc(L("Choose how you would like to open it.")) + "</p>" +
        '<div class="seg pt-switch"><button type="button" class="seg-btn' + (c.per !== "month" ? " on" : "") + '" aria-pressed="' + (c.per !== "month") + '" data-per="once">' + esc(L("Once, to keep")) + "</button>" +
        '<button type="button" class="seg-btn' + (c.per === "month" ? " on" : "") + '" aria-pressed="' + (c.per === "month") + '" data-per="month">' + esc(L("Each month")) + "</button></div>" +
        plansHTML(c) +
        '<div class="pt-keys"><button type="button" class="btn primary" data-do="pay">' + esc(L("Continue with {plan}", { plan: planName(c) })) + "</button>" +
        '<button type="button" class="btn" data-do="key">' + ICO.key + esc(L("I have a key")) + "</button>" +
        '<button type="button" class="btn" data-do="restore">' + ICO.restore + esc(L("Restore a purchase")) + "</button>" +
        (where === "settings" ? backKey() : "") + "</div>" +
        '<p class="pt-foot">' + esc(L("Everything else in Phaistos stays free and works as it does today. A key is checked on this device, with no internet needed.")) + "</p></div>";
    }
    if (v === "pay") {
      var sh = sheet(), pages = planOf(c), pr = sh.prices[c.plan][c.per === "month" ? "month" : "once"];
      var what = c.plan === "one" ? name(c.pg) : whatOf(pages);
      var rows = "";
      if (sh.ways.web && /^https:\/\/[^\s"<>]+$/i.test(sh.web || "")) rows += '<button type="button" class="pt-row" data-do="web">' + disc(ICO.card) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Pay by card on the web")) + '</span><span class="pt-row-s">' + esc(L("A checkout opens in your browser; the owner of Phaistos then sends you your key.")) + "</span></span>" + ICO.chev + "</button>";
      rows += '<button type="button" class="pt-row" data-do="key">' + disc(ICO.key) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("I have a key")) + '</span><span class="pt-row-s">' + esc(L("A key file, or its text, from the owner of Phaistos")) + "</span></span>" + ICO.chev + "</button>";
      return '<div class="pt-plaque"><div class="pt-sheet"><div class="pt-center">' + disc(ICO.seal, "pt-lg") +
        '<p class="pt-eyebrow">' + esc(planName(c) + " · " + (c.per === "month" ? L("Each month") : L("Once, to keep"))) + '</p><h2 class="pt-title">' + esc(L("How would you like to pay?")) + "</h2>" +
        '<p class="pt-lede">' + esc(pages.length === 1 ? L("{page} opens as soon as it is done, on this device.", { page: name(pages[0]) }) : L("{pages} open as soon as it is done, on this device.", { pages: join(pages.map(name)) })) + "</p></div>" +
        '<div class="pt-sum"><span>' + esc(c.per === "month" ? L("{what}, each month", { what: what }) : L("{what}, yours to keep", { what: what })) + "</span><b>" + esc(money(pr)) + "</b></div>" +
        rows + '<div class="pt-keys">' + backKey() + "</div></div></div>";
    }
    if (v === "key") {
      var res = c.res, out = "";
      if (res && res.kind === "ok") {
        var k = res.key, first = (k.opens.indexOf(c.pg) >= 0 ? c.pg : k.opens[0]);
        out = '<div class="pt-got">' + disc(ICO.tick) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("This key opens {what}", { what: whatOf(k.opens) })) + '</span><span class="pt-row-s">' +
          esc(k.until ? L("Until {until}. Signed by the owner of Phaistos on {d}, for {name}.", { until: said(k.until), d: said(k.from || day()), name: k["for"] }) : L("Yours to keep. Signed by the owner of Phaistos on {d}, for {name}.", { d: said(k.from || day()), name: k["for"] })) +
          "</span></span></div>" +
          '<div class="pt-keys pt-after"><button type="button" class="btn primary" data-do="openpg" data-pg="' + first + '">' + esc(L("Open {page}", { page: name(first) })) + "</button>" +
          '<button type="button" class="btn" data-do="keys">' + esc(L("Keys on this device")) + "</button></div>";
      } else if (res && res.kind === "owner") {
        out = '<div class="pt-got pt-ownask">' + disc(ICO.seal) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("This is the owner key of Phaistos. Write its password to keep it on this device.")) + "</span>" +
          '<span class="pt-pwrow"><input class="pt-in pt-pw" type="password" autocomplete="current-password" aria-label="' + esc(L("The password of your owner key")) + '">' +
          '<button type="button" class="btn primary" data-do="ownkeep">' + esc(L("Keep the owner key here")) + "</button></span></span></div>";
      } else if (res && res.kind === "bad") {
        out = '<div class="pt-bad" role="alert">' + disc(ICO.warn) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(res.text) + "</span></span></div>";
      }
      return '<div class="pt-plaque"><div class="pt-sheet"><div class="pt-center">' + disc(ICO.key, "pt-lg") +
        '<p class="pt-eyebrow">' + esc(L("A key from the owner")) + '</p><h2 class="pt-title">' + esc(L("Open pages with a key")) + "</h2>" +
        '<p class="pt-lede">' + esc(c.restore ? L("To restore, bring the same key file again: a key opens its pages on any of your devices.") : L("A key is a small file signed by the owner of Phaistos. It is checked here, on this device, without the internet.")) + "</p></div>" +
        '<div class="pt-drop" tabindex="0">' + disc(ICO.file) + '<span class="pt-row-t">' + esc(L("Drop the key file here, or paste its text")) + '</span><span class="pt-row-s">' + esc(L("Any file can be chosen: what is inside it decides")) + "</span>" +
        '<button type="button" class="btn" data-do="pick">' + esc(L("Choose the file")) + "</button>" +
        '<textarea class="pt-in pt-paste" rows="2" spellcheck="false" placeholder="' + esc(L("Or paste the key’s text here")) + '" aria-label="' + esc(L("Or paste the key’s text here")) + '"></textarea></div>' +
        out + '<div class="pt-keys">' + backKey() + "</div></div></div>";
    }
    if (v === "keys") {
      var ks = kept().keys, rowsK = ks.length ? ks.map(function (f, i) {
        var k = f.key || {}, ok = VALID.some(function (x) { return x.file === f; }), t = day(), live = ok && !(k.from && t < k.from) && !(k.until && t > k.until);
        return '<div class="pt-krow' + (live ? "" : " pt-kdead") + '">' + disc(live ? ICO.tick : ICO.warn, "pt-sm") + '<span class="pt-row-w"><span class="pt-row-t">' + esc(whatOf(Array.isArray(k.opens) ? k.opens : [])) + '</span><span class="pt-row-s">' +
          esc((k.until ? L("until {d}", { d: said(k.until) }) : L("for good")) + " · " + L("For {name}", { name: String(k["for"] || "") })) + "</span></span>" +
          '<button type="button" class="btn ghost" data-do="rm" data-i="' + i + '">' + esc(L("Remove")) + "</button></div>";
      }).join("") : '<p class="pt-note pt-center">' + esc(L("No key on this device yet.")) + "</p>";
      return '<div class="pt-plaque"><div class="pt-sheet"><div class="pt-center">' + disc(ICO.key, "pt-lg") + '<h2 class="pt-title">' + esc(L("Keys on this device")) + "</h2></div>" +
        '<div class="pt-klist">' + rowsK + '</div><div class="pt-keys">' + backKey() + "</div></div></div>";
    }
    return "";
  }
  /* Before a card is drawn again, the cursor leaves it. A text box that loses the cursor runs its own change and other parts of
     Phaistos, and Chrome will not replace a card while that happens. The same key or field takes the cursor back after. */
  var FOCUS_KEYS = ["data-mk", "data-lasts", "data-own", "data-o", "data-price", "data-addr", "data-mkname", "data-mkuntil", "data-y", "data-do", "data-per", "data-plan", "data-i"];
  function unfocus(el) {
    var a = D.activeElement;
    if (!a || a === D.body || !el.contains(a)) return null;
    var sel = null;
    for (var i = 0; i < FOCUS_KEYS.length && !sel; i++) if (a.hasAttribute(FOCUS_KEYS[i])) sel = "[" + FOCUS_KEYS[i] + '="' + String(a.getAttribute(FOCUS_KEYS[i])).replace(/["\\]/g, "\\$&") + '"]';
    if (!sel) sel = a.classList.contains("pt-paste") ? ".pt-paste" : a.classList.contains("pt-pw") ? ".pt-pw" : null;
    try { a.blur(); } catch (e) { }
    return sel;
  }
  function refocus(el, sel) { if (!sel || (D.activeElement && D.activeElement !== D.body)) return; try { var n = el.querySelector(sel); if (n) n.focus({ preventScroll: true }); } catch (e) { } }
  function draw(host, c, where) {
    var f = unfocus(host);
    host.innerHTML = sheetHTML(c, where);
    host.setAttribute("data-view", c.view);
    var drop = host.querySelector(".pt-drop");
    if (drop) {
      drop.addEventListener("dragover", function (e) { e.preventDefault(); drop.classList.add("pt-over"); });
      drop.addEventListener("dragleave", function () { drop.classList.remove("pt-over"); });
      drop.addEventListener("drop", function (e) { e.preventDefault(); drop.classList.remove("pt-over"); var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0]; if (f) readFile(f, host, c, where); });
      var ta = drop.querySelector(".pt-paste");
      if (ta) {
        var last = null;   /* the same text is taken once, though both its input and its change are heard */
        var go = function () { var s = ta.value.trim(); if (s === last) return; if (s.charAt(0) === "{" && s.charAt(s.length - 1) === "}") { last = s; take(s, host, c, where); } };
        ta.addEventListener("input", go); ta.addEventListener("change", go);
      }
    }
    var pw = host.querySelector(".pt-pw");
    if (pw) { pw.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); act("ownkeep", null, host, c, where); } }); try { pw.focus(); } catch (e) { } }
    refocus(host, f);
  }
  function readFile(file, host, c, where) {
    if (file.size > 262144) { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); return; }
    var r = new FileReader();
    r.onload = function () { take(String(r.result || ""), host, c, where); };
    r.onerror = function () { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); };
    r.readAsText(file);
  }
  function pick(host, c, where) {
    var i = D.createElement("input"); i.type = "file"; i.style.display = "none";   /* no filter: any file can be chosen, what is inside it decides */
    i.onchange = function () { var f = i.files && i.files[0]; i.remove(); if (f) readFile(f, host, c, where); };
    D.body.appendChild(i); i.click();
  }
  var PENDING_OWNER = null;
  function take(text, host, c, where) {
    var f = null; try { f = JSON.parse(text); } catch (e) { f = null; }
    if (!f || typeof f !== "object") { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); return; }
    if (f.kind === OKIND) {
      if (!f.enc || !f.pub || !ownerOf(f.kid)) { c.res = { kind: "bad", text: L("This owner key is not the one that signs Phaistos.") }; draw(host, c, where); return; }
      var k1 = W.PermitCore && PermitCore.kidOf ? PermitCore.kidOf(f.pub) : Promise.resolve(f.kid);
      k1.then(function (kid) {
        if (kid !== f.kid) { c.res = { kind: "bad", text: L("This owner key is not the one that signs Phaistos.") }; draw(host, c, where); return; }
        PENDING_OWNER = f; c.res = { kind: "owner" }; draw(host, c, where);
      }, function () { c.res = { kind: "bad", text: L("This file could not be read.") }; draw(host, c, where); });
      return;
    }
    check(f).then(function (r) {
      if (!r.ok) { c.res = { kind: "bad", text: why(r) }; draw(host, c, where); return; }
      var s = kept(), cf = canon(f);
      if (!s.keys.some(function (x) { return canon(x) === cf; })) { s.keys.push(f); if (s.keys.length > 60) s.keys = s.keys.slice(-60); keep(s); }
      if (!VALID.some(function (x) { return canon(x.file) === cf; })) VALID.push({ file: f, key: f.key });
      c.res = { kind: "ok", key: f.key }; draw(host, c, where);
      paintSet();
    });
  }
  function ownKeep(host, c, where) {
    var pw = host.querySelector(".pt-pw"), v = pw ? pw.value : "";
    if (!PENDING_OWNER || !v) return;
    var f = PENDING_OWNER;
    PermitCore.openKey(f, v).then(function (key) {
      if (pw) pw.value = "";
      return PermitCore._.put(REC, f).then(function () {
        OWN = f; SIGNER = key; SIGNER_AT = Date.now(); PENDING_OWNER = null;
        toast(L("Your owner key is kept on this device. Selling these pages is in Settings, under Ownership."));
        c.res = null; c.view = where === "settings" ? "home" : c.view; after();
        if (where === "settings") paintSet(); else draw(host, c, where);
      }, function () { toast(L("This device would not keep the change.")); });
    }, function () { if (pw) { pw.value = ""; pw.focus(); } toast(L("That password does not open the key.")); });
  }
  function act(what, btn, host, c, where) {
    if (what === "pay") { c.view = "pay"; c.res = null; }
    else if (what === "key" || what === "restore") { c.view = "key"; c.restore = what === "restore"; c.res = null; }
    else if (what === "keys") { c.view = "keys"; }
    else if (what === "back") {
      if (where === "settings" && (c.view === "plans" || c.view === "keys" || (c.view === "key" && !c.fromPlans))) { SET = { view: "home" }; paintSet(); return; }
      c.view = c.view === "keys" ? "key" : c.view === "plans" ? "plans" : "plans"; c.res = null;
    }
    else if (what === "pick") { pick(host, c, where); return; }
    else if (what === "ownkeep") { ownKeep(host, c, where); return; }
    else if (what === "web") { var u = sheet().web; if (/^https:\/\//i.test(u || "")) openOut(u); return; }
    else if (what === "openpg") {
      var pg = btn && btn.getAttribute("data-pg");
      if (pg) { if (where === "settings") { SET = { view: "home" }; paintSet(); } try { W.go(pg); } catch (e) { } gate(pg); }
      return;
    }
    else if (what === "rm") {
      var i = +(btn && btn.getAttribute("data-i"));
      ask(L("Remove this key from this device?"), L("The pages it opens close again, unless another key opens them."), L("Remove"), L("Keep it")).then(function (yes) {
        if (!yes) return;
        var s = kept(), f = s.keys[i]; if (!f) return;
        s.keys.splice(i, 1); keep(s);
        VALID = VALID.filter(function (x) { return x.file !== f; });
        draw(host, c, where); after();
      });
      return;
    }
    draw(host, c, where);
  }
  /* a checkout opens in the person's own browser (the computer's, the iPhone's, or a new tab), where its address and their saved cards
     can be seen; never inside Phaistos's own Browser page */
  function openOut(u) {
    var tab = function () { try { var x = D.createElement("a"); x.href = u; x.target = "_blank"; x.rel = "noopener noreferrer"; D.body.appendChild(x); x.click(); x.remove(); } catch (e) { } };
    try { var a = typeof W.shellApi === "function" ? W.shellApi() : null; if (a && typeof a.open_url === "function") { Promise.resolve(a.open_url(u)).then(null, function () { }); return; } } catch (e) { }
    try { if (typeof INB !== "undefined" && INB && typeof INB.call === "function" && typeof nativeInfo !== "undefined" && nativeInfo) { INB.call("openUrl", { url: u }).then(null, tab); return; } } catch (e) { }
    tab();
  }
  function ask(title, text, yes, no) {
    if (typeof W.ingAsk === "function") return W.ingAsk({ title: title, text: text, yes: yes, no: no, danger: true });
    return Promise.resolve(W.confirm(title + "\n\n" + text));
  }
  /* one listener for every sheet, on a page or in Settings */
  D.addEventListener("click", function (e) {
    var root = e.target && e.target.closest ? e.target.closest(".pt-root") : null; if (!root) return;
    var host, c, where;
    if (root.classList.contains("pt-lockw")) { var sec = root.closest('[id^="page-"]'), pg = sec ? sec.id.replace(/^page-/, "") : ""; c = VIEW[pg]; host = root; where = "page"; }
    else if (root.id === "phxPagesSet") { host = root.querySelector(".pt-setsheet"); c = SET; where = "settings"; }
    var seg = e.target.closest(".pt-switch .seg-btn"), plan = e.target.closest(".pt-plan"), b = e.target.closest("[data-do]");
    if (e.target.closest(".pt-own")) { ownClick(e); return; }
    if (e.target.closest(".pt-yours")) { yoursClick(e); return; }
    if (!c || !host) return;
    if (seg) { c.per = seg.getAttribute("data-per") === "month" ? "month" : "once"; draw(host, c, where); return; }
    if (plan) { c.plan = plan.getAttribute("data-plan"); draw(host, c, where); return; }
    if (b) { if (c.view === "plans") c.fromPlans = true; act(b.getAttribute("data-do"), b, host, c, where); }
  });

  /* ---------- Settings, Ownership: Your pages, and the owner's own card ---------- */
  function chip(pg) {
    var k = !locked(pg) && selling() ? openBy(pg) : null;   /* a page a key opens until a date says so on its own chip */
    if (k && k.until) return '<span class="pt-chip pt-open">' + ICO.tick + esc(L("Open until {d}", { d: said(k.until) })) + "</span>";
    if (!locked(pg)) return '<span class="pt-chip pt-open">' + ICO.tick + esc(L("state|Open")) + "</span>";
    return '<span class="pt-chip">' + ICO.lockS + esc(PLUS.indexOf(pg) >= 0 ? L("With Plus") : L("With Pro")) + "</span>";
  }
  function yoursHTML() {
    var open = PAGES.filter(function (p) { return !locked(p); }), title, sub = "";
    if (!selling()) { title = L("Every page is open"); sub = L("Nothing is sold yet: Vesta, Memoria, Ingenia and Adamas are open for everyone."); }
    else if (!open.length) title = L("Four pages to open");
    else {
      /* for good when every open page is; until a date when every one ends, the first day one ends; else the pages alone, each chip saying its own */
      var keysFor = open.map(function (p) { return openBy(p); }), ends = keysFor.filter(function (k) { return k && k.until; }).map(function (k) { return k.until; }).sort();
      var what = whatOf(open, true);
      title = !ends.length ? L("{what}, yours to keep", { what: what }) : ends.length === keysFor.length ? L("{what}, until {d}", { what: what, d: said(ends[0]) }) : what;
    }
    var tiles = PAGES.map(function (p) {
      return '<div class="pt-pg' + (locked(p) ? " pt-shut" : "") + '">' + disc(icon(p), "pt-sm") + '<span class="pt-name">' + esc(name(p)) + "</span>" + chip(p) + "</div>";
    }).join("");
    var n = kept().keys.length;
    var keys = (selling() ? '<button type="button" class="btn primary" data-y="plans">' + esc(L("Change plan")) + "</button>" : "") +
      '<button type="button" class="btn" data-y="key">' + ICO.key + esc(L("I have a key")) + "</button>" +
      (selling() ? '<button type="button" class="btn" data-y="restore">' + ICO.restore + esc(L("Restore a purchase")) + "</button>" : "") +
      (n ? '<button type="button" class="btn" data-y="keys">' + esc(L("Keys on this device")) + "</button>" : "");
    return '<div class="pt-plaque pt-set pt-yours"><div class="pt-head">' + disc(ICO.seal) + '<span class="pt-hw"><p class="pt-eyebrow">' + esc(L("Your pages")) + '</p><h2 class="pt-title">' + esc(title) + "</h2></span></div>" +
      (sub ? '<p class="pt-note">' + esc(sub) + "</p>" : "") + '<div class="pt-grid4">' + tiles + '</div><div class="pt-keys">' + keys + "</div></div>";
  }
  function yoursClick(e) {
    var b = e.target.closest("[data-y]"); if (!b) return;
    var y = b.getAttribute("data-y"), first = PAGES.filter(locked)[0] || "focus";
    SET = { view: y === "plans" ? "plans" : y === "keys" ? "keys" : "key", restore: y === "restore", per: "once", plan: PLUS.indexOf(first) >= 0 ? "plus" : "pro", pg: first, res: null };
    paintSet();
  }
  function sw(id, t, s, on, off) {
    return '<div class="pt-sw"><span class="pt-row-w"><span class="pt-row-t">' + esc(t) + '</span><span class="pt-row-s">' + esc(s) + "</span></span>" +
      '<label class="eswitch"><input type="checkbox" data-o="' + id + '"' + (on ? " checked" : "") + (off ? " disabled" : "") + ' aria-label="' + esc(t) + '"><span class="etrack"></span></label></div>';
  }
  var MK = { plan: "plus", pages: [], lasts: "good", until: "", name: "" };
  function ownHTML() {
    var s = kept(), d = s.draft || {}, sh = SHEET, sym = esc(symbol());
    var price = function (k, p) {
      var v = d.prices && d.prices[k] && d.prices[k][p]; if (!(+v > 0)) v = sh.prices[k][p];
      return '<label class="pt-in pt-price-in"><i>' + sym + '</i><input type="number" inputmode="decimal" min="0" step="0.01" value="' + esc(Number(v).toFixed(2)) + '" data-price="' + k + "." + p + '" aria-label="' + esc(k === "one" ? L("One page") : k === "plus" ? "Plus" : "Pro") + '"></label>';
    };
    var chipK = function (id, label) {
      var on = (id === "plus" || id === "pro") ? MK.plan === id : (MK.plan === "pages" && MK.pages.indexOf(id) >= 0);
      return '<button type="button" class="pt-opt' + (on ? " pt-on" : "") + '" data-mk="' + id + '" aria-pressed="' + on + '">' + (on ? ICO.tick : "") + esc(label) + "</button>";
    };
    var made = s.made.slice().reverse().slice(0, 40).map(function (m) {
      return '<div class="pt-krow">' + disc(ICO.key, "pt-sm") + '<span class="pt-row-w"><span class="pt-row-t">' + esc(String(m["for"] || "")) + " · " + esc(whatOf(Array.isArray(m.opens) ? m.opens : [])) + '</span><span class="pt-row-s">' +
        esc((m.until ? L("until {d}", { d: said(m.until) }) : L("for good")) + " · " + said(String(m.made || "").slice(0, 10))) + "</span></span></div>";
    }).join("") || '<p class="pt-note">' + esc(L("No key made yet.")) + "</p>";
    return '<div class="pt-plaque pt-set pt-own"><div class="pt-head">' + disc(ICO.card) + '<span class="pt-hw"><p class="pt-eyebrow">' + esc(L("Only in your own copy")) + '</p><h2 class="pt-title">' + esc(L("Selling these pages")) + "</h2></span></div>" +
      '<p class="pt-note">' + esc(SHEET.selling ? L("This version sells the pages. Your own devices stay open while your owner key is on them.") : L("Nothing is sold yet: every page is open for everyone. Selling begins with a version of Phaistos that carries your prices and your ways to pay, when you say so.")) + "</p>" +
      sw("buyer", L("See Phaistos as a buyer"), L("Closes the four pages on this device as a buyer would find them, until you turn it off or Phaistos starts again."), BUYER, false) +
      '<p class="pt-sub2">' + esc(L("Prices")) + '</p><table class="pt-table"><tr><th></th><th>' + esc(L("Once, to keep")) + "</th><th>" + esc(L("Each month")) + "</th></tr>" +
      "<tr><td>" + esc(L("One page")) + "<small>" + esc(L("Vesta, Memoria, Ingenia or Adamas")) + "</small></td><td>" + price("one", "once") + "</td><td>" + price("one", "month") + "</td></tr>" +
      "<tr><td>Plus<small>" + esc(L("Vesta and Memoria")) + "</small></td><td>" + price("plus", "once") + "</td><td>" + price("plus", "month") + "</td></tr>" +
      "<tr><td>Pro<small>" + esc(L("All four pages")) + "</small></td><td>" + price("pro", "once") + "</td><td>" + price("pro", "month") + "</td></tr></table>" +
      '<p class="pt-note">' + esc(L("Kept on this device, and used when you see Phaistos as a buyer. Buyers see the prices their version carries.")) + "</p>" +
      '<p class="pt-sub2">' + esc(L("Ways to pay")) + "</p>" +
      sw("keys", L("Keys you sign"), L("Made here with your owner key; checked on the buyer’s device, offline. Always on."), true, true) +
      sw("stores", L("The App Store, Google Play and the Amazon Appstore"), L("Needs your developer account in each store, the pages set up there for sale, and Phaistos’s apps wired to each store. Not ready yet."), false, true) +
      sw("web", L("Checkout on the web"), L("Card payments through a payment service you choose; you then send the buyer a key you signed."), !!d.web, false) +
      (d.web ? '<label class="pt-make pt-addr"><span>' + esc(L("Your checkout’s address")) + '</span><input class="pt-in" type="url" inputmode="url" placeholder="https://" value="' + esc(d.addr || "") + '" data-addr="1"></label>' : "") +
      '<p class="pt-sub2">' + esc(L("Make a key")) + '</p><div class="pt-make"><span>' + esc(L("make|For")) + '</span><input class="pt-in" type="text" maxlength="80" placeholder="' + esc(L("Their name")) + '" value="' + esc(MK.name) + '" data-mkname="1">' +
      "<span>" + esc(L("make|Opens")) + '</span><span class="pt-opts">' + chipK("plus", "Plus") + chipK("pro", "Pro") + PAGES.map(function (p) { return chipK(p, name(p)); }).join("") + "</span>" +
      "<span>" + esc(L("make|Lasts")) + '</span><span class="pt-opts"><button type="button" class="pt-opt' + (MK.lasts === "good" ? " pt-on" : "") + '" data-lasts="good">' + (MK.lasts === "good" ? ICO.tick : "") + esc(L("For good")) + "</button>" +
      '<button type="button" class="pt-opt' + (MK.lasts === "until" ? " pt-on" : "") + '" data-lasts="until">' + (MK.lasts === "until" ? ICO.tick : "") + esc(L("Until a date")) + "</button>" +
      (MK.lasts === "until" ? '<input class="pt-in pt-date" type="date" min="' + day() + '" value="' + esc(MK.until) + '" data-mkuntil="1" aria-label="' + esc(L("Until a date")) + '">' : "") + "</span></div>" +
      '<div class="pt-keys"><button type="button" class="btn primary" data-own="sign">' + esc(L("Sign the key")) + "</button>" +
      '<button type="button" class="btn" data-own="made" aria-expanded="' + MADE_OPEN + '">' + esc(L("Keys you have made")) + "</button></div>" +
      (MADE_OPEN ? '<div class="pt-klist">' + made + "</div>" : "") +
      '<div class="pt-keys pt-quiet"><button type="button" class="btn ghost" data-own="forget">' + esc(L("Remove my owner key from this device")) + "</button></div></div>";
  }
  function draft(fn) { var s = kept(); s.draft = s.draft || { prices: JSON.parse(JSON.stringify(SHEET.prices)), web: !!SHEET.ways.web, addr: SHEET.web || "" }; fn(s.draft); keep(s); }
  function ownClick(e) {
    var t = e.target, mk = t.closest("[data-mk]"), la = t.closest("[data-lasts]"), b = t.closest("[data-own]");
    if (mk) {
      var id = mk.getAttribute("data-mk");
      if (id === "plus" || id === "pro") { MK.plan = id; MK.pages = []; }
      else { if (MK.plan !== "pages") { MK.plan = "pages"; MK.pages = []; } var i = MK.pages.indexOf(id); if (i >= 0) MK.pages.splice(i, 1); else MK.pages.push(id); }
      paintSet(); return;
    }
    if (la) { MK.lasts = la.getAttribute("data-lasts"); paintSet(); return; }
    if (!b) return;
    var w = b.getAttribute("data-own");
    if (w === "made") { MADE_OPEN = !MADE_OPEN; paintSet(); return; }
    if (w === "sign") { sign(); return; }
    if (w === "forget") {
      ask(L("Remove your owner key from this device?"), L("Your key file stays wherever you keep it, and you can bring it back at any time."), L("Remove"), L("Keep it")).then(function (yes) {
        if (!yes) return;
        PermitCore._.put(REC, null).then(function () { OWN = null; SIGNER = null; BUYER = false; toast(L("Your owner key is no longer on this device.")); after(); }, function () { toast(L("This device would not keep the change.")); });
      });
    }
  }
  D.addEventListener("change", function (e) {
    var t = e.target; if (!t || !t.closest || !t.closest(".pt-own")) return;
    var o = t.getAttribute("data-o");
    if (o === "buyer") { BUYER = !!t.checked && !!OWN; after(); return; }
    if (o === "web") { draft(function (d) { d.web = !!t.checked; }); paintSet(); return; }
    if (t.hasAttribute("data-price")) {
      var p = t.getAttribute("data-price").split("."), v = Math.round(parseFloat(t.value) * 100) / 100;
      if (v > 0 && v < 100000) draft(function (d) { d.prices[p[0]][p[1]] = v; }); else t.value = Number(sheet().prices[p[0]][p[1]]).toFixed(2);
      return;
    }
    if (t.hasAttribute("data-addr")) {
      var u = String(t.value || "").trim();
      if (u && !/^https:\/\/[^\s"<>]+$/i.test(u)) { toast(L("Write the address of your checkout, beginning with https://.")); return; }
      draft(function (d) { d.addr = u; }); return;
    }
    if (t.hasAttribute("data-mkuntil")) { MK.until = t.value; return; }
  });
  D.addEventListener("input", function (e) { var t = e.target; if (t && t.hasAttribute && t.hasAttribute("data-mkname")) MK.name = t.value; });
  function rid() { var u = new Uint8Array(9); W.crypto.getRandomValues(u); return b64u(u); }
  function signer() {
    if (SIGNER && Date.now() - SIGNER_AT < 15 * 60 * 1000) return Promise.resolve(SIGNER);
    return new Promise(function (res) {
      var box = null;
      try { box = W.modalOpen('<div class="pt-root pt-pwask"><h3></h3><p class="small muted"></p><input class="pt-in pt-pw2" type="password" autocomplete="current-password"><div class="pt-keys"><button type="button" class="btn primary" data-pw="go"></button><button type="button" class="btn ghost" data-pw="no"></button></div></div>'); } catch (e) { box = null; }
      if (!box) { res(null); return; }
      box.querySelector("h3").textContent = L("The password of your owner key");
      box.querySelector("p").textContent = L("Phaistos signs with your owner key. Its password never leaves this device.");
      var inp = box.querySelector(".pt-pw2"), go = box.querySelector('[data-pw="go"]'), no = box.querySelector('[data-pw="no"]');
      inp.setAttribute("aria-label", L("The password of your owner key"));
      go.textContent = L("Sign"); no.textContent = L("Cancel");
      var done = false;
      function end(v) { if (done) return; done = true; try { W.closeModal(); } catch (e) { } res(v); }
      function tryIt() {
        var v = inp.value; if (!v) return;
        PermitCore.openKey(OWN, v).then(function (k) { inp.value = ""; SIGNER = k; SIGNER_AT = Date.now(); end(k); }, function () { inp.value = ""; inp.focus(); toast(L("That password does not open the key.")); });
      }
      go.onclick = tryIt; no.onclick = function () { end(null); };
      inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); tryIt(); } });
      try { inp.focus(); } catch (e) { }
    });
  }
  function sign() {
    if (!OWN) return;
    var who = String(MK.name || "").trim().replace(/\s+/g, " ");
    if (!who) { toast(L("Write the name of the person the key is for.")); return; }
    var opens = MK.plan === "plus" ? PLUS.slice() : MK.plan === "pro" ? PAGES.slice() : PAGES.filter(function (p) { return MK.pages.indexOf(p) >= 0; });
    if (!opens.length) { toast(L("Choose what the key opens.")); return; }
    var until = MK.lasts === "until" ? MK.until : null;
    if (MK.lasts === "until" && (!ISO.test(until || "") || until < day())) { toast(L("Choose the day the key ends.")); return; }
    signer().then(function (k) {
      if (!k) return;
      var body = { n: rid(), "for": who.slice(0, 80), opens: opens, plan: MK.plan, from: day(), made: new Date().toISOString(), app: "phaistos" };
      if (until) body.until = until;
      return PermitCore.signWith(k, body).then(function (sig) {
        var file = { kind: KIND, v: 1, kid: OWN.kid, key: body, sig: sig };
        var fname = "phaistos-key-" + (who.normalize ? who.normalize("NFKD") : who).replace(/[\u0300-\u036f]/g, "").replace(/[^\w.-]+/g, "-").replace(/^-+|-+$/g, "").slice(0, 40) + "-" + day() + ".json";
        var text = JSON.stringify(file, null, 1);
        var saved = typeof W.saveFileNative === "function" ? Promise.resolve(W.saveFileNative(fname, "application/json", text)) : Promise.resolve(download(fname, text));
        return saved.then(function () {
          var s = kept(); s.made.push({ "for": body["for"], opens: opens, until: until || null, made: body.made, n: body.n }); if (s.made.length > 200) s.made = s.made.slice(-200); keep(s);
          MK.name = ""; toast(L("The key for {name} is signed and saved ({file}). Give that file to {name}.", { name: body["for"], file: fname })); paintSet();
        });
      });
    }).then(null, function () { toast(L("This device would not keep the change.")); });
  }
  function download(n, text) {
    var a = D.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "application/json" })); a.download = n; D.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 4000);
  }
  function paintSet() {
    var room = $("rmP-settings-own"); if (!room) return;
    var w = $("phxPagesSet");
    if (!w) {
      w = D.createElement("div"); w.id = "phxPagesSet"; w.className = "pt-root";
      var h = room.querySelector(".rm-roomh");
      if (h && h.parentNode === room && h.nextSibling) room.insertBefore(w, h.nextSibling); else room.insertBefore(w, room.firstChild);
    }
    var f = unfocus(w), keepY = W.scrollY;
    var top = SET.view === "home" ? yoursHTML() : '<div class="pt-setsheet"></div>';
    w.innerHTML = top + (OWN ? ownHTML() : "");
    if (SET.view !== "home") draw(w.querySelector(".pt-setsheet"), SET, "settings");
    refocus(w, f);
    if (Math.abs(W.scrollY - keepY) > 2) W.scrollTo(0, keepY);
  }

  /* ---------- after any change: the open page, and Settings ---------- */
  function after() { try { gate(activePage()); } catch (e) { } try { paintSet(); } catch (e) { } }
  function relang() {
    PAGES.forEach(function (p) { var sec = $("page-" + p), w = sec && sec.querySelector(".pt-root.pt-lockw"); if (w && VIEW[p]) draw(w, VIEW[p], "page"); });
    try { paintSet(); } catch (e) { }
  }
  function hook() {
    if (typeof W.go !== "function") return false;
    if (W.go.__phxPages) return true;
    var og = W.go;
    W.go = function (pg) { var r = og.apply(this, arguments); try { gate(pg); if (pg === "settings") setTimeout(paintSet, 40); } catch (e) { } return r; };
    Object.keys(og).forEach(function (k) { if (!(k in W.go)) W.go[k] = og[k]; });
    W.go.__phxPages = 1;
    return true;
  }
  function boot() {
    hook();
    try { if (W.IngLang && IngLang.skip) IngLang.skip(".pt-root"); } catch (e) { }   /* these sheets say their own words in the language chosen */
    W.addEventListener("ing-lang", function () { setTimeout(relang, 30); });
    D.addEventListener("click", function (e) { if (e.target && e.target.closest && e.target.closest("#rmBar-settings")) setTimeout(paintSet, 40); }, true);
    recheck(); ownerLoad(); paintSet();
    /* a monthly key that ends while Phaistos stays open closes its pages at the next look */
    D.addEventListener("visibilitychange", function () { if (!D.hidden) after(); });
  }
  W.PhxPages = {
    state: function () { return { selling: !!SHEET.selling, buyer: BUYER, owner: !!OWN, keys: kept().keys.length, open: PAGES.filter(function (p) { return !locked(p); }), ready: READY.keys && READY.owner }; },
    locked: locked, check: check, paint: after
  };
  if (D.readyState === "loading") D.addEventListener("DOMContentLoaded", function () { setTimeout(boot, 0); }); else setTimeout(boot, 0);
})();

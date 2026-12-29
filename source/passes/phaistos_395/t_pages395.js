// NO LICENCE IS GRANTED. See LICENCE.txt.
// Phaistos 3.95: the paid pages (Vesta, Memoria, Ingenia and Adamas), with selling off. The owner's words (28 December 2026): "I want
// you to also add the the different payable tiers inside of Phaistos for its premium features such as the Vesta, Ingenia, and Memoria
// pages as well as the Adamas pages." Phaistos's own test, kept with its pass. Every person named here is invented, and so is the
// owner key it uses: the test makes one, puts its public half in TEST COPIES of the page (in place of the owner's), and signs its
// own keys with it. The owner's own key is never used, and no copy it makes is kept.
//   node t_pages395.js <phaistos.html, 3.95> [--work <folder for the test copies>] [--shots <folder>]
// 1. The page as built: selling off, every page open, Settings's card says so (English and French), in all four looks.
// 2. A test copy (selling off, an invented owner key): the owner key brought in (a wrong password refused), See Phaistos as a buyer
//    closes the four pages; the plaque, its plans and ways to pay; a key signed in Settings opens Vesta and Memoria; changed, ended,
//    early, foreign and broken keys are refused; a key is removed; the checkout on the web; the owner key removed.
// 3. A test copy with selling on (a buyer's device): the four pages closed; a Pro key opens them and is kept after a reload; the
//    plaque in French; the plaque and Settings's card in the four looks.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path'), http = require('http'), os = require('os');
const { webcrypto } = require('crypto'); const subtle = webcrypto.subtle;
const arg = (k) => process.argv.includes(k) ? process.argv[process.argv.indexOf(k) + 1] : null;
const PAGE = path.resolve(process.argv[2] || '');
const SHOTS = arg('--shots');
const WORK = path.resolve(arg('--work') || fs.mkdtempSync(path.join(os.tmpdir(), 'phx-pages-')));
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// ---- keys, as Phaistos's owner permissions make them (canonical form, P-256, PBKDF2 and AES-GCM for the sealed owner key) ----
function canon(v) {
  if (v === null || typeof v !== 'object') return JSON.stringify(v);
  if (Array.isArray(v)) return '[' + v.map(canon).join(',') + ']';
  return '{' + Object.keys(v).sort().filter((k) => v[k] !== undefined).map((k) => JSON.stringify(k) + ':' + canon(v[k])).join(',') + '}';
}
const b64u = (u8) => Buffer.from(u8).toString('base64url');
async function makeOwner(pass) {
  const kp = await subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
  const priv = await subtle.exportKey('jwk', kp.privateKey), pubJ = await subtle.exportKey('jwk', kp.publicKey);
  const pub = { crv: pubJ.crv, kty: pubJ.kty, x: pubJ.x, y: pubJ.y };
  const kid = b64u(new Uint8Array(await subtle.digest('SHA-256', Buffer.from(canon(pub))))).slice(0, 22);
  const salt = webcrypto.getRandomValues(new Uint8Array(16)), iv = webcrypto.getRandomValues(new Uint8Array(12)), iter = 600000;
  const base = await subtle.importKey('raw', Buffer.from(pass), 'PBKDF2', false, ['deriveKey']);
  const wrap = await subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: iter }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
  const ct = new Uint8Array(await subtle.encrypt({ name: 'AES-GCM', iv }, wrap, Buffer.from(JSON.stringify(priv))));
  const sealed = { kind: 'offline-project-owner-key', v: 1, kid, pub, made: new Date().toISOString(),
    enc: { kdf: 'PBKDF2-SHA-256', iter, salt: b64u(salt), iv: b64u(iv), cipher: 'AES-256-GCM', ct: b64u(ct) } };
  return { kid, pub, priv: kp.privateKey, pubKey: kp.publicKey, sealed };
}
async function signKey(owner, body) {
  const sig = new Uint8Array(await subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, owner.priv, Buffer.from(canon(body))));
  return { kind: 'phaistos-pages-key', v: 1, kid: owner.kid, key: body, sig: b64u(sig) };
}
async function verifyKey(owner, file) {
  return subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, owner.pubKey, Buffer.from(file.sig, 'base64url'), Buffer.from(canon(file.key)));
}
const day = (d) => d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
const today = () => day(new Date());
const offset = (n) => { const d = new Date(); d.setDate(d.getDate() + n); return day(d); };
const nid = () => b64u(webcrypto.getRandomValues(new Uint8Array(9)));

// ---- the test copies: the page as built, and copies trusting the invented owner key, each beside the page's carried files ----
function copies(owner) {
  const s = fs.readFileSync(PAGE, 'utf8');
  const re = /  var SHEET = (\{[^\n]*\});\n  var OWNER = (\[[^\n]*\]);\n/g;
  const all = [...s.matchAll(re)];
  if (all.length !== 1) throw new Error('the module\'s sheet and keys were not found once in the page');
  const sheet = JSON.parse(all[0][1]);
  const mine = JSON.stringify([{ kid: owner.kid, jwk: owner.pub }]);
  const make = (dir, sh, own) => {
    const d = path.join(WORK, dir); fs.mkdirSync(d, { recursive: true });
    const body = own ? s.replace(all[0][0], () => '  var SHEET = ' + JSON.stringify(sh) + ';\n  var OWNER = ' + own + ';\n') : s;
    fs.writeFileSync(path.join(d, 'phaistos.html'), body);
    for (const f of fs.readdirSync(path.dirname(PAGE))) if (/^carried-.*\.txt$/.test(f)) {
      const to = path.join(d, f); if (!fs.existsSync(to)) fs.symlinkSync(path.join(path.dirname(PAGE), f), to);
    }
  };
  make('built', null, null);
  make('off', sheet, mine);
  make('on', Object.assign({}, sheet, { selling: true }), mine);
  return sheet;
}
function serve() {
  return new Promise((res) => {
    const srv = http.createServer((q, r) => {
      const u = decodeURIComponent(q.url.split('?')[0]);
      const f = path.join(WORK, path.normalize(u));
      if (!f.startsWith(WORK + path.sep)) { r.writeHead(403); r.end(); return; }
      fs.stat(f, (e, st) => {
        if (e || !st.isFile()) { r.writeHead(404); r.end(); return; }
        const type = f.endsWith('.html') ? 'text/html; charset=utf-8' : f.endsWith('.txt') ? 'text/plain; charset=utf-8' : 'application/octet-stream';
        r.writeHead(200, { 'Content-Type': type, 'Content-Length': st.size, 'Cache-Control': 'no-store' });
        fs.createReadStream(f).pipe(r);
      });
    });
    srv.listen(0, '127.0.0.1', () => res(srv));
  });
}

// ---- opening Phaistos ----
// the page's own ready mark comes before the module at its end has loaded: wait for the module's keys and owner key to be read
async function settle(p) {
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForFunction(() => !!(window.PhxPages && PhxPages.state().ready), null, { timeout: 120000, polling: 100 });
  await p.waitForTimeout(1200);
}
async function ready(p, url) {
  await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
  await settle(p);
}
async function enter(p) {
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(900);
  await p.evaluate(() => { const o = window.ingToast; window.__toasts = []; window.ingToast = function (t) { window.__toasts.push(String(t)); try { return o && o.apply(this, arguments); } catch (e) {} }; });
}
const toasts = (p) => p.evaluate(() => { const t = window.__toasts.slice(); window.__toasts.length = 0; return t; });
async function openOwn(p) {
  await p.evaluate(async () => {
    go('settings'); await new Promise((r) => setTimeout(r, 700));
    const t = document.getElementById('rmT-settings-own') || document.querySelector('#rmTabs-settings [data-room="own"]');
    if (t) t.click(); await new Promise((r) => setTimeout(r, 700));
  });
}
async function goTo(p, pg) { await p.evaluate(async (pg) => { go(pg); await new Promise((r) => setTimeout(r, 800)); }, pg); }
const st = (p) => p.evaluate(() => PhxPages.state());
// the page as it stands: closed or not, the plaque's view, and whether anything but the plaque and the title still shows
const pageNow = (p, pg) => p.evaluate((pg) => {
  const sec = document.getElementById('page-' + pg), w = sec && sec.querySelector('.pt-root.pt-lockw');
  const shown = [...sec.children].filter((e) => getComputedStyle(e).display !== 'none' && !e.hidden && !e.classList.contains('pt-lockw') && !e.classList.contains('page-title')).length;
  return { active: sec.classList.contains('active'), locked: sec.classList.contains('phx-pg-locked'), plaque: !!w, home: !!w && w.parentNode === sec, seen: !!w && !!w.offsetParent, view: w ? w.getAttribute('data-view') : '', shown,
    plans: w ? w.querySelectorAll('.pt-plan').length : 0, title: w && w.querySelector('.pt-title') ? w.querySelector('.pt-title').textContent : '',
    eyebrow: w && w.querySelector('.pt-eyebrow') ? w.querySelector('.pt-eyebrow').textContent : '', text: w ? w.innerText : '' };
}, pg);
async function paste(p, scope, text) {
  await p.fill(scope + ' .pt-paste', text);
  await p.waitForTimeout(900);
  return p.evaluate((scope) => {
    const h = document.querySelector(scope); const got = h.querySelector('.pt-got'), bad = h.querySelector('.pt-bad');
    return { ok: got ? got.innerText.replace(/\s+/g, ' ').trim() : '', bad: bad ? bad.innerText.replace(/\s+/g, ' ').trim() : '', view: (h.closest('[data-view]') || h).getAttribute('data-view') };
  }, scope);
}
// the card's colours in a look: words light by Night and dark by Day; the panel behind them dark by Night and light by Day; contrast
const looks = (p, sel) => p.evaluate((sel) => {
  const rgbs = (s) => [...String(s || '').matchAll(/rgba?\(([^)]+)\)/g)].map((m) => { const v = m[1].split(',').map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; });
  const lum = (c) => { const f = (x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const ratio = (a, b) => (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05);
  const backOf = (e) => { for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const cs = getComputedStyle(n); const c = rgbs(cs.backgroundColor).filter((x) => x.a > 0.6); const g = rgbs(cs.backgroundImage).filter((x) => x.a > 0.6); if (c.length || g.length) return { el: n, c: c.concat(g) }; } return { el: null, c: [] }; };
  const back = (e) => backOf(e).c;
  const out = [];
  for (const root of document.querySelectorAll(sel)) {
    if (!root.offsetParent) continue;
    const plate = back(root);
    for (const e of root.querySelectorAll('.pt-title, .pt-eyebrow, .pt-lede, .pt-note, .pt-name, .pt-sub, .pt-price, .pt-per, .pt-chip, .pt-row-t, .pt-row-s, .pt-foot, .pt-tag, .btn, .seg-btn, .pt-sub2, td, th, .pt-make > span')) {
      if (!e.offsetParent || !e.textContent.trim()) continue;
      const fg = rgbs(getComputedStyle(e).color)[0], bo = backOf(e), bg = bo.c;
      if (!fg || !bg.length) continue;
      const lf = lum(fg); const worst = Math.min(...bg.map((c) => ratio(lf, lum(c))));
      // Phaistos's small gold pill (the tag over Pro) is gold with dark letters by Night, as its gold Send key is: by design
      const pill = !!(bo.el && bo.el.closest('.pt-tag'));
      out.push({ t: e.textContent.trim().slice(0, 28), cls: e.className.baseVal === undefined ? String(e.className).slice(0, 24) : '', fg: lf, bgMax: Math.max(...bg.map(lum)), pill, worst: Math.round(worst * 10) / 10 });
    }
    out.push({ plate: plate.length ? Math.max(...plate.map(lum)) : null, plateMin: plate.length ? Math.min(...plate.map(lum)) : null });
  }
  return out;
}, sel);
async function shot(p, sel, name) {
  if (!SHOTS) return;
  fs.mkdirSync(SHOTS, { recursive: true });
  const el = await p.$(sel); if (!el) return;
  await el.scrollIntoViewIfNeeded().catch(() => {});
  await p.waitForTimeout(400);
  await el.screenshot({ path: path.join(SHOTS, name + '.png') }).catch(() => {});
}
async function setLook(p, pal, night) {
  await p.evaluate(async ([pal, night]) => {
    try { window.__phaistosPalette(pal); } catch (e) {}
    const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night && typeof toggleTheme === 'function') toggleTheme();
    await new Promise((r) => setTimeout(r, 700));
  }, [pal, night]);
}
async function fourLooks(p, sel, what, shotName, shotSel) {
  for (const [pal, night] of [['sky', false], ['sky', true], ['blush', false], ['blush', true]]) {
    await setLook(p, pal, night);
    const r = await looks(p, sel);
    const words = r.filter((x) => x.t), plates = r.filter((x) => 'plate' in x);
    const low = words.filter((x) => x.worst < 4.5);
    // by Night no part is light (a Day card left in Night), and by Day no part is dark, except the small gold pill
    const wrongWay = words.filter((x) => !x.pill && (night ? x.fg < 0.18 || x.bgMax > 0.45 : x.fg > 0.45));
    const lookName = pal + (night ? ' by Night' : ' by Day');
    ok(words.length > 3 && !low.length, what + ', ' + lookName + ': every word at least 4.5 to 1 (lowest ' + (words.length ? Math.min(...words.map((x) => x.worst)) : '-') + ')', JSON.stringify(low.slice(0, 4)));
    ok(plates.length && plates.every((x) => x.plate !== null && (night ? x.plate < 0.2 : x.plateMin > 0.45)) && !wrongWay.length, what + ', ' + lookName + ': its own look (a ' + (night ? 'dark' : 'light') + ' panel, ' + (night ? 'light' : 'dark') + ' words)',
      JSON.stringify({ plates, wrongWay: wrongWay.slice(0, 3) }));
    await shot(p, shotSel || sel, shotName + '-' + pal + (night ? '-night' : '-day'));
  }
  await setLook(p, 'sky', false);
}
// every line Phaistos's French list knows that still shows in English inside the module's sheets, and any {place} left unfilled
const leftEnglish = (p, lang) => p.evaluate((lang) => {
  const X = JSON.parse(document.getElementById('ing-lang-' + lang).textContent).x;
  const out = [];
  for (const root of document.querySelectorAll('.pt-root')) {
    if (!root.offsetParent) continue;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) { const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (t && X[t] && X[t] !== t) out.push(t); }
    for (const e of root.querySelectorAll('[placeholder],[aria-label]')) for (const a of ['placeholder', 'aria-label']) { const t = e.getAttribute(a); if (t && X[t] && X[t] !== t) out.push(t); }
    if (/\{[a-z]+\}/.test(root.innerText)) out.push('an unfilled place: ' + /\{[a-z]+\}/.exec(root.innerText)[0]);
  }
  return out;
}, lang);

(async () => {
  const t0 = Date.now();
  if (!fs.existsSync(PAGE)) { console.log('usage: node t_pages395.js <phaistos.html> [--work <folder>] [--shots <folder>]'); process.exit(2); }
  const PASSWORD = 'invented test words ' + nid();
  const owner = await makeOwner(PASSWORD), other = await makeOwner('another invented owner');
  const sheet = copies(owner);
  ok(sheet.selling === false, 'the page as built carries selling off', JSON.stringify(sheet));
  const srv = await serve(), base = 'http://127.0.0.1:' + srv.address().port + '/';
  const b = await pw.chromium.launch();
  const errs = [];
  const newPage = async (ctx) => { const p = await ctx.newPage(); p.on('pageerror', (e) => errs.push(e.message.slice(0, 300))); p.on('dialog', (d) => d.dismiss().catch(() => {})); return p; };
  try {
    // ================= 1. the page as built =================
    {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB' });
      const p = await newPage(ctx);
      await ready(p, base + 'built/phaistos.html'); await enter(p);
      const s0 = await st(p);
      ok(s0.selling === false && s0.open.length === 4 && !s0.owner && s0.keys === 0 && s0.ready, 'selling is off: the four pages are open, with no key and no owner key', JSON.stringify(s0));
      const canonSame = await p.evaluate((b) => PermitCore.canon(b), { n: 'abc', opens: ['focus'], for: 'Ana', until: undefined, z: [1, { b: 2, a: 1 }] });
      ok(canonSame === canon({ n: 'abc', opens: ['focus'], for: 'Ana', until: undefined, z: [1, { b: 2, a: 1 }] }), 'this test writes keys in the page\'s own canonical form', canonSame);
      for (const pg of ['focus', 'memoria', 'folders', 'build']) {
        await goTo(p, pg); const r = await pageNow(p, pg);
        ok(r.active && !r.locked && !r.plaque && r.shown >= 2, pg + ' opens as before, with no plaque', JSON.stringify(r));
      }
      await openOwn(p);
      const card = await p.evaluate(() => { const w = document.getElementById('phxPagesSet'); if (!w) return null;
        return { inRoom: !!w.closest('#rmP-settings-own'), shown: !!w.offsetParent, title: (w.querySelector('.pt-yours .pt-title') || {}).textContent, note: (w.querySelector('.pt-yours .pt-note') || {}).textContent,
          chips: [...w.querySelectorAll('.pt-chip')].map((c) => c.textContent.trim()), names: [...w.querySelectorAll('.pt-pg .pt-name')].map((c) => c.textContent.trim()),
          keys: [...w.querySelectorAll('.pt-yours .pt-keys button')].map((x) => x.textContent.trim()), own: !!w.querySelector('.pt-own'), before: w.previousElementSibling ? w.previousElementSibling.className : '' }; });
      ok(card && card.inRoom && card.shown && /rm-roomh/.test(card.before), 'Settings: Your pages stands in the Ownership room, under its heading', JSON.stringify(card));
      ok(card && card.title === 'Every page is open' && card.note === 'Nothing is sold yet: Vesta, Memoria, Ingenia and Adamas are open for everyone.', 'Your pages says every page is open and nothing is sold', JSON.stringify(card));
      ok(card && card.names.join() === 'Vesta,Memoria,Ingenia,Adamas' && card.chips.join() === 'Open,Open,Open,Open' && card.keys.join() === 'I have a key' && !card.own,
        'its four pages each say Open; only I have a key is offered; no owner card without the owner key', JSON.stringify(card));
      await fourLooks(p, '#phxPagesSet .pt-plaque', 'Your pages (selling off)', 'built-card', '#phxPagesSet');
      // French
      await p.evaluate(async () => { IngLang.set('fr'); await new Promise((r) => setTimeout(r, 1000)); });
      const fr = await p.evaluate(() => { const w = document.getElementById('phxPagesSet'); return { title: w.querySelector('.pt-title').textContent, note: w.querySelector('.pt-note').textContent, chips: [...w.querySelectorAll('.pt-chip')].map((c) => c.textContent.trim()) }; });
      ok(fr.title === 'Toutes les pages sont ouvertes' && /^Rien n’est encore vendu[\u00a0\u202f]: Vesta, Memoria, Ingenia et Adamas sont ouvertes à tout le monde\.$/.test(fr.note) && fr.chips.join() === 'Ouverte,Ouverte,Ouverte,Ouverte',
        'in French, Your pages speaks French, with the French space before the colon', JSON.stringify(fr));
      const left = await leftEnglish(p, 'fr');
      ok(!left.length, 'in French, nothing in the card stays in English', JSON.stringify(left));
      const news = await p.evaluate(() => { const x = JSON.parse(document.getElementById('ing-lang-fr').textContent).x; const k = Object.keys(x).find((e) => /^Settings has a new card in its Ownership room, Your pages/.test(e)); return k ? x[k] : ''; });
      ok(/^Réglages a une nouvelle carte dans sa pièce Propriété, Vos pages/.test(news), 'What is new for 3.95 is in the French list', news.slice(0, 80));
      await p.evaluate(async () => { IngLang.set('en-US'); await new Promise((r) => setTimeout(r, 900)); });
      const us = await p.evaluate(() => document.querySelector('#phxPagesSet .pt-title').textContent);
      ok(us === 'Every page is open', 'in English (US) the card reads the same', us);
      await p.evaluate(async () => { IngLang.set('en'); await new Promise((r) => setTimeout(r, 700)); });
      await ctx.close();
    }

    // ================= 2. a test copy, selling off, the owner key brought in =================
    {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB', acceptDownloads: true });
      await ctx.route('https://pay.example.test/**', (r) => r.fulfill({ status: 200, contentType: 'text/html', body: '<p>checkout</p>' }));
      const p = await newPage(ctx);
      await ready(p, base + 'off/phaistos.html'); await enter(p);
      await openOwn(p);
      await p.click('#phxPagesSet .pt-yours [data-y="key"]');
      await p.waitForTimeout(500);
      let r = await paste(p, '#phxPagesSet .pt-setsheet', JSON.stringify(other.sealed));
      ok(/This owner key is not the one that signs Phaistos\./.test(r.bad), 'another owner key is refused', JSON.stringify(r));
      await p.fill('#phxPagesSet .pt-paste', '');
      r = await paste(p, '#phxPagesSet .pt-setsheet', JSON.stringify(owner.sealed));
      const ask = await p.evaluate(() => !!document.querySelector('#phxPagesSet .pt-ownask .pt-pw'));
      ok(ask, 'the owner key is known, and its password is asked', JSON.stringify(r));
      await p.fill('#phxPagesSet .pt-pw', 'not the password'); await toasts(p);
      await p.click('#phxPagesSet [data-do="ownkeep"]'); await p.waitForTimeout(3500);
      let tt = await toasts(p), s1 = await st(p);
      ok(!s1.owner && tt.includes('That password does not open the key.'), 'a wrong password opens nothing', JSON.stringify({ s1, tt }));
      await p.fill('#phxPagesSet .pt-pw', PASSWORD);
      await p.click('#phxPagesSet [data-do="ownkeep"]'); await p.waitForTimeout(3500);
      tt = await toasts(p); s1 = await st(p);
      ok(s1.owner && tt.includes('Your owner key is kept on this device. Selling these pages is in Settings, under Ownership.'), 'the right password keeps the owner key on this device', JSON.stringify({ s1, tt }));
      const own = await p.evaluate(() => { const o = document.querySelector('#phxPagesSet .pt-own'); if (!o) return null; const sw = (k) => { const i = o.querySelector('input[data-o="' + k + '"]'); return i ? (i.checked ? 'on' : 'off') + (i.disabled ? ' fixed' : '') : 'none'; };
        return { title: o.querySelector('.pt-title').textContent, note: o.querySelector('.pt-note').textContent, buyer: sw('buyer'), keys: sw('keys'), stores: sw('stores'), web: sw('web'), prices: [...o.querySelectorAll('[data-price]')].map((i) => i.value).join(' ') }; });
      ok(own && own.title === 'Selling these pages' && /^Nothing is sold yet: every page is open for everyone\./.test(own.note) && own.buyer === 'off' && own.keys === 'on fixed' && own.stores === 'off fixed' && own.web === 'off',
        'the owner card: nothing sold, keys always on, the stores not ready, the web off', JSON.stringify(own));
      ok(own && own.prices === '4.99 0.99 7.99 1.49 12.99 2.49', 'the owner card shows the sheet\'s prices', own && own.prices);
      await fourLooks(p, '#phxPagesSet .pt-plaque', 'Settings with the owner card', 'owner-card', '#phxPagesSet');
      // See Phaistos as a buyer
      await p.evaluate(() => document.querySelector('#phxPagesSet input[data-o="buyer"]').click()); await p.waitForTimeout(600);
      s1 = await st(p);
      const yours = await p.evaluate(() => { const w = document.querySelector('#phxPagesSet .pt-yours'); return { title: w.querySelector('.pt-title').textContent, chips: [...w.querySelectorAll('.pt-chip')].map((c) => c.textContent.trim()), keys: [...w.querySelectorAll('.pt-keys button')].map((x) => x.textContent.trim()) }; });
      ok(s1.buyer && !s1.open.length, 'See Phaistos as a buyer closes the four pages', JSON.stringify(s1));
      ok(yours.title === 'Four pages to open' && yours.chips.join() === 'With Plus,With Plus,With Pro,With Pro' && yours.keys.join() === 'Change plan,I have a key,Restore a purchase', 'Your pages, as a buyer finds it', JSON.stringify(yours));
      await goTo(p, 'focus'); let v = await pageNow(p, 'focus');
      ok(v.locked && v.plaque && v.home && v.seen && v.view === 'plans' && v.plans === 3 && v.shown === 0 && v.title === 'Open Vesta' && v.eyebrow === 'Part of Plus and Pro', 'Vesta shows the plaque in place of its contents: the page, Plus and Pro', JSON.stringify(v));
      ok(/£4\.99/.test(v.text) && /£7\.99/.test(v.text) && /£12\.99/.test(v.text) && /All four, for less/i.test(v.text), 'its plans show the prices once to keep, and Pro for less', v.text.slice(0, 400));
      await p.click('#page-focus .pt-lockw [data-per="month"]'); await p.waitForTimeout(300);
      v = await pageNow(p, 'focus');
      ok(/£0\.99/.test(v.text) && /£1\.49/.test(v.text) && /£2\.49/.test(v.text) && /each month, stop at any time/.test(v.text), 'Each month shows the monthly prices', v.text.slice(0, 200));
      await p.click('#page-focus .pt-lockw .pt-plan[data-plan="pro"]'); await p.waitForTimeout(300);
      const cont = await p.evaluate(() => document.querySelector('#page-focus .pt-lockw [data-do="pay"]').textContent);
      ok(cont === 'Continue with Pro', 'choosing Pro names it on the main key', cont);
      await p.click('#page-focus .pt-lockw [data-do="pay"]'); await p.waitForTimeout(400);
      v = await pageNow(p, 'focus');
      const rows = await p.evaluate(() => [...document.querySelectorAll('#page-focus .pt-lockw .pt-row')].map((x) => x.getAttribute('data-do')));
      ok(v.view === 'pay' && rows.join() === 'key' && /How would you like to pay\?/.test(v.text) && /Pro: Vesta, Memoria, Ingenia and Adamas, each month/.test(v.text) && /Vesta, Memoria, Ingenia and Adamas open as soon as it is done, on this device\./.test(v.text),
        'the ways to pay: only a key while no checkout is set', JSON.stringify({ rows, text: v.text.slice(0, 260) }));
      await p.click('#page-focus .pt-lockw [data-do="back"]'); await p.waitForTimeout(300);
      v = await pageNow(p, 'focus'); ok(v.view === 'plans', 'Back returns to the plans', v.view);
      await goTo(p, 'folders'); v = await pageNow(p, 'folders');
      ok(v.locked && v.home && v.seen && v.plans === 2 && v.eyebrow === 'Part of Pro' && v.title === 'Open Ingenia' && v.shown === 0, 'Ingenia: the page alone, or Pro', JSON.stringify(v));
      await goTo(p, 'build'); v = await pageNow(p, 'build');
      ok(v.locked && v.home && v.seen && v.plans === 2 && v.title === 'Open Adamas' && v.shown === 0, 'Adamas: the page alone, or Pro, the plaque in sight among its rooms', JSON.stringify(v));
      await goTo(p, 'memoria'); v = await pageNow(p, 'memoria');
      ok(v.locked && v.home && v.seen && v.plans === 3 && v.title === 'Open Memoria' && v.shown === 0, 'Memoria: the page, Plus and Pro', JSON.stringify(v));
      await goTo(p, 'home'); v = await pageNow(p, 'memoria');
      ok(!v.plaque && !v.locked, 'leaving a closed page takes its plaque away', JSON.stringify(v));
      // the owner's draft prices and the checkout on the web, seen as a buyer
      await openOwn(p);
      await p.fill('#phxPagesSet [data-price="plus.once"]', '9.50'); await p.dispatchEvent('#phxPagesSet [data-price="plus.once"]', 'change'); await p.waitForTimeout(300);
      await p.evaluate(() => document.querySelector('#phxPagesSet input[data-o="web"]').click()); await p.waitForTimeout(500);
      await toasts(p);
      await p.fill('#phxPagesSet [data-addr]', 'http://pay.example.test/phaistos'); await p.dispatchEvent('#phxPagesSet [data-addr]', 'change'); await p.waitForTimeout(300);
      tt = await toasts(p);
      ok(tt.includes('Write the address of your checkout, beginning with https://.'), 'a checkout address must begin with https://', JSON.stringify(tt));
      await p.fill('#phxPagesSet [data-addr]', 'https://pay.example.test/phaistos'); await p.dispatchEvent('#phxPagesSet [data-addr]', 'change'); await p.waitForTimeout(300);
      await goTo(p, 'focus'); v = await pageNow(p, 'focus');
      ok(/£9\.50/.test(v.text), 'the owner\'s own price shows when she sees Phaistos as a buyer', v.text.slice(0, 200));
      await p.click('#page-focus .pt-lockw [data-do="pay"]'); await p.waitForTimeout(400);
      const rows2 = await p.evaluate(() => [...document.querySelectorAll('#page-focus .pt-lockw .pt-row')].map((x) => x.getAttribute('data-do')));
      ok(rows2.join() === 'web,key', 'with a checkout set, Pay by card on the web is offered first', JSON.stringify(rows2));
      const pop = ctx.waitForEvent('page', { timeout: 8000 }).catch(() => null);
      await p.click('#page-focus .pt-lockw [data-do="web"]');
      const pg2 = await pop; const popUrl = pg2 ? pg2.url() : '';
      ok(/^https:\/\/pay\.example\.test\/phaistos/.test(popUrl), 'Pay by card on the web opens the owner\'s checkout in the browser', popUrl);
      if (pg2) await pg2.close();
      await p.click('#page-focus .pt-lockw [data-do="back"]').catch(() => {}); await p.waitForTimeout(300);
      // a key signed in Settings
      await openOwn(p);
      await p.fill('#phxPagesSet [data-mkname]', 'Mara Quill'); await p.waitForTimeout(100);
      await p.click('#phxPagesSet [data-mk="plus"]'); await p.waitForTimeout(150);
      await p.click('#phxPagesSet [data-lasts="good"]'); await p.waitForTimeout(150);
      const dl = p.waitForEvent('download', { timeout: 30000 }).catch(() => null);
      await p.click('#phxPagesSet [data-own="sign"]'); await p.waitForTimeout(600);
      const askd = await p.evaluate(() => !!document.querySelector('.pt-pwask'));
      ok(!askd, 'minutes after its password opened the owner key, signing does not ask it again', String(askd));
      const d = await dl; let made = null, madeText = '';
      if (d) { const fp = path.join(WORK, 'made-key.json'); await d.saveAs(fp); madeText = fs.readFileSync(fp, 'utf8'); made = JSON.parse(madeText); fs.unlinkSync(fp); }
      ok(made && made.kind === 'phaistos-pages-key' && made.kid === owner.kid && made.key.for === 'Mara Quill' && made.key.opens.join() === 'focus,memoria' && made.key.plan === 'plus' && made.key.app === 'phaistos' && !('until' in made.key) && made.key.from === today(),
        'Sign the key saves a key file for Mara Quill that opens Plus, for good', made ? JSON.stringify(made.key) : 'no file');
      ok(made && d.suggestedFilename() === 'phaistos-key-Mara-Quill-' + today() + '.json', 'the file is named for the person and the day', d && d.suggestedFilename());
      ok(made && await verifyKey(owner, made), 'its signature is the owner key\'s, over the canonical form of its body');
      await p.waitForTimeout(500); tt = await toasts(p);
      ok(tt.some((x) => /^The key for Mara Quill is signed and saved \(phaistos-key-Mara-Quill-.*\.json\)\. Give that file to Mara Quill\.$/.test(x)), 'Phaistos says the key is signed and saved', JSON.stringify(tt));
      await p.click('#phxPagesSet [data-own="made"]'); await p.waitForTimeout(300);
      const madeRows = await p.evaluate(() => [...document.querySelectorAll('#phxPagesSet .pt-own .pt-klist .pt-krow')].map((x) => x.innerText.replace(/\s+/g, ' ').trim()));
      ok(madeRows.length === 1 && /^Mara Quill · Plus: Vesta and Memoria for good · /.test(madeRows[0]), 'Keys you have made lists it', JSON.stringify(madeRows));
      // the key opens Vesta and Memoria
      await goTo(p, 'focus');
      await p.click('#page-focus .pt-lockw [data-do="key"]'); await p.waitForTimeout(300);
      r = await paste(p, '#page-focus .pt-lockw', madeText);
      ok(/^This key opens Plus: Vesta and Memoria Yours to keep\. Signed by the owner of Phaistos on .+, for Mara Quill\.$/.test(r.ok), 'pasted on Vesta, the key is checked and named', JSON.stringify(r));
      await p.click('#page-focus .pt-lockw [data-do="openpg"]'); await p.waitForTimeout(900);
      v = await pageNow(p, 'focus'); s1 = await st(p);
      ok(!v.locked && !v.plaque && v.active && v.shown >= 2 && s1.open.join() === 'focus,memoria' && s1.keys === 1, 'Open Vesta: Vesta and Memoria open, Ingenia and Adamas stay closed', JSON.stringify({ v, s1 }));
      // keys that must be refused
      await goTo(p, 'folders'); await p.click('#page-folders .pt-lockw [data-do="key"]'); await p.waitForTimeout(300);
      const changed = JSON.parse(madeText); changed.key.opens = ['focus', 'memoria', 'folders', 'build'];
      r = await paste(p, '#page-folders .pt-lockw', JSON.stringify(changed));
      ok(r.bad === 'Its signature does not match: it was changed, or it is not from the owner of Phaistos.', 'a key changed after signing is refused', JSON.stringify(r));
      const ended = await signKey(owner, { n: nid(), for: 'Tomas Reed', opens: ['folders'], plan: 'pages', from: offset(-40), until: offset(-1), made: new Date().toISOString(), app: 'phaistos' });
      r = await paste(p, '#page-folders .pt-lockw', JSON.stringify(ended));
      ok(/^It ended on .+\.$/.test(r.bad), 'a key that has ended is refused, with its day', JSON.stringify(r));
      const early = await signKey(owner, { n: nid(), for: 'Tomas Reed', opens: ['folders'], plan: 'pages', from: offset(3), made: new Date().toISOString(), app: 'phaistos' });
      r = await paste(p, '#page-folders .pt-lockw', JSON.stringify(early));
      ok(/^It begins on .+\.$/.test(r.bad), 'a key that has not begun is refused, with its day', JSON.stringify(r));
      const foreign = await signKey(other, { n: nid(), for: 'Tomas Reed', opens: ['folders'], plan: 'pages', from: offset(-1), made: new Date().toISOString(), app: 'phaistos' });
      r = await paste(p, '#page-folders .pt-lockw', JSON.stringify(foreign));
      ok(r.bad === 'Its signature does not match: it was changed, or it is not from the owner of Phaistos.', 'a key signed by another owner key is refused', JSON.stringify(r));
      r = await paste(p, '#page-folders .pt-lockw', '{"kind":"something else"}');
      ok(r.bad === 'This is not a key for Phaistos’s pages.', 'a file that is not a key is named as such', JSON.stringify(r));
      r = await paste(p, '#page-folders .pt-lockw', '{not a key at all}');
      ok(r.bad === 'This file could not be read.', 'broken text is refused', JSON.stringify(r));
      s1 = await st(p); ok(s1.keys === 1 && s1.open.join() === 'focus,memoria', 'no refused key is kept, and nothing more opens', JSON.stringify(s1));
      // a key until a date, for Ingenia alone
      const monthly = await signKey(owner, { n: nid(), for: 'Tomas Reed', opens: ['folders'], plan: 'pages', from: offset(-2), until: offset(30), made: new Date().toISOString(), app: 'phaistos' });
      r = await paste(p, '#page-folders .pt-lockw', JSON.stringify(monthly));
      ok(/^This key opens Ingenia Until .+\. Signed by the owner of Phaistos on .+, for Tomas Reed\.$/.test(r.ok), 'a key for Ingenia until a date is checked and named', JSON.stringify(r));
      await p.click('#page-folders .pt-lockw [data-do="openpg"]'); await p.waitForTimeout(900);
      v = await pageNow(p, 'folders'); ok(!v.locked && v.shown >= 2, 'Open Ingenia opens it', JSON.stringify(v));
      await openOwn(p);
      const y2 = await p.evaluate(() => { const w = document.querySelector('#phxPagesSet .pt-yours'); return { title: w.querySelector('.pt-title').textContent, chips: [...w.querySelectorAll('.pt-chip')].map((c) => c.textContent.trim()) }; });
      ok(y2.title === 'Vesta, Memoria and Ingenia' && y2.chips[0] === 'Open' && y2.chips[1] === 'Open' && /^Open until .+/.test(y2.chips[2]) && y2.chips[3] === 'With Pro', 'Your pages: each page says how it is open', JSON.stringify(y2));
      // Keys on this device: one removed
      await p.click('#phxPagesSet .pt-yours [data-y="keys"]'); await p.waitForTimeout(300);
      const krows = await p.evaluate(() => [...document.querySelectorAll('#phxPagesSet .pt-setsheet .pt-krow')].map((x) => x.innerText.replace(/\s+/g, ' ').trim()));
      ok(krows.length === 2 && /^Plus: Vesta and Memoria for good · For Mara Quill Remove$/.test(krows[0]) && /^Ingenia until .+ · For Tomas Reed Remove$/.test(krows[1]), 'Keys on this device lists both', JSON.stringify(krows));
      await p.click('#phxPagesSet .pt-setsheet .pt-krow [data-do="rm"][data-i="0"]'); await p.waitForTimeout(700);
      const yes = await p.evaluate(() => { const bs = [...document.querySelectorAll('button')].filter((x) => x.offsetParent && x.textContent.trim() === 'Remove' && !x.closest('#phxPagesSet')); if (bs.length) { bs[bs.length - 1].click(); return true; } return false; });
      await p.waitForTimeout(700);
      s1 = await st(p);
      ok(yes && s1.keys === 1 && s1.open.join() === 'folders', 'Remove asks first, then the key goes and Vesta and Memoria close again', JSON.stringify({ yes, s1 }));
      // the buyer's view off: every page open again (selling is off); the owner key removed
      await openOwn(p);
      await p.evaluate(() => document.querySelector('#phxPagesSet input[data-o="buyer"]').click()); await p.waitForTimeout(600);
      s1 = await st(p); ok(!s1.buyer && s1.open.length === 4, 'turning the buyer\'s view off opens every page again', JSON.stringify(s1));
      await toasts(p);
      await p.click('#phxPagesSet [data-own="forget"]'); await p.waitForTimeout(700);
      const yes2 = await p.evaluate(() => { const bs = [...document.querySelectorAll('button')].filter((x) => x.offsetParent && x.textContent.trim() === 'Remove' && !x.closest('#phxPagesSet')); if (bs.length) { bs[bs.length - 1].click(); return true; } return false; });
      await p.waitForTimeout(900);
      s1 = await st(p); tt = await toasts(p);
      const ownGone = await p.evaluate(() => !document.querySelector('#phxPagesSet .pt-own'));
      ok(yes2 && !s1.owner && ownGone && tt.includes('Your owner key is no longer on this device.'), 'Remove my owner key asks first, then takes it and its card away', JSON.stringify({ yes2, s1, tt }));
      await ctx.close();
    }

    // ================= 3. a test copy with selling on: a buyer's device =================
    {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB', acceptDownloads: true });
      const p = await newPage(ctx);
      await ready(p, base + 'on/phaistos.html'); await enter(p);
      let s2 = await st(p);
      ok(s2.selling && !s2.open.length && s2.ready, 'with selling on, a device with no key finds the four pages closed', JSON.stringify(s2));
      for (const pg of ['focus', 'memoria', 'folders', 'build']) { await goTo(p, pg); const v = await pageNow(p, pg); ok(v.locked && v.plaque && v.shown === 0, pg + ' is closed behind its plaque', JSON.stringify(v)); }
      await goTo(p, 'focus');
      await fourLooks(p, '#page-focus .pt-lockw .pt-plaque', 'the plaque on Vesta', 'plaque-vesta');
      await p.click('#page-focus .pt-lockw [data-do="pay"]'); await p.waitForTimeout(300);
      await fourLooks(p, '#page-focus .pt-lockw .pt-plaque', 'the ways to pay', 'plaque-pay');
      await p.click('#page-focus .pt-lockw [data-do="back"]'); await p.waitForTimeout(300);
      await p.click('#page-focus .pt-lockw [data-do="key"]'); await p.waitForTimeout(300);
      await p.fill('#page-focus .pt-lockw .pt-paste', '{"kind":"something else"}'); await p.waitForTimeout(600);
      await fourLooks(p, '#page-focus .pt-lockw .pt-plaque', 'the key sheet, with a refusal', 'plaque-key');
      await p.click('#page-focus .pt-lockw [data-do="back"]'); await p.waitForTimeout(300);
      // French: the plaque and the ways to pay
      await p.evaluate(async () => { IngLang.set('fr'); await new Promise((r) => setTimeout(r, 1000)); });
      let v = await pageNow(p, 'focus');
      ok(v.title === 'Ouvrir Vesta' && v.eyebrow === 'Fait partie de Plus et Pro' && /Une fois, pour toujours/.test(v.text) && /4,99/.test(v.text), 'in French, the plaque speaks French, with French prices', JSON.stringify({ t: v.title, e: v.eyebrow, x: v.text.slice(0, 160) }));
      let left = await leftEnglish(p, 'fr'); ok(!left.length, 'in French, nothing on the plaque stays in English', JSON.stringify(left));
      await p.click('#page-focus .pt-lockw [data-do="pay"]'); await p.waitForTimeout(400);
      v = await pageNow(p, 'focus');
      ok(/Comment souhaitez-vous payer[\u00a0\u202f]\?/.test(v.text) && /Plus[\u00a0\u202f]: Vesta et Memoria, à vous pour de bon/.test(v.text), 'in French, the ways to pay keep the French space before ? and :', v.text.slice(0, 240));
      left = await leftEnglish(p, 'fr'); ok(!left.length, 'in French, nothing in the ways to pay stays in English', JSON.stringify(left));
      await p.click('#page-focus .pt-lockw [data-do="back"]'); await p.waitForTimeout(300);
      await p.evaluate(async () => { IngLang.set('es'); await new Promise((r) => setTimeout(r, 900)); });
      v = await pageNow(p, 'focus');
      ok(v.title === 'Abrir Vesta', 'in Spanish, the plaque speaks Spanish', v.title);
      await p.evaluate(async () => { IngLang.set('en'); await new Promise((r) => setTimeout(r, 700)); });
      // Settings: Change plan, and a Pro key
      await openOwn(p);
      let y = await p.evaluate(() => { const w = document.querySelector('#phxPagesSet .pt-yours'); return { title: w.querySelector('.pt-title').textContent, keys: [...w.querySelectorAll('.pt-keys button')].map((x) => x.textContent.trim()), own: !!document.querySelector('#phxPagesSet .pt-own') }; });
      ok(y.title === 'Four pages to open' && y.keys.join() === 'Change plan,I have a key,Restore a purchase' && !y.own, 'Your pages on a buyer\'s device', JSON.stringify(y));
      await fourLooks(p, '#phxPagesSet .pt-plaque', 'Your pages (selling on)', 'buyer-card', '#phxPagesSet');
      await p.click('#phxPagesSet .pt-yours [data-y="plans"]'); await p.waitForTimeout(400);
      const inSet = await p.evaluate(() => { const h = document.querySelector('#phxPagesSet .pt-setsheet'); return { view: h.getAttribute('data-view'), plans: h.querySelectorAll('.pt-plan').length, back: !!h.querySelector('[data-do="back"]') }; });
      ok(inSet.view === 'plans' && inSet.plans === 3 && inSet.back, 'Change plan shows the plans in Settings, with a Back key', JSON.stringify(inSet));
      await p.click('#phxPagesSet .pt-setsheet [data-do="back"]'); await p.waitForTimeout(300);
      ok(await p.evaluate(() => !!document.querySelector('#phxPagesSet .pt-yours')), 'Back returns to Your pages');
      await p.click('#phxPagesSet .pt-yours [data-y="restore"]'); await p.waitForTimeout(300);
      const lede = await p.evaluate(() => document.querySelector('#phxPagesSet .pt-setsheet .pt-lede').textContent);
      ok(lede === 'To restore, bring the same key file again: a key opens its pages on any of your devices.', 'Restore a purchase asks for the same key file', lede);
      const pro = await signKey(owner, { n: nid(), for: 'Ines Darrow', opens: ['focus', 'memoria', 'folders', 'build'], plan: 'pro', from: offset(-1), made: new Date().toISOString(), app: 'phaistos' });
      const r = await paste(p, '#phxPagesSet .pt-setsheet', JSON.stringify(pro));
      ok(/^This key opens Pro: Vesta, Memoria, Ingenia and Adamas Yours to keep\./.test(r.ok), 'a Pro key is checked and named', JSON.stringify(r));
      s2 = await st(p); ok(s2.open.length === 4 && s2.keys === 1, 'a Pro key opens the four pages', JSON.stringify(s2));
      await p.click('#phxPagesSet .pt-setsheet [data-do="openpg"]'); await p.waitForTimeout(900);
      v = await pageNow(p, 'focus'); ok(v.active && !v.locked && v.shown >= 2, 'Open Vesta from Settings goes to Vesta, open', JSON.stringify(v));
      await openOwn(p);
      y = await p.evaluate(() => { const w = document.querySelector('#phxPagesSet .pt-yours'); return { title: w.querySelector('.pt-title').textContent, chips: [...w.querySelectorAll('.pt-chip')].map((c) => c.textContent.trim()) }; });
      ok(y.title === 'Pro, yours to keep' && y.chips.join() === 'Open,Open,Open,Open', 'Your pages: Pro, yours to keep', JSON.stringify(y));
      // kept after a reload
      await p.reload({ waitUntil: 'commit', timeout: 300000 });
      await settle(p);
      await enter(p); await p.waitForTimeout(800);
      s2 = await st(p); ok(s2.open.length === 4 && s2.keys === 1, 'the key is kept: after a reload the four pages are still open', JSON.stringify(s2));
      await goTo(p, 'build'); v = await pageNow(p, 'build'); ok(!v.locked && v.shown >= 2, 'Adamas opens after the reload', JSON.stringify(v));
      // the owner key on a version that sells: her own device stays open with no key of its own
      await p.evaluate(() => { state.phxPages.keys = []; saveState(); });
      await p.reload({ waitUntil: 'commit', timeout: 300000 });
      await settle(p);
      await enter(p); await p.waitForTimeout(800);
      s2 = await st(p); ok(!s2.open.length, 'with its key taken away, the buyer\'s device is closed again', JSON.stringify(s2));
      await openOwn(p); await p.click('#phxPagesSet .pt-yours [data-y="key"]'); await p.waitForTimeout(300);
      await paste(p, '#phxPagesSet .pt-setsheet', JSON.stringify(owner.sealed));
      await p.fill('#phxPagesSet .pt-pw', PASSWORD); await p.click('#phxPagesSet [data-do="ownkeep"]'); await p.waitForTimeout(3500);
      s2 = await st(p);
      const note = await p.evaluate(() => { const o = document.querySelector('#phxPagesSet .pt-own .pt-note'); return o ? o.textContent : ''; });
      ok(s2.owner && s2.open.length === 4 && note === 'This version sells the pages. Your own devices stay open while your owner key is on them.', 'the owner key keeps the owner\'s own device open on a version that sells', JSON.stringify({ s2, note }));
      // Phaistos opened again later: the owner key is still kept, and signing asks its password once
      await p.reload({ waitUntil: 'commit', timeout: 300000 });
      await settle(p);
      await enter(p); await p.waitForTimeout(800);
      s2 = await st(p); ok(s2.owner && s2.open.length === 4, 'after a reload the owner key is still on the device, and the pages are open', JSON.stringify(s2));
      await openOwn(p);
      await p.fill('#phxPagesSet [data-mkname]', 'Ines Darrow'); await p.waitForTimeout(100);
      await p.click('#phxPagesSet [data-mk="folders"]'); await p.waitForTimeout(150);
      await p.click('#phxPagesSet [data-lasts="good"]'); await p.waitForTimeout(150);
      const dl3 = p.waitForEvent('download', { timeout: 40000 }).catch(() => null);
      await p.click('#phxPagesSet [data-own="sign"]'); await p.waitForTimeout(700);
      const ask3 = await p.evaluate(() => { const b = document.querySelector('.pt-pwask'); return b && b.offsetParent ? { h: b.querySelector('h3').textContent, go: b.querySelector('[data-pw="go"]').textContent, no: b.querySelector('[data-pw="no"]').textContent } : null; });
      ok(ask3 && ask3.h === 'The password of your owner key' && ask3.go === 'Sign' && ask3.no === 'Cancel', 'signing after a reload asks the owner key\'s password', JSON.stringify(ask3));
      await toasts(p);
      await p.fill('.pt-pwask .pt-pw2', 'not the password'); await p.click('.pt-pwask [data-pw="go"]'); await p.waitForTimeout(3500);
      let t3 = await toasts(p);
      ok(t3.includes('That password does not open the key.') && await p.evaluate(() => !!document.querySelector('.pt-pwask')), 'a wrong password signs nothing, and the question stays', JSON.stringify(t3));
      await p.fill('.pt-pwask .pt-pw2', PASSWORD); await p.click('.pt-pwask [data-pw="go"]');
      const d3 = await dl3; let k3 = null;
      if (d3) { const fp = path.join(WORK, 'made-key3.json'); await d3.saveAs(fp); k3 = JSON.parse(fs.readFileSync(fp, 'utf8')); fs.unlinkSync(fp); }
      ok(k3 && k3.key.for === 'Ines Darrow' && k3.key.opens.join() === 'folders' && k3.key.plan === 'pages' && await verifyKey(owner, k3), 'with the right password, a key for Ingenia alone is signed and saved', k3 ? JSON.stringify(k3.key) : 'no file');
      await ctx.close();
    }
    ok(!errs.length, 'no fault in the page', JSON.stringify(errs.slice(0, 5)));
  } finally {
    await b.close(); srv.close();
    for (const dir of ['built', 'off', 'on']) fs.rmSync(path.join(WORK, dir), { recursive: true, force: true });
  }
  console.log(`\n${pass} passed, ${fail} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the test stopped: ' + (e && e.stack || e)); process.exit(1); });

// NO LICENCE IS GRANTED. See LICENCE.txt.
// Phaistos 4.12: the tiers (Domus, Villa, Palatium), Custodia among the paid pages and its ways back open to all, and Selling these
// pages shown without an owner key while nothing is sold. Phaistos's own test, kept with its pass. Every person named here is invented,
// and so is every owner key it uses: the test makes them; the owner's own key is never used, and no copy it makes is kept.
//   node t_pages412.js <phaistos.html, 4.12> [--work <folder for the test copies>] [--shots <folder>]
// 1. The page as built (selling off): Your pages in three tiers; Selling these pages with no owner key, its owner key block with room
//    between its parts; prices by tier; no "One page"; a buyer's view: Vesta's four plans, Ingenia's three, Custodia's two and its ways
//    back; Make my owner key (short and unequal passwords refused), its file, its public part, a Domus key signed and checked; French.
// 2. A copy with selling on (a buyer's device): no selling room; a key made on the device does not open anything; a Domus key opens
//    Vesta and Memoria only; a Palatium key opens all five; Custodia's ways back open it for the visit.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path'), http = require('http'), os = require('os');
const { webcrypto } = require('crypto'); const subtle = webcrypto.subtle;
const arg = (k) => process.argv.includes(k) ? process.argv[process.argv.indexOf(k) + 1] : null;
const PAGE = path.resolve(process.argv[2] || '');
const SHOTS = arg('--shots');
const WORK = path.resolve(arg('--work') || fs.mkdtempSync(path.join(os.tmpdir(), 'phx-412-')));
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
function canon(v) {
  if (v === null || typeof v !== 'object') return JSON.stringify(v);
  if (Array.isArray(v)) return '[' + v.map(canon).join(',') + ']';
  return '{' + Object.keys(v).sort().filter((k) => v[k] !== undefined).map((k) => JSON.stringify(k) + ':' + canon(v[k])).join(',') + '}';
}
const b64u = (u8) => Buffer.from(u8).toString('base64url');
async function makeOwner() {
  const kp = await subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
  const j = await subtle.exportKey('jwk', kp.publicKey); const pub = { crv: j.crv, kty: j.kty, x: j.x, y: j.y };
  const kid = b64u(new Uint8Array(await subtle.digest('SHA-256', Buffer.from(canon(pub))))).slice(0, 22);
  return { kid, pub, priv: kp.privateKey };
}
async function signKey(owner, body) {
  const sig = new Uint8Array(await subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, owner.priv, Buffer.from(canon(body))));
  return { kind: 'phaistos-pages-key', v: 1, kid: owner.kid, key: body, sig: b64u(sig) };
}
async function verifyWith(jwk, file) {
  const k = await subtle.importKey('jwk', { kty: jwk.kty, crv: jwk.crv, x: jwk.x, y: jwk.y }, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['verify']);
  return subtle.verify({ name: 'ECDSA', hash: 'SHA-256' }, k, Buffer.from(file.sig, 'base64url'), Buffer.from(canon(file.key)));
}
const day = (d) => d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2);
const nid = () => b64u(webcrypto.getRandomValues(new Uint8Array(9)));
function copies(owner) {
  const s = fs.readFileSync(PAGE, 'utf8');
  const re = /  var SHEET = (\{[^\n]*\});\n  var OWNER = (\[[^\n]*\]);\n/g; const all = [...s.matchAll(re)];
  if (all.length !== 1) throw new Error('the sheet and keys were not found once');
  const sheet = JSON.parse(all[0][1]);
  const make = (dir, sh, own) => {
    const d = path.join(WORK, dir); fs.mkdirSync(d, { recursive: true });
    fs.writeFileSync(path.join(d, 'phaistos.html'), own ? s.replace(all[0][0], () => '  var SHEET = ' + JSON.stringify(sh) + ';\n  var OWNER = ' + own + ';\n') : s);
    for (const f of fs.readdirSync(path.dirname(PAGE))) if (/^carried-.*\.txt$/.test(f)) { const to = path.join(d, f); if (!fs.existsSync(to)) fs.symlinkSync(path.join(path.dirname(PAGE), f), to); }
  };
  make('built', sheet, null);
  make('selling', Object.assign({}, sheet, { selling: true }), JSON.stringify([{ kid: owner.kid, jwk: owner.pub }]));
  return sheet;
}
function serve() { return new Promise((res) => { const srv = http.createServer((q, r) => { const f = path.join(WORK, path.normalize(decodeURIComponent(q.url.split('?')[0])));
  if (!f.startsWith(WORK + path.sep)) { r.writeHead(403); r.end(); return; } fs.stat(f, (e, st) => { if (e || !st.isFile()) { r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html; charset=utf-8' : 'text/plain; charset=utf-8', 'Content-Length': st.size, 'Cache-Control': 'no-store' }); fs.createReadStream(f).pipe(r); }); });
  srv.listen(0, '127.0.0.1', () => res(srv)); }); }
async function settle(p) {
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForFunction(() => !!(window.PhxPages && PhxPages.state().ready), null, { timeout: 120000, polling: 100 });
  await p.waitForTimeout(1200);
}
async function ready(p, url) { await p.goto(url, { waitUntil: 'commit', timeout: 300000 }); await settle(p); }
async function enter(p) {
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked); if (tick) tick.click();
    const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(900);
  await p.evaluate(() => { const o = window.ingToast; window.__toasts = []; window.ingToast = function (t) { window.__toasts.push(String(t)); try { return o && o.apply(this, arguments); } catch (e) {} }; });
}
const toasts = (p) => p.evaluate(() => { const t = window.__toasts.slice(); window.__toasts.length = 0; return t; });
const openOwn = (p) => p.evaluate(async () => { go('settings'); await new Promise((r) => setTimeout(r, 700));
  const t = document.getElementById('rmT-settings-own') || document.querySelector('#rmTabs-settings [data-room="own"]'); if (t) t.click(); await new Promise((r) => setTimeout(r, 900)); });
const goTo = (p, pg) => p.evaluate(async (pg) => { go(pg); await new Promise((r) => setTimeout(r, 1000)); }, pg);
const st = (p) => p.evaluate(() => PhxPages.state());
const plans = (p, pg) => p.evaluate((pg) => { const sec = document.getElementById('page-' + pg); const w = sec && sec.querySelector('.pt-lockw');
  return { closed: !!(sec && sec.classList.contains('phx-pg-locked')), plans: w ? [...w.querySelectorAll('.pt-plan')].map((b) => b.getAttribute('data-plan')) : [],
    names: w ? [...w.querySelectorAll('.pt-plan .pt-name')].map((n) => n.textContent) : [], eyebrow: w && w.querySelector('.pt-eyebrow') ? w.querySelector('.pt-eyebrow').textContent : '',
    ways: !!(w && w.querySelector('[data-do="ways"]')), text: w ? w.innerText : '' }; }, pg);
async function setLook(p, pal, night) { await p.evaluate(async ([pal, night]) => { try { window.__phaistosPalette(pal); } catch (e) {} const isN = document.body.getAttribute('data-theme') === 'night';
  if (isN !== night && typeof toggleTheme === 'function') toggleTheme(); await new Promise((r) => setTimeout(r, 700)); }, [pal, night]); }
async function shot(p, sel, name) { if (!SHOTS) return; fs.mkdirSync(SHOTS, { recursive: true }); const el = await p.$(sel); if (!el) return;
  await el.scrollIntoViewIfNeeded().catch(() => {}); await p.evaluate((sel) => { const r = document.querySelector(sel).getBoundingClientRect(); window.scrollBy(0, r.top - 120); }, sel);
  await p.waitForTimeout(400); await el.screenshot({ path: path.join(SHOTS, name + '.png') }).catch(() => {}); }
async function download(p, click) { const [d] = await Promise.all([p.waitForEvent('download', { timeout: 60000 }), click()]); const f = await d.path(); return { name: d.suggestedFilename(), text: fs.readFileSync(f, 'utf8') }; }

(async () => {
  const t0 = Date.now();
  if (!fs.existsSync(PAGE)) { console.log('usage: node t_pages412.js <phaistos.html> [--work <folder>] [--shots <folder>]'); process.exit(2); }
  const ownerA = await makeOwner();
  const sheet = copies(ownerA);
  ok(sheet.selling === false && ['one', 'domus', 'villa', 'palatium'].every((k) => sheet.prices[k] && sheet.prices[k].once > 0 && sheet.prices[k].month > 0) && !sheet.prices.plus && !sheet.prices.pro,
    'the page as built carries selling off, and prices for each page and the three tiers', JSON.stringify(sheet.prices));
  const srv = await serve(), base = 'http://127.0.0.1:' + srv.address().port + '/';
  const b = await pw.chromium.launch(); const errs = [];
  const newPage = async (ctx) => { const p = await ctx.newPage(); p.on('pageerror', (e) => errs.push(e.message.slice(0, 300))); p.on('dialog', (d) => d.dismiss().catch(() => {})); return p; };
  try {
    // ================= 1. the page as built =================
    {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB', acceptDownloads: true });
      const p = await newPage(ctx);
      await ready(p, base + 'built/phaistos.html'); await enter(p);
      const s0 = await st(p);
      ok(s0.selling === false && s0.open.length === 5 && !s0.owner && s0.ready, 'selling is off: the five pages are open (Custodia among them), with no owner key', JSON.stringify(s0));
      await openOwn(p);
      const y = await p.evaluate(() => { const c = document.querySelector('#phxPagesSet .pt-yours'); return c ? { tiers: [...c.querySelectorAll('.pt-tier')].map((t) => ({ name: t.querySelector('.pt-tiername b').textContent,
        what: t.querySelector('.pt-tiername span').textContent, pages: [...t.querySelectorAll('.pt-pg .pt-name')].map((n) => n.textContent) })), text: c.innerText } : null; });
      ok(y && JSON.stringify(y.tiers) === JSON.stringify([{ name: 'Domus', what: 'Your days', pages: ['Vesta', 'Memoria'] }, { name: 'Villa', what: 'Your work', pages: ['Ingenia', 'Adamas'] },
        { name: 'Palatium', what: 'Everything, kept safe', pages: ['Custodia'] }]) && /Each tier brings everything in the one before it/.test(y.text), 'Your pages: the five pages grouped in their three tiers, with the ladder said', JSON.stringify(y && y.tiers));
      const own = await p.evaluate(() => { const c = document.querySelector('#phxPagesSet .pt-own'); if (!c || !c.offsetParent) return null;
        const box = (e) => { const r = e.getBoundingClientRect(); return { top: r.top, bottom: r.bottom, left: r.left, right: r.right }; };
        const state = c.querySelector('.pt-ownnone'), acts = [...c.querySelectorAll('.pt-ownact')];
        return { title: c.querySelector('.pt-title').textContent, rows: [...c.querySelectorAll('.pt-table tr td:first-child')].map((td) => td.childNodes[0].textContent),
          state: state ? state.innerText.replace(/\s+/g, ' ') : '', acts: acts.map((a) => ({ id: a.getAttribute('data-own'), t: a.querySelector('.pt-row-t').textContent, box: box(a) })),
          stateBox: state ? box(state) : null, sign: !!c.querySelector('[data-own="sign"]'), onePage: /One page/.test(c.innerText) }; });
      ok(own && own.title === 'Selling these pages' && /Not on this device yet/.test(own.state) && !own.sign, 'Selling these pages shows with no owner key, and Make a key waits for the owner key', JSON.stringify(own && { t: own.title, s: own.state, sign: own.sign }));
      ok(own && JSON.stringify(own.rows) === JSON.stringify(['Each page', 'Domus', 'Villa', 'Palatium']) && !own.onePage, 'the prices: each page, then Domus, Villa and Palatium; no "One page"', JSON.stringify(own && own.rows));
      const gapA = own && own.acts.length === 2 ? Math.min(own.acts[0].box.top, own.acts[1].box.top) - own.stateBox.bottom : -1;
      const gapB = own && own.acts.length === 2 ? (own.acts[1].box.left - own.acts[0].box.right) : -1;
      ok(own && own.acts.map((a) => a.id).join() === 'newkey,bring' && own.acts[0].t === 'Make my owner key' && own.acts[1].t === 'Bring in my owner key' && gapA >= 16 && gapB >= 12,
        'the owner key block: its state, then its two tiles, with room between them (' + Math.round(gapA) + ' px below the state, ' + Math.round(gapB) + ' px between the tiles)', JSON.stringify(own && own.acts));
      for (const [pal, night] of [['sky', false], ['sky', true], ['blush', false], ['blush', true]]) { await setLook(p, pal, night); await shot(p, '#phxPagesSet .pt-own', 'sell-' + pal + (night ? '-night' : '-day')); }
      await setLook(p, 'sky', false);
      // a buyer's view, with no key
      await p.evaluate(async () => { const c = document.querySelector('#phxPagesSet input[data-o="buyer"]'); c.checked = true; c.dispatchEvent(new Event('change', { bubbles: true })); await new Promise((r) => setTimeout(r, 700)); });
      ok((await st(p)).buyer === true && (await st(p)).open.length === 0, 'See Phaistos as a buyer works with no owner key: the five pages close', JSON.stringify(await st(p)));
      await goTo(p, 'focus'); const v = await plans(p, 'focus');
      ok(v.closed && v.plans.join() === 'one,domus,villa,palatium' && v.names.join() === 'Vesta,Domus,Villa,Palatium' && /Part of Domus, Villa and Palatium/i.test(v.eyebrow) && !/One page/.test(v.text),
        'Vesta, closed: Vesta itself, then Domus, Villa and Palatium', JSON.stringify(v));
      await shot(p, '#page-focus .pt-lockw .pt-plaque', 'plans-focus');
      await goTo(p, 'folders'); const g = await plans(p, 'folders');
      ok(g.closed && g.plans.join() === 'one,villa,palatium', 'Ingenia, closed: Ingenia itself, then Villa and Palatium', JSON.stringify(g));
      await goTo(p, 'custodia'); const cu = await plans(p, 'custodia');
      ok(cu.closed && cu.plans.join() === 'one,palatium' && cu.ways, "Custodia, closed: Custodia itself, Palatium, and its ways back offered", JSON.stringify(cu));
      await toasts(p);
      await p.evaluate(async () => { document.querySelector('#page-custodia [data-do="ways"]').click(); await new Promise((r) => setTimeout(r, 900)); });
      const cu2 = await plans(p, 'custodia'), tw = await toasts(p);
      ok(!cu2.closed && tw.some((x) => /Custodia is open for this visit/.test(x)), "Custodia's ways back open it for the visit, with no purchase", JSON.stringify({ cu2, tw }));
      // Make my owner key
      await openOwn(p);
      await p.evaluate(async () => { const c = document.querySelector('#phxPagesSet input[data-o="buyer"]'); if (c && c.checked) { c.checked = false; c.dispatchEvent(new Event('change', { bubbles: true })); } await new Promise((r) => setTimeout(r, 500)); });
      await p.evaluate(() => document.querySelector('#phxPagesSet [data-own="newkey"]').click()); await p.waitForTimeout(600);
      const dlg = await p.evaluate(() => { const d = document.querySelector('.pt-mkown'); return d ? { h: d.querySelector('h3').textContent, inputs: d.querySelectorAll('input[type=password]').length } : null; });
      ok(dlg && dlg.h === 'Make your owner key' && dlg.inputs === 2, 'Make my owner key asks for a password, twice', JSON.stringify(dlg));
      await toasts(p);
      await p.fill('.pt-mkown .pt-pw2', 'short words'); await p.fill('.pt-mkown .pt-pw2b', 'short words'); await p.click('.pt-mkown [data-pw="go"]'); await p.waitForTimeout(500);
      const t1 = await toasts(p);
      await p.fill('.pt-mkown .pt-pw2', 'invented test words ' + nid()); await p.fill('.pt-mkown .pt-pw2b', 'something else entirely'); await p.click('.pt-mkown [data-pw="go"]'); await p.waitForTimeout(500);
      const t2 = await toasts(p);
      ok(t1.some((x) => /at least twelve characters/.test(x)) && t2.some((x) => /not the same/.test(x)) && !(await st(p)).owner, 'a short password and two unequal ones are refused, and no key is made', JSON.stringify({ t1, t2 }));
      const PW = 'invented test words ' + nid();
      await p.fill('.pt-mkown .pt-pw2', PW); await p.fill('.pt-mkown .pt-pw2b', PW);
      const kf = await download(p, () => p.click('.pt-mkown [data-pw="go"]'));
      await p.waitForTimeout(1200);
      const sealed = JSON.parse(kf.text);
      ok(/^phaistos-owner-key-\d{4}-\d\d-\d\d\.json$/.test(kf.name) && sealed.kind === 'offline-project-owner-key' && sealed.enc && sealed.enc.iter >= 600000 && sealed.pub && sealed.kid && !/"d"\s*:/.test(kf.text),
        'the owner key is made, sealed with its password, and saved as a file (no private part in the clear)', kf.name);
      const s1 = await st(p); const card = await p.evaluate(() => { const c = document.querySelector('#phxPagesSet .pt-own'); return c ? { text: c.innerText, sign: !!c.querySelector('[data-own="sign"]'), pub: !!c.querySelector('[data-own="pub"]') } : null; });
      ok(s1.owner && card && card.sign && card.pub && /Your owner key is on this device/.test(card.text), 'with it, the owner card offers Make a key and its public part', JSON.stringify({ owner: s1.owner, sign: card && card.sign, pub: card && card.pub }));
      const pf = await download(p, () => p.evaluate(() => document.querySelector('#phxPagesSet [data-own="pub"]').click()));
      const pubf = JSON.parse(pf.text);
      ok(pubf.kind === 'phaistos-owner-public' && pubf.kid === sealed.kid && pubf.jwk && pubf.jwk.x === sealed.pub.x && !('d' in pubf.jwk), 'its public part is saved: its id and public key, nothing secret', pf.name);
      // a Domus key, signed here and checked with the public part
      await p.fill('#phxPagesSet [data-mkname]', 'Ada Invented');
      await p.evaluate(() => document.querySelector('#phxPagesSet [data-mk="domus"]').click()); await p.waitForTimeout(300);
      const kd = await download(p, async () => { await p.evaluate(() => document.querySelector('#phxPagesSet [data-own="sign"]').click()); await p.waitForTimeout(400);
        const box = await p.$('.pt-pwask:not(.pt-mkown) .pt-pw2'); if (box) { await p.fill('.pt-pwask:not(.pt-mkown) .pt-pw2', PW); await p.click('.pt-pwask:not(.pt-mkown) [data-pw="go"]'); } });
      const dk = JSON.parse(kd.text);
      ok(dk.kind === 'phaistos-pages-key' && dk.kid === sealed.kid && dk.key.opens.join() === 'focus,memoria' && dk.key.plan === 'domus' && await verifyWith(pubf.jwk, dk),
        'a Domus key for an invented person is signed here, opens Vesta and Memoria, and its signature holds with the public part', JSON.stringify(dk.key));
      await p.reload({ waitUntil: 'commit' }); await settle(p);
      ok((await st(p)).owner === true, 'after a restart, the owner key made here still counts while nothing is sold');
      // French
      await p.evaluate(async () => { try { IngLang.set('fr'); } catch (e) { try { setLang('fr'); } catch (_) {} } await new Promise((r) => setTimeout(r, 900)); });
      await enter(p).catch(() => {}); await openOwn(p);
      const fr = await p.evaluate(() => { const X = JSON.parse(document.getElementById('ing-lang-fr').textContent).x; const out = [];
        for (const root of document.querySelectorAll('#phxPagesSet .pt-root, #phxPagesSet')) { const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
          for (let n = w.nextNode(); n; n = w.nextNode()) { const t = n.nodeValue.replace(/\s+/g, ' ').trim(); if (t && X[t] && X[t] !== t) out.push(t); } }
        return { left: [...new Set(out)].slice(0, 6), title: (document.querySelector('#phxPagesSet .pt-own .pt-title') || {}).textContent }; });
      ok(fr.title === 'Vendre ces pages' && fr.left.length === 0, 'in French, the selling room and the tiers say every line in French', JSON.stringify(fr));
      await ctx.close();
    }
    // ================= 2. a buyer's device: selling on =================
    {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB' });
      const p = await newPage(ctx);
      await ready(p, base + 'selling/phaistos.html'); await enter(p);
      ok((await st(p)).open.length === 0, 'selling on: the five pages are closed on a device with no key', JSON.stringify(await st(p)));
      await openOwn(p);
      ok(await p.evaluate(() => !document.querySelector('#phxPagesSet .pt-own')), 'selling on: Selling these pages does not show on a buyer\'s device');
      // a key made on the device does not count while selling
      await p.evaluate(async () => { const k = await PermitCore.makeKey('invented device words ' + Math.random()); await PermitCore._.put('phx-pages-owner', k); });
      await p.reload({ waitUntil: 'commit' }); await settle(p); await enter(p);
      const s2 = await st(p);
      ok(!s2.owner && s2.open.length === 0, 'selling on: an owner key made on the device opens nothing (only a key this version carries counts)', JSON.stringify(s2));
      const today = day(new Date());
      const domus = await signKey(ownerA, { n: nid(), for: 'Ben Invented', opens: ['focus', 'memoria'], plan: 'domus', from: today, made: new Date().toISOString(), app: 'phaistos' });
      const r1 = await p.evaluate(async (f) => { const r = await PhxPages.check(f); return r; }, domus);
      ok(r1 && r1.ok, 'a Domus key signed by the owner this version carries is good', JSON.stringify(r1));
      await openOwn(p);
      await p.evaluate(() => document.querySelector('#phxPagesSet [data-y="key"]').click()); await p.waitForTimeout(500);
      await p.fill('#phxPagesSet .pt-paste', JSON.stringify(domus)); await p.waitForTimeout(1200);
      const s3 = await st(p);
      ok(s3.open.sort().join() === 'focus,memoria', 'the Domus key opens Vesta and Memoria, and nothing else', JSON.stringify(s3));
      const pal = await signKey(ownerA, { n: nid(), for: 'Cleo Invented', opens: ['focus', 'memoria', 'folders', 'build', 'custodia'], plan: 'palatium', from: today, made: new Date().toISOString(), app: 'phaistos' });
      await openOwn(p);
      await p.evaluate(async () => {   /* the sheet still shows the key just taken: back to Your pages, then I have a key */
        for (let i = 0; i < 3 && !document.querySelector('#phxPagesSet [data-y="key"]'); i++) { const bk = document.querySelector('#phxPagesSet [data-do="back"]'); if (!bk) break; bk.click(); await new Promise((r) => setTimeout(r, 400)); }
        const y = document.querySelector('#phxPagesSet [data-y="key"]'); if (y) y.click(); await new Promise((r) => setTimeout(r, 500)); });
      await p.fill('#phxPagesSet .pt-paste', JSON.stringify(pal)); await p.waitForTimeout(1200);
      const sheetNow = await p.evaluate(() => { const h = document.querySelector('#phxPagesSet'); return h ? h.innerText.replace(/\s+/g, ' ').slice(0, 400) : ''; });
      ok((await st(p)).open.length === 5, 'a Palatium key opens all five pages, Custodia included', JSON.stringify(await st(p)) + ' | sheet: ' + sheetNow);
      await ctx.close();
      const ctx2 = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB' });
      const p2 = await newPage(ctx2); await ready(p2, base + 'selling/phaistos.html'); await enter(p2);
      await goTo(p2, 'custodia'); const c1 = await plans(p2, 'custodia');
      await p2.evaluate(async () => { const w = document.querySelector('#page-custodia [data-do="ways"]'); if (w) w.click(); await new Promise((r) => setTimeout(r, 900)); });
      const c2 = await plans(p2, 'custodia');
      ok(c1.closed && c1.ways && !c2.closed, "selling on: Custodia's ways back still open it for the visit, with no purchase", JSON.stringify({ c1: c1.plans, ways: c1.ways, after: c2.closed }));
      await ctx2.close();
    }
  } finally { await b.close(); srv.close(); }
  ok(errs.length === 0, 'no page error', JSON.stringify(errs.slice(0, 3)));
  console.log(pass + ' passed, ' + fail + ' failed (' + Math.round((Date.now() - t0) / 1000) + ' s)');
  process.exit(fail ? 1 : 0);
})();

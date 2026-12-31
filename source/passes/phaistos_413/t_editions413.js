// PHAISTOS | Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.
// Phaistos 4.13: the Master edition and Phaistos Full, each opened by Day and by Night. Phaistos's own test, kept with its pass.
//   node t_editions413.js <folder with m/phaistos.html (Master) and f/phaistos.html (Full), and their carried files> [--shots <folder>]
// Master: its mark; the Author Studio's key, and its panel when the key is pressed; Selling these pages with no owner key; Your pages; five pages open.
// Full: its mark; no Author Studio (no key, no panel, none of its code); no Selling these pages; Your pages; five pages open;
// What is new without the Master edition's own parts. Both: no page error.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path'), http = require('http');
const ROOT = path.resolve(process.argv[2] || '.'); const SHOTS = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
let pass = 0, fail = 0; const ok = (c, what, info) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ROOT + path.sep)) { r.writeHead(403); r.end(); return; }
  fs.stat(f, (e, st) => { if (e || !st.isFile()) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html; charset=utf-8' : 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' }); fs.createReadStream(f).pipe(r); }); });
function news(file) { const s = fs.readFileSync(file, 'utf8'); const i = s.indexOf('var NEW=[') + 8, k = s.indexOf(']];', i) + 2; return JSON.parse(s.slice(i, k)); }
srv.listen(0, '127.0.0.1', async () => {
  const base = 'http://127.0.0.1:' + srv.address().port + '/'; const b = await pw.chromium.launch(); const t0 = Date.now();
  const nm = news(path.join(ROOT, 'm/phaistos.html')), nf = news(path.join(ROOT, 'f/phaistos.html'));
  ok(nm[0][0] === '4.13' && nm.length - nf.length === 4 && !nf.some((n) => /Author Studio|Selling these pages|owner key|as a buyer/.test(n[1])) && nf[0][0] === '4.13',
    "What is new: 4.13 first in both; Phaistos Full keeps every line but the four about the Master edition's own parts", JSON.stringify({ m: nm.length, f: nf.length }));
  ok(!fs.readFileSync(path.join(ROOT, 'f/phaistos.html'), 'utf8').includes('phx-au-js'), "Phaistos Full carries none of the Author Studio's code");
  try {
    for (const [ed, dir] of [['master', 'm'], ['full', 'f']]) for (const night of [false, true]) {
      const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'en-GB' }); const p = await ctx.newPage(); const errs = [];
      p.on('pageerror', (e) => errs.push(e.message.slice(0, 200)));
      await p.goto(base + dir + '/phaistos.html', { waitUntil: 'commit', timeout: 300000 });
      await p.waitForFunction(() => window.__ingReady === true && window.PhxPages && PhxPages.state().ready, null, { timeout: 300000, polling: 200 }); await p.waitForTimeout(1500);
      await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} }); await p.waitForTimeout(800);
      await p.evaluate(() => { const t = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked); if (t) t.click();
        const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); }); await p.waitForTimeout(900);
      await p.evaluate(async (night) => { const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night && typeof toggleTheme === 'function') toggleTheme(); await new Promise((r) => setTimeout(r, 800)); }, night);
      const look = night ? 'night' : 'day';
      const top = await p.evaluate(() => ({ ed: window.PHX_EDITION, meta: (document.querySelector('meta[name="phaistos-edition"]') || {}).content, v: window.PHX_VERSION,
        key: !!(document.getElementById('phxAuKey') && document.getElementById('phxAuKey').offsetParent), panel: !!document.getElementById('phxAu'), theme: document.body.getAttribute('data-theme') || 'day' }));
      if (SHOTS) { fs.mkdirSync(SHOTS, { recursive: true }); await p.screenshot({ path: path.join(SHOTS, ed + '-top-' + look + '.png'), clip: { x: 640, y: 0, width: 800, height: 64 } }); }
      top.panel = await p.evaluate(async () => { const k = document.getElementById('phxAuKey'); if (!k) return !!document.getElementById('phxAu');
        k.click(); await new Promise((r) => setTimeout(r, 700)); const pa = document.getElementById('phxAu'), rc = pa ? pa.getBoundingClientRect() : null; const open = !!(rc && rc.width > 100 && rc.height > 100 && getComputedStyle(pa).visibility !== 'hidden' && !pa.hidden); k.click(); await new Promise((r) => setTimeout(r, 500)); return open; });
      // 4.13: the Studio key between Display and About, and back again when the top bar loses it
      const key = await p.evaluate(async () => { const k = document.getElementById('phxAuKey'); if (!k) return { here: false };
        const at = { label: k.textContent.trim(), prev: k.previousElementSibling && k.previousElementSibling.id, next: k.nextElementSibling && k.nextElementSibling.id };
        k.remove(); await new Promise((r) => setTimeout(r, 1700)); const k2 = document.getElementById('phxAuKey');
        return Object.assign(at, { here: true, back: !!(k2 && k2.previousElementSibling && k2.previousElementSibling.id === 'displayBtn') }); });
      const tour = await p.evaluate(() => Array.isArray(window.ING_TOUR) && ING_TOUR.some((s) => s && s.ring === '#rmT-settings-author'));
      await p.evaluate(async () => { go('settings'); await new Promise((r) => setTimeout(r, 800)); const t = document.getElementById('rmT-settings-own') || document.querySelector('#rmTabs-settings [data-room="own"]'); if (t) t.click(); await new Promise((r) => setTimeout(r, 1200)); });
      const au = await p.evaluate(async () => { const tb = document.getElementById('rmT-settings-author'); const on = !!(tb && !tb.hidden && tb.getBoundingClientRect().width > 0);
        if (!on) return { tab: false, card: !!document.getElementById('wsStudio') };
        tb.click(); await new Promise((r) => setTimeout(r, 700)); const c = document.getElementById('wsStudio'), pane = document.getElementById('rmP-settings-author');
        const inRoom = !!(c && pane && pane.contains(c) && c.getBoundingClientRect().height > 40);
        const b = c ? [...c.querySelectorAll('button')].map((x) => x.textContent.trim()) : [];
        const op = c && c.querySelector('button.primary'); if (op) op.click(); await new Promise((r) => setTimeout(r, 800));
        const pa = document.getElementById('phxAu'), rc = pa ? pa.getBoundingClientRect() : null, opened = !!(rc && rc.width > 100);
        const kk = document.getElementById('phxAuKey'); if (opened && kk) { kk.click(); await new Promise((r) => setTimeout(r, 500)); }
        const own = document.getElementById('rmT-settings-own'); if (own) { own.click(); await new Promise((r) => setTimeout(r, 900)); }
        return { tab: true, card: inRoom, keys: b.join('|'), opened }; });
      const own = await p.evaluate(() => ({ sell: !!document.querySelector('#phxPagesSet .pt-own'), yours: !!document.querySelector('#phxPagesSet .pt-yours'), buyer: !!document.querySelector('#phxPagesSet input[data-o="buyer"]'),
        tiers: [...document.querySelectorAll('#phxPagesSet .pt-yours .pt-tiername b')].map((x) => x.textContent).join(), open: PhxPages.state().open.length, selling: PhxPages.state().selling }));
      if (SHOTS) { const el = await p.$('#phxPagesSet'); if (el) { await p.evaluate(() => { const r = document.getElementById('phxPagesSet').getBoundingClientRect(); window.scrollBy(0, r.top - 90); }); await p.waitForTimeout(400);
        await p.screenshot({ path: path.join(SHOTS, ed + '-own-' + look + '.png'), clip: { x: 0, y: 70, width: 1440, height: 830 } }); } }
      if (ed === 'master') ok(key.here && key.label === 'Studio' && key.prev === 'displayBtn' && key.next === 'aboutBtn' && key.back && au.tab && au.card && au.keys === 'Open the Author Studio|Edit words on the page' && au.opened && tour,
        'Master by ' + look + ': the Studio key between Display and About, back when the top bar loses it; Settings, Author Studio, its card and keys; the tour\'s step', JSON.stringify({ key, au, tour }));
      else ok(!key.here && !au.tab && !au.card && !tour, 'Phaistos Full by ' + look + ': no Studio key, no Author Studio room or card, no tour step', JSON.stringify({ key, au, tour }));
      if (ed === 'master') ok(top.ed === 'master' && top.meta === 'master' && top.v === '4.13' && top.key && top.panel && own.sell && own.buyer && own.yours && own.open === 5 && !own.selling && top.theme === look,
        'Master by ' + look + ': its mark; the Author Studio\'s key and panel; Selling these pages with no owner key; Your pages (' + own.tiers + '); five pages open', JSON.stringify({ top, own }));
      else ok(top.ed === 'full' && top.meta === 'full' && top.v === '4.13' && !top.key && !top.panel && !own.sell && !own.buyer && own.yours && own.open === 5 && !own.selling && top.theme === look,
        'Phaistos Full by ' + look + ': its mark; no Author Studio; no Selling these pages; Your pages (' + own.tiers + '); five pages open', JSON.stringify({ top, own }));
      ok(errs.length === 0, (ed === 'master' ? 'Master' : 'Phaistos Full') + ' by ' + look + ': no page error', JSON.stringify(errs.slice(0, 3)));
      await ctx.close();
    }
  } finally { await b.close(); srv.close(); }
  console.log(pass + ' passed, ' + fail + ' failed (' + Math.round((Date.now() - t0) / 1000) + ' s)'); process.exit(fail ? 1 : 0);
});

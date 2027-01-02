// PHAISTOS | Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.
// Phaistos 4.15: the heads' new cities and the instruments on their stands. Phaistos's own test, kept with its pass.
//   node t_heads415.js <folder holding the page> <page path, for example m/phaistos.html> <part: cities | instruments | phone | words>
// The parts do not depend on each other: run them side by side.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path'), http = require('http'); const [root, file, part] = process.argv.slice(2), ROOT = path.resolve(root);
let pass = 0, fail = 0; const ok = (c, what, info) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + JSON.stringify(info || ''))); };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, path.normalize(decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ROOT + path.sep)) { r.writeHead(403); r.end(); return; }
  fs.stat(f, (e, st) => { if (e || !st.isFile()) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html; charset=utf-8' : 'text/plain; charset=utf-8', 'Content-Length': st.size }); fs.createReadStream(f).pipe(r); }); });
const PAGES = ['models', 'guide', 'settings'];
srv.listen(0, '127.0.0.1', async () => {
  const phone = part === 'phone', b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }); const errs = [];
  try {
    const p = await (await b.newContext({ viewport: phone ? { width: 390, height: 844 } : { width: 1440, height: 900 }, isMobile: phone, hasTouch: phone, locale: 'en-GB' })).newPage(); p.on('pageerror', (e) => errs.push(e.message.slice(0, 200)));
    p.on('console', (m) => { if (/a stand|the instrument of/.test(m.text())) errs.push(m.text().slice(0, 200)); });
    await p.goto('http://127.0.0.1:' + srv.address().port + '/' + file, { waitUntil: 'commit', timeout: 300000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 120000, polling: 200 }); await p.waitForTimeout(1200);
    const cb = await p.$('input[type=checkbox]:visible'); if (cb) { await cb.check(); await p.waitForTimeout(150); const g = await p.$('button:has-text("I agree")'); if (g) await g.click(); await p.waitForTimeout(700); }
    const k = p.locator('button,[role=button]').filter({ hasText: 'Opens straight away' }).first(); if (await k.count()) await k.click(); await p.waitForTimeout(700); await p.evaluate(() => { try { tourEnd(); } catch (e) {} });
    const set = (pal, th) => p.evaluate(([pal, th]) => { state.theme = th; applyTheme(); document.documentElement.setAttribute('data-phx-pal', pal); }, [pal, th]);
    const open = async (pg) => { await p.evaluate((n) => { go(n); window.scrollTo(0, 0); }, pg); await p.waitForTimeout(900); };
    const look = () => p.evaluate(() => { const h = [...document.querySelectorAll('.phx-pic')].find((x) => x.offsetParent), i = h && h.querySelector('.phx-hp img'); return h ? { src: i.src.length + ':' + i.src.slice(-40), ok: i.complete && i.naturalWidth === 2254 && i.naturalHeight === 940, shown: getComputedStyle(h.querySelector('.phx-hp')).display !== 'none', canvas: !!h.querySelector('.phx-pool-cv'), lamps: h.querySelectorAll('.phx-hp-in i').length, api: !!h.__phxCity } : null; });
    if (part === 'words') {
      const s = fs.readFileSync(path.join(ROOT, file), 'utf8'), i = s.indexOf('var NEW=[') + 8, n = JSON.parse(s.slice(i, s.indexOf(']];', i) + 2));
      ok(n[0][0] === '4.15' && n[1][0] === '4.15' && n[2][0] === '4.14', 'What is new opens with the two lines of 4.15', n.slice(0, 3).map((x) => x[0]));
      for (const l of ['fr', 'ht', 'es', 'pt', 'it', 'nl', 'de']) { const t = '<script type="application/json" id="ing-lang-' + l + '">', a = s.indexOf(t) + t.length, d = JSON.parse(s.slice(a, s.indexOf('</script>', a))).x; ok(d[n[0][1]] && d[n[1][1]] && d[n[0][1]] !== n[0][1], 'both lines are in ' + l, Object.keys(d).length); }
      ok(await p.evaluate(() => window.PHX_VERSION) === '4.15', 'the page says 4.15');
      ok(await p.evaluate(() => ['summit', 'sea', 'ridge'].every((k) => !PHX_CITIES[k].planes && Object.keys(PHX_CITIES[k].pics).length === 4) && !!PHX_CITIES.ridge2.planes && !PHX_CITIES.ridge2.pics), "three cities in four looks each; Rome's Forum as it was");
      ok(await p.evaluate(() => Object.keys(PHX_INST_STILLS).length === 48), 'forty eight still pictures');
    }
    if (part === 'cities') {
      for (const pg of PAGES) { const seen = {}; await set('sky', 'light'); await open(pg);
        for (const [pal, th] of [['sky', 'day'], ['sky', 'night'], ['blush', 'night'], ['blush', 'day']]) { await set(pal, th); await p.waitForTimeout(650); const l = await look(); seen[l && l.src] = 1;
          ok(l && l.ok && l.shown && !l.canvas && l.api && (th === 'night' ? l.lamps > 8 : l.lamps === 0), pg + ', ' + pal + ' by ' + th + ': its own picture, no water drawn, ' + (th === 'night' ? 'its lamps' : 'no lamps'), l); }
        ok(Object.keys(seen).length === 4, pg + ': four different pictures'); }
      await set('sky', 'night'); await open('models'); const H = `[...document.querySelectorAll('.phx-pic')].find((x) => x.offsetParent)`;
      const fl = async () => p.evaluate((H) => [...eval(H).querySelectorAll('.phx-hp-in i')].slice(0, 8).map((e) => e.style.opacity).join(), H); const resting = await p.evaluate(() => document.body.classList.contains('ing-rest')); await p.mouse.move(700, 700); await p.mouse.move(720, 690, { steps: 4 });   /* left alone, the app rests, and its lamps with it; a hand on the mouse wakes both */
      console.log('     (the app was ' + (resting ? 'resting, lamps still' : 'awake') + ')'); await p.waitForFunction((H) => { const e = eval(H); return e && e.querySelectorAll('.phx-hp-in i').length > 8 && e.querySelector('.phx-hp-in i').style.opacity; }, H, { timeout: 8000, polling: 200 }).catch(() => {}); const a = await fl(); await p.waitForTimeout(500); const c = await fl(); ok(a && a !== c, 'the lamps flicker', [a, c]);
      await p.evaluate(() => document.body.setAttribute('data-motion', 'minimal')); await p.waitForTimeout(350); const d = await fl(); await p.waitForTimeout(500); ok(d === await fl(), 'and are still under Minimal'); await p.evaluate(() => document.body.setAttribute('data-motion', 'calm'));
      const v = (x) => p.evaluate(([H, x]) => { const a = eval(H).__phxCity; if (x === 'near') a.near(1.7); if (x === 'whole') a.whole(); if (x && x.id) a.go(a.places().find((q) => q.id === x.id)); return a.places().map((q) => q.id).join(); }, [H, x]);
      const z = async () => { await p.waitForTimeout(1300); return p.evaluate((H) => { const e = eval(H), w = e.__phxCity.view(); return { z: w.z, place: w.place && w.place.id, t: e.querySelector('.phx-hp-in').style.transform, plate: (e.querySelector('.phx-cv-plate') || {}).hidden === false }; }, H); };
      const ids = await v(); ok(ids === 'way,gate', "the gate's own places", ids); const r0 = await z(); await v('near'); const r1 = await z(); ok(r1.z > 1.5 && r1.t !== r0.t, 'come nearer', r1); await v({ id: 'gate' }); const r2 = await z(); ok(r2.place === 'gate' && r2.plate && r2.t !== r1.t, 'go to the gate, and its plate says what it is', r2);
      await v('whole'); const r3 = await z(); ok(Math.abs(r3.z - 1) < 0.02 && !r3.place, 'the whole view again', r3);
      await p.evaluate((H) => eval(H).__phxCity.stage(), H); await p.waitForTimeout(1500); const st = await p.evaluate(() => { const s = document.querySelector('.phx-cityview'), a = s && s.querySelector('.phx-hp'); return a ? [a.offsetWidth, a.offsetHeight, a.querySelector('img').complete] : null; }); ok(st && st[0] === 1440 && st[1] === 900 && st[2], 'over the whole window', st);
      await p.keyboard.press('Escape'); await p.waitForTimeout(600); ok(await p.evaluate(() => !document.querySelector('.phx-cityview')), 'and closed with Escape');
      await open('blend'); ok(await p.evaluate(() => { const h = document.querySelector('#page-blend .phx-pool-slot'); return h && !h.querySelector('.phx-hp'); }), 'Concordia keeps its Forum as it was');
    }
    if (part === 'instruments') {
      for (const [pal, th] of [['sky', 'day'], ['blush', 'night']]) { await set(pal, th); for (const pg of ['models', 'blend', 'guide', 'settings']) { await open(pg); for (const id of await p.evaluate((pg) => PhxInst3D.list(pg), pg)) {
        const r = await p.evaluate(async ([pg, id]) => { PhxInst3D.choose(pg, id); const H = PhxInst3D.heads()[pg]; let n = 0, k = 0; for (; k < 40 && n < 60; k++) { await new Promise((r) => setTimeout(r, 60)); H.dirty = 2; H.live = true; n = await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => { const c = H.stage.querySelector('canvas'); if (!c) return r(0); const o = document.createElement('canvas'); o.width = 96; o.height = 96; const x = o.getContext('2d'); x.drawImage(c, 0, 0, 96, 96); const q = x.getImageData(0, 0, 96, 96).data; let m = 0; for (let j = 3; j < q.length; j += 4) if (q[j] > 40) m++; r(m); }))); }
          const q = H.box.getBoundingClientRect(), h = H.head.getBoundingClientRect(); let said = ''; try { const ps = H.inst.parts(); H.inst.press(ps[0], null); said = H.say.textContent; } catch (e) { said = 'ERR ' + e.message; } return { n, stand: !!H.stand, in: q.left > h.left && q.right < h.right + 1 && Math.abs(q.bottom - h.bottom) < 2, h: Math.round(q.height), head: Math.round(h.height), said, clock: !!H.box.querySelector('.phx-wc415') }; }, [pg, id]);
        ok(r.n >= 60 && r.stand && r.in && Math.abs(r.h - r.head) < 2 && !/^ERR/.test(r.said) && r.clock === (id === 'waterclock'), id + ', ' + pal + ' by ' + th + ': drawn, on its stand, as tall as its head, and answers a press', r); } } }
    }
    if (phone) {
      for (const pg of PAGES) { await set('sky', pg === 'guide' ? 'night' : 'day'); await open(pg); await p.waitForTimeout(700);
        const r = await p.evaluate(() => { const h = [...document.querySelectorAll('.phx-pic')].find((x) => x.offsetParent), a = h && h.querySelector('.phx-hp'), i = h && h.querySelector('.phx-i3'), q = h && h.getBoundingClientRect(); return h ? { top: a.offsetTop, h: a.offsetHeight, head: Math.round(q.height), wide: document.documentElement.scrollWidth, inst: i && Math.round(i.getBoundingClientRect().width), foot: i && Math.abs(i.getBoundingClientRect().bottom - q.bottom) } : null; });
        ok(r && r.top > 60 && r.top + r.h >= r.head - 1 && r.wide <= 391 && r.inst > 180 && r.foot < 2, pg + ' on a phone: the city under the words, the instrument before it, nothing wider than the screen', r);
        await p.evaluate(() => [...document.querySelectorAll('.phx-pic')].find((x) => x.offsetParent).__phxCity.near(1.7)); await p.waitForTimeout(1300); const n = await p.evaluate(() => { const h = [...document.querySelectorAll('.phx-pic')].find((x) => x.offsetParent), a = h.querySelector('.phx-hp'); return [a.offsetTop, a.offsetHeight, Math.round(h.getBoundingClientRect().height)]; }); ok(n[0] === 0 && Math.abs(n[1] - n[2]) < 2, pg + ': come nearer, and it takes the whole head', n);
        await p.evaluate(() => [...document.querySelectorAll('.phx-pic')].find((x) => x.offsetParent).__phxCity.whole()); await p.waitForTimeout(500); }
    }
    ok(!errs.length, 'no page error', errs);
  } catch (e) { fail++; console.log('FAIL the test stopped: ' + e.message.slice(0, 300)); }
  console.log(part + ': ' + pass + ' passed, ' + fail + ' failed'); await b.close(); srv.close(); process.exit(fail ? 1 : 0);
});

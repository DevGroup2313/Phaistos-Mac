// node t_days402.js <phaistos.html url> <shots folder>
// Phaistos 4.02: the Quiet Screen's ancient cities by Day. For each city: its block holds a Day picture the size of its Night picture;
// the Quiet Screen, opened on the city by Day, draws it; by Night it is as before; no page error. Pictures are kept for a look.
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL0, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  ' + (d || ''))); };
const CITIES = { alexandria: 'alexandria', thebes: 'thebes', babylon: 'babylon', tenochtitlan: 'tenochtitlan', angkor: 'angkor', minoan: 'minoan', isle: 'isle' };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  const blocks = await p.evaluate((ids) => ids.map(id => { const e = document.getElementById('ing-quiet-place-' + id); if (!e) return { id, none: true };
    try { const o = JSON.parse(e.textContent); return { id, day: !!o.day && /^data:image\/webp/.test(o.day), size: o.meta.size, sun: !!(o.dayMeta && o.dayMeta.sun) }; } catch (x) { return { id, bad: String(x) }; } }), Object.keys(CITIES));
  ok(blocks.every(x => x.day && x.sun), 'each of the seven cities carries its Day picture (WebP) and its sun', JSON.stringify(blocks));
  const sizes = await p.evaluate((ids) => Promise.all(ids.map(id => new Promise(res => { const o = JSON.parse(document.getElementById('ing-quiet-place-' + id).textContent);
    const im = new Image(); im.onload = () => res({ id, w: im.width, h: im.height, want: o.meta.size }); im.onerror = () => res({ id, err: true }); im.src = o.day; }))), Object.keys(CITIES));
  ok(sizes.every(x => !x.err && x.w === x.want[0] && x.h === x.want[1]), 'each Day picture opens, the very size of its Night picture', JSON.stringify(sizes));
  for (const night of [false, true]) {
    await p.evaluate((n) => { try { if (typeof setTheme === 'function') setTheme(n ? 'night' : 'day'); else document.body.setAttribute('data-theme', n ? 'night' : 'day'); } catch (e) { document.body.setAttribute('data-theme', n ? 'night' : 'day'); } }, night);
    for (const id of ['alexandria', 'thebes']) {
      await p.evaluate((id) => { try { window.IngQuiet.close(); } catch (e) {} try { localStorage.setItem('qsc-place-ingQuiet', id); } catch (e) {} window.IngQuiet.open(); }, id);
      await p.waitForTimeout(6000);
      await p.screenshot({ path: OUT + '/qs_' + id + '_' + (night ? 'n' : 'd') + '.png' });
    }
  }
  ok(errs.length === 0, 'no page error', JSON.stringify(errs.slice(0, 3)));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });

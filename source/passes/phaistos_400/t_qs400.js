// Phaistos 3.98: the Quiet Screen all round on Phaistos's page: the lake's spots as lights on the water, a press on one, the boat there.
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL0, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  ' + (d || ''))); };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 } });
  await ctx.addInitScript(() => { try { localStorage.setItem('qsc-place-ingQuiet', 'moonlake'); } catch (e) {}
    const gc = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t, o) { if (o && typeof o === 'object') { o = Object.assign({}, o); delete o.failIfMajorPerformanceCaveat; } return gc.call(this, t, o); }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  for (const night of [true, false]) {
    await p.evaluate((n) => { try { if (typeof setTheme === 'function') setTheme(n ? 'night' : 'day'); else document.body.setAttribute('data-theme', n ? 'night' : 'day'); } catch (e) { document.body.setAttribute('data-theme', n ? 'night' : 'day'); } }, night);
    await p.evaluate(() => { try { window.IngQuiet.close(); } catch (e) {} try { localStorage.setItem('qsc-place-ingQuiet', 'moonlake'); } catch (e) {} window.IngQuiet.open(); });
    await p.waitForTimeout(9000);
    const spots = await p.evaluate(() => [...document.querySelectorAll('.qsc-spot')].map(k => ({ n: k.textContent, h: k.hidden })));
    ok(spots.length === 2, (night ? 'by Night' : 'by Day') + ': two lights on the water, toward the other spots', JSON.stringify(spots));
    await p.screenshot({ path: OUT + '/qs_' + (night ? 'n' : 'd') + '.png' });
    // turn all the way round: the view goes past where the band ended
    await p.mouse.move(900, 500); await p.mouse.down(); await p.mouse.move(100, 500, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(800);
    await p.mouse.move(900, 500); await p.mouse.down(); await p.mouse.move(100, 500, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(800);
    await p.mouse.move(900, 500); await p.mouse.down(); await p.mouse.move(100, 500, { steps: 10 }); await p.mouse.up(); await p.waitForTimeout(1500);
    await p.screenshot({ path: OUT + '/qs_turn_' + (night ? 'n' : 'd') + '.png' });
  }
  await p.evaluate(() => { window.IngQuiet.close(); window.IngQuiet.open(); }); await p.waitForTimeout(6000);
  const vis = await p.evaluate(() => { const k = [...document.querySelectorAll('.qsc-spot')].find(x => !x.hidden); if (!k) return null; const r = k.getBoundingClientRect(); return { x: r.x + r.width / 2, y: r.y + r.height / 2, n: k.textContent }; });
  if (vis) { await p.mouse.click(vis.x, vis.y); await p.waitForTimeout(3500);
    const kept = await p.evaluate(() => localStorage.getItem('qsc-spot-ingQuiet-moonlake'));
    ok(kept === 'b' || kept === 'c', 'pressed, the boat goes to ' + vis.n + ', and the spot is kept', kept);
    const after = await p.evaluate(() => [...document.querySelectorAll('.qsc-spot')].map(k => k.textContent));
    ok(after.indexOf('The middle of the lake') >= 0, 'from there, a light leads back to the middle of the lake', JSON.stringify(after));
    await p.screenshot({ path: OUT + '/qs_spot_d.png' }); } else ok(false, 'a light is in view to press');
  ok(errs.length === 0, 'no page error', JSON.stringify(errs.slice(0, 3)));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });

// Phaistos 4.05: the Quiet Screen opened for the very first time by Day, right after the page loads: once its place has loaded it must
// say Day and draw Day (a Day light, the Day keys' dark words), not the moon's light and the keys of the night. And the same by Night.
// usage: node t_first405.js URL_OF_PHAISTOS_HTML
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL0] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  ' + (d || ''))); };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  for (const th of ['day', 'night']) {
    const p = await (await b.newContext({ viewport: { width: 1280, height: 800 } })).newPage(); const errs = [];
    p.on('pageerror', e => errs.push(String(e).slice(0, 140)));
    await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
    await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
    await p.waitForTimeout(2500);
    await p.evaluate((th) => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
      state.theme = th; applyTheme(); try { localStorage.setItem('qsc-place-ingQuiet', 'moonlake'); } catch (e) {} window.IngQuiet.open(); }, th);
    await p.waitForTimeout(8000);
    const r = await p.evaluate(() => { const q = document.querySelector('[data-qsc-night]'); const key = q && [...q.querySelectorAll('button')].find(x => x.getClientRects().length);
      const ink = key ? getComputedStyle(key).color.match(/\d+/g).map(Number) : [0, 0, 0];
      return { night: q && q.getAttribute('data-qsc-night'), day: q && q.getAttribute('data-qsc-day'), light: q && q.getAttribute('data-qsc-light'), inkL: (ink[0] + ink[1] + ink[2]) / 3 }; });
    if (th === 'day') ok(r.night === '0' && r.day === '1' && !/moon|night/.test(r.light) && r.inkL < 128, 'very first opening by Day: Day light and Day keys', JSON.stringify(r));
    else ok(r.night === '1' && r.day === '0' && r.inkL > 128, 'very first opening by Night: Night light and Night keys', JSON.stringify(r));
    ok(errs.length === 0, th + ': no page error', errs.join(' | '));
    await p.context().close();
  }
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close();
})().catch(e => { console.log('FAILED', e.message); process.exit(1); });

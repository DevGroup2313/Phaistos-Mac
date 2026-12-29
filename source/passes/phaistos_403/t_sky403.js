// Phaistos 4.03: the Quiet Screen's real sky in the four looks (Light blue and Blush by Day, both Day skies; navy and dark red by
// Night), the panel's Day sky choice, and no colour of the sky in purple's hues. Pictures for checks only.
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL0, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  ' + (d || ''))); };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 });
  await ctx.addInitScript(() => { try { localStorage.setItem('qsc-place-ingQuiet', 'moonlake'); } catch (e) {}
    const gc = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (t, o) { if (o && typeof o === 'object') { o = Object.assign({}, o); delete o.failIfMajorPerformanceCaveat; } return gc.call(this, t, o); }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  // a first change of look, so the page's own start (its Auto theme) has settled before the pictures
  await p.evaluate(() => { state.theme = 'night'; applyTheme(); }); await p.waitForTimeout(2500);
  await p.evaluate(() => { state.theme = 'day'; applyTheme(); }); await p.waitForTimeout(2500);
  const purple = async (name) => {
    const buf = await p.screenshot({ path: OUT + '/' + name + '.png' });
    return await p.evaluate(async (b64) => { const im = new Image(); im.src = 'data:image/png;base64,' + b64; await im.decode(); const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
      const d = x.getImageData(0, 60, im.width, Math.floor(im.height * 0.55)).data; let n = 0, bad = 0;
      for (let i = 0; i < d.length; i += 16) { const r = d[i] / 255, g = d[i + 1] / 255, bl = d[i + 2] / 255, mx = Math.max(r, g, bl), mn = Math.min(r, g, bl), ch = mx - mn; n++; if (ch < 0.04) continue;
        let h = mx === r ? ((g - bl) / ch + 6) % 6 : mx === g ? (bl - r) / ch + 2 : (r - g) / ch + 4; h *= 60; if (h >= 232 && h <= 330) bad++; }
      return { n, bad }; }, buf.toString('base64'));
  };
  const open = async () => { await p.evaluate(() => { try { window.IngQuiet.close(); } catch (e) {} try { localStorage.setItem('qsc-place-ingQuiet', 'moonlake'); } catch (e) {} window.IngQuiet.open(); }); await p.waitForTimeout(10000); };
  // the Day sky is chosen as she would: the panel's own key, then the panel closed
  const setDs = async (v) => {
    await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /view and its light/i.test(x.getAttribute('aria-label') || '')); if (k) k.click(); });
    await p.waitForTimeout(1200);
    const found = await p.evaluate((v) => { const t = document.querySelector('[data-qsc-cfg="ds"][data-qsc-v="' + v + '"]'); if (!t) return false; t.click(); return true; }, v);
    // the panel draws its row again after a press: the choice is read once it has (read at once, it was sometimes the row before the press)
    const done = found && await p.waitForFunction((v) => { const t = document.querySelector('[data-qsc-cfg="ds"][data-qsc-v="' + v + '"]'); return !!t && t.getAttribute('aria-pressed') === 'true'; }, v, { timeout: 3000, polling: 100 }).then(() => true, () => false);
    await p.evaluate(() => { const c = [...document.querySelectorAll('button')].find(x => /^close$/i.test(x.getAttribute('aria-label') || x.textContent.trim())); if (c) c.click(); });
    await p.waitForTimeout(800); return done; };
  for (const [pal, th] of [['sky', 'day'], ['blush', 'day'], ['sky', 'night'], ['blush', 'night']]) {
    await p.evaluate((L) => { try { window.IngQuiet.close(); } catch (e) {} document.documentElement.setAttribute('data-phx-pal', L[0]); try { localStorage.setItem('phx-pal', L[0]); } catch (e) {} state.theme = L[1]; applyTheme(); }, [pal, th]);
    await p.waitForTimeout(3000); await open();
    for (const ds of th === 'day' ? ['app', 'true'] : ['app']) {
      const chosen = await setDs(ds); ok(chosen, pal + ' by ' + th + ': the panel takes ' + ds); await p.waitForTimeout(4000);
      const r = await purple('qs403_' + pal + '_' + th + (th === 'day' ? '_' + ds : ''));
      ok(r.bad <= r.n * 0.002, pal + ' by ' + th + (th === 'day' ? ' (' + ds + ')' : '') + ': no sky colour in purple\'s hues', JSON.stringify(r));
    }
  }
  // the panel: the Day sky row, in Phaistos's words (left on the app colours)
  await setDs('app');
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /view and its light/i.test(x.getAttribute('aria-label') || '')); if (k) k.click(); });
  await p.waitForTimeout(1500);
  const row = await p.evaluate(() => [...document.querySelectorAll('[data-qsc-cfg="ds"]')].map(x => x.textContent));
  ok(row.length === 2, 'the panel shows the Day sky choice', JSON.stringify(row));
  await p.screenshot({ path: OUT + '/qs403_panel.png' });
  ok(errs.length === 0, 'no page error', errs.join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
})().catch(e => { console.log('FAILED', e.message); process.exit(1); });

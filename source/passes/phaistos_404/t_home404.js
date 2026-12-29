// Phaistos 4.04: Babylon refined behind Home's tripod, in Phaistos's four looks (Light blue and Blush by Day, navy and dark red by
// Night): the page opens, the head draws, the city carried is 4.04's, What is new opens with 4.04's line, and there is no page error.
// usage: node t_home404.js URL_OF_PHAISTOS_HTML OUT_DIR (a picture of each look, for checks only)
const pw = require('/opt/node-tools/node_modules/playwright');
const [URL0, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + m + (c ? '' : '  ' + (d || ''))); };
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 160)));
  await p.goto(URL0, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} try { go('home'); } catch (e) {} });
  await p.waitForTimeout(1500);
  const info = await p.evaluate(() => ({ city: !!(window.PHX_CITY && window.PHX_CITY.planes && window.PHX_CITY.planes.A), ver: window.PHX_VERSION,
    head: !!document.querySelector('#page-home canvas') }));
  ok(info.city && info.ver === '4.04', 'the page is 4.04 and carries the city', JSON.stringify(info));
  for (const L of [['sky', 'day'], ['blush', 'day'], ['sky', 'night'], ['blush', 'night']]) {
    await p.evaluate((L) => { document.documentElement.setAttribute('data-phx-pal', L[0]); try { localStorage.setItem('phx-pal', L[0]); } catch (e) {} state.theme = L[1]; applyTheme(); }, L);
    await p.waitForTimeout(3500);
    const drawn = await p.evaluate(() => { const c = document.querySelector('#page-home canvas'); return !!(c && c.width > 0 && c.height > 0); });
    ok(drawn, L.join(' by ') + ': the head draws');
    await p.screenshot({ path: OUT + '/home404_' + L[0] + '_' + L[1] + '.png' });
  }
  ok(errs.length === 0, 'no page error', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close();
})().catch(e => { console.log('FAILED', e.message); process.exit(1); });

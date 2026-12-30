// Phaistos 4.11: the water clock made in Blender, on the Mentes head. In the blue palette and the dark red one, by Day and by Night, it
// shows its own picture at its level (none, then three models chosen), keeps it once drawn, rises by one while a press runs the stream,
// names the model when pressed, and leaves no page error. (Invented model names; local pictures for checks only.)
// usage: node t_wc411.js <url of phaistos.html> <out dir>
const pw = require('/opt/node-tools/node_modules/playwright');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 160)); } };
(async () => {
  const b = await pw.chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--use-gl=angle', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => { try { localStorage.setItem('phx-instruments', JSON.stringify({ models: 'waterclock' })); } catch (e) {} });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e).slice(0, 200)));
  await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 }); await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} }); await p.waitForTimeout(800);
  await p.evaluate(() => { const c = document.getElementById('tgTick'); if (c && !c.checked) c.click(); const a = document.getElementById('tgAgree'); if (a) a.click(); }); await p.waitForTimeout(800);
  await p.evaluate(() => { try { if (window.state) window.state.phxInst = Object.assign({}, window.state.phxInst || {}, { models: 'waterclock' }); } catch (e) {} try { go('models'); } catch (e) {} });
  await p.waitForTimeout(3000);
  ok(await p.evaluate(() => !!window.PHX_WC411 && Object.keys(window.PHX_WC411).length === 24), 'the water clock\'s 24 pictures are in the page');
  const shownKey = () => p.evaluate(() => { const box = document.querySelector('#page-models [data-instrument]'); if (!box) return 'no box';
    const bi = box.style.getPropertyValue('background-image') || ''; const P = window.PHX_WC411 || {};
    for (const k of Object.keys(P)) if (bi.indexOf(P[k].slice(0, 400)) >= 0 && bi.indexOf(P[k].slice(-200)) >= 0) return k; return bi ? 'other' : 'none'; });
  const setModels = (n) => p.evaluate((n) => { const names = ['Alpha', 'Beta', 'Gamma', 'Delta', 'Epsilon', 'Zeta']; const T = window.IngModelsTurret || (window.IngModelsTurret = {}); T.chosen = () => names.slice(0, n).map((x) => ({ name: x })); }, n);
  for (const [pal, night] of [['sky', false], ['blush', false], ['sky', true], ['blush', true], ['peach', false]]) {
    await setModels(0);
    await p.evaluate(() => document.documentElement.setAttribute('data-phx-pal', 'x'));
    await p.evaluate(([pal, night]) => { try { localStorage.setItem('phx-pal', pal); } catch (e) {} document.documentElement.setAttribute('data-phx-pal', pal);
      const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night) { try { toggleTheme(); } catch (e) {} } }, [pal, night]);
    await p.waitForTimeout(2000);
    await p.waitForFunction(() => !!document.querySelector('#page-models [data-instrument]'), null, { timeout: 30000 }).catch(() => {});
    await p.waitForTimeout(2500);
    const look = (pal === 'blush' ? 'blush' : 'sky') + '_' + (night ? 'night' : 'day');
    ok(await p.evaluate(() => (document.querySelector('#page-models [data-instrument]') || {}).getAttribute && document.querySelector('#page-models [data-instrument]').getAttribute('data-instrument')) === 'waterclock', pal + (night ? ' night' : ' day') + ': the water clock is the instrument');
    let k = await shownKey(); ok(k === look + '_0', pal + (night ? ' night' : ' day') + ': its picture at no model', k);
    await setModels(3);
    // a change of models comes with the hand on the page: the pointer wakes the head, as it does for a person
    const c0 = await p.evaluate(() => { const q = document.querySelector('#page-models .tr-head').getBoundingClientRect(); return [q.x + q.width * 0.3, q.y + q.height * 0.5]; });
    await p.mouse.move(c0[0], c0[1]); await p.mouse.move(c0[0] + 30, c0[1] + 10); await p.waitForTimeout(1600);
    k = await shownKey(); ok(k === look + '_3', pal + (night ? ' night' : ' day') + ': its picture at three models', k);
    await p.waitForTimeout(1500); k = await shownKey(); ok(k === look + '_3', pal + (night ? ' night' : ' day') + ': the picture stays once drawn', k);
    if (pal === 'sky' && !night) {
      await p.screenshot({ path: out + '/wc411_sky_day.png' });
      const r = await p.evaluate(() => { const q = document.querySelector('#page-models [data-instrument]').getBoundingClientRect(); return [q.x + q.width / 2, q.y + q.height / 2]; });
      await p.mouse.move(r[0], r[1]); await p.mouse.down(); await p.mouse.up(); await p.waitForTimeout(700);
      k = await shownKey(); ok(k === look + '_4', 'a press runs the stream: the water a level higher', k);
      const say = await p.evaluate(() => { const s = document.querySelector('#page-models .phx-i3-say'); return s ? s.textContent : ''; });
      ok(/Alpha/.test(say), 'a press names the model', say);
      await p.waitForTimeout(4500); k = await shownKey(); ok(k === look + '_3', 'the stream eases: back to its level', k);
    }
  }
  ok(errs.length === 0, 'no page error', errs);
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(2); });

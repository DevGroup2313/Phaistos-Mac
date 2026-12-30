// Phaistos 4.07: no Tools key in the top bar (her words, 30 December 2026: "There is a weird Opes button interrupting the display of the top
// bar ... I want it removed please."); the rest of the top bar as before; Opes in Chat still there; no page error. By Day and by Night,
// a picture of the top bar for a look (local only).
//   node t_topbar407.js <page url> [<out folder>]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const [URL_, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 400))); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  await ctx.addInitScript(() => { window.pywebview = { api: new Proxy({ relay_key: () => Promise.resolve('test-key') }, { get: (t, k) => (k in t ? t[k] : (typeof k === 'string' && k !== 'then' ? () => Promise.resolve(null) : undefined)) }) }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e.message).slice(0, 200)));
  await p.goto(URL_, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__phxReady === true || window.__ingReady === true || (typeof state === 'object' && typeof sendChat === 'function' && document.readyState === 'complete'), null, { timeout: 300000, polling: 200 });
  await p.waitForTimeout(6000);   // the key was added by a start that tried again for up to thirty seconds; give it time to show if it still did
  const r = await p.evaluate(() => { const host = document.getElementById('topTools');
    const keys = host ? [...host.children].filter((e) => e.getBoundingClientRect().width > 0).map((e) => (e.id || e.className || e.tagName).toString().slice(0, 30) + ':' + (e.textContent || '').trim().slice(0, 16)) : null;
    return { host: !!host, keys, toolsKey: !!document.getElementById('ingToolsKey'), titled: [...document.querySelectorAll('[title]')].filter((e) => /Tools for this page/.test(e.title)).length,
      display: !!document.getElementById('displayBtn'), opesChat: !!(window.IngOpesChat && window.IngOpesChat.cards), sheetGone: !(window.IngOpesChat && window.IngOpesChat.sheet) }; });
  ok(r.host && !r.toolsKey && r.titled === 0, '1. no Tools key in the top bar, and nothing titled "Tools for this page"', r);
  ok(r.display && r.keys && r.keys.length >= 3, '2. the rest of the top bar is there (Display and the others)', r.keys);
  ok(r.opesChat && r.sheetGone, '3. Opes in Chat stays; the Tools sheet is gone', r);
  for (const th of ['day', 'night']) {
    await p.evaluate((th) => { try { if (typeof setTheme === 'function') setTheme(th); } catch (e) {} document.body.setAttribute('data-theme', th); }, th);
    await p.waitForTimeout(600);
    if (OUT) { const q = await p.evaluate(() => { const h = document.getElementById('topTools'); const x = h.getBoundingClientRect(); return { y: Math.max(0, x.y - 14), h: Math.max(60, x.height + 28) }; });
      await p.screenshot({ path: OUT + '/topbar_' + th + '.png', clip: { x: 700, y: q.y, width: 740, height: q.h } }); }
  }
  ok(errs.length === 0, '4. no page error', errs.slice(0, 3));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(1); });

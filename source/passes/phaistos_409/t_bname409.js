// Phaistos 4.09: the name on the browser page in the logo's gold. Her words (30 December 2026): "The Phaistos title is written in white
// on the web browser page instead of the gold colour of the logo, please fix that". In Sky, Blush and Peach, by Day and by Night, the
// name beside the Phi at the head of the browser page is painted with the very gold of Phaistos's name in the side bar (the same
// gradient, clipped to the letters, the letters' own fill clear), and it follows the metal chosen in Display; the rest of the strip is
// as it was; no page error. A picture of the strip in each look (local only).
//   node t_bname409.js <page url> [<out folder>]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const [url, OUT] = process.argv.slice(2);
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + String(d).slice(0, 300))); c ? pass++ : fail++; };
(async () => {
  const b = await pw.chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 }); await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} }); await p.waitForTimeout(800);
  await p.evaluate(() => { const c = document.getElementById('tgTick'); if (c && !c.checked) c.click(); const a = document.getElementById('tgAgree'); if (a) a.click(); }); await p.waitForTimeout(800);
  const read = () => p.evaluate(() => {
    const n = document.querySelector('#page-browser .wb-bname'), side = document.querySelector('.phx-brandname'); const a = getComputedStyle(n), s = getComputedStyle(side);
    const q = n.getBoundingClientRect();
    return { bg: a.backgroundImage, sideBg: s.backgroundImage, fill: a.webkitTextFillColor, clip: a.webkitBackgroundClip || a.backgroundClip, color: a.color,
      text: n.textContent.trim(), tt: a.textTransform, ls: a.letterSpacing, shown: q.width > 0 && q.height > 0, box: [q.x, q.y, q.width, q.height],
      border: a.borderTopWidth + ' ' + a.borderBottomWidth, shadow: a.boxShadow, bgc: a.backgroundColor };
  });
  for (const [pal, night] of [['sky', false], ['blush', false], ['peach', false], ['sky', true], ['blush', true], ['peach', true]]) {
    const look = pal + (night ? '.night' : '.day');
    await p.evaluate(([pal, night]) => { try { localStorage.setItem('phx-pal', pal); } catch (e) {} document.documentElement.setAttribute('data-phx-pal', pal);
      const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night) { try { toggleTheme(); } catch (e) {} } }, [pal, night]);
    await p.evaluate(() => { try { go('browser'); } catch (e) {} }); await p.waitForTimeout(1200);
    const r = await read();
    ok(r.shown && /phaistos/i.test(r.text) && r.tt === 'uppercase', look + ': the name stands beside the Phi, in capitals, as before');
    ok(/linear-gradient/.test(r.bg) && r.bg === r.sideBg, look + ': the name is painted with the very gold of the side bar\'s name', r.bg.slice(0, 120));
    ok(r.clip === 'text' && r.fill === 'rgba(0, 0, 0, 0)', look + ': the gold is laid on the letters, their own fill clear (no white, no blue)', r.clip + ' ' + r.fill);
    ok(r.border === '0px 0px' && r.shadow === 'none' && r.bgc === 'rgba(0, 0, 0, 0)', look + ': no border, no raised shadow, no face behind the name (it is a name, not a key)', r.border + ' | ' + r.shadow.slice(0, 80) + ' | ' + r.bgc);
    const [hx, hy] = [r.box[0] + r.box[2] / 2, r.box[1] + r.box[3] / 2];
    await p.mouse.move(hx, hy, { steps: 3 }); await p.waitForTimeout(400); const h = await read();
    ok(h.border === '0px 0px' && h.shadow === 'none' && h.bg === r.bg && h.fill === 'rgba(0, 0, 0, 0)', look + ': under the pointer the name keeps its gold, with no border or shadow', h.border + ' | ' + h.shadow.slice(0, 80));
    await p.mouse.move(2, 890); await p.waitForTimeout(300);
    if (OUT) await p.screenshot({ path: OUT + '/strip_' + pal + (night ? '_night' : '_day') + '.png', clip: { x: 0, y: 0, width: 520, height: 100 } });
  }
  // the name follows the metal chosen in Display, as the side bar's name does
  await p.evaluate(() => document.documentElement.setAttribute('data-phx-metal', 'champagne')); await p.waitForTimeout(400);
  const m = await read();
  ok(m.bg === m.sideBg && /rgb\(217, 194, 145\)|#d9c291/i.test(m.bg), 'the name follows the metal chosen (champagne), as the side bar\'s name does', m.bg.slice(0, 120));
  await p.evaluate(() => document.documentElement.removeAttribute('data-phx-metal'));
  ok(errs.length === 0, 'no page error', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(1); });

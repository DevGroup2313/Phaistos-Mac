// Phaistos 3.92: the still pictures of the heads' cities and of their twelve instruments, drawn by the page itself.
//   node stills392.js URL OUT_DIR
// URL serves phaistos.html as phaistos392.py wrote it (before embed392.py). OUT_DIR receives, as WebP:
//   pool_<kind>_<sky|blush>_<day|night>.webp  each head's city at rest, at the size of a head on a large screen (3440 by 1440), 2400 wide;
//   inst_<id>_<day|night>.webp                each instrument at rest on a clear ground;
//   at.json                                   for each kind, the still's width and height and where its city's middle stands (x).
// A head's live picture is framed by the clear run between its words and its instrument (pool.js clear()); x is read from the page's own
// still() (3.92), given a placeholder still size, so that the still is laid where the live city will stand.
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const KINDS = { models: 'summit', blend: 'ridge2', guide: 'sea', settings: 'ridge' };
(async () => {
  const [url, out] = process.argv.slice(2); if (!url || !out) { console.log('usage: node stills392.js URL OUT_DIR'); process.exit(2); }
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const ctx = await b.newContext({ viewport: { width: 3440, height: 1440 }, deviceScaleFactor: 1 });
  // every WebGL drawing kept after it is shown, so that it can be read back
  await ctx.addInitScript(() => { const g = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, o) { if (/webgl/.test(k)) o = Object.assign({}, o || {}, { preserveDrawingBuffer: true }); return g.call(this, k, o); }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto(url, { waitUntil: 'load', timeout: 300000 }); await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 120000 }); await p.waitForTimeout(1500);
  const cb = await p.$('input[type=checkbox]:visible'); if (cb) { await cb.check(); const g = await p.$('button:has-text("I agree")'); if (g) await g.click(); await p.waitForTimeout(800); }
  const k = p.locator('button,[role=button]').filter({ hasText: 'Opens straight away' }).first(); if (await k.count()) await k.click(); await p.waitForTimeout(1500);
  await p.evaluate(() => { try { tourEnd(); saveState(); } catch (e) {} });
  await p.mouse.move(3, 1437);
  const save = (name, dataUrl) => { const m = /^data:image\/webp;base64,(.+)$/.exec(dataUrl || ''); if (!m) throw new Error('no WebP for ' + name); fs.writeFileSync(path.join(out, name), Buffer.from(m[1], 'base64')); return m[1].length * 3 / 4 | 0; };
  const at = {}; let total = 0;
  for (const look of ['day', 'night']) {
    for (const pal of ['sky', 'blush']) {
      await p.evaluate(([look, pal]) => { state.theme = look; applyTheme(); document.documentElement.setAttribute('data-phx-pal', pal); }, [look, pal]);
      for (const [pg, kind] of Object.entries(KINDS)) {
        await p.evaluate(n => { go(n); window.scrollTo(0, 0); }, pg);
        await p.waitForFunction(n => { const h = document.querySelector('#page-' + n + ' .phx-city'); const c = h && h.querySelector('.phx-pool-slot canvas'); return !!(c && c.style.visibility !== 'hidden' && c.width > 100); }, pg, { timeout: 120000 });
        await p.evaluate(() => { PhxPool.cost.best = 1; }); await p.waitForTimeout(2500);
        const r = await p.evaluate(([n, kind]) => {
          const h = document.querySelector('#page-' + n + ' .phx-city'), slot = h.querySelector('.phx-pool-slot'), cv = slot.querySelector('canvas'), R = h.getBoundingClientRect();
          // where the head puts its city's middle: the page's own still() lays a still of width 1, as tall as the head, at that x
          window.PHX_POOL_STILLS_AT = {}; window.PHX_POOL_STILLS_AT[kind] = { w: 1, h: Math.round(R.height), x: 0 }; slot.__still = '';
          return { w: Math.round(R.width), h: Math.round(R.height), cw: cv.width, ch: cv.height };
        }, [pg, kind]);
        await p.waitForTimeout(400);
        const shot = await p.evaluate(([n, W]) => {
          const h = document.querySelector('#page-' + n + ' .phx-city'), slot = h.querySelector('.phx-pool-slot'), cv = slot.querySelector('canvas');
          const xc = parseFloat((slot.style.backgroundPosition || '').split(' ')[0]);
          const H = Math.round(W * cv.height / cv.width), o = document.createElement('canvas'); o.width = W; o.height = H; const x = o.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(cv, 0, 0, W, H);
          return { xc: xc, H: H, url: o.toDataURL('image/webp', 0.8) };
        }, [pg, 2400]);
        if (!(shot.xc > 0)) throw new Error('no middle read for ' + kind + ': ' + shot.xc);
        total += save(`pool_${kind}_${pal}_${look}.webp`, shot.url);
        at[kind] = { w: 2400, h: shot.H, x: Math.round(shot.xc * 2400 / r.w) };
        console.log(look, pal, kind, 'head', r.w + 'x' + r.h, 'canvas', r.cw + 'x' + r.ch, 'middle at', shot.xc, '->', at[kind].x);
        await p.evaluate(() => { PhxPool.cost.best = 0; window.PHX_POOL_STILLS_AT = null; });
      }
    }
    // the twelve instruments in this look, each on its own page's head
    for (const pg of Object.keys(KINDS)) {
      await p.evaluate(n => { go(n); window.scrollTo(0, 0); }, pg); await p.waitForTimeout(1500);
      const ids = await p.evaluate(n => PhxInst3D.list(n), pg);
      for (const id of ids) {
        await p.evaluate(([n, id]) => PhxInst3D.choose(n, id), [pg, id]);
        await p.waitForFunction(([n, id, lk]) => { const H = PhxInst3D.heads()[n]; return !!(H && H.drawn92 === id + '_' + lk); }, [pg, id, look], { timeout: 120000 });
        await p.waitForTimeout(1800);
        const url2 = await p.evaluate(n => { const H = PhxInst3D.heads()[n], cv = H.stage.querySelector('canvas'); return cv.toDataURL('image/webp', 0.85); }, pg);
        total += save(`inst_${id}_${look}.webp`, url2);
        console.log(look, 'instrument', pg, id);
      }
      await p.evaluate(([n, first]) => PhxInst3D.choose(n, first), [pg, ids[0]]);
    }
  }
  fs.writeFileSync(path.join(out, 'at.json'), JSON.stringify(at, null, 1) + '\n');
  console.log('written', Math.round(total / 1024), 'KB; errors', JSON.stringify(errs));
  await b.close();
})();

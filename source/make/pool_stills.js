// Phaistos 3.16: the heads' still pictures (renders/pool/<kind>_<palette>_<day|night>.webp), drawn by pool.js itself in a browser, for a
// head to show where its live water cannot be drawn (a PC whose graphics refuse or lose the canvas; her words, 2 December 2026: "The 3D
// headers for the Mentes, Concordia, Guide and Settings pages are blank and empty and only show the gold medaillon on the Windows app").
// No medallion and no tripod in them (each stands over its head in the page); a still moment, as at rest.
//   node pool_stills.js            (from source/build/phaistos; writes renders/pool/*.webp and renders/pool/stills.json)
const pw = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
const HERE = __dirname, OUT = path.join(HERE, 'renders', 'pool');
fs.mkdirSync(OUT, { recursive: true });
const pool = fs.readFileSync(path.join(HERE, 'pool.js'), 'utf8').replace(/\/\*[\s\S]*?\*\//g, '');
const heights = 'data:image/webp;base64,' + fs.readFileSync(path.join(HERE, 'renders', 'land', 'heights.webp')).toString('base64');
// 3.35: Home's still shows Babylon across the water too (renders/city, as make_phaistos.py carries it), by day and by night
const CD = path.join(HERE, 'renders', 'city'), city = { meta: JSON.parse(fs.readFileSync(path.join(CD, 'city.json'), 'utf8')), planes: {} };
for (const n of ['Y_day', 'C_day', 'Y_night', 'C_night', 'A', 'D']) city.planes[n] = 'data:image/webp;base64,' + fs.readFileSync(path.join(CD, 'city_' + n + '.webp')).toString('base64');
const KINDS = ['hearth', 'summit', 'ridge2', 'sea', 'ridge'], W = 1280, H = 400, OW = 1024, OH = 320;
const html = '<!doctype html><html data-phx-pal="sky"><head><meta charset="utf-8"><style>html,body{margin:0;background:#fff}' +
  '.host{position:relative;width:' + W + 'px;height:' + H + 'px;overflow:hidden}.phx-pool-slot{position:absolute;inset:0}' +
  '.phx-pool-slot>canvas{position:absolute;inset:0;width:100%;height:100%;display:block}' +
  '.phx-pl-art{position:absolute;right:6%;top:16%;width:' + Math.round(H * 0.66) + 'px;height:' + Math.round(H * 0.66) + 'px}</style></head>' +
  '<body data-theme="day"><div class="host" id="h"><div class="phx-pl-art"></div></div><script>window.PHX_HEIGHTS=' + JSON.stringify(heights) + ';window.PHX_CITY=' + JSON.stringify(city) + ';</script><script>' + pool.replace(/<\/script/g, '<\\/script') + '</script></body></html>';
(async () => {
  const b = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: W + 40, height: H + 40 }, deviceScaleFactor: 1 });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (/PhxPool|error/i.test(m.text())) errs.push(m.text()); });
  await p.setContent(html); await p.waitForTimeout(800);
  const index = {};
  for (const kind of KINDS) for (const pal of ['sky', 'blush']) for (const tm of ['day', 'night']) {
    const url = await p.evaluate(async ([kind, pal, tm, OW, OH]) => {
      document.documentElement.setAttribute('data-phx-pal', pal); document.body.setAttribute('data-theme', tm);
      const host = document.getElementById('h'); [...host.querySelectorAll('.phx-pool-slot')].forEach(x => x.remove());
      const hd = window.PhxPool.head(host, kind); if (!hd) return 'no head';
      const o = document.createElement('canvas'); o.width = OW; o.height = OH; const x = o.getContext('2d'); x.imageSmoothingQuality = 'high';
      /* drawn again until the land's heights are in and the water stands; copied in the same moment it is drawn (the canvas keeps nothing after) */
      let ok = false;
      for (let i = 0; i < 120 && !ok; i++) {
        window.dispatchEvent(new PointerEvent('pointermove'));
        /* Home waits for its city: its planes in and drawn (the head marks itself phx-city once they are), then drawn once more */
        const cityWas = host.classList.contains('phx-city');
        hd.draw(12); if (kind === 'hearth' && cityWas) hd.draw(12); const c = host.querySelector('canvas');
        if (c && c.width > 100 && (kind !== 'hearth' || cityWas)) { x.clearRect(0, 0, OW, OH); x.drawImage(c, 0, 0, OW, OH); const d = x.getImageData(OW >> 1, (OH * 0.8) | 0, 1, 1).data; ok = d[3] > 200; }
        if (!ok) await new Promise(r => setTimeout(r, 60));
      }
      if (!ok) return 'nothing drawn: ' + (window.PhxPool.state ? window.PhxPool.state() : '');
      return o.toDataURL('image/webp', 0.8);
    }, [kind, pal, tm, OW, OH]);
    if (!/^data:image\/webp;base64,/.test(url)) { console.log('FAILED', kind, pal, tm, url); continue; }
    const buf = Buffer.from(url.split(',')[1], 'base64'), name = kind + '_' + pal + '_' + tm;
    fs.writeFileSync(path.join(OUT, name + '.webp'), buf); index[name] = buf.length; console.log(name, buf.length);
  }
  fs.writeFileSync(path.join(OUT, 'stills.json'), JSON.stringify({ made: 'pool_stills.js', size: [OW, OH], stills: index }, null, 1));
  console.log('errors:', errs.slice(0, 5).join(' | ') || 'none'); await b.close();
})();

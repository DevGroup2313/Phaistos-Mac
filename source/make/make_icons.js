// node make_icons.js <logo key> [out folder, default icons/<key>]
// Phaistos's own pictures, drawn from its layered logo (logos3.json, phl.js), at 1024 points, nothing fetched:
//   icon_1024.png  the app icon: the logo leaning a little so its depth shows, on a soft lemon tile with a fine gold edge;
//   logo_1024.png  the logo alone on nothing, for the places inside the app where the page it is made from showed its own seal
//                  (the first picture while the app opens, the seals drawn on canvases, the layered seal).
// make_phaistos.py makes the smaller sizes from these two.
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs'); const path = require('path');
const KEY = process.argv[2] || 'tripod';
const OUT = process.argv[3] || path.join(__dirname, 'icons', KEY); fs.mkdirSync(OUT, { recursive: true });
const L = JSON.parse(fs.readFileSync(path.join(__dirname, 'logos3.json'), 'utf8'))[KEY];
if (!L) { console.error('no logo named ' + KEY); process.exit(1); }
const PHL = fs.readFileSync(path.join(__dirname, 'phl.js'), 'utf8');
const page = `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:transparent}
#t{position:relative;width:1024px;height:1024px;border-radius:228px;overflow:hidden;
 background:radial-gradient(120% 90% at 30% 18%,#fffef8 0%,#fff8d6 42%,#f8e9a6 100%);box-shadow:inset 0 0 0 6px rgba(201,166,72,.55),inset 0 10px 18px rgba(255,255,255,.8),inset 0 -18px 30px rgba(170,130,30,.16)}
#t .phl{position:absolute;left:112px;top:104px;width:800px;height:800px}
#o{position:relative;width:1024px;height:1024px;margin-top:20px}
#o .phl{position:absolute;left:32px;top:28px;width:960px;height:960px}
.phl .phl-idle{animation:none !important;transform:rotateY(-14deg) rotateX(5deg)}
.phl *{animation-play-state:paused !important}
${L.css || ''}</style></head><body><div id="t"></div><div id="o"></div><script>${PHL}<\/script><script>PHL.style();
document.getElementById("t").appendChild(PHL.make(${JSON.stringify(L)},{size:800,host:false}));
document.getElementById("o").appendChild(PHL.make(${JSON.stringify(L)},{size:960,host:false}));window.__ok=1;<\/script></body></html>`;
(async () => {
  const b = await pw.chromium.launch(); const p = await (await b.newContext({ viewport: { width: 1024, height: 2080 }, deviceScaleFactor: 1 })).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.setContent(page); await p.waitForFunction(() => window.__ok === 1); await p.waitForTimeout(700);
  await p.locator('#t').screenshot({ path: path.join(OUT, 'icon_1024.png'), omitBackground: true });
  await p.locator('#o').screenshot({ path: path.join(OUT, 'logo_1024.png'), omitBackground: true });
  console.log(KEY + ': icon_1024.png, logo_1024.png in ' + OUT, errs.length ? errs : 'no errors'); await b.close();
})();

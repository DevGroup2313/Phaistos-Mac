// NO LICENCE IS GRANTED. See LICENCE.txt.
// Phaistos 4.01: the time and Clepsydra's countdown stay still at rest, and the tripod's fire asks for the power-saving graphics
// chip. Phaistos's own test,
// kept with its pass. The owner's words (28 December 2026): "Performance on every device: no heat, no fans, no battery drain, no lag
// (all apps)".
//   node t_rest401.js <phaistos.html, 4.01> [--before <phaistos.html, 4.00>]
// 1. Clepsydra running and the page at rest (the rest that comes after 30 s without a touch): in 30 s the time in the top bar and
//    its sky sign take no change of an attribute, and their words change only as the minute does; the countdown's seconds no longer
//    set Phaistos's dressing of the page going: its pass runs only when the page truly changes (at most 3 times in 30 s, as when
//    the minute turns; before 4.01, once a second). Wakes are timers, timeouts and frames together, each counted where it was set. With
//    4.00 given too, its figures are shown beside them: the pass, Home's refresher and the watchers after them must wake the page
//    less often than in 4.00, and so must everything but Clepsydra's own second hand. (Ingenium's rest test asks for at most one wake a
//    second besides Clepsydra's own. That cannot hold for Phaistos: by her design (3.36), Home's 3D heads keep moving while they
//    can be seen, at rest too, and their frames wake the page several times a second, in 4.00 and 4.01 alike.)
// 2. The sign still follows the sky: a sky worn shows its sign, with its sky; none worn hides it; the time's title names the focus
//    timer while Clepsydra runs and not after it stops; in French the title reads in French, and the time takes no change of an
//    attribute while Clepsydra runs.
// 3. From the start of the page to Home by Day and by Night, every new WebGL context asks for "low-power", and Home's 3D tripod is
//    live. Then, on a second visit as from a device that cannot draw the 3D tripod (its canvas is given no WebGL context, so the page
//    shows the simpler tripod, as it does on such a device), the tripod's live fire is drawn by the graphics chip, by Day and by
//    Night, and its context asks for the power-saving chip and has the request.
// 4. The version is 4.01; What is new opens with its two lines, which read in each of the seven languages and in English (US).
// 5. No page error (with 4.00 given: no page error that 4.00 did not have).
// Each page is served from its own folder, with the carried files beside it; nothing is written into the repository. It uses no
// person's name and no one's data: a fresh page, as a new visitor sees it.
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path'), http = require('http');
const arg = (k) => process.argv.includes(k) ? process.argv[process.argv.indexOf(k) + 1] : null;
const PAGE = path.resolve(process.argv[2] || '');
const BEFORE = arg('--before') ? path.resolve(arg('--before')) : null;
// the rest gate starts every interval from its own start(), so Clepsydra's second hand is counted under that name, as in Ingenium's rest test
const COUNT_S = 30, CLEP_KEY = 'interval 1000ms start @';
// the dressing of the page: Phaistos's pass (soon), Home's refresher it calls (home) and the doors' watcher woken by the keys it fits
const DRESS = [/^timeout 120ms soon @/, /^timeout 80ms home @/, /^timeout 120ms MutationObserver\.observe\.childList @/];
const dressed = (all) => all.filter((x) => DRESS.some((re) => re.test(x[0]))).reduce((n, x) => n + x[1], 0);
// the pass itself: each run of it is one wake of its timer (soon), set once for each batch of changes it is given
const PASS_KEY = /^timeout 120ms soon @/, PASS_MAX = 3;
const passRuns = (all) => all.filter((x) => PASS_KEY.test(x[0])).reduce((n, x) => n + x[1], 0);
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const TITLE_RUN = 'The time, and your focus timer. Press it for the sky and the day.', TITLE = 'The time. Press it for the sky and the day.';

function serve(page) {
  const dir = path.dirname(page), name = path.basename(page);
  return new Promise((res) => {
    const srv = http.createServer((q, r) => {
      const u = decodeURIComponent(q.url.split('?')[0]).replace(/^\/+/, '');
      if (u !== name && !/^carried-[\w.-]+\.txt$/.test(u)) { r.writeHead(404); r.end(); return; }
      const f = path.join(dir, u);
      fs.stat(f, (e, st) => {
        if (e || !st.isFile()) { r.writeHead(404); r.end(); return; }
        const type = f.endsWith('.html') ? 'text/html; charset=utf-8' : 'text/plain; charset=utf-8';
        r.writeHead(200, { 'Content-Type': type, 'Content-Length': st.size, 'Cache-Control': 'no-store' });
        fs.createReadStream(f).pipe(r);
      });
    });
    srv.listen(0, '127.0.0.1', () => res(srv));
  });
}

// before any of the page's scripts: every WebGL context as the page asks for it, and every wake (a timer, a timeout or a frame the
// browser calls back into the page for), counted by where it was set
const NO3D = () => {
  const orig = HTMLCanvasElement.prototype.getContext;
  HTMLCanvasElement.prototype.getContext = function (type) {
    const host = this.parentNode;
    if (/webgl/i.test(String(type)) && host && host.classList && host.classList.contains('phx-t3d')) { window.__no3d = (window.__no3d || 0) + 1; return null; }
    return orig.apply(this, arguments);
  };
};
const TRAP = () => {
  const rec = window.__glAsk = [];
  const wrap = (proto, kind) => {
    if (!proto || !proto.getContext) return;
    const orig = proto.getContext;
    proto.getContext = function (type, attrs) {
      const again = !!this.__glHad;
      const c = orig.apply(this, arguments);
      if (/webgl/i.test(String(type))) {
        let pp = null; try { pp = c && c.getContextAttributes ? (c.getContextAttributes() || {}).powerPreference : null; } catch (e) {}
        const host = kind === 'canvas' && this.parentNode ? String(this.parentNode.className || this.parentNode.id || this.parentNode.nodeName) : kind;
        rec.push({ type: String(type), asked: attrs && attrs.powerPreference || null, attrs: !!attrs, again, got: !!c, pp, host: host.slice(0, 40) });
        if (c) this.__glHad = true;
      }
      return c;
    };
  };
  wrap(window.HTMLCanvasElement && HTMLCanvasElement.prototype, 'canvas');
  wrap(window.OffscreenCanvas && OffscreenCanvas.prototype, 'offscreen');
  // a watcher on the time in the top bar (the pill, its words and its sky sign): each change, by kind (called by the test, not by the page)
  window.__watchPill = function () {
    const p = document.getElementById('clockPill'); window.__pm = { attr: 0, words: 0, names: {} };
    if (window.__pmObs) window.__pmObs.disconnect();
    window.__pmObs = new MutationObserver((list) => { for (const m of list) {
      if (m.type === 'attributes') { window.__pm.attr++; const k = m.attributeName + '@' + (m.target.id || m.target.className || m.target.nodeName);
        window.__pm.names[k] = (window.__pm.names[k] || 0) + 1; } else window.__pm.words++; } });
    if (p) window.__pmObs.observe(p, { attributes: true, childList: true, characterData: true, subtree: true });
    return !!p;
  };
  const ST = window.setTimeout, SI = window.setInterval, RAF = window.requestAnimationFrame, W = window;
  W.__wk = {}; W.__wkOn = false;
  const where = () => { const s = (new Error().stack || '').split('\n').slice(2); const f = s.find((x) => /https?:/.test(x)) || '?';
    return f.trim().replace(/^at /, '').replace(/\(?https?:\/\/[^)\s]*?\/([^/:]+):(\d+):\d+\)?/, '@$1:$2').slice(0, 140); };
  const hit = (k) => { if (W.__wkOn) W.__wk[k] = (W.__wk[k] || 0) + 1; };
  W.setInterval = function (fn, ms, ...a) { if (typeof fn !== 'function') return SI(fn, ms, ...a); const k = 'interval ' + ms + 'ms ' + where();
    return SI(function () { hit(k); return fn.apply(this, arguments); }, ms, ...a); };
  W.setTimeout = function (fn, ms, ...a) { if (typeof fn !== 'function' || !W.__wkOn) return ST(fn, ms, ...a); const k = 'timeout ' + (ms | 0) + 'ms ' + where();
    return ST(function () { hit(k); return fn.apply(this, arguments); }, ms, ...a); };
  W.requestAnimationFrame = function (fn) { if (!W.__wkOn) return RAF(fn); const k = 'frame ' + where(); return RAF(function (t) { hit(k); return fn(t); }); };
};

async function enter(p) {
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(900);
}
const fire = (p) => p.evaluate(() => {
  const all = [...document.querySelectorAll('.phx-fire')];
  const seen = all.filter((w) => w.offsetParent);
  const live = seen.filter((w) => w.querySelector('canvas') && !w.classList.contains('phx-fire-drawn'));
  const cv = live.length ? live[0].querySelector('canvas') : null;
  let pp = null; try { const g = cv && cv.getContext('webgl'); pp = g ? g.getContextAttributes().powerPreference : null; } catch (e) {}
  return { all: all.length, seen: seen.length, live: live.length, drawn: seen.filter((w) => w.classList.contains('phx-fire-drawn')).length, pp,
    night: document.body.getAttribute('data-theme') === 'night' };
});
async function look(p, night) {
  await p.evaluate(async (night) => {
    const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night && typeof toggleTheme === 'function') toggleTheme();
    await new Promise((r) => setTimeout(r, 2500));
  }, night);
}
const tripod = (p) => p.evaluate(() => {
  const art = document.querySelector('.phx-home .phx-pl-art');
  return { art: !!art, t3d: !!(art && art.querySelector('.phx-t3d canvas')), simple: !!(art && art.querySelector('.phx-gold-logo:not(.phx-t3d)')),
    fire: !!(art && art.querySelector('.phx-fire')), refused: window.__no3d || 0 };
});
async function run(b, page, tag, full, no3d) {
  const srv = await serve(page), url = 'http://127.0.0.1:' + srv.address().port + '/' + path.basename(page);
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-GB' });
  await ctx.addInitScript(TRAP);
  if (no3d) await ctx.addInitScript(NO3D);
  const p = await ctx.newPage(); const errs = [];
  p.setDefaultTimeout(300000);
  p.on('pageerror', (e) => errs.push(String(e.message).slice(0, 200)));
  p.on('dialog', (d) => d.dismiss().catch(() => {}));
  const out = { tag };
  try {
    await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
    await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 200 });
    await p.waitForTimeout(1500);
    await enter(p);
    await p.evaluate(async () => { go('home'); await new Promise((r) => setTimeout(r, 3000)); });
    out.version = await p.evaluate(() => window.PHX_VERSION);
    out.tripod = await tripod(p);
    if (no3d) {
      await look(p, false); out.day = await fire(p); await look(p, true); out.night = await fire(p); await look(p, false);
      out.asks = await p.evaluate(() => window.__glAsk.slice());
      return out;
    }
    if (full) { await look(p, false); out.dayT = await tripod(p); await look(p, true); out.nightT = await tripod(p); out.nightIs = await p.evaluate(() => document.body.getAttribute('data-theme')); await look(p, false); }
    // ---- 1. at rest, with Clepsydra running ----
    await p.evaluate(() => { try { IngStill.touched(); } catch (e) {} }); await sleep(15000);
    out.clep0 = await p.evaluate(() => { try { pomoStart(); } catch (e) { return { err: String(e) }; }
      return { running: !!(window.pomo && pomo.running), remaining: window.pomo ? pomo.remaining : null, t: Date.now() }; });
    await sleep(2500);
    out.rest = await p.evaluate(async (secs) => {
      IngStill.now(); await new Promise((r) => setTimeout(r, 2000));
      const atRest = { still: IngStill.on(), gate: IngGate.state() };
      window.__watchPill(); window.__wk = {};
      window.__wkOn = true; await new Promise((r) => setTimeout(r, secs * 1000)); window.__wkOn = false;
      const top = Object.entries(window.__wk).sort((a, b) => b[1] - a[1]);
      return { atRest, stillAfter: IngStill.on(), wakes: top.reduce((s, x) => s + x[1], 0), top: top.slice(0, 12), all: top, pill: JSON.parse(JSON.stringify(window.__pm)),
        clep: { running: !!(window.pomo && pomo.running), remaining: window.pomo ? pomo.remaining : null, t: Date.now() } };
    }, COUNT_S);
    const ck = out.rest.all.filter((x) => x[0].indexOf(CLEP_KEY) === 0).reduce((s, x) => s + x[1], 0);
    const ran = out.clep0.remaining - out.rest.clep.remaining;
    out.tick = Math.min(ck, Math.max(0, ran)); out.others = out.rest.wakes - out.tick;
    await p.mouse.move(700, 420); await p.mouse.move(712, 431); await sleep(500);
    if (full) {
      // ---- 2. the sign and the title ----
      out.sign = await p.evaluate(async () => {
        const g = () => document.querySelector('#clockPill .psky-cg'), pill = document.getElementById('clockPill'), r = {};
        PhxSkyDay.set('rainy'); await new Promise((x) => setTimeout(x, 300));
        r.worn = { hidden: g().hidden, sky: g().getAttribute('data-sky'), drawn: !!g().querySelector('svg') };
        supClock(); r.titleRun = pill.getAttribute('title');
        pomoStop(); supClock(); await new Promise((x) => setTimeout(x, 300)); r.titleStop = pill.getAttribute('title');
        PhxSkyDay.set(''); await new Promise((x) => setTimeout(x, 300));
        r.none = { hidden: g().hidden, sky: g().getAttribute('data-sky') };
        return r;
      });
      // ---- 2b. in French, Clepsydra running, the page in use ----
      out.fr = await p.evaluate(async () => {
        IngLang.set('fr'); await new Promise((x) => setTimeout(x, 800));
        pomoStart(); await new Promise((x) => setTimeout(x, 1500));
        const pill = document.getElementById('clockPill');
        window.__watchPill(); await new Promise((x) => setTimeout(x, 10000));
        const pm = JSON.parse(JSON.stringify(window.__pm)); const t = IngLang.native.attr(pill, 'title');
        pomoStop(); IngLang.set('en'); await new Promise((x) => setTimeout(x, 800));
        return { pm, title: t };
      });
      // ---- 4. What is new ----
      out.lines = await p.evaluate(() => {
        const src = [...document.scripts].map((s) => s.textContent).find((t) => /var NEW=\[\["4\.01", /.test(t)) || '';
        const head = (src.match(/var NEW=\[(\["[\d.]+", "(?:[^"\\]|\\.)*"\](?:, )?){3}/) || [''])[0];
        return { head, lines: (src.match(/\["4\.01", ("(?:[^"\\]|\\.)*")/g) || []).map((x) => JSON.parse(x.replace(/^\["4\.01", /, ''))) };
      });
      out.news = {};
      for (const lang of ['fr', 'ht', 'es', 'pt', 'it', 'nl', 'de', 'en-US']) {
        out.news[lang] = await p.evaluate(async ([lang, lines]) => { IngLang.set(lang); await new Promise((r) => setTimeout(r, 600));
          return { code: IngLang.code(), t: lines.map((l) => IngLang.t(l)), has: lines.map((l) => IngLang.has(l)) }; }, [lang, out.lines.lines]);
      }
      await p.evaluate(async () => { IngLang.set('en'); await new Promise((r) => setTimeout(r, 600)); });
    }
    try { await p.evaluate(() => { try { pomoStop(); } catch (e) {} }); } catch (e) {}
    out.asks = await p.evaluate(() => window.__glAsk.slice());
  } finally {
    out.errs = errs;
    await ctx.close(); srv.close();
  }
  return out;
}

(async () => {
  const t0 = Date.now();
  if (!fs.existsSync(PAGE)) { console.log('usage: node t_rest401.js <phaistos.html, 4.01> [--before <phaistos.html, 4.00>]'); process.exit(2); }
  const b = await pw.chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  try {
    const now = await run(b, PAGE, '401', true);
    ok(now.version === '4.01', 'the page says it is Phaistos 4.01', now.version);
    // 1.
    const r = now.rest;
    console.log('INFO 4.01 at rest, ' + COUNT_S + ' s: ' + r.wakes + ' wakes (' + now.tick + ' of them Clepsydra\'s second hand, ' + now.others + ' others); the time took ' +
      r.pill.attr + ' changes of an attribute and ' + r.pill.words + ' of its words');
    r.top.forEach((x) => console.log('INFO   ' + String(x[1]).padStart(4) + ' ' + x[0]));
    ok(r.atRest.still && r.stillAfter && r.atRest.gate && r.atRest.gate.asleep === true, 'at rest, and the rest gate is told so', JSON.stringify(r.atRest));
    ok(now.clep0.running && r.clep.running && now.clep0.remaining - r.clep.remaining >= COUNT_S - 3, 'Clepsydra runs and keeps time at rest', JSON.stringify([now.clep0, r.clep]));
    ok(r.pill.attr === 0, 'at rest, with Clepsydra running, the time and its sky sign take no change of an attribute in ' + COUNT_S + ' s', JSON.stringify(r.pill.names));
    ok(r.pill.words <= 4, 'at rest, the time\'s words change only as the minute does (at most twice in ' + COUNT_S + ' s, the clock and the minutes left)', String(r.pill.words));
    const dr = dressed(r.all), runs = passRuns(r.all);
    ok(runs <= PASS_MAX, 'at rest, Phaistos\'s dressing of the page runs only when the page truly changes, not at each second of the countdown (' + runs + ' times in ' + COUNT_S + ' s, at most ' + PASS_MAX + ')',
      JSON.stringify(r.all.filter((x) => DRESS.some((re) => re.test(x[0])))));
    // 2.
    const s = now.sign || {};
    ok(s.worn && s.worn.hidden === false && s.worn.sky === 'rainy' && s.worn.drawn, 'a sky worn (Rainy) shows its sign beside the time, with its sky', JSON.stringify(s.worn));
    ok(s.titleRun === TITLE_RUN && s.titleStop === TITLE, 'the time\'s title names the focus timer while Clepsydra runs, and not after it stops', JSON.stringify([s.titleRun, s.titleStop]));
    ok(s.none && s.none.hidden === true && s.none.sky === 'none', 'with no sky worn, the sign is hidden', JSON.stringify(s.none));
    const fr = now.fr || {};
    ok(fr.pm && fr.pm.attr === 0, 'in French, with Clepsydra running, the time takes no change of an attribute in 10 s', JSON.stringify(fr.pm && fr.pm.names));
    ok(fr.title && fr.title !== TITLE_RUN && fr.title !== TITLE && /ciel/i.test(fr.title), 'in French, the time\'s title reads in French: ' + fr.title, fr.title);
    // 3.
    ok(now.dayT && now.dayT.t3d && now.nightT && now.nightT.t3d && now.nightIs === 'night', 'on Home, the 3D tripod is live by Day and by Night', JSON.stringify([now.dayT, now.nightT, now.nightIs]));
    const fresh = now.asks.filter((a) => !a.again && a.got && a.type !== 'experimental-webgl');
    const bare = fresh.filter((a) => a.asked !== 'low-power');
    ok(fresh.length >= 1 && !bare.length, 'every new WebGL context, from the start to Home by Day and by Night, asks for "low-power" (' + fresh.length + ' contexts)', JSON.stringify(bare));
    ok(fresh.every((a) => a.pp === 'low-power'), 'and each says it has the request', JSON.stringify(fresh.filter((a) => a.pp !== 'low-power')));
    const sim = await run(b, PAGE, '401 without the 3D tripod', false, true);
    ok(sim.tripod && sim.tripod.refused >= 1 && !sim.tripod.t3d && sim.tripod.simple && sim.tripod.fire, 'a device that cannot draw the 3D tripod is shown the simpler tripod, with its fire', JSON.stringify(sim.tripod));
    for (const [k, f] of [['by Day', sim.day], ['by Night', sim.night]]) {
      ok(f && f.live >= 1 && f.drawn === 0, 'there, on Home ' + k + ', the tripod\'s fire is drawn by the graphics chip, not by its drawn stand-in', JSON.stringify(f));
      ok(f && f.pp === 'low-power', 'there, on Home ' + k + ', the fire\'s context has the power-saving chip asked for', JSON.stringify(f));
    }
    ok(sim.night && sim.night.night === true && sim.day && sim.day.night === false, 'there, the two looks were truly Day and Night', JSON.stringify([sim.day, sim.night]));
    const fireAsks = (sim.asks || []).filter((a) => a.host === 'phx-fire' && !a.again && a.type === 'webgl');
    ok(fireAsks.length >= 1 && fireAsks.every((a) => a.asked === 'low-power' && a.got), 'the fire\'s own WebGL request asks for "low-power" (' + fireAsks.length + ')', JSON.stringify(fireAsks));
    const simBare = (sim.asks || []).filter((a) => !a.again && a.got && a.type !== 'experimental-webgl' && a.asked !== 'low-power');
    ok(!simBare.length, 'and every other new WebGL context there asks for it too', JSON.stringify(simBare));
    ok(!sim.errs.filter((e) => !now.errs.includes(e)).length, 'no page error comes from showing the simpler tripod', JSON.stringify(sim.errs));
    // 4.
    const L = now.lines || { lines: [] };
    ok(L.lines.length === 2 && /^var NEW=\[\["4\.01", "[^"]*Clepsydra[^"]*"\], \["4\.01", "[^"]*Tripod[^"]*"\], \["4\.00", /.test(L.head), 'What is new opens with the two 4.01 lines, then 4.00\'s', L.head.slice(0, 200));
    for (const [lang, x] of Object.entries(now.news || {})) {
      if (lang === 'en-US') ok(x.code === 'en-US' && x.t.every((t, i) => t === L.lines[i]), 'English (US): both lines read as in English (no spelling of them changes)', JSON.stringify(x).slice(0, 200));
      else ok(x.code === lang && x.has.every(Boolean) && x.t.every((t, i) => t !== L.lines[i] && t.indexOf('Phaistos') >= 0), lang + ': both 4.01 lines of What is new read in its own words', JSON.stringify(x.t.map((t) => t.slice(0, 70))));
    }
    // 5., and 4.00 beside it
    if (BEFORE) {
      const was = await run(b, BEFORE, '399', false);
      ok(was.version === '4.00', 'the page given before is Phaistos 4.00', was.version);
      console.log('INFO 4.00 at rest, ' + COUNT_S + ' s: ' + was.rest.wakes + ' wakes (' + was.tick + ' Clepsydra\'s, ' + was.others + ' others); the time took ' +
        was.rest.pill.attr + ' changes of an attribute (' + JSON.stringify(was.rest.pill.names) + ') and ' + was.rest.pill.words + ' of its words');
      was.rest.top.forEach((x) => console.log('INFO   ' + String(x[1]).padStart(4) + ' ' + x[0]));
      ok(r.pill.attr < was.rest.pill.attr, 'the time takes fewer changes at rest than in 4.00 (' + r.pill.attr + ' against ' + was.rest.pill.attr + ')');
      const wd = dressed(was.rest.all);
      ok(wd > dr, 'the dressing of the page wakes less often than in 4.00 (' + dr + ' against ' + wd + ' in ' + COUNT_S + ' s)');
      ok(now.others < was.others, 'the page wakes less often at rest than in 4.00 (' + now.others + ' against ' + was.others + ', besides Clepsydra\'s own)');
      const newErr = now.errs.filter((e) => !was.errs.includes(e));
      ok(!newErr.length, 'no page error is new in 4.01 (4.00 had ' + was.errs.length + ', 4.01 has ' + now.errs.length + ')', JSON.stringify(newErr));
    } else {
      ok(!now.errs.length, 'no page error', JSON.stringify(now.errs));
    }
  } finally { await b.close(); }
  console.log(`\n${pass} passed, ${fail} failed (${Math.round((Date.now() - t0) / 1000)} s)`);
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the test stopped: ' + (e && e.stack || e)); process.exit(1); });

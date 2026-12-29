// node t_sky401.js <phaistos.html url>
// Phaistos 4.01: the sky and the day, checked again on the 4.01 page. This is t_sky398.js with two changes only: the page must say
// it is Phaistos 4.01, and the two 3.98 lines of What is new are found where they now stand, after the lines of 4.01, 4.00 and 3.99.
// Everything else (the four looks, every sky key's own colours, the rise under the pointer, each app's own lines, the Clepsydra
// key, every language) is checked exactly as in 3.98. The comment below is 3.98's own.
//
// node t_sky398.js <phaistos.html url>
// Phaistos 3.98: the sky and the day (phx-skyday.css, phx-skyday.js), Phaistos's own copy. Her words (29 November 2026): "I want you
// to make clicking on the live time to open up the Sky page panel instead of the Vesta page on both Ingenium and Clavis and Phaistos".
// Her words (29 December 2026): "The sky buttons should also be coloured, they look too plain as just white", "I hate flat and
// motionless surfaces with light purple shading when I hover", and "please make sure that the welcome line at the top actually matches
// the app and is not just using Carpe Diem's greetings". This test opens the built page and checks:
//   in Phaistos's four looks (Sky and Blush, by Day and by Night): pressing the time opens the sky and the day; every word reads at
//   least 4.5 to 1 on the face it sits on; each sky key wears its own colours, never plain white; no violet anywhere; Phaistos's day
//   colour guard leaves the panel's own colours alone; Escape closes it;
//   by Day and by Night, every key rises under the pointer, and none turns light purple;
//   the welcome line is Phaistos's own; the Clepsydra key inside it opens Clepsydra; the time opens only the panel, by pointer and key;
//   in every language the page offers, every word of the panel is in that language, and English (US) spells the American way;
//   the two 3.98 lines of What is new read in each language; and the page raises no error.
// It uses no person's name: the panel is opened on a fresh page with invented skies (Misty, Candlelight).
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2];
let pass = 0, fail = 0; const ok = (c, w, i) => { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + w + (c ? '' : '  ' + (i || ''))); };
// A word the same in English and in the other language is no fault (a name, or a word both languages share).
const SAME = { all: ['Clepsydra', 'Phaistos', 'OK', 'Auto', 'Sky', 'Blush'], fr: ['Calme', 'Minimal', 'Pluie', 'Orage'], de: ['Minimal', 'Winter', 'Deadline'], nl: ['Minimaal', 'Winter', 'Deadline'],
  it: [], es: [], pt: [], ht: [] };

const contrast = (p) => p.evaluate(() => {
  const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s || ''); if (!m) return null; const v = m[1].split(',').map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; };
  const lum = (c) => { const f = (x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const pop = document.getElementById('phxSkyPop'), bg = rgb(getComputedStyle(pop).backgroundColor), out = [];
  const faces = (e) => { for (let x = e; x && x !== pop.parentElement; x = x.parentElement) { const c = getComputedStyle(x);
      const stops = (c.backgroundImage.match(/rgba?\([^)]+\)/g) || []).map(rgb).filter((q) => q && q.a > 0.5);
      const col = rgb(c.backgroundColor); if (stops.length) return stops; if (col && col.a > 0.5) return [col]; } return [bg]; };
  for (const e of pop.querySelectorAll('.psky-time,.psky-date,.psky-greet,.psky-vibe,.psky-gh,.psky-tt b,.psky-tt small,.psky-tip,.psky-row,.psky-fold>summary,.psky-sw,.psky-motto,.psky-l,.psky-opt')) {
    if (!e.offsetParent) continue; const fg = rgb(getComputedStyle(e).color); if (!fg || !bg) continue;
    const a = lum(fg); let r = 99; for (const f of faces(e)) { const b = lum(f); r = Math.min(r, (Math.max(a, b) + 0.05) / (Math.min(a, b) + 0.05)); }
    out.push({ c: e.className.split(' ')[0] + (e.tagName === 'B' ? ' b' : e.tagName === 'SMALL' ? ' small' : ''), r: Math.round(r * 10) / 10 });
  }
  const worst = {}; for (const o of out) if (!(o.c in worst) || o.r < worst[o.c]) worst[o.c] = o.r;
  return worst;
});
const tiles = (p) => p.evaluate(() => {
  const hex = (s) => { s = (s || '').trim(); const m = /^#([0-9a-f]{6})$/i.exec(s); if (!m) return null; const n = parseInt(m[1], 16); return { r: n >> 16, g: (n >> 8) & 255, b: n & 255 }; };
  const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s || ''); if (!m) return null; const v = m[1].split(',').map(Number); return { r: v[0], g: v[1], b: v[2] }; };
  const lum = (c) => { const f = (x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  const cr = (a, b) => { const x = lum(a), y = lum(b); return Math.round(((Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05)) * 10) / 10; };
  const res = [];
  for (const t of document.querySelectorAll('#phxSkyPop .psky-tile')) {
    if (!t.offsetParent) continue; const cs = getComputedStyle(t), v = (n) => hex(cs.getPropertyValue(n));
    const top = v('--t-top'), bot = v('--t-bot'), hi = v('--t-hi'), edge = v('--t-edge');
    const b = t.querySelector('.psky-tt b'), s = t.querySelector('.psky-tt small'), g = t.querySelector('.psky-medal');
    const bc = b && rgb(getComputedStyle(b).color), sc = s && rgb(getComputedStyle(s).color), gc = g && rgb(getComputedStyle(g).color);
    res.push({ sky: t.getAttribute('data-sky') || '?', face: cs.backgroundImage.slice(0, 90) + ' ' + cs.backgroundColor,
      b: bc && top && bot ? Math.min(cr(bc, top), cr(bc, bot)) : null, small: sc && top && bot ? Math.min(cr(sc, top), cr(sc, bot)) : null,
      sign: gc && hi && top && edge ? Math.min(cr(gc, hi), cr(gc, top), cr(gc, edge)) : null });
  }
  return res;
});
const violet = (p) => p.evaluate(() => {
  const hsl = (r, g, b) => { r /= 255; g /= 255; b /= 255; const mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2; let h = 0, s = 0;
    if (mx !== mn) { const d = mx - mn; s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; }
    return { h, s, l }; };
  const found = new Set();
  for (const e of [document.getElementById('phxSkyPop'), ...document.querySelectorAll('#phxSkyPop *, #clockPill .psky-cg, #clockPill .psky-cg *')]) {
    const c = getComputedStyle(e);
    for (const v of [c.color, c.backgroundColor, c.backgroundImage, c.boxShadow, c.borderTopColor, c.outlineColor, c.fill, c.stroke]) {
      for (const m of (v || '').matchAll(/rgba?\((\d+(?:\.\d+)?), (\d+(?:\.\d+)?), (\d+(?:\.\d+)?)(?:, ([\d.]+))?\)/g)) {
        const a = m[4] === undefined ? 1 : Number(m[4]); if (a < 0.08) continue;
        const q = hsl(+m[1], +m[2], +m[3]); if (q.h >= 248 && q.h <= 320 && q.s > 0.18 && q.l > 0.08 && q.l < 0.97) found.add(m[0] + ' on ' + (e.className || e.id || e.tagName).toString().slice(0, 30));
      }
    }
  }
  return [...found].slice(0, 12);
});
// every key of the open panel, at rest and under the pointer: it must move or change its shadow, and never turn light purple
async function hover(p, look) {
  const rgb = s => { const m = (s || '').match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(',').map(x => parseFloat(x)); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; };
  const hsl = c => { const r = c.r / 255, g = c.g / 255, b = c.b / 255, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2; let h = 0, s = 0;
    if (mx !== mn) { const d = mx - mn; s = l > 0.5 ? d / (2 - mx - mn) : d / (mx + mn); h = mx === r ? (g - b) / d + (g < b ? 6 : 0) : mx === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; }
    return { h, s, l }; };
  const lilac = s => ((s || '').match(/rgba?\([^)]+\)/g) || []).some(x => { const c = rgb(x); if (!c || c.a < 0.25) return false; const q = hsl(c); return q.h >= 245 && q.h <= 300 && q.s > 0.18 && q.l > 0.80; });
  const vh = await p.evaluate(() => innerHeight);
  const keys = await p.evaluate(() => {
    const r = document.getElementById('phxSkyPop'); r.querySelectorAll('details').forEach(d => { d.open = true; });
    const sel = 'button,[role="button"],[role="radio"],summary,a[href],label.psky-sw,select';
    return Array.from(r.querySelectorAll(sel)).filter(e => { const q = e.getBoundingClientRect(); const cs = getComputedStyle(e);
      if (!(q.width > 8 && q.height > 8 && cs.visibility !== 'hidden' && cs.display !== 'none' && q.bottom > 0 && q.top < innerHeight)) return false;
      const t = document.elementFromPoint(q.left + q.width / 2, q.top + q.height / 2); return !!t && (t === e || e.contains(t)); })
      .map((e, i) => { e.setAttribute('data-hp', String(i)); const q = e.getBoundingClientRect();
        return { i, name: (e.getAttribute('aria-label') || e.textContent || e.className || e.tagName).replace(/\s+/g, ' ').trim().slice(0, 38), x: q.left + q.width / 2, y: q.top + q.height / 2 }; });
  });
  const flags = [];
  for (const k of keys) {
    const read = () => p.evaluate(i => { const e = document.querySelector('[data-hp="' + i + '"]'); if (!e) return null; const c = getComputedStyle(e);
      return { tf: c.transform + '|' + c.translate + '|' + c.scale + '|' + c.rotate, sh: c.boxShadow, bg: c.backgroundColor + ' ' + c.backgroundImage }; }, k.i);
    await p.mouse.move(2, vh - 2); await p.waitForTimeout(350); const a = await read();
    await p.mouse.move(k.x, k.y, { steps: 3 }); await p.waitForTimeout(520); let h = await read();
    if (!a || !h) continue;
    if (a.tf === h.tf && a.sh === h.sh) {   // a busy page can be slow to show the hover: look again, longer, before calling it flat
      await p.mouse.move(2, vh - 2); await p.waitForTimeout(900); const a2 = await read();
      await p.mouse.move(k.x, k.y, { steps: 6 }); await p.waitForTimeout(1600); const h2 = await read();
      if (a2 && h2) { Object.assign(a, a2); h = h2; }
    }
    const flat = a.tf === h.tf && a.sh === h.sh, purple = a.bg !== h.bg && lilac(h.bg) && !lilac(a.bg);
    if (flat || purple) flags.push(k.name + (flat ? ' (flat)' : '') + (purple ? ' (light purple)' : ''));
  }
  await p.mouse.move(2, vh - 2);
  ok(keys.length > 20 && flags.length === 0, look + ': every key rises under the pointer, and none turns light purple (' + keys.length + ' keys)', flags.slice(0, 8).join(' | '));
}

(async () => {
  const b = await pw.chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, locale: 'en-GB', timezoneId: 'Europe/London' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  p.on('dialog', d => d.dismiss().catch(() => {}));
  await p.goto(URL, { waitUntil: 'load', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 });
  await p.waitForTimeout(1500);
  await p.evaluate(async () => {
    const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {}
    await new Promise(r => setTimeout(r, 900));
    const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find(c => !c.checked); if (tick) tick.click();
    const g = [...document.querySelectorAll('button')].find(x => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click();
    await new Promise(r => setTimeout(r, 900));
    try { go('home'); } catch (e) {}
    await new Promise(r => setTimeout(r, 900));
  });
  ok(await p.evaluate(() => !!(window.PhxSkyDay && document.querySelector('#clockPill .psky-cg'))), 'the page carries the sky and the day, on the time in the top bar');
  ok(await p.evaluate(() => document.querySelector('meta[name="phaistos-build"]').content === '4.01' && window.PHX_VERSION === '4.01'), 'the page is Phaistos 4.01');
  ok(await p.evaluate(() => !window.IngSky && !document.getElementById('ingSkyPop') && !(window.PhxSky && window.PhxSky.open)),
    'the panel is Phaistos\'s own copy, and the name of Phaistos\'s starry night (PhxSky) is left to it');
  const pal = (v) => p.evaluate((v) => { document.documentElement.setAttribute('data-phx-pal', v); try { localStorage.setItem('phx-pal', v); } catch (e) {} }, v);
  const theme = (v) => p.evaluate((v) => { state.theme = v; applyTheme(); }, v);
  const today = await p.evaluate(() => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); });
  await p.evaluate((k) => { state.sky = { shape: { d: k, v: 'reading' } }; PhxSkyDay.add('Misty', 'calm'); PhxSkyDay.add('Candlelight', 'cosy'); }, today);

  // ---------- the four looks ----------
  const looks = [
    { name: 'Sky by Day', pal: 'sky', theme: 'day', wear: 'sunny', hover: true },
    { name: 'Blush by Day', pal: 'blush', theme: 'day', wear: 'rainy' },
    { name: 'Sky by Night', pal: 'sky', theme: 'night', wear: 'night' },
    { name: 'Blush by Night', pal: 'blush', theme: 'night', wear: 'stormy', hover: true },
  ];
  for (const L of looks) {
    await pal(L.pal);
    await p.evaluate((w) => { PhxSkyDay.set(w); }, L.wear);
    await p.waitForTimeout(400);
    await theme(L.theme);
    await p.waitForTimeout(700);
    await p.click('#clockPill'); await p.waitForTimeout(800);
    ok(await p.evaluate((L) => PhxSkyDay.isOpen() && document.body.getAttribute('data-theme') === L.theme && document.documentElement.getAttribute('data-phx-pal') === L.pal, L),
      L.name + ': pressing the time opens the sky and the day');
    const w = await contrast(p); const low = Object.entries(w).filter(([k, v]) => v < 4.5);
    ok(low.length === 0 && Object.keys(w).length > 5, L.name + ': every word in the panel reads at least 4.5 to 1 (worst ' + Math.min(...Object.values(w)) + ')', JSON.stringify(low));
    const t = await tiles(p);
    const unread = t.filter(o => (o.b !== null && o.b < 4.5) || (o.small !== null && o.small < 4.5) || (o.sign !== null && o.sign < 3));
    const white = t.filter(o => o.sky !== 'none' && /rgba?\(25[0-5], 25[0-5], 25[0-5]/.test(o.face) && !/gradient/.test(o.face));
    const kinds = new Set(t.filter(o => o.sky !== 'none').map(o => o.face));
    ok(t.length >= 8 && unread.length === 0, L.name + ': every sky key reads (words at least 4.5 to 1, sign at least 3 to 1)', JSON.stringify(unread.slice(0, 3)));
    ok(white.length === 0 && kinds.size >= 7, L.name + ': each sky key wears its own colours, none plain white (' + kinds.size + ' faces)', JSON.stringify(white.slice(0, 3)));
    { const v = await violet(p); ok(v.length === 0, L.name + ': no violet anywhere in the panel or the time\'s sign', JSON.stringify(v)); }
    { const g = await p.evaluate(() => [...document.querySelectorAll('#phxSkyPop *, #phxSkyPop, #clockPill .psky-cg')].map((e) => String(e.className && e.className.baseVal !== undefined ? e.className.baseVal : e.className))
        .filter((c) => /(^|\s)(ph-keyfix|phx-acc-t|phx-acc-bg|phx-acc-bd|phx-lav)(\s|$)/.test(c)).slice(0, 6));
      ok(g.length === 0, L.name + ': Phaistos\'s colour guard leaves the panel\'s own colours alone', JSON.stringify(g)); }
    if (L.hover) await hover(p, L.name);
    await p.keyboard.press('Escape'); await p.waitForTimeout(400);
    ok(await p.evaluate(() => !PhxSkyDay.isOpen()), L.name + ': Escape closes it');
  }
  await pal('sky'); await theme('day'); await p.evaluate(() => { PhxSkyDay.set('sunny'); });

  // ---------- the welcome line, Clepsydra, and one press ----------
  await p.click('#clockPill'); await p.waitForTimeout(600);
  const greet = await p.evaluate(() => { const g = document.querySelector('#phxSkyPop .psky-greet'); return g ? g.textContent.replace(/\s+/g, ' ').trim() : ''; });
  console.log('the welcome line: ' + greet);
  ok(/studio|lamp/i.test(greet) && !/quiet room|Carpe Diem|Vesta/i.test(greet), 'the welcome line is Phaistos\'s own', greet);
  const clep = await p.evaluate(async () => { const k = document.getElementById('pskyClep'); if (!k) return 'no key';
    let pressed = 0; const f = document.getElementById('fabTimer'); if (!f) return 'no Clepsydra key';
    const h = () => { pressed++; }; f.addEventListener('click', h, true); k.click(); await new Promise(r => setTimeout(r, 700)); f.removeEventListener('click', h, true);
    return pressed ? 'open' + (PhxSkyDay.isOpen() ? ' (but the sky stays open)' : '') : 'not open'; });
  ok(clep === 'open', 'the Clepsydra key inside it opens Clepsydra, and the sky closes', clep);
  const once = await p.evaluate(async () => { try { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); } catch (e) {}
    const f = document.getElementById('fabTimer'); let pressed = 0; const h = () => { pressed++; };
    f.addEventListener('click', h, true); await new Promise(r => setTimeout(r, 500)); pressed = 0;
    document.getElementById('clockPill').click(); await new Promise(r => setTimeout(r, 600)); const open = PhxSkyDay.isOpen();
    document.getElementById('clockPill').dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true })); await new Promise(r => setTimeout(r, 400));
    f.removeEventListener('click', h, true); const c = document.getElementById('clockPill');
    return { open, clep: pressed, title: [c.title, c.getAttribute('data-tip'), c.getAttribute('aria-label')].filter(Boolean).join(' / ') }; });
  ok(once.open && once.clep === 0 && /sky and the day/.test(once.title), 'the time opens only the sky and the day, by pointer and by key', JSON.stringify(once));
  await p.evaluate(() => { try { PhxSkyDay.close(); } catch (e) {} });
  await p.waitForTimeout(400);

  // ---------- the panel's words, in each language ----------
  const collect = () => p.evaluate(async () => {
    if (!PhxSkyDay.isOpen()) document.getElementById('clockPill').click();
    await new Promise(r => setTimeout(r, 900));
    const pop = document.getElementById('phxSkyPop');
    pop.querySelectorAll('details').forEach(d => { d.open = true; });
    await new Promise(r => setTimeout(r, 500));
    const own = (n) => !!(n.closest && n.closest('[data-no-lang],[translate="no"]'));
    // the words as the screen shows them: the page's language helper answers its own code in English (nodeValue, textContent,
    // getAttribute), so the test reads through IngLang.native, which gives what is on screen
    const N = IngLang.native;
    const out = []; let i = 0;
    const w = document.createTreeWalker(pop, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const t = (N.text(n) || '').replace(/\s+/g, ' ').trim(); const el = n.parentElement;
      if (!t || !el || own(el) || !el.getClientRects().length) continue;
      out.push(['text', i++, t]);
    }
    pop.querySelectorAll('[title],[aria-label],[data-tip],[placeholder]').forEach((el) => {
      if (own(el)) return;
      for (const a of ['title', 'aria-label', 'data-tip', 'placeholder']) { const v = (N.attr(el, a) || '').replace(/\s+/g, ' ').trim(); if (v) out.push([a, i++, v]); }
    });
    const ge = pop.querySelector('.psky-greet'), greet = ge ? N.inner(ge) || '' : '';
    return { out, greet: greet.replace(/\s+/g, ' ').trim() };
  });
  const setLang = (c) => p.evaluate(async (c) => { PhxSkyDay.close(); await new Promise(r => setTimeout(r, 300)); IngLang.set(c);
    await new Promise(r => setTimeout(r, 900)); return IngLang.code(); }, c);
  await setLang('en');
  const en = await collect();
  const enSet = new Set(en.out.map(x => x[2]));
  console.log('English: ' + en.out.length + ' words and labels');
  ok(en.out.length > 40, 'the panel shows its words in English', String(en.out.length));
  ok(!/Carpe Diem|Ingenium|Vesta/i.test(en.out.map(x => x[2]).join(' ')), 'no line of the panel names Carpe Diem, Ingenium or Vesta');
  const langs = await p.evaluate(() => IngLang.langs().map(o => o.c));
  console.log('languages offered: ' + langs.join(', '));
  for (const c of langs) {
    if (c === 'en') continue;
    await setLang(c);
    const got = await collect();
    if (c === 'en-US') {
      const all = got.out.map(x => x[2]).join(' | ');
      const brit = (all.match(/\b(cosy|colour\w*|grey\w*|favourite\w*|centre\w*|realis\w*|organis\w*)\b/gi) || []);
      ok(brit.length === 0, 'English (US): the panel spells the American way (cozy, gray)', brit.join(', '));
      continue;
    }
    const allow = new Set([...SAME.all, ...(SAME[c] || [])]);
    const left = got.out.filter(x => enSet.has(x[2]) && /[A-Za-z]{3,}/.test(x[2]) && !allow.has(x[2]) && !/^[\d:.,\s°%]+$/.test(x[2]));
    ok(left.length === 0, c + ': every word of the panel is in the chosen language (' + got.out.length + ' read)', left.map(x => x[0] + ':' + x[2]).slice(0, 12).join(' | '));
    ok(got.greet && got.greet !== en.greet && !enSet.has(got.greet), c + ': the welcome line is in the chosen language: ' + got.greet, got.greet);
  }
  await setLang('en');

  // ---------- What is new, 3.98, in each language ----------
  const news = await p.evaluate(() => {
    const src = [...document.scripts].map(s => s.textContent).find(t => /var NEW=\[(?:\["(?:4\.01|4\.00|3\.99)", "(?:[^"\\]|\\.)*"\], ){1,8}\["3\.98", /.test(t)) || '';
    const m = src.match(/\["3\.98", ("(?:[^"\\]|\\.)*")/g) || [];
    return m.map(x => JSON.parse(x.replace(/^\["3\.98", /, '')));
  });
  ok(news.length === 2, 'What is new has two 3.98 lines', String(news.length));
  for (const c of langs.filter(c => c !== 'en')) {
    const tr = await p.evaluate(async ([c, lines]) => { IngLang.set(c); await new Promise(r => setTimeout(r, 500)); return lines.map(l => IngLang.t(l)); }, [c, news]);
    if (c === 'en-US') ok(/colors/.test(tr[0]) && !/colours/.test(tr[0]), 'English (US): What is new spells colors', tr[0].slice(0, 120));
    else ok(tr.every((t, i) => t && t !== news[i]), c + ': both 3.98 lines of What is new read in the chosen language', tr.map(t => t.slice(0, 60)).join(' | '));
  }
  await setLang('en');
  ok(errs.length === 0, 'no page error', errs.slice(0, 3).join(' | '));
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAIL the test stopped: ' + (e.stack || e).toString().slice(0, 600)); process.exit(1); });

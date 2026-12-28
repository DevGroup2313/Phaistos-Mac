// NO LICENCE IS GRANTED. See LICENCE.txt.
// Phaistos 3.94: English (US) beside English (UK) in the language list. The owner's words (28 December 2026): "British English and
// American English in every app's language chooser". English (UK) stays first and is still the language of a device set to English,
// of either kind, until a language is chosen, so Phaistos never changes by itself. In English (US) Phaistos's own words take American
// spelling (its word list ing-lang-en-US, made by phaistos394.py from the lines its seven word lists know), a date puts the month
// first, and a few words change ("period" for "full stop"). What a person writes, a model's reply, quotations and Phaistos's code
// keep their own words. Phaistos's own copy of this test, kept with its pass. Every person named here is invented.
//   node t_us394.js <phaistos.html url> [--shots <folder>]
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL = process.argv[2];
const SHOTS = process.argv.includes('--shots') ? process.argv[process.argv.indexOf('--shots') + 1] : null;
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
async function ready(p) {
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(1200);
}
async function enter(p) {
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(800);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(900);
  await p.evaluate(async () => { try { go('settings'); } catch (e) {} await new Promise(r => setTimeout(r, 900)); });
}
const setNight = (p, night) => p.evaluate((night) => { const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night && typeof toggleTheme === 'function') toggleTheme(); }, night);
// the contrast of a row's words against the panel behind them, read from the colours the page computes (the first solid colour
// found behind them); null when only a picture or a gradient is behind them (the screenshots are then read by eye)
const contrast = (p, sel) => p.evaluate((sel) => {
  const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s || ''); if (!m) return null; const v = m[1].split(',').map(Number); return { r: v[0], g: v[1], b: v[2], a: v.length > 3 ? v[3] : 1 }; };
  const lum = (c) => { const f = (x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b); };
  return [...document.querySelectorAll(sel)].filter((e) => e.offsetParent).map((e) => {
    const fg = rgb(getComputedStyle(e).color); let bg = null;
    for (let n = e; n && n.nodeType === 1; n = n.parentElement) { const c = rgb(getComputedStyle(n).backgroundColor); if (c && c.a > 0.85) { bg = c; break; } }
    if (!fg || !bg) return { t: e.textContent.trim().slice(0, 30), ratio: null };
    const a = lum(fg), b2 = lum(bg); return { t: e.textContent.trim().slice(0, 30), ratio: Math.round(((Math.max(a, b2) + 0.05) / (Math.min(a, b2) + 0.05)) * 10) / 10 };
  });
}, sel);
(async () => {
  const t0 = Date.now();
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US' });
  const p = await ctx.newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  p.on('dialog', d => d.dismiss().catch(() => {}));
  await ready(p);
  const app = await p.evaluate(() => IngLang.app() || '');
  ok(app === 'Phaistos', 'the app knows its own name', app);

  // the list: English (UK) first, then English (US), each named as the list names it
  const langs = await p.evaluate(() => IngLang.langs().map(o => ({ c: o.c, n: o.n, e: o.e, l: o.l, h: o.h })));
  ok(langs.length === 9 && langs[0].c === 'en' && langs[0].n === 'English (UK)' && langs[0].e === 'British English' && langs[0].l === 'en-GB'
    && langs[1].c === 'en-US' && langs[1].n === 'English (US)' && langs[1].e === 'American English' && langs[1].l === 'en-US',
    'the list offers English (UK) first, then English (US), among nine', JSON.stringify(langs.slice(0, 3)));
  // a device set to American English opens in English (UK) until a language is chosen: the app does not change by itself
  const d0 = await p.evaluate(() => ({ code: IngLang.code(), lang: IngLang.lang(), chosen: IngLang.chosen(), loc: IngLang.loc() }));
  ok(d0.code === 'en' && d0.lang === 'en' && d0.chosen === '' && d0.loc === 'en-GB', 'a device set to English (US) opens in English (UK) until a language is chosen', JSON.stringify(d0));

  // the page's own American English: the lines, sentences and patterns that change, and the dates
  const blk = await p.evaluate(() => {
    const e = document.getElementById('ing-lang-en-US'); if (!e) return null;
    const d = JSON.parse(e.textContent), Q = /\u201c[^\u201d]*\u201d|"[^"\n]*"|\{[^{}]*\}|https?:\/\/\S+/g, bad = [], same = [];
    for (const [k, v] of Object.entries(d.x || {})) {
      const a = k.match(Q) || [], c = v.match(Q) || [];
      if (a.join('\u0001') !== c.join('\u0001')) bad.push(k.slice(0, 90));
      if (k === v) same.push(k.slice(0, 60));
    }
    const pick = Object.entries(d.x || {}).filter(([k]) => k.length < 40 && !/[{}"\u201c]/.test(k) && /colour|grey|ise\b|centre|favourite/i.test(k)).slice(0, 4);
    return { us: d.us, x: Object.keys(d.x || {}).length, g: Object.keys(d.g || {}).length, p: (d.p || []).length, dates: d.dates && d.dates.forms && d.dates.forms.dmy,
      bad: bad.slice(0, 4), nbad: bad.length, nsame: same.length, same: same.slice(0, 3), pick };
  });
  ok(blk && blk.us === 1 && blk.x >= 100 && blk.dates === '{M} {D}, {Y}', 'the page carries American English: ' + (blk && (blk.x + ' lines, ' + blk.g + ' sentences, ' + blk.p + ' patterns')), JSON.stringify(blk));
  ok(blk && blk.nbad === 0, 'in every one of its lines, quotations, links and the places kept for names and numbers are left as they are written', JSON.stringify(blk && blk.bad));
  ok(blk && blk.nsame === 0, 'it holds only lines that change', JSON.stringify(blk && blk.same));
  ok(blk && blk.pick.length >= 3, 'some short lines to watch on screen: ' + JSON.stringify(blk && blk.pick), JSON.stringify(blk && blk.pick));

  await enter(p);
  // what the test watches: a few of the app's own lines, the person's own words, a line the app does not know, dates and times
  await p.evaluate((pick) => {
    const box = document.createElement('div'); box.id = 't899box'; box.style.cssText = 'position:fixed;left:8px;bottom:8px;z-index:5;background:#fff;color:#000;font:13px sans-serif;padding:4px';
    const add = (id, text, cls, attr) => { const d = document.createElement('div'); d.id = id; if (cls) d.className = cls; if (attr) d.setAttribute(attr, ''); d.textContent = text; box.appendChild(d); };
    pick.forEach(([k], i) => add('t899k' + i, k));
    add('t899me', pick[0][0], 'msg me'); add('t899note', pick[0][0], 'sticky-body'); add('t899user', pick[0][0], '', 'data-user-text');
    add('t899new', 'Our favourite colour is grey, the test said.');
    add('t899d1', '28 December 2026'); add('t899d2', 'Monday, 28 December'); add('t899d3', '28 Dec 2026'); add('t899d4', 'December 2026');
    add('t899n1', '28/12/2026, 19:05:33'); add('t899n2', '05/12/2026'); add('t899n3', '10/11/2026'); add('t899n4', '12/5/2026'); add('t899t', '19:05');
    document.body.appendChild(box);
  }, blk.pick);
  await p.waitForTimeout(400);
  const read = () => p.evaluate(() => { const o = {}; document.querySelectorAll('#t899box > div').forEach((d) => { o[d.id] = IngLang.native.text(d); }); return o; });
  const before = await read();
  ok(blk.pick.every(([k], i) => before['t899k' + i] === k), 'in English (UK) the lines read as written', JSON.stringify(before));

  // English (US) is chosen as a person would: the language key on the top bar, then its row in the panel
  const choose = async (c) => {
    let how = 'key';
    try { await p.click('#ingLangKey', { timeout: 4000 }); await p.waitForTimeout(450); await p.click('#ingLangPop .ing-lp-row[data-lang="' + c + '"]', { timeout: 4000 }); }
    catch (e) { how = 'set'; await p.evaluate((c) => { try { IngLangKey.close(); } catch (e) {} IngLang.set(c); }, c); }
    await p.waitForTimeout(1500); return how;
  };
  const tc = Date.now();
  const how = await choose('en-US');
  const took = Date.now() - tc - 1500;
  ok(how === 'key', 'English (US) is chosen with the language key on the top bar and its panel', how);
  const s1 = await p.evaluate(() => ({ code: IngLang.code(), lang: IngLang.lang(), loc: IngLang.loc(), html: document.documentElement.lang, chosen: IngLang.chosen(),
    label: (document.getElementById('ingLangKey') || {}).getAttribute ? document.getElementById('ingLangKey').getAttribute('aria-label') : null }));
  ok(s1.code === 'en-US' && s1.lang === 'en' && s1.loc === 'en-US' && s1.html === 'en-US' && s1.chosen === 'en-US',
    'in English (US) the app says which English it speaks (en-US), and every part that asks for the language still hears English', JSON.stringify(s1));
  ok(s1.label === 'Language: English (US)', 'the language key says English (US)', s1.label);
  const after = await read();
  ok(blk.pick.every(([k, v], i) => after['t899k' + i] === v), 'the app\'s own lines take American spelling: ' + blk.pick.map(([k, v]) => k + ' → ' + v).join('; '), JSON.stringify(after));
  ok(after.t899me === blk.pick[0][0] && after.t899note === blk.pick[0][0] && after.t899user === blk.pick[0][0], 'what the person wrote keeps its own spelling (a message, a note, a field of theirs)', JSON.stringify([after.t899me, after.t899note, after.t899user]));
  ok(after.t899new === 'Our favourite colour is grey, the test said.', 'a line the app does not know is left as it is written', after.t899new);
  ok(after.t899d1 === 'December 28, 2026' && after.t899d2 === 'Monday, December 28' && after.t899d3 === 'Dec 28, 2026' && after.t899d4 === 'December 2026',
    'dates put the month first: December 28, 2026; Monday, December 28; Dec 28, 2026', JSON.stringify([after.t899d1, after.t899d2, after.t899d3, after.t899d4]));
  ok(after.t899n1 === '12/28/2026, 7:05:33 PM' && after.t899n2 === '12/5/2026', 'a date in figures that is surely British is written the American way (12/28/2026, 7:05:33 PM)', JSON.stringify([after.t899n1, after.t899n2]));
  ok(after.t899n3 === '10/11/2026' && after.t899n4 === '12/5/2026' && after.t899t === '19:05', 'a date in figures that could be read either way, and a time on its own, are left as written', JSON.stringify([after.t899n3, after.t899n4, after.t899t]));
  const code = await p.evaluate(() => document.getElementById('t899k0').textContent);
  ok(code === blk.pick[0][0], 'the app\'s code still reads the English it wrote (so nothing that compares words breaks)', code);
  // every line of the app that American English knows, wherever it stands in the page (shown, or kept until its panel or card is
  // opened), reads in American spelling
  const onPage = await p.evaluate(() => {
    const d = JSON.parse(document.getElementById('ing-lang-en-US').textContent).x, seen = [], wrong = [];
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    for (let n = w.nextNode(); n; n = w.nextNode()) {
      const el = n.parentElement; if (!el || el.closest('script,style,#t899box,[translate="no"],.notranslate,[contenteditable]')) continue;
      const en = (IngLang.en(n) || '').trim(); if (!en || !(en in d)) continue;
      seen.push(en.slice(0, 40)); const shown = IngLang.native.text(n).trim();
      if (shown !== d[en]) wrong.push(en.slice(0, 50) + ' → ' + shown.slice(0, 50));
    }
    return { n: seen.length, seen: seen.slice(0, 4), wrong: wrong.slice(0, 6), nw: wrong.length };
  });
  ok(onPage.n >= 20 && onPage.nw === 0, 'every line in the page that American English knows reads in it (' + onPage.n + ' found, shown or kept for a panel: ' + onPage.seen.join(' | ') + ')', JSON.stringify(onPage.wrong));
  console.log('INFO the change to English (US) took about ' + Math.max(0, took) + ' ms after the press');

  // the panel, by Day and by Night: nine rows in one column, English (US) ticked with its own flag, every name readable
  for (const night of [false, true]) {
    await setNight(p, night); await p.waitForTimeout(700);
    await p.click('#ingLangKey'); await p.waitForTimeout(700);
    const pn = await p.evaluate(() => {
      const pop = document.getElementById('ingLangPop'), g = pop && pop.querySelector('.ing-lp-grid');
      const rs = [...document.querySelectorAll('#ingLangPop .ing-lp-row')];
      const us = rs.find((r) => r.getAttribute('data-lang') === 'en-US'), img = us && us.querySelector('img');
      const pr = pop ? pop.getBoundingClientRect() : null, last = rs[rs.length - 1], lr = last ? last.getBoundingClientRect() : null;
      return { n: rs.length, sel: rs.filter((r) => r.getAttribute('aria-selected') === 'true').map((r) => r.getAttribute('data-lang')), cols: g ? g.style.getPropertyValue('--cols') : null,
        flag: !!(img && /B22234/i.test(decodeURIComponent(img.src))), uk: !!(rs[0] && rs[0].querySelector('img')),
        names: rs.map((r) => IngLang.native.text(r.querySelector('.ing-lp-n')) + '/' + IngLang.native.text(r.querySelector('.ing-lp-e'))).slice(0, 3),
        fits: !!(pr && lr && lr.bottom <= Math.max(pr.bottom, innerHeight) + 1), theme: document.body.getAttribute('data-theme') };
    });
    const look = night ? 'by Night' : 'by Day';
    ok(pn.n === 9 && pn.sel.join() === 'en-US' && pn.cols === '1', look + ': the panel shows nine rows in one column, with English (US) ticked', JSON.stringify(pn));
    ok(pn.flag && pn.uk, look + ': English (US) has the flag of the United States, English (UK) keeps the flag of the United Kingdom', JSON.stringify(pn));
    // the row of the language in use needs no second name (its name is already in it), as the panel has it for every language
    ok(pn.names[0] === 'English (UK)/British English' && pn.names[1] === 'English (US)/' && pn.names[2] === 'Français/French', look + ': English (UK) is named with its second name below; English (US), the one in use, needs none', JSON.stringify(pn.names));
    const cr = await contrast(p, '#ingLangPop .ing-lp-n, #ingLangPop .ing-lp-e, #ingLangPop .ing-lp-title');
    const low = cr.filter((x) => x.ratio != null && x.ratio < 4.5);
    ok(low.length === 0, look + ': every word in the panel is readable (contrast at least 4.5 to 1 where a solid colour is behind it; ' + cr.filter((x) => x.ratio != null).length + ' of ' + cr.length + ' measured)', JSON.stringify(low));
    if (SHOTS) await p.screenshot({ path: SHOTS + '/t_us394_panel_' + (night ? 'night' : 'day') + '.png' });
    await p.evaluate(() => { try { IngLangKey.close(); } catch (e) {} }); await p.waitForTimeout(300);
  }
  await setNight(p, false);

  // the choice is kept: after the app opens again it is still in English (US)
  await ready(p);
  const s2 = await p.evaluate(() => ({ code: IngLang.code(), html: document.documentElement.lang }));
  ok(s2.code === 'en-US' && s2.html === 'en-US', 'after the app opens again it is still in English (US)', JSON.stringify(s2));
  await enter(p);
  await p.evaluate((pick) => { const box = document.createElement('div'); box.id = 't899box'; pick.forEach(([k], i) => { const d = document.createElement('div'); d.id = 't899k' + i; d.textContent = k; box.appendChild(d); }); document.body.appendChild(box); }, blk.pick);
  await p.waitForTimeout(400);
  // and English (UK) chosen again brings every line back as written
  const how2 = await choose('en');
  const back = await read();
  const s3 = await p.evaluate(() => ({ code: IngLang.code(), html: document.documentElement.lang, loc: IngLang.loc() }));
  ok(how2 === 'key' && s3.code === 'en' && s3.loc === 'en-GB' && blk.pick.every(([k], i) => back['t899k' + i] === k), 'English (UK) chosen again brings every line back as written', JSON.stringify({ s3, back }));
  const pn2 = await p.evaluate(async () => { document.getElementById('ingLangKey').click(); await new Promise(r => setTimeout(r, 700));
    const rs = [...document.querySelectorAll('#ingLangPop .ing-lp-row')];
    const out = rs.slice(0, 2).map((r) => IngLang.native.text(r.querySelector('.ing-lp-n')) + '/' + IngLang.native.text(r.querySelector('.ing-lp-e')) + (r.getAttribute('aria-selected') === 'true' ? '*' : ''));
    try { IngLangKey.close(); } catch (e) {} return out; });
  ok(pn2[0] === 'English (UK)/*' && pn2[1] === 'English (US)/American English', 'in English (UK), English (US) is named with its second name below, and English (UK) is ticked', JSON.stringify(pn2));
  await p.evaluate(() => IngLang.set('fr')); await p.waitForTimeout(900);
  const pn3 = await p.evaluate(async () => { document.getElementById('ingLangKey').click(); await new Promise(r => setTimeout(r, 700));
    const rs = [...document.querySelectorAll('#ingLangPop .ing-lp-row')];
    const out = rs.slice(0, 2).map((r) => IngLang.native.text(r.querySelector('.ing-lp-e')));
    try { IngLangKey.close(); } catch (e) {} return out; });
  ok(pn3[0] === 'Anglais britannique' && pn3[1] === 'Anglais américain', 'in French, the two Englishes are named in French below their names', JSON.stringify(pn3));
  await p.evaluate(() => IngLang.set('en')); await p.waitForTimeout(600);

  // a small screen: the nine rows still fit, or the panel scrolls to the last
  const ph = await b.newContext({ viewport: { width: 390, height: 700 }, locale: 'en-US', isMobile: true, hasTouch: true });
  const q = await ph.newPage(); q.on('pageerror', e => errs.push('phone: ' + e.message.slice(0, 300)));
  await ready(q); await enter(q);
  const ph1 = await q.evaluate(async () => {
    const k = document.getElementById('ingLangKey'); if (!k) return null; k.click(); await new Promise(r => setTimeout(r, 700));
    const pop = document.getElementById('ingLangPop'), rs = [...document.querySelectorAll('#ingLangPop .ing-lp-row')], last = rs[rs.length - 1];
    if (!pop || !last) return { n: rs.length };
    last.scrollIntoView({ block: 'nearest' }); await new Promise(r => setTimeout(r, 200));
    const lr = last.getBoundingClientRect(), pr = pop.getBoundingClientRect();
    return { n: rs.length, lastSeen: lr.bottom <= innerHeight + 1 && lr.top >= 0, inPanel: lr.bottom <= pr.bottom + 1, h: Math.round(pr.height), vh: innerHeight };
  });
  ok(ph1 && ph1.n === 9 && ph1.lastSeen && ph1.inPanel, 'on a small screen the last of the nine rows can be reached inside the panel', JSON.stringify(ph1));
  if (SHOTS) await q.screenshot({ path: SHOTS + '/t_us394_panel_phone.png' });
  await ph.close();

  ok(errs.length === 0, 'no errors on the page', errs.slice(0, 4).join(' | '));
  console.log('INFO the test took ' + Math.round((Date.now() - t0) / 1000) + ' s');
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAIL the test stopped: ' + (e && e.stack || e)); process.exit(1); });

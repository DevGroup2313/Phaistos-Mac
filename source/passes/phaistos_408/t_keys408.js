// Phaistos 4.08: the chosen tab, the conversation's title and the memory gauge rise under the pointer (the owner's choice B).
// A real pointer moves over each key, rests on it and presses it, in Sky, Blush and Peach, by Day and by Night. Each value is
// checked against the approved preview's own values (expected.json, made from the preview), and against Phaistos's unchosen
// tabs, which B follows. At rest each key must stay exactly as it was: the same page is measured with the 4.08 style turned off.
// Also: Minimal motion, a device that asks for less motion, Flat depth, a touch screen, renaming, the gauge's Context card, the
// chosen tab on every page that has tabs, and the contrast of the words.
// usage: node t_keys408.js <page url> <expected.json> <out dir>
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const fs = require('fs'), path = require('path');
const [url, expPath, outDir] = process.argv.slice(2);
const EXP = JSON.parse(fs.readFileSync(expPath, 'utf8'));
fs.mkdirSync(outDir, { recursive: true });
let pass = 0, fail = 0; const fails = [];
const ok = (cond, what) => { if (cond) pass++; else { fail++; fails.push(what); console.log('  FAIL ' + what); } };
const PROPS = ['box-shadow', 'background-image', 'background-color', 'border-top-color', 'border-top-width', 'color', 'transform',
  'padding-top', 'padding-left', 'width', 'height', 'font-weight'];
const UP2 = 'matrix(1, 0, 0, 1, 0, -2)', DOWN1 = 'matrix(1, 0, 0, 1, 0, 1)';
const PAGES = ['models', 'blend', 'settings', 'guide', 'memoria', 'folders', 'focus', 'instrumenta', 'build', 'custodia', 'browser', 'notes', 'home', 'chat'];

async function open(b, pal, night, extra) {
  const ctx = await b.newContext(Object.assign({ viewport: { width: 1440, height: 900 } }, extra || {}));
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(url, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 100 }); await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} }); await p.waitForTimeout(1000);
  await p.evaluate(() => { const c = document.getElementById('tgTick'); if (c && !c.checked) c.click(); const a = document.getElementById('tgAgree'); if (a) a.click(); }); await p.waitForTimeout(1000);
  await p.evaluate(([pal, night]) => { try { localStorage.setItem('phx-pal', pal); } catch (e) {} document.documentElement.setAttribute('data-phx-pal', pal);
    const isN = document.body.getAttribute('data-theme') === 'night'; if (isN !== night) { try { toggleTheme(); } catch (e) {} } }, [pal, night]);
  await p.waitForTimeout(1200);
  return { ctx, p, errs };
}
// the computed form of a value, read from a plain element given that value
const norm = (p, prop, v) => p.evaluate(([prop, v]) => { const d = document.createElement('div'); d.style.setProperty(prop, v); document.body.appendChild(d);
  const r = getComputedStyle(d).getPropertyValue(prop); d.remove(); return r; }, [prop, v]);
const comp1 = (p, sel) => p.evaluate(([sel, PROPS]) => { const e = document.querySelector(sel); if (!e) return null; const cs = getComputedStyle(e); const o = {};
  for (const k of PROPS) o[k] = cs.getPropertyValue(k); const r = e.getBoundingClientRect(); o.rect = [Math.round(r.width * 10) / 10, Math.round(r.height * 10) / 10];
  o.pos = [Math.round(r.left * 10) / 10, Math.round(r.top * 10) / 10];
  const tw = document.createTreeWalker(e, NodeFilter.SHOW_TEXT, { acceptNode: n => n.nodeValue.trim() ? 1 : 3 }); const tn = tw.nextNode();
  if (tn) { const rg = document.createRange(); rg.selectNodeContents(tn); const tr = rg.getBoundingClientRect(); o.textLeft = Math.round(tr.left * 10) / 10; o.textTop = Math.round(tr.top * 10) / 10; }
  return o; }, [sel, PROPS]);
// the value once it has settled: two reads 120 ms apart that agree (a busy machine can hold back a transition), at most 4 seconds
async function comp(p, sel) { let a = await comp1(p, sel); for (let i = 0; i < 33; i++) { await p.waitForTimeout(120); const b = await comp1(p, sel); if (JSON.stringify(a) === JSON.stringify(b)) return b; a = b; } return a; }
const sheet = (p, on) => p.evaluate((on) => { const s = document.getElementById('phx-408-keys'); if (s && s.sheet) s.sheet.disabled = !on; return !!s; }, on);
const mark = (p, fnSrc) => p.evaluate(new Function('const old=document.querySelectorAll("[data-t408]");old.forEach(e=>e.removeAttribute("data-t408"));' + fnSrc));
const vis = 'e && e.offsetParent !== null && e.getBoundingClientRect().height > 0 && e.getBoundingClientRect().top >= 0 && e.getBoundingClientRect().bottom <= innerHeight';
async function centre(p, sel) { const r = await p.evaluate((sel) => { const e = document.querySelector(sel); const b = e.getBoundingClientRect(); return [b.left + b.width / 2, b.top + b.height / 2]; }, sel); return r; }
async function away(p) { await p.mouse.move(2, 890); await p.waitForTimeout(350); }
// rest (with and without the 4.08 style), hover, press: the computed values, by a real pointer
async function states(p, sel, opts) {
  opts = opts || {};
  await away(p);
  await sheet(p, false); await p.waitForTimeout(250); const rest0 = await comp(p, sel);
  await sheet(p, true); await p.waitForTimeout(250); const rest = await comp(p, sel);
  const [x, y] = await centre(p, sel);
  await p.mouse.move(x, y, { steps: 3 }); await p.waitForTimeout(450); const hover = await comp(p, sel);
  let press = null;
  if (!opts.noPress) { await p.mouse.down(); await p.waitForTimeout(220); press = await comp(p, sel);
    if (opts.keepDown) return { rest0, rest, hover, press };
    await p.mouse.up(); await p.waitForTimeout(300); }
  return { rest0, rest, hover, press };
}
const same = (a, b, keys) => keys.every(k => a[k] === b[k] || (k === 'border-top-color' && a['border-top-width'] === '0px' && b[k] === 'rgba(0, 0, 0, 0)'));
const RESTKEYS = ['box-shadow', 'background-image', 'background-color', 'border-top-color', 'color', 'transform', 'font-weight'];
const lum = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const v = m[1].split(',').map(Number).slice(0, 3).map(x => x / 255).map(x => x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4)); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
const contrast = (a, b) => { const la = lum(a), lb = lum(b); if (la == null || lb == null) return null; return Math.round(((Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05)) * 100) / 100; };
const firstStop = (bg) => { const m = bg.match(/rgba?\([^)]+\)/); return m ? m[0] : null; };

(async () => {
  const b = await pw.chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  const report = {};
  const LOOKS = [['sky', false], ['blush', false], ['peach', false], ['sky', true], ['blush', true], ['peach', true]];
  for (const [pal, night] of LOOKS) {
    const look = pal + (night ? '.night' : '.day'); const R = report[look] = {};
    console.log('== ' + look);
    const { ctx, p, errs } = await open(b, pal, night);
    R.theme = await p.evaluate(() => document.body.getAttribute('data-theme') + ' ' + document.documentElement.getAttribute('data-phx-pal'));
    ok(R.theme === (night ? 'night ' : 'day ') + pal, look + ': the look is set (' + R.theme + ')');
    const E = EXP[look] || EXP[(night ? 'sky' : 'sky') + (night ? '.night' : '.day')];
    const exact = !!EXP[look];
    // 1. Mentes: an unchosen tab (unchanged) and the chosen tab
    await p.evaluate(() => { try { go('models'); } catch (e) {} }); await p.waitForTimeout(1800);
    const hasOff = await mark(p, `const t=[...document.querySelectorAll('#page-models .rm-tab')].filter(e=>${vis}&&e.getAttribute('aria-selected')!=='true');if(!t[0])return false;t[0].setAttribute('data-t408','off');return true;`);
    ok(hasOff, look + ': Mentes has an unchosen tab');
    const off = await states(p, '[data-t408="off"]', { noPress: true });
    ok(same(off.rest0, off.rest, RESTKEYS) && same(off.hover, await (async () => { await away(p); await sheet(p, false); const [x, y] = await centre(p, '[data-t408="off"]'); await p.mouse.move(x, y, { steps: 3 }); await p.waitForTimeout(450); const h = await comp(p, '[data-t408="off"]'); await sheet(p, true); return h; })(), RESTKEYS),
      look + ': the unchosen tabs are as they were, at rest and under the pointer');
    R.off = { rest: off.rest, hover: off.hover };
    if (exact) {
      ok(off.rest['background-image'] === await norm(p, 'background-image', E['off-face']), look + ': the unchosen tab\'s face is the preview\'s (' + off.rest['background-image'] + ')');
      ok(off.hover['box-shadow'] === await norm(p, 'box-shadow', E['off-hov']), look + ': the unchosen tab\'s raised shadow is the preview\'s');
    }
    const hasOn = await mark(p, `const t=[...document.querySelectorAll('#page-models .rm-tab')].filter(e=>${vis}&&e.getAttribute('aria-selected')==='true');if(!t[0])return false;t[0].setAttribute('data-t408','on');return true;`);
    ok(hasOn, look + ': Mentes has a chosen tab');
    const on = await states(p, '[data-t408="on"]');
    R.on = on;
    ok(same(on.rest0, on.rest, RESTKEYS.concat(['padding-top', 'padding-left', 'border-top-width'])) && on.rest0.rect.join() === on.rest.rect.join(), look + ': the chosen tab at rest is as it was');
    ok(on.rest.transform === 'none', look + ': the chosen tab is calm at rest');
    ok(on.hover.transform === UP2, look + ': the chosen tab rises 2 pixels under the pointer (' + on.hover.transform + ')');
    ok(on.press.transform === DOWN1, look + ': the chosen tab seats 1 pixel when pressed (' + on.press.transform + ')');
    ok(on.hover['background-image'] === on.rest['background-image'] && on.hover.color === on.rest.color && on.hover['border-top-color'] === on.rest['border-top-color'], look + ': the chosen tab keeps its own face, ink and edge under the pointer');
    const ul = on.rest.color;
    const expOnB = exact ? E['on-b'] : null, expOnSeat = exact ? E['on-seat'] : null;
    if (exact) {
      ok(on.rest['box-shadow'] === await norm(p, 'box-shadow', E['on-rest']), look + ': the chosen tab\'s rest shadow is the preview\'s rest');
      ok(on.hover['box-shadow'] === await norm(p, 'box-shadow', expOnB), look + ': the chosen tab\'s raised shadow is the preview\'s B');
      ok(on.press['box-shadow'] === await norm(p, 'box-shadow', expOnSeat), look + ': the chosen tab\'s seated shadow is the preview\'s');
    } else {
      const sky = EXP[night ? 'sky.night' : 'sky.day'];
      const skyUl = night ? 'rgb(211,165,67)' : 'rgb(47,106,156)';
      ok(on.hover['box-shadow'] === await norm(p, 'box-shadow', sky['on-b'].replace(skyUl, ul)), look + ': the chosen tab\'s raised shadow is B, with this palette\'s underline');
      ok(on.press['box-shadow'] === await norm(p, 'box-shadow', sky['on-seat'].replace(skyUl, ul)), look + ': the chosen tab\'s seated shadow is B, with this palette\'s underline');
    }
    R.onHoverShadow = on.hover['box-shadow'];
    // Minimal motion and Flat depth on the chosen tab
    await p.evaluate(() => { window.__m408 = document.body.getAttribute('data-motion'); document.body.setAttribute('data-motion', 'minimal'); });
    const onMin = await states(p, '[data-t408="on"]');
    ok(onMin.hover.transform === 'none' && onMin.press.transform === 'none' && onMin.hover['box-shadow'] === on.hover['box-shadow'], look + ': Minimal motion keeps the chosen tab\'s shadow and drops its movement');
    await p.evaluate(() => { document.body.setAttribute('data-motion', window.__m408 || 'full'); window.__d408 = document.body.getAttribute('data-depth'); document.body.setAttribute('data-depth', 'flat'); });
    const onFlat = await states(p, '[data-t408="on"]');
    ok(onFlat.hover.transform === UP2 && onFlat.hover['box-shadow'] === onFlat.rest['box-shadow'], look + ': Flat depth: the chosen tab rises with its flat rest shadow');
    await p.evaluate(() => { if (window.__d408) document.body.setAttribute('data-depth', window.__d408); else document.body.removeAttribute('data-depth'); });
    // a picture of the chosen tab under the pointer, for my own check
    { const [x, y] = await centre(p, '[data-t408="on"]'); await p.mouse.move(x, y, { steps: 3 }); await p.waitForTimeout(450);
      const r = await p.evaluate(() => { const e = document.querySelector('[data-t408="on"]'); const b = e.parentElement.getBoundingClientRect(); return { x: Math.max(0, b.left - 12), y: Math.max(0, b.top - 14), width: Math.min(900, b.width + 24), height: b.height + 34 }; });
      await p.screenshot({ path: path.join(outDir, look + '_tabs.png'), clip: r }); await away(p); }
    // 2. Chat: the conversation's title and the memory gauge
    await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await p.waitForTimeout(1800);
    const hasT = await p.evaluate(new Function(`const e=document.getElementById('ccTitle');return !!(${vis});`));
    ok(hasT, look + ': the conversation\'s title is shown');
    const t = await states(p, '#ccTitle', { keepDown: true });
    R.title = t;
    ok(same(t.rest0, t.rest, RESTKEYS) && t.rest0.pos.join() === t.rest.pos.join() && t.rest0.rect[1] === t.rest.rect[1] && t.rest0.textLeft === t.rest.textLeft && t.rest0.textTop === t.rest.textTop,
      look + ': the title at rest is as it was, its words in the same place (' + t.rest.textLeft + ',' + t.rest.textTop + ')');
    ok(t.rest.rect[0] <= t.rest0.rect[0] && t.rest.rect[0] < 400, look + ': the title\'s plate hugs its words, as in the preview (' + t.rest0.rect[0] + ' wide before, ' + t.rest.rect[0] + ' now)');
    ok(t.hover.transform === UP2 && t.press.transform === DOWN1, look + ': the title rises 2 pixels and seats 1 pixel when pressed');
    ok(t.hover['background-image'] === off.rest['background-image'], look + ': the title\'s plate is an unchosen tab\'s face');
    ok(t.hover['border-top-color'] === off.rest['border-top-color'], look + ': the title\'s plate has an unchosen tab\'s edge');
    ok(t.hover['box-shadow'] === off.hover['box-shadow'], look + ': the title\'s plate has an unchosen tab\'s raised shadow');
    if (exact) ok(t.press['box-shadow'] === await norm(p, 'box-shadow', E['off-seat']), look + ': the title\'s seated shadow is the preview\'s');
    ok(t.hover.color === t.rest.color, look + ': the title keeps its ink');
    R.titleContrast = contrast(t.hover.color, firstStop(t.hover['background-image']) || '');
    ok(R.titleContrast >= 4.5, look + ': the title is readable on its plate (' + R.titleContrast + ' to 1)');
    await p.mouse.up(); await p.waitForTimeout(900);
    const renamed = await p.evaluate(async () => { const box = document.querySelector('.ing-ask'); if (!box) return 'no card';
      const inp = box.querySelector('input'); inp.value = 'A test name 408'; inp.dispatchEvent(new Event('input', { bubbles: true }));
      const keys = [...box.querySelectorAll('.ing-ask-keys button')]; const yes = keys.find(k => /Rename/i.test(k.textContent)) || keys[keys.length - 1]; yes.click();
      await new Promise(r => setTimeout(r, 700)); return (document.getElementById('ccTitle') || {}).textContent; });
    ok(renamed === 'A test name 408', look + ': pressing the title still renames the conversation (' + renamed + ')');
    const barKeys = async () => { await away(p); const r = {}; await sheet(p, false); await p.waitForTimeout(250);
      r.off = await p.evaluate(() => [...document.querySelectorAll('#page-chat .chat-top > *')].filter(e => e.id !== 'ccTitle' && e.offsetParent && !(e.tagName === 'SPAN' && !e.textContent.trim())).map(e => (e.id || e.tagName) + '@' + Math.round(e.getBoundingClientRect().left) + ',' + Math.round(e.getBoundingClientRect().top)).join(' '));
      await sheet(p, true); await p.waitForTimeout(250);
      r.on = await p.evaluate(() => [...document.querySelectorAll('#page-chat .chat-top > *')].filter(e => e.id !== 'ccTitle' && e.offsetParent && !(e.tagName === 'SPAN' && !e.textContent.trim())).map(e => (e.id || e.tagName) + '@' + Math.round(e.getBoundingClientRect().left) + ',' + Math.round(e.getBoundingClientRect().top)).join(' '));
      return r; };
    { const k = await barKeys(); ok(k.off === k.on && /chatCtlBtn/.test(k.on), look + ': every other key in the bar stays where it was (' + k.on + ')'); }
    if (look === 'sky.day') {
      const long = 'A much longer conversation name that keeps going well past the room the bar has for it, to see where it stops 408';
      await p.evaluate((long) => { const t = document.getElementById('ccTitle'); t.click(); }, long); await p.waitForTimeout(700);
      await p.evaluate(async (long) => { const box = document.querySelector('.ing-ask'); const inp = box.querySelector('input'); inp.value = long; inp.dispatchEvent(new Event('input', { bubbles: true }));
        const keys = [...box.querySelectorAll('.ing-ask-keys button')]; (keys.find(k => /Rename/i.test(k.textContent)) || keys[keys.length - 1]).click(); await new Promise(r => setTimeout(r, 700)); }, long);
      const k = await barKeys(); const fits = await p.evaluate(() => { const t = document.getElementById('ccTitle'); const top = t.parentElement; return top.scrollWidth <= top.clientWidth + 1 && t.getBoundingClientRect().right <= document.getElementById('chatCtlBtn').getBoundingClientRect().left; });
      ok(k.off === k.on && fits, look + ': a long title stops before the other keys, which stay where they were');
      await p.evaluate(async () => { document.getElementById('ccTitle').click(); await new Promise(r => setTimeout(r, 600)); const box = document.querySelector('.ing-ask'); const inp = box.querySelector('input'); inp.value = 'A test name 408'; inp.dispatchEvent(new Event('input', { bubbles: true }));
        const keys = [...box.querySelectorAll('.ing-ask-keys button')]; (keys.find(k => /Rename/i.test(k.textContent)) || keys[keys.length - 1]).click(); await new Promise(r => setTimeout(r, 700)); });
    }
    const hasP = await p.evaluate(new Function(`const e=document.getElementById('ingMemPill');return !!(${vis});`));
    ok(hasP, look + ': the memory gauge is shown');
    if (hasP) {
      const g = await states(p, '#ingMemPill', { keepDown: true });
      R.pill = g;
      ok(same(g.rest0, g.rest, RESTKEYS) && g.rest0.rect.join() === g.rest.rect.join(), look + ': the gauge at rest is as it was');
      ok(g.hover.transform === UP2 && g.press.transform === DOWN1, look + ': the gauge rises 2 pixels and seats 1 pixel when pressed');
      ok(g.hover['background-image'] === off.rest['background-image'], look + ': the gauge rises on an unchosen tab\'s face');
      if (exact) {
        ok(g.hover['box-shadow'] === await norm(p, 'box-shadow', E['pi-b']), look + ': the gauge\'s raised shadow is the preview\'s B');
        ok(g.press['box-shadow'] === await norm(p, 'box-shadow', E['pi-seat']), look + ': the gauge\'s seated shadow is the preview\'s');
        R.pillInkPreview = E['pi-ink-hi'];
      }
      ok(g.hover.color === off.hover.color, look + ': the gauge\'s words take the deeper ink an unchosen tab takes under the pointer, as in the preview (' + g.hover.color + ')');
      R.pillContrast = [contrast(g.rest.color, g.rest['background-color']), contrast(g.hover.color, firstStop(g.hover['background-image']) || '')];
      ok(R.pillContrast[1] >= 4.5 && R.pillContrast[1] >= R.pillContrast[0], look + ': the gauge\'s words stay readable, and read better under the pointer (' + R.pillContrast.join(' then ') + ' to 1)');
      await p.mouse.up(); await p.waitForTimeout(900);
      const cx = await p.evaluate(() => { const c = document.getElementById('cmpPop'); return c ? (c.hidden ? 'hidden' : 'open') : 'none'; });
      ok(cx === 'open', look + ': pressing the gauge still opens its Context card (' + cx + ')');
      await p.keyboard.press('Escape'); await p.waitForTimeout(400);
      ok(await p.evaluate(() => { const c = document.getElementById('cmpPop'); return !c || c.hidden; }), look + ': the Context card closes again');
      // Minimal motion and Flat depth on the title and the gauge
      await p.evaluate(() => { document.body.setAttribute('data-motion', 'minimal'); });
      const tMin = await states(p, '#ccTitle', { noPress: true }), gMin = await states(p, '#ingMemPill', { noPress: true });
      ok(tMin.hover.transform === 'none' && gMin.hover.transform === 'none' && tMin.hover['box-shadow'] === t.hover['box-shadow'] && gMin.hover['box-shadow'] === g.hover['box-shadow'], look + ': Minimal motion keeps the title\'s and gauge\'s shadows and drops their movement');
      await p.evaluate(() => { document.body.setAttribute('data-motion', window.__m408 || 'full'); document.body.setAttribute('data-depth', 'flat'); });
      await p.evaluate(() => { try { go('models'); } catch (e) {} }); await p.waitForTimeout(1200);
      await mark(p, `const t=[...document.querySelectorAll('#page-models .rm-tab')].filter(e=>${vis}&&e.getAttribute('aria-selected')!=='true');if(!t[0])return false;t[0].setAttribute('data-t408','off');return true;`);
      const offFlat = await states(p, '[data-t408="off"]', { noPress: true });
      await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await p.waitForTimeout(1200);
      const tFlat = await states(p, '#ccTitle', { noPress: true }), gFlat = await states(p, '#ingMemPill', { noPress: true });
      ok(tFlat.hover['box-shadow'] === offFlat.hover['box-shadow'] && gFlat.hover['box-shadow'] === offFlat.hover['box-shadow'], look + ': Flat depth: the title and the gauge take Phaistos\'s flat raised shadow');
      await p.evaluate(() => { if (window.__d408) document.body.setAttribute('data-depth', window.__d408); else document.body.removeAttribute('data-depth'); });
      // a picture of the title and the gauge under the pointer, for my own check
      for (const [sel, nm] of [['#ccTitle', 'title'], ['#ingMemPill', 'gauge']]) {
        const [x, y] = await centre(p, sel); await p.mouse.move(x, y, { steps: 3 }); await p.waitForTimeout(450);
        const r = await p.evaluate((sel) => { const b = document.querySelector(sel).getBoundingClientRect(); return { x: Math.max(0, b.left - 30), y: Math.max(0, b.top - 18), width: Math.min(520, b.width + 60), height: b.height + 40 }; }, sel);
        await p.screenshot({ path: path.join(outDir, look + '_' + nm + '.png'), clip: r }); await away(p);
      }
    }
    // 3. The chosen tab on every page with tabs (in two looks, to keep the run short)
    if (look === 'sky.day' || look === 'blush.night') {
      R.pages = {};
      for (const pg of PAGES) {
        await p.evaluate((pg) => { try { go(pg); } catch (e) {} }, pg); await p.waitForTimeout(1500);
        const n = await mark(p, `const t=[...document.querySelectorAll('#page-${pg} .rm-tab[aria-selected="true"], #page-${pg} .rm-tab.on')].filter(e=>${vis});t.forEach((e,i)=>e.setAttribute('data-t408','pg'+i));return t.length;`);
        if (!n) continue;
        R.pages[pg] = [];
        for (let i = 0; i < n; i++) {
          const s = await states(p, '[data-t408="pg' + i + '"]');
          const why = [];
          if (s.rest.transform !== 'none') why.push('rest ' + s.rest.transform);
          if (s.hover.transform !== UP2) why.push('hover ' + s.hover.transform);
          if (s.press.transform !== DOWN1) why.push('press ' + s.press.transform);
          if (!same(s.rest0, s.rest, RESTKEYS)) why.push('rest changed: ' + RESTKEYS.filter(k => s.rest0[k] !== s.rest[k]).join(','));
          if (!/inset/.test(s.hover['box-shadow']) || s.hover['box-shadow'] === s.rest['box-shadow']) why.push('hover shadow');
          const good = !why.length;
          R.pages[pg].push({ good, why, hover: s.hover['box-shadow'].slice(0, 90), sameAsMentes: s.hover['box-shadow'] === R.onHoverShadow });
          ok(good, look + ': ' + pg + ': chosen tab ' + (i + 1) + ' of ' + n + ' is calm at rest, rises under the pointer and seats when pressed' + (why.length ? ' (' + why.join('; ') + ')' : ''));
        }
      }
    }
    R.errors = errs.slice(0, 10);
    ok(errs.length === 0, look + ': no page errors (' + errs.length + ')');
    await ctx.close();
    fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 1));
  }
  // 4. A device that asks for less motion, and a touch screen
  {
    const { ctx, p, errs } = await open(b, 'sky', false, { reducedMotion: 'reduce' });
    await p.evaluate(() => { try { go('models'); } catch (e) {} }); await p.waitForTimeout(1800);
    await mark(p, `const t=[...document.querySelectorAll('#page-models .rm-tab')].filter(e=>${vis}&&e.getAttribute('aria-selected')==='true');if(!t[0])return false;t[0].setAttribute('data-t408','on');return true;`);
    const on = await states(p, '[data-t408="on"]');
    await p.evaluate(() => { try { go('chat'); } catch (e) {} }); await p.waitForTimeout(1800);
    const t = await states(p, '#ccTitle', { noPress: true });
    ok(on.hover.transform === 'none' && on.press.transform === 'none' && t.hover.transform === 'none' && /inset/.test(on.hover['box-shadow']) && t.hover['box-shadow'] !== 'none', 'less motion: the keys keep their shadows and do not move');
    report.reduced = { on: on.hover.transform, title: t.hover.transform, errors: errs.length };
    await ctx.close();
  }
  {
    const { ctx, p, errs } = await open(b, 'sky', false, { hasTouch: true, isMobile: true, viewport: { width: 1280, height: 800 } });
    const hov = await p.evaluate(() => matchMedia('(hover:hover)').matches);
    report.touch = { hoverHover: hov };
    if (!hov) {
      await p.evaluate(() => { try { go('models'); } catch (e) {} }); await p.waitForTimeout(1800);
      const n = await mark(p, `const t=[...document.querySelectorAll('#page-models .rm-tab')].filter(e=>${vis}&&e.getAttribute('aria-selected')==='true');if(!t[0])return false;t[0].setAttribute('data-t408','on');return true;`);
      if (n) { const [x, y] = await centre(p, '[data-t408="on"]'); await p.touchscreen.tap(x, y); await p.waitForTimeout(600);
        const after = await comp(p, '[data-t408="on"]'); report.touch.afterTap = after.transform;
        ok(after.transform === 'none', 'touch screen: no lift is left on the chosen tab after a tap (' + after.transform + ')'); }
    } else { console.log('  (this browser reports hover on its emulated touch screen; the touch check is left out)'); }
    await ctx.close();
  }
  await b.close();
  fs.writeFileSync(path.join(outDir, 'report.json'), JSON.stringify(report, null, 1));
  console.log('t_keys408: ' + pass + ' passed, ' + fail + ' failed');
  if (fail) { console.log(fails.join('\n')); process.exit(1); }
})().catch(e => { console.error('t_keys408 stopped: ' + (e && e.stack || e)); process.exit(2); });

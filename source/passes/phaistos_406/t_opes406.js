// node t_opes406.js <page url> <shots folder>
// Phaistos 4.06: Blender 5.0, 5.1 and 5.2 on the Opes page (opes_page406.py) with the computer app's side (blenders406.py), against a
// stand-in app: on a Mac with Apple silicon, three rows of their own after Blender 4.5 LTS, each offered by its version and size, got and
// kept as its own copy, opened, rendered with and removed as itself, with Room and Newer on its card; the count of programs in the head
// names them there; "Your other computers" says where Opes keeps them; on Windows and without the computer app, no row of theirs and no
// count of them; Blender and Blender 4.5 LTS as before; no page error; and pictures by Day and by Night, with every word of the new rows'
// cards readable in each look (the standing rule).
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const path = require('path');
const URL = process.argv[2], OUT = process.argv[3], PHX = true;
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const APP = (plat) => {
  if (plat === 'none') return;
  const S = { kept: {}, gets: {}, runs: {}, calls: [], toasts: [] };
  const arm = plat === 'mac-arm64';
  const V = { blender50: ['5.0.1', '319 MB'], blender51: ['5.1.2', '335 MB'], blender52: ['5.2.6', '346 MB'] };
  const row = (id, ver, size) => ({ kept: !!S.kept[id], offered: ver, size, needs: '', version: S.kept[id] ? ver : undefined,
    sha: S.kept[id] ? '443a85db32d01214' : undefined, path: S.kept[id] ? '~/Library/Application Support/Phaistos/tools/' + id + '/' + ver : undefined });
  const state = () => { const t = { blender: row('blender', '5.3.1', '360 MB'), blender45: row('blender45', '4.5.18', '312 MB'),
      mpfb: { kept: false, offered: '2.0.18', size: '46 MB', needs: 'blender' } };
    if (arm) Object.keys(V).forEach((id) => { t[id] = row(id, V[id][0], V[id][1]); });
    return { ok: true, platform: plat, computer: arm ? 'Test Mac' : 'Test PC', jobs: [], tools: t }; };
  window.__opes = S;
  window.pywebview = { api: {
    tools_state: () => { S.calls.push('state'); return Promise.resolve(state()); },
    tools_get: (id) => { S.calls.push('get ' + id); S.gets[id] = 0; return Promise.resolve({ ok: true }); },
    tools_progress: (id) => { const n = ++S.gets[id]; const done = n >= 3; if (done) S.kept[id] = true;
      return Promise.resolve({ stage: done ? 'Kept' : ['Downloading', 'Checking its fingerprint'][n - 1], pct: done ? 100 : n * 33, done, ok: done, why: '' }); },
    tools_cancel: (id) => { S.calls.push('cancel ' + id); return Promise.resolve({ ok: true }); },
    tools_open: (id) => { S.calls.push('open ' + id); return Promise.resolve({ ok: true }); },
    tools_remove: (id) => { S.calls.push('remove ' + id); delete S.kept[id]; return Promise.resolve({ ok: true }); },
    tools_render: (o) => { S.calls.push('render ' + o.tool + ' ' + o.quality); S.runs.r1 = 0; return Promise.resolve({ ok: true, job: 'r1' }); },
    tools_job: (j) => { const n = ++S.runs[j]; const done = n >= 3; return Promise.resolve({ n: Math.min(n * 8, 16), N: 16, line: done ? 'Done' : 'Tracing the light', done, ok: done, out: done ? '/Users/test/Scene renders/Scene_0001.png' : '', why: '' }); },
    tools_job_stop: (j) => { S.calls.push('stop ' + j); return Promise.resolve({ ok: true }); },
    tools_show: (p) => { S.calls.push('show ' + p); return Promise.resolve({ ok: true }); },
    // 9.03's parts, so the Room and Newer cards are drawn
    tools_scene: () => Promise.resolve({ ok: false, why: 'not in this test' }),
    tools_addons: () => Promise.resolve({ ok: true, addons: {}, blender: { kept: !!S.kept.blender } }),
    tools_queue: () => Promise.resolve({ ok: true, jobs: [], busy: false }),
    tools_works: () => Promise.resolve({ ok: true, works: [] }),
    tools_disk: () => { S.calls.push('disk'); return Promise.resolve({ ok: true, total: 1.2e9, free: 80e9, clearable: 0,
      parts: [{ what: 'Blender 5.2 5.2.6', bytes: 1.1e9, kind: 'kept' }, { what: "Blender 5.2's settings and add-ons", bytes: 0.1e9, kind: 'kept' }] }); },
    tools_newer: () => { S.calls.push('newer'); return Promise.resolve({ ok: true, found: [{ id: 'blender52', name: 'Blender 5.2', have: '5.2.6', newer: '5.2.7',
      how: 'Remove it and press Get it once a build of Opes knows its fingerprint.' }], why: [] }); } } };
  window.IngBrowser = { open: (u) => S.calls.push('site ' + u) };
};
// the contrast of two colours (WCAG 2), and the colour behind an element (the first one not see-through, going up)
const READ = () => {
  const lum = (c) => { const m = c.match(/[\d.]+/g).map(Number); const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
  const solid = (c) => { const a = (c.match(/[\d.]+/g) || []).map(Number); return a.length >= 3 && (a.length < 4 || a[3] > 0.6) ? a.slice(0, 3) : null; };
  const bg = (e) => { for (let x = e; x; x = x.parentElement) { const s = getComputedStyle(x);
    if (/gradient/.test(s.backgroundImage)) { const cs = (s.backgroundImage.match(/rgba?\([^)]*\)/g) || []).map(solid).filter(Boolean);
      if (cs.length) { const m = [0, 1, 2].map(i => Math.round(cs.reduce((t, c) => t + c[i], 0) / cs.length)); return 'rgb(' + m.join(',') + ')'; } }
    const c = solid(s.backgroundColor); if (c) return 'rgb(' + c.join(',') + ')'; } return document.body.getAttribute('data-theme') === 'night' ? 'rgb(20,20,30)' : 'rgb(255,255,255)'; };
  const out = []; const root = document.getElementById('insDet');
  root.querySelectorAll('h2,h4,.sub,.line,.ins-what,.ins-chip,.ins-k,small,b').forEach((e) => {
    if (!e.offsetParent || !e.textContent.trim()) return; const fg = getComputedStyle(e).color, b = bg(e);
    const l1 = lum(fg), l2 = lum(b); const r = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    out.push({ t: e.textContent.trim().slice(0, 40), r: Math.round(r * 100) / 100 }); });
  return out; };
(async () => {
  const b = await pw.chromium.launch({ args: ['--enable-unsafe-swiftshader', '--use-angle=swiftshader'] });
  const open = async (plat) => {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US', deviceScaleFactor: 1 });
    await ctx.addInitScript(APP, plat);
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
    await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
    await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
    await p.waitForTimeout(3000);
    await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
    await p.waitForTimeout(600);
    await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
      if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
    await p.waitForTimeout(600);
    await p.evaluate(() => { window.__toasts = []; const o = window.toast; window.toast = (m) => { window.__toasts.push(String(m)); try { if (o) o(m); } catch (e) {} }; });
    await p.evaluate(() => { window.IngInstrumenta.open(); });
    await p.waitForFunction(() => window.IngInstrumenta.state().built, null, { timeout: 30000 });
    await p.waitForTimeout(1500);
    return { ctx, p, errs };
  };
  const helpers = (p) => ({
    rows: () => p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].map(r => r.querySelector('b').textContent + ' | ' + r.querySelector('small').textContent)),
    tab: (i) => p.evaluate(i => document.querySelectorAll('#insSeg button')[i].click(), i),
    pick: (name) => p.evaluate(n => [...document.querySelectorAll('#insList .ins-row')].find(r => r.querySelector('b').textContent === n).click(), name),
    keys: () => p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].map(k => k.textContent + (k.disabled ? ' (off)' : ''))),
    key: (t) => p.evaluate(t => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === t).click(), t),
    calls: () => p.evaluate(() => (window.__opes ? window.__opes.calls.slice() : [])),
    toasts: () => p.evaluate(() => window.__toasts.slice()),
    head: () => p.evaluate(() => { const s = document.querySelector('#page-instrumenta .skh-says'); return s ? [...s.querySelectorAll('.ins-chip')].map(c => c.textContent) : []; }),
    shot: async (name) => { const el = await p.$('#insTool') || await p.$('#page-instrumenta'); await el.screenshot({ path: path.join(OUT, name + '.png') }); } });
  const RK = PHX ? 'Make a picture' : 'Render a scene';
  const WHAT = (n) => 'Blender 5.' + n + ', kept as its own copy beside the newest Blender, so a scene made in 5.' + n + ' opens in the Blender that made it. It keeps its own folder, its own settings and its own add-ons, so no two Blenders mix.';

  // ---------------- a Mac with Apple silicon
  let { ctx, p, errs } = await open('mac-arm64');
  let h = helpers(p);
  await h.tab(0); await p.waitForTimeout(300);
  let r = await h.rows();
  console.log('programs:', JSON.stringify(r));
  ok(JSON.stringify(r.slice(0, 5)) === JSON.stringify(['Blender | Not here yet', 'Blender 4.5 LTS | Not here yet', 'Blender 5.0 | Not here yet', 'Blender 5.1 | Not here yet', 'Blender 5.2 | Not here yet']),
    'Programs: Blender, Blender 4.5 LTS, then Blender 5.0, 5.1 and 5.2, each its own row', JSON.stringify(r));
  ok(r[r.length - 1].startsWith('MPFB'), 'MPFB still last', r[r.length - 1]);
  const progs = r.length;
  let hd = await h.head();
  ok(hd[0] === '0 kept · ' + progs + ' to choose', 'the head counts every program listed here, the three Blenders with them', JSON.stringify(hd));
  const sets = await p.evaluate(() => document.querySelectorAll('#page-instrumenta .ins-set').length);
  ok(sets === 0 || sets === 5, 'the heads keep their five programs', sets);
  for (const [n, ver, size] of [['0', '5.0.1', '319 MB'], ['1', '5.1.2', '335 MB'], ['2', '5.2.6', '346 MB']]) {
    await h.pick('Blender 5.' + n); await p.waitForTimeout(250);
    const d = await p.evaluate(() => ({ h: document.getElementById('insToolName').textContent, sub: document.querySelector('#insDet .ins-top .sub').textContent,
      what: document.querySelector('#insDet .ins-what').textContent, chips: [...document.querySelectorAll('#insDet > .ins-det > .ins-chips .ins-chip')].map(c => c.textContent) }));
    ok(d.h === 'Blender 5.' + n && d.sub === ver + ' · GPL licence' && d.what === WHAT(n) && d.chips[0] === size && d.chips[2] === 'From download.blender.org',
      'Blender 5.' + n + ': its version (' + ver + '), licence, size and one address, and its own words', JSON.stringify(d));
  }
  ok(JSON.stringify(await h.keys()) === JSON.stringify(['Get it']), 'not kept yet: Get it', JSON.stringify(await h.keys()));
  await p.evaluate(() => [...document.querySelectorAll('#insPcs .ins-chip')][1].click()); await p.waitForTimeout(200);
  ok((await h.toasts()).slice(-1)[0] === 'Opes keeps this Blender on a Mac with Apple silicon only. On your other computers, Opes offers Blender and Blender 4.5 LTS.',
    '"Your other computers" says where Opes keeps it', (await h.toasts()).slice(-1)[0]);
  await h.shot('b52_day');
  await h.key('Get it');
  const kept = (id) => p.waitForFunction(id => window.IngInstrumenta.state().kept.includes(id), id, { timeout: 30000 }).then(() => true, () => false);
  ok(await kept('blender52') && (await h.calls()).includes('get blender52'), 'Get it asks the app for Blender 5.2, and it is kept');
  await p.waitForTimeout(500);
  let k = await h.keys();
  ok(k[0] === 'Open' && k.includes(RK) && k.includes('Remove'), 'kept: Open, ' + RK + ', Remove', JSON.stringify(k));
  r = await h.rows();
  ok(r[4] === 'Blender 5.2 | Kept on Test Mac' && r[0] === 'Blender | Not here yet' && r[3] === 'Blender 5.1 | Not here yet', "its row says it is kept; the other Blenders' do not", JSON.stringify(r.slice(0, 5)));
  hd = await h.head();
  ok(hd[0] === '1 kept · ' + (progs - 1) + ' to choose', 'the head counts it as kept', JSON.stringify(hd));
  const cards = await p.evaluate(() => [...document.querySelectorAll('#insDet .ins-card h4')].map(x => x.textContent));
  ok(cards.includes('Room on this computer') && cards.includes('Newer versions') && !cards.includes('What made La Citadelle'),
    'its card has Room and Newer, and not La Citadelle\'s (that is Blender 4.5 LTS\'s)', JSON.stringify(cards));
  await p.evaluate(() => document.querySelector('#insDet .ins9-newer').click()); await p.waitForTimeout(400);
  const nw = await p.evaluate(() => document.querySelector('#insDet .ins9-newer').textContent);
  ok((await h.calls()).includes('newer') && /Blender 5\.2 5\.2\.7/.test(nw) && /you have 5\.2\.6/.test(nw), 'Newer reads its own line: 5.2.7 for Blender 5.2', nw.slice(0, 200));
  await p.evaluate(() => document.querySelector('#insDet .ins9-room').click()); await p.waitForTimeout(400);
  const rm = await p.evaluate(() => document.querySelector('#insDet .ins9-room').textContent);
  ok((await h.calls()).includes('disk') && /Blender 5\.2 5\.2\.6/.test(rm), 'Room names its folder', rm.slice(0, 200));
  await h.key('Open'); await p.waitForTimeout(300);
  ok((await h.calls()).includes('open blender52'), 'Open opens Blender 5.2 itself');
  await p.evaluate(() => document.getElementById('insGo').click()); await p.waitForTimeout(400);
  ok((await h.calls()).some(c => /^render blender52 /.test(c)), 'a render from its card is asked of Blender 5.2', JSON.stringify(await h.calls()));
  await p.waitForFunction(() => { const s = document.getElementById('insShow'); return s && getComputedStyle(s).display !== 'none'; }, null, { timeout: 30000 }).catch(() => {});
  await h.shot('b52_kept_day');
  const readable = async (what) => { const all = await p.evaluate(READ); const low = all.filter(x => x.r < 4.5); ok(all.length > 5 && !low.length, what + ': every word readable (at least 4.5 to 1)', JSON.stringify(low.slice(0, 6))); };
  await readable('Blender 5.2 kept, by Day');
  await h.pick('Blender 5.0'); await p.waitForTimeout(300); await readable('Blender 5.0 not kept, by Day');
  // Blender 4.5 LTS and Blender as before
  await h.pick('Blender 4.5 LTS'); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !!document.getElementById('insMade')), "Blender 4.5 LTS keeps La Citadelle's card");
  await h.pick('Blender'); await h.key('Get it'); ok(await kept('blender'), 'Blender kept');
  await p.waitForTimeout(500);
  await p.evaluate(() => document.getElementById('insGo').click()); await p.waitForTimeout(400);
  ok((await h.calls()).filter(c => /^render /.test(c)).slice(-1)[0] === 'render blender final', "a render from Blender's card is still asked of Blender", JSON.stringify(await h.calls()));
  // by Night
  await p.evaluate(() => { try { toggleTheme(); } catch (e) {} });
  await p.waitForTimeout(900);
  ok(await p.evaluate(() => document.body.getAttribute('data-theme')) === 'night', 'Night');
  await h.pick('Blender 5.2'); await p.waitForTimeout(400); await h.shot('b52_kept_night'); await readable('Blender 5.2 kept, by Night');
  await h.pick('Blender 5.1'); await p.waitForTimeout(400); await h.shot('b51_night'); await readable('Blender 5.1 not kept, by Night');
  await h.pick('Blender 5.2'); await p.waitForTimeout(300);
  await p.evaluate(() => { window.confirm = () => true; });
  await h.key('Remove'); await p.waitForTimeout(600);
  ok((await h.calls()).includes('remove blender52') && (await h.rows())[4] === 'Blender 5.2 | Not here yet', 'Remove takes Blender 5.2 away, as itself', JSON.stringify((await h.rows()).slice(0, 5)));
  ok(errs.length === 0, 'no page error (a Mac with Apple silicon)', errs.join(' | '));
  await ctx.close();

  // ---------------- Windows: the computer app does not offer them, so the page does not list them
  ({ ctx, p, errs } = await open('win-x64')); h = helpers(p);
  await h.tab(0); await p.waitForTimeout(300);
  r = await h.rows();
  ok(!r.some(x => /^Blender 5\./.test(x)) && r[0] === 'Blender | Not here yet' && r[1] === 'Blender 4.5 LTS | Not here yet' && r.length === progs - 3,
    'Windows: no row for Blender 5.0, 5.1 or 5.2; Blender and Blender 4.5 LTS as before', JSON.stringify(r));
  hd = await h.head();
  ok(hd[0] === '0 kept · ' + (progs - 3) + ' to choose', 'and the head does not count them', JSON.stringify(hd));
  await p.evaluate(() => { try { toggleTheme(); } catch (e) {} }); await p.waitForTimeout(700);
  await h.tab(0); await p.waitForTimeout(300);
  ok(!(await h.rows()).some(x => /^Blender 5\./.test(x)), 'nor by Night');
  ok(errs.length === 0, 'no page error (Windows)', errs.join(' | '));
  await ctx.close();

  // ---------------- no computer app (a browser, a phone): nothing of theirs
  ({ ctx, p, errs } = await open('none')); h = helpers(p);
  await h.tab(0); await p.waitForTimeout(300);
  r = await h.rows();
  ok(!r.some(x => /^Blender 5\./.test(x)) && r.length === progs - 3, 'without the computer app: no row for them', JSON.stringify(r));
  ok(errs.length === 0, 'no page error (no computer app)', errs.join(' | '));
  await ctx.close();
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close();
  process.exit(fail ? 1 : 0);
})();

// node t_opes399.js <page url> <shots folder> [--phx]
// Phaistos 3.99: Opes's programs beside Blender (the Opes page), against a stand-in computer app (opes_app399.py): Krita,
// Inkscape, FFmpeg and glTF Transform on the shelf, got by the app, each saying where it comes from; their own keys (open, a drawing made a
// picture, a model made lighter, a film in Made in Opes); GIMP for later; a work's film from Day to Night and its picture in Krita; French
// words; no page error; and pictures by Day and by Night with every word readable (the standing rule). Its stand-in app is 9.03's, with more.
// 9.03 (Phaistos 3.97): Opes, further (the Opes page, modules/r462.js, modules/r220.js), against a stand-in computer app
// (desktop/app_opes_903.py): the Add-ons on the shelf, got, kept and removed, one that needs a newer Blender, BlenderGIS for later; the queue in
// At work with Pause, Carry on and Stop; the heat guard and the quiet hours; Made in Opes: a page head chosen and made, by Day and by Night,
// the finished note, the work with its pictures and record, its keys; Blender's card: the room it takes and newer versions; Chat's Opes tool
// (registered, asks first, makes the work, its picture under the answer); the Tools key in the top bar and its sheet; a connector's pages,
// Only read, Ask before every change and its uses; no page error; and pictures by Day and by Night with every word readable (the standing rule).
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const path = require('path');
const URL = process.argv[2], OUT = process.argv[3], PHX = process.argv.includes('--phx');
let pass = 0, fail = 0; function ok(c, what, info) { if (c) pass++; else fail++; console.log((c ? 'PASS ' : 'FAIL ') + what + (c ? '' : '  ' + (info || ''))); }
const APP = () => {
  const S = { calls: [], toasts: [], kept: { blender: true }, add: {}, gets: {}, q: [], works: {}, n: 0, settings: { cores: 0, coresMax: 8, gpu: true, when: 'now', night: [22, 7] } };
  window.__opes = S;
  const pic = (look, w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d');
    const g = x.createLinearGradient(0, 0, 0, h); if (look === 'night') { g.addColorStop(0, '#060a1c'); g.addColorStop(1, '#1d2b55'); } else { g.addColorStop(0, '#3d74c4'); g.addColorStop(1, '#cfe0f1'); }
    x.fillStyle = g; x.fillRect(0, 0, w, h); x.fillStyle = look === 'night' ? '#20301a' : '#4f7a32'; x.fillRect(0, h * 0.62, w, h * 0.38);
    x.fillStyle = '#efebe4'; for (let i = 0; i < 4; i++) x.fillRect(w * (0.36 + i * 0.08), h * 0.3, w * 0.03, h * 0.34); x.fillStyle = '#b8613c'; x.fillRect(w * 0.33, h * 0.24, w * 0.34, h * 0.07);
    return c.toDataURL('image/jpeg', 0.8); };
  const ADD = { antlandscape: ['A.N.T. Landscape', '0.2.0', '61 KB', 'Blender\'s community', '4.2.0'], sapling_tree_gen: ['Sapling Tree Gen', '1.3.4', '41 MB', 'Brad Chamberlain', '5.2.0'],
    archimesh: ['Archimesh', '1.2.5', '323 KB', 'Blender\'s community', '4.2.0'], extra_mesh_objects: ['Extra Mesh Objects', '0.4.1', '133 KB', 'Blender\'s community', '4.2.0'],
    sun_position: ['Sun Position', '4.4.0', '27 KB', 'pioverfour', '4.2.0'], looptools: ['LoopTools', '4.7.7', '31 KB', 'Blender\'s community', '4.2.0'] };
  S.bv = '5.3.1';
  const addons = () => { const o = {}; Object.keys(ADD).forEach(k => { const a = ADD[k]; const fits = S.bv >= a[4] || a[4] === '4.2.0';
    o[k] = { name: a[0], version: a[1], size: a[2], maker: a[3], min: a[4], lic: 'GPL 3.0 or later', kept: !!S.add[k], has: S.add[k] ? a[1] : undefined, fits,
      why: fits ? undefined : 'It needs Blender ' + a[4] + ' or newer; the Blender kept here is ' + S.bv + '.' }; });
    return { ok: true, blender: { tid: 'blender', kept: !!S.kept.blender, version: S.bv }, addons: o, wanted: Object.keys(S.add).concat(S.wantedGone || []) }; };
  const view = (j) => Object.assign({}, j);
  const tick = () => { // the stand-in queue moves on each time it is read
    const w = S.q.find(j => j.state === 'working');
    if (w) { w.n = Math.min(w.N, w.n + 8); w.line = 'Tracing the light: sample ' + w.n + ' of ' + w.N; if (w.n >= w.N) { w.state = 'done'; w.line = 'Done';
      const W = S.works[w.work]; W.pictures[w.look + '_' + w.quality] = { size: w.quality === 'final' ? [2400, 900] : [960, 360], samples: w.quality === 'final' ? 128 : 24, device: 'METAL', seconds: 41, blender: '5.3.1', warnings: [] };
      W.views[w.look] = { q: w.quality, src: pic(w.look, 960, 360) }; W.thumbs[w.look] = pic(w.look, 360, 135); } return; }
    if (S.q.some(j => j.state === 'paused')) return;
    const nx = S.q.find(j => j.state === 'waiting'); if (nx) { nx.state = 'working'; nx.line = 'Building the scene'; } };
  const queue = () => { tick(); let ahead = 0; const jobs = S.q.map(j => { const v = view(j); v.ahead = j.state === 'waiting' ? ahead : 0; if (/^(waiting|working|paused)$/.test(j.state)) ahead++; return v; });
    return { ok: true, jobs, busy: S.q.some(j => /^(waiting|working|paused|held)$/.test(j.state)), settings: S.settings }; };
  window.pywebview = { api: {
    tools_state: () => Promise.resolve({ ok: true, platform: 'mac-arm64', computer: 'Test Mac', jobs: [],
      tools: { blender: { kept: !!S.kept.blender, offered: '5.3.1', size: '360 MB', version: S.kept.blender ? S.bv : undefined, sha: 'abc', path: '~/Library/Application Support/Ingenium/tools/blender/5.3.1' },
               blender45: { kept: false, offered: '4.5.18', size: '312 MB' }, mpfb: { kept: false, offered: '2.0.18', size: '46 MB', needs: 'blender' } } }),
    tools_addons: () => Promise.resolve(addons()),
    tools_addon_get: (id, tid, o) => { S.calls.push('addon ' + id + (o && o.newer ? ' newer' : '')); S.gets['addon:' + id] = 0; return Promise.resolve({ ok: true }); },
    tools_progress: (k) => { const n = ++S.gets[k]; const done = n >= 3; if (done && k.indexOf('addon:') === 0) S.add[k.slice(6)] = true;
      return Promise.resolve({ stage: done ? 'Added' : ['Downloading', 'Adding it to Blender'][n - 1], pct: done ? 100 : n * 33, done, ok: done, why: '' }); },
    tools_cancel: (k) => { S.calls.push('cancel ' + k); return Promise.resolve({ ok: true }); },
    tools_addon_remove: (id) => { S.calls.push('addon-remove ' + id); delete S.add[id]; return Promise.resolve({ ok: true }); },
    tools_addons_back: () => { S.calls.push('addons-back'); return Promise.resolve({ ok: true, started: [] }); },
    tools_open: (id) => { S.calls.push('open ' + id); return Promise.resolve({ ok: true }); },
    tools_scene: (r, o) => { S.calls.push('scene ' + (r && r.size) + ' ' + o.look + ' ' + o.src + ' ' + (r && r.objects ? r.objects.length : 0)); S.lastRecipe = r;
      const wid = 'w' + (1798500000000 + (++S.n)); S.works[wid] = { id: wid, title: o.title || r.title, at: Date.now(), src: o.src, looks: ['day', 'night'], pictures: {}, views: {}, thumbs: {}, free: true,
        made_with: [{ what: 'Blender', version: '5.3.1', lic: 'GPL' }, { what: 'Opes\'s scene script' }], recipe: r };
      const jobs = (o.look === 'both' ? ['day', 'night'] : [o.look]).map(lk => { const j = { id: 'q' + S.n + lk, work: wid, title: o.title || r.title, look: lk, quality: o.quality || 'look', state: 'waiting', n: 0, N: 24, line: 'Waiting its turn', when: o.when || 'now', src: o.src };
        S.q.push(j); return j.id; });
      return Promise.resolve({ ok: true, work: wid, jobs }); },
    tools_queue: () => Promise.resolve(queue()),
    tools_queue_job: (id) => { queue(); const j = S.q.find(x => x.id === id); return Promise.resolve(j ? Object.assign({ ok: true }, j) : { ok: false, state: 'gone' }); },
    tools_queue_pause: (id) => { S.calls.push('pause ' + id); const j = S.q.find(x => x.id === id); if (j) j.state = j.state === 'waiting' ? 'held' : 'paused'; return Promise.resolve({ ok: true }); },
    tools_queue_resume: (id) => { S.calls.push('resume ' + id); const j = S.q.find(x => x.id === id); if (j) j.state = j.state === 'held' ? 'waiting' : 'working'; return Promise.resolve({ ok: true }); },
    tools_queue_stop: (id) => { S.calls.push('stop ' + id); const j = S.q.find(x => x.id === id); if (j) j.state = 'stopped'; return Promise.resolve({ ok: true }); },
    tools_settings: (ch) => { if (ch) { S.calls.push('settings ' + JSON.stringify(ch)); Object.assign(S.settings, ch); } return Promise.resolve(Object.assign({ ok: true }, S.settings)); },
    tools_works: () => Promise.resolve({ ok: true, works: Object.values(S.works).reverse().map(w => ({ id: w.id, title: w.title, at: w.at, src: w.src, looks: w.looks,
      pics: Object.fromEntries(Object.keys(w.views).map(k => [k, w.views[k].q])), thumbs: w.thumbs, busy: S.q.some(j => j.work === w.id && /^(waiting|working|paused|held)$/.test(j.state)), free: true, first: w.views.day ? 'day' : 'night' })) }),
    tools_work: (id) => { const w = S.works[id]; if (!w) return Promise.resolve({ ok: false, why: 'that work is not here' });
      return Promise.resolve({ ok: true, work: w, views: w.views, recipe: w.recipe, where: '~/Library/Application Support/Ingenium/tools/opes/works/' + id, busy: S.q.some(j => j.work === id && /^(waiting|working|paused|held)$/.test(j.state)) }); },
    tools_work_larger: (id) => { S.calls.push('larger ' + id); return Promise.resolve({ ok: true, jobs: [] }); },
    tools_work_open: (id, lk) => { S.calls.push('work-open ' + id + ' ' + lk); return Promise.resolve({ ok: true }); },
    tools_work_show: (id) => { S.calls.push('work-show ' + id); return Promise.resolve({ ok: true }); },
    tools_work_save: (id, p) => { S.calls.push('work-save ' + id + ' ' + p); return Promise.resolve({ ok: true, where: '~/Pictures/A temple by the water (day).png' }); },
    tools_work_remove: (id) => { S.calls.push('work-remove ' + id); delete S.works[id]; return Promise.resolve({ ok: true }); },
    tools_disk: () => Promise.resolve({ ok: true, total: 2.3e9, free: 4.1e11, clearable: 4.2e8, parts: [{ what: 'Blender 5.3.1', bytes: 1.4e9, kind: 'tool' }, { what: "Blender's settings and add-ons", bytes: 4.3e7, kind: 'user' },
      { what: 'Blender 5.2.0', bytes: 4.2e8, kind: 'old' }, { what: 'Made in Opes', bytes: 3.1e8, kind: 'works' }] }),
    tools_clear: () => { S.calls.push('clear'); return Promise.resolve({ ok: true, freed: 4.2e8 }); },
    tools_newer: () => { S.calls.push('newer'); return Promise.resolve({ ok: true, found: [{ id: 'blender', name: 'Blender', have: '5.3.1', newer: '5.4.0', how: 'Its makers list it; Opes gets a newer Blender in a coming build of the app, checked as this one was.' },
      { id: 'antlandscape', name: 'A.N.T. Landscape', have: '0.2.0', newer: '0.3.0', addon: true, tid: 'blender', how: 'Press Get the newer one: it comes from its makers\' list, checked against the fingerprint that list gives.' }], why: [] }); },
    tools_render: () => Promise.resolve({ ok: false, why: 'cancelled' }), tools_job: () => Promise.resolve({ done: true }), tools_show: () => Promise.resolve({ ok: true }) } };
  window.IngBrowser = { open: (u) => S.calls.push('site ' + u) };
};

const APP904 = () => {
  const S = window.__opes, A = window.pywebview.api, st0 = A.tools_state;
  S.kept = Object.assign(S.kept, { ffmpeg: true, gltf: true, inkscape: true });
  A.tools_state = () => st0().then((r) => { Object.assign(r.tools, {
    krita: { kept: !!S.kept.krita, offered: '6.0.5', size: '417 MB' }, inkscape: { kept: !!S.kept.inkscape, offered: '1.4.4', size: '157 MB', version: '1.4.4', sha: 'eacc' },
    ffmpeg: { kept: !!S.kept.ffmpeg, offered: '9.1', size: '29 MB', version: '9.1', sha: '1f66' }, gltf: { kept: !!S.kept.gltf, offered: '4.5.1', size: '58 MB', version: '4.5.1', sha: '6173' } }); return r; });
  A.tools_get = (id) => { S.calls.push('get ' + id); return Promise.resolve({ ok: true }); };
  A.tools_remove = (id) => { S.calls.push('remove ' + id); delete S.kept[id]; return Promise.resolve({ ok: true }); };
  A.tools_prog_open = (id) => { S.calls.push('prog-open ' + id); return Promise.resolve(S.kept[id] ? { ok: true } : { ok: false, need: id, why: id + ' is not kept' }); };
  A.tools_svg_png = () => { S.calls.push('svg-png'); return Promise.resolve({ ok: true, out: '/x/a (picture).png', name: 'a (picture).png', bytes: 1000 }); };
  A.tools_lighten = () => { S.calls.push('lighten'); return Promise.resolve({ ok: true, name: 'm (lighter).glb', before: 1317068, after: 396784 }); };
  A.tools_film = (id) => { S.calls.push('film ' + id); const w = S.works[id]; if (w) { w.film = 'film_day_night.mp4'; w.made = [{ what: 'A film from Day to Night', file: w.film, by: 'FFmpeg 9.1', at: Date.parse('2026-12-29T12:00:00Z') }]; }
    return new Promise((res) => setTimeout(() => res({ ok: true, film: 'film_day_night.mp4', bytes: 2.1e6 }), 300)); };
  A.tools_film_show = (id) => { S.calls.push('film-show ' + id); return Promise.resolve({ ok: true }); };
  A.tools_work_in = (id, tid, lk) => { S.calls.push('work-in ' + id + ' ' + tid + ' ' + lk); return Promise.resolve(S.kept[tid] ? { ok: true } : { ok: false, need: tid, why: 'Krita is not kept on this computer yet: get it in Opes first' }); };
};
const READ = (sel) => {
  const lum = (c) => { const m = c.match(/[\d.]+/g).map(Number); const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
    return 0.2126 * f(m[0]) + 0.7152 * f(m[1]) + 0.0722 * f(m[2]); };
  const solid = (c) => { const a = (c.match(/[\d.]+/g) || []).map(Number); return a.length >= 3 && (a.length < 4 || a[3] > 0.6) ? a.slice(0, 3) : null; };
  const bg = (e) => { for (let x = e; x; x = x.parentElement) { const s = getComputedStyle(x);
    if (/gradient/.test(s.backgroundImage)) { const cs = (s.backgroundImage.match(/rgba?\([^)]*\)/g) || []).map(solid).filter(Boolean);
      if (cs.length) { const m = [0, 1, 2].map(i => Math.round(cs.reduce((t, c) => t + c[i], 0) / cs.length)); return 'rgb(' + m.join(',') + ')'; } }
    const c = solid(s.backgroundColor); if (c) return 'rgb(' + c.join(',') + ')'; } return document.body.getAttribute('data-theme') === 'night' ? 'rgb(20,20,30)' : 'rgb(255,255,255)'; };
  const out = []; document.querySelectorAll(sel).forEach((root) => root.querySelectorAll('h3,h4,.line,.ins-chip,.ins-k,small,b,span,button,figcaption').forEach((e) => {
    if (!e.offsetParent || !e.textContent.trim() || e.children.length > 2) return; if (e.closest('figure')) return; const fg = getComputedStyle(e).color, b = bg(e);
    const l1 = lum(fg), l2 = lum(b); const r = (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
    out.push({ t: e.textContent.trim().slice(0, 40), r: Math.round(r * 100) / 100 }); }));
  return out; };
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 950 }, locale: 'en-US', deviceScaleFactor: 1 });
  await ctx.addInitScript(APP);
  await ctx.addInitScript(APP904);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 300)));
  await p.goto(URL, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true, null, { timeout: 300000, polling: 50 });
  await p.waitForTimeout(3000);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await p.waitForTimeout(600);
  await p.evaluate(() => { const tick = [...document.querySelectorAll('.tg-veil input[type=checkbox], #tgTick')].find((c) => !c.checked);
    if (tick) tick.click(); const g = [...document.querySelectorAll('button')].find((x) => /^I agree$/.test(x.textContent.trim()) && x.offsetParent); if (g) g.click(); });
  await p.waitForTimeout(600);
  await p.evaluate(() => { const o = window.toast; window.toast = (m) => { window.__opes.toasts.push(String(m)); try { if (o) o(m); } catch (e) {} };
    const o2 = window.ingToast; window.ingToast = (m) => { window.__opes.toasts.push(String(m)); try { if (o2) o2(m); } catch (e) {} }; });
  const calls = () => p.evaluate(() => window.__opes.calls.slice());
  const toasts = () => p.evaluate(() => window.__opes.toasts.slice());
  const theme = async (night) => { await p.evaluate((n) => { try { if (typeof setTheme === 'function') setTheme(n ? 'night' : 'day'); else document.body.setAttribute('data-theme', n ? 'night' : 'day'); } catch (e) { document.body.setAttribute('data-theme', n ? 'night' : 'day'); } }, night); await p.waitForTimeout(500); };
  const shot = async (sel, name) => { const el = await p.$(sel); if (el) await el.screenshot({ path: path.join(OUT, name + '.png') }); };
  await p.evaluate(() => { window.IngInstrumenta.open(); });
  await p.waitForFunction(() => window.IngInstrumenta.state().built, null, { timeout: 30000 });
  await p.waitForTimeout(1800);
  await p.evaluate(() => document.querySelectorAll('#insSeg button')[0].click()); await p.waitForTimeout(400);
  const rows = await p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].map(r => r.querySelector('b').textContent + ' | ' + r.querySelector('small').textContent));
  console.log('programs:', JSON.stringify(rows));
  ok(['Krita', 'Inkscape', 'FFmpeg', 'glTF Transform'].every(n => rows.some(r => r.indexOf(n + ' |') === 0)), 'Krita, Inkscape, FFmpeg and glTF Transform are on the shelf', JSON.stringify(rows));
  ok(!rows.some(r => /^(Krita|Inkscape|FFmpeg|glTF Transform) \| Comes later/.test(r)) && rows.some(r => /^GIMP \| /.test(r)), 'the four can be got (none says it comes later)', JSON.stringify(rows));
  const det = () => p.evaluate(() => ({ cards: [...document.querySelectorAll('#insDet .ins-card h4')].map(h => h.textContent.trim()), keys: [...document.querySelectorAll('#insActs .ins-k')].map(k => k.textContent + (k.disabled ? ' (off)' : '')),
    from: (document.querySelector('#ins904From .line') || {}).textContent || '', render: !!document.getElementById('insRenderCard') }));
  const pick = async (name) => { await p.evaluate((n) => { const r = [...document.querySelectorAll('#insList .ins-row')].find(x => x.querySelector('b').textContent === n); if (r) r.click(); }, name); await p.waitForTimeout(500); };
  await pick('Krita'); let d = await det();
  ok(d.keys.join() === 'Get it' && /KDE's own server/.test(d.from) && d.cards.includes('Where it comes from') && !d.render, 'Krita, not kept: Get it, and where it comes from (KDE, its mirrors, its fingerprint)', JSON.stringify(d));
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Get it').click()); await p.waitForTimeout(500);
  ok((await calls()).includes('get krita'), 'Get it asks the app for Krita', JSON.stringify(await calls()));
  await shot('#insTool', 'krita_day');
  await pick('FFmpeg'); d = await det();
  ok(JSON.stringify(d.keys) === '["Make a film in Made in Opes","Remove"]' && /Martin Riedl/.test(d.from) && /gyan\.dev/.test(d.from) && !d.render, 'FFmpeg, kept: a film in Made in Opes, Remove; its builders named; no render card', JSON.stringify(d));
  await pick('glTF Transform'); d = await det();
  ok(JSON.stringify(d.keys) === '["Make a model lighter","Remove"]' && /npm's own registry/.test(d.from), 'glTF Transform, kept: Make a model lighter, Remove', JSON.stringify(d));
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Make a model lighter').click()); await p.waitForTimeout(500);
  ok((await toasts()).some(t => t === 'The lighter model is beside the first one: 30% of its size.'), 'a model made lighter: how much of its size it keeps', JSON.stringify((await toasts()).slice(-2)));
  await pick('Inkscape'); d = await det();
  ok(JSON.stringify(d.keys) === '["Open Inkscape","Make a drawing a picture","Remove"]', 'Inkscape, kept: Open, a drawing made a picture, Remove', JSON.stringify(d));
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Make a drawing a picture').click()); await p.waitForTimeout(400);
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Open Inkscape').click()); await p.waitForTimeout(400);
  ok((await calls()).includes('svg-png') && (await calls()).includes('prog-open inkscape') && (await toasts()).includes('The picture is beside the drawing.') && (await toasts()).includes('Inkscape opens in its own window.'),
    'Inkscape opens, and makes a drawing a picture', JSON.stringify((await toasts()).slice(-3)));
  await shot('#insTool', 'inkscape_day');
  await pick('GIMP');
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Get it').click()); await p.waitForTimeout(300);
  ok((await toasts()).includes('GIMP comes in a later build. Krita already paints and retouches photos in Opes.'), 'GIMP says it comes later, and that Krita paints now');
  // a work with both its pictures: its film, and its picture in Krita
  await p.evaluate(() => { const S = window.__opes, wid = 'w1798500099999', c = document.createElement('canvas'); c.width = 96; c.height = 36; const x = c.getContext('2d');
    x.fillStyle = '#7aa7e0'; x.fillRect(0, 0, 96, 36); const day = c.toDataURL(); x.fillStyle = '#0b1633'; x.fillRect(0, 0, 96, 36); const night = c.toDataURL();
    S.works[wid] = { id: wid, title: 'A temple by the water', at: Date.now(), src: 'opes', looks: ['day', 'night'], pictures: { day_final: {}, night_final: {} },
      views: { day: { q: 'final', src: day }, night: { q: 'final', src: night } }, thumbs: { day, night }, free: true, made_with: [{ what: 'Blender', version: '5.3.1' }], recipe: {} }; });
  await p.evaluate(() => { try { window.IngInstrumenta.works(); } catch (e) {} }); await p.waitForTimeout(900);
  await p.evaluate(() => { const c = [...document.querySelectorAll('#ins9Made .ins9-work')][0]; if (c) c.click(); else window.IngInstrumenta.work('w1798500099999'); }); await p.waitForTimeout(900);
  const wk = () => p.evaluate(() => [...document.querySelectorAll('#ins9Made .ins-acts .ins-k')].map(k => k.textContent + (k.disabled ? ' (off)' : '')));
  let keys = await wk();
  ok(keys.includes('A film from Day to Night') && keys.includes('Open in Krita') && !keys.includes('See the film'), 'a work with both pictures offers its film, and its picture in Krita', JSON.stringify(keys));
  await p.evaluate(() => [...document.querySelectorAll('#ins9Made .ins-acts .ins-k')].find(k => k.textContent === 'A film from Day to Night').click()); await p.waitForTimeout(150);
  const busy = await wk();
  ok(busy.includes('FFmpeg is making the film… (off)'), 'while FFmpeg works, its key says so', JSON.stringify(busy));
  await p.waitForTimeout(1500); keys = await wk();
  ok((await calls()).some(c => c.indexOf('film w1798500099999') === 0) && keys.includes('See the film') && keys.includes('Make the film again'), 'the film made: See the film, Make the film again', JSON.stringify(keys));
  const rec = await p.evaluate(() => [...document.querySelectorAll('#ins9Made .ins9-recl')].map(x => x.textContent));
  ok(rec.some(t => t === 'A film from Day to Night Made by FFmpeg on 29 December 2026.'), 'its record names the film and what made it', JSON.stringify(rec));
  await p.evaluate(() => [...document.querySelectorAll('#ins9Made .ins-acts .ins-k')].find(k => k.textContent === 'Open in Krita').click()); await p.waitForTimeout(700);
  ok((await calls()).some(c => /^work-in w1798500099999 krita (day|night)$/.test(c)), 'Open in Krita asks for the work\'s own picture', JSON.stringify((await calls()).slice(-2)));
  ok(await p.evaluate(() => { const t = document.getElementById('insTool'); return !!t && /Krita/.test((t.querySelector('h3,h2') || {}).textContent || ''); }), 'Krita not kept: the shelf turns to Krita, to get it');
  await shot('#ins9Made', 'made_day');
  // by Night, and every word readable
  await theme(true); await p.waitForTimeout(600);
  await p.evaluate(() => { try { window.IngInstrumenta.work('w1798500099999'); } catch (e) {} }); await p.waitForTimeout(700);
  await shot('#ins9Made', 'made_night'); await pick('FFmpeg'); await shot('#insTool', 'ffmpeg_night');
  const lowN = (await p.evaluate(READ, '#insTool, #ins9Made')).filter(x => x.r < 4.5);
  ok(lowN.length === 0, 'by Night every word of the new parts is readable (4.5:1 or more)', JSON.stringify(lowN.slice(0, 8)));
  await theme(false); await p.waitForTimeout(600); await pick('FFmpeg');
  const lowD = (await p.evaluate(READ, '#insTool, #ins9Made')).filter(x => x.r < 4.5);
  ok(lowD.length === 0, 'by Day every word of the new parts is readable (4.5:1 or more)', JSON.stringify(lowD.slice(0, 8)));
  // French: every word of the programs' cards and keys, and of a work's new keys, is in the French list
  const miss = await p.evaluate(async () => { IngLang.set('fr'); await new Promise(r => setTimeout(r, 2500)); const out = [];
    const sel = '#insDet .ins-card h4, #insDet .ins-card .line, #insActs .ins-k, #ins9Made .ins-acts .ins-k, #ins9Made .ins9-recl b';
    for (const id of ['Krita', 'Inkscape', 'FFmpeg', 'glTF Transform']) {
      const r = [...document.querySelectorAll('#insList .ins-row')].find(x => x.querySelector('b').textContent === id); if (r) r.click(); await new Promise(r => setTimeout(r, 400));
      document.querySelectorAll(sel).forEach(e => { const t = (IngLang.en(e) || e.textContent).trim().replace(/\s+/g, ' '); if (t && !IngLang.has(t) && !/^(Krita|Inkscape|FFmpeg|glTF Transform)$/.test(t)) out.push(t); }); }
    return [...new Set(out)]; });
  ok(miss.filter(t => /comes from|Make a|Open (Krita|Inkscape)|film|lighter|drawing|KDE|Inkscape's|npm|FFmpeg's|Remove|Krita/.test(t)).length === 0, 'in French: every new word of the programs is in the list', JSON.stringify(miss.slice(0, 12)));
  ok(errs.length === 0, 'no page error', JSON.stringify(errs.slice(0, 3)));
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });

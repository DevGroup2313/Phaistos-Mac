// node rig/t_903_opes.js <page url> <shots folder> [--phx]
// 3.97: Opes, further (modules/r433.js, opes_chat397.html, the connections), against a stand-in computer app
// (opes_app397.py, in phaistos_app.py): the Add-ons on the shelf, got, kept and removed, one that needs a newer Blender, BlenderGIS for later; the queue in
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
      tools: { blender: { kept: !!S.kept.blender, offered: '5.3.1', size: '360 MB', version: S.kept.blender ? S.bv : undefined, sha: 'abc', path: '~/Library/Application Support/Phaistos/tools/blender/5.3.1' },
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
      return Promise.resolve({ ok: true, work: w, views: w.views, recipe: w.recipe, where: '~/Library/Application Support/Phaistos/tools/opes/works/' + id, busy: S.q.some(j => j.work === id && /^(waiting|working|paused|held)$/.test(j.state)) }); },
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
  // ---- the Tools key and the chat tool exist from the start
  ok(await p.evaluate(() => !!document.getElementById('ingToolsKey') && document.getElementById('ingToolsKey').parentNode.id === 'topTools'), 'the Tools key is in the top bar');
  ok(await p.evaluate(() => window.IngOpesChat && window.IngOpesChat.registered()), 'Chat\'s Opes tool is lent to the working loop');
  // ---- Opes
  await p.evaluate(() => { window.IngInstrumenta.open(); });
  await p.waitForFunction(() => window.IngInstrumenta.state().built, null, { timeout: 30000 });
  await p.waitForTimeout(1800);
  const seg = await p.evaluate(() => [...document.querySelectorAll('#insSeg button')].map(b => b.textContent));
  ok(JSON.stringify(seg) === JSON.stringify(['Programs', 'Add-ons', PHX ? 'In Phaistos' : 'In the app', PHX ? 'Connections' : 'Connectors', 'Libraries']), 'the shelf has a fifth group: Add-ons, after Programs', JSON.stringify(seg));
  await p.evaluate(() => document.querySelectorAll('#insSeg button')[1].click()); await p.waitForTimeout(400);
  let rows = await p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].map(r => r.querySelector('b').textContent + ' | ' + r.querySelector('small').textContent));
  console.log('add-ons:', JSON.stringify(rows));
  ok(rows.length === 7 && rows[0] === 'A.N.T. Landscape | Not here yet' && rows[6] === 'BlenderGIS | Comes later', 'seven add-ons, BlenderGIS for later', JSON.stringify(rows));
  const det = () => p.evaluate(() => ({ sub: (document.querySelector('#insDet .ins-top .sub') || {}).textContent, chips: [...document.querySelectorAll('#insDet > .ins-det > .ins-chips .ins-chip')].map(c => c.textContent),
    cards: [...document.querySelectorAll('#insDet .ins-card h4')].map(h => h.textContent.trim()), keys: [...document.querySelectorAll('#insActs .ins-k')].map(k => k.textContent + (k.disabled ? ' (off)' : '')),
    line: (document.querySelector('#insPcs .line') || {}).textContent }));
  let d = await det();
  ok(d.sub === '0.2.0 · GPL licence · a Blender add-on' && JSON.stringify(d.chips) === JSON.stringify(['61 KB', 'GPL licence', 'From extensions.blender.org', 'Made by Blender\'s community'])
    && JSON.stringify(d.keys) === '["Get it"]' && d.cards.includes('Where to find it'), 'A.N.T. Landscape: its size, licence, address, maker; Get it', JSON.stringify(d));
  await shot('#insTool', 'addon_day');
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Get it').click());
  await p.waitForFunction(() => [...document.querySelectorAll('#insActs .ins-k')].some(k => k.textContent === 'Open Blender'), null, { timeout: 20000 }).catch(() => {});
  d = await det();
  ok(JSON.stringify(d.keys) === '["Open Blender","Remove"]' && /^On in Blender 5\.3\.1/.test(d.line) && (await calls()).includes('addon antlandscape'), 'got and added: Open Blender, Remove', JSON.stringify(d));
  rows = await p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].map(r => r.querySelector('small').textContent));
  ok(rows[0] === 'On in Blender 5.3.1', 'its row says it is on in Blender', rows[0]);
  await p.evaluate(() => { window.confirm = () => true; [...document.querySelectorAll('#insActs .ins-k')].find(k => k.textContent === 'Remove').click(); });
  await p.waitForTimeout(800);
  ok((await calls()).includes('addon-remove antlandscape') && (await det()).keys[0] === 'Get it', 'removed by Blender\'s own command');
  await p.evaluate(() => { window.__opes.bv = '4.5.9'; window.IngInstrumenta.refresh(); }); await p.waitForTimeout(800);
  await p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].find(r => r.querySelector('b').textContent === 'Sapling Tree Gen').click()); await p.waitForTimeout(300);
  d = await det();
  ok(d.keys[0] === 'Needs Blender 5.2.0 (off)' && /5\.2\.0 or newer/.test(d.line), 'Sapling Tree Gen asks for Blender 5.2 on an older Blender', JSON.stringify(d));
  await p.evaluate(() => { window.__opes.bv = '5.3.1'; window.IngInstrumenta.refresh(); }); await p.waitForTimeout(800);
  await p.evaluate(() => [...document.querySelectorAll('#insList .ins-row')].find(r => r.querySelector('b').textContent === 'BlenderGIS').click()); await p.waitForTimeout(300);
  await p.evaluate(() => [...document.querySelectorAll('#insActs .ins-k')][0].click()); await p.waitForTimeout(300);
  ok((await toasts()).some(t => /later build/.test(t)), 'BlenderGIS says it comes in a later build');
  // ---- Blender's card: room and newer versions
  await p.evaluate(() => window.IngInstrumenta.select('blender')); await p.waitForTimeout(500);
  ok(await p.evaluate(() => !!document.querySelector('#insDet .ins9-room') && !!document.querySelector('#insDet .ins9-newer')), 'Blender\'s card has the room it takes and newer versions');
  await p.evaluate(() => document.querySelector('#insDet .ins9-room').click()); await p.waitForTimeout(600);
  const room = await p.evaluate(() => document.querySelector('#insDet .ins9-room').textContent);
  ok(/2\.3 GB in all/.test(room) && /Blender 5\.2\.0/.test(room) && /Clear what can be made again \(420 MB\)/.test(room), 'the room each part takes, and what can be cleared', room.slice(0, 300));
  await p.evaluate(() => [...document.querySelectorAll('#insDet .ins9-room .ins-k')].find(k => /^Clear/.test(k.textContent)).click()); await p.waitForTimeout(600);
  ok((await calls()).includes('clear') && (await toasts()).some(t => /420 MB freed/.test(t)), 'Clear frees it');
  await p.evaluate(() => document.querySelector('#insDet .ins9-newer').click()); await p.waitForTimeout(600);
  const nw = await p.evaluate(() => document.querySelector('#insDet .ins9-newer').textContent);
  ok(/2 newer versions are listed/.test(nw) && /Blender 5\.4\.0/.test(nw) && /A\.N\.T\. Landscape 0\.3\.0/.test(nw), 'newer versions, read only on her press', nw.slice(0, 300));
  await p.evaluate(() => [...document.querySelectorAll('#insDet .ins9-newer .ins-k')].find(k => k.textContent === 'Get the newer one').click()); await p.waitForTimeout(500);
  ok((await calls()).includes('addon antlandscape newer'), 'a newer add-on is got from its makers\' list');
  await p.waitForTimeout(2500);
  await shot('#insTool', 'blender_room_day');
  // ---- the heat guard and quiet hours
  const heat = await p.evaluate(() => { const h = document.getElementById('ins9Heat'); return h && { lab: h.querySelector('.ins9-lab b').textContent, gpu: h.querySelector('.ins-sw').getAttribute('aria-checked'),
    when: [...h.querySelectorAll('.ins9-when button')].map(b => b.textContent + (b.getAttribute('aria-pressed') === 'true' ? '*' : '')) }; });
  ok(heat && heat.lab === 'All 8' && heat.gpu === 'true' && JSON.stringify(heat.when) === '["At once*","At night","On mains power"]', 'the heat guard: all cores, the graphics chip, at once', JSON.stringify(heat));
  await p.evaluate(() => { const r = document.querySelector('#ins9Heat input[type=range]'); r.value = '4'; r.dispatchEvent(new Event('input')); r.dispatchEvent(new Event('change')); }); await p.waitForTimeout(400);
  await p.evaluate(() => [...document.querySelectorAll('#ins9Heat .ins9-when button')].find(b => b.textContent === 'At night').click()); await p.waitForTimeout(400);
  await p.evaluate(() => document.querySelector('#ins9Heat .ins-sw').click()); await p.waitForTimeout(400);
  const c1 = await calls();
  ok(c1.includes('settings {"cores":4}') && c1.includes('settings {"when":"night"}') && c1.includes('settings {"gpu":false}'), 'cores, quiet hours and the graphics chip are kept', JSON.stringify(c1.filter(c => /^settings/.test(c))));
  const nt = await p.evaluate(() => document.querySelector('#ins9Heat .ins9-nt').textContent);
  ok(nt === 'A new render waits for the night, from 22:00 to 7:00.', 'it says when a render waits', nt);
  await p.evaluate(() => [...document.querySelectorAll('#ins9Heat .ins9-when button')].find(b => b.textContent === 'At once').click()); await p.waitForTimeout(300);
  // ---- Made in Opes: a page head, made
  const startKeys = await p.evaluate(() => [...document.querySelectorAll('#ins9Start .ins-k')].map(k => k.textContent));
  ok(JSON.stringify(startKeys) === JSON.stringify(['A page head, by Day and by Night', 'A view all round, by Day and by Night', 'A picture for a phone, by Day and by Night', 'Ask Chat to make one']), 'three ways to begin, and Chat', JSON.stringify(startKeys));
  ok(/Nothing made yet/.test(await p.evaluate(() => document.getElementById('ins9Gal').textContent)), 'nothing made yet, said plainly');
  await p.evaluate(() => document.querySelectorAll('#ins9Start .ins-k')[0].click()); await p.waitForTimeout(400);
  const tpls = await p.evaluate(() => [...document.querySelectorAll('#ins9Gal .ins9-tpl b')].map(b => b.textContent));
  ok(tpls.length === 4 && tpls[1] === 'An observatory on a hill', 'four scenes to choose', JSON.stringify(tpls));
  await shot('#ins9Made', 'made_pick_day');
  await p.evaluate(() => [...document.querySelectorAll('#ins9Gal .ins9-tpl')][1].click()); await p.waitForTimeout(200);
  await p.evaluate(() => [...document.querySelectorAll('#ins9Gal .ins-k')].find(k => /Make it/.test(k.textContent)).click()); await p.waitForTimeout(800);
  ok((await calls()).some(c => /^scene head both opes \d+$/.test(c)) && await p.evaluate(() => window.__opes.lastRecipe.title) === 'An observatory on a hill', 'Make it sends the observatory\'s recipe, a page head by Day and by Night', JSON.stringify((await calls()).filter(c => /^scene/.test(c))));
  await p.waitForFunction(() => window.__opes.toasts.some(t => /^Made by Night: An observatory on a hill/.test(t)), null, { timeout: 30000 }).catch(() => {});
  const T = await toasts();
  ok(T.some(t => /^Made by Day: An observatory on a hill\. It is in Made in Opes\./.test(t)) && T.some(t => /^Made by Night: /.test(t)), 'a note when each picture is done', JSON.stringify(T.slice(-4)));
  await p.waitForTimeout(800);
  const tiles = await p.evaluate(() => [...document.querySelectorAll('#ins9Gal .ins9-work')].map(t => ({ b: t.querySelector('b').textContent, imgs: t.querySelectorAll('img').length, s: t.querySelector('small').textContent })));
  ok(tiles.length === 1 && tiles[0].imgs === 2 && tiles[0].b === 'An observatory on a hill' && / · from Opes$/.test(tiles[0].s), 'the work in Made in Opes, its Day and Night pictures side by side', JSON.stringify(tiles));
  const qrows = await p.evaluate(() => [...document.querySelectorAll('#ins9Q .ins9-job .line')].map(l => l.textContent));
  ok(qrows.length >= 2 && qrows.every(l => /: done$/.test(l)), 'the queue shows both done', JSON.stringify(qrows));
  await shot('#ins9Made', 'made_grid_day');
  await shot('#insWork', 'atwork_day');
  await p.evaluate(() => document.querySelector('#ins9Gal .ins9-work').click()); await p.waitForTimeout(600);
  const one = await p.evaluate(() => { const c = document.querySelector('#ins9Gal .ins9-one'); return c && { h: c.querySelector('h3').textContent, looks: [...c.querySelectorAll('.ins9-looks button')].map(b => b.textContent),
    img: !!c.querySelector('.ins9-view img'), keys: [...c.querySelectorAll('.ins-acts .ins-k')].map(k => k.textContent), rec: c.querySelector('.ins9-rec').textContent }; });
  ok(one && one.h === 'An observatory on a hill' && JSON.stringify(one.looks) === '["By Day","By Night"]' && one.img && JSON.stringify(one.keys) === JSON.stringify(['Open in Blender', 'The full picture', 'Save a copy', 'Show in the Finder', 'Remove'])
    && /Blender 5\.3\.1/.test(one.rec) && /what you make with it is yours/.test(one.rec) && /960 × 360 points, 24 samples, drawn by the graphics chip in 41 seconds/.test(one.rec) && /Free for any use/.test(one.rec), 'the work: its looks, its keys, its record', JSON.stringify(one));
  await shot('#ins9Made', 'made_one_day');
  for (const k of ['Open in Blender', 'The full picture', 'Save a copy', 'Show in the Finder']) { await p.evaluate(k => [...document.querySelectorAll('#ins9Gal .ins9-one .ins-acts .ins-k')].find(x => x.textContent === k).click(), k); await p.waitForTimeout(300); }
  const c2 = await calls();
  ok(c2.some(c => /^work-open w\d+ day$/.test(c)) && c2.some(c => /^larger /.test(c)) && c2.some(c => /^work-save w\d+ day_look$/.test(c)) && c2.some(c => /^work-show /.test(c)), 'its keys ask the app', JSON.stringify(c2.slice(-6)));
  await p.evaluate(() => [...document.querySelectorAll('#ins9Gal .ins9-looks button')][1].click()); await p.waitForTimeout(300);
  await theme(true); await shot('#ins9Made', 'made_one_night'); await shot('#insWork', 'atwork_night');
  await p.evaluate(() => window.IngInstrumenta.select('antlandscape')); await p.waitForTimeout(400); await shot('#insTool', 'addon_night');
  await p.evaluate(() => window.IngInstrumenta.select('blender')); await p.waitForTimeout(400);
  await p.evaluate(() => { document.querySelector('#insDet .ins9-room').click(); }); await p.waitForTimeout(500); await shot('#insTool', 'blender_room_night');
  const rd = await p.evaluate(READ, '#page-instrumenta #insTool, #page-instrumenta #insWork, #page-instrumenta #ins9Made');
  const lowN = rd.filter(x => x.r < 4.5);
  ok(lowN.length === 0, 'by Night every word of the new parts is readable (4.5:1 or more)', JSON.stringify(lowN.slice(0, 8)));
  await theme(false);
  const rd2 = await p.evaluate(READ, '#page-instrumenta #insTool, #page-instrumenta #insWork, #page-instrumenta #ins9Made');
  const lowD = rd2.filter(x => x.r < 4.5);
  ok(lowD.length === 0, 'by Day every word of the new parts is readable (4.5:1 or more)', JSON.stringify(lowD.slice(0, 8)));
  // ---- the queue: pause, carry on, stop
  await p.evaluate(() => { const S = window.__opes; S.q.push({ id: 'qx', work: Object.keys(S.works)[0], title: 'Slow', look: 'day', quality: 'final', state: 'working', n: 4, N: 1000000, line: 'Tracing the light: sample 4 of 1000000', when: 'now' });
    window.IngInstrumenta.refresh(); }); await p.waitForTimeout(1500);
  const pk = await p.evaluate(() => [...document.querySelectorAll('#ins9Q .ins9-job')].filter(j => j.querySelector('b').textContent === 'Slow').map(j => [...j.querySelectorAll('.ins-k')].map(k => k.textContent))[0]);
  ok(JSON.stringify(pk) === '["Pause","Stop"]', 'a render at work: Pause and Stop', JSON.stringify(pk));
  await p.evaluate(() => [...document.querySelectorAll('#ins9Q .ins9-job')].find(j => j.querySelector('b').textContent === 'Slow').querySelector('.ins-k').click()); await p.waitForTimeout(1200);
  const pk2 = await p.evaluate(() => [...document.querySelectorAll('#ins9Q .ins9-job')].filter(j => j.querySelector('b').textContent === 'Slow').map(j => ({ k: [...j.querySelectorAll('.ins-k')].map(k => k.textContent), l: j.querySelector('.line').textContent }))[0]);
  ok(pk2 && JSON.stringify(pk2.k) === '["Carry on","Stop"]' && /paused, the computer is resting from it/.test(pk2.l), 'paused: Carry on and Stop', JSON.stringify(pk2));
  await p.evaluate(() => [...document.querySelectorAll('#ins9Q .ins9-job')].find(j => j.querySelector('b').textContent === 'Slow').querySelectorAll('.ins-k')[1].click()); await p.waitForTimeout(1200);
  ok((await calls()).includes('pause qx') && (await calls()).includes('stop qx'), 'Pause and Stop ask the app');
  // ---- Chat's Opes tool: asks first, makes the work, shows it under the answer
  const res = await p.evaluate(async () => { const H = window.IngOpesChat.handler; const pr = H({}, { title: 'A lantern by the water', objects: [{ shape: 'sphere', at: [0, 0, 1], material: 'light' }], lights: [] });
    await new Promise(r => setTimeout(r, 600)); const dlg = [...document.querySelectorAll('#modalBox button, .ing-choose button, button')].filter(b => b.offsetParent && /^(Allow once|Always allow it|Not now)$/.test(b.textContent.trim())).map(b => b.textContent.trim());
    const once = [...document.querySelectorAll('button')].find(b => b.offsetParent && b.textContent.trim() === 'Allow once'); if (once) once.click();
    const r = await pr; return { dlg, r }; });
  ok(JSON.stringify(res.dlg.slice().sort()) === JSON.stringify(['Allow once', 'Always allow it', 'Not now']), 'the tool asks first: Allow once, Always allow it, Not now', JSON.stringify(res.dlg));
  ok(res.r && /^Made: “A lantern by the water”/.test(res.r.text) && res.r.step && /Made a 3D picture in Blender/.test(res.r.step.t) && (await calls()).some(c => /^scene undefined both chat 1$/.test(c)), 'it makes the work, by Day and by Night, from Chat', JSON.stringify(res.r));
  const card = await p.evaluate(async () => { const wid = Object.keys(window.__opes.works).pop(); const box = window.IngOpesChat.cards({ opes: [wid] }); box.id = 'op9Test'; document.body.appendChild(box);
    await new Promise(r => setTimeout(r, 900)); const c = box.querySelector('.op9-card'); return { h: c.querySelector('.op9-h').textContent, imgs: c.querySelectorAll('img').length, keys: [...c.querySelectorAll('.op9-keys button')].map(b => b.textContent) }; });
  ok(card.imgs === 2 && JSON.stringify(card.keys) === JSON.stringify(['Open in Blender', 'Make it larger', 'Save a copy', 'See it in Opes']) && /A lantern by the water/.test(card.h), 'its picture under the answer, with four keys', JSON.stringify(card));
  await p.evaluate(() => { const b = document.getElementById('op9Test'); b.style.cssText = 'position:fixed;left:20px;top:80px;width:620px;z-index:99999;background:var(--bg,#fff);padding:8px'; });
  await shot('#op9Test', 'chatcard_day'); await theme(true); await shot('#op9Test', 'chatcard_night'); await theme(false);
  await p.evaluate(() => document.getElementById('op9Test').remove());
  // ---- the Tools key and its sheet
  await p.evaluate(() => document.getElementById('ingToolsKey').click()); await p.waitForTimeout(500);
  const sh = await p.evaluate(() => { const s = document.querySelector('.op9-sheet'); return s && { h: s.querySelector('h3').textContent, items: [...s.querySelectorAll('.op9-item b')].map(b => b.textContent), sec: s.querySelector('.op9-sec').textContent }; });
  ok(sh && sh.h === 'Tools for this page' && JSON.stringify(sh.items) === JSON.stringify(['A picture for this page\'s head', 'Ask Chat for a 3D picture', 'A light, a surface or a model', 'Blender\'s add-ons', 'Made in Opes'])
    && sh.sec === 'Connectors on this page', 'the Tools key opens what Opes can do for this page', JSON.stringify(sh));
  await shot('#modalBox', 'tools_sheet_day'); await theme(true); await shot('#modalBox', 'tools_sheet_night'); await theme(false);
  await p.evaluate(() => [...document.querySelectorAll('.op9-sheet .op9-item')].find(b => b.querySelector('b').textContent === 'A light, a surface or a model').click()); await p.waitForTimeout(900);
  ok(await p.evaluate(() => window.IngInstrumenta.state().sel) === 'polyhaven', 'its library key opens Opes\'s Libraries');
  // ---- connectors: where each works, Only read, Ask before every change, its uses
  await p.evaluate(() => { state.connectors = state.connectors || []; state.connectors.push({ id: 'cnT', name: 'Test service', url: 'https://example.org/mcp', ok: true, on: true,
    tools: [{ name: 'read_it', ro: true, description: 'Reads' }, { name: 'write_it', ro: false, description: 'Writes' }] }); state.connLog = [{ at: Date.now(), cid: 'cnT', c: 'Test service', t: 'read_it', pg: 'chat', ok: true }]; go('settings'); });
  await p.waitForTimeout(900);
  await p.evaluate(() => [...document.querySelectorAll('#cnCard .cn-row')].find(r => /Test service/.test(r.textContent)).querySelector('.btn').click()); await p.waitForTimeout(600);
  const cs = await p.evaluate(() => { const s = document.querySelector('.cn-sheet #cn903'); return s && { h: [...s.querySelectorAll('h4')].map(h => h.textContent), pages: [...s.querySelectorAll('.cn-chip')].map(c => c.textContent + (c.getAttribute('aria-pressed') === 'true' ? '*' : '')),
    opts: [...s.querySelectorAll('.cn-opt b')].map(b => b.textContent), uses: [...s.querySelectorAll('.cn-log li')].map(l => l.textContent) }; });
  ok(cs && JSON.stringify(cs.h) === '["Where it works","Its uses"]' && JSON.stringify(cs.pages) === '["Chat*","Code*","Build*"]' && JSON.stringify(cs.opts) === '["Only read","Ask before every change"]' && cs.uses.length === 1 && /^read_it · Chat · /.test(cs.uses[0]),
    'a connector\'s sheet: where it works, Only read, Ask before every change, its uses', JSON.stringify(cs));
  await shot('#modalBox', 'connector_day'); await theme(true); await shot('#modalBox', 'connector_night'); await theme(false);
  await p.evaluate(() => [...document.querySelectorAll('.cn-sheet .cn-chip')].find(c => c.textContent === 'Code').click()); await p.waitForTimeout(300);
  await p.evaluate(() => [...document.querySelectorAll('.cn-sheet .cn-opt')].find(o => /Only read/.test(o.textContent)).querySelector('button').click()); await p.waitForTimeout(300);
  const cc = await p.evaluate(() => { const c = state.connectors.find(x => x.id === 'cnT'); return { pages: c.pages, ro: c.ro }; });
  ok(JSON.stringify(cc.pages) === '["chat","build"]' && cc.ro === true, 'her choices are kept on the connector', JSON.stringify(cc));
  const offered = await p.evaluate(() => { const A = window.IngAgent; const names = (A.toolsFor ? null : null); return (A.tools || []).filter(t => /test_service/.test(t.name)).map(t => t.name); });
  console.log('connector tools registered:', JSON.stringify(offered));
  await p.evaluate(() => [...document.querySelectorAll('.cn-sheet button')].find(b => b.textContent === 'Clear its uses').click()); await p.waitForTimeout(300);
  ok(await p.evaluate(() => (state.connLog || []).filter(x => x.cid === 'cnT').length) === 0, 'its uses are cleared');
  ok(errs.length === 0, 'no page error', JSON.stringify(errs.slice(0, 4)));
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close(); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });

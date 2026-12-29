// Phaistos 3.96 (29 December 2026), its own copy of the browser test: the browser's typed addresses (https first, then the plain address), and the tabs
// of last time brought back asleep, each opened only when it is shown.
// Her list (29 December 2026): "Browsers in Ingenium and Phaistos: find why they are slow and sometimes fail to open sites, and fix it".
// A name typed without its beginning (example.org) was always opened as https:// and nothing else was tried, so a site with no secure
// address could never be opened by its name. Now the secure address is tried first; if it fails before anything of it was shown, the
// plain one is opened once in the same tab. Checked against a stand-in for the family's tab host (as t_829_live.js stands in for it):
//   1. a typed name whose secure address fails: the plain address is asked for once, in the same tab, and the bar marks it not secure;
//   2. if the plain address fails too, nothing more is tried;
//   3. an address typed with https:// that fails: never turned into http://;
//   4. a typed name whose secure address opens, then later fails (a reload, say): never turned into http://;
//   5. a name typed in a site's own tab (it loads in that tab): the same fallback, in that tab;
//   6. by Day and by Night alike, and no page errors.
//   node passes/phaistos_396/t_browser396.js <page url> <out folder>
const pw = require('/opt/node-tools/node_modules/playwright'); const fs = require('fs');
const [URL_, OUT] = process.argv.slice(2); fs.mkdirSync(OUT, { recursive: true });
let pass = 0, fail = 0; const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 700))); c ? pass++ : fail++; };
const sleep = ms => new Promise(r => setTimeout(r, ms));
// the stand-in: each tab's events come back as the real host sends them; S.fail lists the addresses that fail before anything is shown
const HOST = `(() => { const S = { next: 1, info: {}, calls: [], fail: [] };
  const push = ev => setTimeout(() => { if (window.AppTabs) window.AppTabs.native(ev); }, 25);
  const go = (id, url) => { push({ t: 'tab', id, url, loading: true, err: '', progress: 0.1 });
    setTimeout(() => { if (S.fail.indexOf(url) >= 0) push({ t: 'tab', id, url: '', loading: false, err: 'Could not connect to the server.' });
      else push({ t: 'tab', id, url, title: 'An invented page', loading: false, err: '', progress: 1 }); }, 120); };
  window.pywebview = { api: {
    tabs_hello: () => Promise.resolve({ ok: true, platform: 'darwin', win: 1, active: 0, private: false, tabs: [],
      features: { icons: true, dark: true, find: true, print: true, zoom: true, clear: true, float: true, downloads: true, private: true, trackers: 'list' } }),
    tabs_open: (url, active, priv) => { const id = S.next++; S.info[id] = { url }; S.calls.push(['open', id, url]); go(id, url); return Promise.resolve(id); },
    tabs_load: (id, url) => { S.calls.push(['load', id, url]); go(id, url); return Promise.resolve(true); },
    tabs_close: (id) => { S.calls.push(['close', id]); return Promise.resolve(true); },
    tabs_show: id => Promise.resolve(true), tabs_go: () => Promise.resolve(true), tabs_layout: () => Promise.resolve(true),
    tabs_lower: () => Promise.resolve(true), tabs_theme: () => Promise.resolve(true), tabs_clear: () => Promise.resolve({ ok: true }),
    tabs_find: () => Promise.resolve({ count: 0 }), tabs_print: () => Promise.resolve(true), tabs_zoom: () => Promise.resolve(1),
    tabs_solid: () => Promise.resolve(true), open_url: () => Promise.resolve(true), write_clipboard: () => Promise.resolve(true) } };
  window.__mock = S; })()`;

async function enter(p) {
  await p.waitForFunction(() => window.__ingReady === true && window.IngBrowser, null, { timeout: 600000 }); await sleep(2500);
  await p.evaluate(() => { const k = [...document.querySelectorAll('button')].find(x => /^(Enter|Come in|Open straight to the app)$/.test(x.textContent.trim()) && x.offsetParent); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  await sleep(800);
  await p.evaluate(() => { const b = [...document.querySelectorAll('button,[role=button]')].find(x => x.offsetParent && /Opens straight away/.test(x.textContent)); if (b) b.click(); });
  await sleep(800);
  await p.evaluate(() => { try { go('browser'); } catch (e) {} });
  await p.waitForFunction(() => window.IngBrowser && IngBrowser.native(), null, { timeout: 30000 }).catch(() => {});
  await sleep(800);
}
const calls = p => p.evaluate(() => window.__mock.calls.slice());
(async () => {
  const b = await pw.chromium.launch(); const errs = [];
  for (const look of ['day', 'night']) {
    const ctx = await b.newContext({ viewport: { width: 1400, height: 900 }, colorScheme: look === 'night' ? 'dark' : 'light' });
    const p = await ctx.newPage(); p.on('pageerror', e => errs.push(look + ': ' + String(e).slice(0, 160)));
    await p.addInitScript(HOST);
    await p.addInitScript(l => { try { localStorage.setItem('ing-theme', l); localStorage.setItem('theme', l); } catch (e) {} }, look === 'night' ? 'night' : 'day');
    await p.goto(URL_, { waitUntil: 'domcontentloaded', timeout: 600000 });
    await enter(p);
    ok(await p.evaluate(() => !!(window.IngBrowser && IngBrowser.native())), look + ': the browser speaks to the stand-in tab host');
    // 1. a typed name whose secure address fails
    await p.evaluate(() => { window.__mock.fail.push('https://plain.example.org/'); IngBrowser.go('plain.example.org'); });
    await sleep(900);
    let c = await calls(p);
    const op = c.find(x => x[0] === 'open' && x[2] === 'https://plain.example.org/');
    ok(!!op, look + ': 1. the secure address is tried first', c);
    const ld = c.filter(x => x[0] === 'load' && op && x[1] === op[1]);
    ok(ld.length === 1 && ld[0][2] === 'http://plain.example.org/', look + ': 1. then the plain one, once, in the same tab', c);
    const marks = await p.evaluate(() => { const r = document.querySelector('#page-browser .wb-insecure'); const a = document.querySelector('#page-browser .wb-addr input, #page-browser input.wb-addr, #page-browser input[type=text]');
      return { notSecureShown: !!(r && !r.hidden && r.offsetParent), address: a ? a.value : null }; });
    ok(marks.notSecureShown, look + ': 1. the bar marks the plain address as not secure', marks);
    // 2. the plain one fails too: nothing more
    await p.evaluate(() => { window.__mock.fail.push('https://nowhere.example.org/', 'http://nowhere.example.org/'); IngBrowser.go('nowhere.example.org'); });
    await sleep(1200);
    c = await calls(p);
    // (typed in the site's own tab, it loads in that tab: the browser keeps one tab, as it should)
    const tw = c.filter(x => /nowhere\.example\.org/.test(x[2] || ''));
    ok(tw.length === 2 && tw[0][2] === 'https://nowhere.example.org/' && tw[1][2] === 'http://nowhere.example.org/' && tw[0][1] === tw[1][1],
       look + ': 2. when the plain address fails too, nothing more is tried', c);
    // 3. typed with https://: never turned into http://
    await p.evaluate(() => { window.__mock.fail.push('https://secure.example.org/'); IngBrowser.home(); });
    await sleep(300);
    await p.evaluate(() => IngBrowser.go('https://secure.example.org/'));
    await sleep(900);
    c = await calls(p);
    const op3 = c.find(x => x[0] === 'open' && x[2] === 'https://secure.example.org/');
    ok(!!op3 && !c.some(x => x[0] === 'load' && /^http:\/\/secure\./.test(x[2])), look + ': 3. an address typed with https:// is never turned into http://', c);
    // 4. opened, then failing later: never turned into http://
    await p.evaluate(() => IngBrowser.home());
    await sleep(300);
    await p.evaluate(() => IngBrowser.go('good.example.org'));
    await sleep(900);
    c = await calls(p);
    const op4 = c.find(x => x[0] === 'open' && x[2] === 'https://good.example.org/');
    await p.evaluate(id => window.AppTabs.native({ t: 'tab', id, url: 'https://good.example.org/', loading: false, err: 'The network connection was lost.' }), op4 ? op4[1] : 0);
    await sleep(500);
    c = await calls(p);
    ok(!!op4 && !c.some(x => x[0] === 'load' && /^http:\/\/good\./.test(x[2])), look + ': 4. a page that opened and later fails is never turned into http://', c);
    // 5. typed in a site's own tab: it loads in that tab, with the same fallback
    await p.evaluate(() => { window.__mock.fail.push('https://next.example.org/'); IngBrowser.go('next.example.org'); });
    await sleep(1200);
    c = await calls(p);
    const ld5 = c.filter(x => x[0] === 'load' && x[2] === 'http://next.example.org/');
    const first5 = c.find(x => (x[0] === 'load' || x[0] === 'open') && x[2] === 'https://next.example.org/');
    ok(!!first5 && ld5.length === 1 && ld5[0][1] === first5[1], look + ': 5. in a site\'s own tab, the plain address is tried in that same tab', c);
    // 6. Reopen them: a session of five tabs, the app closed and opened again (the page reloaded, the stand-in host empty again);
    //    the tabs come back asleep; only the one shown is opened; each opens when it is shown
    await p.evaluate(() => { [...IngBrowser.list()].filter(t => !t.internal).forEach(t => IngBrowser.close(t.id)); });
    await sleep(300);
    for (let i = 1; i <= 5; i++) { await p.evaluate(u => IngBrowser.open(u), 'https://tab' + i + '.example.org/'); await sleep(250); }
    await sleep(2200);   // the session is kept (0.8 s) and stored (0.3 s)
    await p.reload({ waitUntil: 'domcontentloaded', timeout: 600000 });
    await enter(p);
    await p.waitForFunction(() => (IngBrowser.last() || []).length > 0, null, { timeout: 15000 }).catch(() => {});
    const before = (await calls(p)).filter(x => x[0] === 'open').length;
    const lastUrls = await p.evaluate(() => (IngBrowser.last() || []).map(t => t.url));
    ok([1, 2, 3, 4, 5].every(i => lastUrls.indexOf('https://tab' + i + '.example.org/') >= 0), look + ': 6. the last session offers its five tabs', lastUrls);
    await p.evaluate(() => IngBrowser.reopenLast());
    await sleep(900);
    let st = await p.evaluate(() => IngBrowser.list().map(t => ({ id: t.id, internal: t.internal || '', url: t.url, title: t.title })));
    c = await calls(p);
    const opened = c.filter(x => x[0] === 'open').slice(before);
    ok(opened.length === 1 && opened[0][2] === 'https://tab1.example.org/', look + ': 6. only the first is opened at once', opened);
    const asleep = st.filter(t => t.internal === 'sleep');
    ok(asleep.length === 4 && [2, 3, 4, 5].every(i => asleep.some(t => t.url === 'https://tab' + i + '.example.org/' && t.title)), look + ': 6. the other four wait asleep, with their names', st);
    const strip = await p.evaluate(() => [...document.querySelectorAll('#page-browser .wb-tab')].map(e => e.querySelector('.wb-tt').textContent));
    ok(strip.filter(n => n === 'An invented page').length >= 5, look + ': 6. the sleeping tabs stand in the strip by name', strip);
    const t3 = asleep.find(t => t.url === 'https://tab3.example.org/');
    await p.evaluate(id => IngBrowser.show(id), t3.id);
    await sleep(700);
    c = await calls(p);
    const o3 = c.filter(x => x[0] === 'open' && x[2] === 'https://tab3.example.org/');
    st = await p.evaluate(() => IngBrowser.list().map(t => ({ id: t.id, internal: t.internal || '', title: t.title, url: t.url })));
    ok(o3.length === 1 && !st.some(t => t.internal === 'sleep' && t.url === 'https://tab3.example.org/') && await p.evaluate(id => IngBrowser.active() === id, o3[0][1]),
       look + ': 6. a sleeping tab shown is opened in its place, and shown', { o3, st });
    // the woken tab took the sleeping one's place: Tab 2 still before it, Tab 4 after it
    const order = st.map(t => t.url || t.internal);
    const i2 = order.indexOf('https://tab2.example.org/'), i3 = order.indexOf('https://tab3.example.org/'), i4 = order.indexOf('https://tab4.example.org/');
    ok(i2 >= 0 && i3 > i2 && i4 > i3, look + ': 6. the woken tab keeps its place in the strip', order);
    const t5 = st.find(t => t.url === 'https://tab5.example.org/');
    await p.evaluate(id => IngBrowser.close(id), t5.id);
    await sleep(400);
    c = await calls(p);
    ok(!c.slice(before).some(x => x[0] === 'open' && x[2] === 'https://tab5.example.org/') && !(await p.evaluate(() => IngBrowser.list().some(t => t.url === 'https://tab5.example.org/'))),
       look + ': 6. a sleeping tab closed is gone, and was never opened', c.slice(-4));
    await ctx.close();
  }
  ok(errs.length === 0, 'no page errors by Day or by Night', errs.slice(0, 6));
  await b.close();
  console.log(`\n${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });

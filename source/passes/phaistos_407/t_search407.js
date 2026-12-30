// Phaistos 4.07 (search407.js): the web search in Chat and Code, end to end, with no search engine reached. The page asks the web as
// the computer apps do (through the relay, here a stand-in that answers from records written below, as DuckDuckGo, its light page,
// Wikipedia and two web pages would), and a stand-in model keeps what it was given. Her words (30 December 2026), of the web search in
// the Chat and Code pages: "are stil giving me some issues and are not working properly."
//   node t_search407.js <page url>
let pw; try { pw = require('/opt/node-tools/node_modules/playwright'); } catch (e) { pw = require('playwright'); }
const URL_ = process.argv[2];
let pass = 0, fail = 0;
const ok = (c, m, d) => { console.log((c ? 'PASS ' : 'FAIL ') + m + (c || d === undefined ? '' : '  ' + JSON.stringify(d).slice(0, 600))); c ? pass++ : fail++; };
const PAGES = {
  'https://example.org/concord': '<html><body><nav>Menu</nav><main><h1>The Temple of Concord</h1><p>The Temple of Concord stands at the western end of the Roman Forum, below the Tabularium, and was dedicated to Concordia.</p>'
    + '<p>' + 'Many visitors walk past it on the way to the Capitol. '.repeat(8) + '</p><p>The temple was rebuilt in 121 BC by Lucius Opimius, and again by Tiberius between 7 BC and AD 10.</p>'
    + '<p>' + 'The ruins today show only the podium and part of the threshold. '.repeat(6) + '</p></main><footer>Footer</footer></body></html>',
  'https://example.org/python': '<html><body><article><h1>Reversing a list in Python</h1><p>Use list.reverse() to reverse a list in place, which changes the original.</p>'
    + '<p>To keep the original list unchanged, use slicing: new_list = old_list[::-1], or reversed(old_list), which returns an iterator.</p></article></body></html>',
};
function results(q) {
  if (/concord|rebuilt/i.test(q)) return [['Temple of Concord, a guide', 'https://example.org/concord', 'A guide to the temple.'], ['Temple of Concord (another page)', 'https://example.org/blocked', 'Another page.'], ['The Roman Forum', 'https://example.org/forum', 'The Forum.'], ['Concordia', 'https://example.org/concordia', 'The goddess.']];
  if (/python|list|reverse|original/i.test(q)) return [['Reversing a list in Python', 'https://example.org/python', 'How to reverse.'], ['Python lists', 'https://example.org/lists', 'Lists.'], ['Slicing', 'https://example.org/slicing', 'Slices.']];
  return [['A result for ' + q.slice(0, 30), 'https://example.org/r1', 'A snippet.'], ['Another result', 'https://example.org/r2', 'Another snippet.'], ['A third result', 'https://example.org/r3', 'A third snippet.']];
}
const enc = (u) => '//duckduckgo.com/l/?uddg=' + encodeURIComponent(u) + '&rut=x';
const full = (q) => '<html><body><div class="results">' + results(q).map(([t, u, s]) => '<div class="result results_links web-result"><h2 class="result__title"><a class="result__a" href="' + enc(u) + '">' + t + '</a></h2><a class="result__snippet" href="' + enc(u) + '">' + s + '</a></div>').join('') + '</div></body></html>';
const lite = (q) => '<html><body><table>' + results(q).map(([t, u, s], i) => '<tr><td>' + (i + 1) + '.</td><td><a rel="nofollow" href="' + enc(u) + '" class="result-link">' + t + '</a></td></tr><tr><td></td><td class="result-snippet">' + s + '</td></tr>').join('') + '</table></body></html>';
const wikiJson = (q) => JSON.stringify({ query: { search: [{ title: 'Canberra', snippet: 'Canberra is the capital city of Australia.' }, { title: 'Australian Capital Territory', snippet: 'A federal territory.' }] } });
let FAULTS = [], WIKIFAIL = false; const asked = []; const sent = []; const wikiAsked = [];
(async () => {
  const b = await pw.chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1400, height: 1000 } });
  await ctx.addInitScript(() => { window.pywebview = { api: new Proxy({ relay_key: () => Promise.resolve('test-key') }, { get: (t, k) => (k in t ? t[k] : (typeof k === 'string' && k !== 'then' ? () => Promise.resolve(null) : undefined)) }) }; });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', (e) => errs.push(String(e.message).slice(0, 200)));
  await p.route('**/_relay', async (route) => {
    let j = {}; try { j = JSON.parse(route.request().postData() || '{}'); } catch (e) {}
    const url = String(j.url || ''), up = (st, ct, body) => route.fulfill({ status: 200, headers: { 'content-type': ct, 'x-upstream-status': String(st) }, body });
    if (/duckduckgo\.com\/(html|lite)/.test(url)) {
      const q = decodeURIComponent(String(j.body || '').replace(/^q=/, '').replace(/\+/g, ' ')); const isLite = /lite/.test(url);
      asked.push({ q, lite: isLite, at: Date.now(), ua: (j.headers || {})['User-Agent'] || '' });
      const f = FAULTS.shift();
      if (f === 'reset') return route.fulfill({ status: 502, headers: { 'content-type': 'text/plain', 'x-relay-error': '1' }, body: '[Errno 104] Connection reset by peer' });
      if (f === 'bot') return up(202, 'text/html', '<html><body><div class="anomaly-modal">Unfortunately, bots use DuckDuckGo too.</div></body></html>');
      if (f === 'empty') return up(200, 'text/html', '<html><body>A page in a new form</body></html>');
      return up(200, 'text/html; charset=UTF-8', isLite ? lite(q) : full(q));
    }
    if (/wikipedia\.org\/w\/api\.php/.test(url)) { wikiAsked.push(decodeURIComponent((/srsearch=([^&]*)/.exec(url) || [])[1] || ''));
      return WIKIFAIL ? up(429, 'text/plain', 'You are making too many requests to the API.') : up(200, 'application/json', wikiJson()); }
    if (/api\.duckduckgo\.com/.test(url)) return up(200, 'application/json', '{}');
    if (/\/mockanthropic\//.test(url)) { let mj = {}; try { mj = JSON.parse(j.body || '{}'); } catch (e) {} sent.push(mj);
      const ev = (o) => 'event: ' + o.type + '\ndata: ' + JSON.stringify(o) + '\n\n';
      return up(200, 'text/event-stream', ev({ type: 'message_start', message: { model: 'x', usage: { input_tokens: 1 } } }) + ev({ type: 'content_block_start', index: 0, content_block: { type: 'text', text: '' } })
        + ev({ type: 'content_block_delta', index: 0, delta: { type: 'text_delta', text: 'A stand-in reply.' } }) + ev({ type: 'content_block_stop', index: 0 }) + ev({ type: 'message_delta', delta: { stop_reason: 'end_turn' }, usage: { output_tokens: 4 } }) + ev({ type: 'message_stop' })); }
    if (PAGES[url]) return up(200, 'text/html; charset=utf-8', PAGES[url]);
    if (/example\.org\/blocked/.test(url)) return up(403, 'text/html', '<html><body>Forbidden</body></html>');
    if (/example\.org\//.test(url)) return up(200, 'text/html', '<html><body><p>' + 'Nothing of use here at all, only words about other things. '.repeat(10) + '</p></body></html>');
    return up(404, 'text/plain', 'not in the test');
  });
  await p.goto(URL_, { waitUntil: 'commit', timeout: 300000 });
  await p.waitForFunction(() => window.__ingReady === true || window.__phxReady === true || (typeof state === 'object' && typeof sendChat === 'function' && document.readyState === 'complete'), null, { timeout: 300000, polling: 200 });
  await p.waitForTimeout(2500);
  await p.evaluate(() => { const k = document.getElementById('introEnter'); if (k) k.click(); try { tourEnd(); } catch (e) {} });
  const BASE = new URL(URL_).origin + '/mockanthropic';
  const setup = (code) => p.evaluate(({ BASE, code }) => {
    if (code) { go('code'); state.projects = state.projects || []; if (!projById('pj909')) state.projects.push({ id: 'pj909', name: 'A test project', instructions: '', files: [] }); ccNewSession(projById('pj909')); }
    else { go('chat'); try { $('chatNew').click(); } catch (e) {} }
    state.cloud = { on: true, provider: 'anthropic', base: BASE, key: 'sk-test-not-real', model: 'claude-fable-5-1', models: ['claude-fable-5-1'], info: { 'claude-fable-5-1': { ctx: 200000, out: 8000 } } };
    state.chatSource = 'cloud'; state.webSearch = true; state.research = false; state.thinking = false; state.search = state.search || {}; delete state.search.scholar; try { saveState(); } catch (e) {}
    return { mode: netMode(), code: typeof CC === 'object' ? CC.mode : '' };
  }, { BASE, code });
  const say = async (q) => { const a0 = asked.length, s0 = sent.length, t0 = Date.now();
    const r = await p.evaluate(async (q) => { $('chatInput').value = q; sendChat(); const t0 = Date.now(); let bot = null;
      while (Date.now() - t0 < 60000) { const ms = curMsgs(); const l = ms[ms.length - 1]; if (l && l.role === 'bot' && !l.live && l.text) { bot = l; break; } await new Promise((r) => setTimeout(r, 80)); }
      return bot ? { note: bot.webNote || '', n: (bot.sources || []).length, urls: (bot.sources || []).map((s) => s.url) } : { timeout: true }; }, q);
    const req = sent[s0] || {}; const all = (typeof req.system === 'string' ? req.system : JSON.stringify(req.system || '')) + '\n' + (req.messages || []).map((m) => (typeof m.content === 'string' ? m.content : JSON.stringify(m.content))).join('\n');
    const k = all.lastIndexOf('Sources for "'); r.ctx = k >= 0 ? all.slice(k) : ''; r.asked = asked.slice(a0); r.ms = Date.now() - t0; return r; };
  const m0 = await setup(false);
  ok(m0.mode === 'shell', '0. the page asks the web as the computer apps do (through the relay)', m0);
  // 1-3. Chat: a question, then its follow-up
  let r = await say('Tell me about the Temple of Concord in Rome.');
  ok(r.asked.length === 1 && r.asked[0].q === 'Tell me about the Temple of Concord in Rome.', '1. a question is searched by its own words', r.asked);
  r = await say('When was it rebuilt, and by whom?');
  ok(r.asked.length >= 1 && /Temple/.test(r.asked[0].q) && /Concord/.test(r.asked[0].q) && /rebuilt/.test(r.asked[0].q), '2. a follow-up that points back is searched with the subject of the question before it', r.asked.map((x) => x.q));
  ok(/Lucius Opimius/.test(r.ctx) && /Text:/.test(r.ctx), '3. the pages are read: the passage that answers the question goes to the model', r.ctx.slice(0, 400));
  ok(r.note === '', '4. no note when the search answered', r.note);
  ok(/Answer plainly from these sources/.test(r.ctx) && !/an unvetted website, say so in the sentence/.test(r.ctx), '5. with no scholarly source, the model is asked to answer plainly (not to say "unvetted website" in each sentence)');
  ok(/Temple of Concord \(another page\)/.test(r.ctx), '6. a page that refuses to be read keeps its snippet', r.ctx.slice(0, 300));
  r = await say('weather in Paris?');
  ok(r.asked.length === 1 && r.asked[0].q === 'weather in Paris?', '7. a new question with a name of its own is not mixed with the one before', r.asked.map((x) => x.q));
  // 8-11. failures
  await setup(false); FAULTS = ['reset'];
  r = await say('What is the latest version of Python?');
  ok(r.asked.length === 2 && !r.asked[0].lite && r.asked[1].lite && r.n > 0 && r.note === '', '8. a connection reset on the full page: the light page answers, and no note', { asked: r.asked.map((x) => (x.lite ? 'lite' : 'full')), n: r.n, note: r.note });
  await setup(false); FAULTS = ['bot', 'bot'];
  r = await say('How tall is the Matterhorn?');
  ok(r.asked.length === 3 && r.asked[2].at - r.asked[1].at >= 1200 && r.n > 0 && r.note === '', '9. asked twice to confirm a person: both pages once more after a pause, and the search answers', { asked: r.asked.map((x) => (x.lite ? 'lite' : 'full')), gap: r.asked[2] && r.asked[2].at - r.asked[1].at, note: r.note });
  await setup(false); FAULTS = ['reset', 'bot', 'empty', 'bot']; const w0 = wikiAsked.length;
  r = await say('What is the capital of Australia?');
  ok(r.asked.length === 4 && r.n > 0 && r.urls.every((u) => /wikipedia\.org/.test(u)) && /DuckDuckGo/.test(r.note), '10. when DuckDuckGo fails four times, Wikipedia answers and the note says so', { n: r.n, urls: r.urls, note: r.note });
  ok(wikiAsked.slice(w0).some((x) => x === 'capital Australia'), '11. Wikipedia is searched by the key words, not the whole sentence', wikiAsked.slice(w0));
  await setup(false); WIKIFAIL = true;
  r = await say('What is the boiling point of water at sea level?');
  ok(r.n > 0 && r.note === '', '12. Wikipedia failing alone puts no note on the reply', r.note); WIKIFAIL = false;
  await setup(false);
  r = await say('What is the boiling point of water at sea level?');
  ok(r.asked.length === 0 && r.n > 0, '13. the same search within ten minutes is used again, not asked again', r.asked.length);
  ok(asked.length > 0 && asked.every((x) => /^Phaistos\/4\.07 \(The Offline Project; local model app\)$/.test(x.ua)), '14. DuckDuckGo is asked under the app\'s own name, as before', [...new Set(asked.map((x) => x.ua))]);
  // 15-17. Code: the same path
  const m1 = await setup(true);
  ok(m1.code === 'code', '15. the Code page is open with a project', m1);
  r = await say('How do I reverse a list in Python?');
  ok(r.asked.length >= 1 && /new_list = old_list\[::-1\]|list\.reverse\(\)/.test(r.ctx), '16. Code: the web is searched and the page read', { asked: r.asked.map((x) => x.q), ctx: r.ctx.slice(0, 200) });
  r = await say('How do I do that without changing the original?');
  ok(r.asked.length >= 1 && /reverse/.test(r.asked[0].q) && /Python/.test(r.asked[0].q), '17. Code: a follow-up is searched with its subject', r.asked.map((x) => x.q));
  ok(errs.length === 0, '18. no page error', errs.slice(0, 3));
  console.log(pass + ' passed, ' + fail + ' failed'); await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(1); });

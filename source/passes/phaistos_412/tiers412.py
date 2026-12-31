"""Phaistos 4.12: the paid pages in three tiers, a ladder named after the rooms of a palace (Phaistos is one): Domus, Villa
and Palatium, each saying what it brings; Custodia joins the paid pages (her request); one page on its own stays.
Her words (31 December 2026): "I want the different packages and premium tiers to be grouped properly and named accodingly so that
there is a theme and organisation of the different tiers and what they bring instead of looking like random individual groupings."
And: "Instead of saying \"One page\" just offer the Vesta page and the other packages." Of the previews: "I approve of the previews".
    python3 -I tiers412.py IN.html OUT.html"""
import json, re, sys

TIERS_JS = r'''  var PAGES = ["focus", "memoria", "folders", "build", "custodia"], PLUS = ["focus", "memoria"];
  /* 4.12: the tiers, a ladder named after the rooms of a palace, as Phaistos is one: a house, a villa, the whole palace. Each brings
     what the one before it brings, and more. Her words (31 December 2026): "I want the different packages and premium tiers to be
     grouped properly and named accodingly so that there is a theme and organisation of the different tiers and what they bring" */
  var TIERS = ["domus", "villa", "palatium"];
  var TIER = { domus: ["focus", "memoria"], villa: ["focus", "memoria", "folders", "build"], palatium: ["focus", "memoria", "folders", "build", "custodia"] };
  var TNAME = { domus: "Domus", villa: "Villa", palatium: "Palatium" };
  var TWHAT = { domus: "Your days", villa: "Your work", palatium: "Everything, kept safe" };
  var TSUB = { domus: "Vesta and Memoria", villa: "Domus, with Ingenia and Adamas", palatium: "Villa, with Custodia" };
  function tierOf(pg) { for (var i = 0; i < TIERS.length; i++) if (TIER[TIERS[i]].indexOf(pg) >= 0) return TIERS[i]; return "palatium"; }
  function tiersWith(pg) { return TIERS.filter(function (t) { return TIER[t].indexOf(pg) >= 0; }); }
  function legacy(pr) {   /* a draft kept before 4.12 (Plus and Pro) read as Domus and Villa */
    pr = pr || {}; if (!pr.domus && pr.plus) pr.domus = pr.plus; if (!pr.villa && pr.pro) pr.villa = pr.pro;
    ["one", "domus", "villa", "palatium"].forEach(function (k) { if (!pr[k]) pr[k] = JSON.parse(JSON.stringify(SHEET.prices[k])); });
    return pr;
  }
'''

CSS = '''
/* 4.12: the tiers, grouped: each a seated well with its name and what it brings; the plans' fourth card */
.pt-tiers{display:grid;grid-template-columns:2fr 2fr 1.2fr;gap:14px;margin:6px 0 16px}
.pt-tier{min-width:0;padding:12px 12px 12px;border-radius:18px;background:var(--pt-well);box-shadow:var(--pt-well-edge)}
.pt-tiername{display:flex;flex-direction:column;align-items:flex-start;gap:3px;margin:2px 4px 11px}
.pt-tiername b{font:600 21px/1.1 var(--px-serif);letter-spacing:.006em;color:var(--pt-ink)}
.pt-tiername span{font:650 10.5px/1.3 var(--pt-sans);letter-spacing:.12em;text-transform:uppercase;color:var(--pt-acc)}
.pt-tierpgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px}
.pt-plans.pt-n4{grid-template-columns:repeat(4,minmax(0,1fr))}
.pt-plan .pt-what{display:block;margin:0 0 2px;font:650 10.5px/1.3 var(--pt-sans);letter-spacing:.12em;text-transform:uppercase;color:var(--pt-acc)}
.pt-plan.pt-on .pt-what{color:var(--pt-sel-ink)}
@media (max-width:1100px){.pt-plans.pt-n4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:860px){.pt-tiers{grid-template-columns:1fr}.pt-plans.pt-n4{grid-template-columns:1fr}}
'''


def patch(t):
    notes = []
    def rep(old, new, what, count=1):
        n = t.count(old)
        if n != count:
            raise SystemExit("%s: found %d times, not %d" % (what, n, count))
        notes.append(what)
        return t.replace(old, new)
    t = rep('  var PAGES = ["focus", "memoria", "folders", "build"], PLUS = ["focus", "memoria"];\n', TIERS_JS, "the tiers")
    # a key may open every page there is: five since 4.12 (3.95 refused a key of more than four, which would refuse Palatium)
    t = rep('if (!Array.isArray(b.opens) || !b.opens.length || b.opens.length > 4 || b.opens.some(', 'if (!Array.isArray(b.opens) || !b.opens.length || b.opens.length > PAGES.length || b.opens.some(', "a key may open all five pages")
    t = rep('  var NAMES = { focus: "Vesta", memoria: "Memoria", folders: "Ingenia", build: "Adamas" };', '  var NAMES = { focus: "Vesta", memoria: "Memoria", folders: "Ingenia", build: "Adamas", custodia: "Custodia" };', "Custodia's name")
    t = rep('    build: "Write a page and watch it run beside your code, fully offline."\n  };',
            '    build: "Write a page and watch it run beside your code, fully offline.",\n    custodia: "Every key Phaistos keeps, and its ways back, gathered and kept safe on this device."\n  };', "Custodia's line")
    t = rep('        ["one", "plus", "pro"].forEach(function (k) { ["once", "month"].forEach(function (p) { var v = d.prices && d.prices[k] && +d.prices[k][p]; if (v > 0 && v < 100000) s.prices[k][p] = v; }); });',
            '        var dp = legacy(JSON.parse(JSON.stringify(d.prices || {})));\n        ["one", "domus", "villa", "palatium"].forEach(function (k) { ["once", "month"].forEach(function (p) { var v = dp[k] && +dp[k][p]; if (v > 0 && v < 100000) s.prices[k][p] = v; }); });', "a buyer's prices")
    t = rep('VIEW[pg] = { view: "plans", per: "once", plan: PLUS.indexOf(pg) >= 0 ? "plus" : "pro", pg: pg, restore: false, res: null };', 'VIEW[pg] = { view: "plans", per: "once", plan: tierOf(pg), pg: pg, restore: false, res: null };', "a page's first plan")
    t = rep('  function planOf(c) { return c.plan === "one" ? [c.pg] : c.plan === "plus" ? PLUS.slice() : PAGES.slice(); }\n  function planName(c) { return c.plan === "one" ? name(c.pg) : c.plan === "plus" ? "Plus" : "Pro"; }',
            '  function planOf(c) { return c.plan === "one" ? [c.pg] : (TIER[c.plan] || PAGES).slice(); }\n  function planName(c) { return c.plan === "one" ? name(c.pg) : (TNAME[c.plan] || "Palatium"); }', "a plan's pages and name")
    t = rep('''    if (s.length === 4) return short ? "Pro" : L("{plan}: {pages}", { plan: "Pro", pages: L("Vesta, Memoria, Ingenia and Adamas") });
    if (s.join() === PLUS.join()) return short ? "Plus" : L("{plan}: {pages}", { plan: "Plus", pages: L("Vesta and Memoria") });''',
            '''    for (var i = TIERS.length - 1; i >= 0; i--) { var tt = TIERS[i]; if (s.join() === TIER[tt].join()) return short ? TNAME[tt] : L("{plan}: {pages}", { plan: TNAME[tt], pages: join(TIER[tt].map(name)) }); }''', "what a key opens, by tier")
    old_plans = t[t.index("  function plansHTML(c) {"):t.index("  function backKey()")]
    new_plans = '''  function plansHTML(c) {
    var sh = sheet(), list = ["one"].concat(tiersWith(c.pg));
    return '<div class="pt-plans pt-n' + list.length + '">' + list.map(function (k) {
      var on = k === c.plan, pr = sh.prices[k][c.per === "month" ? "month" : "once"];
      var cl = '<span class="pt-cluster">' + (k === "one" ? disc(icon(c.pg)) : TIER[k].map(function (p) { return disc(icon(p), TIER[k].length > 2 ? "pt-sm" : ""); }).join("")) + "</span>";
      return '<button type="button" class="pt-plan' + (on ? " pt-on" : "") + '" role="radio" aria-checked="' + on + '" data-plan="' + k + '">' +
        (k === "palatium" ? '<span class="pt-tag">' + esc(L("All five, for less")) + "</span>" : "") + '<span class="pt-tick">' + ICO.tick + "</span>" + cl +
        /* her words (31 December 2026): "Instead of saying \"One page\" just offer the Vesta page and the other packages." */
        (k === "one" ? '<span class="pt-what" aria-hidden="true">&nbsp;</span>' : '<span class="pt-what">' + esc(L(TWHAT[k])) + "</span>") +
        '<span class="pt-name">' + esc(k === "one" ? name(c.pg) : TNAME[k]) + '</span><span class="pt-sub">' +
        esc(k === "one" ? L("This page on its own") : L(TSUB[k])) +
        '</span><span class="pt-price">' + esc(money(pr)) + '</span><span class="pt-per">' + esc(c.per === "month" ? L("each month, stop at any time") : L("once, yours to keep")) + "</span></button>";
    }).join("") + "</div>";
  }
'''
    t = rep(old_plans, new_plans, "the plans on a closed page")
    t = rep('esc(PLUS.indexOf(c.pg) >= 0 ? L("Part of Plus and Pro") : L("Part of Pro"))', 'esc(L("Part of {tiers}", { tiers: join(tiersWith(c.pg).map(function (x) { return TNAME[x]; })) }))', "a closed page's eyebrow")
    t = rep('esc(PLUS.indexOf(pg) >= 0 ? L("With Plus") : L("With Pro"))', 'esc(L("With {tier}", { tier: TNAME[tierOf(pg)] }))', "a page's chip")
    t = rep('L("Nothing is sold yet: Vesta, Memoria, Ingenia and Adamas are open for everyone.")', 'L("Nothing is sold yet: Vesta, Memoria, Ingenia, Adamas and Custodia are open for everyone.")', "Your pages, nothing sold")
    t = rep('title = L("Four pages to open");', 'title = L("Five pages to open");', "Your pages, all closed")
    old_tiles = t[t.index("    var tiles = PAGES.map(function (p) {"):t.index("    var n = kept().keys.length;")]
    new_tiles = '''    /* 4.12: the pages in their tiers, each tier adding its own */
    var tiles = '<div class="pt-tiers">' + TIERS.map(function (tt, i) {
      var add = TIER[tt].filter(function (p) { return i === 0 || TIER[TIERS[i - 1]].indexOf(p) < 0; });
      return '<div class="pt-tier"><p class="pt-tiername"><b>' + esc(TNAME[tt]) + "</b><span>" + esc(L(TWHAT[tt])) + '</span></p><div class="pt-tierpgs">' +
        add.map(function (p) { return '<div class="pt-pg' + (locked(p) ? " pt-shut" : "") + '">' + disc(icon(p), "pt-sm") + '<span class="pt-name">' + esc(name(p)) + "</span>" + chip(p) + "</div>"; }).join("") + "</div></div>";
    }).join("") + "</div>";
'''
    t = rep(old_tiles, new_tiles, "Your pages, in their tiers")
    t = rep('''(sub ? '<p class="pt-note">' + esc(sub) + "</p>" : "") + '<div class="pt-grid4">' + tiles + '</div><div class="pt-keys">' ''',
            '''(sub ? '<p class="pt-note">' + esc(sub) + "</p>" : "") + tiles + '<p class="pt-note">' + esc(L("Each tier brings everything in the one before it. A page can also be opened on its own.")) + '</p><div class="pt-keys">' ''', "Your pages, the tiers in place of the grid")
    t = rep('SET = { view: y === "plans" ? "plans" : y === "keys" ? "keys" : "key", restore: y === "restore", per: "once", plan: PLUS.indexOf(first) >= 0 ? "plus" : "pro", pg: first, res: null };',
            'SET = { view: y === "plans" ? "plans" : y === "keys" ? "keys" : "key", restore: y === "restore", per: "once", plan: tierOf(first), pg: first, res: null };', "Change plan's first plan")
    t = rep('  var MK = { plan: "plus", pages: [], lasts: "good", until: "", name: "" };', '  var MK = { plan: "domus", pages: [], lasts: "good", until: "", name: "" };', "a new key's first plan")
    t = rep('esc(k === "one" ? L("One page") : k === "plus" ? "Plus" : "Pro")', 'esc(k === "one" ? L("Each page") : TNAME[k])', "a price's name")
    t = rep('var v = d.prices && d.prices[k] && d.prices[k][p]; if (!(+v > 0)) v = sh.prices[k][p];', 'var dp = legacy(JSON.parse(JSON.stringify(d.prices || {}))), v = dp[k] && dp[k][p]; if (!(+v > 0)) v = sh.prices[k][p];', "a price, from a draft kept before")
    old_rows = t[t.index('      "<tr><td>" + esc(L("One page")) + "<small>"'):t.index('''      '<p class="pt-note">' + esc(L("Kept on this device, and used when you see Phaistos as a buyer.''')]
    new_rows = '''      "<tr><td>" + esc(L("Each page")) + "<small>" + esc(L("Vesta, Memoria, Ingenia, Adamas or Custodia, on its own")) + "</small></td><td>" + price("one", "once") + "</td><td>" + price("one", "month") + "</td></tr>" +
      TIERS.map(function (tt) { return "<tr><td>" + esc(TNAME[tt]) + "<small>" + esc(L(TWHAT[tt]) + ": " + L(TSUB[tt])) + "</small></td><td>" + price(tt, "once") + "</td><td>" + price(tt, "month") + "</td></tr>"; }).join("") + "</table>" +
'''
    t = rep(old_rows, new_rows, "the prices, by tier")
    t = rep('chipK("plus", "Plus") + chipK("pro", "Pro") + PAGES.map(', 'TIERS.map(function (tt) { return chipK(tt, TNAME[tt]); }).join("") + PAGES.map(', "Make a key, the tiers")
    t = rep('var on = (id === "plus" || id === "pro") ? MK.plan === id : (MK.plan === "pages" && MK.pages.indexOf(id) >= 0);', 'var on = TIER[id] ? MK.plan === id : (MK.plan === "pages" && MK.pages.indexOf(id) >= 0);', "Make a key, which is on")
    t = rep('      if (id === "plus" || id === "pro") { MK.plan = id; MK.pages = []; }', '      if (TIER[id]) { MK.plan = id; MK.pages = []; }', "Make a key, a tier chosen")
    t = rep('var opens = MK.plan === "plus" ? PLUS.slice() : MK.plan === "pro" ? PAGES.slice() : PAGES.filter(function (p) { return MK.pages.indexOf(p) >= 0; });',
            'var opens = TIER[MK.plan] ? TIER[MK.plan].slice() : PAGES.filter(function (p) { return MK.pages.indexOf(p) >= 0; });', "a signed key's pages")
    t = rep('L("Closes the four pages on this device as a buyer would find them, until you turn it off or Phaistos starts again.")', 'L("Closes the five pages on this device as a buyer would find them, until you turn it off or Phaistos starts again.")', "a buyer's view, five pages")
    t = rep('  function draft(fn) { var s = kept(); s.draft = s.draft || { prices: JSON.parse(JSON.stringify(SHEET.prices)), web: !!SHEET.ways.web, addr: SHEET.web || "" }; fn(s.draft); keep(s); }',
            '  function draft(fn) { var s = kept(); s.draft = s.draft || { prices: JSON.parse(JSON.stringify(SHEET.prices)), web: !!SHEET.ways.web, addr: SHEET.web || "" }; s.draft.prices = legacy(s.draft.prices); fn(s.draft); keep(s); }', "a draft kept before, read by tier")
    # the sheet this version carries: the tiers' sample prices (Palatium's is new; the owner sets her own before selling begins)
    m = re.search(r'  var SHEET = (\{[^\n]*\});\n', t)
    if not m:
        raise SystemExit("the sheet was not found")
    sh = json.loads(m.group(1))
    pr = sh["prices"]
    sh["prices"] = {"one": pr["one"], "domus": pr.get("plus", {"once": 7.99, "month": 1.49}), "villa": pr.get("pro", {"once": 12.99, "month": 2.49}), "palatium": {"once": 15.99, "month": 2.99}}
    t = t[:m.start(1)] + json.dumps(sh, ensure_ascii=False) + t[m.end(1):]
    notes.append("the sheet's prices by tier")
    i = t.index(".pt-root{--pt-ink:var(--ink-1)")
    j = t.index("</style>", i)
    t = t[:j] + CSS + t[j:]
    notes.append("the tiers' look")
    return t, notes


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    t, notes = patch(open(src, encoding="utf-8").read())
    open(dst, "w", encoding="utf-8").write(t)
    print(len(notes), "changes:", "; ".join(notes))

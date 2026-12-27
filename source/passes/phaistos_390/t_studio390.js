/* PHAISTOS | Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.
   Phaistos 3.90's test: its own Author Studio (phx-studio.js). The key in the top bar; the three rooms; the page making way; a key
   pressed is chosen and does not act; Rewrite, Add after, the look in antique gold by day with its panel clear of the bar and of the
   part; Around it and the arrows; Delete; Copy and Paste; Undo; the changes as data; Changes; Versions kept and come back to; every
   change taken back; kept over a reload; in French, with the studio's own lines in French; by Night; the version; no page error.
   node t_studio390.js [PAGE] [OUT]   (PAGE: the built page, by default the repository's phaistos.html; OUT: a folder for pictures) */
const path = require("path");
const PAGE = process.argv[2] || "file://" + path.resolve(__dirname, "..", "..", "..", "phaistos.html"), OUT = process.argv[3] ? process.argv[3] + "/" : null;
const { chromium } = require("playwright");
const R = {}; let pass = 0, fail = 0; const bad = [];
function ok(c, what) { if (c) pass++; else { fail++; bad.push(what); } }
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2 }); const p = await ctx.newPage();
  const errs = []; p.on("pageerror", e => errs.push(e.message.slice(0, 200)));
  const W = ms => p.waitForTimeout(ms);
  const enter = async () => { await p.goto(PAGE, { timeout: 180000 }); await W(5000); if (await p.locator("#tgTick").count() && await p.locator("#tgTick").isVisible()) { await p.check("#tgTick"); await p.click("#tgAgree"); await W(1200); } if (await p.locator('#sioStage button[data-p="owner"]').count()) { await p.click('#sioStage button[data-p="owner"]'); await W(5000); } await p.keyboard.press("Escape"); await W(600); };
  const S = s => "section.section.active " + s;
  const pick = async sel => { const bx = await p.locator(sel).first().boundingBox(); const x = bx.x + Math.min(bx.width / 2, 90), y = bx.y + Math.min(bx.height / 2, 14); await p.mouse.move(x, y); await W(250); const up = await p.evaluate(s => { const e = document.querySelector(s); return !!(e && (e.classList.contains("phx-au-up") || e.closest(".phx-au-up"))); }, sel); await p.mouse.click(x, y); await W(350); return up; };
  const key = async a => { await p.click('#phxAuBar .phx-au-k[data-a="' + a + '"]'); await W(450); };
  const chosen = () => p.evaluate(() => { const c = document.querySelector(".phx-au-ch"); return c ? c.tagName.toLowerCase() + "." + String(c.className).split(" ")[0] : null; });
  const shot = n => OUT ? p.screenshot({ path: OUT + n + ".png" }) : Promise.resolve();
  const vis = sel => p.evaluate(s => { const e = document.querySelector(s); if (!e) return null; const out = []; (function w(n) { for (let c = n.firstChild; c; c = c.nextSibling) { if (c.nodeType === 3) out.push(IngLang.native.text(c)); else if (c.nodeType === 1 && getComputedStyle(c).display !== "none") w(c); } })(e); return out.join("").replace(/\s+/g, " ").trim(); }, sel);
  const night = async on => { for (let i = 0; i < 4; i++) { const t = await p.evaluate(() => document.body.getAttribute("data-theme")); if ((t === "night") === on) return; await p.click("#fabTheme"); await W(900); } };
  await enter();
  await p.evaluate(() => localStorage.removeItem("phx_author_v1"));
  R.version = await p.evaluate(() => window.PHX_VERSION + " " + document.querySelector('meta[name="phaistos-build"]').content);
  ok(R.version === "3.90 3.90", "Phaistos 3.90: " + R.version);
  R.key = await p.evaluate(() => { const k = document.getElementById("phxAuKey"); return k && k.parentElement.id; });
  ok(R.key === "topTools", "the Author Studio's key stands in the top bar, among Display, About and Help");
  await p.click("#phxAuKey"); await W(800);
  R.tabs = await p.$$eval("#phxAu .phx-au-tab", ns => ns.map(n => n.textContent).join(","));
  ok(R.tabs === "The page,Changes,Versions", "three rooms: " + R.tabs);
  R.clear = await p.evaluate(() => document.querySelector("main.main").getBoundingClientRect().right <= document.getElementById("phxAu").getBoundingClientRect().left + 1);
  ok(R.clear, "the page makes way for the panel");
  // a press on a key chooses it, and does not do its work
  R.liftKey = await pick(S("button.phx-key.btn >> nth=1")).catch(() => null);
  if (R.liftKey === null) R.liftKey = await pick(S("button.phx-key"));
  R.noTour = await p.evaluate(() => !document.body.classList.contains("touring") && !!document.querySelector(".phx-au-ch"));
  ok(R.liftKey && R.noTour, "a key lifts under the pointer; pressing it chooses it, and the tour does not start");
  await p.keyboard.press("Escape"); await W(200);
  // Phaistos's own words, rewritten where they stand
  await pick(S("div.phx-card.phx-left h2.phx-card-t")); await key("rewrite");
  await p.keyboard.type("Where we were"); await p.keyboard.press("Enter"); await W(600);
  R.rw = await p.evaluate(() => { const h = document.querySelector("section.section.active div.phx-card.phx-left h2.phx-card-t"); return IngLang.native.inner(h).trim(); });
  ok(R.rw === "Where we were", "Rewrite: Phaistos's own words, where they stand (" + R.rw + ")");
  // the owner's own words after a part
  await pick(S("div.phx-card.phx-left h2.phx-card-t")); await key("add"); await p.keyboard.type("Pick up the thread here."); await p.keyboard.press("Enter"); await W(600);
  R.added = await p.evaluate(() => { const a = document.querySelector("section.section.active .phx-au-add"); return a ? a.textContent : null; });
  ok(R.added === "Pick up the thread here.", "Add after: the owner's own words after the part");
  // the look in Phaistos's antique gold; the panel clear of the bar and of the part
  await pick(S("div.phx-card.phx-left h2.phx-card-t")); await key("look");
  R.place = await p.evaluate(() => { const b = document.getElementById("phxAuBar").getBoundingClientRect(), k = document.getElementById("phxAuLook").getBoundingClientRect(), c = document.querySelector(".phx-au-ch").getBoundingClientRect(); const ov = (x, y) => !(x.bottom <= y.top + 1 || x.top >= y.bottom - 1 || x.right <= y.left + 1 || x.left >= y.right - 1); return { overBar: ov(k, b), overPart: ov(k, c) }; });
  ok(!R.place.overBar && !R.place.overPart, "the look panel covers neither the bar nor the part: " + JSON.stringify(R.place));
  const s0 = await p.evaluate(() => parseFloat(getComputedStyle(document.querySelector("section.section.active div.phx-card.phx-left h2.phx-card-t")).fontSize));
  await p.click('#phxAuLook .phx-au-k[data-k="size"][data-v="1.15"]'); await W(500); await p.click('#phxAuLook .phx-au-k[data-k="color"][data-v="gold"]'); await W(500);
  R.look = await p.evaluate(() => { const cs = getComputedStyle(document.querySelector("section.section.active div.phx-card.phx-left h2.phx-card-t")); return { size: parseFloat(cs.fontSize), color: cs.color }; });
  ok(Math.abs(R.look.size - s0 * 1.15) < 0.7 && R.look.color === "rgb(138, 106, 44)", "Look: larger, in antique gold by day: " + JSON.stringify(R.look) + " from " + s0);
  await p.mouse.move(700, 880); await W(200); await shot("phx04_day_look");
  await p.keyboard.press("Escape"); await W(150); await p.keyboard.press("Escape"); await W(150);
  // move the minds card up
  await pick(S("div.phx-card.phx-minds h2.phx-card-t")); await key("around"); R.aroundMinds = await chosen(); await key("up");
  R.moved = await p.evaluate(() => { const l = document.querySelector("section.section.active div.phx-card.phx-left"), m = document.querySelector("section.section.active div.phx-card.phx-minds"); return !!(l && m && (m.compareDocumentPosition(l) & Node.DOCUMENT_POSITION_FOLLOWING)); });
  ok(/phx-card/.test(R.aroundMinds || "") && R.moved, "Around it, then ↑: Your minds moves before Where you left off (" + R.aroundMinds + ")");
  await p.keyboard.press("Escape"); await W(150);
  // Around it from a line, then Delete
  await pick(S("div.phx-card.phx-left li.phx-empty")); const inner = await chosen(); await key("around"); R.around = await chosen();
  ok(/^li/.test(inner || "") && /phx-card/.test(R.around || ""), "Around it: from the line to the card that holds it (" + inner + " to " + R.around + ")");
  await key("delete");
  R.hidden = await p.evaluate(() => document.querySelectorAll("section.section.active [data-phx-hidden]").length);
  ok(R.hidden === 1, "Delete: the card is gone from the page");
  // copy and paste, then Undo
  await pick(S("h1.phx-title")); await key("copy"); await pick(S("p.phx-hint-foot")); await key("paste");
  R.pasted = await p.evaluate(() => { const c = document.querySelector("section.section.active .phx-au-copy"); return c ? c.tagName.toLowerCase() + " " + c.textContent.trim().slice(0, 30) : null; });
  ok(!!R.pasted, "Copy and Paste: a copy of the greeting after the hint (" + R.pasted + ")");
  await p.keyboard.press("Escape"); await W(150);
  await p.click("#phxAuUndo"); await W(700);
  R.undo = await p.evaluate(() => document.querySelectorAll("section.section.active .phx-au-copy").length);
  ok(R.undo === 0, "Undo takes back the last change");
  R.ops = await p.evaluate(() => PhxAuthor.store().page.map(o => o.t).join(","));
  ok(R.ops === "text,add,look,move,hide", "the studio keeps five changes, as data: " + R.ops);
  R.dock = await p.evaluate(() => ({ parts: document.querySelectorAll("#phxAuParts li").length, log: [...document.querySelectorAll("#phxAuLog .phx-au-lw")].map(x => x.textContent) }));
  ok(R.dock.parts >= 4 && R.dock.log.length === 5, "the panel lists the page's parts and its five changes");
  await p.mouse.move(700, 880); await W(200); await shot("phx05_day_changed");
  // Changes and Versions
  await p.click('#phxAu .phx-au-tab[data-r="changes"]'); await W(400);
  R.changes = await p.evaluate(() => document.querySelectorAll("#phxAu .phx-au-log li .phx-au-lw").length);
  ok(R.changes === 5, "Changes lists the five, page by page");
  await shot("phx06_day_changes");
  await p.click('#phxAu .phx-au-tab[data-r="versions"]'); await W(300); await p.click("#phxAuKeepV"); await W(400);
  R.versions = await p.evaluate(() => PhxAuthor.store().versions.length);
  await p.click('#phxAu .phx-au-tab[data-r="changes"]'); await W(300);
  p.once("dialog", d => d.accept()); await p.click("#phxAuTakeAll"); await W(700);
  R.afterAll = await p.evaluate(() => ({ ops: PhxAuthor.store().page.length, hidden: document.querySelectorAll("section.section.active [data-phx-hidden]").length, added: document.querySelectorAll("section.section.active .phx-au-add").length, h2: IngLang.native.inner(document.querySelector("section.section.active div.phx-card.phx-left h2.phx-card-t")).trim() }));
  ok(R.versions === 1 && R.afterAll.ops === 0 && R.afterAll.hidden === 0 && R.afterAll.added === 0 && R.afterAll.h2 === "Where you left off", "a version kept; every change taken back, and Home is Phaistos's own again: " + JSON.stringify(R.afterAll));
  await p.click('#phxAu .phx-au-tab[data-r="versions"]'); await W(300); await shot("phx07_day_versions");
  await p.click('#phxAuVersions .phx-au-k:has-text("Come back to it")'); await W(800);
  R.back = await p.evaluate(() => ({ ops: PhxAuthor.store().page.length, hidden: document.querySelectorAll("section.section.active [data-phx-hidden]").length, added: !!document.querySelector("section.section.active .phx-au-add") }));
  ok(R.back.ops === 5 && R.back.hidden === 1 && R.back.added, "Come back to it: the version's five changes, laid again: " + JSON.stringify(R.back));
  // kept over a reload
  await p.evaluate(() => PhxAuthor.stop());
  await enter(); await p.evaluate(() => { try { go("home"); } catch (e) { } }); await W(1500);
  R.reloadVis = await vis("section.section.active div.phx-card.phx-left h2.phx-card-t");
  R.reload = await p.evaluate(() => { const l = document.querySelector("section.section.active div.phx-card.phx-left"), m = document.querySelector("section.section.active div.phx-card.phx-minds"), h = l && l.querySelector("h2.phx-card-t");
    return { rw: h ? IngLang.native.inner(h).trim() : null, color: h ? getComputedStyle(h).color : null, added: !!document.querySelector("section.section.active .phx-au-add"), hidden: document.querySelectorAll("section.section.active [data-phx-hidden]").length, moved: !!(l && m && (m.compareDocumentPosition(l) & Node.DOCUMENT_POSITION_FOLLOWING)) }; });
  ok(R.reloadVis === "Where we were" && R.reload.color === "rgb(138, 106, 44)" && R.reload.added && R.reload.hidden === 1 && R.reload.moved, "kept on this device over a reload, and laid on Home as Phaistos shows it: " + R.reloadVis + " " + JSON.stringify(R.reload));
  // in French: the rewriting was written in English, so French shows Phaistos's own French; the rest holds
  await p.evaluate(() => IngLang.set("fr")); await W(1800);
  R.fr = await p.evaluate(() => { const l = document.querySelector("section.section.active div.phx-card.phx-left"), m = document.querySelector("section.section.active div.phx-card.phx-minds"), h = l.querySelector("h2.phx-card-t");
    return { h2: IngLang.native.inner(h).trim(), color: getComputedStyle(h).color, added: (document.querySelector("section.section.active .phx-au-add") || {}).textContent, hidden: document.querySelectorAll("section.section.active [data-phx-hidden]").length, moved: !!(m.compareDocumentPosition(l) & Node.DOCUMENT_POSITION_FOLLOWING), key: IngLang.native.inner(document.getElementById("phxAuKey")).trim() }; });
  ok(R.fr.h2 !== "Where we were" && /vous en/.test(R.fr.h2) && R.fr.color === "rgb(138, 106, 44)" && R.fr.added === "Pick up the thread here." && R.fr.hidden === 1 && R.fr.moved, "in French: Phaistos's own French, with the look, the move, the deletion and her words holding: " + JSON.stringify(R.fr));
  await p.click("#phxAuKey"); await W(800);
  await pick(S("div.phx-card.phx-minds h2.phx-card-t"));
  R.frBar = await p.evaluate(() => [...document.querySelectorAll("#phxAuBar .phx-au-k")].map(k => IngLang.native.inner(k).trim()).join("|"));
  R.frPanel = await p.evaluate(() => IngLang.native.inner(document.querySelector("#phxAu h2")).trim());
  R.frLines = await p.evaluate(() => ({ tabs: [...document.querySelectorAll("#phxAu .phx-au-tab")].map(x => IngLang.native.inner(x).trim()).join(","), parts: IngLang.native.inner(document.querySelector("#phxAu .phx-au-blk h3")).trim(), what: IngLang.native.inner(document.querySelector("#phxAuBar .phx-au-what")).trim() }));
  ok(/Autour\|Réécrire\|Copier\|Couper\|Coller\|Supprimer/.test(R.frBar) && /Ajouter après/.test(R.frBar) && /Atelier/.test(R.frPanel) && R.frLines.tabs === "La page,Modifications,Versions" && /parties de cette page/i.test(R.frLines.parts) && /^Titre «\u00a0/.test(R.frLines.what),
    "in French: the panel, its rooms and the bar in French, with French quotation marks (" + R.frPanel + ": " + R.frBar + " | " + JSON.stringify(R.frLines) + ")");
  await p.mouse.move(700, 880); await W(200); await shot("phx08_fr");
  await p.keyboard.press("Escape"); await W(150);
  await p.evaluate(() => IngLang.set("en")); await W(1500);
  // by Night
  await night(true); await W(600);
  await pick(S("div.phx-card.phx-minds h2.phx-card-t")); await key("look"); await p.mouse.move(700, 880); await W(300);
  R.night = await p.evaluate(() => { const l = document.querySelector("section.section.active div.phx-card.phx-left h2.phx-card-t"); return { theme: document.body.getAttribute("data-theme"), panel: getComputedStyle(document.getElementById("phxAu")).backgroundColor, bar: getComputedStyle(document.getElementById("phxAuBar")).backgroundColor, ring: getComputedStyle(document.querySelector(".phx-au-ch")).outlineColor, gold: l ? getComputedStyle(l).color : null }; });
  const dark = c => { const m = /rgb\((\d+), (\d+), (\d+)/.exec(c || ""); return !!m && (+m[1] + +m[2] + +m[3]) < 160; };
  ok(R.night.theme === "night" && dark(R.night.panel) && R.night.panel === R.night.bar && R.night.ring === "rgb(224, 194, 122)", "by Night: the navy slabs and the night's gold ring: " + JSON.stringify(R.night));
  await shot("phx09_night_look");
  await p.keyboard.press("Escape"); await W(150); await p.keyboard.press("Escape"); await W(150);
  await p.click('#phxAu .phx-au-tab[data-r="changes"]'); await W(300); await shot("phx10_night_changes");
  await night(false); await W(600);
  await p.click('#phxAu .phx-au-tab[data-r="page"]'); await W(300);
  const hb = await p.locator(S("div.phx-card.phx-minds h2.phx-card-t")).boundingBox(); await p.mouse.move(hb.x + 40, hb.y + 10); await W(300); await shot("phx02_day_lift");
  await p.mouse.click(hb.x + 40, hb.y + 10); await W(300); await p.mouse.move(700, 880); await W(200); await shot("phx03_day_bar");
  await p.evaluate(() => PhxAuthor.stop());
  R.errors = errs; ok(errs.length === 0, "no page error");
  console.log(JSON.stringify(R, null, 1));
  console.log((fail ? "FAILED: " : "PASSED: ") + pass + " passed, " + fail + " failed" + (bad.length ? "\n  FAILED: " + bad.join("\n  FAILED: ") : ""));
  await b.close();
  process.exit(fail ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });

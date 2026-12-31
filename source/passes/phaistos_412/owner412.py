"""Phaistos 4.12: the owner key made or brought in from Selling these pages, its public part, and Custodia's ways back open to all.

The owner's words (30 December 2026): "I don't have the owner's key for Phaistos so I still can't see the selling switch, I want that
fixed." And (31 December 2026), of the previews: "I approve of the previews, please build them into the app". Runs after
sellroom412.py and tiers412.py, on the page they wrote:
  1. An owner key counts when this version carries it (OWNER), or, while this version sells nothing, when it was made or brought in on
     this device. In a version that sells, only a key the version carries counts, so no buyer can open the pages with a key of their
     own making. The owner key made in Phaistos's own permissions (Licence and permissions) is found too.
  2. Make my owner key: a password of at least twelve characters, written twice; the key is made by Phaistos's own permissions core
     (PermitCore.makeKey: P-256, sealed with PBKDF2 and AES-GCM), kept on this device and saved as a file for her to keep.
  3. Bring in my owner key: the same sheet as I have a key, which reads an owner key file and asks its password.
  4. Its public part: while the key on this device is not yet one this version carries, a row saves a small file holding its id and
     public key, to be carried by the version that begins selling.
  5. Custodia's ways back stay open to everyone: its closed page offers them, with no purchase, for the visit (the advice given with
     the previews of 31 December 2026, which she approved).
usage: python3 owner412.py <page.html>   (patched in place; each change found exactly once, or nothing is written)"""
import sys

TRUST = '''  /* 4.12: an owner key counts when this version carries it (OWNER), or, while this version sells nothing, when it was made or
     brought in on this device, so the owner can see and set up her selling with a key of her own (her words, 30 December 2026: "I
     don't have the owner's key for Phaistos so I still can't see the selling switch, I want that fixed"). In a version that sells,
     only a key this version carries counts, so no buyer can open the pages with a key of their own making. */
  function trusted(k) { return !!(k && k.kid && (ownerOf(k.kid) || !SHEET.selling)); }
'''

OWNFNS = r'''  /* 4.12: make the owner key here: a password of at least twelve characters, written twice; Phaistos's own permissions core makes
     and seals the key; it is kept on this device and saved as a file for her to keep */
  function makeOwnerKey() {
    if (!W.PermitCore || !PermitCore.makeKey || !PermitCore._ || typeof W.modalOpen !== "function") { toast(L("This device would not keep the change.")); return; }
    var box = null;
    try { box = W.modalOpen('<div class="pt-root pt-pwask pt-mkown"><h3></h3><p class="small muted"></p><input class="pt-in pt-pw2" type="password" autocomplete="new-password"><input class="pt-in pt-pw2b" type="password" autocomplete="new-password"><div class="pt-keys"><button type="button" class="btn primary" data-pw="go"></button><button type="button" class="btn ghost" data-pw="no"></button></div></div>'); } catch (e) { box = null; }
    if (!box) return;
    box.querySelector("h3").textContent = L("Make your owner key");
    box.querySelector("p").textContent = L("Choose a password of at least twelve characters. It locks your key file; no one can open the key without it, and no one can give it back to you.");
    var a = box.querySelector(".pt-pw2"), b = box.querySelector(".pt-pw2b"), go = box.querySelector('[data-pw="go"]'), no = box.querySelector('[data-pw="no"]');
    a.setAttribute("aria-label", L("A password for your owner key")); a.placeholder = L("A password for your owner key");
    b.setAttribute("aria-label", L("The same password again")); b.placeholder = L("The same password again");
    go.textContent = L("Make the key"); no.textContent = L("Cancel");
    var busy = false;
    function end() { try { W.closeModal(); } catch (e) { } }
    no.onclick = end;
    go.onclick = function () {
      if (busy) return;
      var v = a.value, v2 = b.value;
      if (v.length < 12) { toast(L("The password needs at least twelve characters.")); try { a.focus(); } catch (e) { } return; }
      if (v !== v2) { toast(L("The two passwords are not the same.")); b.value = ""; try { b.focus(); } catch (e) { } return; }
      busy = true; go.disabled = true;
      PermitCore.makeKey(v).then(function (sealed) {
        return PermitCore.openKey(sealed, v).then(function (key) {
          a.value = ""; b.value = "";
          return PermitCore._.put(REC, sealed).then(function () {
            OWN = sealed; SIGNER = key; SIGNER_AT = Date.now();
            var fname = "phaistos-owner-key-" + day() + ".json", text = JSON.stringify(sealed, null, 1);
            var saved = typeof W.saveFileNative === "function" ? Promise.resolve(W.saveFileNative(fname, "application/json", text)) : Promise.resolve(download(fname, text));
            return saved.then(function () {
              end(); toast(L("Your owner key is made and kept on this device. Its file is saved ({file}): keep it somewhere safe, with its password.", { file: fname })); after(); paintSet();
            });
          });
        });
      }).then(null, function () { busy = false; go.disabled = false; toast(L("This device would not keep the change.")); });
    };
    [a, b].forEach(function (x) { x.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); go.click(); } }); });
    try { a.focus(); } catch (e) { }
  }
  /* 4.12: the public part of an owner key this version does not carry yet: its id and public key, in a file she can give to whoever
     builds the version that begins selling (nothing secret is in it) */
  function pubHTML() {
    return '<p class="pt-sub2">' + esc(L("Your owner key")) + "</p>" +
      '<div class="pt-ownkey"><div class="pt-got">' + disc(ICO.seal) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Your owner key is on this device")) + '</span><span class="pt-row-s">' +
      esc(L("Its public part ({kid}) is not yet in this version. The version of Phaistos that begins selling must carry it, so the keys you sign open the pages on your buyers’ devices.", { kid: String(OWN.kid || "").slice(0, 10) })) + "</span></span></div>" +
      '<div class="pt-ownacts pt-one"><button type="button" class="pt-row pt-ownact" data-own="pub">' + disc(ICO.file) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Save its public part")) +
      '</span><span class="pt-row-s">' + esc(L("A small file to give to whoever builds the version that sells")) + "</span></span>" + ICO.chev + "</button></div></div>";
  }
  function savePub() {
    if (!OWN) return;
    var f = { kind: "phaistos-owner-public", v: 1, kid: OWN.kid, jwk: OWN.pub, made: OWN.made || null };
    var fname = "phaistos-owner-public-" + day() + ".json", text = JSON.stringify(f, null, 1);
    var saved = typeof W.saveFileNative === "function" ? Promise.resolve(W.saveFileNative(fname, "application/json", text)) : Promise.resolve(download(fname, text));
    saved.then(function () { toast(L("The public part of your owner key is saved ({file}).", { file: fname })); });
  }
'''

CSS = '''
/* 4.12: the owner key's public part (one tile), and Custodia's ways back on its closed page */
.pt-ownacts.pt-one{grid-template-columns:minmax(0,520px)}
.pt-row.pt-ways{max-width:560px;margin:16px auto 6px}
'''


def main(p):
    t = open(p, encoding="utf-8").read()
    if t.count("function trusted(k)"):
        raise SystemExit("the page already holds 4.12's owner key")
    if t.count("function ownKeyHTML()") != 1 or t.count('var TIERS = ["domus", "villa", "palatium"];') != 1:
        raise SystemExit("run sellroom412.py and tiers412.py first")
    notes = []
    def rep(old, new, what):
        nonlocal t
        if t.count(old) != 1:
            raise SystemExit("%s: found %d times, not once" % (what, t.count(old)))
        t = t.replace(old, new); notes.append(what)
    rep("  function ownerOf(kid) { for (var i = 0; i < OWNER.length; i++) if (OWNER[i].kid === kid) return OWNER[i]; return null; }\n",
        "  function ownerOf(kid) { for (var i = 0; i < OWNER.length; i++) if (OWNER[i].kid === kid) return OWNER[i]; return null; }\n" + TRUST, "which owner key counts")
    rep('''      PermitCore._.get(REC).then(function (k) {
        OWN = (k && k.kind === OKIND && k.enc && ownerOf(k.kid)) ? k : null; READY.owner = true; after();
      }, function () { OWN = null; READY.owner = true; after(); });''',
        '''      PermitCore._.get(REC).then(function (k) {
        /* 4.12: or the owner key made in Phaistos's own permissions (Licence and permissions), when it is on this device */
        return (k && k.kind === OKIND) ? k : PermitCore._.get("key");
      }).then(function (k) {
        OWN = (k && k.kind === OKIND && k.enc && trusted(k)) ? k : null; READY.owner = true; after();
      }, function () { OWN = null; READY.owner = true; after(); });''', "the owner key read at start")
    rep('      if (!f.enc || !f.pub || !ownerOf(f.kid)) {', '      if (!f.enc || !f.pub || !trusted(f)) {', "an owner key brought in")
    rep('    if (w === "sign") { sign(); return; }\n',
        '    if (w === "sign") { sign(); return; }\n'
        '    if (w === "newkey") { makeOwnerKey(); return; }\n'
        '    if (w === "pub") { savePub(); return; }\n'
        '    if (w === "bring") {   /* the same sheet as I have a key: it reads an owner key file and asks its password */\n'
        '      var first = PAGES.filter(locked)[0] || "focus";\n'
        '      SET = { view: "key", restore: false, per: "once", plan: tierOf(first), pg: first, res: null }; paintSet();\n'
        '      try { $("phxPagesSet").scrollIntoView({ block: "start", behavior: "smooth" }); } catch (e) { }\n'
        '      return;\n'
        '    }\n', "the owner key's actions")
    rep("  function draft(fn) {", OWNFNS + "  function draft(fn) {", "making the owner key, and its public part")
    rep("(OWN ? '<p class=\"pt-sub2\">' + esc(L(\"Make a key\"))", "(OWN && !ownerOf(OWN.kid) ? pubHTML() : \"\") + (OWN ? '<p class=\"pt-sub2\">' + esc(L(\"Make a key\"))", "the public part, in the owner's card")
    # Custodia's ways back
    rep('  var VIEW = {}, SET = { view: "home" }, MADE_OPEN = false;\n',
        '  var VIEW = {}, SET = { view: "home" }, MADE_OPEN = false;\n  var WAYS = false;   /* 4.12: Custodia opened for its ways back, for this visit */\n', "Custodia's ways back, the flag")
    rep("    if (PAGES.indexOf(pg) < 0) return false;\n", "    if (PAGES.indexOf(pg) < 0) return false;\n    if (pg === \"custodia\" && WAYS) return false;\n", "Custodia open for its ways back")
    rep('''        '<p class="pt-foot">' + esc(L("Everything else in Phaistos stays free''',
        '''        (c.pg === "custodia" ? '<button type="button" class="pt-row pt-ways" data-do="ways">' + disc(ICO.restore) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Locked out of a key or a password?")) +
          '</span><span class="pt-row-s">' + esc(L("Custodia’s ways back stay open to everyone, with no purchase. Open them for this visit.")) + "</span></span>" + ICO.chev + "</button>" : "") +
        '<p class="pt-foot">' + esc(L("Everything else in Phaistos stays free''', "Custodia's ways back, on its closed page")
    rep("  function act(what, btn, host, c, where) {\n",
        "  function act(what, btn, host, c, where) {\n    if (what === \"ways\") { WAYS = true; toast(L(\"Custodia is open for this visit, for its ways back.\")); after(); return; }\n", "Custodia's ways back, opened")
    rep("    build: '<svg ' + SV + '><path d=\"M8 6l-6 6 6 6\"/><path d=\"M16 6l6 6-6 6\"/></svg>'\n  };",
        "    build: '<svg ' + SV + '><path d=\"M8 6l-6 6 6 6\"/><path d=\"M16 6l6 6-6 6\"/></svg>',\n    custodia: '<svg ' + SV + '><path d=\"M12 3l7 3v5c0 4.5-3 8.4-7 10-4-1.6-7-5.5-7-10V6z\"/></svg>'\n  };", "Custodia's own icon, where the side bar has none")
    i = t.index(".pt-root{--pt-ink:var(--ink-1)"); j = t.index("</style>", i)
    t = t[:j] + CSS + t[j:]; notes.append("their look")
    open(p, "w", encoding="utf-8").write(t)
    print("owner412: %d changes: %s" % (len(notes), "; ".join(notes)))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])

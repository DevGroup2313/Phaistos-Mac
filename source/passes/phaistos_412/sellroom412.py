"""Phaistos 4.12: Selling these pages shown in Settings, under Ownership, without the owner key, while the version sells
nothing; the owner key's own block (make it here, or bring it in) in place of Make a key until it is on the device. In a version
that sells, the room shows only where the owner key is, as before, so a buyer never sees it.
    python3 -I sellroom412.py IN.html OUT.html"""
import sys

OWNKEY = r'''
  /* 4.12: the owner key's own block, in Selling these pages until the owner key is on this device (her words, 30 December 2026:
     "I don't have the owner's key for Phaistos so I still can't see the selling switch, I want that fixed") */
  function ownKeyHTML() {
    /* its state, then two actions as tiles of their own, each with room around it (her words, 31 December 2026: "The \"Make my
       owner key\" and \"Bring my owner key\" buttons are too close to each other and the \"Not on this device yet\" card. Please fix
       that and reshape or redesign them") */
    var act = function (id, ico, title, line) {
      return '<button type="button" class="pt-row pt-ownact" data-own="' + id + '">' + disc(ico) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L(title)) +
        '</span><span class="pt-row-s">' + esc(L(line)) + "</span></span>" + ICO.chev + "</button>";
    };
    return '<p class="pt-sub2">' + esc(L("Your owner key")) + "</p>" +
      '<div class="pt-ownkey"><div class="pt-got pt-ownnone">' + disc(ICO.seal) + '<span class="pt-row-w"><span class="pt-row-t">' + esc(L("Not on this device yet")) + '</span><span class="pt-row-s">' +
      esc(L("Keys for buyers are signed with your owner key. Make it here, or bring in the one you keep.")) + "</span></span></div>" +
      '<div class="pt-ownacts">' + act("newkey", ICO.key, "Make my owner key", "A new key, locked with a password you choose") +
      act("bring", ICO.file, "Bring in my owner key", "The key file you already keep") + "</div></div>" +
      '<p class="pt-note pt-ownfoot">' + esc(L("Your owner key is a file that only you keep, locked with a password you choose. Phaistos never sends it anywhere. The version of Phaistos that begins selling carries its public part, so the keys you sign open the pages on your buyers’ devices.")) + "</p>";
  }
'''


OWNKEY_CSS = """
/* 4.12: the owner key's block: its state, then its two actions as tiles of their own, with room between them and around them */
.pt-ownkey{display:grid;gap:20px;margin:8px 0 4px}
.pt-ownacts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.pt-ownacts .pt-row{margin:0;min-height:78px;padding:16px 18px}
.pt-ownfoot{margin-top:18px}
@media (max-width:860px){.pt-ownacts{grid-template-columns:1fr}}
"""


def patch(t):
    notes = []
    def rep(old, new, what):
        n = t.count(old)
        if n != 1:
            raise SystemExit("%s: found %d times, not once" % (what, n))
        notes.append(what)
        return t.replace(old, new)
    t = rep('w.innerHTML = top + (OWN ? ownHTML() : "");', 'w.innerHTML = top + ((OWN || !SHEET.selling) ? ownHTML() : "");', "the room shows while nothing is sold")
    t = rep('\'<p class="pt-sub2">\' + esc(L("Make a key")) + \'</p><div class="pt-make">', '(OWN ? \'<p class="pt-sub2">\' + esc(L("Make a key")) + \'</p><div class="pt-make">', "Make a key only with the owner key")
    t = rep('esc(L("Remove my owner key from this device")) + "</button></div></div>";', 'esc(L("Remove my owner key from this device")) + "</button></div>" : ownKeyHTML()) + "</div>";', "the owner key's block without it")
    t = rep("  function draft(fn) {", OWNKEY.lstrip("\n") + "  function draft(fn) {", "the owner key's block")
    t = rep("    if (BUYER && OWN) return !openBy(pg);", "    if (BUYER && (OWN || !SHEET.selling)) return !openBy(pg);", "a buyer's view without the key, while nothing is sold")
    t = rep("  function selling() { return !!SHEET.selling || (BUYER && !!OWN); }", "  function selling() { return !!SHEET.selling || (BUYER && (!!OWN || !SHEET.selling)); }", "selling() in a buyer's view")
    t = rep('    if (o === "buyer") { BUYER = !!t.checked && !!OWN; after(); return; }', '    if (o === "buyer") { BUYER = !!t.checked && (!!OWN || !SHEET.selling); after(); return; }', "the buyer switch without the key")
    i = t.index(".pt-root{--pt-ink:var(--ink-1)")
    j = t.index("</style>", i)
    t = t[:j] + OWNKEY_CSS + t[j:]
    notes.append("the owner key's look")
    return t, notes


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    t, notes = patch(open(src, encoding="utf-8").read())
    open(dst, "w", encoding="utf-8").write(t)
    print("; ".join(notes))

"""Phaistos 4.08 (30 December 2026): three keys that rise under the pointer, the owner's choice on the preview.

The owner asked (29 December 2026), of the keys that only changed colour under the pointer: "I want to see them and the different
animations before I choose". On the preview (today's look beside options A, B and C, by Day and by Night) she chose B for Phaistos,
"B, like other tabs", and wrote: "I approve of the preview, please build it into the app".

Option B, as the preview drew it, in Phaistos's own values:
  - The chosen tab, on every page with tabs: it rises 2 pixels under the pointer with a deeper shadow, as the other tabs do, and
    seats 1 pixel down when pressed. Its face, edge, ink and underline stay its own (the palette's key, by Day and by Night).
  - The conversation's title: a plain raised plate comes up under it, the unchosen tab's own face, edge and raised shadow, 2 pixels
    up; it seats when pressed, and pressing it still renames the conversation. At rest it keeps its place exactly (a clear edge of
    1 pixel takes the place of 1 pixel of its padding). As in the preview, the plate hugs the title's words: on Chat the title no
    longer stretches across the bar (the Code page's title already did not), and the empty space after it is the bar's own spacer,
    so every other key stays where it was. Where the bar is tight and the title has a row of its own, nothing changes.
  - The memory gauge in the box where you write: it rises 2 pixels on the tab's face, its words in the deeper ink, with a small
    shadow of its own, and seats when pressed; pressing it still opens its Context card (what fills the memory, and Compact now).
Each is calm at rest. Each wears its own Day look and its own Night look: by Night the navy of every palette but Blush, and Blush by
Night in its wine. Minimal motion, and a device that asks for less motion, keep the shadows and drop the movement; Flat depth keeps
Phaistos's flat shadows. A touch screen shows the press, and no lift is left behind after a tap.

usage: python3 keys408.py <phaistos.html>   (writes the page in place; reads nothing else)"""
import sys

CSS = r"""
/* Phaistos 4.08 (30 December 2026): the chosen tab, the conversation's title and the memory gauge rise under the pointer, the
   owner's choice B on the preview ("B, like other tabs"). Calm at rest; each seats when pressed. Day here; Night and Blush by
   Night below; Flat depth, Minimal motion and less motion at the end. */
:root{
 --phx408-on-hi:inset 0 1px 0 #ffffff,inset 0 -1.5px 0 rgba(176,136,44,.12),0 4px 0 rgba(160,120,32,.28),0 10px 17px rgba(80,60,15,.13),0 20px 34px rgba(80,60,15,.09);
 --phx408-on-seat:inset 0 1px 0 #ffffff,inset 0 -1.5px 0 rgba(176,136,44,.12),0 1px 0 rgba(160,120,32,.26),0 3px 6px rgba(80,60,15,.1);
 --phx408-seat:inset 0 -1.5px 0 rgba(60,50,30,.13),0 1px 0 rgba(60,50,30,.25),0 2px 3px rgba(60,50,30,.14);
 --phx408-pill-hi:inset 0 -1px 0 rgba(60,50,30,.1),0 2.5px 0 rgba(60,50,30,.24),0 5px 8px rgba(60,50,30,.16),0 10px 16px rgba(60,50,30,.1);
 --phx408-pill-seat:inset 0 1px 2px rgba(60,50,30,.16)}
html body[data-theme="night"]{
 --phx408-on-hi:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -1.5px 0 rgba(2,7,16,.3),0 3.5px 0 #030d1e,0 11px 20px rgba(2,7,16,.52),0 22px 38px rgba(2,7,16,.42);
 --phx408-on-seat:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -1.5px 0 rgba(2,7,16,.3),0 1px 0 #030d1e,0 3px 7px rgba(2,7,16,.45);
 --phx408-seat:inset 0 1px 0 rgba(255,255,255,.06),inset 0 -1px 0 rgba(5,14,31,.45),0 1px 0 rgba(5,14,31,.75),0 2px 3px rgba(5,14,31,.45);
 --phx408-pill-hi:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -1px 0 rgba(5,14,31,.4),0 2.5px 0 rgba(5,14,31,.75),0 5px 8px rgba(5,14,31,.5),0 10px 16px rgba(5,14,31,.36);
 --phx408-pill-seat:inset 0 1px 3px rgba(2,7,16,.6)}
html[data-phx-pal="blush"] body[data-theme="night"]{
 --phx408-on-hi:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -1.5px 0 rgba(9,1,1,.3),0 3.5px 0 #110203,0 11px 20px rgba(9,1,1,.52),0 22px 38px rgba(9,1,1,.42);
 --phx408-on-seat:inset 0 1px 0 rgba(255,255,255,.08),inset 0 -1.5px 0 rgba(9,1,1,.3),0 1px 0 #110203,0 3px 7px rgba(9,1,1,.45);
 --phx408-seat:inset 0 1px 0 rgba(255,255,255,.06),inset 0 -1px 0 rgba(18,2,3,.45),0 1px 0 rgba(18,2,3,.75),0 2px 3px rgba(18,2,3,.45);
 --phx408-pill-hi:inset 0 1px 0 rgba(255,255,255,.07),inset 0 -1px 0 rgba(18,2,3,.4),0 2.5px 0 rgba(18,2,3,.75),0 5px 8px rgba(18,2,3,.5),0 10px 16px rgba(18,2,3,.36);
 --phx408-pill-seat:inset 0 1px 3px rgba(9,1,1,.6)}
html body[data-depth="flat"]:not(#phx408){--phx408-on-hi:var(--px-key-pop);--phx408-pill-hi:var(--pop-hi);--phx408-seat:var(--pop);--phx408-pill-seat:var(--pop)}
html body #page-chat .chat-top > #ccTitle{flex-grow:0}
.cc-title:not(#phx408){border:1px solid transparent;padding:5px 8px;
 transition:transform .16s var(--spring,cubic-bezier(.34,1.3,.64,1)),box-shadow .16s ease,border-color .15s ease,color .15s ease}
.ing-mem-pill:not(#phx408){transition:transform .16s var(--spring,cubic-bezier(.34,1.3,.64,1)),box-shadow .16s ease,border-color .15s ease,color .15s ease}
@media (hover:hover){
 html body .rm-tab[aria-selected="true"]:not(#phx408):hover,html body .rm-tab.on:not(#phx408):hover{transform:translateY(-2px) !important;
  box-shadow:inset 0 -2px 0 var(--px-acc),var(--phx408-on-hi) !important}
 .cc-title:not(#phx408):hover{background:linear-gradient(180deg,var(--card-hi),var(--card-lo));border-color:var(--hairline);
  box-shadow:var(--pop-hi,var(--pop));transform:translateY(-2px)}
 .ing-mem-pill:not(#phx408):hover{background:linear-gradient(180deg,var(--card-hi),var(--card-lo));color:var(--ink-1);
  box-shadow:var(--phx408-pill-hi);transform:translateY(-2px)}
}
html body .rm-tab[aria-selected="true"]:not(#phx408):active,html body .rm-tab.on:not(#phx408):active{transform:translateY(1px) !important;
 box-shadow:inset 0 -2px 0 var(--px-acc),var(--phx408-on-seat) !important;transition-duration:.06s}
.cc-title:not(#phx408):active{background:linear-gradient(180deg,var(--card-hi),var(--card-lo));border-color:var(--hairline);
 box-shadow:var(--phx408-seat);transform:translateY(1px);transition-duration:.06s}
.ing-mem-pill:not(#phx408):active{background:linear-gradient(180deg,var(--card-hi),var(--card-lo));color:var(--ink-1);
 box-shadow:var(--phx408-pill-seat);transform:translateY(1px);transition-duration:.06s}
html body[data-motion="minimal"] .rm-tab[aria-selected="true"]:not(#phx408):is(:hover,:active),
html body[data-motion="minimal"] .rm-tab.on:not(#phx408):is(:hover,:active),
html body[data-motion="minimal"] .cc-title:not(#phx408):is(:hover,:active),
html body[data-motion="minimal"] .ing-mem-pill:not(#phx408):is(:hover,:active){transform:none !important}
@media (prefers-reduced-motion:reduce){
 html body .rm-tab[aria-selected="true"]:not(#phx408):is(:hover,:active),html body .rm-tab.on:not(#phx408):is(:hover,:active),
 html body .cc-title:not(#phx408):is(:hover,:active),html body .ing-mem-pill:not(#phx408):is(:hover,:active){transform:none !important}
}
"""

MARK = '<style id="phx-408-keys">'


def main(p):
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        raise SystemExit("the keys of 4.08 are already in the page")
    for need in ('html body .rm-tab[aria-selected="true"],html body .rm-tab.on,html body .rm-tab.ph-keyfix[aria-selected="true"]{',
                 'html body #page-chat #ccTitle{min-width:110px;flex:1 1 auto;', '#page-chat .chat-card.r215-tight #ccTitle{flex:1 1 calc(100% - 60px);',
                 '.cc-title:hover{background:rgba(var(--fam-rgb),.06)}', '.ing-mem-pill{display:inline-flex;',
                 'p.id="ingMemPill";p.className="ing-mem-pill";', 't=el("button","cc-title");t.id="ccTitle";'):
        if need not in s:
            raise SystemExit("a part the keys stand on is not in the page as expected: " + need[:60])
    k = s.rfind("</body>")
    if k < 0 or s[k:].replace("\n", "").replace("\r", "").replace(" ", "") != "</body></html>":
        raise SystemExit("the page does not end with </body></html>")
    s = s[:k] + MARK + CSS + "</style>\n" + s[k:]
    open(p, "w", encoding="utf-8").write(s)
    print("keys408: the chosen tab, the conversation's title and the memory gauge rise under the pointer (%d bytes of style)" % len(CSS))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])

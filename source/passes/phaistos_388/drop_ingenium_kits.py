"""The first step of Phaistos 3.88 (27 December 2026; phaistos388.py runs it): its pages no longer carry a store of Ingenium's build kits.

The owner's rule of 27 December 2026, that each app stands on its own: "I want my apps to not have any dependencies on any other apps,
not even the ones that I make." Every Phaistos page (the Mac's, the Windows's, the Fire tablet's, the iPhone's and iPad's) carries a kit
store: the block <script id="ingenium-kit-bundle">, with its text at the page's end as ing-tail:ingenium-kit-bundle (about 4.9 MB),
holding the build files of Ingenium's own Fire, Mac and Windows apps. It reached Phaistos inside the Ingenium Gift edition that Phaistos's
page is made from (make/make_phaistos.py kept it). It is the builder's store, and Phaistos shows no page that builds: its side bar keeps
Home, Chat, Code, the browser, Models, Blend, the Guide, Settings and Instrumenta (make/runtime.js, KEEP). So it is never used. The phone
and tablet apps already leave it out (tools/app_page.py), so their installed page is byte for byte the same with it or without it; the
Mac and Windows apps lose an unused block.

    python3 drop_ingenium_kits.py <phaistos.html as it is> <phaistos.html next>

A page with no kit store comes out unchanged.
"""
import re
import sys

TAG = re.compile(r'\n?<script id="(?:ing-tail:)?ingenium-kit-bundle"[^>]*>[\s\S]*?</script>')
LEFT = re.compile(r'<script id="(?:ing-tail:)?ingenium-kit-bundle"')


def apply(page):
    """the page without the kit store, and how many of its blocks were taken out"""
    out, n = TAG.subn("", page)
    if LEFT.search(out):
        raise SystemExit("drop_ingenium_kits: a block of the kit store is left; nothing was written")
    if not out.rstrip().endswith("</html>"):
        raise SystemExit("drop_ingenium_kits: the page did not survive; nothing was written")
    return out, n


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    page = open(sys.argv[1], encoding="utf-8").read()
    out, n = apply(page)
    with open(sys.argv[2], "w", encoding="utf-8", newline="") as f:
        f.write(out)
    print("%s: %d blocks of the kit store taken out, %d bytes fewer" % (sys.argv[2], n, len(page.encode("utf-8")) - len(out.encode("utf-8"))))

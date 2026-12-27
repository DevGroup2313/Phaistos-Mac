"""Phaistos 3.7 (29 November 2026): Phaistos's computer apps made again from Ingenium's current launcher and build files.

Her words: "the app does not always open and I have to force quit it a bunch of times and even restart my laptop for the introduction
door to finally load. The loading page just stays stuck". Found: Phaistos's launcher (phaistos_app.py) and its build files were an old
snapshot from Ingenium 3.12, about 5,000 of the 22,000 lines Ingenium's launcher has now, without any of the later fixes to starting and
quitting (the window that comes back to its place, the watchdog of a page that does not load, the safe graphics after a bad ending, the
one copy at a time, the app that always quits); and it served the page at Ingenium's own address, 127.0.0.1:17953. On a computer with
Ingenium open, Phaistos could not have that address: it waited, opened on another address without its saved work, or Ingenium, seeing
the word "Ingenium" in Phaistos's page, took it for itself and closed (Ingenium 8.19, desktop/app_port_819.py, now reads the app's own
name instead).

This copies Ingenium's launcher (from the Mac mini's repository for the Mac, from the HP Windows repository for Windows, where the Mac's
own Refresh menu is not), its build spec, and the packages its build installs, into Phaistos's repositories, renamed for Phaistos:

  - its own address: 127.0.0.1:17973 (and the ten after it), never Ingenium's 17953 to 17963; its saved work comes with it, since the
    page's desk is kept on the disk as well (desk.json, read back when the web view's own store at a new address is empty);
  - its own page, pictures and logs: phaistos.html, phaistos.png and phaistos.icns, ~/Library/Logs/Phaistos, phaistos_crash.log;
  - its own name wherever the app speaks (Refresh Phaistos, Quit Phaistos, the messages it shows), from app.json as before;
  - no purple: the window's colour while the page opens is Phaistos's own ground, and every colour the launcher's own pages write is
    moved to Phaistos's palette (no_purple.py), as the page's are;
  - nothing of its owner's: no owner keys (Ingenium's launcher carries the public halves of hers), and no Mac key helper;
  - what stays Ingenium's on purpose: the words two apps of the family speak to each other when one lends its models to another (the
    hello's "app": "Ingenium", the /ingenium/... addresses, the X-Ingenium-... headers), the names of the page's own parts it reads
    (ingenium-engine-wasm and the rest), and the labels of the seals, so Phaistos still borrows a model from her Mac mini.

    python3 refresh_apps.py            (the repositories side by side under /home/user, as release.py names them)

27 December 2026: an optional step, kept in Phaistos's own repository (source/make) since the owner's rule that each app stands on its
own. It reads Ingenium's repositories by its nature (it brings in a newer copy of something Ingenium has), and Phaistos never needs it
to be built: see ../README.md.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import no_purple as NP  # noqa: E402
from make_phaistos import P, by_lightness  # noqa: E402

ING = {"mac": "/home/user/Ingenium-Mac-Mini", "win": "/home/user/Ingenium-HPWindows"}
PHX = {"mac": "/home/user/Phaistos-Mac", "win": "/home/user/Phaistos-Windows"}
PORT, PORT_END = 17973, 17984          # Ingenium: 17953 to 17963 (range end 17964)
GROUND = P["bg"]                        # the window's colour while the page opens: Phaistos's own ground

# the words of the family's own protocol, kept as they are (each found once or more in Ingenium's launcher)
KEEP = ['"app": "Ingenium"', '.get("app") != "Ingenium"', '.get("app") == "Ingenium"', 'server_version = "Ingenium"', '"by": "Ingenium"',
        '"User-Agent": "Ingenium"', '"-A", "Ingenium"',
        '{"Ingenium": "Phaistos", "Phaistos": "Ingenium"}']  # 8.65 (app_sib_865.py): each app names the other
FILES = [("ingenium_window.html", "phaistos_window.html"), ("ingenium.html", "phaistos.html"), ("ingenium.png", "phaistos.png"),
         ("ingenium.icns", "phaistos.icns"), ("ingenium_crash.log", "phaistos_crash.log"), ("ingenium_diag.txt", "phaistos_diag.txt"),
         ("ingenium_session.flag", "phaistos_session.flag"), ("ingenium_start.flag", "phaistos_start.flag"),
         ("ingenium_lite_windows.flag", "phaistos_lite_windows.flag"), (".ingenium_write_test", ".phaistos_write_test"),
         ("ingenium_safe_graphics", "phaistos_safe_graphics")]


def once(s, old, new, what, n=1):
    c = s.count(old)
    if c != n:
        sys.exit("refresh_apps.py: %s: found %d times, not %d" % (what, c, n))
    return s.replace(old, new)


def launcher(s):
    """Ingenium's launcher, as Phaistos's"""
    if "_port_819" not in s or "_links_819" not in s:
        sys.exit("refresh_apps.py: Ingenium's launcher is older than 8.19 (apply release.py desktop first)")
    marks = {}
    for i, k in enumerate(KEEP):
        if k in s:
            m = "\u0000KEEP%d\u0000" % i
            marks[m] = k
            s = s.replace(k, m)
    s = s.replace("Ingenium's", "Phaistos's")
    s = re.sub(r"(?<![-\w])Ingenium(?![-\w])", "Phaistos", s)
    for m, k in marks.items():
        s = s.replace(m, k)
    for a, b in FILES:
        s = s.replace(a, b)
    # its own address
    s = once(s, "for port in list(range(17953, 17964)) + [0]:", "for port in list(range(%d, %d)) + [0]:" % (PORT, PORT_END), "the address's range")
    s = s.replace("17953", str(PORT))
    # its own logs folder (the defaults above already read Phaistos)
    s = once(s, 'd = os.path.join(os.path.expanduser("~"), "Library", "Logs", "Phaistos")',
             'd = os.path.join(os.path.expanduser("~"), "Library", "Logs", APP_FOLDER)', "the logs folder")
    # the window's colour while the page opens
    s = once(s, 'ACCENT_AMETHYST = "#6a3fb5"   # the Phaistos jewel purple',
             'ACCENT_AMETHYST = "%s"   # Phaistos 3.7: its own ground while the page opens (the name kept for the code that reads it)' % GROUND,
             "the window's colour")
    # nothing of its owner's
    s, n1 = re.subn(r'^_SELF_RELEASE = "[0-9.]*"  # ING-SELF-RELEASE$', '_SELF_RELEASE = ""  # ING-SELF-RELEASE', s, flags=re.M)
    s, n2 = re.subn(r'^_SELF_KEYS = \[.*\]  # ING-SELF-KEYS$', '_SELF_KEYS = []  # ING-SELF-KEYS', s, flags=re.M)
    if n1 != 1 or n2 != 1:
        sys.exit("refresh_apps.py: the release or the owner keys were not found once (%d, %d)" % (n1, n2))
    # no purple in the launcher's own pages either
    pal = NP.Palette(lambda L: by_lightness(P, L))
    s = NP.text(s, pal)
    left = NP.check(s)
    if left:
        for what, at in left[:20]:
            print("  purple left: %s at %d: %s" % (what, at, s[max(0, at - 60):at + 40].replace("\n", " ")))
        sys.exit("refresh_apps.py: %d purples left in the launcher" % len(left))
    # what must not be in it
    for w in ("lakay", "clavis"):
        if re.search(r"(?<![a-z0-9])%s" % w, s.lower()):
            print("refresh_apps.py: note: the launcher names %s (Ingenium's own launcher does)" % w)
    if "17953" in s or "ingenium.html" in s:
        sys.exit("refresh_apps.py: Ingenium's address or page is still named in Phaistos's launcher")
    return s


def spec(s, win=False):
    """Ingenium's build spec, as Phaistos's"""
    for a, b in (("ingenium_app.py", "phaistos_app.py"), ("ingenium.html", "phaistos.html"), ("ingenium.png", "phaistos.png"),
                 ("ingenium.icns", "phaistos.icns"), ("ingenium.ico", "phaistos.ico"), ("com.yannieforest.ingenium", "com.yannieforest.phaistos")):
        s = s.replace(a, b)
    s = s.replace("Ingenium's", "Phaistos's")
    s = re.sub(r"(?<![-\w])Ingenium(?![-\w])", "Phaistos", s)
    from make_phaistos import VERSION   # 3.8: the version of the Phaistos being built, never a number written here
    s = re.sub(r"'INGENIUM_VERSION', '[0-9.]+'", "'INGENIUM_VERSION', '%s'" % VERSION, s)
    return s


def write(path, text, mode=None):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != text:
        open(path, "w", encoding="utf-8", newline="").write(text)
        print("  written:", path, "(%d lines)" % text.count("\n"))
    if mode:
        os.chmod(path, mode)


def pip_line(s, what):
    """the packages Ingenium's current launcher needs, beside the ones Phaistos's build installed already"""
    if "dulwich==" in s and "cryptography==" in s:
        return s
    s2, n = re.subn(r"(pip install --disable-pip-version-check pyinstaller==[0-9.]+ pywebview==[0-9.]+(?: pythonnet==[0-9.]+)? certifi)(\s*$)",
                    r"\1 dulwich==0.22.8 cryptography==48.0.1\2", s, flags=re.M)
    if n != 1:
        sys.exit("refresh_apps.py: %s: the pip line was not found once (%d)" % (what, n))
    return s2


def own_number(s, what):
    """3.7: each build is numbered as Phaistos (3.7.<day>.<run>), never 3.12 (the version of the old launcher it was made from)"""
    from make_phaistos import VERSION
    s2, n = re.subn(r'((?:\bV=|INGENIUM_VERSION=|INGENIUM_BUILD=)"?)[0-9]+(?:\.[0-9]+)*(\.\$\(date)', lambda m: m.group(1) + VERSION + m.group(2), s)
    if n < 1:
        sys.exit("refresh_apps.py: %s: no build number found" % what)
    return s2


def tabs_822(launcher_text, k):
    """Ingenium 8.22 (desktop/app_tabs_822.py): where the launcher carries the browser, its engine (ing_tabs.py) stands beside it"""
    if "_tabs_822" not in launcher_text:
        return
    src = os.path.join(ING[k], "ing_tabs.py")
    if not os.path.exists(src):
        sys.exit("refresh_apps.py: the launcher carries the browser but %s has no ing_tabs.py" % ING[k])
    write(os.path.join(PHX[k], "ing_tabs.py"), open(src, encoding="utf-8").read())


def main():
    print("Phaistos's computer apps from Ingenium's current launcher:")
    # the Mac
    s = launcher(open(os.path.join(ING["mac"], "ingenium_app.py"), encoding="utf-8").read())
    write(os.path.join(PHX["mac"], "phaistos_app.py"), s)
    tabs_822(s, "mac")
    write(os.path.join(PHX["mac"], "phaistos.spec"), spec(open(os.path.join(ING["mac"], "ingenium.spec"), encoding="utf-8").read()))
    wf = os.path.join(PHX["mac"], ".github", "workflows", "build-mac.yml")
    write(wf, own_number(pip_line(open(wf, encoding="utf-8").read(), "build-mac.yml"), "build-mac.yml"))
    # Windows
    s = launcher(open(os.path.join(ING["win"], "ingenium_app.py"), encoding="utf-8").read())
    write(os.path.join(PHX["win"], "phaistos_app.py"), s)
    tabs_822(s, "win")
    write(os.path.join(PHX["win"], "phaistos_win.spec"), spec(open(os.path.join(ING["win"], "ingenium_win.spec"), encoding="utf-8").read(), True))
    wf = os.path.join(PHX["win"], ".github", "workflows", "build-windows.yml")
    write(wf, own_number(pip_line(open(wf, encoding="utf-8").read(), "build-windows.yml"), "build-windows.yml"))
    # the tablet's build is numbered as Phaistos too
    wf = "/home/user/Phaistos-Fire-Tab/.github/workflows/build-android.yml"
    if os.path.exists(wf):
        t = open(wf, encoding="utf-8").read()
        if re.search(r'(?:\bV=|INGENIUM_VERSION=|INGENIUM_BUILD=)"?[0-9]+(?:\.[0-9]+)*\.\$\(date', t):
            write(wf, own_number(t, "build-android.yml"))
    print("done")


if __name__ == "__main__":
    main()

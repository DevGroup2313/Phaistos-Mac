"""Phaistos 4.06: Blender 5.0, 5.1 and 5.2 on Opes, each its own copy beside Blender 5.3 and Blender 4.5 LTS, on a Mac with Apple
silicon (the computer's side; the page's side is opes_page406.py).

Her words (21 December 2026): "I want you build Blender 5.0 to 5.3 into the Mac mini since it can run it". Asked whether Opes should keep
only 5.3.1, the newest, or also add 5.0, 5.1 and 5.2, her answer (29 December 2026): "I want all of them added and any other tool or
ressources, plugins, connectors or app that would further improve and enhance both the Opes pages". This is Phaistos's own copy of that
work: it reads nothing of another app.

The newest release of each line, read on 29 December 2026 from Blender's own lists (download.blender.org/release/Blender5.N/: the size of
each file from the folder's list, its SHA-256 from blender-<version>.sha256 beside it):
  Blender 5.0  5.0.1 (16 December 2025)   blender-5.0.1-macos-arm64.dmg  318,854,192 bytes
  Blender 5.1  5.1.2 (19 May 2026)        blender-5.1.2-macos-arm64.dmg  335,350,362 bytes
  Blender 5.2  5.2.6 (15 December 2026)   blender-5.2.6-macos-arm64.dmg  346,317,787 bytes

Each is got, checked, opened, rendered with and removed exactly as Blender 4.5 LTS is: from its makers' own address only, its size and
fingerprint checked and its makers' list read again, the disk image opened read-only and Blender.app copied out with ditto, its makers'
signature checked (codesign --verify --deep --strict), then it must start (blender --version) or nothing is kept. Each keeps its own
folder, tools/blender5N/<version>, and its own settings and add-ons, tools/blender5N/user (BLENDER_USER_RESOURCES), so no two Blenders
read each other's settings, and a Blender she installed herself is never touched. Removing one takes its folder.

They are offered on a Mac with Apple silicon only, as she asked: on any other computer Opes does not list them (Blender's lists of 5.0
to 5.3 hold no Intel Mac build; Windows keeps Blender 5.3 and 4.5 LTS as before). Newer, on her press, looks within each one's own line
only (5.2 to 5.2.x), as Blender 4.5 LTS keeps to 4.5. Room, Clear, add-ons and scenes know each of them by name.

    python3 -I blenders406.py <repo>/phaistos_app.py      (after opes_app399.py: Opes's programs beside Blender)
Test: python3 -I t_blenders406.py <phaistos_app.py patched by this> [--real]   (--real: Blender 5.0 got for real, on Linux)"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_BL_OWN_908" in s:
    print("already patched", p)
    sys.exit(0)
if "_OPES_PROGS_904" not in s:
    sys.exit("%s: opes_app399.py first (Opes's programs beside Blender)" % p)

# the three Blenders: their makers' own builds for a Mac with Apple silicon, with their size and fingerprint
rep('''    "mpfb": {"name": "MPFB", "needs": "blender"''', '''    # Phaistos 4.06: Blender 5.0, 5.1 and 5.2, each its own copy, on a Mac with Apple silicon only (her answer, 29 December 2026: "I want all
    # of them added"); the newest release of each line, read on 29 December 2026 from download.blender.org/release/Blender5.N/ and
    # blender-<version>.sha256 beside it
    "blender50": {"name": "Blender 5.0", "only": "mac-arm64", "hosts": ("download.blender.org",), "builds": {
        "mac-arm64": ("5.0.1", "https://download.blender.org/release/Blender5.0/blender-5.0.1-macos-arm64.dmg", 318854192,
                      "102a81ddee5346c96339c6a529069a2d52df05f330eb9bfd431c8dd79fb4afb6")}},
    "blender51": {"name": "Blender 5.1", "only": "mac-arm64", "hosts": ("download.blender.org",), "builds": {
        "mac-arm64": ("5.1.2", "https://download.blender.org/release/Blender5.1/blender-5.1.2-macos-arm64.dmg", 335350362,
                      "f104ffee2ba6aee32328e5c203b7e4608d8a1745f7bbcf2766f3b9777e8fbe17")}},
    "blender52": {"name": "Blender 5.2", "only": "mac-arm64", "hosts": ("download.blender.org",), "builds": {
        "mac-arm64": ("5.2.6", "https://download.blender.org/release/Blender5.2/blender-5.2.6-macos-arm64.dmg", 346317787,
                      "443a85db32d012141f7420a656f6eea6199a93e29fa32d306de087bb4b48abde")}},
    "mpfb": {"name": "MPFB", "needs": "blender"''')

# the Blenders that keep a copy of their own, and the folder and name a key means
rep('''def _tools_rec_866(tid):''', '''# Phaistos 4.06: every Blender that keeps a copy of its own beside Blender (5.3): its folder is its key (tools/<key>/<version>, tools/<key>/user)
_BL_OWN_908 = {"blender45": "Blender 4.5 LTS", "blender50": "Blender 5.0", "blender51": "Blender 5.1", "blender52": "Blender 5.2"}


def _bl_dir_908(tid):
    """Phaistos 4.06: the folder of the Blender a key means: a Blender with a copy of its own, its own folder; any other key, Blender's."""
    return tid if tid in _BL_OWN_908 else "blender"


def _bl_name_908(tid):
    return _BL_OWN_908.get(tid, "Blender")


def _tools_rec_866(tid):''')

# its own settings folder
rep('''    user = _tools_dir_847() / ("blender45" if tid == "blender45" else "blender") / "user"''',
    '''    user = _tools_dir_847() / _bl_dir_908(tid) / "user"   # Phaistos 4.06: each Blender with a copy of its own, its own settings''')

# what is offered: a Blender kept for one kind of computer only is not listed on any other
rep('''            tools[tid] = e
''', '''            if t.get("only") and t["only"] != plat:
                continue   # Phaistos 4.06: Blender 5.0, 5.1 and 5.2 are kept on a Mac with Apple silicon only; elsewhere Opes does not list them
            tools[tid] = e
''')
rep('''    if not b:
        return {"ok": False, "why": "its makers publish no copy for this computer"}
    if tid == "blender45" and plat == "mac-x64":''', '''    if t.get("only") and t["only"] != plat:
        return {"ok": False, "why": "Opes keeps %s on a Mac with Apple silicon only" % t["name"]}
    if not b:
        return {"ok": False, "why": "its makers publish no copy for this computer"}
    if tid == "blender45" and plat == "mac-x64":''')

# its makers' list read again, and its folder
rep('''        if tid in ("blender", "blender45"):
            text = _tools_small_get_847(''', '''        if tid == "blender" or tid in _BL_OWN_908:
            text = _tools_small_get_847(''')
rep('''    dest = root / ("blender45" if tid == "blender45" else "blender") / version''', '''    dest = root / _bl_dir_908(tid) / version''')

# opening: the Blender the key names
rep('''    use, b = _tools_rec_866("blender45" if tid == "blender45" else "blender")
    if not b:
        return {"ok": False, "why": ("Blender 4.5 LTS" if tid == "blender45" else "Blender") + " is not kept on this computer yet"}''',
    '''    use, b = _tools_rec_866(tid if tid in _BL_OWN_908 else "blender")
    if not b:
        return {"ok": False, "why": _bl_name_908(tid) + " is not kept on this computer yet"}''')

# removing: its own folder only
rep('''folder = root / "blender45" if tid == "blender45" else root / "blender" if tid == "blender" else''',
    '''folder = root / tid if tid in _BL_OWN_908 else root / "blender" if tid == "blender" else''')

# rendering: with the Blender she chose
rep('''        want = "blender45" if isinstance(opts, dict) and opts.get("tool") == "blender45" else "blender"
        use, b = _tools_rec_866(want)
        if not b:
            return {"ok": False, "why": ("Blender 4.5 LTS" if want == "blender45" else "Blender") + " is not kept on this computer yet"}''',
    '''        want = opts.get("tool") if isinstance(opts, dict) and opts.get("tool") in _BL_OWN_908 else "blender"
        use, b = _tools_rec_866(want)
        if not b:
            return {"ok": False, "why": _bl_name_908(want) + " is not kept on this computer yet"}''')

# add-ons and scenes: the Blender asked for; else Blender, else the newest kept of 5.2, 5.1 and 5.0, else 4.5 LTS
rep('''    if tid in ("blender", "blender45"):
        return _tools_rec_866(tid)''', '''    if tid == "blender" or tid in _BL_OWN_908:
        return _tools_rec_866(tid)''')
rep('''    return _tools_rec_866("blender45")
''', '''    for own in ("blender52", "blender51", "blender50"):   # Phaistos 4.06: else the newest of Blender 5.2, 5.1 and 5.0 kept here
        use, b = _tools_rec_866(own)
        if b:
            return use, b
    return _tools_rec_866("blender45")
''')
rep('''    return _tools_dir_847() / ("blender45" if use == "blender45" else "blender") / "user" / "extensions" / "user_default"''',
    '''    return _tools_dir_847() / _bl_dir_908(use) / "user" / "extensions" / "user_default"''')
rep('''        want = o.get("tool") if o.get("tool") in ("blender", "blender45") else None''',
    '''        want = o.get("tool") if (o.get("tool") == "blender" or o.get("tool") in _BL_OWN_908) else None''')

# room and clear: each Blender's folder by its name
rep('''        for tid, name in (("blender", "Blender"), ("blender45", "Blender 4.5 LTS")) + tuple((k, v["name"]) for k, v in _OPES_PROGS_904.items()):''',
    '''        for tid, name in (("blender", "Blender"),) + tuple(_BL_OWN_908.items()) + tuple((k, v["name"]) for k, v in _OPES_PROGS_904.items()):''')
rep('''        for tid in ("blender", "blender45") + tuple(_OPES_PROGS_904):''',
    '''        for tid in ("blender",) + tuple(_BL_OWN_908) + tuple(_OPES_PROGS_904):''')

# newer, on her press: each Blender with a copy of its own looks within its own line only
rep('''    for tid in ("blender", "blender45"):
        r = kept.get(tid)''', '''    for tid in ("blender",) + tuple(_BL_OWN_908):
        r = kept.get(tid)''')
rep('''            if tid == "blender45" or plat == "mac-x64":''', '''            if tid in _BL_OWN_908 or plat == "mac-x64":   # Phaistos 4.06: 4.5 LTS keeps to 4.5, 5.0 to 5.0, 5.1 to 5.1, 5.2 to 5.2''')
rep('''"name": "Blender 4.5 LTS" if tid == "blender45" else "Blender", "have": have''', '''"name": _bl_name_908(tid), "have": have''')
rep('''        for use in ("blender", "blender45"):''', '''        for use in ("blender",) + tuple(_BL_OWN_908):''')

open(p, "w", encoding="utf-8").write(s)
print("patched", p)

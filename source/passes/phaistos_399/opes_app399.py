"""Phaistos 3.99: Opes, the programs beside Blender: Krita, Inkscape, FFmpeg and glTF Transform, each got the way
Blender is (from its makers' own list, its size and SHA-256 written here and checked, its makers' signature checked on a Mac), each in
its own folder, removed with its folder; and what Opes does with them: a film from Day to Night of a work (FFmpeg), a drawing made a
picture (Inkscape), a model made lighter for the live pages (glTF Transform), a picture opened in Krita.

Her approval (29 December 2026) of the recommendations for Opes, which named these programs: "I approve of all of your recommendations,
please build them all into both Ingenium and Phaistos and really push both apps and expand and enhance them both further".

What each list said, read on 29 December 2026:
  Krita 6.0.5      download.kde.org/stable/krita/6.0.5/ (KDE's own server; each download is sent on to one of KDE's mirrors, so here
                   any host may serve the file, and its size and fingerprint, written here from KDE's own list, decide), its .sha256
  Inkscape 1.4.4   media.inkscape.org, each file's .sha256 beside it (on Windows its signed MSI, unpacked by Windows's own msiexec /a)
  FFmpeg 9.1       FFmpeg's makers publish its source only. On Windows: the build by gyan.dev, named on FFmpeg's own download page, with
                   its .sha256. On a Mac: the builds by Martin Riedl (ffmpeg.martin-riedl.de), signed, for Apple silicon and Intel,
                   each with its .sha256 (the Mac build FFmpeg's page names, evermeet.cx, is for Intel Macs only and lists no SHA-256)
  glTF Transform 4.5.1 (MIT), from npm's own registry, run by Node.js v26.15.1 (nodejs.org, its SHASUMS256.txt), which Opes keeps
                   for it alone, in its folder
Not yet: Godot 4.8 and MeshLab, whose files and fingerprints are published on GitHub alone (they come in a later build).

  tools_prog_open(tid)         a program opened (Krita, Inkscape)
  tools_work_in(wid, tid, lk)  a work's picture (by Day or by Night) opened in a program (Krita)
  tools_film(wid, o)           a film from Day to Night of a work (both its pictures), kept in the work's folder: {ok, film, bytes}
  tools_film_show(wid)         the film shown in the computer's own folder window
  tools_svg_png(path)          a drawing (SVG) made a picture (PNG, 2048 wide) beside it; asks for the drawing if no path
  tools_lighten(path)          a model (glTF or GLB) made lighter beside it (meshopt, textures as WebP); asks for it if no path

    python3 build/opes_app399.py <repo>/phaistos_app.py      (after app_opes_903.py)
Test: python3 -I t_opes399.py <phaistos_app.py patched by this> [--real]"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_OPES_PROGS_904" in s:
    print("already patched", p)
    sys.exit(0)
if "def _opes_disk_903()" not in s:
    sys.exit("%s: app_opes_903.py first" % p)

rep('''    def tools_disk(self):
        return _opes_disk_903()''', '''    def tools_disk(self):
        return _opes_disk_903()

    # 9.04: Opes, the programs beside Blender (app_opes_904.py): Krita, Inkscape, FFmpeg, glTF Transform
    def tools_prog_open(self, tid):
        return _opes_open_904(tid)

    def tools_work_in(self, wid, tid, look="day"):
        return _opes_open_with_904(tid, wid, look)

    def tools_film(self, wid, opts=None):
        return _opes_film_904(wid, opts)

    def tools_film_show(self, wid):
        return _opes_film_show_904(wid)

    def tools_svg_png(self, path=None):
        return _opes_svg_png_904(getattr(self, "_main_window", None), path)

    def tools_lighten(self, path=None):
        return _opes_lighten_904(getattr(self, "_main_window", None), path)''', n=s.count('''    def tools_disk(self):
        return _opes_disk_903()'''))

# the programs, beside Blender in Opes's own list
rep('''_TOOLS_LOCK_847 = threading.RLock()''', '''class _Hosts904(tuple):
    """9.04: the hosts a program comes from. With mirrors, any host may serve it: its size and SHA-256, written here from its makers'
    own list, decide. The first host named is the one for this computer (FFmpeg comes from one builder on a Mac, another on Windows)."""
    def __new__(cls, hosts, mirrors=False, by=None):
        o = tuple.__new__(cls, hosts)
        o.mirrors, o.by = mirrors, dict(by or {})
        return o

    def __contains__(self, h):
        return bool(h) and (self.mirrors or tuple.__contains__(self, h))

    def __getitem__(self, i):
        if i == 0 and self.by:
            try:
                h = self.by.get(_tools_plat_847())
                if h:
                    return h
            except Exception:
                pass
        return tuple.__getitem__(self, i)


_KDE_904 = "https://download.kde.org/stable/krita/6.0.5/"
_INK_904 = "https://media.inkscape.org/dl/resources/file/"
_NODE_904 = "https://nodejs.org/dist/v26.15.1/"
_OPES_PROGS_904 = {
    "krita": {"name": "Krita", "hosts": _Hosts904(("download.kde.org",), mirrors=True), "builds": {
        "mac-arm64": ("6.0.5", _KDE_904 + "krita-6.0.5-signed.dmg", 416511889, "5876ffb254b7f3b08fb7ce2849894dfe2e90d91c3fbf0ce499f76bc4396b97c6"),
        "mac-x64": ("6.0.5", _KDE_904 + "krita-6.0.5-signed.dmg", 416511889, "5876ffb254b7f3b08fb7ce2849894dfe2e90d91c3fbf0ce499f76bc4396b97c6"),
        "win-x64": ("6.0.5", _KDE_904 + "krita-x64-6.0.5.zip", 253009699, "94e980e55a3841e4b5222e283bbaa604ebb44df94aef6eceb069642e0994b484")},
        "list": "{url}.sha256", "mac": ("krita.app", "krita"), "win": "krita.exe", "cli": None},
    "inkscape": {"name": "Inkscape", "hosts": _Hosts904(("media.inkscape.org",)), "builds": {
        "mac-arm64": ("1.4.4", _INK_904 + "Inkscape-1.4.4_arm64.dmg", 156920591, "eacca94ab01e59467cdd5452a2867c3734450f9a4cfb3346956cc9b07f34f3f1"),
        "mac-x64": ("1.4.4", _INK_904 + "Inkscape-1.4.4_x86_64.dmg", 160146603, "17ff9f49b60115237cad9b60605950e26b11b04600e726a4513224aa373aee11"),
        "win-x64": ("1.4.4", _INK_904 + "inkscape-1.4.4_2026-05-05_dcaf3e7-x64.signed.msi", 138498048,
                    "25c67a2e4b8d83deade457b1291801921d3cf78c05bc0232521d52ab9a8b37ef")},
        "list": "https://media.inkscape.org/media/resources/sigs/{name}.sha256", "mac": ("Inkscape.app", "inkscape"), "win": "inkscape.exe",
        "cli": {"mac": "inkscape", "win": "inkscape.com"}, "try": (["--version"], "Inkscape")},
    "ffmpeg": {"name": "FFmpeg", "hosts": _Hosts904(("ffmpeg.martin-riedl.de", "www.gyan.dev"),
                                                    by={"mac-arm64": "ffmpeg.martin-riedl.de", "mac-x64": "ffmpeg.martin-riedl.de", "win-x64": "www.gyan.dev"}),
               "builds": {
        "mac-arm64": ("9.1", "https://ffmpeg.martin-riedl.de/download/macos/arm64/1795207104_9.1/ffmpeg.zip", 28623086,
                      "1f66e9a690a7f1c9e60b012379f8869c11818d1797f45b21dbb2f2564ba61ae1"),
        "mac-x64": ("9.1", "https://ffmpeg.martin-riedl.de/download/macos/amd64/1795212433_9.1/ffmpeg.zip", 34064287,
                    "35b3d82cccc2c1d644d49d15f5e57eb913a08ef68f798042c90eecec62c51f1e"),
        "win-x64": ("9.1", "https://www.gyan.dev/ffmpeg/builds/packages/ffmpeg-9.1-essentials_build.zip", 119467219,
                    "b9bbbb3acece000cbeec994f856649354e52c773807841e78908374b24d658fd")},
        "list": "{url}.sha256", "mac": None, "win": "ffmpeg.exe", "cli": {"mac": "ffmpeg", "win": "ffmpeg.exe"},
        "try": (["-version"], "ffmpeg version")},
    "gltf": {"name": "glTF Transform", "hosts": _Hosts904(("nodejs.org",)), "builds": {
        "mac-arm64": ("4.5.1", _NODE_904 + "node-v26.15.1-darwin-arm64.tar.gz", 58495756, "61736b6519adcc3142aba5a7cffe0763cd750f96b58a27ea4c95f109d9fe6515"),
        "mac-x64": ("4.5.1", _NODE_904 + "node-v26.15.1-darwin-x64.tar.gz", 60010689, "e03baed9ebdf74d98987bff133984d3546458ace517fe6669c6e995ff0c61a32"),
        "win-x64": ("4.5.1", _NODE_904 + "node-v26.15.1-win-x64.zip", 41382715, "d2547f11d5f9b9d227c73ae32ce7c47ea9acfdf1fe77421268909c5e0c37de1e"),
        "win-arm64": ("4.5.1", _NODE_904 + "node-v26.15.1-win-arm64.zip", 36992411, "41319cc1ed09ff2ec785fcc23343867d03e9479c5ebed3546a7fa50fb220729a")},
        "list": _NODE_904 + "SHASUMS256.txt", "mac": None, "win": None, "cli": None, "node": "v26.15.1",
        "package": "@gltf-transform/cli@4.5.1"},
}
_TOOLS_847.update(_OPES_PROGS_904)
_TOOLS_LOCK_847 = threading.RLock()''')

# each program unpacked its own way; its makers' list read again; opened; removed with its folder
rep('''    if tid == "mpfb":
        return _tools_mpfb_847(part, root, say)
''', '''    if tid == "mpfb":
        return _tools_mpfb_847(part, root, say)
    if tid in _OPES_PROGS_904:
        return _opes_unpack_904(tid, version, plat, part, root, say)
''')
rep('''        elif tid == "mpfb":
            j = json.loads(''', '''        elif tid in _OPES_PROGS_904:
            return _opes_listed_904(tid, b)
        elif tid == "mpfb":
            j = json.loads(''')
rep('''    use, b = _tools_rec_866("blender45" if tid == "blender45" else "blender")
    if not b:
        return {"ok": False, "why": ("Blender 4.5 LTS" if tid == "blender45" else "Blender") + " is not kept on this computer yet"}''',
    '''    if tid in _OPES_PROGS_904:
        return _opes_open_904(tid)
    use, b = _tools_rec_866("blender45" if tid == "blender45" else "blender")
    if not b:
        return {"ok": False, "why": ("Blender 4.5 LTS" if tid == "blender45" else "Blender") + " is not kept on this computer yet"}''')
rep('''    folder = root / "blender45" if tid == "blender45" else root / "blender" if tid == "blender" else root / "blender" / "user" / "extensions" / "user_default" / "mpfb"
''', '''    folder = root / "blender45" if tid == "blender45" else root / "blender" if tid == "blender" else root / "blender" / "user" / "extensions" / "user_default" / "mpfb"
    if tid in _OPES_PROGS_904:
        folder = root / tid   # 9.04: a program's own folder, every version in it
''')
rep('''        for tid, name in (("blender", "Blender"), ("blender45", "Blender 4.5 LTS")):
            d = root / tid''', '''        for tid, name in (("blender", "Blender"), ("blender45", "Blender 4.5 LTS")) + tuple((k, v["name"]) for k, v in _OPES_PROGS_904.items()):
            d = root / tid''')
rep('''        for tid in ("blender", "blender45"):
            d = root / tid
            if not d.is_dir():
                continue
            for x in os.listdir(str(d)):''', '''        for tid in ("blender", "blender45") + tuple(_OPES_PROGS_904):
            d = root / tid
            if not d.is_dir():
                continue
            for x in os.listdir(str(d)):''')

CODE = r'''

# ---------------- 9.04: Opes, the programs beside Blender (Krita, Inkscape, FFmpeg, glTF Transform) ----------------
def _opes_listed_904(tid, b):
    """Its makers' list (or its builder's), read again now: another fingerprint for this file stops everything; a list that cannot be
    read leaves the fingerprint written here to decide alone."""
    version, url, size, sha = b
    name = url.rsplit("/", 1)[1]
    lst = _OPES_PROGS_904[tid]["list"].format(url=url, name=name)
    text = _tools_small_get_847(lst, 1 << 20).decode("utf-8", "replace")
    found = None
    for line in text.splitlines():
        parts = line.split()
        if not parts or not re.match(r"^[0-9a-fA-F]{64}$", parts[0]):
            continue
        if len(parts) == 1 or parts[-1].lstrip("*").rsplit("/", 1)[-1] == name:
            found = parts[0].lower()
            if len(parts) > 1:
                break
    if found is None:
        return "written"
    if found != sha:
        raise ValueError("the list its makers publish gives another fingerprint for this file: nothing was got")
    return "list"


def _opes_find_904(root, name):
    """The file of that name nearest the top of a folder (an archive may hold one folder of its own, or none)."""
    best = None
    for d, dirs, files in os.walk(str(root)):
        dirs.sort()
        if name in files:
            depth = os.path.relpath(d, str(root)).count(os.sep)
            if best is None or depth < best[0]:
                best = (depth, os.path.join(d, name))
    if not best:
        raise RuntimeError("the archive holds no %s" % name)
    return best[1]


def _opes_unzip_904(zpath, dest, say):
    """Every name kept inside its folder; on a Mac and Linux, a file the archive marks as a program can be run."""
    import zipfile
    root = os.path.realpath(str(dest))
    with zipfile.ZipFile(str(zpath)) as z:
        items = z.infolist()
        total = float(sum(i.file_size for i in items) or 1)
        done, last = 0, 0.0
        for i in items:
            _tools_inside_847(root, i.filename)
            out = z.extract(i, root)
            mode = (i.external_attr >> 16) & 0o777
            if mode and not sys.platform.startswith("win"):
                os.chmod(out, mode)
            done += i.file_size
            if time.time() - last > 0.3:
                last = time.time()
                say(stage="Unpacking", pct=83 + int(13 * done / total))


def _opes_untgz_904(tpath, dest, say):
    """A Mac: Node's .tar.gz unpacked as it is read, every name and link kept inside its folder."""
    import tarfile
    root = os.path.realpath(str(dest))
    with open(str(tpath), "rb") as raw, tarfile.open(fileobj=raw, mode="r|gz") as t:
        for m in t:
            _tools_inside_847(root, m.name)
            if m.issym() or m.islnk():
                _tools_inside_847(root, os.path.join(os.path.dirname(m.name), m.linkname) if m.issym() else m.linkname)
            if m.isdev():
                continue
            t.extract(m, root, set_attrs=True) if sys.version_info < (3, 12) else t.extract(m, root, filter="tar")
    say(stage="Unpacked", pct=94)


def _opes_dmg_904(dmg, dest, app_name, say):
    """A Mac: the disk image opened read-only where nobody sees it (its licence, if it shows one, agreed for the copy kept here), the
    program copied out with ditto, the image closed, and its makers' signature checked on the copy."""
    import tempfile
    say(stage="Opening the disk image", pct=83)
    mnt = tempfile.mkdtemp(prefix="opes-")
    r = subprocess.run(["/usr/bin/hdiutil", "attach", "-nobrowse", "-readonly", "-noautoopen", "-noverify", "-mountpoint", mnt, str(dmg)],
                       input="Y\n", capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        raise RuntimeError("the disk image could not be opened (%s)" % (r.stderr or r.stdout or "").strip()[-200:])
    app = os.path.join(str(dest), app_name)
    try:
        src = os.path.join(mnt, app_name)
        if not os.path.isdir(src):
            hits = [x for x in os.listdir(mnt) if x.lower() == app_name.lower()]
            if not hits:
                raise RuntimeError("the disk image holds no %s" % app_name)
            src = os.path.join(mnt, hits[0])
        say(stage="Copying it", pct=86)
        r = subprocess.run(["/usr/bin/ditto", src, app], capture_output=True, text=True, timeout=3600)
        if r.returncode != 0:
            raise RuntimeError("it could not be copied (%s)" % (r.stderr or "").strip()[-200:])
    finally:
        subprocess.run(["/usr/bin/hdiutil", "detach", mnt, "-force"], capture_output=True, text=True, timeout=300)
        try:
            os.rmdir(mnt)
        except OSError:
            pass
    say(stage="Checking its makers' signature", pct=92)
    r = subprocess.run(["/usr/bin/codesign", "--verify", "--deep", "--strict", app], capture_output=True, text=True, timeout=1800)
    if r.returncode != 0:
        raise RuntimeError("its makers' signature did not check (%s)" % (r.stderr or "").strip()[-200:])
    return app


def _opes_msi_904(msi, dest, say):
    """Windows: the signed MSI unpacked by Windows's own msiexec (an administrative image: files only, nothing installed, no change to
    the computer's settings), into the program's own folder."""
    say(stage="Unpacking it with Windows's own installer", pct=84)
    r = subprocess.run(["msiexec", "/a", str(msi), "/qn", "TARGETDIR=" + str(dest)], capture_output=True, text=True, timeout=1800,
                       **_tools_quiet_847())
    if r.returncode not in (0, 3010):
        raise RuntimeError("Windows could not unpack it (msiexec answered %d%s)" % (
            r.returncode, ": it asked for an administrator's permission" if r.returncode in (1603, 1925, 1730) else ""))


def _opes_env_904(extra_path=None):
    env = dict(os.environ)
    for k in ("PYTHONPATH", "PYTHONHOME", "NODE_OPTIONS", "NODE_PATH"):
        env.pop(k, None)
    if extra_path:
        env["PATH"] = str(extra_path) + os.pathsep + env.get("PATH", "")
    return env


def _opes_unpack_904(tid, version, plat, part, root, say):
    pr = _OPES_PROGS_904[tid]
    dest = root / tid / version
    if dest.exists():
        shutil.rmtree(str(dest))
    dest.mkdir(parents=True)
    rec = {"path": str(dest)}
    try:
        name = pr["builds"][plat][1].rsplit("/", 1)[1].lower()
        if name.endswith(".dmg"):
            app = _opes_dmg_904(part, dest, pr["mac"][0], say)
            rec["app"] = app
            exe = os.path.join(app, "Contents", "MacOS", pr["mac"][1])
            cli = os.path.join(app, "Contents", "MacOS", pr["cli"]["mac"]) if pr.get("cli") else None
        elif name.endswith(".msi"):
            _opes_msi_904(part, dest, say)
            exe = _opes_find_904(dest, pr["win"])
            cli = _opes_find_904(dest, pr["cli"]["win"]) if pr.get("cli") else None
        elif name.endswith((".tar.gz", ".tgz")):
            _opes_untgz_904(part, dest / "node", say)
            exe = cli = None
        else:
            _opes_unzip_904(part, dest / ("node" if tid == "gltf" else ""), say)
            exe = cli = None
            if tid == "ffmpeg":
                exe = cli = _opes_find_904(dest, pr["cli"]["win" if plat.startswith("win") else "mac"])
                if plat.startswith("mac"):
                    os.chmod(exe, 0o755)
                    say(stage="Checking its builder's signature", pct=92)
                    r = subprocess.run(["/usr/bin/codesign", "--verify", "--strict", exe], capture_output=True, text=True, timeout=600)
                    if r.returncode != 0:
                        raise RuntimeError("its builder's signature did not check (%s)" % (r.stderr or "").strip()[-200:])
            elif tid != "gltf":
                exe = _opes_find_904(dest, pr["win"])
        if tid == "gltf":
            exe, cli = _opes_gltf_904(dest, plat, say)
            rec["node"] = exe
        rec.update({"exe": exe, "check": cli or exe, "cli": cli})
        if pr.get("try") and cli:
            say(stage="Trying it", pct=97)
            args, word = pr["try"]
            r = subprocess.run([cli] + args, capture_output=True, text=True, timeout=300, env=_opes_env_904(), **_tools_quiet_847())
            out = ((r.stdout or "") + (r.stderr or "")).strip().splitlines()
            first = out[0].strip() if out else ""
            if r.returncode != 0 or word not in first:
                raise RuntimeError("it did not start on this computer (%s)" % ((first or (r.stderr or "").strip())[-200:] or r.returncode))
            rec["says"] = first
        elif not os.path.exists(str(exe)):
            raise RuntimeError("it was not where its archive should have put it")
    except Exception:
        shutil.rmtree(str(dest), ignore_errors=True)
        raise
    return rec


def _opes_gltf_904(dest, plat, say):
    """glTF Transform: Node.js (unpacked just before, kept for it alone) installs it from npm's own registry into the same folder; npm
    checks each package against the fingerprint the registry gives. Nothing goes outside the folder (npm's cache is kept in it, then
    cleared)."""
    win = plat.startswith("win")
    node = _opes_find_904(dest / "node", "node.exe" if win else "node")
    if not win:
        os.chmod(node, 0o755)
    r = subprocess.run([node, "--version"], capture_output=True, text=True, timeout=120, env=_opes_env_904(), **_tools_quiet_847())
    if r.returncode != 0 or not (r.stdout or "").strip().startswith(_OPES_PROGS_904["gltf"]["node"]):
        raise RuntimeError("Node.js did not start on this computer (%s)" % ((r.stderr or r.stdout or "").strip()[-200:] or r.returncode))
    npm = _opes_find_904(dest / "node", "npm-cli.js")
    say(stage="Getting glTF Transform from npm", pct=95)
    cache = dest / "npm-cache"
    env = _opes_env_904(os.path.dirname(node))
    env.update({"npm_config_cache": str(cache), "npm_config_update_notifier": "false", "npm_config_fund": "false",
                "npm_config_audit": "false", "npm_config_userconfig": str(dest / "npmrc")})
    r = subprocess.run([node, npm, "install", "--prefix", str(dest / "pkg"), _OPES_PROGS_904["gltf"]["package"], "--omit=dev",
                        "--no-audit", "--no-fund", "--loglevel=error"], capture_output=True, text=True, timeout=1800, env=env,
                       **_tools_quiet_847())
    shutil.rmtree(str(cache), ignore_errors=True)
    if r.returncode != 0:
        raise RuntimeError("npm could not get glTF Transform (%s)" % (r.stderr or r.stdout or "").strip()[-240:])
    cli = os.path.join(str(dest / "pkg"), "node_modules", "@gltf-transform", "cli", "bin", "cli.js")
    if not os.path.isfile(cli):
        raise RuntimeError("glTF Transform was not where npm should have put it")
    say(stage="Trying it", pct=98)
    r = subprocess.run([node, cli, "--version"], capture_output=True, text=True, timeout=300, env=_opes_env_904(), **_tools_quiet_847())
    if r.returncode != 0:
        raise RuntimeError("glTF Transform did not start (%s)" % ((r.stderr or r.stdout or "").strip()[-200:] or r.returncode))
    return node, cli


def _opes_prog_904(tid):
    r = _tools_kept_847().get(tid)
    if not r:
        raise RuntimeError("%s is not kept on this computer yet: get it in Opes first" % _OPES_PROGS_904[tid]["name"])
    return r


def _opes_need_904(tid):
    """None when the program is kept here, or the plain answer that it is not (no problem to log: she has not got it yet)."""
    if _tools_kept_847().get(tid):
        return None
    return {"ok": False, "need": tid, "why": "%s is not kept on this computer yet: get it in Opes first" % _OPES_PROGS_904[tid]["name"]}


def _opes_open_904(tid, path=None):
    """Krita or Inkscape opened (with a file, when one is given); FFmpeg and glTF Transform have no window: they work from Opes's keys."""
    tid = str(tid or "")
    if tid not in _OPES_PROGS_904:
        return {"ok": False, "why": "Opes does not know that program"}
    if tid in ("ffmpeg", "gltf"):
        return {"ok": False, "why": "%s has no window of its own: it works from Opes's keys" % _OPES_PROGS_904[tid]["name"]}
    if _opes_need_904(tid):
        return _opes_need_904(tid)
    try:
        r = _opes_prog_904(tid)
        args = [str(path)] if path and os.path.isfile(str(path)) else []
        if sys.platform == "darwin" and r.get("app"):
            subprocess.Popen(["/usr/bin/open", "-n", "-a", r["app"]] + args, close_fds=True, stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif sys.platform.startswith("win"):
            subprocess.Popen([r["exe"]] + args, close_fds=True, creationflags=0x00000008 | 0x00000200)
        else:
            subprocess.Popen([r["exe"]] + args, close_fds=True, start_new_session=True, stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return {"ok": True}
    except Exception as e:
        log_problem("tools_prog_open(%s)" % tid, sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _opes_open_with_904(tid, wid, look):
    """A work's picture opened in a program (Krita): the picture itself, from its own folder."""
    wdir = _opes_dir_903("works", str(wid or ""))
    for q in ("final", "look"):
        f = wdir / ("%s_%s.png" % (look, q))
        if f.is_file():
            return _opes_open_904(tid, str(f))
    return {"ok": False, "why": "that picture is not here"}


def _opes_film_904(wid, opts=None):
    """A film from Day to Night of a work: its Day picture held, then dissolving into its Night picture, held again (H.264 in MP4, the
    size of the pictures, 30 frames a second), kept in the work's folder as film_day_night.mp4, and named in its record."""
    wid = str(wid or "")
    if not re.match(r"^w\d{10,16}$", wid) or not (_opes_dir_903("works") / wid / "record.json").is_file():
        return {"ok": False, "why": "that work is not here"}
    if _opes_need_904("ffmpeg"):
        return _opes_need_904("ffmpeg")
    try:
        ff = _opes_prog_904("ffmpeg")["cli"]
        wdir = _opes_dir_903("works", wid)
        pics = {}
        for lk in ("day", "night"):
            for q in ("final", "look"):
                f = wdir / ("%s_%s.png" % (lk, q))
                if f.is_file():
                    pics[lk] = str(f)
                    break
        if len(pics) < 2:
            return {"ok": False, "why": "a film needs both its pictures, by Day and by Night: make the other one first"}
        o = opts if isinstance(opts, dict) else {}
        hold = max(1.0, min(6.0, float(o.get("hold", 2.5))))
        fade = max(1.0, min(8.0, float(o.get("fade", 3.0))))
        out = wdir / "film_day_night.mp4"
        tmp = wdir / "film_day_night.part.mp4"
        cmd = [ff, "-y", "-hide_banner", "-loglevel", "error",
               "-loop", "1", "-t", "%.2f" % (hold + fade), "-i", pics["day"],
               "-loop", "1", "-t", "%.2f" % (hold + fade), "-i", pics["night"],
               "-filter_complex", "[0:v][1:v]xfade=transition=fade:duration=%.2f:offset=%.2f,scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p" % (fade, hold),
               "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-movflags", "+faststart", str(tmp)]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=1800, env=_opes_env_904(), **_tools_quiet_847(low=True))
        if r.returncode != 0 or not tmp.is_file():
            try:
                tmp.unlink()
            except OSError:
                pass
            return {"ok": False, "why": "FFmpeg could not make the film (%s)" % (r.stderr or "").strip()[-200:]}
        os.replace(str(tmp), str(out))
        rec = _opes_record_903(wid)
        made = rec.get("made") if isinstance(rec.get("made"), list) else []
        made.append({"what": "A film from Day to Night", "file": out.name, "by": "FFmpeg %s" % _opes_prog_904("ffmpeg").get("version", ""),
                     "at": int(time.time() * 1000)})
        rec["made"] = made[-12:]
        rec["film"] = out.name
        with open(str(wdir / "record.json"), "w", encoding="utf-8") as fh:
            json.dump(rec, fh, ensure_ascii=False, indent=1)
        _tools_log_847("A film of %s" % (rec.get("title") or wid), "From Day to Night, %s, kept beside its pictures." % _tools_mb_847(out.stat().st_size))
        return {"ok": True, "film": out.name, "bytes": out.stat().st_size}
    except Exception as e:
        log_problem("tools_film", sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _opes_film_show_904(wid):
    wid = str(wid or "")
    f = _opes_dir_903("works", wid) / "film_day_night.mp4" if re.match(r"^w\d{10,16}$", wid) else None
    if not f or not f.is_file():
        return {"ok": False, "why": "that film is not here"}
    return _tools_show_847(str(f))


def _opes_beside_904(path, suffix, ext):
    base, _ = os.path.splitext(str(path))
    out = base + suffix + ext
    n = 2
    while os.path.exists(out):
        out = "%s%s %d%s" % (base, suffix, n, ext)
        n += 1
    return out


def _opes_svg_png_904(win, path=None):
    """A drawing (SVG) made a picture (PNG, 2048 pixels wide) by Inkscape, beside the drawing."""
    if _opes_need_904("inkscape"):
        return _opes_need_904("inkscape")
    try:
        cli = _opes_prog_904("inkscape").get("cli")
        if not path:
            path = _tools_ask_blend_847(win)
            if not path:
                return {"ok": False, "cancelled": True}
        if not str(path).lower().endswith(".svg") or not os.path.isfile(str(path)):
            return {"ok": False, "why": "choose a drawing that ends in .svg"}
        out = _opes_beside_904(path, " (picture)", ".png")
        r = subprocess.run([cli, str(path), "--export-type=png", "--export-filename=" + out, "--export-width=2048"], capture_output=True,
                           text=True, timeout=900, env=_opes_env_904(), **_tools_quiet_847(low=True))
        if r.returncode != 0 or not os.path.isfile(out):
            return {"ok": False, "why": "Inkscape could not make the picture (%s)" % ((r.stderr or "").strip()[-200:] or r.returncode)}
        _tools_log_847("A drawing made a picture", "%s, beside the drawing." % os.path.basename(out))
        return {"ok": True, "out": out, "name": os.path.basename(out), "bytes": os.path.getsize(out)}
    except Exception as e:
        log_problem("tools_svg_png", sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _opes_lighten_904(win, path=None):
    """A model (glTF or GLB) made lighter by glTF Transform, beside it: its meshes packed (meshopt) and its textures made WebP, as the
    apps' live pages carry their scenes. Both sizes are given."""
    if _opes_need_904("gltf"):
        return _opes_need_904("gltf")
    try:
        r = _opes_prog_904("gltf")
        if not path:
            path = _tools_ask_blend_847(win)
            if not path:
                return {"ok": False, "cancelled": True}
        low = str(path).lower()
        if not low.endswith((".glb", ".gltf")) or not os.path.isfile(str(path)):
            return {"ok": False, "why": "choose a model that ends in .glb or .gltf"}
        out = _opes_beside_904(path, " (lighter)", ".glb")
        p = subprocess.run([r["node"], r["cli"], "optimize", str(path), out, "--compress", "meshopt", "--texture-compress", "webp"],
                           capture_output=True, text=True, timeout=1800, env=_opes_env_904(), **_tools_quiet_847(low=True))
        if p.returncode != 0 or not os.path.isfile(out):
            return {"ok": False, "why": "glTF Transform could not lighten it (%s)" % ((p.stderr or p.stdout or "").strip()[-200:] or p.returncode)}
        a, b = os.path.getsize(str(path)), os.path.getsize(out)
        _tools_log_847("A model made lighter", "%s: %s, from %s." % (os.path.basename(out), _tools_mb_847(b), _tools_mb_847(a)))
        return {"ok": True, "out": out, "name": os.path.basename(out), "before": a, "after": b}
    except Exception as e:
        log_problem("tools_lighten", sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}
'''
rep('''

def _load_state():''', CODE + '''

def _load_state():''')
open(p, "w", encoding="utf-8").write(s)
print("patched", p)

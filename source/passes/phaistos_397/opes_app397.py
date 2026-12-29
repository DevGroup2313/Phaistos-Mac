"""Phaistos 3.97: Opes, further: Blender's add-ons, scenes made from recipes (Chat makes 3D), the queue with its heat
guard and quiet hours, Made in Opes (the gallery, and the record of each work), the room each tool takes, and newer versions read from
the makers' own lists. The page is the Opes page and opes_chat397.html (Chat's Opes tool, and the Tools key on every page).

Her approval (29 December 2026) of the recommendations for Opes: "I approve of all of your recommendations, please build them all into
both Ingenium and Phaistos and really push both apps and expand and enhance them both further".

Add-ons     Blender's own platform, extensions.blender.org, as MPFB already is: A.N.T. Landscape, Sapling Tree Gen, Archimesh, Extra Mesh
            Objects, Sun Position and LoopTools, each with the version, size and SHA-256 its list gave on 29 December 2026; added to a
            Blender kept by Opes (its own settings folder), never to a Blender she installed. Blender's own command adds and removes them
            (blender --command extension install-file / remove). The add-ons she has are noted, so a Blender got again gets them back.
Scenes      A scene recipe is data, never code (opes_scene.py, the one script that builds a scene, is written here into the app's folder
            each time it runs, from this file). A recipe is checked here (its size, its kinds of values), then again by the script.
            Each work has its own folder (tools/opes/works/<id>): the recipe, the record, the pictures and the scenes (.blend).
The queue   One render at a time, the others waiting their turn; each can be paused, carried on or stopped. The heat guard: how many of the
            processor's cores Blender may use, and whether Cycles may draw with the graphics chip. Quiet hours: a render may wait for the
            night (22:00 to 7:00 by default) or until the computer is on mains power.
Made in Opes  Every work, newest first, with its Day and Night pictures side by side, and its record: what made it, with what, and
            under which licences. Its scene opens in Blender; a picture is saved where she chooses; a work is removed with its folder.
Room        How much each tool and the works take; one key clears what can be made again (half downloads, Blenders no longer kept).
Newer       Only when she presses: the makers' own lists read (download.blender.org, extensions.blender.org), and what is newer named.
            Nothing is ever got on its own. A newer add-on is got from its makers' list, checked against the fingerprint that list gives.

  tools_addons(tid)              {ok, blender: {tid, kept, version}, addons: {id: {...}}, wanted: [...]}
  tools_addon_get(aid, tid, o)   in the background (tools_progress("addon:" + aid)); o.newer: the newer version its makers list now
  tools_addon_remove(aid, tid)   tools_addons_back(tid)
  tools_scene(recipe, o)         {ok, work, jobs}: o.look day|night|both, o.quality look|final, o.when now|night|plugged, o.tool, o.src
  tools_queue()  tools_queue_job(jid)  tools_queue_pause(jid)  tools_queue_resume(jid)  tools_queue_stop(jid)
  tools_settings(change)         {cores, coresMax, gpu, when, night: [from, to]}
  tools_works()  tools_work(wid)  tools_work_larger(wid)  tools_work_open(wid, look)  tools_work_show(wid)  tools_work_save(wid, pic)
  tools_work_remove(wid)  tools_disk()  tools_clear()  tools_newer()

    python3 build/opes_app397.py, in phaistos_app.py <repo>/ingenium_app.py      (after app_tools_847.py and app_tools_866.py)
Test: python3 -I t_opes397.py <ingenium_app.py patched by this> [--real]   (--real: a real Blender renders a recipe, on Linux)"""
import os
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "_opes_903" in s:
    print("already patched", p)
    sys.exit(0)
if "_tools_rec_866" not in s:
    sys.exit("%s: app_tools_866.py first" % p)

here = os.path.dirname(os.path.abspath(__file__))
SCENE = open(os.path.join(here, "opes_scene397.py"), encoding="utf-8").read()

rep('''    def tools_show(self, path):
        return _tools_show_847(path)
''', '''    def tools_show(self, path):
        return _tools_show_847(path)

    # 3.97: Opes, further (opes_app397.py): add-ons, scenes from recipes, the queue, Made in Opes, room, newer versions
    def tools_addons(self, tid=None):
        return _opes_addons_903(tid)

    def tools_addon_get(self, aid, tid=None, opts=None):
        return _opes_addon_get_903(aid, tid, opts)

    def tools_addon_remove(self, aid, tid=None):
        return _opes_addon_remove_903(aid, tid)

    def tools_addons_back(self, tid=None):
        return _opes_addons_back_903(tid)

    def tools_scene(self, recipe, opts=None):
        return _opes_scene_903(recipe, opts)

    def tools_queue(self):
        return _opes_queue_903()

    def tools_queue_job(self, jid):
        return _opes_queue_job_903(jid)

    def tools_queue_pause(self, jid):
        return _opes_queue_hold_903(jid, True)

    def tools_queue_resume(self, jid):
        return _opes_queue_hold_903(jid, False)

    def tools_queue_stop(self, jid):
        return _opes_queue_stop_903(jid)

    def tools_settings(self, change=None):
        return _opes_settings_903(change)

    def tools_works(self):
        return _opes_works_903()

    def tools_work(self, wid):
        return _opes_work_903(wid)

    def tools_work_larger(self, wid):
        return _opes_work_larger_903(wid)

    def tools_work_open(self, wid, look=None):
        return _opes_work_open_903(wid, look)

    def tools_work_show(self, wid):
        return _opes_work_show_903(wid)

    def tools_work_save(self, wid, pic=None):
        return _opes_work_save_903(getattr(self, "_main_window", None), wid, pic)

    def tools_work_remove(self, wid):
        return _opes_work_remove_903(wid)

    def tools_disk(self):
        return _opes_disk_903()

    def tools_clear(self):
        return _opes_clear_903()

    def tools_newer(self):
        return _opes_newer_903()
''', 2)

CODE = r'''# ---------------------------------------------------------------- 9.03: Opes, further (opes_app397.py)
# Blender's add-ons from its own platform: the version, size and SHA-256 its list (extensions.blender.org/api/v1/extensions/) gave on
# 29 December 2026; the address is the platform's own, and it sends the file from its own address.
def _opes_addon_903(name, version, lic, maker, need, sha, file, size, what):
    return {"name": name, "version": version, "lic": lic, "maker": maker, "min": need, "sha": sha, "size": size, "what": what,
            "url": "https://extensions.blender.org/download/sha256:%s/%s" % (sha, file)}


_OPES_ADDONS_903 = {
    "antlandscape": _opes_addon_903("A.N.T. Landscape", "0.2.0", "GPL 2.0 or later", "Blender's community", "4.2.0",
                                    "230571bc14c50952f3af99b70fdb365cf0cee503382975dc38149407a5a4c8c0", "add-on-antlandscape-v0.2.0.zip",
                                    60899, "Mountains, valleys and seas of hills, from noise"),
    "sapling_tree_gen": _opes_addon_903("Sapling Tree Gen", "1.3.4", "GPL 3.0 or later", "Brad Chamberlain", "5.2.0",
                                        "159b559d6502fa5b730f40b4fda993aa5ad3e734efa932175eec36e8d2319ec1",
                                        "add-on-sapling-tree-gen-v1.3.4.zip", 40597960, "Trees grown from a few numbers, with leaves and wind"),
    "archimesh": _opes_addon_903("Archimesh", "1.2.5", "GPL 2.0 or later", "Blender's community", "4.2.0",
                                 "44745a86dd472e296e06cd45c511e002a1105512a73009cb0018c87611d18d87", "add-on-archimesh-v1.2.5.zip",
                                 323488, "Rooms, doors, windows, stairs and roofs"),
    "extra_mesh_objects": _opes_addon_903("Extra Mesh Objects", "0.4.1", "GPL 3.0 or later", "Blender's community", "4.2.0",
                                          "c85ce4bb2820d5af26b4dad66bf1a0fdeb4bfeffc668c5e4f098f1e416ed434b",
                                          "add-on-extra-mesh-objects-v0.4.1.zip", 133442, "More shapes to start from: gems, gears, pipes"),
    "sun_position": _opes_addon_903("Sun Position", "4.4.0", "GPL 3.0 or later", "pioverfour", "4.2.0",
                                    "b8a83c2ff04fad709687de51065faf6add52e824ec06fef22b4a95fe98955856", "add-on-sun-position-v4.4.0.zip",
                                    26592, "The true sun of a place, a day and an hour"),
    "looptools": _opes_addon_903("LoopTools", "4.7.7", "GPL 2.0 or later", "Blender's community", "4.2.0",
                                 "ff1ca3b3fff73094379da8b1fa2c1acbc9d88d26b7dfc73bb9de5941a6b50108", "add-on-looptools-v4.7.7.zip",
                                 30534, "Tools for shaping a model: circles, curves, bridges"),
}
_OPES_LOCK_903 = threading.RLock()
_OPES_Q_903 = []          # the queue: one render at a time
_OPES_W_903 = []          # its worker, while it runs
_OPES_SCENE_903 = __OPES_SCENE__


def _opes_dir_903(*parts):
    d = _tools_dir_847() / "opes"
    for x in parts:
        d = d / x
    d.mkdir(parents=True, exist_ok=True)
    return d


def _opes_read_903(name, empty):
    try:
        with open(str(_opes_dir_903() / name), encoding="utf-8") as fh:
            v = json.load(fh)
        return v if isinstance(v, type(empty)) else empty
    except Exception:
        return empty


def _opes_write_903(path, value):
    path = pathlib.Path(path)
    tmp = path.with_name(path.name + ".tmp")
    with open(str(tmp), "w", encoding="utf-8") as fh:
        json.dump(value, fh, indent=1)
    os.replace(str(tmp), str(path))


def _opes_vers_903(v):
    out = []
    for x in re.findall(r"\d+", str(v or ""))[:4]:
        out.append(int(x))
    return tuple(out + [0] * (3 - len(out)))


def _opes_which_903(tid=None):
    """The Blender meant: the one asked for, else Blender (5.3, or 4.5 LTS on an Intel Mac), else Blender 4.5 LTS."""
    if tid in ("blender", "blender45"):
        return _tools_rec_866(tid)
    use, b = _tools_rec_866("blender")
    if b:
        return use, b
    return _tools_rec_866("blender45")


def _opes_ext_dir_903(use):
    return _tools_dir_847() / ("blender45" if use == "blender45" else "blender") / "user" / "extensions" / "user_default"


def _opes_addons_903(tid=None):
    try:
        use, b = _opes_which_903(tid)
        bv = str(b.get("version", "")) if b else ""
        ext = _opes_ext_dir_903(use)
        wanted = _opes_read_903("addons_wanted.json", {}).get(use, [])
        out = {}
        for aid, a in _OPES_ADDONS_903.items():
            e = {"name": a["name"], "version": a["version"], "lic": a["lic"], "maker": a["maker"], "min": a["min"], "what": a["what"],
                 "size": _tools_mb_847(a["size"]) if a["size"] >= 1e6 else "%d KB" % max(1, round(a["size"] / 1e3)),
                 "kept": (ext / aid).is_dir(), "fits": (not b) or _opes_vers_903(bv) >= _opes_vers_903(a["min"])}
            if b and not e["fits"]:
                e["why"] = "It needs Blender %s or newer; the Blender kept here is %s." % (a["min"], bv)
            if e["kept"]:
                try:
                    m = re.search(r'^\s*version\s*=\s*"([^"]+)"', open(str(ext / aid / "blender_manifest.toml"), encoding="utf-8").read(), re.M)
                    e["has"] = m.group(1) if m else ""
                except Exception:
                    e["has"] = ""
            with _TOOLS_LOCK_847:
                g = _TOOLS_GETS_847.get("addon:" + aid)
                if g and not g["done"]:
                    e["getting"] = {"stage": g["stage"], "pct": g["pct"]}
            out[aid] = e
        return {"ok": True, "blender": {"tid": use, "kept": bool(b), "version": bv}, "addons": out, "wanted": wanted}
    except Exception:
        log_problem("tools_addons", sys.exc_info())
        return {"ok": False, "why": "the add-ons could not be read"}


def _opes_wanted_903(use, aid, on):
    with _OPES_LOCK_903:
        w = _opes_read_903("addons_wanted.json", {})
        lst = [x for x in w.get(use, []) if x in _OPES_ADDONS_903 and x != aid]
        if on:
            lst.append(aid)
        w[use] = lst
        _opes_write_903(_opes_dir_903() / "addons_wanted.json", w)


def _opes_listed_addon_903(aid):
    """Its entry in the platform's list as it is now: (version, url, size, sha) or None."""
    j = json.loads(_tools_small_get_847("https://extensions.blender.org/api/v1/extensions/", 32 << 20).decode("utf-8"))
    for e in (j.get("data") or []) if isinstance(j, dict) else []:
        if isinstance(e, dict) and e.get("id") == aid:
            h = str(e.get("archive_hash", ""))
            url = str(e.get("archive_url", ""))
            if not h.startswith("sha256:") or urllib.parse.urlsplit(url).hostname != "extensions.blender.org":
                return None
            return str(e.get("version", "")), url, int(e.get("archive_size") or 0), h[7:].lower(), str(e.get("blender_version_min") or "")
    return None


def _opes_addon_get_903(aid, tid=None, opts=None):
    aid = str(aid or "")
    a = _OPES_ADDONS_903.get(aid)
    if not a:
        return {"ok": False, "why": "Opes does not know that add-on"}
    use, b = _opes_which_903(tid)
    if not b:
        return {"ok": False, "why": "Blender is needed first: get it, then this"}
    if _opes_vers_903(b.get("version")) < _opes_vers_903(a["min"]):
        return {"ok": False, "why": "it needs Blender %s or newer; the Blender kept here is %s" % (a["min"], b.get("version"))}
    newer = isinstance(opts, dict) and bool(opts.get("newer"))
    key = "addon:" + aid
    with _TOOLS_LOCK_847:
        g = _TOOLS_GETS_847.get(key)
        if g and not g["done"]:
            return {"ok": True, "already": True}
        g = {"stage": "Starting", "pct": 0, "done": False, "ok": False, "why": "", "stop": threading.Event()}
        _TOOLS_GETS_847[key] = g
    threading.Thread(target=_opes_addon_run_903, args=(aid, a, use, b, g, newer), name="opes-addon-" + aid, daemon=True).start()
    return {"ok": True}


def _opes_addon_run_903(aid, a, use, b, g, newer):
    def say(**kw):
        with _TOOLS_LOCK_847:
            g.update(kw)
    try:
        version, url, size, sha = a["version"], a["url"], a["size"], a["sha"]
        if newer:
            say(stage="Reading its makers' list", pct=1)
            got = _opes_listed_addon_903(aid)
            if not got:
                raise RuntimeError("its makers' list does not name it now")
            has = _opes_addons_903(use).get("addons", {}).get(aid, {}).get("has", "") or version
            if _opes_vers_903(got[0]) <= _opes_vers_903(has):
                raise RuntimeError("there is nothing newer than the one kept")
            if got[4] and _opes_vers_903(b.get("version")) < _opes_vers_903(got[4]):
                raise RuntimeError("its newest version needs Blender %s or newer" % got[4])
            version, url, size, sha = got[:4]
        dl = _tools_dir_847() / "downloads"
        dl.mkdir(parents=True, exist_ok=True)
        part = dl / (sha[:16] + ".part")
        _tools_fetch_847(url, part, size, sha, ("extensions.blender.org",), g, say)
        z = dl / ("add-on-%s.zip" % aid)   # Blender reads what kind of file it is from its name
        os.replace(str(part), str(z))
        try:
            say(stage="Adding it to Blender", pct=86)
            r = subprocess.run([b["exe"], "--background", "--command", "extension", "install-file", "--repo", "user_default", "--enable",
                                str(z)], capture_output=True, text=True, timeout=900, env=_tools_blender_env_847(use), **_tools_quiet_847())
            if r.returncode != 0 or not (_opes_ext_dir_903(use) / aid).is_dir():
                raise RuntimeError("Blender did not take it (%s)" % (((r.stderr or "") + (r.stdout or "")).strip()[-240:] or r.returncode))
        finally:
            try:
                z.unlink()
            except OSError:
                pass
        _opes_wanted_903(use, aid, True)
        _tools_log_847("Added %s %s to Blender %s" % (a["name"], version, b.get("version", "")),
                       "From extensions.blender.org. Its SHA-256 (%s) matched the one its makers publish. It is on in the Blender kept here."
                       % sha)
        say(stage="Added", pct=100, done=True, ok=True)
    except _InstallStopped:
        say(stage="Stopped", done=True, ok=False, why="stopped")
    except Exception as e:
        log_problem("opes: the add-on %s" % aid, sys.exc_info())
        why = str(e) or e.__class__.__name__
        say(stage="Not added", done=True, ok=False, why=why[:300])
        _tools_log_847("%s was not added" % a["name"], why[:300])


def _opes_addon_remove_903(aid, tid=None):
    aid = str(aid or "")
    a = _OPES_ADDONS_903.get(aid)
    if not a:
        return {"ok": False, "why": "Opes does not know that add-on"}
    use, b = _opes_which_903(tid)
    folder = _opes_ext_dir_903(use) / aid
    try:
        if b and folder.is_dir():
            subprocess.run([b["exe"], "--background", "--command", "extension", "remove", "user_default." + aid], capture_output=True,
                           text=True, timeout=600, env=_tools_blender_env_847(use), **_tools_quiet_847())
        if folder.is_dir():
            shutil.rmtree(str(folder))
    except Exception:
        log_problem("tools_addon_remove(%s)" % aid, sys.exc_info())
        return {"ok": False, "why": "some of its files are in use: close Blender, then remove it again"}
    _opes_wanted_903(use, aid, False)
    _tools_log_847("Removed %s" % a["name"], "Blender's own command took it off, with its folder.")
    return {"ok": True}


def _opes_addons_back_903(tid=None):
    use, b = _opes_which_903(tid)
    if not b:
        return {"ok": False, "why": "Blender is needed first"}
    ext = _opes_ext_dir_903(use)
    started = []
    for aid in _opes_read_903("addons_wanted.json", {}).get(use, []):
        if aid in _OPES_ADDONS_903 and not (ext / aid).is_dir():
            if _opes_addon_get_903(aid, use).get("ok"):
                started.append(aid)
    return {"ok": True, "started": started}


# ---------------------------------------------------------------- scenes from recipes
def _opes_plain_903(v, depth=0):
    """Only plain values: numbers, true and false, short words, short lists and small objects of them"""
    if depth > 4:
        return None
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, (int, float)):
        return v if v == v and abs(v) < 1e9 else 0
    if isinstance(v, str):
        return "".join(ch for ch in v if ch.isprintable())[:120]
    if isinstance(v, list):
        return [_opes_plain_903(x, depth + 1) for x in v[:96]]
    if isinstance(v, dict):
        return {str(k)[:24]: _opes_plain_903(x, depth + 1) for k, x in list(v.items())[:32]}
    return None


def _opes_recipe_903(recipe):
    if isinstance(recipe, str):
        if len(recipe) > 200000:
            return None, "the recipe is too long"
        try:
            recipe = json.loads(recipe)
        except Exception:
            return None, "the recipe is not readable (JSON)"
    if not isinstance(recipe, dict):
        return None, "a recipe is a list of what to place, as an object"
    r = _opes_plain_903(recipe)
    if len(json.dumps(r)) > 200000:
        return None, "the recipe is too long"
    objs = r.get("objects")
    if objs is not None and not isinstance(objs, list):
        return None, "objects is a list"
    if isinstance(objs, list) and len(objs) > 80:
        r["objects"] = objs[:80]
    if isinstance(r.get("lights"), list):
        r["lights"] = r["lights"][:12]
    return r, ""


def _opes_settings_903(change=None):
    with _OPES_LOCK_903:
        st = _opes_read_903("settings.json", {})
        n = os.cpu_count() or 1
        out = {"cores": int(st.get("cores", 0) or 0), "coresMax": n, "gpu": bool(st.get("gpu", sys.platform == "darwin" and _tools_plat_847() == "mac-arm64")),
               "when": st.get("when", "now") if st.get("when") in ("now", "night", "plugged") else "now",
               "night": [int(x) for x in (st.get("night") or [22, 7])][:2] if isinstance(st.get("night"), list) else [22, 7]}
        if isinstance(change, dict):
            if "cores" in change:
                try:
                    out["cores"] = max(0, min(n, int(change["cores"])))
                except Exception:
                    pass
            if "gpu" in change:
                out["gpu"] = bool(change["gpu"])
            if change.get("when") in ("now", "night", "plugged"):
                out["when"] = change["when"]
            if isinstance(change.get("night"), list) and len(change["night"]) == 2:
                try:
                    out["night"] = [max(0, min(23, int(change["night"][0]))), max(0, min(23, int(change["night"][1])))]
                except Exception:
                    pass
            _opes_write_903(_opes_dir_903() / "settings.json", {k: out[k] for k in ("cores", "gpu", "when", "night")})
        out["ok"] = True
        return out


def _opes_plugged_903():
    """On mains power (a computer with no battery always is)."""
    try:
        if sys.platform == "darwin":
            t = subprocess.run(["/usr/bin/pmset", "-g", "batt"], capture_output=True, text=True, timeout=10).stdout
            return "Battery Power" not in t
        if sys.platform.startswith("win"):
            import ctypes

            class _SPS(ctypes.Structure):
                _fields_ = [("ACLineStatus", ctypes.c_ubyte), ("BatteryFlag", ctypes.c_ubyte), ("BatteryLifePercent", ctypes.c_ubyte),
                            ("SystemStatusFlag", ctypes.c_ubyte), ("BatteryLifeTime", ctypes.c_ulong), ("BatteryFullLifeTime", ctypes.c_ulong)]
            sps = _SPS()
            if ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(sps)):
                return sps.ACLineStatus != 0
            return True
        base = "/sys/class/power_supply"
        for name in os.listdir(base) if os.path.isdir(base) else []:
            try:
                if open(os.path.join(base, name, "type")).read().strip() == "Mains":
                    return open(os.path.join(base, name, "online")).read().strip() == "1"
            except Exception:
                continue
    except Exception:
        pass
    return True


def _opes_when_ok_903(when, st):
    if when == "night":
        h = time.localtime().tm_hour
        a, b = st["night"]
        return (h >= a or h < b) if a > b else (a <= h < b)
    if when == "plugged":
        return _opes_plugged_903()
    return True


def _opes_job_view_903(j, ahead=0):
    v = {k: j.get(k) for k in ("id", "work", "title", "look", "quality", "when", "state", "n", "N", "line", "why", "at", "began", "ended", "src")}
    v["ahead"] = ahead
    return v


def _opes_queue_903():
    with _OPES_LOCK_903:
        jobs, ahead = [], 0
        for j in _OPES_Q_903[-40:]:
            jobs.append(_opes_job_view_903(j, ahead if j["state"] == "waiting" else 0))
            if j["state"] in ("waiting", "working", "paused"):
                ahead += 1
        busy = any(j["state"] in ("waiting", "working", "paused") for j in _OPES_Q_903)
    return {"ok": True, "jobs": jobs, "busy": busy, "settings": _opes_settings_903()}


def _opes_queue_job_903(jid):
    with _OPES_LOCK_903:
        ahead = 0
        for j in _OPES_Q_903:
            if j["id"] == str(jid or ""):
                return dict(_opes_job_view_903(j, ahead if j["state"] == "waiting" else 0), ok=True)
            if j["state"] in ("waiting", "working", "paused"):
                ahead += 1
    return {"ok": False, "why": "no such render", "state": "gone"}


def _opes_add_job_903(work, title, look, quality, use, when, src):
    j = {"id": "q%d%03d" % (int(time.time() * 1000), len(_OPES_Q_903) % 1000), "work": work, "title": title, "look": look, "quality": quality,
         "use": use, "when": when, "state": "waiting", "n": 0, "N": 0, "line": "Waiting its turn", "why": "", "at": int(time.time() * 1000),
         "began": 0, "ended": 0, "src": src, "proc": None}
    with _OPES_LOCK_903:
        _OPES_Q_903.append(j)
        del _OPES_Q_903[:-200]
    return j


def _opes_kick_903():
    with _OPES_LOCK_903:
        if _OPES_W_903 and _OPES_W_903[0].is_alive():
            return
        t = threading.Thread(target=_opes_worker_903, name="opes-queue", daemon=True)
        _OPES_W_903[:] = [t]
    t.start()


def _opes_worker_903():
    while True:
        st = _opes_settings_903()
        with _OPES_LOCK_903:
            waiting = [j for j in _OPES_Q_903 if j["state"] == "waiting"]
            held = any(j["state"] in ("working", "paused") for j in _OPES_Q_903)
        if not waiting:
            return
        with _TOOLS_LOCK_847:
            other = any(not r["done"] for r in _TOOLS_RUNS_847.values())
        pick = None
        if not held and not other:
            for j in waiting:
                if _opes_when_ok_903(j["when"], st):
                    pick = j
                    break
        if pick is None:
            with _OPES_LOCK_903:
                for j in waiting:
                    if j["when"] == "night":
                        j["line"] = "Waiting for the night (%02d:00)" % st["night"][0]
                    elif j["when"] == "plugged":
                        j["line"] = "Waiting for mains power"
            time.sleep(15)
            continue
        _opes_run_903(pick, st)


def _opes_run_903(j, st):
    def say(**kw):
        with _OPES_LOCK_903:
            j.update(kw)
    use, b = _tools_rec_866(j["use"])
    if not b:
        say(state="failed", why="Blender is not kept on this computer now", line="Not drawn", ended=int(time.time() * 1000))
        return
    wdir = _opes_dir_903("works", j["work"])
    script = _opes_dir_903() / "opes_scene.py"
    with open(str(script), "w", encoding="utf-8") as fh:   # always the script written here, never another
        fh.write(_OPES_SCENE_903)
    cmd = [b["exe"], "-b", "--factory-startup", "-noaudio", "--python-exit-code", "3", "--python", str(script), "--",
           str(wdir / "recipe.json"), str(wdir), j["quality"], j["look"], str(st["cores"]), "1" if st["gpu"] else "0"]
    if not sys.platform.startswith("win") and os.path.isfile("/usr/bin/nice"):
        cmd = ["/usr/bin/nice", "-n", "8"] + cmd
    say(state="working", began=int(time.time() * 1000), line="Building the scene")
    tail = []
    try:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, env=_tools_blender_env_847(use),
                             **_tools_quiet_847(low=True))
        say(proc=p)
        for raw in p.stdout:
            line = raw.decode("utf-8", "replace").strip()
            if not line:
                continue
            tail = (tail + [line])[-14:]
            m = re.search(r"\bSample (\d+)/(\d+)", line)
            if m:
                say(n=int(m.group(1)), N=int(m.group(2)), line="Tracing the light: sample %s of %s" % (m.group(1), m.group(2)))
            elif line.startswith("OPES: rendering"):
                say(line="Lighting the scene")
            elif line.startswith("OPES: done"):
                say(line="Keeping the picture")
        rc = p.wait()
    except Exception as e:
        log_problem("opes: a scene", sys.exc_info())
        say(state="failed", why=str(e)[:300], line="Not drawn", ended=int(time.time() * 1000), proc=None)
        return
    pic = wdir / ("%s_%s.png" % (j["look"], j["quality"]))
    if j["state"] == "stopped":
        say(line="Stopped", ended=int(time.time() * 1000), proc=None)
        return
    if rc == 0 and pic.is_file():
        made = {}
        try:
            with open(str(wdir / ("made_%s_%s.json" % (j["look"], j["quality"]))), encoding="utf-8") as fh:
                made = json.load(fh)
        except Exception:
            pass
        with _OPES_LOCK_903:
            rec = _opes_record_903(j["work"])
            rec.setdefault("pictures", {})["%s_%s" % (j["look"], j["quality"])] = {
                "size": made.get("size"), "samples": made.get("samples"), "device": made.get("device"), "seconds": made.get("seconds"),
                "blender": made.get("blender") or str(b.get("version", "")), "warnings": made.get("warnings") or [], "at": int(time.time() * 1000)}
            rec["blender"] = made.get("blender") or str(b.get("version", ""))
            _opes_write_903(wdir / "record.json", rec)
        say(state="done", line="Done", n=j["N"] or 1, N=j["N"] or 1, ended=int(time.time() * 1000), proc=None)
        _tools_log_847("Made %s (%s, %s)" % (j["title"], "by Night" if j["look"] == "night" else "by Day",
                                              "the full picture" if j["quality"] == "final" else "a quick look"),
                       "Blender %s drew it in %s seconds; it is in Made in Opes." % (rec.get("blender", ""), made.get("seconds", "?")))
    else:
        why = next((x for x in reversed(tail) if "rror" in x or x.startswith("OPES:")), "") or ("Blender stopped (%s)" % rc)
        say(state="failed", why=why[:300], line="Not drawn", ended=int(time.time() * 1000), proc=None)
        _tools_log_847("%s was not drawn" % j["title"], why[:300])


def _opes_record_903(wid):
    try:
        with open(str(_opes_dir_903("works", wid) / "record.json"), encoding="utf-8") as fh:
            r = json.load(fh)
        return r if isinstance(r, dict) else {}
    except Exception:
        return {}


def _opes_scene_903(recipe, opts=None):
    try:
        o = opts if isinstance(opts, dict) else {}
        r, why = _opes_recipe_903(recipe)
        if r is None:
            return {"ok": False, "why": why}
        want = o.get("tool") if o.get("tool") in ("blender", "blender45") else None
        use, b = _opes_which_903(want)
        if not b:
            return {"ok": False, "why": "Blender is not kept on this computer yet: get it on Opes first", "need": "blender"}
        st = _opes_settings_903()
        looks = {"day": ["day"], "night": ["night"]}.get(str(o.get("look") or r.get("look") or "both"), ["day", "night"])
        quality = "final" if o.get("quality") == "final" else "look"
        when = o.get("when") if o.get("when") in ("now", "night", "plugged") else st["when"]
        title = "".join(ch for ch in str(o.get("title") or r.get("title") or "A scene") if ch.isprintable())[:80] or "A scene"
        src = "".join(ch for ch in str(o.get("src") or "opes") if ch.isprintable())[:40]
        wid = "w%d" % int(time.time() * 1000)
        wdir = _opes_dir_903("works", wid)
        _opes_write_903(wdir / "recipe.json", r)
        rec = {"id": wid, "title": title, "at": int(time.time() * 1000), "src": src, "looks": looks, "tool": use,
               "made_with": [{"what": "Blender", "version": str(b.get("version", "")), "lic": "GPL",
                              "note": "Blender is free software; what you make with it is yours."},
                             {"what": "Opes's scene script", "note": "built the scene from its recipe; no code of the model ran"}],
               "parts": [], "credits": [], "free": True, "pictures": {}}
        _opes_write_903(wdir / "record.json", rec)
        jobs = [_opes_add_job_903(wid, title, lk, quality, use, when, src)["id"] for lk in looks]
        _opes_kick_903()
        return {"ok": True, "work": wid, "jobs": jobs}
    except Exception as e:
        log_problem("tools_scene", sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _opes_find_903(jid):
    with _OPES_LOCK_903:
        for j in _OPES_Q_903:
            if j["id"] == str(jid or ""):
                return j
    return None


def _opes_signal_903(p, hold):
    if sys.platform.startswith("win"):
        import ctypes
        h = ctypes.windll.kernel32.OpenProcess(0x0800, False, p.pid)   # PROCESS_SUSPEND_RESUME
        if not h:
            raise OSError("the render could not be reached")
        try:
            fn = ctypes.windll.ntdll.NtSuspendProcess if hold else ctypes.windll.ntdll.NtResumeProcess
            if fn(h) != 0:
                raise OSError("Windows refused")
        finally:
            ctypes.windll.kernel32.CloseHandle(h)
    else:
        import signal
        os.kill(p.pid, signal.SIGSTOP if hold else signal.SIGCONT)


def _opes_queue_hold_903(jid, hold):
    j = _opes_find_903(jid)
    if not j:
        return {"ok": False, "why": "no such render"}
    with _OPES_LOCK_903:
        state, p = j["state"], j.get("proc")
    if hold and state == "waiting":
        with _OPES_LOCK_903:
            j["state"], j["line"] = "held", "Held: it waits until you carry it on"
        return {"ok": True}
    if not hold and state == "held":
        with _OPES_LOCK_903:
            j["state"], j["line"] = "waiting", "Waiting its turn"
        _opes_kick_903()
        return {"ok": True}
    if p is None or state not in ("working", "paused"):
        return {"ok": False, "why": "it is not at work"}
    try:
        _opes_signal_903(p, hold)
    except Exception as e:
        return {"ok": False, "why": str(e)[:200]}
    with _OPES_LOCK_903:
        j["state"] = "paused" if hold else "working"
        if hold:
            j["line"] = "Paused: the computer is resting from it"
    return {"ok": True}


def _opes_queue_stop_903(jid):
    j = _opes_find_903(jid)
    if not j:
        return {"ok": False, "why": "no such render"}
    with _OPES_LOCK_903:
        state, p = j["state"], j.get("proc")
        if state in ("waiting", "held"):
            j["state"], j["line"], j["ended"] = "stopped", "Stopped before it began", int(time.time() * 1000)
            return {"ok": True}
        if state not in ("working", "paused") or p is None:
            return {"ok": False, "why": "it is not at work"}
        j["state"] = "stopped"
    try:
        if state == "paused":
            try:
                _opes_signal_903(p, False)
            except Exception:
                pass
        p.terminate()
    except Exception:
        pass
    return {"ok": True}


# ---------------------------------------------------------------- Made in Opes
def _opes_data_url_903(path, limit=6 << 20):
    import base64
    try:
        if not os.path.isfile(str(path)) or os.path.getsize(str(path)) > limit:
            return ""
        with open(str(path), "rb") as fh:
            return "data:image/jpeg;base64," + base64.b64encode(fh.read()).decode("ascii")
    except Exception:
        return ""


def _opes_work_ids_903():
    root = _opes_dir_903("works")
    ids = [x for x in os.listdir(str(root)) if re.match(r"^w\d{10,16}$", x) and (root / x / "record.json").is_file()]
    return sorted(ids, reverse=True)


def _opes_busy_work_903(wid):
    with _OPES_LOCK_903:
        return any(j["work"] == wid and j["state"] in ("waiting", "working", "paused", "held") for j in _OPES_Q_903)


def _opes_works_903():
    try:
        out = []
        for wid in _opes_work_ids_903()[:120]:
            rec = _opes_record_903(wid)
            wdir = _opes_dir_903("works", wid)
            pics = {}
            for lk in ("day", "night"):
                for q in ("final", "look"):
                    if (wdir / ("%s_%s.png" % (lk, q))).is_file():
                        pics[lk] = q
                        break
            first = "day" if "day" in pics else "night" if "night" in pics else ""
            out.append({"id": wid, "title": rec.get("title", ""), "at": rec.get("at", 0), "src": rec.get("src", ""), "looks": rec.get("looks", []),
                        "pics": pics, "busy": _opes_busy_work_903(wid), "free": rec.get("free", True),
                        "thumbs": {lk: _opes_data_url_903(wdir / ("%s_%s_thumb.jpg" % (lk, q)), 600000) for lk, q in pics.items()},
                        "first": first})
        return {"ok": True, "works": out}
    except Exception:
        log_problem("tools_works", sys.exc_info())
        return {"ok": False, "why": "Made in Opes could not be read"}


def _opes_work_903(wid):
    wid = str(wid or "")
    if not re.match(r"^w\d{10,16}$", wid) or not (_opes_dir_903("works") / wid / "record.json").is_file():
        return {"ok": False, "why": "that work is not here"}
    rec = _opes_record_903(wid)
    wdir = _opes_dir_903("works", wid)
    views = {}
    for lk in ("day", "night"):
        for q in ("final", "look"):
            v = wdir / ("%s_%s_view.jpg" % (lk, q))
            if v.is_file():
                views[lk] = {"q": q, "src": _opes_data_url_903(v)}
                break
    try:
        with open(str(wdir / "recipe.json"), encoding="utf-8") as fh:
            recipe = json.load(fh)
    except Exception:
        recipe = {}
    return {"ok": True, "work": rec, "views": views, "recipe": recipe, "where": _tools_where_847(str(wdir)), "busy": _opes_busy_work_903(wid)}


def _opes_work_larger_903(wid):
    wid = str(wid or "")
    rec = _opes_record_903(wid)
    if not rec:
        return {"ok": False, "why": "that work is not here"}
    use, b = _tools_rec_866(rec.get("tool", "blender"))
    if not b:
        return {"ok": False, "why": "the Blender that made it is not kept here now"}
    st = _opes_settings_903()
    jobs = [_opes_add_job_903(wid, rec.get("title", "A scene"), lk, "final", use, st["when"], rec.get("src", "opes"))["id"]
            for lk in (rec.get("looks") or ["day"])]
    _opes_kick_903()
    return {"ok": True, "jobs": jobs}


def _opes_work_open_903(wid, look=None):
    wid = str(wid or "")
    rec = _opes_record_903(wid)
    if not rec:
        return {"ok": False, "why": "that work is not here"}
    wdir = _opes_dir_903("works", wid)
    lk = look if look in ("day", "night") else ("day" if (wdir / "scene_day.blend").is_file() else "night")
    blend = wdir / ("scene_%s.blend" % lk)
    if not blend.is_file():
        return {"ok": False, "why": "its scene is kept once its first picture is drawn"}
    use, b = _tools_rec_866(rec.get("tool", "blender"))
    if not b:
        return {"ok": False, "why": "the Blender that made it is not kept here now"}
    try:
        exe = b["exe"]
        if sys.platform.startswith("win"):
            launcher = os.path.join(os.path.dirname(exe), "blender-launcher.exe")
            subprocess.Popen([launcher if os.path.isfile(launcher) else exe, str(blend)], env=_tools_blender_env_847(use), close_fds=True,
                             creationflags=0x00000008 | 0x00000200)
        else:
            subprocess.Popen([exe, str(blend)], env=_tools_blender_env_847(use), close_fds=True, start_new_session=True,
                             stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "why": str(e)[:200]}


def _opes_work_show_903(wid):
    wid = str(wid or "")
    if not re.match(r"^w\d{10,16}$", wid) or not (_opes_dir_903("works") / wid).is_dir():
        return {"ok": False, "why": "that work is not here"}
    wdir = _opes_dir_903("works", wid)
    first = next((wdir / n for n in ("day_final.png", "day_look.png", "night_final.png", "night_look.png") if (wdir / n).is_file()), wdir)
    try:
        if sys.platform == "darwin":
            subprocess.Popen(["/usr/bin/open", "-R", str(first)])
        elif sys.platform.startswith("win"):
            subprocess.Popen(["explorer", "/select,", os.path.normpath(str(first))])
        else:
            subprocess.Popen(["xdg-open", str(wdir)])
        return {"ok": True}
    except Exception as e:
        return {"ok": False, "why": str(e)[:200]}


def _opes_work_save_903(win, wid, pic=None):
    wid = str(wid or "")
    rec = _opes_record_903(wid)
    if not rec:
        return {"ok": False, "why": "that work is not here"}
    wdir = _opes_dir_903("works", wid)
    names = [pic] if pic in ("day_final", "day_look", "night_final", "night_look") else ["day_final", "night_final", "day_look", "night_look"]
    src = next((wdir / (n + ".png") for n in names if (wdir / (n + ".png")).is_file()), None)
    if src is None:
        return {"ok": False, "why": "it has no picture yet"}
    try:
        import webview
        if win is None and getattr(webview, "windows", None):
            win = webview.windows[0]
        kinds = getattr(webview, "FileDialog", None)
        dialog = kinds.SAVE if kinds is not None else webview.SAVE_DIALOG
        stem = re.sub(r"[^\w\- ]+", "", rec.get("title", "Opes"))[:60].strip() or "Opes"
        got = win.create_file_dialog(dialog, save_filename="%s (%s).png" % (stem, src.stem.split("_")[0]))
        if isinstance(got, (list, tuple)):
            got = got[0] if got else None
        if not got:
            return {"ok": False, "why": "cancelled"}
        dest = str(got)
        if not dest.lower().endswith(".png"):
            dest += ".png"
        shutil.copyfile(str(src), dest)
        return {"ok": True, "where": _tools_where_847(dest)}
    except Exception as e:
        log_problem("tools_work_save", sys.exc_info())
        return {"ok": False, "why": str(e)[:200]}


def _opes_work_remove_903(wid):
    wid = str(wid or "")
    if not re.match(r"^w\d{10,16}$", wid) or not (_opes_dir_903("works") / wid).is_dir():
        return {"ok": False, "why": "that work is not here"}
    if _opes_busy_work_903(wid):
        return {"ok": False, "why": "it is still being drawn: stop its renders first"}
    try:
        shutil.rmtree(str(_opes_dir_903("works") / wid))
    except Exception:
        return {"ok": False, "why": "some of its files are in use: close Blender, then remove it again"}
    return {"ok": True}


# ---------------------------------------------------------------- room, and newer versions
def _opes_size_903(path):
    total = 0
    for root, dirs, files in os.walk(str(path)):
        for f in files:
            try:
                total += os.lstat(os.path.join(root, f)).st_size
            except OSError:
                pass
    return total


def _opes_disk_903():
    try:
        root = _tools_dir_847()
        kept = _tools_kept_847()
        parts = []
        for tid, name in (("blender", "Blender"), ("blender45", "Blender 4.5 LTS")):
            d = root / tid
            if not d.is_dir():
                continue
            for x in sorted(os.listdir(str(d))):
                if x == "user":
                    parts.append({"what": "%s's settings and add-ons" % name, "bytes": _opes_size_903(d / x), "kind": "user"})
                elif (d / x).is_dir():
                    now = kept.get(tid) and str(kept[tid].get("version", "")) == x
                    parts.append({"what": "%s %s" % (name, x), "bytes": _opes_size_903(d / x), "kind": "tool" if now else "old"})
        dl = root / "downloads"
        if dl.is_dir():
            parts.append({"what": "Downloads stopped part way", "bytes": _opes_size_903(dl), "kind": "old"})
        w = root / "opes" / "works"
        if w.is_dir():
            parts.append({"what": "Made in Opes", "bytes": _opes_size_903(w), "kind": "works"})
        total = sum(x["bytes"] for x in parts)
        free = shutil.disk_usage(str(root)).free
        return {"ok": True, "parts": parts, "total": total, "free": free, "clearable": sum(x["bytes"] for x in parts if x["kind"] == "old")}
    except Exception:
        log_problem("tools_disk", sys.exc_info())
        return {"ok": False, "why": "the folder could not be measured"}


def _opes_clear_903():
    root = _tools_dir_847()
    freed = 0
    with _TOOLS_LOCK_847:
        getting = any(not g["done"] for g in _TOOLS_GETS_847.values())
    if getting:
        return {"ok": False, "why": "something is being got: let it finish first"}
    kept = _tools_kept_847()
    try:
        dl = root / "downloads"
        if dl.is_dir():
            freed += _opes_size_903(dl)
            shutil.rmtree(str(dl), ignore_errors=True)
        for tid in ("blender", "blender45"):
            d = root / tid
            if not d.is_dir():
                continue
            for x in os.listdir(str(d)):
                if x == "user" or not (d / x).is_dir():
                    continue
                if kept.get(tid) and str(kept[tid].get("version", "")) == x:
                    continue
                freed += _opes_size_903(d / x)
                shutil.rmtree(str(d / x), ignore_errors=True)
    except Exception:
        log_problem("tools_clear", sys.exc_info())
    _tools_log_847("Cleared what can be made again", "%s freed: downloads stopped part way, and Blenders no longer kept." % _tools_mb_847(freed))
    return {"ok": True, "freed": freed}


def _opes_newer_903():
    """Only on her press: the makers' own lists, read now. Nothing is got."""
    found, why = [], []
    kept = _tools_kept_847()
    plat = _tools_plat_847()
    for tid in ("blender", "blender45"):
        r = kept.get(tid)
        if not r:
            continue
        have = str(r.get("version", ""))
        try:
            major = ".".join(have.split(".")[:2])
            idx = _tools_small_get_847("https://download.blender.org/release/", 4 << 20).decode("utf-8", "replace")
            lines = sorted(set(re.findall(r'href="Blender(\d+\.\d+)/"', idx)), key=_opes_vers_903)
            if tid == "blender45" or plat == "mac-x64":
                lines = [x for x in lines if x == major]   # 4.5 LTS keeps to 4.5 (an Intel Mac has nothing newer)
            best = have
            for ln in [x for x in lines if _opes_vers_903(x) >= _opes_vers_903(major)][-2:]:
                lst = _tools_small_get_847("https://download.blender.org/release/Blender%s/" % ln, 4 << 20).decode("utf-8", "replace")
                for v in re.findall(r'blender-(\d+\.\d+\.\d+)-', lst):
                    if _opes_vers_903(v) > _opes_vers_903(best):
                        best = v
            if best != have:
                found.append({"id": tid, "name": "Blender 4.5 LTS" if tid == "blender45" else "Blender", "have": have, "newer": best,
                              "how": "Its makers list it; Opes gets a newer Blender in a coming build of the app, checked as this one was."})
        except Exception:
            why.append("download.blender.org could not be read now")
    try:
        j = json.loads(_tools_small_get_847("https://extensions.blender.org/api/v1/extensions/", 32 << 20).decode("utf-8"))
        listed = {e.get("id"): e for e in (j.get("data") or []) if isinstance(e, dict)}
        for use in ("blender", "blender45"):
            ext = _opes_ext_dir_903(use)
            for aid in list(_OPES_ADDONS_903) + ["mpfb"]:
                if not (ext / aid).is_dir() or aid not in listed:
                    continue
                try:
                    m = re.search(r'^\s*version\s*=\s*"([^"]+)"', open(str(ext / aid / "blender_manifest.toml"), encoding="utf-8").read(), re.M)
                    have = m.group(1) if m else ""
                except Exception:
                    have = ""
                nv = str(listed[aid].get("version", ""))
                if have and _opes_vers_903(nv) > _opes_vers_903(have):
                    found.append({"id": aid, "name": _OPES_ADDONS_903.get(aid, {}).get("name", "MPFB"), "have": have, "newer": nv, "addon": True,
                                  "tid": use, "how": "Press Get the newer one: it comes from its makers' list, checked against the fingerprint that list gives."})
    except Exception:
        why.append("extensions.blender.org could not be read now")
    _tools_log_847("Looked for newer versions", ("%d newer: " % len(found) + ", ".join("%s %s" % (f["name"], f["newer"]) for f in found))
                   if found else "Everything kept is the newest its makers list.")
    return {"ok": True, "found": found, "why": why}


'''

CODE = CODE.replace("__OPES_SCENE__", repr(SCENE))
rep('''def _load_state():''', CODE + '''def _load_state():''')

open(p, "w", encoding="utf-8").write(s)
print("patched", p)

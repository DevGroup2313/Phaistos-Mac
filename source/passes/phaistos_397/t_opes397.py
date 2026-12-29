"""Phaistos 3.97: the computer app's side of Opes, further (opes_app397.py, in phaistos_app.py), its functions run on their own with
a stand-in Blender: the add-ons (offered, refused without Blender, got, kept, removed, got back), recipes checked, scenes drawn through the
queue by Day and by Night, quiet hours, a render paused, carried on and stopped, Made in Opes and its records, the full picture asked for,
room measured and cleared, and newer versions read from stand-in lists.
With --real (Linux): the real Blender kept at /home/user/tools/blender-4.5.17-linux-x64 draws a recipe by Day and by Night, and an add-on
is got for real from extensions.blender.org, checked, added and removed.
    python3 -I t_opes397.py <phaistos_app.py patched by opes_app397.py> [--real]"""
import hashlib, json, os, pathlib, re, shutil, ssl, stat, subprocess, sys, tempfile, threading, time, urllib.error, urllib.parse, urllib.request
import zipfile

src = open(sys.argv[1], encoding="utf-8").read()
REAL = "--real" in sys.argv
code = src[src.index("# ---------------------------------------------------------------- 8.47: Opes"):src.index("def _load_state():")]
home = tempfile.mkdtemp(prefix="opes903-home-")
os.environ["HOME"] = home
probs = []


class _InstallStopped(Exception):
    pass


g = {"os": os, "sys": sys, "re": re, "json": json, "time": time, "hashlib": hashlib, "pathlib": pathlib, "shutil": shutil, "ssl": ssl,
     "subprocess": subprocess, "threading": threading, "urllib": urllib, "APP_NAME": "Phaistos", "APP_FOLDER": "Phaistos",
     "_CERT_FILE": None, "log_problem": lambda *a: probs.append(a[0]), "_InstallStopped": _InstallStopped,
     "_is_cert_error": lambda e: "certificate" in str(e).lower(), "_curl_fetch": lambda *a: False}
exec(code, g)
ok = [0, 0]


def check(c, m, d=None):
    print(("PASS " if c else "FAIL ") + m + ("" if c or d is None else "  " + repr(d)[:500]))
    ok[0 if c else 1] += 1


def until(fn, secs, step=0.25):
    t0 = time.time()
    while time.time() - t0 < secs:
        v = fn()
        if v:
            return v
        time.sleep(step)
    return fn()


tools = pathlib.Path(home) / ".local" / "share" / "phaistos" / "tools"
A = g["_opes_addons_903"]()
check(A.get("ok") and not A["blender"]["kept"] and set(A["addons"]) >= {"antlandscape", "sapling_tree_gen", "archimesh", "extra_mesh_objects",
      "sun_position"} and A["addons"]["sapling_tree_gen"]["size"] == "41 MB" and A["addons"]["antlandscape"]["size"] == "61 KB",
      "the add-ons offered, each with its size, with no Blender yet", A.get("addons", {}).get("antlandscape"))
r = g["_opes_addon_get_903"]("antlandscape")
check(not r.get("ok") and "Blender" in r.get("why", ""), "an add-on asks for Blender first", r)
check(not g["_opes_addon_get_903"]("../../etc").get("ok"), "an add-on not written here is refused")
r = g["_opes_scene_903"]({"objects": []})
check(not r.get("ok") and r.get("need") == "blender", "a scene asks for Blender first", r)

# recipes checked
R = g["_opes_recipe_903"]
check(R(5)[0] is None and R("not json")[0] is None and R("x" * 300000)[0] is None, "a recipe that is not an object, not readable or too long is refused")
r, _ = R({"title": "t" * 500, "objects": [{"shape": "cube", "at": [0, 0, 0], "f": {"a": {"b": {"c": {"d": {"e": 1}}}}}}] * 120,
          "lights": [{}] * 30, "x": float("nan")})
check(len(r["objects"]) == 80 and len(r["lights"]) == 12 and len(r["title"]) == 120 and r["x"] == 0
      and r["objects"][0]["f"]["a"]["b"] is None, "a recipe is cut to its limits: 80 shapes, 12 lights, short words, plain values", r["objects"][0])

# a stand-in Blender: draws a recipe (writes the pictures), adds and removes add-ons, and pauses when asked (it sleeps between samples)
fake = pathlib.Path(home) / "fake-blender"
fake.write_text(r'''#!/usr/bin/env python3
import json, os, sys, time, zipfile, shutil
a = sys.argv[1:]
user = os.environ.get("BLENDER_USER_RESOURCES", "")
if "--command" in a:
    i = a.index("--command")
    if a[i + 1:i + 3] == ["extension", "install-file"]:
        z = a[-1]
        name = os.path.basename(z)[7:-4]
        d = os.path.join(user, "extensions", "user_default", name)
        os.makedirs(d, exist_ok=True)
        with zipfile.ZipFile(z) as zf:
            zf.extractall(d)
        print('STATUS Installed "%s"' % name)
        sys.exit(0)
    if a[i + 1:i + 3] == ["extension", "remove"]:
        name = a[i + 3].split(".", 1)[1]
        shutil.rmtree(os.path.join(user, "extensions", "user_default", name), ignore_errors=True)
        print('STATUS Removed "%s"' % name)
        sys.exit(0)
if "--version" in a:
    print("Blender 5.3.1"); sys.exit(0)
rest = a[a.index("--") + 1:]
recipe, out, q, look = rest[0], rest[1], rest[2], rest[3]
r = json.load(open(recipe))
slow = float(r.get("slow", 0))
print("OPES: rendering 96x36, 4 samples, on CPU", flush=True)
for n in range(1, 5):
    print("Fra:1 Mem:12M | Scene, ViewLayer | Sample %d/4" % n, flush=True)
    time.sleep(slow)
if r.get("fail"):
    print("Error: the scene broke"); sys.exit(3)
for name in ("%s_%s.png", "%s_%s_thumb.jpg", "%s_%s_view.jpg", "scene_%s.blend"):
    nm = name % ((look, q) if name.count("%s") == 2 else (look,))
    open(os.path.join(out, nm), "wb").write(b"\xff\xd8 picture " + look.encode())
json.dump({"blender": "5.3.1", "look": look, "quality": q, "size": [96, 36], "samples": 4, "device": "CPU", "seconds": 0.4, "warnings": []},
          open(os.path.join(out, "made_%s_%s.json" % (look, q)), "w"))
print("OPES: done", flush=True)
''')
fake.chmod(fake.stat().st_mode | stat.S_IEXEC)
(tools / "blender" / "5.3.1").mkdir(parents=True, exist_ok=True)
g["_tools_write_847"]("kept.json", {"blender": {"version": "5.3.1", "exe": str(fake), "check": str(fake), "path": str(tools / "blender" / "5.3.1")}})

# settings
S = g["_opes_settings_903"]({"cores": 3, "gpu": False, "when": "now"})
S2 = g["_opes_settings_903"]()
check(S2["cores"] == 3 and S2["gpu"] is False and S2["when"] == "now" and S2["coresMax"] >= 1 and S2["night"] == [22, 7],
      "the heat guard and quiet hours are kept", S2)
check(g["_opes_settings_903"]({"cores": 9999})["cores"] == S2["coresMax"], "no more cores than the computer has")
g["_opes_settings_903"]({"cores": 0})

# a scene by Day and by Night through the queue
r = g["_opes_scene_903"]({"title": "A temple", "objects": [{"shape": "column"}]}, {"look": "both", "src": "chat"})
check(r.get("ok") and len(r.get("jobs", [])) == 2 and r["work"].startswith("w"), "a recipe makes a work and two renders, Day and Night", r)
wid = r["work"]
done = until(lambda: all(g["_opes_queue_job_903"](j)["state"] == "done" for j in r["jobs"]), 30)
check(done, "both renders are drawn, one after the other", [g["_opes_queue_job_903"](j) for j in r["jobs"]])
W = g["_opes_works_903"]()
w0 = W["works"][0] if W.get("works") else {}
check(W.get("ok") and w0.get("id") == wid and w0["pics"] == {"day": "look", "night": "look"} and w0["thumbs"]["day"].startswith("data:image/jpeg;base64,")
      and w0["src"] == "chat" and w0["first"] == "day", "Made in Opes shows the work, its Day and Night pictures side by side", w0)
d = g["_opes_work_903"](wid)
check(d.get("ok") and d["views"]["night"]["src"].startswith("data:image/jpeg") and d["recipe"]["title"] == "A temple"
      and set(d["work"]["pictures"]) == {"day_look", "night_look"} and d["work"]["made_with"][0]["what"] == "Blender" and d["work"]["free"] is True,
      "its record: what made it, its pictures, and that it is free for any use", d.get("work"))
check(not g["_opes_work_903"]("../x").get("ok") and not g["_opes_work_903"]("w123").get("ok"), "a work that is not here is refused")
cmd_ok = (tools / "opes" / "opes_scene.py").read_text() == g["_OPES_SCENE_903"]
check(cmd_ok, "the scene script used is the one written into the app")

# quiet hours: the night
h = time.localtime().tm_hour
g["_opes_settings_903"]({"night": [(h + 2) % 24, (h + 3) % 24]})
r2 = g["_opes_scene_903"]({"title": "Later"}, {"look": "day", "when": "night"})
j2 = r2["jobs"][0]
w = until(lambda: "night" in g["_opes_queue_job_903"](j2).get("line", ""), 20)
check(w and g["_opes_queue_job_903"](j2)["state"] == "waiting", "a render kept for the night waits for it", g["_opes_queue_job_903"](j2))
q = g["_opes_queue_903"]()
check(q["busy"] and any(x["id"] == j2 for x in q["jobs"]), "the queue shows it waiting")
check(g["_opes_queue_stop_903"](j2).get("ok") and g["_opes_queue_job_903"](j2)["state"] == "stopped", "a waiting render can be stopped before it begins")
g["_opes_settings_903"]({"night": [22, 7]})

# paused, carried on, stopped
r3 = g["_opes_scene_903"]({"title": "Slow", "slow": 1.2}, {"look": "day"})
j3 = r3["jobs"][0]
until(lambda: g["_opes_queue_job_903"](j3)["state"] == "working" and g["_opes_queue_job_903"](j3)["n"] >= 1, 20)
check(g["_opes_queue_hold_903"](j3, True).get("ok") and g["_opes_queue_job_903"](j3)["state"] == "paused", "a render is paused")
n1 = g["_opes_queue_job_903"](j3)["n"]
time.sleep(2.6)
check(g["_opes_queue_job_903"](j3)["n"] == n1, "while paused it does not move on", (n1, g["_opes_queue_job_903"](j3)["n"]))
check(g["_opes_queue_hold_903"](j3, False).get("ok") and g["_opes_queue_job_903"](j3)["state"] == "working", "and carries on")
until(lambda: g["_opes_queue_job_903"](j3)["n"] > n1, 8)
check(g["_opes_queue_job_903"](j3)["n"] > n1, "it moves on again")
check(not g["_opes_work_remove_903"](r3["work"]).get("ok"), "a work being drawn cannot be removed")
check(g["_opes_queue_stop_903"](j3).get("ok") and until(lambda: g["_opes_queue_job_903"](j3)["line"] == "Stopped", 10), "and is stopped")

# held before it begins, then carried on
r4 = g["_opes_scene_903"]({"title": "Held", "slow": 0.6}, {"look": "day"})
r5 = g["_opes_scene_903"]({"title": "After"}, {"look": "night"})
j4, j5 = r4["jobs"][0], r5["jobs"][0]
time.sleep(0.4)
st5 = g["_opes_queue_job_903"](j5)
check(st5["state"] == "waiting" and st5["ahead"] >= 1, "a render waits its turn behind another", st5)
check(g["_opes_queue_hold_903"](j5, True).get("ok") and g["_opes_queue_job_903"](j5)["state"] == "held", "a waiting render can be held")
until(lambda: g["_opes_queue_job_903"](j4)["state"] == "done", 20)
time.sleep(1.0)
check(g["_opes_queue_job_903"](j5)["state"] == "held", "a held render does not begin")
check(g["_opes_queue_hold_903"](j5, False).get("ok") and until(lambda: g["_opes_queue_job_903"](j5)["state"] == "done", 20), "carried on, it is drawn")

# a failed render says why
r6 = g["_opes_scene_903"]({"title": "Broken", "fail": True}, {"look": "day"})
f6 = until(lambda: g["_opes_queue_job_903"](r6["jobs"][0])["state"] == "failed" and g["_opes_queue_job_903"](r6["jobs"][0]), 20)
check(f6 and "broke" in f6.get("why", ""), "a render that fails says why", f6)

# the full picture
r7 = g["_opes_work_larger_903"](wid)
check(r7.get("ok") and len(r7["jobs"]) == 2, "the full picture asked for, by Day and by Night", r7)
until(lambda: all(g["_opes_queue_job_903"](j)["state"] == "done" for j in r7["jobs"]), 30)
W = g["_opes_works_903"]()
w0 = [x for x in W["works"] if x["id"] == wid][0]
check(w0["pics"] == {"day": "final", "night": "final"} and g["_opes_work_903"](wid)["views"]["day"]["q"] == "final",
      "Made in Opes shows the full pictures once drawn", w0["pics"])
check(g["_opes_work_remove_903"](wid).get("ok") and not (tools / "opes" / "works" / wid).exists(), "a work is removed with its folder")

# add-ons: got (from a stand-in of the platform), kept, removed, got back
zbytes = io_b = None
zpath = pathlib.Path(home) / "a.zip"
with zipfile.ZipFile(str(zpath), "w") as zf:
    zf.writestr("blender_manifest.toml", 'schema_version = "1.0.0"\nid = "antlandscape"\nversion = "0.2.0"\n')
    zf.writestr("__init__.py", "# stand-in\n")
zsha = hashlib.sha256(zpath.read_bytes()).hexdigest()
g["_OPES_ADDONS_903"]["antlandscape"].update({"sha": zsha, "size": zpath.stat().st_size})
real_fetch = g["_tools_fetch_847"]


def fake_fetch(url, part, size, sha, hosts, gg, say):
    check(hosts == ("extensions.blender.org",) and url.startswith("https://extensions.blender.org/"), "an add-on comes only from Blender's platform")
    shutil.copyfile(str(zpath), str(part))
    if hashlib.sha256(part.read_bytes()).hexdigest() != sha:
        raise RuntimeError("its fingerprint did not match")


g["_tools_fetch_847"] = fake_fetch
r = g["_opes_addon_get_903"]("antlandscape")
check(r.get("ok"), "an add-on is got", r)
pr = until(lambda: g["_tools_progress_847"]("addon:antlandscape")["done"] and g["_tools_progress_847"]("addon:antlandscape"), 20)
check(pr and pr["ok"], "and added to the Blender kept here", pr)
A = g["_opes_addons_903"]()
check(A["addons"]["antlandscape"]["kept"] and A["addons"]["antlandscape"]["has"] == "0.2.0" and A["wanted"] == ["antlandscape"],
      "it shows as kept, its version read from its own list, and noted", A["addons"]["antlandscape"])
check(A["addons"]["sapling_tree_gen"]["fits"], "Sapling Tree Gen fits Blender 5.3")
check(g["_opes_addon_remove_903"]("antlandscape").get("ok") and not g["_opes_addons_903"]()["addons"]["antlandscape"]["kept"]
      and g["_opes_addons_903"]()["wanted"] == [], "removed by Blender's own command")
g["_opes_wanted_903"]("blender", "antlandscape", True)
r = g["_opes_addons_back_903"]()
check(r.get("ok") and r["started"] == ["antlandscape"], "the add-ons she had are got back", r)
until(lambda: g["_tools_progress_847"]("addon:antlandscape")["done"], 20)
check(g["_opes_addons_903"]()["addons"]["antlandscape"]["kept"], "and kept again")
g["_tools_fetch_847"] = real_fetch
# an older Blender: Sapling Tree Gen asks for 5.2
g["_tools_write_847"]("kept.json", {"blender": {"version": "4.5.9", "exe": str(fake), "check": str(fake), "path": str(tools / "blender" / "4.5.9")}})
A = g["_opes_addons_903"]()
check(not A["addons"]["sapling_tree_gen"]["fits"] and "5.2" in A["addons"]["sapling_tree_gen"]["why"]
      and not g["_opes_addon_get_903"]("sapling_tree_gen").get("ok"), "an add-on that needs a newer Blender says so, and is not got",
      A["addons"]["sapling_tree_gen"])
g["_tools_write_847"]("kept.json", {"blender": {"version": "5.3.1", "exe": str(fake), "check": str(fake), "path": str(tools / "blender" / "5.3.1")}})

# room
(tools / "downloads").mkdir(exist_ok=True)
(tools / "downloads" / "x.part").write_bytes(b"0" * 5000)
(tools / "blender" / "5.2.0").mkdir(parents=True, exist_ok=True)
(tools / "blender" / "5.2.0" / "old").write_bytes(b"0" * 7000)
D = g["_opes_disk_903"]()
kinds = {x["what"]: x["kind"] for x in D.get("parts", [])}
check(D.get("ok") and kinds.get("Blender 5.2.0") == "old" and kinds.get("Blender 5.3.1") == "tool" and kinds.get("Downloads stopped part way") == "old"
      and D["clearable"] >= 12000, "the room each part takes, and what can be cleared", D)
C = g["_opes_clear_903"]()
check(C.get("ok") and C["freed"] >= 12000 and not (tools / "blender" / "5.2.0").exists() and (tools / "blender" / "5.3.1").exists(),
      "clearing takes only what can be made again", C)

# newer versions, from stand-in lists
pages = {"https://download.blender.org/release/": '<a href="Blender5.2/">x</a><a href="Blender5.3/">x</a><a href="Blender5.4/">x</a>',
         "https://download.blender.org/release/Blender5.3/": '<a href="blender-5.3.1-linux-x64.tar.xz">',
         "https://download.blender.org/release/Blender5.4/": '<a href="blender-5.4.0-linux-x64.tar.xz"><a href="blender-5.4.1-macos-arm64.dmg">',
         "https://extensions.blender.org/api/v1/extensions/": json.dumps({"data": [{"id": "antlandscape", "version": "0.3.0"}]})}
g["_tools_small_get_847"] = lambda url, limit=0: pages[url].encode()
N = g["_opes_newer_903"]()
names = {(f["id"], f["newer"]) for f in N.get("found", [])}
check(N.get("ok") and ("blender", "5.4.1") in names and ("antlandscape", "0.3.0") in names, "newer versions are read from the makers' lists", N)
check(not probs, "no problems logged", probs[:3])

if REAL:
    B = "/home/user/tools/blender-4.5.17-linux-x64/blender"
    g["_tools_write_847"]("kept.json", {"blender": {"version": "4.5.17", "exe": B, "check": B, "path": os.path.dirname(B)}})
    del g["_tools_small_get_847"]
    exec(code[code.index("def _tools_small_get_847"):code.index("def _tools_listed_847")], g)
    g["_tools_fetch_847"] = real_fetch
    recipe = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t1", "recipe.json")))
    r = g["_opes_scene_903"](recipe, {"look": "both", "src": "test"})
    t0 = time.time()
    fin = until(lambda: all(g["_opes_queue_job_903"](j)["state"] in ("done", "failed") for j in r["jobs"]), 600, 1.0)
    sts = [g["_opes_queue_job_903"](j) for j in r["jobs"]]
    check(fin and all(s["state"] == "done" for s in sts), "the real Blender draws a recipe by Day and by Night (%.0f s)" % (time.time() - t0), sts)
    d = g["_opes_work_903"](r["work"])
    check(d.get("ok") and d["views"]["day"]["src"].startswith("data:image/jpeg") and d["work"]["blender"].startswith("4.5.17")
          and not d["work"]["pictures"]["day_look"]["warnings"], "its record names Blender 4.5.17, with no warnings", d.get("work"))
    pathlib.Path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t1", "real_day.jpg")).write_bytes(
        __import__("base64").b64decode(d["views"]["day"]["src"].split(",", 1)[1]))
    g["_OPES_ADDONS_903"]["antlandscape"].update({"sha": "230571bc14c50952f3af99b70fdb365cf0cee503382975dc38149407a5a4c8c0", "size": 60899})
    r = g["_opes_addon_get_903"]("antlandscape")
    pr = until(lambda: g["_tools_progress_847"]("addon:antlandscape")["done"] and g["_tools_progress_847"]("addon:antlandscape"), 300, 1.0)
    check(pr and pr["ok"] and g["_opes_addons_903"]()["addons"]["antlandscape"]["has"] == "0.2.0",
          "A.N.T. Landscape got for real from extensions.blender.org, checked and added", pr)
    check(g["_opes_addon_remove_903"]("antlandscape").get("ok") and not g["_opes_addons_903"]()["addons"]["antlandscape"]["kept"],
          "and removed by Blender's own command")
print("%d passed, %d failed" % tuple(ok))
sys.exit(1 if ok[1] else 0)

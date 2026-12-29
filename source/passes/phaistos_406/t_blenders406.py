"""Phaistos 4.06: Blender 5.0, 5.1 and 5.2 on Opes (blenders406.py), its functions run on their own with stand-in Blenders: each
written from its makers' own list (version, address, size, fingerprint), offered on a Mac with Apple silicon only and not listed anywhere
else, its makers' list read again, unpacked into its own folder and started with its own settings, opened and rendered with as itself,
removed without touching any other Blender; add-ons and scenes find it by name; Room and Clear know its folder; Newer looks within its own
line only. Blender 5.3, Blender 4.5 LTS and MPFB stay as they were.
With --real (Linux, about 400 MB): Blender 5.0.1 for Linux, from its makers, got for real, checked against their list, kept in its own
folder and started, then removed (the Linux build is written into this test only: Opes offers 5.0 on a Mac with Apple silicon).
    python3 -I t_blenders406.py <phaistos_app.py patched by blenders406.py> [--real]"""
import hashlib, io, json, os, pathlib, re, shutil, ssl, subprocess, sys, tarfile, tempfile, threading, time
import urllib.error, urllib.parse, urllib.request

src = open(sys.argv[1], encoding="utf-8").read()
REAL = "--real" in sys.argv
NAME = "Phaistos"
code = src[src.index("# ---------------------------------------------------------------- 8.47: Opes"):src.index("def _load_state():")]
home = tempfile.mkdtemp(prefix="opes406-home-")
os.environ["HOME"] = home
probs = []


class _InstallStopped(Exception):
    pass


g = {"os": os, "sys": sys, "re": re, "json": json, "time": time, "hashlib": hashlib, "pathlib": pathlib, "shutil": shutil, "ssl": ssl,
     "subprocess": subprocess, "threading": threading, "urllib": urllib, "APP_NAME": NAME, "APP_FOLDER": NAME,
     "_CERT_FILE": None, "log_problem": lambda *a: probs.append(a[0]), "_InstallStopped": _InstallStopped,
     "_is_cert_error": lambda e: "certificate" in str(e).lower(), "_curl_fetch": lambda *a: False}
exec(code, g)
ok = [0, 0]


def check(c, m, d=None):
    print(("PASS " if c else "FAIL ") + m + ("" if c or d is None else "  " + repr(d)[:500]))
    ok[0 if c else 1] += 1


def wait(fn, arg, secs):
    t0 = time.time()
    while time.time() - t0 < secs:
        r = fn(arg)
        if r.get("done"):
            return r
        time.sleep(0.5)
    return fn(arg)


tools = pathlib.Path(home) / ".local" / "share" / NAME.lower() / "tools"
T = g["_TOOLS_847"]
WANT = {"blender50": ("Blender 5.0", "5.0.1", 318854192, "102a81ddee5346c96339c6a529069a2d52df05f330eb9bfd431c8dd79fb4afb6"),
        "blender51": ("Blender 5.1", "5.1.2", 335350362, "f104ffee2ba6aee32328e5c203b7e4608d8a1745f7bbcf2766f3b9777e8fbe17"),
        "blender52": ("Blender 5.2", "5.2.6", 346317787, "443a85db32d012141f7420a656f6eea6199a93e29fa32d306de087bb4b48abde")}
for tid, (name, ver, size, sha) in WANT.items():
    t = T.get(tid) or {}
    line = ver.rsplit(".", 1)[0]
    b = (t.get("builds") or {}).get("mac-arm64")
    check(t.get("name") == name and t.get("only") == "mac-arm64" and t.get("hosts") == ("download.blender.org",)
          and list(t.get("builds", {})) == ["mac-arm64"]
          and b == (ver, "https://download.blender.org/release/Blender%s/blender-%s-macos-arm64.dmg" % (line, ver), size, sha),
          "%s is written for a Mac with Apple silicon alone: %s from its makers' %s folder, its size and fingerprint" % (name, ver, line), t)
check(T["blender"]["builds"]["mac-arm64"][0] == "5.3.1" and T["blender45"]["builds"]["mac-arm64"][0] == "4.5.18"
      and T["blender45"]["name"] == "Blender 4.5 LTS" and T["mpfb"]["needs"] == "blender" and "only" not in T["blender"],
      "Blender 5.3, Blender 4.5 LTS and MPFB stay as they were")
OWN = g["_BL_OWN_908"]
check(OWN == {"blender45": "Blender 4.5 LTS", "blender50": "Blender 5.0", "blender51": "Blender 5.1", "blender52": "Blender 5.2"}
      and g["_bl_dir_908"]("blender") == "blender" and g["_bl_dir_908"]("mpfb") == "blender" and g["_bl_dir_908"]("blender51") == "blender51",
      "each Blender with a copy of its own has its own folder; any other key means Blender's", OWN)

# what is offered where
real_plat = g["_tools_plat_847"]
for plat in ("linux-x64", "win-x64", "win-arm64", "mac-x64"):
    g["_tools_plat_847"] = lambda plat=plat: plat
    st = g["_tools_state_847"]()
    check(st["ok"] and not any(k in st["tools"] for k in WANT) and "blender" in st["tools"] and "blender45" in st["tools"],
          "on %s Opes does not list Blender 5.0, 5.1 or 5.2; Blender and 4.5 LTS are listed as before" % plat, sorted(st["tools"]))
    r = g["_tools_get_847"]("blender51")
    check(not r.get("ok") and r.get("why") == "Opes keeps Blender 5.1 on a Mac with Apple silicon only",
          "and asked for there, 5.1 says where Opes keeps it (%s)" % plat, r)
g["_tools_plat_847"] = lambda: "mac-arm64"
st = g["_tools_state_847"]()
sizes = {"blender50": "319 MB", "blender51": "335 MB", "blender52": "346 MB"}
check(st["ok"] and all(st["tools"].get(k, {}).get("offered") == WANT[k][1] and st["tools"][k]["size"] == sizes[k] and not st["tools"][k]["kept"]
                       and "same" not in st["tools"][k] for k in WANT),
      "on a Mac with Apple silicon, 5.0.1, 5.1.2 and 5.2.6 are offered, each by its size", {k: st["tools"].get(k) for k in WANT})
check(st["tools"]["blender"]["offered"] == "5.3.1" and st["tools"]["blender45"]["offered"] == "4.5.18", "beside Blender 5.3.1 and 4.5 LTS")
for k in WANT:
    env = g["_tools_blender_env_847"](k)
    check(env["BLENDER_USER_RESOURCES"] == str(tools / k / "user"), "%s keeps its settings in a folder of its own (%s/user)" % (OWN[k], k),
          env["BLENDER_USER_RESOURCES"])
check(g["_tools_blender_env_847"]()["BLENDER_USER_RESOURCES"] == str(tools / "blender" / "user")
      and g["_tools_blender_env_847"]("blender45")["BLENDER_USER_RESOURCES"] == str(tools / "blender45" / "user"),
      "Blender 5.3's and 4.5 LTS's settings stay where they were")

# its makers' list, read again
b52 = T["blender52"]["builds"]["mac-arm64"]
asked = []
g["_tools_small_get_847"] = lambda url, limit=0: (asked.append(url) or ("%s  blender-5.2.6-linux-x64.tar.xz\n%s  blender-5.2.6-macos-arm64.dmg\n"
                                                                          % ("0" * 64, b52[3])).encode())
check(g["_tools_listed_847"]("blender52", b52) == "list" and asked == ["https://download.blender.org/release/Blender5.2/blender-5.2.6.sha256"],
      "its makers' 5.2.6 list is read again and gives the same fingerprint: checked twice", asked)
g["_tools_small_get_847"] = lambda url, limit=0: ("%s  blender-5.2.6-macos-arm64.dmg\n" % ("1" * 64)).encode()
try:
    g["_tools_listed_847"]("blender52", b52)
    check(False, "a 5.2 list with another fingerprint stops everything")
except ValueError as ex:
    check("another fingerprint" in str(ex), "a 5.2 list with another fingerprint stops everything")

# unpacked into its own folder, and started with its own settings (a Linux stand-in: the Mac path is the one Blender and 4.5 LTS use)
d = tempfile.mkdtemp(prefix="opes406-")
tp = os.path.join(d, "b51.tar.xz")
with tarfile.open(tp, "w:xz") as t:
    data = ("#!%s\nimport os, sys\nprint('Blender 5.1.2', os.environ.get('BLENDER_USER_RESOURCES', ''))\n" % sys.executable).encode()
    i = tarfile.TarInfo("blender-5.1.2-linux-x64/blender")
    i.size, i.mode = len(data), 0o755
    t.addfile(i, io.BytesIO(data))
rec = g["_tools_unpack_847"]("blender51", "5.1.2", "linux-x64", pathlib.Path(tp), tools, lambda **k: None)
check(rec["path"] == str(tools / "blender51" / "5.1.2") and rec["says"].startswith("Blender 5.1.2")
      and rec["says"].endswith(str(tools / "blender51" / "user")) and not (tools / "blender" / "5.1.2").exists(),
      "unpacked into blender51/5.1.2 and started once with its own settings", rec)
shutil.rmtree(str(tools / "blender51"), ignore_errors=True)


def stand_in(folder, says):
    f = tools / folder / "blender"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("""#!%s
import os, sys, time
a = sys.argv[1:]
if '--version' in a:
    print(%r); sys.exit(0)
out = a[a.index('-o') + 1].replace('####', '0001') + '.png'
open(out + '.env', 'w').write(os.environ.get('BLENDER_USER_RESOURCES', ''))
for n in range(1, 5):
    print('Fra:1 Mem:93.67M | Time:00:01.32 | Remaining:00:03.41 | Scene, ViewLayer | Sample %%d/4' %% n, flush=True)
open(out, 'wb').write(%r)
print("Saved: '%%s'" %% out)
""" % (sys.executable, says, says.encode()))
    f.chmod(0o755)
    return f


F = {"blender": stand_in("blender/5.3.1", "Blender 5.3.1"), "blender45": stand_in("blender45/4.5.18", "Blender 4.5.18"),
     "blender50": stand_in("blender50/5.0.1", "Blender 5.0.1"), "blender51": stand_in("blender51/5.1.2", "Blender 5.1.2"),
     "blender52": stand_in("blender52/5.2.6", "Blender 5.2.6")}
V = {"blender": "5.3.1", "blender45": "4.5.18", "blender50": "5.0.1", "blender51": "5.1.2", "blender52": "5.2.6"}
g["_tools_write_847"]("kept.json", {k: {"version": V[k], "exe": str(f), "check": str(f), "path": str(f.parent)} for k, f in F.items()})
st = g["_tools_state_847"]()
check(all(st["tools"][k]["kept"] and st["tools"][k]["version"] == V[k] for k in F), "five Blenders kept side by side, each said with its version",
      {k: st["tools"][k].get("version") for k in F})
opened = []


class FakeSub:
    def __getattr__(self, k):
        return getattr(subprocess, k)

    @staticmethod
    def Popen(args, **kw):
        opened.append((args, kw.get("env", {}).get("BLENDER_USER_RESOURCES")))
        return None


g["subprocess"] = FakeSub()
res = {k: g["_tools_open_847"](k) for k in ("blender50", "blender51", "blender52", "blender")}
g["subprocess"] = subprocess
check(all(r.get("ok") for r in res.values()) and opened == [([str(F[k])], str(tools / g["_bl_dir_908"](k) / "user"))
                                                            for k in ("blender50", "blender51", "blender52", "blender")],
      "Open on each row opens that very Blender, with its own settings", opened)
scene = os.path.join(d, "Temple test.blend")
open(scene, "wb").write(b"BLENDER")
g["_tools_ask_blend_847"] = lambda win: scene
r = g["_tools_render_847"](None, {"tool": "blender51", "quality": "look"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
out = j.get("out", "")
check(r.get("ok") and j["ok"] and open(out, "rb").read() == b"Blender 5.1.2" and open(out + ".env").read() == str(tools / "blender51" / "user"),
      "a render asked of Blender 5.1 is made by it, with its own settings", (r, j))
log = g["_tools_read_847"]("opes_log.json", [])
check(log and log[0]["title"] == "Rendered Temple test with Blender 5.1.2", "the log names the Blender that rendered", log[:1])
r = g["_tools_render_847"](None, {"quality": "final"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
check(r.get("ok") and j["ok"] and open(j["out"], "rb").read() == b"Blender 5.3.1", "a render asked of no Blender in particular is Blender 5.3's, as before", j)
r = g["_tools_render_847"](None, {"tool": "../blender", "quality": "final"})
j = wait(g["_tools_job_847"], r.get("job"), 30)
check(r.get("ok") and open(j["out"], "rb").read() == b"Blender 5.3.1", "a tool name not written here means Blender 5.3, never a folder", j)

# add-ons and scenes: the Blender asked for by name; with no Blender 5.3 kept, the newest of 5.2, 5.1, 5.0, then 4.5 LTS
check(g["_opes_which_903"]("blender50")[0] == "blender50" and g["_opes_which_903"]("blender52")[0] == "blender52"
      and g["_opes_which_903"](None)[0] == "blender" and g["_opes_which_903"]("nonsense")[0] == "blender",
      "add-ons and scenes find each Blender by name; asked for none, Blender 5.3 as before")
check(g["_opes_ext_dir_903"]("blender52") == tools / "blender52" / "user" / "extensions" / "user_default"
      and g["_opes_ext_dir_903"]("blender") == tools / "blender" / "user" / "extensions" / "user_default",
      "each Blender's add-ons live in its own settings folder")
kept = g["_tools_read_847"]("kept.json", {})
g["_tools_write_847"]("kept.json", {k: v for k, v in kept.items() if k in ("blender45", "blender51", "blender52")})
check(g["_opes_which_903"](None)[0] == "blender52", "with no Blender 5.3 kept, the newest kept (5.2) is used")
g["_tools_write_847"]("kept.json", {k: v for k, v in kept.items() if k in ("blender45", "blender50")})
check(g["_opes_which_903"](None)[0] == "blender50", "then 5.0, before 4.5 LTS")
g["_tools_write_847"]("kept.json", {k: v for k, v in kept.items() if k == "blender45"})
check(g["_opes_which_903"](None)[0] == "blender45", "and 4.5 LTS last, as before")
g["_tools_write_847"]("kept.json", kept)

# room and clear: each folder by its name; an older copy cleared, the kept one never
(tools / "blender52" / "5.2.5").mkdir(parents=True)
(tools / "blender52" / "5.2.5" / "old.bin").write_bytes(b"x" * 4096)
(tools / "blender52" / "user").mkdir(parents=True, exist_ok=True)
D = g["_opes_disk_903"]()
whats = [p["what"] for p in D.get("parts", [])]
check(D.get("ok") and "Blender 5.2 5.2.6" in whats and "Blender 5.2 5.2.5" in whats and "Blender 5.2's settings and add-ons" in whats
      and "Blender 5.0 5.0.1" in whats and "Blender 5.1 5.1.2" in whats
      and [p["kind"] for p in D["parts"] if p["what"] == "Blender 5.2 5.2.5"] == ["old"], "Room names each Blender's folder, the older copy as clearable", whats)
C = g["_opes_clear_903"]()
check(C.get("ok") and not (tools / "blender52" / "5.2.5").exists() and F["blender52"].exists() and (tools / "blender52" / "user").exists(),
      "Clear takes the older 5.2 copy and keeps the kept one and its settings", C)

# newer, on her press: within each one's own line only
LIST = {"https://download.blender.org/release/": '<a href="Blender4.5/">x</a><a href="Blender5.0/">x</a><a href="Blender5.1/">x</a>'
                                                 '<a href="Blender5.2/">x</a><a href="Blender5.3/">x</a>',
        "https://download.blender.org/release/Blender5.2/": "blender-5.2.5-macos-arm64.dmg blender-5.2.6-macos-arm64.dmg blender-5.2.7-macos-arm64.dmg",
        "https://download.blender.org/release/Blender5.3/": "blender-5.3.0-macos-arm64.dmg blender-5.3.1-macos-arm64.dmg",
        "https://download.blender.org/release/Blender5.0/": "blender-5.0.0-macos-arm64.dmg blender-5.0.1-macos-arm64.dmg",
        "https://download.blender.org/release/Blender5.1/": "blender-5.1.1-macos-arm64.dmg blender-5.1.2-macos-arm64.dmg",
        "https://download.blender.org/release/Blender4.5/": "blender-4.5.18-macos-arm64.dmg"}
g["_tools_small_get_847"] = lambda url, limit=0: (LIST.get(url) or "{}").encode()
N = g["_opes_newer_903"]()
found = {f["id"]: f for f in N.get("found", []) if not f.get("addon")}
check(N.get("ok") and set(found) == {"blender52"} and found["blender52"]["newer"] == "5.2.7" and found["blender52"]["name"] == "Blender 5.2"
      and found["blender52"]["have"] == "5.2.6",
      "Newer finds 5.2.7 for Blender 5.2 alone: 5.0, 5.1 and 4.5 LTS keep to their own lines, and 5.3 is the newest", N.get("found"))

# removing one takes its own folder only
r = g["_tools_remove_847"]("blender51")
kept = g["_tools_read_847"]("kept.json", {})
check(r.get("ok") and not (tools / "blender51").exists() and all(F[k].exists() for k in F if k != "blender51")
      and sorted(kept) == ["blender", "blender45", "blender50", "blender52"],
      "removing Blender 5.1 takes only its own folder; the four other Blenders stay", (r, sorted(kept)))
r = g["_tools_open_847"]("blender51")
check(not r.get("ok") and r.get("why") == "Blender 5.1 is not kept on this computer yet", "and once removed, it says so", r)
g["_tools_plat_847"] = real_plat

if REAL:
    print("-- for real: Blender 5.0.1 for Linux, from its makers (written into this test only)")
    del g["_tools_small_get_847"]
    exec(code[code.index("def _tools_small_get_847"):code.index("def _tools_listed_847")], g)
    lst = urllib.request.urlopen(urllib.request.Request("https://download.blender.org/release/Blender5.0/",
                                                        headers={"User-Agent": "cc0-asset-fetch/1.0"}), timeout=60).read().decode()
    m = re.search(r'blender-5\.0\.1-linux-x64\.tar\.xz"[^<]*</a>\s+\S+\s+\S+\s+(\d+)', lst)
    shl = urllib.request.urlopen(urllib.request.Request("https://download.blender.org/release/Blender5.0/blender-5.0.1.sha256",
                                                        headers={"User-Agent": "cc0-asset-fetch/1.0"}), timeout=60).read().decode()
    sm = re.search(r"^([0-9a-f]{64})\s+blender-5\.0\.1-linux-x64\.tar\.xz$", shl, re.M)
    check(bool(m and sm), "its makers' 5.0 list gives the Linux build's size and fingerprint")
    T["blender50"]["builds"]["linux-x64"] = ("5.0.1", "https://download.blender.org/release/Blender5.0/blender-5.0.1-linux-x64.tar.xz",
                                             int(m.group(1)), sm.group(1))
    T["blender50"]["only"] = "linux-x64"
    t0 = time.time()
    r = g["_tools_get_847"]("blender50")
    p = wait(g["_tools_progress_847"], "blender50", 3600)
    k = g["_tools_kept_847"]().get("blender50", {})
    check(r.get("ok") and p["ok"] and k.get("says", "").startswith("Blender 5.0.1") and k.get("listed") == "list"
          and k.get("path") == str(tools / "blender50" / "5.0.1"),
          "Blender 5.0.1 got, its fingerprint checked against its makers' list, kept in its own folder and started (%ds)" % (time.time() - t0), (p, k))
    r = g["_tools_remove_847"]("blender50")
    check(r.get("ok") and not (tools / "blender50").exists() and F["blender"].exists(), "and removed with its folder; Blender 5.3 stays")

shutil.rmtree(home, ignore_errors=True)
shutil.rmtree(d, ignore_errors=True)
print("problems logged:", len(probs))
print("%d passed, %d failed" % tuple(ok))
sys.exit(1 if ok[1] else 0)

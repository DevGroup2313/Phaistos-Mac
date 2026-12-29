"""Phaistos 3.99: the computer app's side of Opes's programs (opes_app399.py), run on their own: the programs
offered beside Blender with their makers' hosts; a makers' list read again (the same fingerprint, another one, none to read); a program
got through the whole road (downloaded, its fingerprint checked, unpacked, tried, kept) from a stand-in server; the wrong file refused;
opened or refused; a film from Day to Night of a work, made by FFmpeg; a drawing and a model asked for; the room each takes; removed.
With --real: Node (this machine's) gets glTF Transform 4.5.1 from npm's registry for real, and it lightens a real model.
    python3 -I t_opes399.py <phaistos_app.py patched by app_opes_904.py> [--real]"""
import hashlib, http.server, io, json, os, pathlib, re, shutil, ssl, subprocess, sys, tarfile, tempfile, threading, time, urllib
import urllib.error, urllib.parse, urllib.request, zipfile

src = open(sys.argv[1], encoding="utf-8").read()
REAL = "--real" in sys.argv
code = src[src.index("# ---------------------------------------------------------------- 8.47: Opes"):src.index("def _load_state():")]
home = tempfile.mkdtemp(prefix="opes904-home-")
os.environ["HOME"] = home
probs = []


class _InstallStopped(Exception):
    pass


g = {"os": os, "sys": sys, "re": re, "json": json, "time": time, "hashlib": hashlib, "pathlib": pathlib, "shutil": shutil, "ssl": ssl,
     "subprocess": subprocess, "threading": threading, "urllib": urllib, "APP_NAME": "Ingenium", "APP_FOLDER": "Ingenium",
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


P = g["_OPES_PROGS_904"]
T = g["_TOOLS_847"]
check(all(k in T for k in ("krita", "inkscape", "ffmpeg", "gltf")) and "blender" in T and "mpfb" in T,
      "Krita, Inkscape, FFmpeg and glTF Transform stand beside Blender in Opes's list")
check(all(len(b[3]) == 64 and b[2] > 1000000 and b[1].startswith("https://") for t in P.values() for b in t["builds"].values()),
      "each build has its address, its size and its SHA-256 written here")
check(all(set(t["builds"]) >= {"mac-arm64", "mac-x64", "win-x64"} for t in P.values()), "each program has a build for both Macs and Windows")
H = P["krita"]["hosts"]
check("mirror.example.org" in H and H[0] == "download.kde.org" and "" not in H, "Krita: any of KDE's mirrors may serve the file (its fingerprint decides)")
F = P["ffmpeg"]["hosts"]
check("mirror.example.org" not in F and "www.gyan.dev" in F, "FFmpeg: only its two builders' hosts")
real_plat = g["_tools_plat_847"]
for plat, host in (("mac-arm64", "ffmpeg.martin-riedl.de"), ("win-x64", "www.gyan.dev")):
    g["_tools_plat_847"] = (lambda p: (lambda: p))(plat)
    check(F[0] == host, "FFmpeg's first host on %s is its builder there (%s)" % (plat, host), F[0])
g["_tools_plat_847"] = real_plat
st = g["_tools_state_847"]()
check(st.get("ok") and all(k in st["tools"] for k in P), "the programs are in Opes's state", st.get("why"))

# a stand-in server: the makers' lists and an archive
serve = tempfile.mkdtemp(prefix="opes904-serve-")
script = "#!/bin/sh\nif [ \"$1\" = \"-version\" ]; then echo 'ffmpeg version 9.1-standin Copyright'; exit 0; fi\nexit 3\n"
zb = io.BytesIO()
with zipfile.ZipFile(zb, "w") as z:
    zi = zipfile.ZipInfo("ffmpeg-9.1-essentials_build/bin/ffmpeg.exe")
    zi.external_attr = (0o100755 << 16)
    z.writestr(zi, script)
    z.writestr("ffmpeg-9.1-essentials_build/README.txt", "stand-in")
data = zb.getvalue()
sha = hashlib.sha256(data).hexdigest()
open(os.path.join(serve, "ffmpeg.zip"), "wb").write(data)
open(os.path.join(serve, "ffmpeg.zip.sha256"), "w").write(sha + "\n")
open(os.path.join(serve, "wrong.zip.sha256"), "w").write("0" * 64 + "  wrong.zip\n")
open(os.path.join(serve, "SHASUMS256.txt"), "w").write("%s  other.zip\n%s  ffmpeg.zip\n" % ("1" * 64, sha))


class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=serve, **k)

    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Q)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = "http://127.0.0.1:%d/" % srv.server_address[1]

L = g["_opes_listed_904"]
P["ffmpeg"]["list"] = "{url}.sha256"
check(L("ffmpeg", ("9.1", base + "ffmpeg.zip", len(data), sha)) == "list", "a builder's list that gives the same fingerprint: read again, agreed")
try:
    L("ffmpeg", ("9.1", base + "wrong.zip", 1, sha))
    check(False, "a list that gives another fingerprint stops everything")
except ValueError as e:
    check("another fingerprint" in str(e), "a list that gives another fingerprint stops everything", str(e))
P["gltf"]["list"] = base + "SHASUMS256.txt"
check(L("gltf", ("4.5.1", base + "ffmpeg.zip", len(data), sha)) == "list", "a list of many files: its own line is the one read")
try:
    r = L("ffmpeg", ("9.1", "http://127.0.0.1:9/none.zip", 1, sha))
    check(False, "a list that cannot be read leaves the fingerprint written here to decide", r)
except Exception as e:
    check(True, "a list that cannot be read is an error the caller turns into 'written'")
check(g["_tools_listed_847"]("ffmpeg", ("9.1", "http://127.0.0.1:9/none.zip", 1, sha)) == "written",
      "through Opes's own reader, an unreadable list leaves the fingerprint written here to decide")

# the whole road, as on Windows, from the stand-in server
g["_tools_plat_847"] = lambda: "win-x64"
P["ffmpeg"]["builds"]["win-x64"] = ("9.1", base + "ffmpeg.zip", len(data), sha)
P["ffmpeg"]["hosts"] = g["_Hosts904"](("127.0.0.1",))
T["ffmpeg"] = P["ffmpeg"]
r = g["_tools_get_847"]("ffmpeg")
check(r.get("ok"), "FFmpeg asked for", r)
pr = until(lambda: (lambda x: x if x["done"] else None)(g["_tools_progress_847"]("ffmpeg")), 60)
check(pr and pr["ok"], "downloaded, its fingerprint checked, unpacked, tried and kept", pr)
kept = g["_tools_kept_847"]().get("ffmpeg") or {}
check(kept.get("cli", "").endswith(os.path.join("bin", "ffmpeg.exe")) and kept.get("says", "").startswith("ffmpeg version 9.1"),
      "its record: the program, and what it said when tried", kept)
log = g["_tools_read_847"]("opes_log.json", [])
check(log and "matched the one its makers publish" in log[0].get("say", log[0].get("text", json.dumps(log[0]))), "the work log says its fingerprint matched", log[:1])
# the wrong file
bad = data + b"x"
open(os.path.join(serve, "bad.zip"), "wb").write(bad)
P["ffmpeg"]["builds"]["win-x64"] = ("9.2", base + "bad.zip", len(bad), sha)
r = g["_tools_get_847"]("ffmpeg")
pr = until(lambda: (lambda x: x if x["done"] else None)(g["_tools_progress_847"]("ffmpeg")), 60)
check(pr and not pr["ok"] and ("fingerprint" in pr["why"] or "SHA" in pr["why"] or "match" in pr["why"]), "a file whose fingerprint differs is not kept", pr)
check(not (pathlib.Path(home) / ".local/share/Ingenium/tools/ffmpeg/9.2").exists(), "and nothing of it stays")

# opened, or refused
O = g["_opes_open_904"]
check(not O("ffmpeg").get("ok") and "no window" in O("ffmpeg").get("why", ""), "FFmpeg has no window: it works from Opes's keys")
r = O("krita")
check(not r.get("ok") and "not kept" in r.get("why", "") and r.get("need") == "krita", "Krita, not kept yet, asks to be got first", r)
check(not O("../x").get("ok"), "a program Opes does not know is refused")

# a film from Day to Night, made by FFmpeg (this machine's)
ff = shutil.which("ffmpeg")
if ff:
    from PIL import Image
    tools = pathlib.Path(g["_tools_dir_847"]())
    kept_all = g["_tools_read_847"]("kept.json", {})
    kept_all["ffmpeg"] = {"path": str(tools / "ffmpeg" / "9.1"), "exe": ff, "check": ff, "cli": ff, "version": "9.1"}
    g["_tools_write_847"]("kept.json", kept_all)
    wid = "w%d" % int(time.time() * 1000)
    wdir = g["_opes_dir_903"]("works", wid)
    os.makedirs(str(wdir), exist_ok=True)
    Image.new("RGB", (640, 240), (190, 214, 240)).save(str(wdir / "day_final.png"))
    with open(str(wdir / "record.json"), "w") as fh:
        json.dump({"title": "A test work", "at": 1, "looks": ["day", "night"]}, fh)
    r = g["_opes_film_904"](wid)
    check(not r.get("ok") and "both its pictures" in r.get("why", ""), "a film asks for both pictures", r)
    Image.new("RGB", (640, 240), (16, 22, 48)).save(str(wdir / "night_final.png"))
    r = g["_opes_film_904"](wid, {"hold": 1.5, "fade": 2})
    check(r.get("ok") and (wdir / "film_day_night.mp4").is_file(), "a film from Day to Night, kept beside its pictures", r)
    pv = subprocess.run([shutil.which("ffprobe") or "ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_name,width,height",
                         "-of", "json", str(wdir / "film_day_night.mp4")], capture_output=True, text=True)
    info = json.loads(pv.stdout or "{}")
    dur = float((info.get("format") or {}).get("duration", 0))
    vs = (info.get("streams") or [{}])[0]
    check(4.5 <= dur <= 5.5 and vs.get("codec_name") == "h264" and vs.get("width") == 640, "H.264, the pictures' size, held, dissolved, held (%.1f s)" % dur, info)
    rec = g["_opes_record_903"](wid)
    check(rec.get("film") == "film_day_night.mp4" and rec.get("made") and rec["made"][-1]["by"].startswith("FFmpeg"), "its record names the film and what made it", rec)
    check(not g["_opes_film_904"]("../../x").get("ok"), "a work that is not one is refused")
else:
    print("SKIP the film: no ffmpeg on this machine")

# a drawing and a model, asked for: refused plainly when the program is not kept, or the file is not one
r = g["_opes_svg_png_904"](None, "/tmp/x.svg")
check(not r.get("ok") and "not kept" in r.get("why", ""), "a drawing, with no Inkscape kept, asks for Inkscape", r)
r = g["_opes_lighten_904"](None, "/tmp/x.glb")
check(not r.get("ok") and "not kept" in r.get("why", ""), "a model, with no glTF Transform kept, asks for it", r)

# the room each takes, and removed with its folder
D = g["_opes_disk_903"]()
check(D.get("ok") and any(x["what"].startswith("FFmpeg") for x in D["parts"]), "the room FFmpeg takes is measured", D.get("parts"))
r = g["_tools_remove_847"]("ffmpeg")
check(r.get("ok") and not (pathlib.Path(g["_tools_dir_847"]()) / "ffmpeg").exists() and "ffmpeg" not in g["_tools_read_847"]("kept.json", {}),
      "removed, its folder goes with it, and its record", r)

if REAL:
    # glTF Transform for real: a stand-in of Node's own archive made from this machine's Node, then npm's registry for real
    node = shutil.which("node")
    nd = os.path.dirname(os.path.dirname(os.path.realpath(node)))
    tb = os.path.join(serve, "node.tar.gz")
    with tarfile.open(tb, "w:gz") as t:
        t.add(os.path.join(nd, "bin", "node"), arcname="node-vX/bin/node")
        t.add(os.path.join(nd, "lib", "node_modules", "npm"), arcname="node-vX/lib/node_modules/npm")
    d2 = open(tb, "rb").read()
    v = subprocess.run([node, "--version"], capture_output=True, text=True).stdout.strip()
    P["gltf"]["node"] = v
    P["gltf"]["builds"]["linux-x64"] = ("4.5.1", base + "node.tar.gz", len(d2), hashlib.sha256(d2).hexdigest())
    P["gltf"]["hosts"] = g["_Hosts904"](("127.0.0.1",))
    P["gltf"]["list"] = base + "none.txt"
    g["_tools_plat_847"] = lambda: "linux-x64"
    T["gltf"] = P["gltf"]
    r = g["_tools_get_847"]("gltf")
    pr = until(lambda: (lambda x: x if x["done"] else None)(g["_tools_progress_847"]("gltf")), 900, 1)
    check(pr and pr["ok"], "glTF Transform got from npm's registry by the Node kept for it, and tried", pr)
    k = g["_tools_kept_847"]().get("gltf") or {}
    check(k.get("cli", "").endswith(os.path.join("@gltf-transform", "cli", "bin", "cli.js")) and not os.path.exists(os.path.join(k.get("path", "/x"), "npm-cache")),
          "kept in its own folder, npm's cache cleared", k)
    glb = os.path.join(serve, "model.glb")
    sub = subprocess.run([os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bpyenv", "bin", "python") if False else sys.executable,
                          "-c", "print(1)"], capture_output=True, text=True)
    mk = os.environ.get("OPES_GLB")
    if mk and os.path.isfile(mk):
        shutil.copyfile(mk, glb)
        r = g["_opes_lighten_904"](None, glb)
        check(r.get("ok") and r["after"] > 0 and os.path.isfile(r["out"]), "a real model made lighter beside it (%s to %s bytes)" % (r.get("before"), r.get("after")), r)
    else:
        print("SKIP the model: set OPES_GLB to a .glb")
srv.shutdown()
check(probs == ["opes: getting ffmpeg"], "the only problem logged is the file refused for its fingerprint", probs)
print("%d passed, %d failed" % tuple(ok))
sys.exit(1 if ok[1] else 0)

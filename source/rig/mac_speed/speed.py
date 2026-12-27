"""The speed probe (Ingenium 8.90, 25 December 2026): how long a page change takes on a Mac, and where the time goes.

Phaistos's own copy (27 December 2026, the owner's rule that each app stands on its own: a check of one app lives in that app's own
repository). It was Ingenium's, which measured Phaistos too; here it measures Phaistos's page, at Phaistos's own address (17973), and in
SPEED_MODE=app runs Phaistos's own program (phaistos_app.py).

The owner's words (25 December 2026): "the visuals and transitions are a bit slow inside of the app even on the 64GD RAM, the apps are
still lagging and take a while to go to a new page or paint a page, it feels really slow and glitchy, please fix that in Ingenium and
Phaistos".

The page's own checks run in Chromium, and what the owner sees is drawn by a Mac's own web view (WKWebView). So this runs on GitHub's Mac:
  SPEED_MODE=page   the page alone, served at this computer's own address in a pywebview window (as the heat probe does);
  SPEED_MODE=app    the Mac program itself, run from its source (phaistos_app.py), with its real bridge and its real way of saving.
Each page is opened by a press on its key in the side bar, all of them in turn: a round of first visits, then rounds of second visits.
For each press it notes: the time the press itself took, the time until the new page's first and second frames, the frames that came late,
and when the page had settled. The Mac's own `sample` tool looks into the page's process during a round and says which work it was doing.
Then rounds with one kind of drawing switched off (the page's fade, shadows, filters, motion), a large invented history, and the same page
without 3D. Words and numbers only, invented data; nothing is photographed or published, and nothing is downloaded.

    python speed.py <out folder> <page folder> [page name]
"""
import functools
import http.server
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
import threading
import time

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out")
SITE = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else ".")
NAME = sys.argv[3] if len(sys.argv) > 3 else "phaistos.html"
MODE = os.environ.get("SPEED_MODE", "page")
LABEL = os.environ.get("SPEED_LABEL", MODE)
PLAN = os.environ.get("SPEED_PLAN", "full")          # full, or short: a first round, a second round and no more
MB = float(os.environ.get("SPEED_MB", "8"))           # the invented history, in megabytes
NOGL = os.environ.get("SPEED_NOGL", "") == "1"
SIZE = tuple(int(x) for x in os.environ.get("SPEED_SIZE", "1720x1000").split("x"))
PATCH = os.environ.get("SPEED_PATCH", "")             # a JSON list of [old, new] put into the page as it is served
os.makedirs(OUT, exist_ok=True)
REPORT = open(os.path.join(OUT, "speed_%s.txt" % LABEL), "w", encoding="utf-8")
T0 = time.time()
W = {"w": None}
ALL = {}


def say(s):
    line = "[%6.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


# GitHub's Mac has Reduce motion on, the owner's has not: the page's words for reduced motion are turned into a size no window has
RM = [(rb"\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)", b"(min-width: 99999px)"),
      (rb"\(\s*prefers-reduced-motion\s*:\s*no-preference\s*\)", b"(min-width: 0px)"),
      (rb"\(\s*prefers-reduced-motion\s*\)", b"(min-width: 99999px)")]


def page_bytes():
    data = open(os.path.join(SITE, NAME), "rb").read()
    n = 0
    for pat, rep in RM:
        data, k = re.subn(pat, rep, data)
        n += k
    say("the page: %d bytes; its words for reduced motion turned off in %d places" % (len(data), n))
    if PATCH:
        for old, new in json.load(open(PATCH, encoding="utf-8")):
            o, w = old.encode("utf-8"), new.encode("utf-8")
            c = data.count(o)
            data = data.replace(o, w)
            say("   patched in %d places: %s" % (c, old[:90].replace("\n", " ")))
    return data


class Quiet(http.server.SimpleHTTPRequestHandler):
    body = b""

    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_GET(self):
        if self.path.split("?")[0].lstrip("/") == NAME:
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(Quiet.body)))
            self.end_headers()
            self.wfile.write(Quiet.body)
            return
        return super().do_GET()


class Api:
    """The app's way of keeping the desk and the big texts on disk, in the page mode (the app mode has the real one)."""

    def __init__(self):
        self._n = {"save_state": 0, "chars": 0}

    def save_state(self, raw):
        self._n["save_state"] += 1
        self._n["chars"] += len(raw or "")
        return True

    def load_state(self):
        return None

    def big_put(self, bid, text):
        return {"ok": True}

    def big_get(self, bid):
        return {"ok": False}

    def big_del(self, bid):
        return True

    def big_gc(self, live):
        return True


def procs():
    """the web view's processes: pid, processor seconds so far, memory"""
    try:
        out = subprocess.run(["ps", "-axo", "pid=,time=,rss=,command="], capture_output=True, text=True).stdout
    except Exception:  # noqa: BLE001
        return {}
    kinds = {}
    for line in out.splitlines():
        parts = line.split(None, 3)
        if len(parts) < 4:
            continue
        pid, tm, rss, cmd = parts
        if int(pid) == os.getpid():
            k = "python"
        elif "com.apple.WebKit.WebContent" in cmd or "WebKitWebProcess" in cmd:
            k = "page"
        elif "com.apple.WebKit.GPU" in cmd:
            k = "gpu"
        elif cmd.rstrip().endswith("WindowServer") or "/WindowServer " in cmd:
            k = "windowserver"
        else:
            continue
        bits = [float(x) for x in tm.replace("-", ":").split(":")]
        sec = 0.0
        for b in bits:
            sec = sec * 60 + b
        a = kinds.setdefault(k, {"pid": int(pid), "sec": 0.0, "mb": 0})
        if int(rss) // 1024 > a["mb"]:
            a["pid"], a["mb"] = int(pid), int(rss) // 1024
        a["sec"] += sec
    return kinds


def js(code, default=None):
    try:
        return W["w"].evaluate_js(code)
    except Exception as e:  # noqa: BLE001
        say("the page did not answer: %s" % str(e)[:200])
        return default


def wait(cond, secs, step=0.5):
    t = time.time()
    while time.time() - t < secs:
        if js(cond):
            return True
        time.sleep(step)
    return False


START = """(function(){try{
%s
var mm=window.matchMedia;window.matchMedia=function(q){q=String(q).replace(/\\(\\s*prefers-reduced-motion\\s*:\\s*no-preference\\s*\\)/g,'(min-width: 0px)').replace(/\\(\\s*prefers-reduced-motion[^)]*\\)/g,'(min-width: 99999px)');return mm.call(window,q);};
}catch(e){}})();""" % ("var g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t){if(/webgl/.test(t))return null;return g.apply(this,arguments);};" if NOGL else "")


def inject():
    try:
        import WebKit
        from webview.platforms.cocoa import BrowserView
        for bv in list(BrowserView.instances.values()):
            ucc = bv.webview.configuration().userContentController()
            ucc.addUserScript_(WebKit.WKUserScript.alloc().initWithSource_injectionTime_forMainFrameOnly_(START, 0, True))
        say("the starting script is in place%s" % (" (no 3D)" if NOGL else ""))
    except Exception as e:  # noqa: BLE001
        say("the starting script could not be put in place: %r" % e)


RUN = r"""(function(pages,hold){window.__sp={done:0,out:[],n:(window.__sp&&window.__sp.n||0)+1};var S=window.__sp;
function sleep(ms){return new Promise(function(r){setTimeout(r,ms);});}
async function visit(p){try{IngStill.touched();}catch(e){}await sleep(500);
 var b=[].slice.call(document.querySelectorAll('.nav-btn[data-page="'+p+'"]')).filter(function(x){return x.offsetParent;})[0];
 var fr=[],on=true,busy=[],mc=new MessageChannel(),a=performance.now(),last=a;
 function f(){if(!on)return;fr.push(performance.now()-a);requestAnimationFrame(f);}
 mc.port1.onmessage=function(){if(!on)return;var n=performance.now();if(n-last>24)busy.push([Math.round(last-a),Math.round(n-last)]);setTimeout(function(){last=performance.now();mc.port2.postMessage(0);},4);};
 if(b)b.click();else go(p);var c=performance.now()-a;requestAnimationFrame(f);last=performance.now();mc.port2.postMessage(0);
 await sleep(hold);on=false;
 var late=[],prev=0,settled=0;fr.forEach(function(t){var g=t-prev;if(g>34)late.push([Math.round(prev),Math.round(g)]);if(g>50)settled=t;prev=t;});
 var act=document.querySelector('.section.active');
 return {p:p,press:Math.round(c),f1:Math.round(fr[0]||-1),f2:Math.round(fr[1]||-1),n:fr.length,late:late,settled:Math.round(settled),busy:busy,at:act?act.id:''};}
(async function(){for(var i=0;i<pages.length;i++){try{S.out.push(await visit(pages[i]));}catch(e){S.out.push({p:pages[i],err:String(e).slice(0,120)});}}S.done=1;})();
return 1;})(%s,%d)"""


def sampler(kind, secs, name):
    """the Mac's own look into a process: every 4 ms, which work its threads were doing"""
    if sys.platform != "darwin":
        return None
    p = procs().get(kind)
    if not p:
        return None
    path = os.path.join(OUT, "sample_%s_%s_%s.txt" % (LABEL, name, kind))
    return subprocess.Popen(["sudo", "-n", "sample", str(p["pid"]), str(int(secs)), "4", "-mayDie", "-file", path],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def style(css):
    js("(function(){var s=document.getElementById('sp-x');if(!s){s=document.createElement('style');s.id='sp-x';document.head.appendChild(s);}s.textContent=%s;return 1;})()" % json.dumps(css))
    time.sleep(1.2)


def rounds(name, pages, hold=1100, look=False, detail=True):
    a = procs()
    t = time.time()
    s = []
    if look:
        s = [x for x in (sampler("page", len(pages) * (hold + 560) / 1000.0, name), sampler("gpu", len(pages) * (hold + 560) / 1000.0, name)) if x]
    js(RUN % (json.dumps(pages), hold))
    ok = wait("!!(window.__sp&&window.__sp.done)", len(pages) * (hold + 560) / 1000.0 + 90, 0.5)
    r = json.loads(js("JSON.stringify(window.__sp.out)") or "[]")
    dt = time.time() - t
    b = procs()
    for x in s:
        try:
            x.wait(40)
        except Exception:  # noqa: BLE001
            x.kill()
    ALL[name] = r
    good = [x for x in r if "err" not in x]
    n = max(1, len(good))
    say("%-34s a press %4d ms, first frame %4d, second %4d, settled %4d; late frames %3.1f a page, %4d ms of them; %s%s" % (
        name, sum(x["press"] for x in good) / n, sum(x["f1"] for x in good) / n, sum(x["f2"] for x in good) / n, sum(x["settled"] for x in good) / n,
        sum(len(x["late"]) for x in good) / n, sum(sum(g[1] for g in x["late"]) for x in good) / n,
        ", ".join("%s %.0f ms" % (k, (b[k]["sec"] - a[k]["sec"]) / n * 1000) for k in ("page", "gpu", "windowserver", "python") if k in a and k in b),
        "" if ok else "  (the round did not end)"))
    if detail:
        for x in r:
            say("      " + (json.dumps(x) if "err" in x else "%-12s press %4d  first %4d  second %4d  settled %4d  frames %3d  late %s  busy %s" % (
                x["p"], x["press"], x["f1"], x["f2"], x["settled"], x["n"], json.dumps(x["late"][:7]), json.dumps(x["busy"][:7]))))
    return r


HISTORY = r"""(function(MB){var W='the quiet reader opened a second book and wrote a small note beside the lamp while rain fell over the harbour and the clock kept time'.split(' ');
var sd=7;function r(){return (sd=(sd*16807)%%2147483647)/2147483647;}function para(n){var s='';while(s.length<n)s+=W[Math.floor(r()*W.length)]+' ';return s;}
var n=0,c=0;while(n<MB*1048576){var m=[];for(var i=0;i<24;i++){var t=para(i%%2?2600:300);n+=t.length;m.push({id:'m'+c+'_'+i,role:i%%2?'bot':'me',text:t,at:Date.now()-(400-c)*3600000+i*60000});}
state.chats.push({id:'big'+c,title:'Invented talk '+c,messages:m,created:Date.now()-(400-c)*3600000,updated:Date.now()-(400-c)*3600000});c++;}
var a=performance.now();saveState();var b=performance.now();return JSON.stringify({chats:state.chats.length,one_save_ms:Math.round(b-a)});})(%s)"""

FACTS = r"""(function(){var o={w:innerWidth,h:innerHeight,dpr:devicePixelRatio,ua:navigator.userAgent.slice(-60),nodes:document.getElementsByTagName('*').length,sheets:document.styleSheets.length,
theme:document.body.getAttribute('data-theme'),motion:document.body.getAttribute('data-motion'),desk:0,moving:0,gl:''};
try{o.desk=JSON.stringify(state).length;}catch(e){}try{o.moving=document.getAnimations().filter(function(a){return a.playState==='running';}).length;}catch(e){}
try{var g=document.createElement('canvas').getContext('webgl'),x=g&&g.getExtension('WEBGL_debug_renderer_info');o.gl=g?String(g.getParameter(x?x.UNMASKED_RENDERER_WEBGL:g.RENDERER)):'none';if(g){var l=g.getExtension('WEBGL_lose_context');if(l)l.loseContext();}}catch(e){o.gl='error';}
return JSON.stringify(o);})()"""

ENTER = """(function(){var x=[].slice.call(document.querySelectorAll('button')).find(function(e){return /^(Enter|Enter Phaistos)$/.test(e.textContent.trim())&&e.offsetParent});
var e=document.getElementById('introEnter');if(e)e.click();else if(x)x.click();try{tourEnd()}catch(e){}return 1})()"""
AGREE = r"""(function(){var labs=[].slice.call(document.querySelectorAll('label')).filter(function(l){return /I have read and agree/.test(l.textContent)&&l.offsetParent;});if(!labs.length)return 'none';
var cb=labs[0].querySelector('input[type=checkbox]')||document.getElementById(labs[0].htmlFor);if(cb&&!cb.checked)cb.click();
var bt=[].slice.call(document.querySelectorAll('button')).filter(function(x){return /^\s*I agree\s*$/.test(x.textContent)&&x.offsetParent;})[0];if(bt){bt.disabled=false;bt.click();return 'agreed';}return 'nobutton';})()"""


def drive():
    v = subprocess.run(["sw_vers", "-productVersion"], capture_output=True, text=True).stdout.strip() if sys.platform == "darwin" else sys.platform
    say("macOS %s, %s mode, %s" % (v, MODE, NAME))
    if not wait("window.__ingReady===true", 300):
        say("the page never said it was ready")
        return
    say("ready")
    try:
        W["w"].resize(*SIZE)
        W["w"].move(0, 0)
    except Exception as e:  # noqa: BLE001
        say("the window kept its size: %r" % e)
    time.sleep(2)
    js(ENTER)
    time.sleep(4)
    for _ in range(4):
        g = js(AGREE)
        say("the terms: %s" % g)
        if g != "agreed":
            break
        time.sleep(2)
    js(ENTER)
    if wait("!!window.__ingBuiltin", 240, 1.0):
        say("the apps it carries are kept")
    time.sleep(6)
    say("facts: %s" % js(FACTS))
    pages = json.loads(js("(function(){var s=[];document.querySelectorAll('.nav-btn[data-page]').forEach(function(b){if(s.indexOf(b.dataset.page)<0&&document.getElementById('page-'+b.dataset.page))s.push(b.dataset.page);});return JSON.stringify(s);})()") or "[]")
    say("%d pages: %s" % (len(pages), " ".join(pages)))
    a = procs()
    time.sleep(10)
    b = procs()
    say("ten seconds with nothing pressed: %s" % ", ".join("%s %.0f%% (%d MB)" % (k, (b[k]["sec"] - a[k]["sec"]) * 10, b[k]["mb"]) for k in b if k in a))
    rounds("first visits", pages, 1900, look=True)
    rounds("second visits", pages, look=True)
    rounds("second visits, again", pages, detail=False)
    if PLAN == "full":
        for name, css in [
            ("without the page's fade", ".section.active{animation:none!important}"),
            ("without shadows", "*,*::before,*::after{box-shadow:none!important;text-shadow:none!important}"),
            ("without filters", "*,*::before,*::after{filter:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}"),
            ("without motion", "*,*::before,*::after{animation:none!important;transition:none!important}"),
            ("without the side bar and top bar", ".dock,.topbar{display:none!important}"),
            ("nothing dressed", "*,*::before,*::after{box-shadow:none!important;text-shadow:none!important;filter:none!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important;animation:none!important;transition:none!important;background-image:none!important}"),
            ("as it is, once more", ""),
        ]:
            style(css)
            if "side bar" in name:                  # its keys cannot be pressed when they are not shown: the page is asked for by name
                pass
            rounds(name, pages, 900, detail=False)
        style("")
    if MB:
        say("a large invented history (%s MB): %s" % (MB, js(HISTORY % MB)))
        time.sleep(5)
        rounds("with the large history", pages, look=True)
        rounds("with the large history, again", pages, detail=False)
    say("done; memory: %s" % ", ".join("%s %d MB" % (k, v["mb"]) for k, v in procs().items()))


def driver():
    try:
        drive()
    except Exception as e:  # noqa: BLE001
        import traceback
        say("the probe stopped: %r" % e)
        say(traceback.format_exc())
    finally:
        try:
            json.dump(ALL, open(os.path.join(OUT, "speed_%s.json" % LABEL), "w", encoding="utf-8"))
        except Exception:  # noqa: BLE001
            pass
        REPORT.close()
        subprocess.run(["sudo", "-n", "chmod", "-R", "a+r", OUT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        os._exit(0)


def page_mode():
    import webview
    Quiet.body = page_bytes()
    server = http.server.ThreadingHTTPServer(("127.0.0.1", int(os.environ.get("SPEED_PORT", "17973"))), functools.partial(Quiet, directory=SITE))
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    store = os.path.join(OUT, "store_" + LABEL)
    shutil.rmtree(store, ignore_errors=True)
    os.makedirs(store, exist_ok=True)
    W["w"] = webview.create_window("Ingenium", html="<!doctype html><title>Ingenium</title>", width=SIZE[0], height=SIZE[1], js_api=Api())

    def go():
        time.sleep(1)
        if sys.platform == "darwin":
            from PyObjCTools import AppHelper
            AppHelper.callAfter(inject)
        time.sleep(1.5)
        W["w"].load_url("http://127.0.0.1:%d/%s" % (port, NAME))
        time.sleep(2)
        driver()
    webview.start(go, private_mode=False, storage_path=store)


def app_mode():
    """the Mac program itself: its folder laid out again with the page as a Mac with motion on sees it, then its own start"""
    import webview
    home = os.path.join(OUT, "app_" + LABEL)
    shutil.rmtree(home, ignore_errors=True)
    os.makedirs(home)
    for f in os.listdir(SITE):
        if f in (".git", "source", NAME, "phaistos_app.py"):
            continue
        os.symlink(os.path.join(SITE, f), os.path.join(home, f))
    shutil.copy2(os.path.join(SITE, "phaistos_app.py"), os.path.join(home, "phaistos_app.py"))
    open(os.path.join(home, NAME), "wb").write(page_bytes())
    real = webview.start

    def start(*a, **k):
        def later():
            for _ in range(240):
                if webview.windows:
                    break
                time.sleep(0.5)
            W["w"] = webview.windows[0]
            time.sleep(3)
            driver()
        threading.Thread(target=later, daemon=True).start()
        return real(*a, **k)
    webview.start = start
    os.chdir(home)
    sys.path.insert(0, home)
    sys.argv = [os.path.join(home, "phaistos_app.py")]
    runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    # whatever happens, the job must not hang: the clock ends it
    def end():
        time.sleep(float(os.environ.get("SPEED_LIMIT", "1500")))
        say("the clock ended it")
        os._exit(0)
    threading.Thread(target=end, daemon=True).start()
    (app_mode if MODE == "app" else page_mode)()

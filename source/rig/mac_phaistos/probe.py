"""Phaistos's own copy since 27 December 2026 (the owner's rule that each app stands on its own: a check of one app lives in that
app's own repository); it was kept in Ingenium's repository until then.

The golden tripod on Phaistos's Home, on a Mac (Phaistos 3.30, 7 December 2026).

Her words (7 December 2026): "the golden tripod with the live 3D fire from the home page's 3D header is entirely missing inside of
Phaistos, this crazy please bring it back and fix this mess".
In Chromium the tripod is drawn in all four looks. This opens Phaistos's page as the Mac app opens it (pywebview 6.2.1, a WKWebView that
keeps its storage, the page served at the computer's own address), passes the terms, the protection prompt and the door, shows Home, and
writes in words what is there: whether three.js and the tripod's code are present, what stands in the head's picture box, its size and
place, what lies over its middle, whether the fire's loop draws it (its frames counted) and whether a frame holds anything (its pixels
counted in the moment it is drawn, before the screen takes it), the drawing's own errors, and what the web view's 3D drawing is. Then the
same by night, in the blush palette, after a rest and a touch, after the Guide and back, and on the page's second opening.
Second form (7 December 2026): GitHub's Mac has Reduce motion on, and under reduced motion the fire stands still by design, so the page
is served as a Mac with motion on sees it (PHX_MOTION=normal, the default: its words for reduced motion turned into a size no window
has, as the heat probe does), and the processor's share of Home is counted in use and at rest (her words: "I want you to investigate
the cause of this issue all over the app and fix it at the root so that Ingenium no longer overheats any of my devices", of Ingenium
and Phaistos alike).
Words only: nothing is photographed or published. Invented data; nothing is downloaded.

    python probe.py <out folder> <phaistos.html>
"""
import functools
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "out")
PAGE = sys.argv[2] if len(sys.argv) > 2 else "phaistos.html"
os.makedirs(OUT, exist_ok=True)
REPORT = open(os.path.join(OUT, "report.txt"), "w", encoding="utf-8")
T0 = time.time()
W = {}


def say(s):
    line = "[%6.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


SITE = os.path.join(OUT, "site")
os.makedirs(SITE, exist_ok=True)
MOTION = os.environ.get("PHX_MOTION", "normal")
_data = open(PAGE, "rb").read()
_n = 0
if MOTION == "normal":
    for _pat, _rep in [(rb"\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)", b"(min-width: 99999px)"),
                       (rb"\(\s*prefers-reduced-motion\s*:\s*no-preference\s*\)", b"(min-width: 0px)"),
                       (rb"\(\s*prefers-reduced-motion\s*\)", b"(min-width: 99999px)")]:
        _data, _k = re.subn(_pat, _rep, _data)
        _n += _k
open(os.path.join(SITE, "phaistos.html"), "wb").write(_data)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 17957), functools.partial(Quiet, directory=SITE))
PORT = SERVER.server_address[1]
threading.Thread(target=SERVER.serve_forever, daemon=True).start()

BIG = os.path.join(OUT, "big")
os.makedirs(BIG, exist_ok=True)


class Api:
    """the app's way of keeping big texts on disk, as the Mac app offers it"""

    def big_put(self, bid, text):
        with open(os.path.join(BIG, str(bid) + ".txt"), "w", encoding="utf-8") as fh:
            fh.write(text or "")
        return {"ok": True}

    def big_get(self, bid):
        f = os.path.join(BIG, str(bid) + ".txt")
        return {"ok": True, "text": open(f, encoding="utf-8").read()} if os.path.isfile(f) else {"ok": False}

    def big_del(self, bid):
        try:
            os.remove(os.path.join(BIG, str(bid) + ".txt"))
        except OSError:
            pass
        return True

    def big_gc(self, live):
        return True


MOTION_JS = r"""(function(){try{var mm=window.matchMedia;if(!mm||window.__heatMM)return;window.__heatMM=1;
window.__heatRealReduce=mm.call(window,'(prefers-reduced-motion: reduce)').matches;
window.matchMedia=function(q){q=String(q);if(/prefers-reduced-motion/.test(q)){q=q.replace(/\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)/g,'(min-width: 99999px)')
.replace(/\(\s*prefers-reduced-motion\s*:\s*no-preference\s*\)/g,'(min-width: 0px)').replace(/\(\s*prefers-reduced-motion\s*\)/g,'(min-width: 99999px)');}
return mm.call(window,q);};}catch(e){}})();"""
REAL_JS = r"""(function(){try{if(window.__heatRealReduce===undefined)window.__heatRealReduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}})();"""

# given to the web view before the page opens: the page's errors, and each 3D drawing context as it is made (and whether it is lost)
EARLY = r"""(function(){if(window.__phxProbe)return;var P=window.__phxProbe={errors:[],gl:[]};
function note(s){if(P.errors.length<80)P.errors.push(String(s).slice(0,320));}
window.addEventListener('error',function(e){note((e.message||e.type)+' @'+String(e.filename||'').split('/').pop()+':'+(e.lineno||0));},true);
window.addEventListener('unhandledrejection',function(e){note('promise: '+(e.reason&&e.reason.message||e.reason));});
['error','warn'].forEach(function(k){var f=console[k];console[k]=function(){try{var s=[].map.call(arguments,function(a){return String(a&&a.message||a);}).join(' ');
  if(k==='error'||/THREE|WebGL|shader|context|program/i.test(s))note(k+': '+s);}catch(x){}return f.apply(console,arguments);};});
var og=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k){var c=og.apply(this,arguments);
  if(/webgl/.test(String(k))&&!this.__pn){this.__pn=1;var r={kind:String(k),ok:!!c,lost:false,cls:'',t:Math.round(performance.now())},cv=this;P.gl.push(r);
    setTimeout(function(){r.cls=(cv.parentNode&&cv.parentNode.className||'')+'';},0);
    this.addEventListener('webglcontextlost',function(){r.lost=true;});
    this.addEventListener('webglcontextcreationerror',function(e){r.err=e.statusMessage||'refused';});}
  return c;};})();"""

GLINFO = r"""(function(){function info(k){var c=document.createElement('canvas');c.width=c.height=64;var g=null;try{g=c.getContext(k);}catch(e){return k+': threw '+e.message;}
if(!g)return k+': refused';var s=k+': '+g.getParameter(g.VERSION)+' | '+g.getParameter(g.SHADING_LANGUAGE_VERSION)+' | '+g.getParameter(g.VENDOR)+' | '+g.getParameter(g.RENDERER);
var d=g.getExtension('WEBGL_debug_renderer_info');if(d)try{s+=' | '+g.getParameter(d.UNMASKED_RENDERER_WEBGL);}catch(e){}
s+=' | max texture '+g.getParameter(g.MAX_TEXTURE_SIZE)+' | float colour '+(!!g.getExtension('EXT_color_buffer_float'))+' | half float colour '+(!!g.getExtension('EXT_color_buffer_half_float'));
var x=g.getExtension('WEBGL_lose_context');if(x)x.loseContext();return s;}
return JSON.stringify({webgl2:info('webgl2'),webgl:info('webgl'),dpr:window.devicePixelRatio,ua:navigator.userAgent.slice(0,160)});})()"""

# what stands in Home's head, and one frame of the tripod drawn now and read at once
LOOK = r"""(function(){var D=document,W=window,o={};
function vis(e){if(!e)return 'none';var r=e.getBoundingClientRect(),c=getComputedStyle(e);return Math.round(r.left)+','+Math.round(r.top)+' '+Math.round(r.width)+'x'+Math.round(r.height)+
  (c.display==='none'?' display:none':'')+(c.visibility!=='visible'?' visibility:'+c.visibility:'')+(+c.opacity<1?' opacity:'+c.opacity:'');}
function nm(e){return e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+([].slice.call(e.classList||[]).slice(0,3).map(function(c){return '.'+c;}).join(''));}
o.THREE=W.THREE?(W.THREE.REVISION||'yes'):'absent';o.PhxTripod=!!W.PhxTripod;o.PhxPool=!!W.PhxPool;
o.theme=D.body.getAttribute('data-theme');o.motion=D.body.getAttribute('data-motion');o.reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;o.macReduce=W.__heatRealReduce;
o.hasFocus=D.hasFocus();o.hidden=D.hidden;o.rest=D.documentElement.classList.contains('phx-rest');try{o.still=!!(W.IngStill&&W.IngStill.on());}catch(e){o.still='?';}
var pg=D.getElementById('page-home');o.home=pg?vis(pg)+(pg.classList.contains('active')?' active':''):'absent';
var art=D.querySelector('#page-home .phx-pl-art');o.artBox=art?vis(art):'absent';
o.inArt=art?[].map.call(art.children,function(c){return nm(c)+' '+vis(c);}):[];
var el=D.querySelector('#page-home .phx-t3d'),cv=el&&el.querySelector('canvas');o.tripod=el?vis(el):'absent';
if(cv){o.canvas=vis(cv)+' | buffer '+cv.width+'x'+cv.height+' | style '+(cv.getAttribute('style')||'-');
  var r=el.getBoundingClientRect(),x=r.left+r.width/2,y=r.top+r.height*0.55,top=D.elementFromPoint(x,y);
  o.overItsMiddle=top?(top===cv?'its own canvas':(el.contains(top)?'inside it: '+nm(top):nm(top)+' (z '+getComputedStyle(top).zIndex+')')):'nothing (off the window)';
  var hid=[],a=cv;while(a&&a!==D.body){var c=getComputedStyle(a);if(c.display==='none'||c.visibility==='hidden'||+c.opacity<0.05||(c.clipPath&&c.clipPath!=='none'))
    hid.push(nm(a)+' display:'+c.display+' visibility:'+c.visibility+' opacity:'+c.opacity+' clip:'+c.clipPath);a=a.parentElement;}o.hiddenBy=hid;
  var t3=el.__t3d;if(t3){var g=t3.renderer.getContext();
    o.context={lost:g.isContextLost(),webgl2:typeof WebGL2RenderingContext!=='undefined'&&g instanceof WebGL2RenderingContext,ratio:t3.renderer.getPixelRatio(),drawing:g.drawingBufferWidth+'x'+g.drawingBufferHeight,attrs:JSON.stringify(g.getContextAttributes())};
    try{t3.render((Date.now()%100000)/1000);var w=g.drawingBufferWidth,h=g.drawingBufferHeight,px=new Uint8Array(w*h*4);g.readPixels(0,0,w,h,g.RGBA,g.UNSIGNED_BYTE,px);
      var n=0,warm=0,all=0;for(var i=3;i<px.length;i+=16){all++;if(px[i]>8){n++;if(px[i-3]>px[i-1]+30)warm++;}}
      o.frameNow=Math.round(n/all*1000)/10+'% of its picture holds something, '+Math.round(warm/all*1000)/10+'% warm (gold or fire); '+t3.renderer.info.render.calls+' draw calls, '+t3.renderer.info.render.triangles+' triangles; error '+g.getError();}
    catch(e){o.frameNow='no frame could be drawn: '+String(e&&e.message||e).slice(0,200);}}
  else o.context='no 3D drawing on the element';}
var P=W.__phxProbe||{};o.errors=(P.errors||[]).slice(-14);
o.contexts=(P.gl||[]).map(function(r){return r.kind+(r.ok?'':' REFUSED')+(r.lost?' LOST':'')+(r.err?' ('+r.err+')':'')+' in '+(r.cls||'-').slice(0,40);});
return JSON.stringify(o);})()"""

COUNT_ON = r"""(function(){var el=document.querySelector('#page-home .phx-t3d');if(!el||!el.__t3d)return 'no tripod';var t3=el.__t3d;
if(!t3.__pc){var f=t3.render;t3.__pc={n:0};t3.render=function(){t3.__pc.n++;return f.apply(this,arguments);};}t3.__pc.n=0;return 'counting';})()"""
COUNT_OFF = r"""(function(){var el=document.querySelector('#page-home .phx-t3d');return el&&el.__t3d&&el.__t3d.__pc?el.__t3d.__pc.n:-1;})()"""
TOUCH = r"""(function(){try{window.dispatchEvent(new PointerEvent('pointermove',{bubbles:true}));}catch(e){}try{IngStill.touched()}catch(e){}return 1;})()"""

FRESH = r"""(function(){try{var c=document.createElement('canvas');c.width=200;c.height=214;
var t=PhxTripod.make(c,{w:200,h:214,ratio:1,night:document.body.getAttribute('data-theme')==='night',dist:7.5,keep:true});t.render(1.3);var g=t.renderer.getContext();
var px=new Uint8Array(g.drawingBufferWidth*g.drawingBufferHeight*4);g.readPixels(0,0,g.drawingBufferWidth,g.drawingBufferHeight,g.RGBA,g.UNSIGNED_BYTE,px);
var n=0;for(var i=3;i<px.length;i+=4)if(px[i]>8)n++;var s='made; '+Math.round(n/(px.length/4)*1000)/10+'% of its picture holds something; '+t.renderer.info.render.calls+' draw calls';
try{t.renderer.dispose();var x=g.getExtension('WEBGL_lose_context');if(x)x.loseContext();}catch(e){}return s;}
catch(e){return 'could not be made: '+String(e&&e.message||e).slice(0,240)+' | '+String(e&&e.stack||'').split('\n').slice(0,4).join(' < ').slice(0,400);}})()"""

DOOR_TERMS = r"""(function(){var out=[];[].slice.call(document.querySelectorAll('input[type=checkbox]')).forEach(function(c){var l=((c.closest('label')||c.parentNode).innerText||'');
  if(/agree|accept|read|terms|accord/i.test(l)&&!c.checked&&(c.offsetParent||(c.closest('label')&&c.closest('label').offsetParent))){c.click();out.push('ticked');}});
var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.offsetParent&&/^\s*(I agree|J'accepte|Agree)\s*$/i.test(x.innerText);});
if(k){k.click();out.push('agreed');}return out.join(', ')||'no terms shown';})()"""
DOOR_SEC = r"""(function(){var s=document.getElementById('secAsk');if(!s||s.hidden||!s.getClientRects().length)return 'none';
var k=[].slice.call(s.querySelectorAll('button')).find(function(b){return /not now|later|skip|without|no thanks|continue|plus tard/i.test(b.textContent);});
if(k){var t=k.textContent.trim();k.click();return 'answered: '+t.slice(0,40);}s.hidden=true;return 'put aside';})()"""
DOOR_IN = r"""(function(){var o=document.querySelector('.sio-orb[data-p="owner"]');if(o){o.click();return 'the owner orb';}
var x=[].slice.call(document.querySelectorAll('button')).find(function(e){return /^(Enter|Entrer)$/.test(e.textContent.trim())&&e.offsetParent;});if(x){x.click();return 'Enter';}return 'no door';})()"""
HOME = "(function(){try{tourEnd()}catch(e){}try{go('home')}catch(e){}return 1})()"


def procs():
    """processor seconds so far of the web view's processes and of this Python, by kind (as the heat probe counts them)"""
    out = subprocess.run(["ps", "-axo", "pid=,time=,rss=,command="], capture_output=True, text=True).stdout
    kinds = {}
    for line in out.splitlines():
        parts = line.split(None, 3)
        if len(parts) < 4:
            continue
        pid, tm, rss, cmd = parts
        if int(pid) == os.getpid():
            k = "python (the app's side)"
        elif "com.apple.WebKit.WebContent" in cmd:
            k = "WebContent (the page)"
        elif "com.apple.WebKit.GPU" in cmd:
            k = "GPU (drawing)"
        elif "com.apple.WebKit.Networking" in cmd:
            k = "Networking (storage)"
        elif cmd.rstrip().endswith("WindowServer") or "/WindowServer " in cmd:
            k = "WindowServer"
        else:
            continue
        d = 0
        if "-" in tm:
            d, tm = tm.split("-", 1)
        bits = [float(x) for x in tm.split(":")]
        while len(bits) < 3:
            bits.insert(0, 0.0)
        a = kinds.setdefault(k, [0.0, 0])
        a[0] += int(d) * 86400 + bits[0] * 3600 + bits[1] * 60 + bits[2]
        a[1] = max(a[1], int(rss) // 1024)
    return kinds


def share(a, b, secs):
    res = {}
    for k in sorted(set(a) | set(b)):
        x = b.get(k, [0, 0])[0] - a.get(k, [0, 0])[0]
        res[k] = "%d%% (%d MB)" % (round(x / secs * 100), b.get(k, [0, 0])[1])
    return res


def cost(label, secs, touch):
    """the processor's share of each part of the web view while Home is shown, the pointer moving or not"""
    a = procs()
    t = time.time()
    while time.time() - t < secs:
        if touch:
            js(TOUCH)
        time.sleep(0.75)
    dt = time.time() - t
    say("   %-46s %s" % (label, json.dumps(share(a, b=procs(), secs=dt))))


def js(code, default=None):
    try:
        return W["w"].evaluate_js(code)
    except Exception as e:  # noqa: BLE001
        say("the page did not answer: %s" % str(e)[:160])
        return default


def wait(cond, secs, step=0.5):
    t = time.time()
    while time.time() - t < secs:
        if js(cond):
            return True
        time.sleep(step)
    return False


def inject():
    try:
        import WebKit
        from webview.platforms.cocoa import BrowserView
        for bv in list(BrowserView.instances.values()):
            ucc = bv.webview.configuration().userContentController()
            ucc.addUserScript_(WebKit.WKUserScript.alloc().initWithSource_injectionTime_forMainFrameOnly_((MOTION_JS if MOTION == "normal" else REAL_JS) + EARLY, 0, True))
        say("the early script is in place")
    except Exception as e:  # noqa: BLE001
        say("the early script could not be put in place: %r" % e)


def window_state():
    """whether the app's window is the one in front and the page its first responder (what the page's 'in front' test leans on)"""
    out = {}
    try:
        from PyObjCTools import AppHelper
        import AppKit
        from webview.platforms.cocoa import BrowserView
        ev = threading.Event()

        def f():
            try:
                bv = list(BrowserView.instances.values())[0]
                win = bv.window
                out.update(key=bool(win.isKeyWindow()), main=bool(win.isMainWindow()), appActive=bool(AppKit.NSApp.isActive()),
                           firstResponderIsPage=win.firstResponder() == bv.webview)
            except Exception as e:  # noqa: BLE001
                out["error"] = repr(e)[:160]
            ev.set()
        AppHelper.callAfter(f)
        ev.wait(5)
    except Exception as e:  # noqa: BLE001
        out["error"] = repr(e)[:160]
    return out


def look(label):
    say(label)
    raw = js(LOOK) or "{}"
    try:
        o = json.loads(raw)
    except ValueError:
        say("   (the look could not be read: %s)" % raw[:200])
        return
    for k in ("THREE", "PhxTripod", "PhxPool", "theme", "motion", "reduced", "macReduce", "hasFocus", "hidden", "rest", "still", "home", "artBox", "inArt",
              "tripod", "canvas", "overItsMiddle", "hiddenBy", "context", "frameNow", "contexts", "errors"):
        if k in o:
            say("   %-14s %s" % (k, json.dumps(o[k], ensure_ascii=False)[:700]))
    say("   %-14s %s" % ("window", json.dumps(window_state())))


def frames(label, secs=5, touch=True):
    js(COUNT_ON)
    t = time.time()
    while time.time() - t < secs:
        if touch:
            js(TOUCH)
        time.sleep(0.5)
    n = js(COUNT_OFF)
    say("   frames the fire's loop drew in %d s %s: %s" % (secs, label, n))


def door():
    say("   terms: %s" % js(DOOR_TERMS))
    time.sleep(2.5)
    for _ in range(3):
        s = js(DOOR_SEC)
        say("   protection prompt: %s" % s)
        if s == "none":
            break
        time.sleep(1.5)
    say("   door: %s" % js(DOOR_IN))
    time.sleep(3.5)
    js(HOME)
    time.sleep(4)


def run():
    time.sleep(1)
    from PyObjCTools import AppHelper
    AppHelper.callAfter(inject)
    time.sleep(1.5)
    W["w"].load_url("http://127.0.0.1:%d/phaistos.html" % PORT)
    time.sleep(2)
    say("macOS %s" % subprocess.run(["sw_vers", "-productVersion"], capture_output=True, text=True).stdout.strip())
    if not wait("window.__ingReady===true", 300):
        say("the page never said it was ready")
        return
    say("the web view's 3D drawing: %s" % js(GLINFO))
    door()
    say("the page served with motion on (%s): %d of its words for reduced motion turned aside" % (MOTION, _n))
    look("A. Home on the first opening (by day, the sky palette)")
    frames("while she moves the pointer")
    say("   what Home costs the Mac (Phaistos):")
    cost("Home, the pointer moving over it, 25 s", 25, True)
    js("(function(){try{IngStill.now()}catch(e){}return 1})()")
    time.sleep(2)
    cost("Home at rest, nothing touched, 25 s", 25, False)
    js(TOUCH)
    time.sleep(1.5)
    say("   the tripod made afresh on a canvas of its own: %s" % js(FRESH))
    js("(function(){try{toggleTheme()}catch(e){}return 1})()")
    time.sleep(3.5)
    look("B. by night")
    frames("while she moves the pointer")
    js("(function(){try{__phaistosPalette('blush')}catch(e){}return 1})()")
    time.sleep(3)
    look("C. by night, the blush palette")
    frames("while she moves the pointer")
    js("(function(){try{toggleTheme()}catch(e){}return 1})()")
    time.sleep(3.5)
    look("D. by day, the blush palette")
    frames("while she moves the pointer")
    js("(function(){try{__phaistosPalette('sky')}catch(e){}return 1})()")
    time.sleep(2)
    say("E. left alone for 45 seconds (the app rests), then touched")
    time.sleep(45)
    frames("untouched, at rest", 4, touch=False)
    frames("touched again")
    look("   what Home holds after the touch")
    js("(function(){try{go('guide')}catch(e){}return 1})()")
    time.sleep(3)
    js(HOME)
    time.sleep(3.5)
    look("F. Home again after the Guide")
    frames("while she moves the pointer")
    W["w"].load_url("http://127.0.0.1:%d/phaistos.html?again=1" % PORT)
    time.sleep(3)
    if not wait("window.__ingReady===true", 300):
        say("the page never said it was ready the second time")
        return
    door()
    look("G. Home on the second opening")
    frames("while she moves the pointer")
    say("done")


def main():
    import webview
    store = os.path.join(OUT, "store")
    os.makedirs(store, exist_ok=True)
    W["w"] = webview.create_window("Phaistos", html="<!doctype html><title>Phaistos</title>", width=1440, height=900, js_api=Api())

    def go():
        try:
            run()
        except Exception as e:  # noqa: BLE001
            say("the probe stopped: %r" % e)
        finally:
            REPORT.close()
            try:
                W["w"].destroy()
            except Exception:
                pass
            os._exit(0)

    webview.start(go, private_mode=False, storage_path=store)


if __name__ == "__main__":
    main()

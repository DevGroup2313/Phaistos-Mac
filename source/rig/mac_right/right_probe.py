"""Phaistos's own copy since 27 December 2026 (the owner's rule that each app stands on its own: a check of one app lives in that
app's own repository); it was kept in Ingenium's repository until then.

The right press on a sticky note, on a Mac (Ingenium 8.40, 8 December 2026): what the Mac's own web view does with it.

Her words (8 December 2026): "The "copy the entire field" function still does not on Phaistos' and Ingenium's sticky notes' right click
copy/paste panel, please finally fix it as well, the copy function does not even show up when I select the section that I want to copy
and paste elses. This is really freaking annoying, please fix it."
In Chromium both work (a test of the 8.39 page and of Phaistos 3.31: words chosen in a note, the right press, Copy, then Copy the whole
field, each reaching the clipboard). So what fails is the Mac's own web view (WKWebView, through pywebview 6.2.1, as the apps open
their page). This opens the app's page in it on GitHub's Mac, writes words in a new sticky note, chooses some of them with the computer's
own pointer (Quartz events: a real press, drag and release), presses the right button on them, reads the panel (which keys it offers and
which it greys), presses Copy with the pointer, reads the Mac's own clipboard (NSPasteboard), then does the same with Copy the whole field.
It writes, in order, every event the page heard and what was chosen at each one. Text only: nothing is photographed or published.

    python right_probe.py <ingenium.html> <out folder>
RIGHT_FIX names a remedy, a script laid on the page before the presses (see FIXES); "monitor_off" leaves out the app's own watch on
the right button (ingenium_app.py, _install_right_press_monitor), to see what the web view hands the page by itself.
"""
import functools
import http.server
import json
import os
import shutil
import sys
import threading
import time

import webview

PAGE = sys.argv[1]
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "out")
FIX = os.environ.get("RIGHT_FIX", "")
TITLE = "Ingenium"
os.makedirs(OUT, exist_ok=True)
TAG = os.environ.get("PAGE_TAG", "")   # "phaistos_" when the page is Phaistos's (the workflow runs both)
REPORT = open(os.path.join(OUT, "right_%s%s.txt" % (TAG, FIX or "as_is")), "w", encoding="utf-8")
T0 = time.time()


def say(s):
    line = "[%6.1f] %s" % (time.time() - T0, s)
    REPORT.write(line + "\n")
    REPORT.flush()
    print(line, flush=True)


SITE = os.path.join(OUT, "site")
os.makedirs(SITE, exist_ok=True)
shutil.copyfile(PAGE, os.path.join(SITE, "page.html"))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


SERVER = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=SITE))
PORT = SERVER.server_address[1]
threading.Thread(target=SERVER.serve_forever, daemon=True).start()

CALLS = []


class Api:
    """The app's own clipboard calls, as ingenium_app.py answers them (_clipboard_write and _clipboard_read), each one noted."""

    def write_clipboard(self, text):
        text = "" if text is None else str(text)
        CALLS.append("write_clipboard(%r)" % text[:60])
        try:
            from AppKit import NSPasteboard, NSPasteboardTypeString
            pb = NSPasteboard.generalPasteboard()
            pb.clearContents()
            return {"ok": bool(pb.setString_forType_(text, NSPasteboardTypeString))}
        except Exception as e:  # noqa: BLE001
            return {"ok": False, "error": str(e)}

    def read_clipboard(self):
        CALLS.append("read_clipboard()")
        try:
            from AppKit import NSPasteboard, NSPasteboardTypeString
            t = NSPasteboard.generalPasteboard().stringForType_(NSPasteboardTypeString)
            return {"ok": True, "text": str(t) if t is not None else ""}
        except Exception as e:  # noqa: BLE001
            return {"ok": False, "error": str(e)}


def board():
    """what the Mac's clipboard holds now"""
    try:
        from AppKit import NSPasteboard, NSPasteboardTypeString
        t = NSPasteboard.generalPasteboard().stringForType_(NSPasteboardTypeString)
        return None if t is None else str(t)
    except Exception as e:  # noqa: BLE001
        return "(unread: %r)" % e


def board_set(t):
    from AppKit import NSPasteboard, NSPasteboardTypeString
    pb = NSPasteboard.generalPasteboard()
    pb.clearContents()
    pb.setString_forType_(t, NSPasteboardTypeString)


def native():
    from webview.platforms.cocoa import BrowserView
    inst = BrowserView.instances.get(webview.windows[0].uid)
    return inst.window, inst.webview


def on_main(fn, wait=8.0):
    from PyObjCTools import AppHelper
    done, out = threading.Event(), {}

    def run():
        try:
            out["v"] = fn()
        except Exception as e:  # noqa: BLE001
            out["e"] = repr(e)
        finally:
            done.set()
    AppHelper.callAfter(run)
    done.wait(wait)
    if "e" in out:
        say("on the window's thread: %s" % out["e"])
    return out.get("v")


def js(code, default=None):
    try:
        return webview.windows[0].evaluate_js(code)
    except Exception as e:  # noqa: BLE001
        say("script failed: %r" % e)
        return default


def until(code, secs, step=0.5):
    t = time.time()
    while time.time() - t < secs:
        if js(code) is True:
            return True
        time.sleep(step)
    return False


# ---- the app's own watch on the right button, as ingenium_app.py installs it (_install_right_press_monitor and _open_panel_via_js)
MON = {"m": None, "seen": 0}


def _open_panel_via_js(x, y):
    code = ("(function(){try{"
            "if(window.__ingEmRecent&&window.__ingEmRecent()){return 'skip';}"
            "if(typeof window.__ingEmFromNative==='function'){window.__ingEmFromNative(%r,%r);return 'open';}"
            "return 'absent';}catch(e){return 'err:'+(e&&e.message);}})()" % (x, y))
    try:
        r = webview.windows[0].evaluate_js(code)
    except BaseException as e:  # noqa: BLE001
        r = "failed: %r" % e
    say("    the app's watch asked the page to open its panel at %d,%d: %r" % (x, y, r))


def monitor_on():
    def f():
        import AppKit
        mask = getattr(AppKit, "NSEventMaskRightMouseDown", 1 << 3) | getattr(AppKit, "NSEventMaskLeftMouseDown", 1 << 1)
        t_right = getattr(AppKit, "NSEventTypeRightMouseDown", 3)
        t_left = getattr(AppKit, "NSEventTypeLeftMouseDown", 1)
        ctrl = getattr(AppKit, "NSEventModifierFlagControl", 1 << 18)

        def handler(ev):
            try:
                t = ev.type()
                if not ((t == t_right) or (t == t_left and bool(ev.modifierFlags() & ctrl))):
                    return ev
                win = ev.window()
                if win is None or str(win.title() or "") != TITLE:
                    return ev
                pt = ev.locationInWindow()
                ch = float(win.contentView().frame().size.height)
                cw = float(win.contentView().frame().size.width)
                x, y = float(pt.x), float(pt.y)
                if x < 0 or y >= ch or x >= cw or y < 0:
                    return ev
                MON["seen"] += 1
                threading.Thread(target=_open_panel_via_js, args=(x, ch - y), daemon=True).start()
                return ev
            except BaseException:
                return ev
        MON["m"] = AppKit.NSEvent.addLocalMonitorForEventsMatchingMask_handler_(mask, handler)
        return MON["m"] is not None
    return on_main(f)


# ---- the computer's own pointer (Quartz)
def page_to_screen(x, y):
    def f():
        import AppKit
        win, page = native()
        yy = y if page.isFlipped() else page.bounds().size.height - y
        p = page.convertPoint_toView_(AppKit.NSMakePoint(x, yy), None)
        r = win.convertRectToScreen_(AppKit.NSMakeRect(p.x, p.y, 0, 0))
        sh = AppKit.NSScreen.screens()[0].frame().size.height
        return (float(r.origin.x), float(sh - r.origin.y))
    return on_main(f)


def post(kind, x, y, button=None, clicks=1):
    import Quartz
    b = Quartz.kCGMouseButtonLeft if button is None else button
    ev = Quartz.CGEventCreateMouseEvent(None, kind, (x, y), b)
    if clicks != 1:
        Quartz.CGEventSetIntegerValueField(ev, Quartz.kCGMouseEventClickState, clicks)
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, ev)


def move(x, y):
    import Quartz
    post(Quartz.kCGEventMouseMoved, x, y)


def click(x, y):
    import Quartz
    move(x, y)
    time.sleep(0.15)
    post(Quartz.kCGEventLeftMouseDown, x, y)
    time.sleep(0.07)
    post(Quartz.kCGEventLeftMouseUp, x, y)


def drag(x0, y0, x1, y1, steps=10):
    import Quartz
    move(x0, y0)
    time.sleep(0.15)
    post(Quartz.kCGEventLeftMouseDown, x0, y0)
    time.sleep(0.08)
    for i in range(1, steps + 1):
        post(Quartz.kCGEventLeftMouseDragged, x0 + (x1 - x0) * i / steps, y0 + (y1 - y0) * i / steps)
        time.sleep(0.03)
    time.sleep(0.05)
    post(Quartz.kCGEventLeftMouseUp, x1, y1)


def multi_click(x, y, n):
    """n presses in quick succession at one place, each with its own click count: a double or a triple click, as the Mac counts them"""
    import Quartz
    move(x, y)
    time.sleep(0.15)
    for k in range(1, n + 1):
        post(Quartz.kCGEventLeftMouseDown, x, y, None, k)
        time.sleep(0.03)
        post(Quartz.kCGEventLeftMouseUp, x, y, None, k)
        time.sleep(0.06)


def ctrl_click(x, y):
    """the Mac's other right press: the left button with Control held"""
    import Quartz
    move(x, y)
    time.sleep(0.15)
    for kind in (Quartz.kCGEventLeftMouseDown, Quartz.kCGEventLeftMouseUp):
        ev = Quartz.CGEventCreateMouseEvent(None, kind, (x, y), Quartz.kCGMouseButtonLeft)
        Quartz.CGEventSetFlags(ev, Quartz.kCGEventFlagMaskControl)
        Quartz.CGEventPost(Quartz.kCGHIDEventTap, ev)
        time.sleep(0.09)


def right(x, y):
    import Quartz
    move(x, y)
    time.sleep(0.15)
    post(Quartz.kCGEventRightMouseDown, x, y, Quartz.kCGMouseButtonRight)
    time.sleep(0.09)
    post(Quartz.kCGEventRightMouseUp, x, y, Quartz.kCGMouseButtonRight)


# ---- what the page heard, in order: each event with what was chosen then, which element had the focus, and whether the panel stood
LOG = r"""(function(){if(window.__rp)return true;window.__rp=[];var t0=performance.now();
function d(n){try{if(!n)return '';var e=n.nodeType===1?n:n.parentElement;if(!e)return '#text';return e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.split(' ')[0]:'');}catch(x){return '?';}}
function note(n,e){var s='';try{s=String(getSelection());}catch(x){}var a=document.activeElement;
 window.__rp.push([Math.round(performance.now()-t0),n,e&&e.button!=null?e.button:'',d(e&&e.target),JSON.stringify(s.slice(0,40)),d(a),!!document.getElementById('cd-em-menu'),e&&e.defaultPrevented?'prevented':'']);}
['pointerdown','mousedown','contextmenu','auxclick','pointerup','mouseup','click','focusin','focusout','copy','beforeinput'].forEach(function(n){addEventListener(n,function(e){note(n,e);},true);});
document.addEventListener('selectionchange',function(e){note('selectionchange',e);},true);
window.__rpTake=function(){var o=window.__rp.slice();window.__rp.length=0;return JSON.stringify(o);};return true;})()"""

PANEL = r"""(function(){var m=document.getElementById('cd-em-menu');var s='';try{s=String(getSelection());}catch(x){}
 var out={panel:!!m,chosen:s.slice(0,60),focus:document.activeElement?(document.activeElement.className||document.activeElement.tagName):null,
  seen:window.__ingEmSeen||null,snap:(window.IngRightPress&&IngRightPress.last())||null,lastCopy:window.__ingLastCopy||null};
 if(m){out.rows=[].slice.call(m.querySelectorAll('.cd-em-row')).map(function(b){var l=b.querySelector('span');var r=b.getBoundingClientRect();
   return {t:l?l.textContent:'',off:b.getAttribute('aria-disabled')==='true',x:Math.round(r.left+r.width/2),y:Math.round(r.top+r.height/2)};});
  var r=m.getBoundingClientRect();out.at=[Math.round(r.left),Math.round(r.top)];}
 return JSON.stringify(out);})()"""

# remedies laid on the page before the presses (none yet: this first form only reads what happens)
FIXES = {}


def heard(label):
    say("%s\n    the page heard: %s" % (label, js("window.__rpTake?window.__rpTake():'[]'")))


def panel(label):
    p = js(PANEL)
    say("%s\n    the panel: %s\n    the Mac's clipboard: %r\n    the app was asked: %s" % (label, p, board(), " | ".join(CALLS[-4:]) or "nothing"))
    try:
        return json.loads(p) if p else {}
    except Exception:  # noqa: BLE001
        return {}


def press_row(p, name):
    for r in (p.get("rows") or []):
        if r.get("t") == name:
            s = page_to_screen(r["x"], r["y"])
            if not s:
                return False
            say("  pressing %s with the pointer (it is %s)" % (name, "greyed" if r.get("off") else "offered"))
            click(*s)
            return True
    say("  no %s in the panel" % name)
    return False


def answer_asks(label):
    """The first start's card ("Protect your work first", #secAsk) rises over the whole page a while after Home shows, once the door
    and the tour are gone (8 December 2026: the first run of this probe pressed that card, not the note). Answer it with Not now."""
    said = []
    for _ in range(4):
        left = js("""(function(){var s=document.getElementById('secAsk');if(!s||s.hidden||!s.getClientRects().length)return 'none';var ks=[].slice.call(s.querySelectorAll('button'));
          var k=ks.find(function(b){return /not now|later|skip|without|no thanks|continue/i.test(b.textContent);});if(k){var t=k.textContent.trim();k.click();return 'answered: '+t.slice(0,40);}s.hidden=true;return 'hidden';})()""")
        if left in (None, "none"):
            break
        said.append(left)
        time.sleep(1.2)
    if said:
        say("   the first start's card (%s): %s" % (label, "; ".join(said)))


def under(x, y):
    """What the page has at a point (the topmost element there), to be sure a press lands on the note."""
    return js("""(function(){var e=document.elementFromPoint(%f,%f);if(!e)return 'nothing';var c=e.closest('.sticky-note');
      return e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/).join('.'):'')+(c?' (in the note)':' (NOT in the note)');})()""" % (x, y))


def main():
    import platform
    say("macOS %s, pywebview %s, remedy %s" % (platform.mac_ver()[0], getattr(webview, "__version__", "?"), FIX or "none"))
    if not until("document.readyState==='complete'", 600):
        say("the page did not load")
        return

    def front():
        import AppKit
        win, page = native()
        AppKit.NSApp.activateIgnoringOtherApps_(True)
        win.makeKeyAndOrderFront_(None)
        return True
    on_main(front)
    time.sleep(1.5)

    def others():
        import Quartz
        win, page = native()
        info = Quartz.CGWindowListCopyWindowInfo(Quartz.kCGWindowListOptionOnScreenAboveWindow, int(win.windowNumber())) or []
        return ["%s (pid %s) layer %s at %s" % (w.get("kCGWindowOwnerName"), w.get("kCGWindowOwnerPID"), w.get("kCGWindowLayer"),
                                                 [int((w.get("kCGWindowBounds") or {}).get(k, 0)) for k in ("X", "Y", "Width", "Height")])
                for w in info if not (int(w.get("kCGWindowLayer", 0)) >= 20 and float((w.get("kCGWindowBounds") or {}).get("Width", 0)) >= 1000)]
    say("other apps' windows over the app's own window (a press under one of them never reaches the page): %s" % on_main(others))
    if FIX != "monitor_off":
        say("the app's watch on the right button: %s" % monitor_on())
    if not until("window.__ingReady===true", 900, 1.0):
        say("the app's page did not get ready")
        return
    time.sleep(2)
    js("""(function(){var cb=[].slice.call(document.querySelectorAll('input[type=checkbox]')).find(function(c){return c.offsetParent&&/agree/i.test((c.closest('label')||c.parentNode).innerText||'');});if(cb&&!cb.checked)cb.click();return true;})()""")
    time.sleep(0.4)
    js("""(function(){var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.offsetParent&&/^\\s*I agree\\s*$/i.test(x.innerText);});if(k)k.click();return true;})()""")
    time.sleep(3)
    answer_asks("after the agreement")
    js("""(function(){var o=document.querySelector('.sio-orb[data-p="owner"]')||document.querySelector('#sioStage .sio-orb');if(o){o.click();return true;}var k=[].slice.call(document.querySelectorAll('button')).find(function(x){return x.textContent.trim()==='Enter'&&x.offsetParent;});if(k)k.click();return true;})()""")
    time.sleep(4)
    js("(function(){try{tourEnd();}catch(e){}try{go('guide');}catch(e){}return true;})()")
    time.sleep(3)
    for _ in range(6):
        if js("!!document.getElementById('secAsk')") or js("document.body.classList.contains('intro-open')||document.body.classList.contains('touring')"):
            answer_asks("before the note")
        time.sleep(1.0)
    answer_asks("before the note")
    # a new sticky note, as she makes one: Schedae's key, New note, the panel put away
    js("(function(){var k=document.getElementById('fabNote');if(k)k.click();return true;})()")
    time.sleep(1.5)
    js("(function(){var k=document.querySelector('#schedaePanel .newnote');if(k)k.click();return true;})()")
    time.sleep(1.5)
    js("(function(){document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));return true;})()")
    time.sleep(1.0)
    n = js("document.querySelectorAll('#notesLayer .sticky-note .sn-body').length")
    say("sticky notes on the page: %s" % n)
    if not n:
        return
    # her words in it, written as typing writes them
    js("""(function(){var b=document.querySelector('#notesLayer .sticky-note .sn-body');b.focus();document.execCommand('insertText',false,'Alpha beta gamma delta');return true;})()""")
    time.sleep(0.8)
    w = js("""(function(){var e=document.querySelector('#notesLayer .sticky-note .sn-body');
      var tn=(function f(n){if(n.nodeType===3&&n.nodeValue.indexOf('beta')>=0)return n;for(var i=0;i<n.childNodes.length;i++){var x=f(n.childNodes[i]);if(x)return x;}return null;})(e);
      if(!tn)return null;var k=tn.nodeValue.indexOf('beta');var rg=document.createRange();rg.setStart(tn,k);rg.setEnd(tn,k+4);var a=rg.getBoundingClientRect();
      var r0=document.createRange();r0.setStart(tn,0);r0.setEnd(tn,1);var z=r0.getBoundingClientRect();
      return JSON.stringify({x0:a.left+1,x1:a.right-1,y:a.top+a.height/2,start:[z.left+1,z.top+z.height/2],text:e.innerText});})()""")
    say("the note: %s" % w)
    if not w:
        return
    w = json.loads(w)
    js(LOG)
    if FIX in FIXES:
        say("the remedy laid on the page: %s" % js(FIXES[FIX]))
    answer_asks("before choosing words")
    say("   under the pointer where the choosing starts: %s" % under(w["x0"], w["y"]))
    board_set("(the clipboard before)")
    a = page_to_screen(w["x0"], w["y"])
    b = page_to_screen(w["x1"], w["y"])
    say("1. 'beta' chosen with the pointer (a real press, drag and release)")
    drag(a[0], a[1], b[0], b[1])
    time.sleep(0.8)
    heard("   after choosing")
    say("   chosen now: %r" % js("String(getSelection())"))
    say("2. the right button pressed on 'beta'")
    answer_asks("before the right press")
    say("   under the pointer: %s" % under((w["x0"] + w["x1"]) / 2, w["y"]))
    mid = page_to_screen((w["x0"] + w["x1"]) / 2, w["y"])
    right(*mid)
    time.sleep(1.4)
    heard("   after the right press")
    p = panel("   the panel as it stands")
    if p.get("panel"):
        press_row(p, "Copy")
        time.sleep(1.2)
        heard("   after pressing Copy")
        panel("   after Copy")
    js("(function(){document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));return true;})()")
    time.sleep(0.8)
    board_set("(the clipboard before)")
    say("3. the right button pressed at the start of the note, nothing chosen there")
    answer_asks("before the second right press")
    say("   under the pointer: %s" % under(w["start"][0], w["start"][1]))
    s0 = page_to_screen(w["start"][0], w["start"][1])
    right(*s0)
    time.sleep(1.4)
    heard("   after the right press")
    p = panel("   the panel as it stands")
    if p.get("panel"):
        press_row(p, "Copy the whole field")
        time.sleep(1.2)
        heard("   after pressing Copy the whole field")
        panel("   after Copy the whole field")
    js("(function(){document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));return true;})()")
    time.sleep(0.8)
    more()
    say("the app's watch saw %d right presses" % MON["seen"])


WHERE = r"""(function(){var b=document.querySelector('#notesLayer .sticky-note .sn-body');if(!b)return null;
  function at(word,k){var w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT,null),n;while((n=w.nextNode())){var i=n.nodeValue.indexOf(word);
    if(i>=0){var r=document.createRange();r.setStart(n,i);r.setEnd(n,i+word.length);var q=r.getBoundingClientRect();return [q.left+q.width*(k==null?0.5:k),q.top+q.height/2];}}return null;}
  var br=b.getBoundingClientRect();var t3=at('Third line',1);
  return JSON.stringify({several:at('several'),words:at('words'),first:at('First',0.05),third:at('Third line',0.9),line:at('with'),
    blank:t3?[Math.min(br.right-8,t3[0]+40),t3[1]]:null,box:[br.left,br.top,br.right,br.bottom],html:b.innerHTML.slice(0,200)});})()"""


def scene(label, choose, press, row):
    """one way she might do it: choose words (or not), press for the panel, read it, press a key in it, read the clipboard"""
    say(label)
    answer_asks("before " + label[:30])
    board_set("(the clipboard before)")
    js("window.__rpTake&&window.__rpTake()")
    choose()
    time.sleep(0.8)
    say("   chosen now: %r" % js("String(getSelection())"))
    press()
    time.sleep(1.4)
    heard("   after the press for the panel")
    p = panel("   the panel as it stands")
    if p.get("panel"):
        press_row(p, row)
        time.sleep(1.2)
        heard("   after pressing " + row)
        panel("   after " + row)
    js("(function(){document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));return true;})()")
    time.sleep(0.8)


def more():
    """8 December 2026, the second form: a note of three lines, as she writes one, and the other ways a person chooses words and asks
    for the panel on a Mac: a triple click (a whole line), a double click (a word), a drag across lines, the Control-click, and a right
    press on the blank part of the note with nothing chosen"""
    say("4. a note of three lines")
    js("""(function(){var b=document.querySelector('#notesLayer .sticky-note .sn-body');b.focus();
      var r=document.createRange();r.selectNodeContents(b);var s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('delete');
      document.execCommand('insertText',false,'First line of the note');document.execCommand('insertParagraph');
      document.execCommand('insertText',false,'Second line with several words');document.execCommand('insertParagraph');
      document.execCommand('insertText',false,'Third line');return true;})()""")
    time.sleep(0.8)
    w = js(WHERE)
    say("   the note now: %s" % w)
    if not w:
        return
    w = json.loads(w)
    if not (w.get("several") and w.get("words") and w.get("first") and w.get("third") and w.get("blank")):
        say("   some words were not found; the further ways are passed over")
        return
    S = lambda pt: page_to_screen(pt[0], pt[1])
    say("   under 'several': %s; under the blank part: %s" % (under(*w["several"]), under(*w["blank"])))
    scene("5. a triple click on the second line, then the right button on it, then Copy",
          lambda: multi_click(*(S(w["several"]) + (3,))), lambda: right(*S(w["several"])), "Copy")
    scene("6. a double click on 'words', then the Control-click on it, then Copy",
          lambda: multi_click(*(S(w["words"]) + (2,))), lambda: ctrl_click(*S(w["words"])), "Copy")
    a, b = S(w["first"]), S(w["third"])
    scene("7. a drag from the first line to the third, then the right button on 'with', then Copy",
          lambda: drag(a[0], a[1], b[0], b[1], 14), lambda: right(*S(w["line"])), "Copy")
    scene("8. a click at the end of the note (nothing chosen), then the right button on its blank part, then Copy the whole field",
          lambda: click(*S(w["third"])), lambda: right(*S(w["blank"])), "Copy the whole field")
    scene("9. the same with the Control-click",
          lambda: click(*S(w["third"])), lambda: ctrl_click(*S(w["blank"])), "Copy the whole field")


def run():
    try:
        main()
    except Exception as e:  # noqa: BLE001
        import traceback
        say("the probe stopped: %r\n%s" % (e, traceback.format_exc()))
    finally:
        say("calls the page made to the app: " + (" | ".join(CALLS) or "none"))
        REPORT.close()
        try:
            webview.windows[0].destroy()
        except Exception:  # noqa: BLE001
            pass


if __name__ == "__main__":
    webview.create_window(TITLE, "http://127.0.0.1:%d/page.html" % PORT, js_api=Api(), width=1280, height=820)
    webview.start(run)

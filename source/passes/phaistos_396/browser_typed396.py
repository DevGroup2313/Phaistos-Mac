"""The browser's typed addresses: https first, then the plain address if the secure one cannot be reached (29 December 2026).

Her list (29 December 2026): "Browsers in Ingenium and Phaistos: find why they are slow and sometimes fail to open sites, and fix it".
A name typed without its beginning (example.org, or example.org/page) was always opened as https://example.org, and nothing else was
tried: a site that offers no secure address could never be opened by its name, and the tab stayed on "This page could not be reached".
Now, as other browsers do, the secure address is tried first; if it fails before anything of it was shown, the plain address
(http://) is opened once in the same tab, and the address bar marks it as not secure, as it marks every plain address.
Only a name typed without its beginning is tried so: an address typed or followed with https:// is never turned into http://.

    python3 browser_typed396.py <file holding the browser's code: Phaistos's page>"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "fbTried" in s:
    sys.exit("%s: already has the fallback" % p)


def rep(old, new):
    global s
    c = s.count(old)
    if c != 1:
        sys.exit("%s: expected once, found %d: %r" % (p, c, old[:90]))
    s = s.replace(old, new)


# the plain address to try, when a name was typed without its beginning and became https://
rep('function goTo(v){var a=asAddress(v),t=cur(),priv=!!(t&&t.private&&t.internal!=="home"&&t.internal!=="clavis");',
    'function goTo(v){var a=asAddress(v),t=cur(),priv=!!(t&&t.private&&t.internal!=="home"&&t.internal!=="clavis");'
    'var fb=a&&/^https:\\/\\//i.test(a)&&!/^[a-z][a-z0-9+.\\-]*:/i.test(String(v||"").trim())?safe("http://"+String(v||"").trim()):"";')
rep('if(NATIVE&&t&&!t.internal&&VIEW==="site"){a=clean(a,t.private);upsert({id:t.id,url:a,loading:true,err:""});call("tabs_load",t.id,a);saveSession();paint();addr.blur();return;}\n'
    '  openUrl(a,{private:priv,replace:t&&t.internal==="newtab"?t.id:0});addr.blur();}',
    'if(NATIVE&&t&&!t.internal&&VIEW==="site"){a=clean(a,t.private);var tu=upsert({id:t.id,url:a,loading:true,err:""});tu.fb=fb;tu.fbTried=false;call("tabs_load",t.id,a);saveSession();paint();addr.blur();return;}\n'
    '  openUrl(a,{private:priv,replace:t&&t.internal==="newtab"?t.id:0,fb:fb});addr.blur();}')
rep('var t=upsert({id:id,url:u,loading:true,private:priv});',
    'var t=upsert({id:id,url:u,loading:true,private:priv});if(o.fb){t.fb=o.fb;t.fbTried=false;}')
# the secure address failed before anything of it was shown: the plain one, once, in the same tab
rep('var o=byId(ev.id),was=!!(o&&o.loading),t=upsert(ev);',
    'var o=byId(ev.id),was=!!(o&&o.loading),t=upsert(ev);'
    'if(ev.err&&t.fb&&!t.fbTried&&(!t.url||hostOf(t.url)===hostOf(t.fb))){t.fbTried=true;var fbu=t.fb;t.fb="";t.err="";t.loading=true;t.url=fbu;call("tabs_load",t.id,fbu);soon();break;}'
    'if(ev.loading===false&&!ev.err)t.fb="";')
open(p, "w", encoding="utf-8").write(s)
print("the fallback is in", p)

"""The browser's tabs from last time come back asleep, and open one at a time as they are shown (29 December 2026).

Her list (29 December 2026): "Browsers in Ingenium and Phaistos: find why they are slow and sometimes fail to open sites, and fix it".
Measured on GitHub's Mac (the sites probe, run 52478759539): twelve sites asked for at once took 38 seconds until the last was ready
(each alone opens in 1 to 7 seconds), and their pages held some 2.4 GB of memory together. "Reopen them" did just that: every tab left
open last time (up to forty) was opened at once. Now each comes back asleep, with its name and its logo, as Safari and other browsers
bring tabs back, and its page is opened only when the tab is first shown. Closing a sleeping tab closes it as any tab, and it can be
reopened; the session remembers sleeping tabs as open ones.

    python3 browser_sleep396.py <file holding the browser's code: Phaistos's page>"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "addSleep" in s:
    sys.exit("%s: already sleeps its reopened tabs" % p)


def rep(old, new):
    global s
    c = s.count(old)
    if c != 1:
        sys.exit("%s: expected once, found %d: %r" % (p, c, old[:90]))
    s = s.replace(old, new)


# 1. Reopen them: the tabs come back asleep; the first is shown, and so opened
rep('function reopenLast(){var left=lastLeft();LAST=[];if(!left.length){paint();return;}var first=0;\n'
    '  left.reduce(function(p,t,i){return p.then(function(){return openUrl(t.url,{active:false}).then(function(id){if(!first&&id)first=id;});});},Promise.resolve()).then(function(){if(first)showTab(first);else paint();});}',
    'function reopenLast(){var left=lastLeft();LAST=[];if(!left.length){paint();return;}\n'
    '  /* 9.02: each tab comes back asleep (its name and its logo), and its page is opened only when the tab is first shown: twelve opened at\n'
    '     once took 38 seconds on GitHub\'s Mac, each alone 1 to 7 */\n'
    '  var first=null;left.forEach(function(t){var o=addSleep(t.url,t.title);if(!first)first=o;});saveSession();if(first)showTab(first.id);else paint();}\n'
    'function addSleep(u,title){var o={id:nextNew--,internal:"sleep",url:u,title:trunc(String(title||""),160),private:false,loading:false,back:false,fwd:false,err:"",progress:0,\n'
    '  icon:ICONS[hostOf(u)]||"",zoom:1};list.push(o);return o;}')
# 2. a sleeping tab shown wakes: its page is opened in its place
rep('function showTab(id){var t=byId(id);if(!t)return;active=id;closeFind();\n',
    'function showTab(id){var t=byId(id);if(!t)return;if(t.internal==="sleep"){if(!t.waking){t.waking=true;openUrl(t.url,{replace:t.id});}return;}active=id;closeFind();\n')
rep('var at=-1,r=o.replace?byId(o.replace):null;if(r&&r.internal==="newtab"){at=list.indexOf(r);list.splice(at,1);}',
    'var at=-1,r=o.replace?byId(o.replace):null;if(r&&(r.internal==="newtab"||r.internal==="sleep")){at=list.indexOf(r);list.splice(at,1);}')
# 3. closed, a sleeping tab is a closed tab (it can be reopened); the session keeps sleeping tabs as open ones
rep('  if(!t.internal&&t.url&&!t.private){shut.push({url:t.url,title:t.title});if(shut.length>25)shut.shift();}',
    '  if((!t.internal||t.internal==="sleep")&&t.url&&!t.private){shut.push({url:t.url,title:t.title});if(shut.length>25)shut.shift();}')
rep('  if(!t.internal)saveSession();paint();}\nfunction reopen(){',
    '  if(!t.internal||t.internal==="sleep")saveSession();paint();}\nfunction reopen(){')
rep('var n=natives().filter(function(t){return !t.private&&/^https?:\\/\\//i.test(t.url||"");})',
    'var n=list.filter(function(t){return (!t.internal||t.internal==="sleep")&&!t.private&&/^https?:\\/\\//i.test(t.url||"");})')
rep('function lastLeft(){var open={};natives().forEach(function(t){open[t.url]=1;});',
    'function lastLeft(){var open={};list.forEach(function(t){if(!t.internal||t.internal==="sleep")open[t.url]=1;});')
open(p, "w", encoding="utf-8").write(s)
print("sleeping tabs are in", p)

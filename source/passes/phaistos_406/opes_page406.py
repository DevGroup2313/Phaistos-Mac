"""Phaistos 4.06: Opes's page lists Blender 5.0, 5.1 and 5.2, three rows of their own beside Blender and Blender 4.5 LTS, only where
the computer app offers them (a Mac with Apple silicon: blenders406.py); each is opened, rendered with, measured, kept up to date and
removed as itself. Anchors are code, not comments. Her answer (29 December 2026), asked whether Opes should keep only Blender 5.3.1 or
also 5.0, 5.1 and 5.2: "I want all of them added".
    python3 -I opes_page406.py <the page>"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "function shown908(" in s:
    sys.exit("%s: Blender 5.0, 5.1 and 5.2 are in it already" % p)

ROWS = "".join('''
  {id:"blender5%s",kind:"prog",name:"Blender 5.%s",g:"cube",lic:"GPL",src:"download.blender.org",app:true,side:true,own908:true,
    what:"Blender 5.%s, kept as its own copy beside the newest Blender, so a scene made in 5.%s opens in the Blender that made it. It keeps its own folder, its own settings and its own add-ons, so no two Blenders mix."},''' % (n, n, n, n) for n in "012")
rep('''so the two Blenders never mix."},
  {id:"inkscape",''', '''so the two Blenders never mix."},
  /* Phaistos 4.06: Blender 5.0, 5.1 and 5.2, each its own copy (the computer's side: blenders406.py), her words (29 December 2026):
     "I want all of them added". The computer app offers them on a Mac with Apple silicon only, so the page lists them only where it does. */''' + ROWS + '''
  {id:"inkscape",''')
rep('''function has(t){var o=sameAs(t);return kept(t)||!!(o&&kept(o));}''', '''function has(t){var o=sameAs(t);return kept(t)||!!(o&&kept(o));}
/* Phaistos 4.06: a row kept for one kind of computer (Blender 5.0, 5.1 and 5.2: a Mac with Apple silicon) is shown only where the computer app lists it */
function shown908(t){return !t.own908||!!(APP.state&&APP.state.tools&&APP.state.tools[t.id]);}''')
rep('''var f=PROGS.filter(function(t){return !kept(t);})[0];''', '''var f=PROGS.filter(function(t){return !kept(t)&&shown908(t);})[0];''')
rep('''var k=PROGS.filter(has).length,''', '''var k=PROGS.filter(function(t){return has(t)&&shown908(t);}).length,''')
rep('''(PROGS.length-k)''', '''(PROGS.filter(shown908).length-k)''')
rep('''L.innerHTML="";TOOLS.filter(function(t){return t.kind===S.tab;}).forEach(''', '''L.innerHTML="";TOOLS.filter(function(t){return t.kind===S.tab&&shown908(t);}).forEach(''')
rep('''toast("Each of your computers keeps its own copy: open the app there and press Get it.");''',
    '''toast(t.own908?"Opes keeps this Blender on a Mac with Apple silicon only. On your other computers, Opes offers Blender and Blender 4.5 LTS.":"Each of your computers keeps its own copy: open the app there and press Get it.");''')
rep('''if((t.id==="blender"||t.id==="blender45")&&has9()&&has(t))''', '''if((t.id==="blender"||t.id==="blender45"||t.own908)&&has9()&&has(t))''')
rep('''var tool=t&&t.id==="blender45"?"blender45":"blender";''', '''var tool=t&&(t.id==="blender45"||t.own908)?t.id:"blender";''')
open(p, "w", encoding="utf-8").write(s)
print("Blender 5.0, 5.1 and 5.2:", p)

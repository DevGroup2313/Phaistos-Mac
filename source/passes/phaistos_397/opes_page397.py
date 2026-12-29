"""Phaistos 3.97: Opes, further, on its page: the Add-ons, the queue with its heat guard and quiet hours, Made in Opes, and
on Blender's card the room it takes and its newer versions (the computer's side: opes_app397.py, in phaistos_app.py; the code: opes_page397.js).
Her approval (29 December 2026): "I approve of all of your recommendations, please build them all into both Ingenium and Phaistos".

    python3 opes_page397.py <modules/r433.js, or Phaistos's page holding its own copy of Opes>
Each change is made where its anchor is found exactly once, or nothing is written."""
import os
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "opes_page397.js"), encoding="utf-8").read()
if "function has9()" in s:
    sys.exit("%s: Opes 3.97 is already in it" % p)


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:100]))
    s = s.replace(old, new)


# the add-ons' marks
rep('''  code:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-line''', '''  /* 3.97: the add-ons' marks: a tree, a house with its arch, a cut stone, two loops */
  tree:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21v-6"/><path d="M12 3c-3 0-5.5 2.4-5.5 5.4 0 .9.2 1.7.6 2.4A4 4 0 0 0 8.5 18h7a4 4 0 0 0 1.4-7.2c.4-.7.6-1.5.6-2.4C17.5 5.4 15 3 12 3z"/></svg>',
  arch:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10l8-6 8 6v10"/><path d="M9.5 20v-5a2.5 2.5 0 0 1 5 0v5"/><path d="M3 20h18"/></svg>',
  gem:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M7 4h10l4 5-9 11L3 9z"/><path d="M3 9h18M9.5 4 8 9l4 11 4-11-1.5-5"/></svg>',
  loop:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><ellipse cx="12" cy="12" rx="8.5" ry="5"/><ellipse cx="12" cy="12" rx="4" ry="8.5"/></svg>',
  code:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-line''')

# the add-ons on the shelf (before the programs that open in a tab)
rep('''  {id:"svgedit",kind:"web",''', '''  /* 3.97: Blender's own add-ons, from its own platform, each added to the Blender kept here (opes_app397.py, in phaistos_app.py) */
  {id:"antlandscape",kind:"addon",name:"A.N.T. Landscape",g:"mount",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"Mountains, valleys and rolling hills grown from noise, as ground you can shape: the land of a scene in a few presses.",where:"In Blender: Add, Mesh, Landscape."},
  {id:"sapling_tree_gen",kind:"addon",name:"Sapling Tree Gen",g:"tree",lic:"GPL",src:"extensions.blender.org",maker:"Brad Chamberlain",
    what:"Trees grown from a few numbers: their trunk, branches and leaves, and the wind in them. It needs Blender 5.2 or newer.",where:"In Blender: Add, Curve, Sapling Tree Gen."},
  {id:"archimesh",kind:"addon",name:"Archimesh",g:"arch",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"Rooms, walls, doors, windows, stairs and roofs, made to measure: buildings for a scene.",where:"In Blender: Add, Mesh, Archimesh."},
  {id:"extra_mesh_objects",kind:"addon",name:"Extra Mesh Objects",g:"gem",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"More shapes to begin from: gems, gears, pipes, stars, twisted forms and more.",where:"In Blender: Add, Mesh, Extra Objects."},
  {id:"sun_position",kind:"addon",name:"Sun Position",g:"sun",lic:"GPL",src:"extensions.blender.org",maker:"pioverfour",
    what:"The true sun of a place, a day and an hour, so a scene's Day light falls as it would there; it suits the Day and Night views.",where:"In Blender: the World's properties, Sun Position."},
  {id:"looptools",kind:"addon",name:"LoopTools",g:"loop",lic:"GPL",src:"extensions.blender.org",maker:"Blender's community",
    what:"Tools for shaping a model by hand: rings made round, curves made smooth, two edges bridged.",where:"In Blender: in Edit Mode, the right-click menu, LoopTools."},
  {id:"blendergis",kind:"addon",name:"BlenderGIS",g:"globe",lic:"GPL",src:"its maker's own page",maker:"domlysz",
    what:"Real ground and maps in Blender: heights of the land and streets from OpenStreetMap, credited as their licence asks.",where:"In Blender: the GIS menu.",
    later:"BlenderGIS is not on Blender's platform: it comes from its maker's own page, which Opes could not check yet. It comes in a later build, checked as the others are."},
  {id:"svgedit",kind:"web",''')

# a fifth group, Add-ons
rep('''seg:p?["Programs","In Phaistos","Connections","Libraries"]:["Programs","In the app","Connectors","Libraries"]''',
    '''seg:p?["Programs","In Phaistos","Connections","Libraries","Add-ons"]:["Programs","In the app","Connectors","Libraries","Add-ons"]''')
rep('''  [["prog",wd.seg[0]],["web",wd.seg[1]],["conn",wd.seg[2]],["lib",wd.seg[3]]].forEach(''',
    '''  [["prog",wd.seg[0]],["addon",wd.seg[4]],["web",wd.seg[1]],["conn",wd.seg[2]],["lib",wd.seg[3]]].forEach(''')
rep('''var on=t.kind==="conn"?connOn(t):t.kind==="lib"?true:has(t),same=sameAs(t),
      sub=t.kind==="lib"?''', '''var on=t.kind==="addon"?addOn9(t):t.kind==="conn"?connOn(t):t.kind==="lib"?true:has(t),same=sameAs(t),
      sub=t.kind==="addon"?addonSub9(t):t.kind==="lib"?''')
rep(''':t.kind==="web"?"Opens in a tab · "+t.lic+" licence":''', ''':t.kind==="addon"?((ad9(t)?ad9(t).version+" · ":"")+t.lic+" licence · a Blender add-on"):t.kind==="web"?"Opens in a tab · "+t.lic+" licence":''')
rep('''  if(t.kind==="lib")return libDetail(t,box);
''', '''  if(t.kind==="lib")return libDetail(t,box);
  if(t.kind==="addon")return addonDetail9(t,box);
''')
# Blender's card: its add-ons, the room it takes and its newer versions
rep('''  if(t.id==="blender")box.appendChild(libsFor());
''', '''  if(t.id==="blender")box.appendChild(libsFor());
  if((t.id==="blender"||t.id==="blender45")&&has9()&&has(t)){box.appendChild(roomCard9(t));box.appendChild(newerCard9());}
''')
# Made in Opes: a panel the width of the page, under the three
rep('''<div class="ins-pnb" id="insFeed"></div></section>';''',
    '''<div class="ins-pnb" id="insFeed"></div></section>'+
    '<section class="ins-pn ins9-made" id="ins9Made"><div class="ins-pnh"><div><small>Made in Opes</small><h3>Your works</h3></div><span class="ins-chev">'+I.chev+'</span></div><div class="ins-pnb"><div class="ins9-start" id="ins9Start"></div><div id="ins9Gal"></div></div></section>';''')
rep('''function paintAll(){if(!built)return;says();shelf();detail();feed();promises();}''',
    '''function paintAll(){if(!built)return;says();shelf();detail();feed();promises();gallery();}''')
rep('''TOOLS.forEach(function(t){var x=s.tools&&s.tools[t.id];if(x&&x.getting&&!APP.busy[t.id])watchGet(t);});}paintAll();return s;});}''',
    '''TOOLS.forEach(function(t){var x=s.tools&&s.tools[t.id];if(x&&x.getting&&!APP.busy[t.id])watchGet(t);});}paintAll();refresh9();return s;});}''')
# the queue and the heat guard, in At work
rep('''(RUN.job?RUN.line:"Nothing at work.")+'</div></div>');r.onclick=function(){S.tab="prog";S.sel="blender";shelf();detail();setTimeout(function(){pulse($("insRenderCard"));},80);};f.appendChild(r);ring();''',
    '''(RUN.job?RUN.line:"Nothing at work.")+'</div></div>');r.onclick=function(){S.tab="prog";S.sel="blender";shelf();detail();setTimeout(function(){pulse($("insRenderCard"));},80);};f.appendChild(r);ring();
  queueCards9(f);''')
# Asked of you: a model may use tools now, and asks in its conversation
rep('''<div class="line">Nothing asked yet. When '+wd.model.toLowerCase()+' may use tools (a later build), each thing it would do waits here for your yes: once, for the chat, or not at all.</div>''',
    '''<div class="line">Nothing waits for you here. When '+wd.model.toLowerCase()+' would use a tool that changes something, such as asking Blender for a 3D picture, it asks you first in its conversation: once, always, or not now.</div>''')
# Opes's Blender connection is real now: its switch says what it does
rep('''    '<div class="line">Your choice is kept now. A model reaches '+(phx()?"its connections":"its connectors")+' from a later build, and each thing it does will ask you first.</div>');''',
    '''    '<div class="line">'+(t.id==="c-blender"?"On: in Chat and Code, a model may ask Blender for a 3D picture, and asks you first each time unless you say always. Off: it may not.":'Your choice is kept now. A model reaches '+(phx()?"its connections":"its connectors")+' from a later build, and each thing it does will ask you first.')+'</div>');''')
# the code
rep('''function feed(){var f=$("insFeed");''', JS + '''
function feed(){var f=$("insFeed");''')
# what other parts of the app may ask of it (9.03: the Tools key on every page, opes_chat397.html)
rep('''  select:function(id){var t=byId(id);if(!t)return;S.tab=t.kind;S.sel=id;shelf();detail();},refresh:refresh,''',
    '''  select:function(id){var t=byId(id);if(!t)return;S.tab=t.kind;S.sel=id;shelf();detail();},refresh:refresh,
  made:function(size){X9.open=null;X9.pick=size&&SIZE9[size]?{size:size,tpl:"temple"}:null;gallery();setTimeout(function(){pulse($("ins9Made"));},120);},
  work:function(id){openWork9(id);},works:function(){return {n:(X9.w||[]).length,open:X9.open&&X9.open.work?X9.open.work.id:null,pick:X9.pick?X9.pick.size:null,queue:X9.q?(X9.q.jobs||[]).length:0};},''')

# the looks: the kit's own colours, so each part has the page's Day and Night looks
CSS = '''/* 3.97: the queue, the heat guard and Made in Opes, in the kit's own colours (its Day and Night looks) */
#page-instrumenta .ins9-made{grid-column:1/-1}
#page-instrumenta .ins9-start{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
#page-instrumenta .ins9-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
#page-instrumenta .ins9-work{display:flex;flex-direction:column;gap:6px;text-align:left;padding:8px 8px 10px;border-radius:16px;border:1px solid var(--sk-hair2,transparent);background:var(--sk-lo,#faf8fc);
  box-shadow:var(--sk-key);color:var(--sk-ink1);cursor:pointer;font:inherit;animation:insIn .45s cubic-bezier(.34,1.35,.64,1) backwards;transition:transform .26s cubic-bezier(.34,1.35,.64,1),box-shadow .2s ease;min-width:0}
#page-instrumenta .ins9-work:hover{transform:translateY(-2px);box-shadow:var(--sk-keyhi)}
#page-instrumenta .ins9-work b{font:600 15px/1.2 var(--sk-serif);overflow-wrap:anywhere}
#page-instrumenta .ins9-work small{font-size:12px;color:var(--sk-ink3)}
#page-instrumenta .ins9-pair{display:grid;grid-template-columns:1fr 1fr;gap:3px;border-radius:11px;overflow:hidden;background:var(--sk-hair2,rgba(0,0,0,.06));aspect-ratio:16/7}
#page-instrumenta .ins9-pair.one{grid-template-columns:1fr}
#page-instrumenta .ins9-pair img{width:100%;height:100%;object-fit:cover;display:block}
#page-instrumenta .ins9-wait{display:grid;place-items:center;font-size:12.5px;color:var(--sk-ink3);padding:10px;text-align:center}
#page-instrumenta .ins9-none{padding:6px 2px 4px;font-size:13px;color:var(--sk-ink3)}
#page-instrumenta .ins9-one{cursor:default}
#page-instrumenta .ins9-onehead{display:flex;align-items:center;gap:10px;flex-wrap:wrap;margin:0 0 10px}
#page-instrumenta .ins9-onehead h3{margin:0;font:600 22px/1.15 var(--sk-serif);color:var(--sk-ink1);overflow-wrap:anywhere}
#page-instrumenta .ins9-view{border-radius:14px;overflow:hidden;background:var(--sk-hair2,rgba(0,0,0,.06));margin:8px 0;min-height:120px;display:grid}
#page-instrumenta .ins9-view img{width:100%;height:auto;display:block}
#page-instrumenta .ins9-meta{margin:2px 2px 10px}
#page-instrumenta .ins9-rec{margin-top:10px}
#page-instrumenta .ins9-recl{font-size:12.5px;line-height:1.5;color:var(--sk-ink2);margin:0 0 6px}
#page-instrumenta .ins9-recl b{color:var(--sk-ink1);font-weight:650}
#page-instrumenta .ins9-recl .ins-k{margin-left:8px;vertical-align:middle}
#page-instrumenta .ins9-tpls{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:8px;margin:10px 0}
#page-instrumenta .ins9-tpl{display:flex;flex-direction:column;gap:3px;text-align:left;padding:10px 12px;border-radius:13px;border:1px solid var(--sk-hair,rgba(0,0,0,.1));background:var(--sk-hi,#fff);
  color:var(--sk-ink1);font:inherit;cursor:pointer;transition:transform .2s ease,box-shadow .2s ease}
#page-instrumenta .ins9-tpl b{font:600 14.5px/1.2 var(--sk-serif)}
#page-instrumenta .ins9-tpl small{font-size:12px;line-height:1.4;color:var(--sk-ink3)}
#page-instrumenta .ins9-tpl[aria-pressed="true"]{border-color:var(--sk-acc,#6a3fb5);box-shadow:0 0 0 2px var(--sk-ring,rgba(106,63,181,.18))}
#page-instrumenta .ins9-tpl:hover{transform:translateY(-1px)}
#page-instrumenta .ins9-q .ins9-job{padding:8px 0;border-top:1px solid var(--sk-hair2,rgba(0,0,0,.06))}
#page-instrumenta .ins9-q .ins9-job:first-of-type{border-top:0}
#page-instrumenta .ins9-job .t{display:flex;align-items:center;gap:7px;font-size:13.5px}
#page-instrumenta .ins9-job .t b{font-weight:650;overflow-wrap:anywhere}
#page-instrumenta .ins9-job .lk{color:var(--sk-acc,#6a3fb5);font-size:14px}
#page-instrumenta .ins9-job .k{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
#page-instrumenta .ins9-job .k:empty{display:none}
#page-instrumenta .ins9-bar{height:6px;border-radius:3px;background:var(--sk-hair,rgba(0,0,0,.08));overflow:hidden;margin:6px 0 4px}
#page-instrumenta .ins9-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--sk-pa,#7a50c6),var(--sk-pb,#5d37a1));transition:width .6s ease}
#page-instrumenta .ins9-job.done .ins9-bar i{opacity:.55}
#page-instrumenta .ins9-heat{cursor:default}
#page-instrumenta .ins9-lab{display:flex;align-items:center;gap:10px;margin:10px 0 6px;font-size:13px;color:var(--sk-ink2)}
#page-instrumenta .ins9-lab span{flex:1 1 auto}
#page-instrumenta .ins9-lab input[type=range]{flex:1 1 120px;accent-color:var(--sk-acc,#6a3fb5)}
#page-instrumenta .ins9-lab b{min-width:58px;text-align:right;font-size:12.5px;color:var(--sk-ink1)}
#page-instrumenta .ins9-gpu,#page-instrumenta .ins9-nt{margin-top:4px}
#page-instrumenta .ins9-room .more .ins-k,#page-instrumenta .ins9-newer .more .ins-k{margin-top:6px}
@media (prefers-reduced-motion:reduce){#page-instrumenta .ins9-work{animation:none}#page-instrumenta .ins9-bar i{transition:none}}
'''
k = s.find('#page-instrumenta .ins-panels{display:grid;')
i = s.find('</style>', k)
if k < 0 or i < 0 or s.count('#page-instrumenta .ins-panels{display:grid;') != 1:
    sys.exit("%s: Opes's styles were not found once" % p)
s = s[:i] + CSS + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("Opes 3.97 put into", p)

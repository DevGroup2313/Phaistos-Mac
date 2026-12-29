"""Phaistos 3.97: connectors everywhere, as she approved (29 December 2026, the recommendations for Opes, 2.4):
"One list of connectors in Settings ... For each connector you choose which pages may use it. For each connector you choose whether it may
only read, or may also change things. A connector that would send or change something asks you first, every time, unless you say
otherwise for that connector. Each use is noted in a short log you can read and clear."

The list in Settings, Connectors (the connections) gains, for each connector, in its sheet: where it works (Chat, Code, Build: the
pages where a model works with tools), Only read (no tool that changes anything is offered), Ask before every change (on unless she
turns it off for that connector), and its uses (which tool, where, when, and whether it reported a problem), with a key to clear them.
The tools are offered only where she said, and every use is noted, on this device only.

    python3 conn903.py <the connections, or Phaistos's page holding its own copy of the connectors>"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "function whereNow903" in s:
    sys.exit("%s: already has the connections of 3.97" % p)


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:100]))
    s = s.replace(old, new)


# where the model is working now, and whether a connector may work there
rep('''function enabledFor(chat,c){''', '''/* 3.97: where a model works with tools: Chat, Code (a conversation on a project) or Build; a connector works where she said (all, until she
   chooses), and offers only its tools that read when she said Only read */
function whereNow903(){try{var b=D.getElementById("page-build");if(b&&b.classList.contains("active"))return "build";var c=cur();if(typeof W.ccIsCode==="function"&&W.ccIsCode(c))return "code";}catch(e){}return "chat";}
function pageOk903(c){return !Array.isArray(c.pages)||c.pages.indexOf(whereNow903())>=0;}
function logUse903(c,t,ok){try{if(!Array.isArray(state.connLog))state.connLog=[];state.connLog.unshift({at:Date.now(),cid:c.id,c:String(c.name||"").slice(0,60),t:String(t.title||t.name||"").slice(0,80),pg:whereNow903(),ok:!!ok});
    if(state.connLog.length>200)state.connLog.length=200;save();}catch(e){}}
function enabledFor(chat,c){''')
rep('''function permit(c,t,args){if(t.ro||(c.allow&&c.allow[t.name]))return Promise.resolve(true);''',
    '''function permit(c,t,args){if(t.ro||c.askOff||(c.allow&&c.allow[t.name]))return Promise.resolve(true);''')
rep('''      return call(c,t.name,a).then(function(r){return {text:r.text,err:r.isError,step:{i:"⚡",t:"Used "+label+(r.isError?" · it reported a problem":""),bad:r.isError}};},
        function(e){return {text:"The connector could not answer: "+(e&&e.message||e),err:true,step:{i:"!",t:"Could not use "+label+": "+String(e&&e.message||e).slice(0,100),bad:true}};});});};}''',
    '''      return call(c,t.name,a).then(function(r){logUse903(c,t,!r.isError);return {text:r.text,err:r.isError,step:{i:"⚡",t:"Used "+label+(r.isError?" · it reported a problem":""),bad:r.isError}};},
        function(e){logUse903(c,t,false);return {text:"The connector could not answer: "+(e&&e.message||e),err:true,step:{i:"!",t:"Could not use "+label+": "+String(e&&e.message||e).slice(0,100),bad:true}};});});};}''')
rep('''return !!(cc&&tt&&!tt.off&&enabledFor(cur(),cc));}});});});''',
    '''return !!(cc&&tt&&!tt.off&&enabledFor(cur(),cc)&&pageOk903(cc)&&(!cc.ro||tt.ro));}});});});''')

# its sheet: where it works, Only read, Ask before every change, and its uses
rep('''    +'<ul class="cn-tools" id="cnTools"></ul><div class="cn-say" id="cnSay" role="status"></div>\'''',
    '''    +'<ul class="cn-tools" id="cnTools"></ul><div class="cn-say" id="cnSay" role="status"></div><div class="cn-903" id="cn903"></div>\'''')
rep('''  var tl=s.querySelector("#cnTools"),say=s.querySelector("#cnSay");toolsList(c,tl,true);''',
    '''  var tl=s.querySelector("#cnTools"),say=s.querySelector("#cnSay");toolsList(c,tl,true);more903(c,s.querySelector("#cn903"));''')
rep('''function sw(on,label,fn){''',
    '''/* 3.97: in its sheet, where it works, whether it may change things, whether it asks first, and its uses */
function more903(c,box){if(!box)return;box.innerHTML="";var P=[["chat","Chat"],["code","Code"],["build","Build"]];
  box.appendChild(mk("h4",null,"Where it works"));var row=mk("div","cn-pages");
  P.forEach(function(x){var on=!Array.isArray(c.pages)||c.pages.indexOf(x[0])>=0,b=mk("button","cn-chip",x[1]);b.type="button";b.setAttribute("aria-pressed",String(on));
    b.onclick=function(){var cur0=Array.isArray(c.pages)?c.pages.slice():P.map(function(y){return y[0];}),k=cur0.indexOf(x[0]);if(k>=0)cur0.splice(k,1);else cur0.push(x[0]);
      c.pages=cur0.length===P.length?null:cur0;save();register();more903(c,box);paintAll();};row.appendChild(b);});box.appendChild(row);
  function line(label,note,on,fn){var r=mk("div","cn-opt"),t=mk("div","cn-t");t.appendChild(mk("b",null,label));t.appendChild(mk("span",null,note));r.appendChild(t);r.appendChild(sw(on,label,function(b){fn();save();register();more903(c,box);paintAll();}));box.appendChild(r);}
  line("Only read","On: only its tools that read are offered, none that change anything.",!!c.ro,function(){c.ro=!c.ro;});
  line("Ask before every change","On: each tool that changes something asks you first, every time. Off: it does not ask, on this connector only.",!c.askOff,function(){c.askOff=!c.askOff;});
  var L=(Array.isArray(state.connLog)?state.connLog:[]).filter(function(x){return x.cid===c.id;}).slice(0,20);
  box.appendChild(mk("h4",null,"Its uses"));
  if(!L.length)box.appendChild(mk("p","cn-none","Not used yet. Each use is noted here, on this device only."));
  else{var ul=mk("ul","cn-log");L.forEach(function(x){var li=mk("li",x.ok?"":"bad");var d=new Date(x.at);li.appendChild(mk("b",null,x.t));
      [({chat:"Chat",code:"Code",build:"Build"}[x.pg]||x.pg),d.getDate()+" "+["January","February","March","April","May","June","July","August","September","October","November","December"][d.getMonth()],("0"+d.getHours()).slice(-2)+":"+("0"+d.getMinutes()).slice(-2)].concat(x.ok?[]:["it reported a problem"]).forEach(function(w){
        li.appendChild(D.createTextNode(" · "));li.appendChild(mk("span",null,w));});ul.appendChild(li);});box.appendChild(ul);
    var cl=mk("button","btn ghost small","Clear its uses");cl.type="button";cl.onclick=function(){state.connLog=(state.connLog||[]).filter(function(x){return x.cid!==c.id;});save();more903(c,box);};box.appendChild(cl);}}
function sw(on,label,fn){''')
# the line under each connector in Settings says where it works and whether it only reads
rep('''t.appendChild(mk("span",c.ok?"":"bad",c.ok?(host(c.url)+" · "+n+" tool"+(n===1?"":"s")+" ("+ro+" only read)"):(host(c.url)+" · not connected: "+(c.err||"not tested"))));row.appendChild(t);''',
    '''t.appendChild(mk("span",c.ok?"":"bad",c.ok?(host(c.url)+" · "+n+" tool"+(n===1?"":"s")+" ("+ro+" only read)"):(host(c.url)+" · not connected: "+(c.err||"not tested"))));
    if(c.ok&&c.ro)t.appendChild(mk("span",null,"It only reads."));
    if(c.ok&&Array.isArray(c.pages)){var pg=mk("span","cn-pg");if(!c.pages.length)pg.textContent="It works on no page now.";else{pg.appendChild(D.createTextNode("It works only in "));
      c.pages.forEach(function(x,i){if(i)pg.appendChild(D.createTextNode(i===c.pages.length-1?" and ":", "));pg.appendChild(mk("b",null,{chat:"Chat",code:"Code",build:"Build"}[x]||x));});pg.appendChild(D.createTextNode("."));}t.appendChild(pg);}
    row.appendChild(t);''')

CSS = '''/* 3.97: where a connector works, whether it may change things, whether it asks first, and its uses (the app's own colours, Day and Night) */
.cn-sheet .cn-903 h4{margin:14px 0 6px;font-size:13px;color:var(--ink-1)}
.cn-sheet .cn-pages{display:flex;flex-wrap:wrap;gap:6px}
.cn-sheet .cn-chip{font:600 12.5px/1 var(--sans);padding:7px 12px;border-radius:999px;border:1px solid var(--hairline,rgba(34,26,46,.14));background:transparent;color:var(--ink-2);cursor:pointer}
.cn-sheet .cn-chip[aria-pressed="true"]{background:var(--accent,#6a3fb5);border-color:transparent;color:#fff}
body[data-theme="night"] .cn-sheet .cn-chip[aria-pressed="true"]{color:#1b1426}
.cn-sheet .cn-opt{display:flex;align-items:center;gap:12px;padding:8px 0;border-bottom:.5px solid var(--hairline,rgba(34,26,46,.12))}
.cn-sheet .cn-opt .cn-t{flex:1 1 auto;min-width:0}
.cn-sheet .cn-opt .cn-t b{display:block;color:var(--ink-1);font-weight:650;font-size:13.5px}
.cn-sheet .cn-opt .cn-t span{display:block;font-size:12.5px;line-height:1.45;color:var(--ink-3)}
.cn-sheet .cn-log{list-style:none;margin:6px 0 8px;padding:0;display:flex;flex-direction:column;gap:4px;max-height:200px;overflow:auto;font-size:12.5px;color:var(--ink-2)}
.cn-sheet .cn-log li b{color:var(--ink-1);font-weight:600}
.cn-sheet .cn-log li.bad{color:#9a5a12}body[data-theme="night"] .cn-sheet .cn-log li.bad{color:#f0b070}
'''
k = s.find('#cnCard .cn-row{')
i = s.find('</style>', k)
if k < 0 or i < 0 or s.count('#cnCard .cn-row{') != 1:
    sys.exit("%s: the connectors' styles were not found once" % p)
s = s[:i] + CSS + s[i:]
open(p, "w", encoding="utf-8").write(s)
print("connections of 3.97 put into", p)

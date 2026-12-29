/* ================= 3.97: OPES, FURTHER (the computer's side: opes_app397.py, in phaistos_app.py) =================
   Her approval (29 December 2026) of the recommendations for Opes: "I approve of all of your recommendations, please build them all into
   both Ingenium and Phaistos and really push both apps and expand and enhance them both further". So:
   - the Add-ons, a fifth group of the shelf: Blender's own add-ons from extensions.blender.org, each added to the Blender kept here (never
     to a Blender she installed), with its maker, version, licence and size; the add-ons she has are noted, so a Blender got again gets
     them back;
   - the queue, in At work: one render at a time, the others waiting their turn, each with Pause (Hold before it begins), Carry on and
     Stop; the heat guard (how many processor cores Blender may use, and the graphics chip) and the quiet hours (at once, at night, or on
     mains power); a note in the app's own look when a render is done;
   - Made in Opes, a panel the width of the page: every work with its Day and Night pictures side by side; its record (what made it, with
     what, and under which licence); its scene opened in Blender, the full picture asked for, a copy saved where she chooses; and three
     ways to begin one: a page head by Day and by Night, a view all round, a picture for a phone;
   - on Blender's own card, the room each part takes (and one key that clears what can be made again), and the newer versions its makers
     list, read only when she presses.
   Every part wears the page's own cards, chips and keys (the kit's colours, --sk-*), so each has the page's Day look and its Night look. */
var X9={a:null,q:null,w:null,open:null,look:"day",iv:0,last:{},pick:null,newer:null,disk:null,wbusy:{}};
function has9(){var a=api();return !!(a&&typeof a.tools_scene==="function");}
function esc9(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
var MON9=["January","February","March","April","May","June","July","August","September","October","November","December"];
function day9(ms){var d=new Date(+ms||Date.now());return d.getDate()+" "+MON9[d.getMonth()]+" "+d.getFullYear();}
function mac9(){var p=APP.state&&APP.state.platform||"";return p?p.indexOf("mac")===0:/Mac/.test(navigator.platform||"");}
function refresh9(all){if(!has9())return Promise.resolve(null);
  return Promise.all([call("tools_addons"),call("tools_queue"),call("tools_works")]).then(function(r){
    if(r[0]&&r[0].ok)X9.a=r[0];if(r[1]&&r[1].ok){X9.q=r[1];X9.last=lastOf(r[1]);}if(r[2]&&r[2].ok)X9.w=r[2].works||[];
    if(built){if(all!==false){var t=byId(S.sel);if(S.tab==="addon")shelf();if(t&&t.kind==="addon")detail();}paintQ();gallery();}
    watchQ();return r;});}
function lastOf(q){var o={};(q.jobs||[]).forEach(function(j){o[j.id]=j.state;});return o;}
/* ---- the add-ons ---- */
function ad9(t){return X9.a&&X9.a.addons&&X9.a.addons[t.id]||null;}
function addOn9(t){var a=ad9(t);return !!(a&&a.kept);}
function addonSub9(t){if(t.later)return "Comes later";if(!has9())return "With the computer app";var a=ad9(t),b=X9.a&&X9.a.blender||{};
  if(APP.busy["addon:"+t.id])return "Coming…";if(a&&a.kept)return "On in Blender "+(b.version||"");if(!b.kept)return "Needs Blender first";if(a&&!a.fits)return "Needs Blender "+a.min;return "Not here yet";}
function addonDetail9(t,box){var a=ad9(t),bl=X9.a&&X9.a.blender||{},p=phx();
  var ch=mk("div","ins-chips");
  [[a?a.size:"Its size is read when it is offered","The size its makers publish, read before anything is fetched."],[t.lic+" licence","Free and open: its licence is read and kept with it."],
   ["From "+t.src,t.later?t.later:"It comes only from "+t.src+", Blender's own platform; any other address is refused."],["Made by "+(a?a.maker:t.maker),"Its makers, as Blender's platform names them."]].forEach(function(c){
    var b=mk("button","ins-chip","");b.type="button";b.textContent=c[0];b.onclick=function(){toast(c[1]);};ch.appendChild(b);});box.appendChild(ch);
  var st=mk("div","ins-card",'<h4><span class="ico">'+I.cube+'</span>In the Blender kept here</h4><div class="line"></div>');st.id="insPcs";
  st.querySelector(".line").textContent=t.later?t.later:!has9()?(api()?"Add-ons come to this computer app in a coming build.":p?"Add-ons are added on your Mac or PC, in the Phaistos app.":"Add-ons are added on your Mac or PC, in the Ingenium app.")
    :a&&a.kept?"On in Blender "+(bl.version||"")+" kept by Opes, in its own settings. A Blender you installed yourself is never touched."
    :!bl.kept?"Blender is needed first: get it, then this.":a&&!a.fits?(a.why||"It needs a newer Blender."):"Not added yet. It is added to the Blender kept by Opes, in its own settings.";
  st.onclick=function(){pulse(st);};box.appendChild(st);
  if(t.where){var wh=mk("div","ins-card",'<h4><span class="ico">'+I.render+'</span>Where to find it</h4><div class="line"></div>');wh.querySelector(".line").textContent=t.where;wh.onclick=function(){pulse(wh);};box.appendChild(wh);}
  var acts=mk("div","ins-acts");acts.id="insActs";
  function key(txt,pri,fn,dis){var b=mk("button","ins-k"+(pri?" pri":""),"");b.textContent=txt;b.type="button";b.onclick=fn;if(dis)b.disabled=true;acts.appendChild(b);return b;}
  var busy=APP.busy["addon:"+t.id];
  if(t.later||!has9()){key("Get it",true,function(){toast(t.later||(api()?"Add-ons come to this computer app in a coming build.":p?"Open Phaistos on your Mac or PC to add it.":"Open Ingenium on your Mac or PC to add it."));});}
  else if(!bl.kept){key("Get Blender first",true,function(){S.tab="prog";S.sel="blender";shelf();detail();pulse($("insTool"));});}
  else if(a&&!a.fits){key("Needs Blender "+a.min,true,function(){},true);}
  else if(a&&a.kept){key("Open Blender",true,function(){call("tools_open",bl.tid||"blender").then(function(r){toast(r&&r.ok?"Blender opens, with "+t.name+" on.":"It could not be opened"+(r&&r.why?": "+r.why:"."));});});
    key("Remove",false,function(){if(!confirm("Remove "+t.name+" from the Blender kept here?"))return;call("tools_addon_remove",t.id,bl.tid).then(function(r){refresh9();toast(r&&r.ok?t.name+" was removed.":"It was not removed"+(r&&r.why?": "+r.why:"."));});});}
  else{key(busy?"Getting it…":"Get it",true,function(){getAddon9(t);},!!busy);if(busy)key("Stop",false,function(){call("tools_cancel","addon:"+t.id);});}
  box.appendChild(acts);
  var back=X9.a&&X9.a.wanted?X9.a.wanted.filter(function(id){var x=X9.a.addons[id];return x&&!x.kept;}):[];
  if(back.length&&bl.kept){var bk=mk("div","ins-card",'<h4><span class="ico">'+I.get+'</span>Your add-ons, again</h4><div class="line"></div>');bk.querySelector(".line").textContent=back.length+" of your add-ons are not in this Blender. Press to get them back.";
    bk.onclick=function(){call("tools_addons_back",bl.tid).then(function(r){(r&&r.started||[]).forEach(function(id){var x=byId(id);if(x)watchAddon9(x);});toast(r&&r.ok?"Your add-ons are being got again.":"They could not be got"+(r&&r.why?": "+r.why:"."));});};box.appendChild(bk);}}
function getAddon9(t,opts){var bl=X9.a&&X9.a.blender||{};if(APP.busy["addon:"+t.id])return;APP.busy["addon:"+t.id]={pct:0};detail();shelf();toast("Getting "+t.name+" from "+t.src+"…");
  call("tools_addon_get",t.id,bl.tid,opts||null).then(function(r){if(!r||!r.ok){delete APP.busy["addon:"+t.id];detail();shelf();toast("It could not be got"+(r&&r.why?": "+r.why:"."));return;}watchAddon9(t);});}
function watchAddon9(t){var k="addon:"+t.id,b=APP.busy[k]=APP.busy[k]||{pct:0};if(b.iv)return;
  b.iv=(window.IngGate?IngGate.every:setInterval)(function(){call("tools_progress",k).then(function(p){if(!p)return;b.pct=p.pct||0;var c=S.sel===t.id&&D.querySelector("#insPcs .line");
      if(c&&!p.done)c.textContent=(p.stage||"")+" · "+(p.pct||0)+"%";
      if(p.done){clearInterval(b.iv);delete APP.busy[k];refresh9().then(function(){toast(p.ok?t.name+" is on in Blender, checked against its makers' fingerprint."
        :p.why==="stopped"?t.name+" was stopped; Get it carries on from where it stopped.":"It was not added: "+(p.why||"the fingerprint did not match"));});}});},700);}
/* ---- the queue, in At work ---- */
function watchQ(){var q=X9.q;if(!q||!q.busy){if(X9.iv){clearInterval(X9.iv);X9.iv=0;}return;}if(X9.iv)return;
  X9.iv=(window.IngGate?IngGate.every:setInterval)(function(){call("tools_queue").then(function(n){if(!n||!n.ok)return;var before=X9.last;X9.q=n;X9.last=lastOf(n);
      (n.jobs||[]).forEach(function(j){if(before[j.id]&&before[j.id]!==j.state){if(j.state==="done")finished9(j);else if(j.state==="failed")toast("Blender could not draw "+j.title+": "+(j.why||"it stopped."));}});
      paintQ();if(!n.busy){clearInterval(X9.iv);X9.iv=0;}});},1500);}
function finished9(j){toast((j.look==="night"?"Made by Night: ":"Made by Day: ")+j.title+". It is in Made in Opes.");
  call("tools_works").then(function(r){if(r&&r.ok){X9.w=r.works||[];gallery();if(X9.open&&X9.open.work&&X9.open.work.id===j.work)openWork9(j.work,true);}});}
function jobLine9(j){var lk=j.look==="night"?"By Night":"By Day",q=j.quality==="final"?"the full picture":"a quick look";
  if(j.state==="working")return lk+", "+q+": "+(j.line||"at work");
  if(j.state==="waiting")return lk+", "+q+": "+(j.ahead?(j.ahead===1?"one render ahead of it":j.ahead+" renders ahead of it"):(j.line||"Waiting its turn"));
  if(j.state==="held")return lk+", "+q+": held, it waits until you carry it on";
  if(j.state==="paused")return lk+", "+q+": paused, the computer is resting from it";
  if(j.state==="done")return lk+", "+q+": done";
  if(j.state==="failed")return lk+", "+q+": not drawn ("+(j.why||"it stopped")+")";
  return lk+", "+q+": stopped";}
function act9(fn,id){call(fn,id).then(function(r){if(!r||!r.ok)toast("It could not be done"+(r&&r.why?": "+r.why:"."));call("tools_queue").then(function(n){if(n&&n.ok){X9.q=n;paintQ();watchQ();}});});}
function queueCards9(f){if(!has9())return;var c=mk("div","ins-card ins9-q","");c.id="ins9Q";c.style.cursor="default";f.appendChild(c);paintQ();f.appendChild(heat9());}
function paintQ(){var c=$("ins9Q");if(!c)return;var L=X9.q&&X9.q.jobs||[],act=L.filter(function(j){return /^(waiting|working|paused|held)$/.test(j.state);}),
    fin=L.filter(function(j){return !/^(waiting|working|paused|held)$/.test(j.state);}).slice(-3).reverse();
  c.innerHTML='<h4><span class="ico">'+I.render+'</span>The queue</h4>';
  if(!act.length)c.appendChild(mk("div","line",fin.length?"Nothing waiting. The last renders are below.":"Nothing waiting. A scene from Chat or from Made in Opes waits here for its turn, one at a time."));
  act.concat(fin).forEach(function(j){var row=mk("div","ins9-job"+(j.state==="working"?" on":j.state==="done"?" done":""),""),pc=j.N?Math.round(100*j.n/j.N):j.state==="done"?100:0;
    row.innerHTML='<div class="t"><span class="lk" aria-hidden="true">'+(j.look==="night"?"☾":"☀")+'</span><b></b></div><div class="ins9-bar"><i></i></div><div class="line"></div><div class="k"></div>';
    row.querySelector("b").textContent=j.title;row.querySelector(".ins9-bar i").style.width=pc+"%";row.querySelector(".line").textContent=jobLine9(j);
    var k=row.querySelector(".k");function key(txt,fn){var b=mk("button","ins-k sm","");b.textContent=txt;b.type="button";b.onclick=function(e){e.stopPropagation();fn();};k.appendChild(b);}
    if(j.state==="working")key("Pause",function(){act9("tools_queue_pause",j.id);});
    if(j.state==="waiting")key("Hold",function(){act9("tools_queue_pause",j.id);});
    if(j.state==="paused"||j.state==="held")key("Carry on",function(){act9("tools_queue_resume",j.id);});
    if(/^(waiting|working|paused|held)$/.test(j.state))key("Stop",function(){act9("tools_queue_stop",j.id);});
    if(j.state==="done")key("See it",function(){openWork9(j.work);pulse($("ins9Made"));});
    c.appendChild(row);});}
function set9(ch){call("tools_settings",ch).then(function(s){if(s&&s.ok&&X9.q){X9.q.settings=s;}var h=$("ins9Heat");if(h&&h.parentNode){var n=heat9();h.parentNode.replaceChild(n,h);}});}
function heat9(){var st=X9.q&&X9.q.settings||{cores:0,coresMax:4,gpu:false,when:"now",night:[22,7]};
  var c=mk("div","ins-card ins9-heat","");c.id="ins9Heat";c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.sun+'</span>The heat guard</h4><div class="line">How hard Blender may work, and when.</div>'+
    '<div class="ins9-lab"><span>Processor cores</span><input type="range" min="0" step="1" aria-label="Processor cores"><b></b></div>'+
    '<div class="ins9-lab"><span>The graphics chip</span><button class="ins-sw" role="switch" type="button" aria-label="The graphics chip"></button></div>'+
    '<div class="line ins9-gpu"></div><div class="ins9-lab"><span>A new render begins</span></div><div class="ins-seg ins9-when"></div><div class="line ins9-nt"></div>';
  var rg=c.querySelector("input"),bv=c.querySelector(".ins9-lab b");rg.max=String(st.coresMax);rg.value=String(st.cores||0);
  function lab(){var v=+rg.value;bv.textContent=v?v+" of "+st.coresMax:"All "+st.coresMax;}
  rg.oninput=lab;rg.onchange=function(){set9({cores:+rg.value});};lab();
  var sw=c.querySelector(".ins-sw");sw.setAttribute("aria-checked",st.gpu?"true":"false");sw.onclick=function(){set9({gpu:!st.gpu});};
  c.querySelector(".ins9-gpu").textContent=st.gpu?"Cycles draws with the graphics chip where it can (Metal on a Mac with Apple silicon); where it cannot, the processor draws.":"The processor draws. The graphics chip is often quicker, and warmer.";
  var sg=c.querySelector(".ins9-when");[["now","At once"],["night","At night"],["plugged","On mains power"]].forEach(function(x){var b=mk("button","","");b.textContent=x[1];b.type="button";b.setAttribute("aria-pressed",st.when===x[0]?"true":"false");
    b.onclick=function(){set9({when:x[0]});};sg.appendChild(b);});
  var a=st.night||[22,7];c.querySelector(".ins9-nt").textContent=st.when==="night"?"A new render waits for the night, from "+a[0]+":00 to "+a[1]+":00.":st.when==="plugged"?"A new render waits until the computer is on mains power.":"A new render begins as soon as its turn comes.";
  return c;}
/* ---- Made in Opes ---- */
var TPL9=[
  {id:"temple",name:"A temple by the water",what:"Marble columns and a terracotta roof on a green rise, a golden sphere, trees and stones."},
  {id:"observatory",name:"An observatory on a hill",what:"A white dome with its telescope on a hill, a path of stones, the stars over it by Night."},
  {id:"garden",name:"A garden of columns",what:"Two rows of columns and an arch among trees, on stone, with lanterns that shine by Night."},
  {id:"hills",name:"Hills under the sky",what:"Rolling hills, a few trees and rocks, the open sky: a calm ground for any page."}];
function rec9(tpl,size){var R={title:"",size:size,ground:{kind:"hills"},sky:{kind:"sky",sun:{height:30,turn:130}},objects:[],lights:[],camera:{at:[0,-16,4.5],aim:[0,5,2.4],lens:32}};
  var O=R.objects;function o(x){O.push(x);}
  if(tpl==="temple"){R.title="A temple by the water";o({shape:"cube",at:[0,6,0.3],size:[9,5,0.6],material:"marble"});[-3.6,-1.2,1.2,3.6].forEach(function(x){o({shape:"column",at:[x,4.4,0.6],size:[1,1,4.2]});});
    o({shape:"cube",at:[0,6,5.1],size:[9.4,5.4,0.6],material:"marble"});o({shape:"pyramid",at:[0,6,6.0],size:[9.4,5.4,1.2],material:"terracotta"});o({shape:"sphere",at:[0,1.5,1.2],size:1.4,material:"gold"});
    o({shape:"tree",at:[7.5,9,0],size:[1,1,6]});o({shape:"tree",at:[10,12,0],size:[1,1,7.5]});o({shape:"tree",at:[-11,13,0],size:[1,1,6.5]});o({shape:"rock",at:[5,0,0.2],size:[1.6,1.2,0.9]});
    o({shape:"cube",at:[2.2,4.4,1.0],size:[0.4,0.4,0.4],material:{preset:"light",glowColor:"#ffcf7a",glow:6}});R.lights.push({kind:"point",at:[2.2,3.2,1.6],power:180,color:"#ffc37a"});}
  else if(tpl==="observatory"){R.title="An observatory on a hill";o({shape:"cylinder",at:[0,8,1.6],size:[6,6,3.2],material:"porcelain"});o({shape:"sphere",at:[0,8,3.2],size:[6,6,6],material:"silver"});
    o({shape:"cylinder",at:[0.6,7.2,5.6],size:[0.5,0.5,3.4],turn:[38,0,20],material:"bronze"});o({shape:"cube",at:[0,4.9,1.1],size:[1.4,0.3,2.2],material:{preset:"light",glowColor:"#ffd59a",glow:4}});
    [-3,-1.5,0,1.5,3].forEach(function(x,i){o({shape:"rock",at:[x*0.5,1-i*0.2,0.05],size:[0.9,0.7,0.25],material:"stone"});});o({shape:"tree",at:[-8,12,0],size:[1,1,6]});o({shape:"tree",at:[9,14,0],size:[1,1,7]});
    R.camera={at:[3,-14,3.5],aim:[0,8,3.4],lens:30};}
  else if(tpl==="garden"){R.title="A garden of columns";R.ground={kind:"stone"};[-6,-3,0,3,6].forEach(function(y){o({shape:"column",at:[-3.2,y+6,0],size:[1,1,3.6]});o({shape:"column",at:[3.2,y+6,0],size:[1,1,3.6]});});
    o({shape:"arch",at:[0,15,0],size:[4,0.8,5.2],material:"marble"});o({shape:"tree",at:[-8,9,0],size:[1,1,6]});o({shape:"tree",at:[8,12,0],size:[1,1,6.5]});o({shape:"tree",at:[-7,18,0],size:[1,1,7]});
    [-3.2,3.2].forEach(function(x){o({shape:"sphere",at:[x,1.2,0.35],size:0.5,material:{preset:"light",glowColor:"#ffcc80",glow:7}});});R.camera={at:[0,-10,2.6],aim:[0,12,2.2],lens:28};}
  else{R.title="Hills under the sky";o({shape:"tree",at:[-6,10,0],size:[1,1,6]});o({shape:"tree",at:[-9,14,0],size:[1,1,7]});o({shape:"tree",at:[7,16,0],size:[1,1,6.5]});o({shape:"rock",at:[3,4,0.2],size:[1.8,1.3,1]});o({shape:"rock",at:[-2,6,0.1],size:[1,0.8,0.6]});
    R.camera={at:[0,-12,3],aim:[0,12,2],lens:30};}
  if(size==="ring"){R.camera={at:[0,0,1.7],aim:[0,10,1.7],lens:30};}
  if(size==="phone"){R.camera.lens=26;}
  return R;}
var SIZE9={head:"A page head, by Day and by Night",ring:"A view all round, by Day and by Night",phone:"A picture for a phone, by Day and by Night"};
function gallery(){var g=$("ins9Gal"),s=$("ins9Start");if(!g||!s)return;s.innerHTML="";g.innerHTML="";
  if(!has9()){g.appendChild(mk("div","line ins9-none",api()?"Made in Opes comes to this computer app in a coming build.":phx()?"Made in Opes keeps what Blender makes for you on your Mac or PC, in the Phaistos app.":"Made in Opes keeps what Blender makes for you on your Mac or PC, in the Ingenium app."));return;}
  ["head","ring","phone"].forEach(function(k){var b=mk("button","ins-k"+(k==="head"?" pri":""),"");b.type="button";b.textContent=SIZE9[k];b.onclick=function(){X9.pick={size:k,tpl:X9.pick&&X9.pick.tpl||"temple"};X9.open=null;gallery();pulse($("ins9Made"));};s.appendChild(b);});
  var ask=mk("button","ins-k","");ask.type="button";ask.textContent="Ask Chat to make one";ask.onclick=function(){var t="Make a 3D picture with Opes and Blender, by Day and by Night:";try{if(W.IngLang&&W.IngLang.t)t=W.IngLang.t(t);}catch(e){}chatAsk9(t+" ");};s.appendChild(ask);
  if(X9.pick)return pickCard9(g);
  if(X9.open)return workCard9(g);
  var L=X9.w;
  if(L===null){g.appendChild(mk("div","line ins9-none","Reading your works…"));return;}
  if(!L.length){g.appendChild(mk("div","line ins9-none","Nothing made yet. Choose one of the three above, or ask Chat: Blender draws it on this computer, by Day and by Night, and it is kept here."));return;}
  var grid=mk("div","ins9-grid","");L.forEach(function(w,i){var t=mk("button","ins9-work","");t.type="button";t.style.animationDelay=(Math.min(i,12)*0.03)+"s";
    var pair=mk("div","ins9-pair"+((w.thumbs&&w.thumbs.day&&w.thumbs.night)?"":" one"),"");
    ["day","night"].forEach(function(lk){if(!w.thumbs||!w.thumbs[lk])return;var im=D.createElement("img");im.alt=lk==="day"?"By Day":"By Night";im.src=w.thumbs[lk];im.loading="lazy";pair.appendChild(im);});
    if(!pair.children.length)pair.appendChild(mk("span","ins9-wait",w.busy?"Blender is drawing it…":"No picture yet"));
    t.appendChild(pair);var nm=mk("b","","");nm.textContent=w.title||"A scene";t.appendChild(nm);var sm=mk("small","","");sm.textContent=day9(w.at)+(w.src==="chat"?" · from Chat":w.src&&w.src.indexOf("page")===0?" · from a page":" · from Opes")+(w.busy?" · being drawn":"");t.appendChild(sm);
    t.onclick=function(){openWork9(w.id);};grid.appendChild(t);});g.appendChild(grid);}
function pickCard9(g){var P=X9.pick,st=X9.q&&X9.q.settings||{when:"now"};var c=mk("div","ins-card ins9-pick","");c.style.cursor="default";
  c.innerHTML='<h4><span class="ico">'+I.render+'</span></h4><div class="line"></div><div class="ins9-tpls"></div><div class="ins9-lab"><span>It begins</span></div><div class="ins-seg ins9-when"></div><div class="ins-acts"></div>';
  c.querySelector("h4").appendChild(D.createTextNode(SIZE9[P.size]));
  c.querySelector(".line").textContent=P.size==="ring"?"Blender draws the whole view around one place, as a picture all round (a panorama), first as a quick look, by Day and by Night.":P.size==="phone"?"Blender draws it upright, the shape of a phone's screen, first as a quick look, by Day and by Night.":"Blender draws it wide, the shape of a page's head, first as a quick look, by Day and by Night.";
  var tp=c.querySelector(".ins9-tpls");TPL9.forEach(function(t){var b=mk("button","ins9-tpl","");b.type="button";b.setAttribute("aria-pressed",P.tpl===t.id?"true":"false");
    var bb=mk("b","","");bb.textContent=t.name;var sm=mk("small","","");sm.textContent=t.what;b.appendChild(bb);b.appendChild(sm);b.onclick=function(){P.tpl=t.id;gallery();};tp.appendChild(b);});
  var when=P.when||st.when||"now",sg=c.querySelector(".ins9-when");[["now","At once"],["night","At night"],["plugged","On mains power"]].forEach(function(x){var b=mk("button","","");b.textContent=x[1];b.type="button";b.setAttribute("aria-pressed",when===x[0]?"true":"false");b.onclick=function(){P.when=x[0];gallery();};sg.appendChild(b);});
  var acts=c.querySelector(".ins-acts");var go=mk("button","ins-k pri","");go.type="button";go.innerHTML=I.render+" ";go.appendChild(D.createTextNode("Make it"));
  go.onclick=function(){var r=rec9(P.tpl,P.size);go.disabled=true;call("tools_scene",r,{look:"both",quality:"look",when:when,src:"opes",title:r.title}).then(function(x){go.disabled=false;
      if(!x||!x.ok){toast("It could not begin"+(x&&x.why?": "+x.why:"."));if(x&&x.need==="blender"){S.tab="prog";S.sel="blender";shelf();detail();pulse($("insTool"));}return;}
      X9.pick=null;toast(when==="now"?"Blender draws it now, by Day and then by Night. It waits its turn in the queue.":"It waits in the queue for its hour.");refresh9(false);});};acts.appendChild(go);
  var cx=mk("button","ins-k","");cx.type="button";cx.textContent="Not now";cx.onclick=function(){X9.pick=null;gallery();};acts.appendChild(cx);
  g.appendChild(c);}
function openWork9(id,quiet){call("tools_work",id).then(function(r){if(!r||!r.ok){if(!quiet)toast("That work is not here"+(r&&r.why?": "+r.why:"."));return;}X9.open=r;X9.pick=null;
  if(!r.views[X9.look])X9.look=r.views.day?"day":"night";gallery();if(!quiet)pulse($("ins9Made"));});}
function workCard9(g){var r=X9.open,w=r.work||{},v=r.views||{},lk=v[X9.look]?X9.look:(v.day?"day":"night"),c=mk("div","ins-card ins9-one","");c.style.cursor="default";
  c.innerHTML='<div class="ins9-onehead"><button class="ins-k sm ins9-back" type="button"></button><h3></h3></div><div class="ins-seg ins9-looks"></div><div class="ins9-view"></div><div class="line ins9-meta"></div><div class="ins-acts"></div><div class="ins9-rec"></div>';
  c.querySelector(".ins9-back").textContent="‹ All your works";c.querySelector(".ins9-back").onclick=function(){X9.open=null;gallery();};
  c.querySelector("h3").textContent=w.title||"A scene";
  var sg=c.querySelector(".ins9-looks");[["day","By Day"],["night","By Night"]].forEach(function(x){var b=mk("button","","");b.textContent=x[1];b.type="button";b.setAttribute("aria-pressed",lk===x[0]?"true":"false");if(!v[x[0]])b.disabled=true;b.onclick=function(){X9.look=x[0];gallery();};sg.appendChild(b);});
  var vw=c.querySelector(".ins9-view");if(v[lk]){var im=D.createElement("img");im.alt=w.title||"";im.src=v[lk].src;vw.appendChild(im);}else vw.appendChild(mk("span","ins9-wait",r.busy?"Blender is drawing it…":"No picture yet"));
  c.querySelector(".ins9-meta").textContent="Made "+day9(w.at)+(w.src==="chat"?" from Chat":w.src&&w.src.indexOf("page")===0?" from a page":" in Opes")+(v[lk]?(v[lk].q==="final"?" · the full picture":" · a quick look"):"")+(r.busy?" · being drawn":"");
  var acts=c.querySelector(".ins-acts");function key(txt,pri,fn,dis){var b=mk("button","ins-k"+(pri?" pri":""),"");b.textContent=txt;b.type="button";b.onclick=fn;if(dis)b.disabled=true;acts.appendChild(b);return b;}
  key("Open in Blender",true,function(){call("tools_work_open",w.id,lk).then(function(x){toast(x&&x.ok?"Blender opens its scene.":"It could not be opened"+(x&&x.why?": "+x.why:"."));});});
  var finals=w.pictures&&(w.pictures.day_final||w.pictures.night_final);
  if(!finals)key("The full picture",false,function(){call("tools_work_larger",w.id).then(function(x){toast(x&&x.ok?"The full picture waits its turn in the queue.":"It could not begin"+(x&&x.why?": "+x.why:"."));refresh9(false);});},r.busy);
  key("Save a copy",false,function(){call("tools_work_save",w.id,lk+"_"+(v[lk]?v[lk].q:"look")).then(function(x){if(x&&x.ok)toast("Saved: "+x.where);else if(!(x&&x.why==="cancelled"))toast("It was not saved"+(x&&x.why?": "+x.why:"."));});},!v[lk]);
  key(mac9()?"Show in the Finder":"Show in the Explorer",false,function(){call("tools_work_show",w.id);});
  key("Remove",false,function(){if(!confirm("Remove “"+(w.title||"this work")+"” with its pictures and scenes?"))return;call("tools_work_remove",w.id).then(function(x){if(x&&x.ok){X9.open=null;toast("Removed.");refresh9(false);}else toast("It was not removed"+(x&&x.why?": "+x.why:"."));});},r.busy);
  var rc=c.querySelector(".ins9-rec");var rr=mk("div","ins-card open","");rr.innerHTML='<h4><span class="ins-tick on">'+I.check+'</span>Its record</h4><div class="more"></div>';var mo=rr.querySelector(".more");
  (w.made_with||[]).forEach(function(m){var p=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=m.what+(m.version?" "+m.version:"");p.appendChild(b);p.appendChild(D.createTextNode(" "));var s=mk("span","","");s.textContent=m.what==="Blender"?"Free software (GPL): what you make with it is yours.":"It built the scene from its recipe: no code of the model ran.";p.appendChild(s);mo.appendChild(p);});
  var PN={day_look:"By Day, a quick look",day_final:"By Day, the full picture",night_look:"By Night, a quick look",night_final:"By Night, the full picture"};
  Object.keys(PN).forEach(function(k){var pi=w.pictures&&w.pictures[k];if(!pi)return;var p=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=PN[k];p.appendChild(b);p.appendChild(D.createTextNode(" "));
    var s=mk("span","","");s.textContent=(pi.size?pi.size[0]+" × "+pi.size[1]+" points":"")+(pi.samples?", "+pi.samples+" samples":"")+(pi.device?(pi.device==="CPU"?", drawn by the processor":", drawn by the graphics chip"):"")+(pi.seconds?" in "+Math.round(pi.seconds)+" seconds":"");p.appendChild(s);mo.appendChild(p);});
  var fr=mk("div","ins9-recl","");var fb=mk("b","","");fb.textContent=w.free===false?"Credits are needed":"Free for any use";fr.appendChild(fb);fr.appendChild(D.createTextNode(" "));var fs=mk("span","","");fs.textContent=w.free===false?"Some of its parts ask that their makers be named.":"It is made only of Opes's own shapes and materials, with nothing from a library.";fr.appendChild(fs);mo.appendChild(fr);
  var recipe=r.recipe||{},n=(recipe.objects||[]).length,nl=(recipe.lights||[]).length;var rp=mk("div","ins9-recl","");var rb=mk("b","","");rb.textContent="Its recipe";rp.appendChild(rb);rp.appendChild(D.createTextNode(" "));
  var rs=mk("span","","");rs.textContent=n+(n===1?" shape":" shapes")+", "+nl+(nl===1?" light of its own":" lights of its own")+". Kept beside its pictures: "+(r.where||"");rp.appendChild(rs);mo.appendChild(rp);
  rc.appendChild(rr);g.appendChild(c);}
function chatAsk9(text){try{W.go("chat");}catch(e){}setTimeout(function(){var ta=$("chatInput");if(!ta)return;ta.value=text;try{ta.dispatchEvent(new Event("input",{bubbles:true}));}catch(e){}ta.focus();try{ta.setSelectionRange(ta.value.length,ta.value.length);}catch(e){}},120);}
/* ---- on Blender's card: the room it takes, and newer versions ---- */
function roomCard9(t){var c=mk("div","ins-card ins9-room","");c.innerHTML='<h4><span class="ico">'+I.layers+'</span>Room on this computer</h4><div class="line">Press to measure what Blender, its add-ons and your works take here.</div><div class="more"></div>';
  c.onclick=function(){if(c.__busy)return;c.__busy=true;c.querySelector(".line").textContent="Measuring…";call("tools_disk").then(function(r){c.__busy=false;if(!r||!r.ok){c.querySelector(".line").textContent="It could not be measured.";return;}
      var mb=function(n){return n>=1e9?(n/1e9).toFixed(1)+" GB":Math.max(1,Math.round(n/1e6))+" MB";};c.querySelector(".line").textContent=mb(r.total)+" in all; "+mb(r.free)+" free on this computer.";
      var mo=c.querySelector(".more");mo.innerHTML="";r.parts.forEach(function(p){var d=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=p.what;d.appendChild(b);d.appendChild(D.createTextNode(" "+mb(p.bytes)));mo.appendChild(d);});
      if(r.clearable>0){var k=mk("button","ins-k sm","");k.type="button";k.textContent="Clear what can be made again ("+mb(r.clearable)+")";k.onclick=function(e){e.stopPropagation();call("tools_clear").then(function(x){toast(x&&x.ok?mb(x.freed)+" freed.":"It was not cleared"+(x&&x.why?": "+x.why:"."));c.__busy=false;c.click();});};mo.appendChild(k);}
      c.classList.add("open");});};return c;}
function newerCard9(){var c=mk("div","ins-card ins9-newer","");c.innerHTML='<h4><span class="ico">'+I.get+'</span>Newer versions</h4><div class="line">Opes looks only when you press, in its makers\' own lists, and never gets anything on its own.</div><div class="more"></div>';
  c.onclick=function(){if(c.__busy)return;c.__busy=true;c.querySelector(".line").textContent="Reading its makers' lists…";call("tools_newer").then(function(r){c.__busy=false;var mo=c.querySelector(".more");mo.innerHTML="";
      if(!r||!r.ok){c.querySelector(".line").textContent="Its makers' lists could not be read now.";return;}
      c.querySelector(".line").textContent=r.found.length?(r.found.length===1?"One newer version is listed.":r.found.length+" newer versions are listed."):"Everything kept here is the newest its makers list.";
      r.found.forEach(function(f){var d=mk("div","ins9-recl","");var b=mk("b","","");b.textContent=f.name+" "+f.newer;d.appendChild(b);d.appendChild(D.createTextNode(" "));var s=mk("span","","");s.textContent="(you have "+f.have+"). "+f.how;d.appendChild(s);
        if(f.addon){var k=mk("button","ins-k sm","");k.type="button";k.textContent="Get the newer one";k.onclick=function(e){e.stopPropagation();var t=byId(f.id);if(t)getAddon9(t,{newer:true});};d.appendChild(k);}mo.appendChild(d);});
      (r.why||[]).forEach(function(w){mo.appendChild(mk("div","line",w));});c.classList.add("open");});};return c;}

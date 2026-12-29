"""The Quiet Screen 5.1, part two: the spots of a place all round (29 December 2026).

Her answer (29 December 2026), of how the places become navigable: "Views first, then 3D". A place all round may be rendered from more
than one spot on the water (places: spots: [{id, name, eye: [x, y] in metres, land}]). From the spot where the boat is, each other spot
shows as a small light on the water toward it, warm by Night and pale by Day; under the pointer (or reached with Tab) it names the spot.
Pressed (or Enter), the view turns toward it and comes closer, the scene dips as it does between places, and the boat is there, the
view still facing the way it went. The spot is kept for the place. A place with one spot, or a band, shows no lights.

    python3 patch_qs51_spots.py <file holding the Quiet Screen's module, patched by patch_qs51_ring.py>"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "qsc-spots" in s:
    sys.exit("%s: already has its spots" % p)
if "landRing()" not in s:
    sys.exit("%s: patch_qs51_ring.py first" % p)


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:100]))
    s = s.replace(old, new)


# ---- the lights on the water, by Day and by Night
rep('.qsc-screen[hidden]{display:none !important}\n',
    '.qsc-screen[hidden]{display:none !important}\n'
    '/* 5.1: the other spots of a place all round: a small light on the water toward each; its name under the pointer; pressed, the boat\n'
    '   goes there. Warm by Night, as the lantern\'s light; by Day a pale ring with a soft shadow, as light on water in the sun */\n'
    '.qsc-spots{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;z-index:2;overflow:hidden}\n'
    '.qsc-spot{position:absolute;left:0;top:0;pointer-events:auto;border:0;background:transparent;margin:0;padding:12px 14px;cursor:pointer;\n'
    '  font:inherit;color:var(--qsc-ink,#ede7f7);display:flex;flex-direction:column;align-items:center;gap:7px;opacity:.82;transition:opacity .25s ease;\n'
    '  -webkit-tap-highlight-color:transparent;will-change:transform}\n'
    '.qsc-spot[hidden]{display:none}\n'
    '.qsc-spot i{display:block;width:24px;height:9px;border-radius:50%;border:1.5px solid rgba(255,226,170,.92);\n'
    '  box-shadow:0 0 12px 3px rgba(255,196,118,.42),inset 0 0 6px rgba(255,220,160,.55);animation:qsc-spot-b 3.6s ease-in-out infinite}\n'
    '@keyframes qsc-spot-b{0%,100%{transform:scale(1);opacity:.86}50%{transform:scale(1.12);opacity:1}}\n'
    '.qsc-spot b{font-weight:500;font-size:12px;letter-spacing:.02em;padding:4px 10px;border-radius:999px;white-space:nowrap;\n'
    '  background:rgba(14,11,30,.34);border:1px solid rgba(255,240,222,.18);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);\n'
    '  opacity:0;transform:translateY(4px);transition:opacity .2s ease,transform .2s ease}\n'
    '.qsc-spot:hover,.qsc-spot:focus-visible{opacity:1}\n'
    '.qsc-spot:hover b,.qsc-spot:focus-visible b{opacity:1;transform:none}\n/* as the screen opens, or the boat comes to a spot, the lights say their names for a few seconds */\n.qsc-spots[data-intro="1"] .qsc-spot b{opacity:.78;transform:none}\n'
    '.qsc-spot:focus-visible{outline:none}.qsc-spot:focus-visible i{outline:2px solid var(--qsc-focus,#e4d2ee);outline-offset:4px}\n'
    '.qsc-screen[data-qsc-night="0"] .qsc-spot{color:#1b2433}\n'
    '.qsc-screen[data-qsc-night="0"] .qsc-spot i{border-color:rgba(255,255,255,.96);box-shadow:0 0 9px 2px rgba(255,255,255,.55),0 1px 4px rgba(20,40,60,.35)}\n'
    '.qsc-screen[data-qsc-night="0"] .qsc-spot b{background:rgba(255,255,255,.40);border-color:rgba(255,255,255,.66);-webkit-backdrop-filter:blur(10px) saturate(1.3);backdrop-filter:blur(10px) saturate(1.3)}\n'
    '.qsc-screen[data-qsc-still="1"] .qsc-spot i{animation:none}\n'
    '@media (prefers-reduced-motion:reduce){.qsc-spot i{animation:none}}\n'
    '.qsc-screen.qsc-swap .qsc-spots{opacity:0;transition:opacity .3s ease}\n')

# ---- the scene: it places the lights each frame (they turn with the view), glides toward one, and comes back to the whole view
rep('  function navOn(){return now()<NV.until;}\n',
    '  function navOn(){return now()<NV.until;}\n'
    '  /* 5.1: the other spots of a place all round (the screen gives them: each its bearing and distance, and its key); each frame the key\n'
    '     is laid on the water toward its spot, a little below the far shore (nearer spots lower), and hidden when it is out of the view */\n'
    '  var SPT={box:null,list:[]};\n'
    '  function spotsPaint(){if(!SPT.box||!SPT.list.length||!W0)return;var B=basis(NV.yaw,pitch+NV.pt);\n'
    '    for(var i=0;i<SPT.list.length;i++){var o=SPT.list[i],e=-(0.035+0.055*(1-Math.min(1,o.d/400))),P=project(dirOf(o.az,e),B,[0,0,0]),k=o.el;\n'
    '      if(!(P[2]>0)||Math.abs(P[0])>1.04||Math.abs(P[1])>1.04){if(!k.hidden)k.hidden=true;continue;}\n'
    '      if(k.hidden)k.hidden=false;k.style.transform="translate("+((P[0]+1)*0.5*W0).toFixed(1)+"px,"+((1-P[1])*0.5*H0).toFixed(1)+"px) translate(-50%,-30%)";}}\n')
rep('  function once(){if(ok)draw();else paintOrb();}\n',
    '  function once(){if(ok)draw();else paintOrb();spotsPaint();}\n')
rep('    if(ok)draw();else paintOrb();\n    if(still&&!(burstTo>0)&&!navOn()){run=false;return;}\n',
    '    if(ok)draw();else paintOrb();spotsPaint();\n    if(still&&!(burstTo>0)&&!navOn()){run=false;return;}\n')
rep('    wake:function(){input();},release:release};}\n',
    '    wake:function(){input();},release:release,\n'
    '    /* 5.1: the spots (see spotsPaint); the glide toward one (the view turns to it and comes closer, then done()); and the whole view again */\n'
    '    spots:function(box,list){SPT.box=box;SPT.list=list||[];spotsPaint();},\n'
    '    glide:function(az,done){var d=az-NV.ty;d=Math.atan2(Math.sin(d),Math.cos(d));NV.ty+=d;NV.tz=Math.max(NV.tz,2.1);NV.tp=Math.min(NV.tp,0);\n'
    '      if(still){navNow();once();done();return;}navWake(1400);setTimeout(done,640);},\n'
    '    unzoom:function(){NV.tz=1;NV.tp=0;if(still){navNow();once();return;}navWake(900);}};}\n')

# ---- the screen: a place's spot (kept for the place), its land, and the lights toward the others
rep('  function placeLand(p){try{return typeof p.land==="function"?p.land():(p.land||null);}catch(e){return null;}}\n',
    '  /* 5.1: a place all round may have spots (places: spots); the land is the spot\'s where the boat is, kept for the place */\n'
    '  function spotsOf(p){return p&&p.spots&&p.spots.length>1?p.spots:null;}\n'
    '  function spotKey(p){return "qsc-spot-"+id+"-"+p.id;}\n'
    '  function spotNow(p){var S=spotsOf(p);if(!S)return null;var k="";try{k=localStorage.getItem(spotKey(p))||"";}catch(e){}\n'
    '    for(var i=0;i<S.length;i++)if(S[i]&&S[i].id===k)return S[i];return S[0];}\n'
    '  function spotStore(p,sid){try{localStorage.setItem(spotKey(p),sid);}catch(e){}}\n'
    '  function placeLand(p){try{var sp=spotNow(p);if(sp)return typeof sp.land==="function"?sp.land():(sp.land||null);\n'
    '    return typeof p.land==="function"?p.land():(p.land||null);}catch(e){return null;}}\n'
    '  var spotsBox=null;\n'
    '  function spotsBuild(){if(!root||!scene||!scene.spots)return;if(!spotsBox){spotsBox=el("div","qsc-spots");root.appendChild(spotsBox);}\n'
    '    while(spotsBox.firstChild)spotsBox.removeChild(spotsBox.firstChild);var p=placeNow(),S=spotsOf(p),here=spotNow(p),list=[];\n'
    '    if(S&&here)S.forEach(function(t){if(!t||t.id===here.id||!t.eye||!here.eye)return;var dx=t.eye[0]-here.eye[0],dy=t.eye[1]-here.eye[1];\n'
    '      var k=el("button","qsc-spot",{type:"button","aria-label":t.name||t.id});k.appendChild(el("i",null,{"aria-hidden":"true"}));k.appendChild(el("b",null,{},t.name||t.id));\n'
    '      k.addEventListener("pointerdown",function(e){e.stopPropagation();});\n'
    '      k.addEventListener("click",function(e){e.stopPropagation();spotGo(p,t,Math.atan2(dx,dy));});\n'
    '      k.hidden=true;spotsBox.appendChild(k);list.push({az:Math.atan2(dx,dy),d:Math.sqrt(dx*dx+dy*dy),el:k});});\n'
    '    scene.spots(spotsBox,list);\n    if(list.length){spotsBox.setAttribute("data-intro","1");clearTimeout(spotsBox.__t);spotsBox.__t=setTimeout(function(){spotsBox.removeAttribute("data-intro");},5200);}}\n'
    '  function spotGo(p,t,az){if(!open||!scene)return;scene.glide(az,function(){spotStore(p,t.id);if(!open)return;\n'
    '      if(still()){dress();scene.reland();scene.unzoom();spotsBuild();words2();return;}\n'
    '      root.classList.add("qsc-swap");clearTimeout(swapT);\n'
    '      swapT=setTimeout(function(){swapT=0;if(!open){root.classList.remove("qsc-swap");return;}dress();scene.reland();scene.unzoom();spotsBuild();words2();\n'
    '        swapT=setTimeout(function(){swapT=0;root.classList.remove("qsc-swap");},50);},380);});}\n')
# the lights are made when the screen opens, and again whenever the place changes
rep('    try{scene.start(still(),night());}catch(e){try{window.__qscErr=String(e&&e.message||e);}catch(x){}}\n    words2();\n',
    '    try{scene.start(still(),night());}catch(e){try{window.__qscErr=String(e&&e.message||e);}catch(x){}}\n    try{spotsBuild();}catch(e){}\n    words2();\n')
rep('    if(still()){dress();scene.reland();words2();return;}\n',
    '    if(still()){dress();scene.reland();spotsBuild();words2();return;}\n')
rep('"qsc-swap");return;}dress();scene.reland();words2();\n',
    '"qsc-swap");return;}dress();scene.reland();spotsBuild();words2();\n')

open(p, "w", encoding="utf-8").write(s)
print("spots:", p)

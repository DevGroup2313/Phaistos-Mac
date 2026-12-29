/* ================= Phaistos 3.99: OPES, THE PROGRAMS BESIDE BLENDER (the computer's side: opes_app399.py) =================
   Her approval (29 December 2026) of the recommendations for Opes, which named them: Krita (painting and photos), Inkscape (drawings and
   logos), FFmpeg (films) and glTF Transform (models made lighter for the live pages) are got the way Blender is, from their makers' own
   lists, each checked against its fingerprint, each in its own folder, and each does its work from Opes's own keys: Krita and Inkscape open
   in their windows (a work's picture opens in Krita), Inkscape makes a drawing a picture, FFmpeg makes a film from Day to Night of a work,
   glTF Transform makes a model lighter. Where each comes from is said on its card. Every part wears the page's own cards and keys (the
   kit's colours, --sk-*), so each has the page's Day look and its Night look. */
function listAt904(t){var l=t.listAt;return !l?t.src:typeof l==="string"?l:(mac9()?l.mac:l.win);}
function has904(){var a=api();return !!(a&&typeof a.tools_film==="function");}
function open904(t){call("tools_prog_open",t.id).then(function(x){toast(x&&x.ok?t.name+" opens in its own window.":"It could not be opened"+(x&&x.why?": "+x.why:"."));});}
function need904(x){if(!(x&&x.need))return false;var t=byId(x.need);if(t){S.sel=t.id;S.tab="prog";shelf();detail();pulse($("insTool"));toast(t.name+" is not kept on this computer yet: press Get it.");}return true;}
function keys904(t,key){
  if(t.id==="krita")key("Open Krita",true,function(){open904(t);});
  if(t.id==="inkscape"){key("Open Inkscape",true,function(){open904(t);});
    key("Make a drawing a picture",false,function(){call("tools_svg_png").then(function(x){if(x&&x.ok)toast("The picture is beside the drawing.");else if(!(x&&x.cancelled)&&!need904(x))toast("It could not be made"+(x&&x.why?": "+x.why:"."));});});}
  if(t.id==="ffmpeg")key("Make a film in Made in Opes",true,function(){X9.open=null;gallery();pulse($("ins9Made"));try{$("ins9Made").scrollIntoView({behavior:"smooth",block:"start"});}catch(e){}toast("Open a work that has both its pictures, then press A film from Day to Night.");});
  if(t.id==="gltf")key("Make a model lighter",true,function(){call("tools_lighten").then(function(x){if(x&&x.ok)toast("The lighter model is beside the first one: "+Math.max(1,Math.round(100*x.after/Math.max(1,x.before)))+"% of its size.");else if(!(x&&x.cancelled)&&!need904(x))toast("It was not made lighter"+(x&&x.why?": "+x.why:"."));});});
  key("Remove",false,function(){if(!confirm("Remove "+t.name+" from this computer? Its folder goes with it."))return;call("tools_remove",t.id).then(function(){refresh();toast(t.name+" was removed.");});});}
/* where it comes from, on its card */
function fromCard904(t){var c=mk("div","ins-card open","");c.id="ins904From";c.style.cursor="default";
  c.innerHTML='<h4><span class="ins-tick on">'+I.check+'</span>Where it comes from</h4><div class="more"><p class="line"></p></div>';
  c.querySelector(".line").textContent=t.from;return c;}
/* a work's own keys: its film, and its picture in Krita */
function workKeys904(w,v,lk,key){if(!has904())return;
  var both=!!(v.day&&v.night);
  if(w.film)key("See the film",false,function(){call("tools_film_show",w.id).then(function(x){if(!(x&&x.ok))toast("It could not be shown"+(x&&x.why?": "+x.why:"."));});});
  var fb=key(w.film?"Make the film again":"A film from Day to Night",false,function(){fb.disabled=true;fb.textContent="FFmpeg is making the film…";
    call("tools_film",w.id).then(function(x){fb.disabled=false;if(x&&x.ok){toast("The film is made: it is beside the work's pictures.");refresh9(false);openWork9(w.id);}
      else{fb.textContent=w.film?"Make the film again":"A film from Day to Night";if(!need904(x))toast("It was not made"+(x&&x.why?": "+x.why:"."));}});},!both);
  if(!both)fb.title="A film needs both its pictures, by Day and by Night.";
  key("Open in Krita",false,function(){call("tools_work_in",w.id,"krita",lk).then(function(x){if(x&&x.ok)toast("Krita opens the picture.");else if(!need904(x))toast("It could not be opened"+(x&&x.why?": "+x.why:"."));});},!v[lk]);}
function madeLines904(w,mo){(w.made||[]).forEach(function(m){if(m.what!=="A film from Day to Night")return;var p=mk("div","ins9-recl","");var b=mk("b","","");b.textContent="A film from Day to Night";p.appendChild(b);
  p.appendChild(D.createTextNode(" "));var s=mk("span","","");s.textContent="Made by FFmpeg on "+day9(m.at)+".";p.appendChild(s);mo.appendChild(p);});}

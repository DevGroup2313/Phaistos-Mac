/* Phaistos's own sky and day (phx-skyday), Phaistos 3.98, 29 December 2026: the time in the top bar opens it; each sky key in
   Phaistos's own colours, in Sky and in Blush, by Day and by Night; Phaistos's own lines; Clepsydra one key inside it. */
(function phxSkyDay(){"use strict";
var W=window,D=document;if(W.__phxSkyDay)return;W.__phxSkyDay=1;
function L(){return W.IngLang||null;}
function T(s){try{var l=L();return l&&typeof l.t==="function"?l.t(s):s;}catch(e){return s;}}
function lg(){try{var l=L();return l&&l.lang?l.lang():"en";}catch(e){return "en";}}
function loc(){try{var l=L();return l&&l.loc?l.loc():"en-GB";}catch(e){return "en-GB";}}
function snd(r,o){try{if(W.IngSound&&IngSound.play)IngSound.play(r,o||{});}catch(e){}}
function reduced(){try{return W.matchMedia("(prefers-reduced-motion: reduce)").matches||D.body.getAttribute("data-motion")==="minimal"||D.body.classList.contains("calm");}catch(e){return false;}}
function ST(){return W.state&&typeof W.state==="object"?W.state:null;}
function save(){try{if(typeof W.saveState==="function")W.saveState();}catch(e){}}

function SK(){var s=ST();if(!s)return {};var k=s.sky;if(!k||typeof k!=="object"||Array.isArray(k))k=s.sky={};return k;}
function el(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
function att(e,o){for(var k in o)if(o[k]!=null)e.setAttribute(k,String(o[k]));return e;}
function own_(e){e.setAttribute("data-no-lang","");e.setAttribute("translate","no");return e;}   


var G={
  sunny:'<circle cx="12" cy="12" r="3.8"/><path d="M12 3.2v2.1M12 18.7v2.1M3.2 12h2.1M18.7 12h2.1M5.8 5.8l1.5 1.5M16.7 16.7l1.5 1.5M5.8 18.2l1.5-1.5M16.7 7.3l1.5-1.5"/>',
  windy:'<path d="M3.5 9h10a2.6 2.6 0 1 0-2.6-2.6"/><path d="M3.5 13h14.2a2.6 2.6 0 1 1-2.6 2.6"/><path d="M3.5 17h6.5"/>',
  gloomy:'<path d="M7.2 18.5h9.6a3.9 3.9 0 0 0 .5-7.8 5.4 5.4 0 0 0-10.4 1.3 3.3 3.3 0 0 0 .3 6.5z"/>',
  rainy:'<path d="M7.2 14.6h9.6a3.6 3.6 0 0 0 .4-7.2 5 5 0 0 0-9.6 1.2 3 3 0 0 0-.4 6z"/><path d="M8.6 17.6l-.9 2.2M12.4 17.6l-.9 2.2M16.2 17.6l-.9 2.2"/>',
  stormy:'<path d="M7.2 14.2h9.6a3.6 3.6 0 0 0 .4-7.2 5 5 0 0 0-9.6 1.2 3 3 0 0 0-.4 6z"/><path class="psky-bolt" d="M12.8 14.2l-2.1 3.4h2.8l-2 3.6"/>',
  hot:'<path d="M10.2 4.8a1.8 1.8 0 0 1 3.6 0v8.6a3.9 3.9 0 1 1-3.6 0z"/><path d="M12 9.4v5.6"/><path d="M17.6 6.2h2.2M17.6 9.2h1.6M17.6 12.2h2.2"/>',
  night:'<path d="M15.2 4.4a7.6 7.6 0 1 0 4.4 12.9 6.4 6.4 0 0 1-4.4-12.9z"/><path d="M18.4 3.6v2.2M17.3 4.7h2.2"/>',
  clear:'<circle cx="12" cy="12" r="7.4" stroke-dasharray="2.3 2.7"/><circle cx="12" cy="12" r="1.2"/>'};
var MG={bright:G.sunny,dark:G.night,
  calm:'<path d="M3.5 10c2 0 2-1.6 4.2-1.6S9.9 10 12 10s2.1-1.6 4.2-1.6S18.4 10 20.5 10"/><path d="M3.5 14.6c2 0 2-1.6 4.2-1.6s2.2 1.6 4.3 1.6 2.1-1.6 4.2-1.6 2.2 1.6 4.3 1.6"/>',
  cosy:'<path d="M8 4.6h8l2.3 6.6H5.7z"/><path d="M12 11.2v6.6"/><path d="M8.4 19.6h7.2"/>'};
var CLEP='<path d="M6.5 4h11l-3.2 6.4a1.6 1.6 0 0 1-1.43.88h-1.74a1.6 1.6 0 0 1-1.43-.88z"/><path d="M12 13.6c-1.7 2.1-2.5 3.4-2.5 4.5a2.5 2.5 0 0 0 5 0c0-1.1-.8-2.4-2.5-4.5z"/>';
var CHEV='<path d="M9 6l6 6-6 6"/>',XMARK='<path d="M7 7l10 10M17 7L7 17"/>';
function svg(p,w){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'+(w||1.6)+'" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">'+p+'</svg>';}
function medal(p,cls){var m=el("span","psky-medal"+(cls?" "+cls:""));m.setAttribute("aria-hidden","true");m.innerHTML='<i class="psky-glyph">'+svg(p)+'</i>';return m;}

var IDS=["sunny","windy","gloomy","rainy","stormy","hot","night"];

var LOOK={sunny:{theme:"day",motion:"full"},windy:{theme:"day",motion:"full"},gloomy:{motion:"calm"},rainy:{motion:"calm"},stormy:{motion:"calm"},
  hot:{theme:"day",motion:"calm"},night:{theme:"night",motion:"calm"}};
var MOODS={bright:{theme:"day",motion:"full"},calm:{motion:"calm"},dark:{theme:"night",motion:"calm"},cosy:{theme:"night",motion:"full"}};
var NAMES={sunny:"Sunny",windy:"Windy",gloomy:"Gloomy",rainy:"Rainy",stormy:"Stormy",hot:"Hot",night:"Night"};
var MOODN={calm:"Calm",bright:"Bright",dark:"Dark",cosy:"Cosy"};
function own(){var a=SK().own;return Array.isArray(a)?a.filter(function(o){return o&&typeof o.id==="string"&&typeof o.label==="string"&&o.label;}):[];}
function ownOf(id){var a=own();for(var i=0;i<a.length;i++)if(a[i].id===id)return a[i];return null;}
function hidden(){var a=SK().hidden;return Array.isArray(a)?a.filter(function(x){return LOOK[x];}):[];}
function lookOf(id){if(!id)return null;if(LOOK[id])return LOOK[id];var o=ownOf(id);return o?(MOODS[o.mood]||MOODS.calm):null;}
function current(){var id=SK().id;return typeof id==="string"&&lookOf(id)?id:"";}
function nameOf(id){if(!id)return "";if(LOOK[id])return NAMES[id];var o=ownOf(id);return o?o.label:"";}
function isOwn(id){return !!(id&&!LOOK[id]&&ownOf(id));}
function glyphOf(id){if(LOOK[id])return G[id];var o=ownOf(id);return o?(MG[o.mood]||MG.calm):G.clear;}

var MOODSKY={bright:"sunny",calm:"calm",dark:"night",cosy:"cosy"};
function skyOf(id){if(!id)return "none";if(LOOK[id])return id;var o=ownOf(id);return o?(MOODSKY[o.mood]||"calm"):"none";}

function lookWords(lk){if(!lk)return ["Your own look"];var a=[];if(lk.theme)a.push(lk.theme==="night"?"Night":"Day");a.push(lk.motion==="full"?"Full":"Calm");return a;}
function lookTip(lk){if(!lk)return "";if(lk.theme==="day")return lk.motion==="full"?"Sets Day, with full motion":"Sets Day, with calm motion";
  if(lk.theme==="night")return lk.motion==="full"?"Sets Night, with full motion":"Sets Night, with calm motion";return lk.motion==="full"?"Sets full motion":"Sets calm motion";}


var ZONES=["Europe/London","Europe/Paris","Europe/Berlin","Europe/Moscow","America/New_York","America/Chicago","America/Denver","America/Los_Angeles",
  "America/Port-au-Prince","America/Guadeloupe","America/Martinique","America/Sao_Paulo","Asia/Kolkata","Asia/Shanghai","Asia/Tokyo","Australia/Sydney",
  "Pacific/Auckland","Africa/Johannesburg"];
var OKZ={},FMT={};
function zoneOk(z){if(!z||typeof z!=="string"||z.length>64)return false;if(z in OKZ)return OKZ[z];var ok=false;try{new Intl.DateTimeFormat("en-GB",{timeZone:z}).format(0);ok=true;}catch(e){}return (OKZ[z]=ok);}
function zone(){var z=SK().tz;return zoneOk(z)?z:"";}
function deviceZone(){try{return Intl.DateTimeFormat().resolvedOptions().timeZone||"";}catch(e){return "";}}
var ALLZ=null;function allZones(){if(ALLZ)return ALLZ;ALLZ=[];try{if(typeof Intl.supportedValuesOf==="function")ALLZ=Intl.supportedValuesOf("timeZone").filter(function(z){return typeof z==="string";});}catch(e){}return ALLZ;}
function fmtFor(z){if(z in FMT)return FMT[z];try{FMT[z]=new Intl.DateTimeFormat("en-GB",{timeZone:z,hourCycle:"h23",year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric"});}catch(e){FMT[z]=null;}return FMT[z];}
function partsIn(z,d){d=d||new Date();var f=z?fmtFor(z):null;
  if(f)try{var o={};f.formatToParts(d).forEach(function(p){o[p.type]=p.value;});var p={y:+o.year,mo:+o.month-1,d:+o.day,hr:(+o.hour)%24,mi:+o.minute};
    if(isFinite(p.y)&&isFinite(p.mo)&&isFinite(p.d)&&isFinite(p.hr)&&isFinite(p.mi))return p;}catch(e){}
  return {y:d.getFullYear(),mo:d.getMonth(),d:d.getDate(),hr:d.getHours(),mi:d.getMinutes()};}
function parts(d){return partsIn(zone(),d);}
function clockDate(p){return new Date(p.y,p.mo,p.d,p.hr,p.mi);}   
function two(n){return (n<10?"0":"")+n;}

function hmOf(p){try{return clockDate(p).toLocaleTimeString([],{hour:"2-digit",minute:"2-digit"});}catch(e){return two(p.hr)+":"+two(p.mi);}}
function hm(){return hmOf(parts());}
function dayKey(p){p=p||parts();return p.y+"-"+two(p.mo+1)+"-"+two(p.d);}
function zoneCity(z){return String(z||"").split("/").pop().replace(/_/g," ");}
function zoneLabel(z){return String(z||"").replace(/_/g," ");}


var SEASONS=["spring","summer","autumn","winter"],LATIN={spring:"VER",summer:"AESTAS",autumn:"AVTVMNVS",winter:"HIEMS"};
var SEASONN={spring:"Spring",summer:"Summer",autumn:"Autumn",winter:"Winter"};
function season(){var s=SK().season;if(SEASONS.indexOf(s)>=0)return s;var m=parts().mo,v=(m===11||m<=1)?"winter":m<=4?"spring":m<=7?"summer":"autumn";
  if(SK().hemi==="south")v={winter:"summer",summer:"winter",spring:"autumn",autumn:"spring"}[v];return v;}


var COUNTRIES=[["GB","north","Europe/London"],["IE","north","Europe/Dublin"],["FR","north","Europe/Paris"],["HT","north","America/Port-au-Prince"],
  ["GP","north","America/Guadeloupe"],["MQ","north","America/Martinique"],["DE","north","Europe/Berlin"],["ES","north","Europe/Madrid"],["IT","north","Europe/Rome"],
  ["US","north",""],["CA","north",""],["CN","north","Asia/Shanghai"],["JP","north","Asia/Tokyo"],["IN","north","Asia/Kolkata"],["MX","north",""],
  ["EG","north","Africa/Cairo"],["NG","north","Africa/Lagos"],["RU","north",""],["NL","north","Europe/Amsterdam"],["SE","north","Europe/Stockholm"],
  ["GR","north","Europe/Athens"],["AU","south",""],["NZ","south","Pacific/Auckland"],["ZA","south","Africa/Johannesburg"],
  ["AR","south","America/Argentina/Buenos_Aires"],["CL","south","America/Santiago"],["UY","south","America/Montevideo"]];
var CN_EN={GB:"United Kingdom",IE:"Ireland",FR:"France",HT:"Haiti",GP:"Guadeloupe",MQ:"Martinique",DE:"Germany",ES:"Spain",IT:"Italy",US:"United States",
  CA:"Canada",CN:"China",JP:"Japan",IN:"India",MX:"Mexico",EG:"Egypt",NG:"Nigeria",RU:"Russia",NL:"Netherlands",SE:"Sweden",GR:"Greece",AU:"Australia",
  NZ:"New Zealand",ZA:"South Africa",AR:"Argentina",CL:"Chile",UY:"Uruguay"};

var CN_HT={GB:"Wayòm Ini",IE:"Ilann",FR:"Lafrans",HT:"Ayiti",GP:"Gwadloup",MQ:"Matinik",DE:"Almay",ES:"Espay",IT:"Itali",US:"Etazini",CA:"Kanada",
  CN:"Lachin",JP:"Japon",IN:"Lend",MX:"Meksik",EG:"Ejip",NG:"Nijerya",RU:"Larisi",NL:"Peyiba",SE:"Syèd",GR:"Lagrès",AU:"Ostrali",NZ:"Nouvèl Zelann",
  ZA:"Lafrik di Sid",AR:"Ajantin",CL:"Chili",UY:"Irigwe"};
var DN=null,DNL="";
function cname(c){var l=lg();if(l==="ht")return CN_HT[c]||CN_EN[c]||c;if(l==="en")return CN_EN[c]||c;
  try{if(DNL!==loc()){DNL=loc();DN=(typeof Intl!=="undefined"&&typeof Intl.DisplayNames==="function")?new Intl.DisplayNames([loc()],{type:"region"}):null;}
    var n=DN&&DN.of(c);if(n&&n!==c)return n;}catch(e){}
  return T(CN_EN[c]||c);}
function countryOf(c){for(var i=0;i<COUNTRIES.length;i++)if(COUNTRIES[i][0]===c)return COUNTRIES[i];return null;}
function countries(){var lo=loc();return COUNTRIES.map(function(c){return [c[0],cname(c[0])];}).sort(function(a,b){try{return a[1].localeCompare(b[1],lo);}catch(e){return a[1]<b[1]?-1:1;}});}


var VIBES={"winter":{"none":"Winter, and the days are short. The studio keeps a steady fire.","sunny":"Bright winter sun today. A good light for the hardest question.","windy":"A cold wind across the hills. Keep warm, and take one step at a time.","gloomy":"Low winter cloud. Steady work by the lamp still moves things on.","rainy":"Cold rain on the stones. A good day to finish what you began.","stormy":"A winter storm outside. In the studio, the work goes on in peace.","hot":"Warm air in the depth of winter. Take a short walk, then come back to the work.","night":"Night comes early in winter. The lamp is lit, and there is time to think."},"spring":{"none":"Spring, and the light returns. A fine season to begin something new.","sunny":"Spring sun in the courtyard. Start with the task you have been saving.","windy":"A fresh spring wind. Write your ideas down before they fly away.","gloomy":"Grey cloud over the new leaves. Even a quiet day carries the work forward.","rainy":"Spring rain on the roof. Patient, careful work suits it well.","stormy":"Thunder in the spring air. Hold to one task while it passes.","hot":"An early warmth this spring. Open the shutters, and set a clear plan.","night":"A still spring night. The studio is calm, and the mind is clear."},"summer":{"none":"Summer, and the days are long. Give the best hours to the work that matters most.","sunny":"High summer sun. Begin early, and rest in the heat of the day.","windy":"A summer breeze through the studio. Light work and fresh ideas.","gloomy":"A cloudy summer day. A cool, even light for careful reading.","rainy":"Summer rain cools the stones. A good hour to sort and tidy.","stormy":"A summer storm is passing. Save your work, and carry on calmly.","hot":"A hot summer day. Drink water, keep the shutters half closed, and go gently.","night":"A warm summer night. A good time for slow, deep thought."},"autumn":{"none":"Autumn, and the light turns golden. A season for gathering and finishing.","sunny":"Golden autumn light. A fine day to bring a piece of work together.","windy":"Autumn wind in the olive trees. Let the old ideas fall, and keep the best.","gloomy":"A grey autumn day. Steady, quiet work by the lamp.","rainy":"Autumn rain on the roof. A good day to read and take notes.","stormy":"An autumn storm outside. Close the shutters, and stay with one task.","hot":"A warm autumn day. Step out for a moment, then return to the studio.","night":"Dark comes early in autumn. The lamp is lit, and the work is near."}};
function vibe(){var v=VIBES[season()]||VIBES.summer,id=current();return (LOOK[id]&&v[id])||v.none;}

var SHAPE_IDS=["research","reading","recovery","deadline"],SHAPEN={research:"Research",reading:"Reading",recovery:"Recovery",deadline:"Deadline"};
var SHAPEL={"research":"Today the studio follows your questions","reading":"Today is for slow reading by the lamp","recovery":"Today the studio keeps a gentle pace","deadline":"One piece of work stands first today"},GREET="Your studio is ready";
function shape(){var s=SK().shape;return s&&typeof s==="object"&&s.d===dayKey()&&SHAPE_IDS.indexOf(s.v)>=0?s.v:"";}
function ownLine(k){var o=SK().lines,v=o&&typeof o==="object"?o[k]:"";return typeof v==="string"?v.replace(/\s+/g," ").trim().slice(0,120):"";}
var WITH={"sunny":"in golden light","windy":"while the wind sweeps the hills","gloomy":"under a pale grey sky","rainy":"while rain falls on the stones","stormy":"while the thunder rolls past","hot":"in the heat of noon","night":"by the light of the stars"};


var APPLYING=false;
function still(){var s=ST();return !!(s&&(s.motion==="minimal"||(s.support&&s.support.calm)));}
function prevOf(){var p=SK().prev;return p&&typeof p==="object"?p:null;}

function wear(id){var S=SK(),s=ST(),lk=S.look===false?null:lookOf(id),ch={},p=prevOf();if(!s)return ch;
  if(lk){p=p||{};
    if(lk.theme){if(!("theme" in p))p.theme=s.theme;if(s.theme!==lk.theme){s.theme=lk.theme;ch.theme=1;}}
    if(lk.motion&&!still()){if(!("motion" in p))p.motion=s.motion;if(s.motion!==lk.motion){s.motion=lk.motion;ch.motion=1;}}   
    S.prev=("theme" in p||"motion" in p)?p:null;}
  else if(p){S.prev=null;
    if("theme" in p&&p.theme&&p.theme!==s.theme){s.theme=p.theme;ch.theme=1;}
    if("motion" in p&&p.motion&&p.motion!==s.motion){s.motion=p.motion;ch.motion=1;}}
  return ch;}
function setSky(id){var S=SK();id=typeof id==="string"&&lookOf(id)?id:"";S.id=id;APPLYING=true;
  try{var ch=wear(id);if((ch.theme||ch.motion)&&typeof W.applyTheme==="function")W.applyTheme();save();}
  finally{APPLYING=false;}paintPill();return id;}

function handCheck(){if(APPLYING)return;var s=ST(),p=prevOf(),lk=lookOf(current());if(!s||!p||!lk||SK().look===false)return;var c=false;
  if("theme" in p&&lk.theme&&s.theme!==lk.theme){delete p.theme;c=true;}
  if("motion" in p&&lk.motion&&s.motion!==lk.motion){delete p.motion;c=true;}
  if(c)SK().prev=("theme" in p||"motion" in p)?p:null;}
var _apply=W.applyTheme;
if(typeof _apply==="function"&&!_apply.__phxSkyDay){W.applyTheme=function(){try{handCheck();}catch(e){}return _apply.apply(this,arguments);};W.applyTheme.__phxSkyDay=1;}
function removeSky(id){var S=SK();if(LOOK[id]){var hd=hidden().slice();if(hd.indexOf(id)<0)hd.push(id);S.hidden=hd;}
  else S.own=own().filter(function(o){return o.id!==id;});
  if(S.id===id)setSky("");else save();}
function addOwn(label,mood){label=String(label==null?"":label).replace(/\s+/g," ").trim().slice(0,24);if(!label)return null;var a=own().slice();if(a.length>=24)return null;
  var o={id:"own-"+Date.now().toString(36)+Math.random().toString(36).slice(2,6),label:label,mood:MOODS[mood]?mood:"calm"};a.push(o);SK().own=a;save();return o;}


function pill(){return D.getElementById("clockPill");}
function running(){try{return typeof W.pomo!=="undefined"&&W.pomo&&W.pomo.running?W.pomo:null;}catch(e){return null;}}
function wire(){var p=pill();if(!p)return null;if(p.__phxSkyDay)return p;p.__phxSkyDay=1;
  p.removeAttribute("onclick");p.onclick=null;att(p,{"aria-haspopup":"dialog","aria-expanded":"false"});
  var g=el("span","psky-cg");g.setAttribute("aria-hidden","true");g.hidden=true;p.insertBefore(g,p.firstChild);
  p.addEventListener("click",function(e){e.preventDefault();toggle(p);});
  p.addEventListener("pointerdown",function(e){if(e.button==null||e.button===0)snd("keys",{event:e});});
  return p;}

D.addEventListener("keydown",function(e){var p=pill();if(!p||e.target!==p||(e.key!=="Enter"&&e.key!==" "))return;e.preventDefault();e.stopPropagation();toggle(p,true);},true);
function paintPill(){var p=wire();if(!p)return;var id=current(),g=p.querySelector(".psky-cg");
  if(g){var sig=id?glyphOf(id):"";if(g.__sig!==sig){g.__sig=sig;g.innerHTML=id?svg(sig,1.9):"";}g.hidden=!id;g.setAttribute("data-sky",skyOf(id));}
  var t=D.getElementById("clockText"),z=zone();
  if(t&&z&&!p.hidden){var dev="";try{dev=W.supTime?W.supTime():"";}catch(e){}var cur=t.textContent||"";
    if(dev&&cur.indexOf(dev)===0)t.textContent=hm()+cur.slice(dev.length);}
  var r=running();p.title=r?"The time, and your focus timer. Press it for the sky and the day.":"The time. Press it for the sky and the day.";}
var _clock=W.supClock;
if(typeof _clock==="function"&&!_clock.__phxSkyDay){W.supClock=function(){var r=_clock.apply(this,arguments);try{paintPill();}catch(e){}return r;};W.supClock.__phxSkyDay=1;}

var tmr=0;function schedule(){clearTimeout(tmr);var n=new Date(),ms=60000-(n.getSeconds()*1000+n.getMilliseconds())+40;
  tmr=setTimeout(function(){try{if(typeof W.supClock==="function")W.supClock();else paintPill();}catch(e){}if(isOpen())face();schedule();},ms);}
D.addEventListener("visibilitychange",function(){if(!D.hidden){try{if(typeof W.supClock==="function")W.supClock();}catch(e){}if(isOpen())face();schedule();}});


var pop=null,from=null,shutT=0;
function isOpen(){return !!(pop&&!pop.hidden&&!pop.classList.contains("psky-shut"));}
var LEAN=".psky-tile,.psky-opt,.psky-small,.psky-done,.psky-row,.psky-fold>summary,.psky-lines>summary,.psky-sw",lk=null,lq=null,lf=0;
function lean(){lf=0;var k=lk,q=lq;if(!k||!q||!k.isConnected)return;var r=k.getBoundingClientRect();if(!r.width||!r.height)return;
  var x=Math.max(0,Math.min(1,(q.x-r.left)/r.width)),y=Math.max(0,Math.min(1,(q.y-r.top)/r.height)),c=k.classList,
    m=c.contains("psky-tile")?9:(c.contains("psky-opt")||c.contains("psky-small")||c.contains("psky-done"))?7:2.4;
  k.style.setProperty("--rx",((0.5-y)*m).toFixed(2)+"deg");k.style.setProperty("--ry",((x-0.5)*m).toFixed(2)+"deg");
  k.style.setProperty("--mx",(x*100).toFixed(1)+"%");k.style.setProperty("--my",(y*100).toFixed(1)+"%");}
function unlean(k){if(!k)return;["--rx","--ry","--mx","--my"].forEach(function(v){k.style.removeProperty(v);});}
function build(){if(pop)return pop;pop=el("div");pop.id="phxSkyPop";att(pop,{role:"dialog","aria-label":"The sky and the day",tabindex:"-1"});pop.hidden=true;
  D.body.appendChild(pop);
  pop.addEventListener("pointermove",function(e){if(e.pointerType!=="mouse"||reduced())return;var k=e.target.closest?e.target.closest(LEAN):null;
    if(k&&!pop.contains(k))k=null;if(k!==lk){unlean(lk);lk=k;}if(!k)return;lq={x:e.clientX,y:e.clientY};if(!lf)lf=W.requestAnimationFrame(lean);});
  pop.addEventListener("pointerleave",function(){unlean(lk);lk=null;});
  pop.addEventListener("pointerdown",function(e){var k=e.target.closest&&e.target.closest("button,summary");if(k&&(e.button==null||e.button===0))snd("keys",{event:e});});
  return pop;}
function motto(){var d=clockDate(parts()),rn=W.romanNum,ml=W.MONTHS_LA;
  if(typeof rn!=="function"||!Array.isArray(ml))return LATIN[season()];
  return rn(d.getDate())+" · "+ml[d.getMonth()]+" · "+rn(d.getFullYear())+" · "+LATIN[season()];}
var DAYN=["Sunday","Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],MONN=["January","February","March","April","May","June","July","August","September","October","November","December"];
function dateLine(){var d=clockDate(parts()),en=DAYN[d.getDay()]+" "+d.getDate()+" "+MONN[d.getMonth()]+" "+d.getFullYear(),s=en;
  try{var l=L();if(l&&typeof l.date==="function")s=l.date(en)||en;}catch(e){}
  s=s?s.charAt(0).toUpperCase()+s.slice(1):"";var z=zone()||deviceZone();return s+(z?" · "+zoneCity(z):"");}
function greetSig(){var k=shape();return [k,k?ownLine(k):"",current(),nameOf(current())].join("|");}
function greetEl(){var g=el("p","psky-greet"),k=shape(),line=k?ownLine(k):"",id=current();g.id="pskyGreet";g.setAttribute("data-sig",greetSig());
  if(line)g.appendChild(own_(el("span",null,line)));else g.appendChild(el("span",null,k?SHAPEL[k]:GREET));
  if(id&&WITH[id]){g.appendChild(own_(el("span",null,", ")));g.appendChild(el("span",null,WITH[id]));}
  else if(id){g.appendChild(own_(el("span",null," · "+nameOf(id))));}
  return g;}
function faceEl(){var id=current(),f=el("div","psky-face psky-rise");f.id="pskyFace";f.style.setProperty("--i","1");f.setAttribute("data-sky",skyOf(id));
  f.appendChild(medal(glyphOf(id),"psky-big"));
  var fw=el("div","psky-fw");fw.appendChild(own_(att(el("div","psky-time",hm()),{id:"pskyTime"})));fw.appendChild(own_(att(el("div","psky-date",dateLine()),{id:"pskyDate"})));
  f.appendChild(fw);f.appendChild(greetEl());var v=el("p","psky-vibe",vibe());v.id="pskyVibe";v.setAttribute("data-en",vibe());f.appendChild(v);return f;}

function face(){if(!pop)return;if(pop.__drawn&&pop.__sky!==current()){draw();return;}var set=function(i,v){var e=D.getElementById(i);if(e&&e.textContent!==v)e.textContent=v;};
  set("pskyTime",hm());set("pskyDate",dateLine());var m=D.getElementById("pskyMotto");if(m&&m.textContent!==motto())m.textContent=motto();
  var g=D.getElementById("pskyGreet");if(g&&g.getAttribute("data-sig")!==greetSig())g.parentNode.replaceChild(greetEl(),g);
  var v=D.getElementById("pskyVibe");if(v&&v.getAttribute("data-en")!==vibe()){v.textContent=vibe();v.setAttribute("data-en",vibe());}
  paintClep();}
function paintClep(){var b=D.getElementById("pskyClep");if(!b)return;var l=b.querySelector(".psky-left"),r=running(),s="";
  if(r){var m=Math.ceil(r.remaining/60);s=r.phase==="focus"?(m+" min left"):("break, "+m+" min");}
  if(l&&l.getAttribute("data-en")!==s){l.textContent=s;l.setAttribute("data-en",s);}}
function clepEl(){var b=el("button","psky-row psky-rise");b.type="button";b.id="pskyClep";b.style.setProperty("--i","2");
  b.innerHTML=svg(CLEP,1.8);b.appendChild(el("span",null,"Open Clepsydra"));b.appendChild(el("span","psky-left"));
  b.addEventListener("click",function(){close(false);try{var f=D.getElementById("fabTimer");if(f)f.click();}catch(e){}});return b;}
function tile(id,name,words,tip,glyph,on,i,remove,ownName,sky){var c=el("div","psky-cell psky-rise");c.style.setProperty("--i",String(3+i));
  var k=el("button","psky-tile");k.type="button";k.id="psky-"+(id||"none");att(k,{"aria-pressed":on?"true":"false","data-tip":tip||null,"data-sky":sky||"none"});
  k.appendChild(medal(glyph));var tt=el("span","psky-tt"),b=el("b",null,name);if(ownName)own_(b);tt.appendChild(b);
  var sm=el("small");words.forEach(function(w,j){if(j)sm.appendChild(own_(el("span",null," · ")));sm.appendChild(el("span",null,w));});tt.appendChild(sm);k.appendChild(tt);
  k.addEventListener("click",function(){var go=on&&id?"":id;setSky(go);snd(go?"confirm":"paper");draw(k.id);});
  c.appendChild(k);if(!remove)return c;
  k.addEventListener("contextmenu",function(e){e.preventDefault();removeSky(id);snd("paper");draw("pskyTiles");});
  var x=el("button","psky-x");x.type="button";att(x,{"aria-label":remove,"data-tip":remove});x.innerHTML=svg(XMARK,2.4);
  x.addEventListener("click",function(e){e.stopPropagation();removeSky(id);snd("paper");draw("pskyTiles");});c.appendChild(x);return c;}
function skiesEl(){var cur=current(),hd=hidden(),i=0,s=el("section","psky-part");s.id="pskySkies";
  s.appendChild(el("div","psky-gh","The sky"));var g=el("div","psky-tiles");g.id="pskyTiles";att(g,{role:"group","aria-label":"The sky"});
  g.appendChild(tile("","No sky",["Your own look"],"No sky: Phaistos keeps the look you set in Settings",G.clear,!cur,i++,null,false,"none"));
  IDS.forEach(function(id){if(hd.indexOf(id)>=0)return;g.appendChild(tile(id,NAMES[id],lookWords(LOOK[id]),lookTip(LOOK[id]),G[id],cur===id,i++,"Remove this sky",false,id));});
  own().forEach(function(o){var lk=MOODS[o.mood]||MOODS.calm;g.appendChild(tile(o.id,o.label,[MOODN[o.mood]||"Calm"],lookTip(lk),MG[o.mood]||MG.calm,cur===o.id,i++,"Delete this sky",true,MOODSKY[o.mood]||"calm"));});
  s.appendChild(g);s.appendChild(el("p","psky-tip","Press a sky to wear it, and press it again to let it go. Its × or a right click removes it from the list."));
  if(hd.length){var r=el("button","psky-small","Restore removed skies");r.type="button";r.id="pskyRestore";
    r.addEventListener("click",function(){SK().hidden=[];save();snd("paper");draw("pskyTiles");});s.appendChild(r);}
  return s;}
function seg(id,label,opts,val,on){var g=el("div","psky-seg");g.id=id;att(g,{role:"radiogroup","aria-label":label});
  opts.forEach(function(o){var b=el("button","psky-opt",o[1]);b.type="button";att(b,{role:"radio","aria-checked":o[0]===val?"true":"false","data-v":o[0]});
    b.addEventListener("click",function(){if(b.getAttribute("aria-checked")==="true")return;[].forEach.call(g.children,function(x){x.setAttribute("aria-checked",x===b?"true":"false");});on(o[0]);});
    g.appendChild(b);});
  g.addEventListener("keydown",function(e){if(e.key!=="ArrowRight"&&e.key!=="ArrowLeft")return;var bs=[].slice.call(g.children),i=bs.indexOf(D.activeElement);if(i<0)return;e.preventDefault();
    var j=(i+(e.key==="ArrowRight"?1:bs.length-1))%bs.length;bs[j].focus();bs[j].click();});
  return g;}
function fold(id,title,now,kids,i){var d=el("details","psky-fold psky-rise");d.id=id;d.style.setProperty("--i",String(i));if(OPEN[id])d.open=true;
  var s=el("summary");s.appendChild(el("span",null,title));if(now){var n=el("span","psky-now");n.appendChild(now);s.appendChild(n);}
  var c=el("span","psky-chev");c.innerHTML=svg(CHEV,2);s.appendChild(c);d.appendChild(s);
  var b=el("div","psky-in");kids.forEach(function(k){if(k)b.appendChild(k);});d.appendChild(b);
  d.addEventListener("toggle",function(){OPEN[id]=d.open;snd("paper");});return d;}
var OPEN={};
function ownEl(i){var mood="calm",inp=el("input","psky-field");inp.id="pskyOwnIn";att(inp,{type:"text",maxlength:"24",autocomplete:"off",spellcheck:"true",
    placeholder:"Your own sky (mist, snow…)","aria-label":"Name your own sky"});
  var add=el("button","psky-small","Add");add.type="button";add.id="pskyOwnAdd";
  function go(){var o=addOwn(inp.value,mood);if(!o){inp.focus();return;}inp.value="";setSky(o.id);snd("confirm");draw("psky-"+o.id);}
  add.addEventListener("click",go);inp.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();go();}});
  var row=el("div","psky-pair");row.appendChild(inp);row.appendChild(add);
  return fold("pskyOwn","Your own sky",null,[row,el("span","psky-l","Its mood"),
    seg("pskyOwnMood","Its mood",[["calm","Calm"],["bright","Bright"],["dark","Dark"],["cosy","Cosy"]],mood,function(v){mood=v;}),
    el("p","psky-tip","Calm slows the motion. Bright is Day. Dark is Night and calm. Cosy is Night.")],i);}
function whenEl(i){var S=SK(),chosen=SEASONS.indexOf(S.season)>=0;
  var sSeg=seg("pskySeason","The season",[["auto","Auto"]].concat(SEASONS.map(function(s){return [s,SEASONN[s]];})),chosen?S.season:"auto",
    function(v){SK().season=v==="auto"?"":v;save();draw("pskySeason");});
  var tip=el("p","psky-tip");tip.id="pskySeasonTip";
  if(chosen)tip.textContent="Chosen by you. Auto would follow the month and the hemisphere.";
  else{tip.appendChild(el("span",null,"Auto follows the month and the hemisphere."));tip.appendChild(own_(el("span",null," ")));tip.appendChild(el("span",null,"Now:"));
    tip.appendChild(own_(el("span",null," ")));tip.appendChild(el("span",null,SEASONN[season()]));}
  var sel=own_(el("select","psky-field"));sel.id="pskyCountry";att(sel,{"aria-label":T("The country")});
  var o0=el("option",null,T("Choose…"));o0.value="";sel.appendChild(o0);
  countries().forEach(function(c){var o=el("option",null,c[1]);o.value=c[0];sel.appendChild(o);});var oo=el("option",null,T("Other"));oo.value="other";sel.appendChild(oo);
  sel.value=CN_EN[S.country]||S.country==="other"?S.country:"";
  sel.addEventListener("change",function(){var v=sel.value,c=countryOf(v);SK().country=v;if(c)SK().hemi=c[1];save();draw("pskyCountry");});
  var hSeg=seg("pskyHemi","The hemisphere",[["north","Northern"],["south","Southern"]],S.hemi==="south"?"south":"north",function(v){SK().hemi=v;save();draw("pskyHemi");});
  var c=countryOf(S.country),use=null;
  if(c&&c[2]&&c[2]!==zone()&&zoneOk(c[2])){use=el("button","psky-small");use.type="button";use.id="pskyUseZone";
    use.appendChild(el("span",null,"Keep the time in this country"));use.appendChild(own_(el("span",null," ("+cname(c[0])+", "+hmOf(partsIn(c[2]))+")")));
    use.addEventListener("click",function(){setZone(c[2]);draw("pskyTz");});}
  var dz=deviceZone(),cur=zone(),zs=own_(el("select","psky-field"));zs.id="pskyTz";att(zs,{"aria-label":T("The time zone")});
  var od=el("option",null,T("This device")+(dz?" ("+zoneLabel(dz)+")":""));od.value="";zs.appendChild(od);
  var g1=el("optgroup");g1.label=T("Often chosen");ZONES.forEach(function(z){if(zoneOk(z)){var o=el("option",null,zoneLabel(z)+" · "+hmOf(partsIn(z)));o.value=z;g1.appendChild(o);}});zs.appendChild(g1);
  var rest=allZones().filter(function(z){return ZONES.indexOf(z)<0;});if(cur&&ZONES.indexOf(cur)<0&&rest.indexOf(cur)<0)rest.unshift(cur);
  if(rest.length){var g2=el("optgroup");g2.label=T("Every time zone");rest.forEach(function(z){var o=el("option",null,zoneLabel(z));o.value=z;g2.appendChild(o);});zs.appendChild(g2);}
  zs.value=cur;zs.addEventListener("change",function(){setZone(zs.value);draw("pskyTz");});
  var now=el("span");now.appendChild(el("span",null,SEASONN[season()]));if(cur){now.appendChild(own_(el("span",null," · "+zoneCity(cur))));}
  return fold("pskyWhen","The season and the place",now,[el("span","psky-l","The season"),sSeg,tip,
    att(el("label","psky-l","The country"),{"for":"pskyCountry"}),sel,el("span","psky-l","The hemisphere"),hSeg,
    el("p","psky-tip","The country sets the hemisphere, and the hemisphere turns the Auto season."),
    att(el("label","psky-l","The time zone"),{"for":"pskyTz"}),zs,use,el("p","psky-tip","The time in the top bar keeps this zone.")],i);}
function setZone(z){SK().tz=zoneOk(z)?z:"";save();try{if(typeof W.supClock==="function")W.supClock();}catch(e){}paintPill();}
function shapeEl(i){var k=shape();
  var sg=seg("pskyShape","The shape of today",[["","None"]].concat(SHAPE_IDS.map(function(s){return [s,SHAPEN[s]];})),k,function(v){SK().shape=v?{d:dayKey(),v:v}:{d:"",v:""};save();face();
    var n=D.querySelector("#pskyDay .psky-now");if(n){n.textContent="";if(v)n.appendChild(el("span",null,SHAPEN[v]));}});
  var rows=SHAPE_IDS.map(function(s){var inp=own_(el("input","psky-field"));inp.id="pskyLine-"+s;att(inp,{type:"text",maxlength:"120",autocomplete:"off",spellcheck:"true",
      placeholder:T(SHAPEL[s]),"aria-label":T(SHAPEN[s])});inp.value=ownLine(s);
    inp.addEventListener("input",function(){var o={},cur=SK().lines,v=inp.value.replace(/\s+/g," ").trim().slice(0,120);
      if(cur&&typeof cur==="object")for(var q in cur)if(SHAPE_IDS.indexOf(q)>=0&&typeof cur[q]==="string")o[q]=cur[q];
      if(v)o[s]=v;else delete o[s];SK().lines=o;save();face();});
    var lb=el("label","psky-line");lb.appendChild(el("span",null,SHAPEN[s]));lb.appendChild(inp);return lb;});
  var ls=el("details","psky-lines");ls.id="pskyLines";if(OPEN.pskyLines)ls.open=true;ls.addEventListener("toggle",function(){OPEN.pskyLines=ls.open;});
  ls.appendChild(el("summary",null,"Your own line for each shape of day"));ls.appendChild(el("p","psky-tip","Leave a line blank to keep the original."));rows.forEach(function(r){ls.appendChild(r);});
  var now=el("span");if(k)now.appendChild(el("span",null,SHAPEN[k]));
  return fold("pskyDay","The shape of today",now,[el("p","psky-tip","The line that greets you today. It lasts until midnight."),sg,ls],i);}
function lookEl(i){var w=el("div","psky-look psky-rise");w.style.setProperty("--i",String(i));
  var lb=el("label","psky-sw"),c=el("input");c.type="checkbox";c.id="pskyLook";c.checked=SK().look!==false;
  c.addEventListener("change",function(){SK().look=c.checked;save();setSky(current());draw("pskyLook");});
  var tr=el("span","psky-track");tr.setAttribute("aria-hidden","true");lb.appendChild(c);lb.appendChild(tr);lb.appendChild(el("span",null,"The sky sets Day or Night and the motion"));
  w.appendChild(lb);w.appendChild(el("p","psky-tip","Letting the sky go gives back the look you had. A sky never changes the motion while Motion is Minimal, and a look you choose yourself is kept."));
  return w;}
function draw(fid){if(!pop)return;var top=pop.scrollTop,act=D.activeElement,keep=fid||(act&&pop.contains(act)&&act.id)||"";
  if(pop.__drawn)pop.classList.add("psky-drawn");   
  pop.textContent="";
  var m=own_(el("div","psky-motto psky-rise",motto()));m.id="pskyMotto";m.setAttribute("aria-hidden","true");pop.appendChild(m);
  pop.appendChild(faceEl());pop.appendChild(clepEl());pop.appendChild(skiesEl());
  var n=4+IDS.length+own().length;pop.appendChild(ownEl(n++));pop.appendChild(whenEl(n++));pop.appendChild(shapeEl(n++));pop.appendChild(lookEl(n++));
  var f=el("div","psky-foot"),d=el("button","psky-done","Done");d.type="button";d.id="pskyDone";d.addEventListener("click",function(){close(true);});f.appendChild(d);pop.appendChild(f);
  paintClep();pop.scrollTop=top;
  if(pop.__drawn&&keep){var k=D.getElementById(keep);if(k&&pop.contains(k)){try{k.focus({preventScroll:true});}catch(e){}}}
  pop.__drawn=true;pop.__sky=current();}

function place(k){var r=k.getBoundingClientRect(),vw=W.innerWidth||D.documentElement.clientWidth,vh=W.innerHeight||D.documentElement.clientHeight;
  pop.style.maxHeight="";pop.style.visibility="hidden";pop.hidden=false;pop.classList.remove("psky-open","psky-shut");
  var h=pop.offsetHeight,w=pop.offsetWidth,below=vh-r.bottom-16,above=r.top-16,up=h>below&&above>below,room=up?above:below;
  if(h>room){pop.style.maxHeight=Math.max(220,Math.floor(room))+"px";h=pop.offsetHeight;}
  var top=up?Math.max(8,r.top-8-h):Math.min(vh-8-h,r.bottom+8),left=(r.left+r.width/2>vw/2)?r.right-w:r.left;left=Math.max(8,Math.min(vw-8-w,left));
  pop.style.top=Math.round(top)+"px";pop.style.left=Math.round(left)+"px";
  pop.style.transformOrigin=Math.round(Math.max(12,Math.min(w-12,r.left+r.width/2-left)))+"px "+(up?"100%":"0");pop.style.visibility="";}
function open(k,byKey){k=k||wire();if(!k)return;build();clearTimeout(shutT);from=k;pop.__drawn=false;pop.classList.remove("psky-drawn");OPEN={};draw();place(k);pop.scrollTop=0;
  if(!reduced()){void pop.offsetWidth;pop.classList.add("psky-open");}
  k.setAttribute("aria-expanded","true");snd("cards");
  setTimeout(function(){if(!isOpen())return;var on=byKey?(pop.querySelector('.psky-tile[aria-pressed="true"]')||pop.querySelector(".psky-tile")):pop;if(on)try{on.focus({preventScroll:true});}catch(e){}},40);}
function close(back){if(!pop||pop.hidden)return;var k=from;if(k)k.setAttribute("aria-expanded","false");
  if(back&&k&&k.isConnected)try{k.focus({preventScroll:true});}catch(e){}
  if(reduced()||pop.classList.contains("psky-shut")){pop.hidden=true;pop.classList.remove("psky-open","psky-shut");return;}
  pop.classList.remove("psky-open");void pop.offsetWidth;pop.classList.add("psky-shut");clearTimeout(shutT);
  shutT=setTimeout(function(){pop.hidden=true;pop.classList.remove("psky-shut");},160);}
function toggle(k,byKey){if(isOpen())close(true);else open(k,byKey);}
D.addEventListener("keydown",function(e){if(e.key==="Escape"&&isOpen()){e.stopPropagation();e.preventDefault();close(true);}},true);
D.addEventListener("pointerdown",function(e){if(!isOpen())return;var t=e.target,p=pill();if(t&&t.closest&&(t.closest("#phxSkyPop")||(p&&p.contains(t))))return;close(false);},true);
W.addEventListener("resize",function(){if(isOpen()&&from&&from.isConnected&&!from.hidden)place(from);else if(isOpen())close(false);});

W.addEventListener("ing-lang",function(){if(isOpen()){draw();if(from)place(from);}paintPill();});


function fresh(r){if(isOpen())draw();return r;}
W.PhxSkyDay={open:function(){open();},close:function(){close(false);},set:function(id){return fresh(setSky(id));},current:current,name:nameOf,look:lookOf,season:season,vibe:vibe,
  time:hm,zone:zone,setZone:setZone,shape:shape,remove:function(id){return fresh(removeSky(id));},add:function(l,m){return fresh(addOwn(l,m));},ids:IDS.slice(),isOpen:isOpen};
function start(){wire();paintPill();schedule();}
if(D.readyState==="loading")D.addEventListener("DOMContentLoaded",start);else start();
})();

<script>
/* ============ THE WEB SEARCH, DEPENDABLE (Phaistos 4.07, 30 December 2026) ============
   Her words (30 December 2026), of the web search in the Chat and Code pages: "are stil giving me some issues and are not working
   properly. Please make the fix for that really important problem".
   What was found, end to end (the real page; the computer apps' own relay code carrying each request; a stand-in model keeping what it
   was given), on 30 December 2026:
   - A follow-up was searched by its own words alone: "When was it rebuilt, and by whom?", asked after a question on the Temple of Concord,
     found pages on Jerusalem's walls. Now a question that points back ("it", "that", "the other") or is a bare fragment ("and tomorrow?"),
     with no name of its own, is searched together with the subject of the question before it.
   - The model was given three results with their snippets only, which seldom hold the answer. Now the pages the model is given are read,
     all at once (three; four for Research; eight seconds at most), and the passages that answer the question go with each; a page that
     refuses to be read keeps its snippet.
   - Wikipedia failing alone put "Part of the search did not answer" on every reply, though DuckDuckGo had answered. Now a note is shown
     only when the main search itself failed.
   - DuckDuckGo asks, at random, to confirm that a person is searching, and once its connection was reset; either ended the search, for a
     reset of the full page was never followed by the light page. Now any failure moves on: the full page, the light page, then both once
     more after a short pause; and a search made in the last ten minutes is used again rather than asked again.
   - Wikipedia was searched with the whole sentence; now by its key words.
   - With a web search the model was asked to say "an unvetted website" in each sentence resting on one: right for scholarly work, wrong
     for the weather or a line of code. With no scholarly source in the list it is asked to answer plainly from the sources by number.
   Chat and Code share this path, so both are mended. The same words go to the same services as before; nothing else is sent. */
(function(){
  var W=window;
  if(typeof webSearch!=="function"||typeof netFetch!=="function"||typeof webAugment!=="function"||typeof searchQuery!=="function")return;
  function mode(){try{return typeof netMode==="function"?netMode():"web";}catch(e){return "web";}}
  function wait(ms){return new Promise(function(r){setTimeout(r,ms);});}
  function within(p,ms){return Promise.race([p,wait(ms).then(function(){throw new Error("no answer in time");})]);}
  var STOP=("a about above after again against all also am an and any are aren't as at be because been before being below between both but by can can't "
    +"could couldn't did didn't do does doesn't doing don't down during each few for from further get gets give had hadn't has hasn't have haven't having "
    +"he he'd he'll he's her here here's hers herself him himself his how how's i i'd i'll i'm i've if in into is isn't it it's its itself just know "
    +"let's like me more most mustn't my myself need no nor not now of off on once only or other ought our ours ourselves out over own please same "
    +"say shan't she she'd she'll she's should shouldn't show so some such tell than that that's the their theirs them themselves then there there's "
    +"these they they'd they'll they're they've this those through to too under until up very want was wasn't we we'd we'll we're we've were weren't "
    +"what what's when when's where where's which while who who's whom why why's will with won't would wouldn't you you'd you'll you're you've your "
    +"yours yourself yourselves find search look online web internet google answer question explain").split(" ");
  var STOPSET={};STOP.forEach(function(w){STOPSET[w]=1;});
  function toks(s){return String(s||"").replace(/[\u2018\u2019]/g,"'").split(/[^\p{L}\p{N}'+#.-]+/u).map(function(w){return w.replace(/^[.'-]+|[.'-]+$/g,"");}).filter(Boolean);}
  function content(s){return toks(s).filter(function(w){return !STOPSET[w.toLowerCase()]&&(w.length>1||/\d/.test(w));});}
  /* a question that leans on the ones before it: few words of its own, or a word that points back */
  var POINT=/(^|[^\p{L}])(it|its|it's|they|them|their|this|that|these|those|he|him|his|she|her|there|then|same|one|ones|else|instead|what about|how about|and the|the other)([^\p{L}]|$)/iu;
  function prevAsked(rec){var out=[];try{var ms=curMsgs()||[],i=ms.lastIndexOf(rec);if(i<0)i=ms.length;
      for(var k=i-1;k>=0&&out.length<3;k--){var m=ms[k];if(m&&m.role==="me"&&typeof m.text==="string"&&m.text.trim())out.push(m.text);}}catch(e){}
    return out;}
  function subjectOf(rec){var asked=prevAsked(rec);
    for(var i=0;i<asked.length;i++){var cw=content(asked[i]);
      if(cw.some(function(w){return /^\p{Lu}/u.test(w);})||cw.length>=3)return cw.slice(0,8).join(" ");}
    return "";}
  var baseQuery=searchQuery;
  /* a name of its own (a capital inside the question, or a word in capitals) makes a question stand alone */
  function named(q){var t=toks(q);return t.slice(1).some(function(w){return /^\p{Lu}/u.test(w)&&!STOPSET[w.toLowerCase()];})||(t[0]&&/^\p{Lu}{2,}/u.test(t[0]));}
  searchQuery=function(rec){var q=baseQuery.apply(this,arguments);if(!q||!rec)return q;
    try{var own=content(q),nm=named(q);
      if(!nm&&((POINT.test(q)&&own.length<=8)||own.length<=2)){var subj=subjectOf(rec);
        if(subj){var low=q.toLowerCase(),add=subj.split(" ").filter(function(w){return low.indexOf(w.toLowerCase())<0;}).join(" ");
          if(add)q=(add+" "+q).slice(0,240);}}}catch(e){}
    return q;};
  try{W.searchQuery=searchQuery;}catch(e){}
  /* DuckDuckGo, asked in turn on its full page and its light page, and once more on both after a short pause: any failure (a refusal,
     its request to confirm a person, a connection reset or cut off, an empty page) moves on to the next, instead of ending the search.
     The form, the names and the reading are those of the search of 22 December 2026 (Phaistos 3.64). */
  function me(){return "Phaistos/"+(typeof W.PHX_VERSION==="string"?W.PHX_VERSION:"")+" (The Offline Project; local model app)";}
  function heads(more){var h={"Accept-Language":navigator.language||"en"};if(mode()!=="web")h["User-Agent"]=me();
    for(var k in more)if(Object.prototype.hasOwnProperty.call(more,k))h[k]=more[k];return h;}
  var BOT="DuckDuckGo asked to confirm that a person is searching, which an app cannot do";
  function refused(r,t){return r.status===202||/anomaly-modal|bots use DuckDuckGo/i.test(t);}
  function where(href){var url=String(href||""),m=/[?&]uddg=([^&]+)/.exec(url);
    if(m){try{url=decodeURIComponent(m[1]);}catch(e){return "";}}
    if(/^\/\//.test(url))url="https:"+url;
    return (/^https?:\/\//i.test(url)&&!/duckduckgo\.com\/y\.js/.test(url))?url:"";}
  function txt(el){return el?String(el.textContent||"").replace(/\s+/g," ").trim():"";}
  function readFull(t,n){var doc=new DOMParser().parseFromString(t,"text/html"),out=[];
    doc.querySelectorAll(".result").forEach(function(div){if(out.length>=n||/\bresult--ad\b/.test(div.className))return;
      var a=div.querySelector("a.result__a");if(!a)return;var url=where(a.getAttribute("href"));
      if(url)out.push({title:txt(a),url:url,snippet:txt(div.querySelector(".result__snippet"))});});
    return out;}
  function readLite(t,n){var doc=new DOMParser().parseFromString(t,"text/html"),out=[];
    doc.querySelectorAll("a.result-link").forEach(function(a){if(out.length>=n)return;var url=where(a.getAttribute("href"));if(!url)return;
      var row=a.closest("tr"),sn=null;
      for(var r=row&&row.nextElementSibling,i=0;r&&i<3&&!sn;r=r.nextElementSibling,i++){if(r.querySelector("a.result-link"))break;sn=r.querySelector(".result-snippet");}
      out.push({title:txt(a),url:url,snippet:txt(sn)});});
    return out;}
  function ask(lite,q,n){
    return netFetch(lite?"https://lite.duckduckgo.com/lite/":"https://html.duckduckgo.com/html/",{method:"POST",headers:heads({"Accept":"text/html","Content-Type":"application/x-www-form-urlencoded"}),body:"q="+encodeURIComponent(q),timeout:15})
      .then(function(r){return r.text().then(function(t){
        if(refused(r,t))throw new Error(BOT);
        if(!r.ok)throw new Error("DuckDuckGo answered "+r.status);
        var got=lite?readLite(t,n):readFull(t,n);
        if(!got.length&&!/No (more )?results|No results found/i.test(t))throw new Error("DuckDuckGo's page could not be read");
        return got;});});}
  W.ddgSearch=function(q,n){var why=[];
    function step(lite,pause){return function(prev){if(prev&&prev.length)return prev;
      return (pause?wait(pause):Promise.resolve()).then(function(){return ask(lite,q,n);}).catch(function(e){why.push(String(e&&e.message||e));return null;});};}
    return step(false,0)(null).then(step(true,0)).then(step(false,1300)).then(step(true,0)).then(function(got){
      if(got)return got;
      var last=why[why.length-1]||"no answer";throw new Error(why.indexOf(BOT)>=0&&why.every(function(w){return w===BOT;})?BOT:last);});};
  try{ddgSearch=W.ddgSearch;}catch(e){}
  /* Wikipedia searched by the question's own words of substance, not its whole sentence ("What is the capital of Australia?" found the
     article "Question") */
  var baseWiki=W.wikiSearch||(typeof wikiSearch==="function"?wikiSearch:null);
  if(baseWiki){W.wikiSearch=function(q,n){var k=content(q).join(" ");return baseWiki(k.length>=3?k:q,n);};try{wikiSearch=W.wikiSearch;}catch(e){}}
  /* the passages of a page that answer the question: the page cut into pieces of a few lines, each scored by the question's words */
  function keys(q){var seen={},out=[];content(q).forEach(function(w){var k=w.toLowerCase().replace(/(ies)$/,"y").replace(/([^s])s$/,"$1");if(k.length>2&&!seen[k]){seen[k]=1;out.push(k);}});return out;}
  var WANTSNUM=/\b(when|what time|hours|open|opening|close|closing|date|year|how much|how many|price|cost|population|temperature|forecast|weather|score|result|height|distance|age|born|died)\b/i;
  function passages(text,q,max){var k=keys(q),lines=String(text||"").split(/\n+/),chunks=[],cur="";
    lines.forEach(function(l){l=l.trim();if(!l)return;cur=cur?cur+"\n"+l:l;if(cur.length>=320){chunks.push(cur);cur="";}});if(cur)chunks.push(cur);
    if(!chunks.length)return "";
    var num=WANTSNUM.test(q);
    var sc=chunks.map(function(c,i){var low=c.toLowerCase(),s=0;k.forEach(function(w){if(low.indexOf(w)>=0)s+=1;});if(num&&/\d/.test(c))s+=0.5;return {i:i,c:c,s:s};});
    var best=sc.filter(function(x){return x.s>=Math.min(1,k.length);}).sort(function(a,b){return (b.s-a.s)||(a.i-b.i);});
    var pick=[],len=0;
    for(var j=0;j<best.length&&len<max;j++){pick.push(best[j]);len+=Math.min(best[j].c.length,700)+1;}
    if(!pick.length)pick=sc.slice(0,2);
    pick.sort(function(a,b){return a.i-b.i;});
    return pick.map(function(x){return x.c.length>700?x.c.slice(0,700)+"…":x.c;}).join("\n…\n").slice(0,max);}
  var SKIP=/(^|\.)(youtube\.com|youtu\.be|x\.com|twitter\.com|facebook\.com|instagram\.com|tiktok\.com|linkedin\.com|pinterest\.[a-z.]+|reddit\.com|quora\.com)$/i;
  function host(u){try{return new URL(u).hostname.toLowerCase();}catch(e){return "";}}
  var CURBOT=null;
  function readTop(res,q,k){
    var picks=res.filter(function(x){return x&&x.url&&!SKIP.test(host(x.url))&&!/\.pdf($|[?#])/i.test(x.url);}).slice(0,k);
    if(!picks.length||typeof fetchPageText!=="function")return Promise.resolve();
    try{if(CURBOT){CURBOT.status="🌐 Reading the best "+(picks.length===1?"page":picks.length+" pages")+"…";if(typeof renderChatLive==="function")renderChatLive(CURBOT);}}catch(e){}
    return Promise.all(picks.map(function(x){return within(fetchPageText(x.url,60000),8000).then(function(t){var p=passages(t,q,1400);if(p&&p.length>120)x.page=p;},function(){});}));}
  /* the search, kept ten minutes; the pages read only for a reply (not for the Career pages' quick lookups) */
  var CACHE={},READ=0;
  var baseWeb=webSearch;
  webSearch=function(q,n){var read=READ;READ=0;var key=String(q)+"\u0001"+n,hit=CACHE[key];
    var got=(hit&&Date.now()-hit.at<600000)?Promise.resolve(JSON.parse(hit.json)):baseWeb(q,n).then(function(res){
      var main=res.some(function(x){return x&&x.url&&!/(^|\.)wikipedia\.org$/i.test(host(x.url));});
      var out=res.slice();
      if(res.partial&&!main)out.partial=res.partial;          // the main search failed: say so; a helper alone failing is not worth a note
      try{if(main&&res.length)CACHE[key]={at:Date.now(),json:JSON.stringify(out)};}catch(e){}
      return out;});
    if(!read||mode()==="web")return got;
    return got.then(function(res){return readTop(res,q,read).then(function(){return res;});});};
  try{W.webSearch=webSearch;}catch(e){}
  /* a reply's web step: the pages read; with no scholarly source, plain words for the model */
  var OLD=" Prefer the peer-reviewed sources; when a point rests only on a preprint, an encyclopaedia, a news report or an unvetted website, say so in the sentence.";
  var NEW=" Answer plainly from these sources where they help; for a date, a figure or a claim someone might dispute, say in the sentence which source it comes from, and make clear which parts of your answer come from your own knowledge.";
  var baseAug=webAugment;
  webAugment=function(rec,bot){READ=rec&&rec.web==="research"?4:3;CURBOT=bot||null;var p;
    try{p=baseAug.apply(this,arguments);}finally{READ=0;}
    return Promise.resolve(p).then(function(res){CURBOT=null;
      if(res&&typeof res.context==="string"&&res.sources&&!res.sources.some(function(x){return x&&x.kind==="scholarly";})&&res.context.indexOf(OLD)>=0)
        res.context=res.context.replace(OLD,NEW);
      return res;},function(e){CURBOT=null;throw e;});};
  try{W.webAugment=webAugment;}catch(e){}
  try{W.__phxSearch407="ok";}catch(_){}
})();
</script>

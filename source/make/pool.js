/* PHAISTOS · THE POOL: STILL WATER, THE SKY AND THE REAL OUTLINE OF CRETE (Phaistos 3.15, 1 December 2026; her preview, approved: "Everything else looks great, commit and push it to the app please")
   Her words (1 December 2026): "I want you to elevate Phaistos' pages 3D headers landscapes designs as well as their animation match
   Ingenium's pages. I want full and absolute parity with Ingenium's pages. Here is the recipe for Ingenium's 3D header as well as the
   standalone HTML, I want you to use them as reference". Then, of a terrain traced from elevation data: "This looks like crap!"
   So this is Vesta's own pool (Ingenium's Focus head, r291: the shader she approved, its water, its swell and rings, its sky, its clouds,
   its stars, its northern lights, its mist and its light), copied into Phaistos as Phaistos's own code and made Phaistos's: its colours
   (Light blue and Blush, by day and by night), the far shore drawn from the real outline of the land seen from the palace of Phaistos
   (Mount Ida with its snow, the Asterousia, the Gulf of Messara), by night the Milky Way and a young moon, and its own instruments: on
   Home the Golden Tripod standing on a stone in the water, on the other pages the medallion mirrored in the water.
   PhxPool.make(canvas, opts) -> {draw(t), resize(), look(night, pal, aurora), camera(c), stone(s), medal(m), ring(x, z, amp, t), dispose()}
   PhxPool.head(host, kind) -> {cv, draw(t)}: a page's head: the pool behind its words, its instrument mirrored in it (runtime.js)
   WebGL 1 and GLSL ES 1.0, so older devices draw it too.
   3.35 (8 December 2026): Babylon across the water on Home. Her words: "please prioritise the Ingenium and most importantly Phaistos 3D
   headers landscapes of the ancient cities and their navigable landscapes FINALLY added to the Phaistos app", and of the city's preview:
   "continue to refine Babylon with richer houses, moving the gardens and creating the night version of this beautiful sapphire city".
   The city is a real 3D model rendered in Blender (cities/babylon6.py) as a panorama seen from across the river, carried as grey planes
   (W.PHX_CITY, pack_city.py: brightness, colour differences, coverage and nearness), and drawn here on the far shore of Home's own water:
   the head's sky above it, its own water before it mirroring it (each point of the mirror found from the nearness, as the eye stands),
   the hills of Crete laid down to a flat plain behind it, the head's own haze in each of the four looks. Dragged across the water it is
   looked along (the eye walks round the tripod, the city and the sun stay where they are); it never moves on its own or under a passing
   pointer (her words, of an earlier head: "the landscape's floor moves on the Welcome card and its throwing me off"). By night: its lamps,
   glowing stars, a shooting star now and then, and faint northern lights in green, teal and rose (never purple); 4.04 (Babylon
   refined, the sapphire night): the northern lights fainter over the city (0.15), so the stars and the Milky Way lead, the Milky Way richer. */
(function (W) {
  "use strict";
  var D = W.document;

  /* each look's colours (in the shader's own light, before its tone curve): Vesta's are violet and pearl; these are Phaistos's */
  var LOOKS = {
    sky_day: { skyA: [1.0, 0.99, 0.975], skyB: [0.40, 0.64, 1.0], glow: [1.0, 0.93, 0.84], hillA: [0.66, 0.77, 0.94], hillN: [0.55, 0.66, 0.84],
      deep: [0.34, 0.55, 0.85], mist: [0.97, 0.985, 1.0], stone: [0.94, 0.91, 0.85], amb: [0.44, 0.48, 0.56], sun: [1.0, 0.98, 0.95], rim: [0.92, 0.95, 1.0],
      snow: [1.0, 1.0, 1.0], star: [1.0, 1.0, 1.0], way: [0.78, 0.84, 0.98], cloudA: [0.93, 0.95, 1.0], cloudB: [1.0, 1.0, 1.0] },
    sky_night: { skyA: [0.11, 0.19, 0.36], skyB: [0.012, 0.025, 0.07], glow: [0.20, 0.32, 0.58], hillA: [0.075, 0.12, 0.23], hillN: [0.045, 0.075, 0.15],
      deep: [0.015, 0.03, 0.075], mist: [0.20, 0.30, 0.50], stone: [0.70, 0.72, 0.80], amb: [0.13, 0.16, 0.26], sun: [0.78, 0.84, 1.0], rim: [0.55, 0.68, 1.0],
      snow: [0.62, 0.70, 0.88], star: [0.96, 0.97, 1.0], way: [0.62, 0.70, 0.95], cloudA: [0.10, 0.16, 0.30], cloudB: [0.26, 0.36, 0.56] },
    /* 3.16: Blush by day as light and as soft as Light blue (her words, 2 December 2026: "The entire screen of the app gets this really intense
       pink tint on Blush Day mode and I hate it. I want you to remove the tint and match the Blush shade to the Light blue one on Day mode"):
       a pale rose dawn over pale water, where the water had held a strong pink; every rose kept clear of the purples (its hue near 345) */
    blush_day: { skyA: [1.0, 0.984, 0.98], skyB: [0.94, 0.80, 0.835], glow: [1.0, 0.93, 0.89], hillA: [0.93, 0.84, 0.8625], hillN: [0.86, 0.74, 0.77],
      deep: [0.88, 0.76, 0.79], mist: [1.0, 0.982, 0.984], stone: [0.97, 0.92, 0.90], amb: [0.55, 0.49, 0.505], sun: [1.0, 0.97, 0.95], rim: [1.0, 0.95, 0.96],
      snow: [1.0, 0.99, 0.99], star: [1.0, 1.0, 1.0], way: [0.99, 0.90, 0.925], cloudA: [0.99, 0.945, 0.955], cloudB: [1.0, 1.0, 1.0] },
    /* 3.36: Dark red by night calmed (her words, 9 December 2026: "The red tint on the water is really intense and looks a bit scary, please
       fix it"). The sky had been a strong crimson (#56131f at the horizon, a rose glow #7f273e) and the water took it whole. Now a deep wine
       dusk: rosewood at the horizon (#482e30), near black above, a warm lamp-lit glow low down (#62403a), and dark water (#110a0b); every
       colour about a quarter as saturated, its hue kept clear of the purples (between 350 and 10 degrees) */
    blush_night: { skyA: [0.2404, 0.1442, 0.1511], skyB: [0.0592, 0.0349, 0.0409], glow: [0.3515, 0.2094, 0.187], hillA: [0.1373, 0.0843, 0.0907], hillN: [0.0907, 0.0561, 0.0623],
      deep: [0.05, 0.029, 0.032], mist: [0.2896, 0.187, 0.1944], stone: [0.78, 0.71, 0.71], amb: [0.17, 0.12, 0.13], sun: [1.0, 0.90, 0.90], rim: [0.96, 0.76, 0.78],
      snow: [0.84, 0.76, 0.78], star: [1.0, 0.95, 0.92], way: [0.92, 0.80, 0.82], cloudA: [0.1236, 0.0779, 0.0843], cloudB: [0.2981, 0.1944, 0.2019] }
  };

  var VS = "attribute vec2 p;varying vec2 v;void main(){v=p*0.5+0.5;gl_Position=vec4(p,0.0,1.0);}";
  var FS = [
    "precision highp float;varying vec2 v;",
    "uniform float uT,uN,uAur,uWS,uSc,uAz0;uniform vec2 uRes,uC;uniform vec3 uCP,uF,uR,uU;uniform vec4 uSt,uSt2;uniform vec4 uRp[6];uniform vec4 uMed,uMed2;uniform vec4 uFire;uniform vec2 uFt[3];uniform float uFtOn;",
    "uniform sampler2D uProf,uMedT,uCY,uCC,uCA,uCD;uniform vec4 uCB,uCX,uCZ;uniform vec3 uCT;",
    "uniform vec3 cSkyA,cSkyB,cGlow,cHillA,cHillN,cDeep,cMist,cStone,cAmb,cSun,cRim,cSnow,cStar,cWay,cCloudA,cCloudB;uniform vec3 uL,uMoon,uMw;",
    "float h1(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}",
    "float vn(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);",
    "  return mix(mix(mix(h1(i),h1(i+vec3(1,0,0)),f.x),mix(h1(i+vec3(0,1,0)),h1(i+vec3(1,1,0)),f.x),f.y),mix(mix(h1(i+vec3(0,0,1)),h1(i+vec3(1,0,1)),f.x),mix(h1(i+vec3(0,1,1)),h1(i+vec3(1,1,1)),f.x),f.y),f.z);}",
    "float hn(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}",
    "float vn2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);return mix(mix(hn(i),hn(i+vec2(1.0,0.0)),f.x),mix(hn(i+vec2(0.0,1.0)),hn(i+vec2(1.0,1.0)),f.x),f.y);}",
    "float fbm(vec2 p){float s=0.0,a=0.5;for(int i=0;i<4;i++){s+=a*vn2(p);p=p*2.03+vec2(1.7,9.2);a*=0.5;}return s;}",
    /* the far shore: the real outline of the land from where the eye stands (its far range, and its nearer hills), from the grid of heights */
    "float dec(vec2 g){return (g.x*65280.0+g.y*255.0)/65535.0*0.34-0.03;}",
    "vec3 shore(float az){float u=fract((az+uAz0)/6.2831853);vec4 a=texture2D(uProf,vec2(u,0.25));vec4 b=texture2D(uProf,vec2(u,0.75));return vec3(dec(a.rg),dec(b.rg),a.b);}",
    /* 3.35: the city across the water. uCB: the band's half width, its lowest and highest elevation, the bearing of its middle (radians);
       uCX: on, the eye's height over the water (metres, as rendered), the nearness's scale, the haze's distance; uCZ: the shore's nearness
       at the middle, shooting stars, glowing stars. The bearing from the city's middle, and the band fading over its last 7 degrees. */
    "float cityD(float az){return mod(az+uAz0-uCB.w+3.14159265,6.2831853)-3.14159265;}",
    "float cityF(float d){return uCX.x*smoothstep(uCB.x,uCB.x-0.12,abs(d));}",
    "vec2 cityUV(float d,float el){return vec2(d/(2.0*uCB.x)+0.5,(uCB.z-el)/(uCB.z-uCB.y));}",
    /* its colour rebuilt from the grey planes (JPEG's own formulas), multiplied by its coverage */
    "vec4 cityRGBA(vec2 uv){float a=texture2D(uCA,uv).r;float Y=texture2D(uCY,uv).r;float vy=clamp(uv.y,0.004,0.996)*0.5;",
    "  float cb=texture2D(uCC,vec2(uv.x,vy)).r-0.5,cr=texture2D(uCC,vec2(uv.x,0.5+vy)).r-0.5;",
    "  return vec4(max(vec3(Y+1.402*cr,Y-0.344136*cb-0.714136*cr,Y+1.772*cb),0.0),a);}",
    /* 3.35: no pixel of a head in purple's hues (230 to 332 degrees), whatever mixes into it: moved to the nearest edge of them */
    "vec3 noPurple(vec3 c){float mx=max(c.r,max(c.g,c.b)),mn=min(c.r,min(c.g,c.b)),ch=mx-mn;if(ch<0.006)return c;float h;",
    "  if(mx==c.r)h=mod((c.g-c.b)/ch,6.0);else if(mx==c.g)h=(c.b-c.r)/ch+2.0;else h=(c.r-c.g)/ch+4.0;h*=60.0;",
    "  if(h<229.0||h>333.0)return c;if(h<281.0)return vec3(mn,mn+ch*0.2333,mx);return vec3(mx,mn,mn+ch*0.3667);}",
    "float stars(vec3 w){vec2 p=vec2(atan(w.x,-w.z)*70.0,asin(clamp(w.y,-1.0,1.0))*70.0);vec2 c=floor(p);vec2 f=fract(p)-0.5;float h=hn(c);if(h<0.84)return 0.0;",
    "  vec2 o=vec2(hn(c+3.1),hn(c+7.7))-0.5;float d=length(f-o*0.7);float tw=0.55+0.45*sin(uT*(0.8+h*3.0)+h*40.0);",
    "  return smoothstep(0.10,0.0,d)*tw*(0.35+0.65*(h-0.84)/0.16)+uCZ.z*step(0.955,h)*smoothstep(0.42,0.0,d)*0.16*tw;}",
    /* 3.35: a shooting star now and then over the city by night (two, every 17 and 29 seconds, each seen for under a second) */
    "float meteor(vec3 w){float d0=cityD(atan(w.x,-w.z)),el=asin(clamp(w.y,-1.0,1.0));float s=0.0;",
    "  for(int i=0;i<2;i++){float fi=float(i);float P=17.0+fi*12.0;float tt=uT+fi*5.3;float k=floor(tt/P);float t=tt-k*P;if(t>0.85)continue;",
    "    float sg=hn(vec2(k,fi+4.0))<0.5?-1.0:1.0;float an=0.45+0.5*hn(vec2(k+7.0,fi));vec2 dir=vec2(sg*cos(an),-sin(an));",
    "    vec2 hd=vec2((hn(vec2(k+1.3,fi))-0.5)*1.1-sg*0.12,0.20+0.22*hn(vec2(k+2.9,fi)))+dir*t*0.30;vec2 q=vec2(d0,el)-hd;",
    "    float along=-dot(q,dir);float across=abs(q.x*dir.y-q.y*dir.x);float L=0.10*smoothstep(0.0,0.25,t);",
    "    s+=smoothstep(0.0022,0.0,across)*step(0.0,along)*(1.0-smoothstep(0.0,L+0.0001,along))*(1.0-smoothstep(0.55,0.85,t))*(0.7+0.3*hn(vec2(k,fi)));}",
    "  return s;}",
    /* Vesta's northern lights, its full spectrum (her choice for Vesta, 7.01): offered here as a choice; by default Phaistos's night is the Milky Way */
    "vec3 auroraSky(vec3 w){float az=atan(w.x,-w.z);float el=asin(clamp(w.y,-1.0,1.0));vec3 col=vec3(0.0);",
    "  for(int L=0;L<3;L++){float fl=float(L);float x=az*(1.3+fl*0.35)+fl*3.1;",
    "    float base=0.06+fl*0.035+0.04*sin(x*1.2+uT*0.06+fl)+0.022*sin(x*3.0-uT*0.10+fl*2.0)+0.035*(vn2(vec2(x*0.7,uT*0.04+fl*5.0))-0.5);",
    "    float dy=el-base;float ry=vn2(vec2(x*16.0+uT*(0.20+fl*0.07),fl*7.0+uT*0.05));ry=pow(ry,1.6);",
    "    float wave=0.5+0.5*sin(x*2.2-uT*0.55+fl*1.7);wave=0.45+0.55*wave*wave;",
    "    float edge=smoothstep(-0.010,0.003,dy)*exp(-max(dy,0.0)/(0.075+0.03*fl));float a=edge*(0.30+0.70*ry)*wave*(0.66-fl*0.14);",
    "    vec3 c=mix(vec3(0.22,1.0,0.55),vec3(0.24,0.92,0.86),smoothstep(0.02,0.15,dy)+0.15*sin(x*0.35+uT*0.03+fl*2.1));",
    "    c=mix(c,vec3(1.0,0.56,0.62),smoothstep(0.11,0.26,dy)*0.45);c=mix(vec3(1.0,0.52,0.60),c,smoothstep(0.0,0.014,dy));col+=c*a;}",
    "  return col;}",
    "vec3 skyBase(float up){vec3 c;if(uN>0.5){c=mix(cSkyA,cSkyB,pow(max(up,0.0),0.40));c+=cGlow*exp(-max(up,0.0)*12.0)*0.55;}",
    "  else{c=mix(cSkyA,cSkyB,smoothstep(0.0,0.24,max(up,0.0)))*1.28;c+=mix(cGlow,vec3(1.0),0.3)*exp(-max(up,0.0)*14.0)*0.18;}return c;}",
    "vec3 fogC(){return skyBase(0.07);}",
    "vec3 untm(vec3 c){return -log(max(1.0-c,vec3(0.004)))/mix(1.75,1.38,uN);}",
    /* the picture is already in the screen's light; taken back into the head's own light (the inverse of its tone curve), so after the
       curve it shows as rendered, then hazed by its own distance in the look's haze */
    "vec4 cityAt(float el,float d){vec2 uv=cityUV(d,el);if(uv.x<0.0||uv.x>1.0||uv.y<0.0||uv.y>1.0)return vec4(0.0);",
    "  vec4 c=cityRGBA(uv);float a=c.a*cityF(d);if(a<0.003)return vec4(0.0);vec3 rgb=untm(min(c.rgb/max(c.a,0.02),vec3(0.996)))*uCT;",
    "  float q=texture2D(uCD,uv).r*uCX.z;float r=uCX.y/max(q,0.0005)/max(cos(el),0.3);float hz=1.0-exp(-r*r/(uCX.w*uCX.w));",
    "  return vec4(mix(rgb,fogC(),hz)*a,a);}",
    /* its mirror in the water: the point whose image lies under this one, found by walking out to it (three steps from the shore) */
    "vec4 cityRefl(vec3 r){float d=cityD(atan(r.x,-r.z));if(abs(d)>uCB.x)return vec4(0.0);float T=max(r.y,0.0)/max(length(r.xz),0.0001);",
    "  float u0=d/(2.0*uCB.x)+0.5,disp=uCZ.x*cos(d),dp=disp;",
    "  for(int i=0;i<3;i++){float vv=(uCB.z-atan(T-2.0*disp))/(uCB.z-uCB.y);if(vv<0.0||vv>1.0)return vec4(0.0);vec2 uv=vec2(u0,vv);",
    "    if(texture2D(uCA,uv).r<0.5)return vec4(0.0);dp=disp;disp=texture2D(uCD,uv).r*uCX.z;}",
    "  float ok=1.0-smoothstep(0.004,0.02,abs(2.0*(disp-dp)));return cityAt(atan(T-2.0*disp),d)*ok;}",
    "vec3 sky(vec3 w){float up=w.y;float el=asin(clamp(up,-1.0,1.0));float az=atan(w.x,-w.z);vec3 c=skyBase(up);",
    "  if(uN>0.5){",
    "    c+=auroraSky(w)*1.65*uAur;c+=cStar*stars(w)*smoothstep(0.035,0.12,up)*1.6;if(uCZ.y>0.5)c+=cStar*meteor(w)*smoothstep(0.03,0.10,up)*2.2;",
    /* Phaistos's own night: the Milky Way across the sky, and the young moon */
    "    float mwd=dot(w,uMw);float band=exp(-mwd*mwd/0.028);vec2 mq=vec2(az*5.0,up*9.0);float lanes=smoothstep(0.48,0.78,fbm(mq*1.6+3.0));",
    "    c+=cWay*band*(0.16+0.30*fbm(mq*2.3))*(1.0-0.7*lanes)*smoothstep(0.0,0.14,up)*(1.0-0.75*uAur);",
    "    float md=dot(w,uMoon);float disc=smoothstep(0.99983,0.99989,md);vec3 off=normalize(uMoon+vec3(0.0105,0.0048,0.0058));",
    "    float shd=smoothstep(0.99984,0.99990,dot(w,off));c+=vec3(1.0,0.97,0.90)*disc*(1.0-shd)*1.6+cStar*disc*shd*0.05;",
    "    c+=cGlow*(pow(max(md,0.0),700.0)*0.5+pow(max(md,0.0),40.0)*0.16)*(1.0-0.6*uAur);}",
    "  else{vec3 L=uL;float s=max(dot(w,L),0.0);c+=cSun*(pow(s,24.0)*0.5+pow(s,4.0)*0.14);",
    "    if(up>0.0){vec2 cp=w.xz/(up+0.10)*0.85+vec2(uT*0.006,0.0)+vec2(sin(uT*0.05),cos(uT*0.043))*0.03;float cl=fbm(cp*0.9);float m=smoothstep(0.46,0.66,cl)*smoothstep(0.0,0.08,up);",
    "      float lit=smoothstep(0.46,0.72,cl+0.08*vn2(cp*3.1));vec3 cc=mix(cCloudA*1.32,cCloudB*1.62,lit);c=mix(c,cc,m*0.95);}}",
    "  if(uN>0.5&&up>0.0){vec2 cp=w.xz/(up+0.10)*0.85+vec2(uT*0.005,0.0);float cl=fbm(cp*0.9+3.0);float m=smoothstep(0.55,0.75,cl)*smoothstep(0.0,0.08,up);",
    "    c=mix(c,mix(cCloudA,cCloudB,smoothstep(0.55,0.8,cl)),m*0.55);}",
    /* the far shore: Ida's real outline, hazed, its snow at the crest; the nearer hills darker before it */
    "  vec3 S=shore(az);float hf=S.x,hn3=S.y;if(uCX.x>0.5){float cf=cityF(cityD(az));hf=mix(hf,-0.03,cf);hn3=mix(hn3,-0.03,cf);}",
    "  if(el<hf&&el>-0.03){float k=clamp(el/max(hf,0.001),0.0,1.0);vec3 hc=uN>0.5?mix(cHillA,cHillN,0.35*k):mix(skyBase(0.0)*0.97,cHillA*1.18,0.30+0.40*k);",
    "    float sn=smoothstep(0.072,0.10,hf)*smoothstep(hf-mix(0.014,0.008,uN),hf-0.0015,el)*(0.6+0.4*vn2(vec2(az*240.0,el*300.0)));hc=mix(hc,cSnow*mix(1.08,0.8,uN),sn*mix(0.55,0.28,uN));",
    "    float hz=smoothstep(hf,hf-0.0035,el);c=mix(c,hc,(uN>0.5?0.94:0.86)*hz);}",
    "  if(el<hn3&&el>-0.03){float k=clamp(el/max(hn3,0.001),0.0,1.0);vec3 hc=uN>0.5?mix(cHillN,cHillN*0.8,k):mix(skyBase(0.0)*0.95,cHillN*1.12,0.45+0.40*k);",
    "    float hz=smoothstep(hn3,hn3-0.0025,el);c=mix(c,hc,(uN>0.5?0.96:0.90)*hz);}",
    "  return c;}",
    "float mist(vec3 p){vec2 q=p.xz/uWS*vec2(0.85,0.55)+vec2(uT*0.045,uT*0.011);float m=vn(vec3(q,uT*0.02))*0.65+vn(vec3(q*2.3,uT*0.035+5.0))*0.35;return smoothstep(0.36,0.84,m)*exp(-max(p.y,0.0)/uWS*10.0);}",
    "vec3 mistC(){return cMist;}",
    "vec3 rL(vec3 d,float ang){float c=cos(ang),s=sin(ang);return vec3(c*d.x+s*d.z,d.y,-s*d.x+c*d.z);}",
    "vec3 rW(vec3 d,float ang){float c=cos(ang),s=sin(ang);return vec3(c*d.x-s*d.z,d.y,s*d.x+c*d.z);}",
    /* the stone (Home's): Vesta's pebble, made large and flat for the Golden Tripod to stand on; x, z, half length, half width / y, half height, turn */
    "float hitS(vec3 ro,vec3 rd,out vec3 nW,out vec3 pl){if(uSt2.y<=0.0)return 1e9;vec3 R=vec3(uSt.z,uSt2.y,uSt.w);vec3 o=rL(ro-vec3(uSt.x,uSt2.x,uSt.y),uSt2.z)/R,d=rL(rd,uSt2.z)/R;",
    "  float A=dot(d,d),B=dot(o,d),C=dot(o,o)-1.0,h=B*B-A*C;if(h<0.0)return 1e9;float t=(-B-sqrt(h))/A;if(t<0.0)return 1e9;vec3 pu=o+d*t;pl=pu*R;",
    "  nW=normalize(rW(pu/R,uSt2.z));vec3 pw=ro+rd*t;if(pw.y<-0.02*uWS)return 1e9;return t;}",
    "vec3 shadeStone(vec3 p,vec3 n,vec3 pl,vec3 rd,float refl){",
    "  float g=vn(pl*9.0/uWS)*0.6+vn(pl*23.0/uWS)*0.4;n=normalize(n+(vec3(vn(pl*6.0/uWS+1.0),vn(pl*6.0/uWS+2.0),vn(pl*6.0/uWS+3.0))-0.5)*0.16);",
    "  vec3 al=cStone*(0.86+0.24*g);al+=vec3(0.03)*step(0.80,vn(pl*88.0/uWS))-vec3(0.025)*step(0.82,vn(pl*67.0/uWS+5.0));",
    "  float wet=1.0-smoothstep(0.0,0.028*uWS,p.y);al*=1.0-0.40*wet;",
    "  vec3 L=normalize(vec3(-0.5,0.62,0.35));float di=max(dot(n,L),0.0);float ao=0.55+0.45*smoothstep(-0.65,0.45,n.y);",
    "  vec3 c=al*(cAmb+di*cSun*mix(1.02,0.62,uN))*ao;float rim=pow(1.0-max(dot(-rd,n),0.0),3.0);c+=cRim*mix(0.22,0.40,uN)*rim*smoothstep(-0.2,0.6,n.y);",
    "  vec3 r=reflect(rd,n);float fz=0.04+0.96*pow(1.0-max(dot(-rd,n),0.0),5.0);float gl=mix(0.35,0.95,wet);",
    "  c+=sky(r)*fz*gl*1.1+pow(max(dot(r,L),0.0),mix(40.0,110.0,wet))*mix(0.35,0.8,wet)*mix(vec3(1.0),cRim,uN);",
    /* by night the fire's light on the stone, flickering, warmest under the bowl */
    "  if(uFire.w>0.0){float fd=length(p.xz-uFire.xy);c+=vec3(1.0,0.62,0.28)*uFire.w*0.55/(1.0+fd*fd/(uWS*uWS)*2.2)*smoothstep(-0.3,0.8,n.y);}",
    "  return c*refl;}",
    /* the water's surface: Vesta's slow swell, the lapping round the stone, and the rings */
    "float wh(vec2 p0){vec2 p=p0/uWS;float h=0.006*sin(p.x*2.1+uT*0.6)+0.005*sin(p.y*2.7-uT*0.5+p.x*0.6)+0.0035*sin((p.x+p.y)*4.3+uT*0.9);",
    "  h+=0.0016*sin(dot(p,vec2(9.0,4.0))+uT*1.6)+0.0013*sin(dot(p,vec2(-5.0,8.5))+uT*1.25)+0.0009*sin(dot(p,vec2(13.0,-6.0))+uT*2.1);",
    "  if(uSt2.y>0.0){vec2 c=uSt.xy/uWS;float rr=length((p-c)/(vec2(uSt.z,uSt.w)/uWS));float r=length(p-c);h+=0.005*sin(r*34.0-uT*2.2)*exp(-max(0.0,rr-1.0)*1.6)*step(1.0,rr);}",
    "  if(uFtOn>0.5){for(int i=0;i<3;i++){float r=length(p0-uFt[i]);h+=0.0030*sin(r*40.0-uT*2.4+float(i)*2.1)*exp(-r*2.4)*smoothstep(0.015,0.06,r)/uWS;}}",
    "  for(int j=0;j<6;j++){vec4 R=uRp[j];float age=uT-R.z;if(age>0.0&&age<6.0){float r=length(p-R.xy/uWS);float rad=age*0.55;",
    "    h+=R.w*exp(-pow((r-rad)/0.13,2.0))*sin((r-rad)*28.0)*exp(-age*0.5)*smoothstep(0.0,0.3,age);}}",
    "  return h*uWS;}",
    "vec3 tm(vec3 c){return 1.0-exp(-c*mix(1.75,1.38,uN));}",
    "void main(){vec2 px=vec2(v.x*uRes.x,(1.0-v.y)*uRes.y);vec3 rd=normalize(uF+uR*(px.x-uC.x)*uSc+uU*(uC.y-px.y)*uSc),ro=uCP;",
    "  vec3 n,pl;float ts=hitS(ro,rd,n,pl);float tw=rd.y<0.0?-ro.y/rd.y:1e9;vec3 col;",
    "  vec4 CC=vec4(0.0);float cfd=0.0;if(uCX.x>0.5&&ts>=tw){float d0=cityD(atan(rd.x,-rd.z));cfd=cityF(d0);CC=cityAt(asin(clamp(rd.y,-1.0,1.0)),d0);}",
    "  if(ts<tw){vec3 p=ro+rd*ts;col=shadeStone(p,n,pl,rd,1.0);float dist=ts/uWS;col=mix(col,mistC(),mist(p)*mix(0.03,0.16,smoothstep(1.0,5.0,dist)));col=mix(col,fogC(),1.0-exp(-max(0.0,dist-5.0)*0.10));}",
    "  else if(tw<1e8){col=vec3(0.0);if(CC.a<0.998){vec3 p=ro+rd*tw;float e=0.012*uWS;float hx=wh(p.xz+vec2(e,0.0))-wh(p.xz-vec2(e,0.0)),hz=wh(p.xz+vec2(0.0,e))-wh(p.xz-vec2(0.0,e));",
    "    vec3 wn=normalize(vec3(-hx/(2.0*e),1.0,-hz/(2.0*e)));vec3 r=reflect(rd,wn);",
    "    vec3 n2,pl2;float t2=hitS(p+wn*0.002,r,n2,pl2);vec3 rc=t2<1e8?shadeStone(p+r*t2,n2,pl2,r,0.9):min(sky(r),vec3(mix(1.6,0.7,uN)));",
    /* the city's mirror from a calmer surface: the swell's full tilt (a few degrees) would throw copies of its walls far into the near
       water, where a lake this size shows only the sky */
    "    if(uCX.x>0.5&&t2>=1e8){vec4 RC=cityRefl(reflect(rd,normalize(vec3(wn.x*0.15,1.0,wn.z*0.15))));rc=rc*(1.0-RC.a)+RC.rgb*0.9;}",
    "    float uw=uN*(1.0-smoothstep(0.30,0.50,v.x))*(1.0-smoothstep(0.50,0.72,v.y));rc*=1.0-0.5*uw;",
    /* the medallion mirrored in the water, the mirror stirred by the water's own swell */
    "    vec4 inst=vec4(0.0);if(uMed.z>0.0){vec2 q=vec2(px.x,2.0*uMed2.x-px.y)+wn.xz*vec2(uMed2.y,uMed2.y*0.6);vec2 tq=(q-uMed.xy)/(2.0*vec2(uMed.z,uMed2.z))+0.5;",
    "      if(tq.x>0.0&&tq.x<1.0&&tq.y>0.0&&tq.y<1.0){vec4 mt=texture2D(uMedT,tq);inst=vec4(mt.rgb,mt.a*uMed.w);}}",
    "    float F=0.02+0.98*pow(1.0-max(dot(-rd,wn),0.0),5.0);vec3 deep=cDeep;",
    "    float ao=1.0;if(uSt2.y>0.0){float rr=length((p.xz-uSt.xy)/vec2(uSt.z,uSt.w));ao*=mix(0.55,1.0,smoothstep(1.0,1.5,rr));}",
    "    col=mix(deep*ao,rc,clamp(F*2.4+mix(0.42,0.12,uN),0.0,1.0))*mix(1.0,ao,0.5);",
    "    col=mix(col,inst.rgb*mix(0.80,0.92,uN)*mix(vec3(0.90,0.95,1.0),vec3(1.0),uN),clamp(inst.a,0.0,1.0)*mix(0.66,0.84,uN));",
    "    if(uFtOn>0.5){float md=9.0;for(int i=0;i<3;i++){md=min(md,length(p.xz-uFt[i]));}",
    "      col*=mix(0.72,1.0,smoothstep(0.035,0.20,md));col+=mix(vec3(0.95,0.97,1.0),vec3(1.0,0.78,0.5),uN)*0.22*exp(-pow((md-0.06)/0.014,2.0));}",
    "    vec3 L=uL;float sp=pow(max(dot(r,L),0.0),mix(140.0,60.0,uN));float sg=uN>0.5?0.25+0.75*smoothstep(0.62,0.92,vn2(p.xz*vec2(2.6,8.0)/uWS+vec2(0.0,uT*0.35))):1.0;",
    "    col+=sp*sg*mix(1.4,0.46,uN)*mix(vec3(1.0),cRim,uN)*(1.0-0.8*uw);",
    /* by night the fire's light on the water round the stone, a warm path toward the eye */
    "    if(uFire.w>0.0){vec2 dd=p.xz-uFire.xy;float fd=length(dd);col+=vec3(1.0,0.60,0.26)*uFire.w*0.22/(1.0+fd*fd/(uWS*uWS)*1.2)*(0.7+0.3*sin(p.x*9.0/uWS+uT*2.0));}",
    "    float dist=tw/uWS;col=mix(col,mistC(),mist(p)*mix(0.03,0.16,smoothstep(1.0,5.0,dist)));float fog=(1.0-exp(-max(0.0,dist-3.0)*0.085))*(1.0-0.8*cfd);col=mix(col,fogC(),fog);}",
    "    col=col*(1.0-CC.a)+CC.rgb;}",
    "  else{col=sky(rd);col=col*(1.0-CC.a)+CC.rgb;}",
    "  col=noPurple(tm(col));gl_FragColor=vec4(col,1.0);}"
  ].join("\n");

  /* the far shore from the grid of heights: for each bearing, the highest angle the land rises to (its far range beyond 6 km, and its
     nearer hills within 6 km), seen from the eye; worked out once for each view when the page opens (about 8 ms) */
  var GRID = { x0: -42000, z0: -42000, w: 78000, d: 64000 };
  var HC = null;
  function heightAt(img, x, z) {
    if (!HC) { var c = D.createElement("canvas"); c.width = img.width; c.height = img.height; var x2 = c.getContext("2d"); x2.drawImage(img, 0, 0); HC = { d: x2.getImageData(0, 0, c.width, c.height).data, w: c.width, h: c.height }; }
    var u = (x - GRID.x0) / GRID.w * HC.w - 0.5, w = (z - GRID.z0) / GRID.d * HC.h - 0.5;
    if (u < 0 || w < 0 || u > HC.w - 1 || w > HC.h - 1) return 0;
    var i = Math.floor(u), j = Math.floor(w), fu = u - i, fw = w - j;
    function at(a, b) { a = Math.min(HC.w - 1, a); b = Math.min(HC.h - 1, b); var s = HC.d[(b * HC.w + a) * 4] / 255; return s * s * 2600; }
    return (at(i, j) * (1 - fu) + at(i + 1, j) * fu) * (1 - fw) + (at(i, j + 1) * (1 - fu) + at(i + 1, j + 1) * fu) * fw;
  }
  function profile(img, ox, oz, eyeUp, near0) {
    var N = 1024, out = new Uint8Array(N * 2 * 4), e0 = heightAt(img, ox, oz) + eyeUp, R = 6371000 / 0.87;
    function enc(k, row, el, dist) { var v = Math.max(0, Math.min(65535, Math.round((el + 0.03) / 0.34 * 65535))), o = (row * N + k) * 4; out[o] = v >> 8; out[o + 1] = v & 255; out[o + 2] = Math.min(255, dist / 45000 * 255) | 0; out[o + 3] = 255; }
    var far = new Float32Array(N), nr = new Float32Array(N), fd = new Float32Array(N);
    for (var k = 0; k < N; k++) {
      var a = k / N * Math.PI * 2, sx = Math.sin(a), sz = -Math.cos(a), mf = -0.03, mn = -0.03, dmax = 0;
      for (var d = near0; d < 46000; d *= 1.012) {
        var h = heightAt(img, ox + sx * d, oz + sz * d) - d * d / (2 * R), el = Math.atan2(h - e0, d);
        if (d < 6000) { if (el > mn) mn = el; } else if (el > mf) { mf = el; dmax = d; }
      }
      far[k] = mf; nr[k] = mn; fd[k] = dmax;
    }
    for (k = 0; k < N; k++) {   /* a little softened, as a far shore is seen through air */
      var f = 0, n = 0; for (var q = -2; q <= 2; q++) { var kk = (k + q + N) % N, wq = 3 - Math.abs(q); f += far[kk] * wq; n += nr[kk] * wq; }
      enc(k, 0, f / 9, fd[k]); enc(k, 1, n / 9, 0);
    }
    return out;
  }

  function make(cv, opts) {
    opts = opts || {};
    var gl = null, pr = null, U = {}, texP = null, texM = null, look = "sky_day", aur = 0, alive = true;
    var CAM = null, ST = [0, 0, 0, 0], ST2 = [0, 0, 0, 0], RIPS = [], MED = null, FIRE = [0, 0, 0, 0], FEET = null;
    try { gl = cv.getContext("webgl", { premultipliedAlpha: true, alpha: true, antialias: false, preserveDrawingBuffer: !!opts.keep, powerPreference: "low-power" }); } catch (e) { gl = null; }
    if (!gl) { W.__phxPoolWhy = "no WebGL context"; return null; }
    if (gl.isContextLost && gl.isContextLost()) { W.__phxPoolWhy = "the WebGL context is lost"; return null; }
    function sh(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; }
    try { pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.bindAttribLocation(pr, 0, "p"); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(pr)); } catch (e) { W.__phxPoolWhy = "the shader: " + String((e && e.message) || e).slice(0, 240); if (W.console) console.warn("PhxPool", e); return null; }
    gl.useProgram(pr);
    var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
    function u(n) { return U[n] !== undefined ? U[n] : (U[n] = gl.getUniformLocation(pr, n)); }
    function tex(unit) { var t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([0, 0, 0, 0]));
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE); return t; }
    texP = tex(0); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT); texM = tex(1);
    gl.uniform1i(u("uProf"), 0); gl.uniform1i(u("uMedT"), 1);
    /* 3.35: the city's grey planes (brightness, colour differences, coverage, nearness), each on its own unit */
    var texC = [tex(2), tex(3), tex(4), tex(5)], CITY = null;
    gl.uniform1i(u("uCY"), 2); gl.uniform1i(u("uCC"), 3); gl.uniform1i(u("uCA"), 4); gl.uniform1i(u("uCD"), 5);
    function setPlane(k, img) {   /* k: 0 Y, 1 C, 2 A, 3 D; grey pictures, as one channel each, smoothed into smaller sizes where they can be */
      gl.activeTexture(gl.TEXTURE2 + k); gl.bindTexture(gl.TEXTURE_2D, texC[k]);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
      try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.LUMINANCE, gl.LUMINANCE, gl.UNSIGNED_BYTE, img); } catch (e) { return false; }
      var w = img.naturalWidth || img.width, h = img.naturalHeight || img.height, pot = w > 0 && h > 0 && !(w & (w - 1)) && !(h & (h - 1));
      if (pot) { gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); }
      else gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      return !gl.getError();
    }
    var W0 = 0, H0 = 0, BUDGET = opts.budget || 900000;
    function resize() {
      var r = cv.getBoundingClientRect(), w = Math.max(2, Math.round(r.width)), h = Math.max(2, Math.round(r.height));
      var d = Math.min(opts.ratio || 1.25, Math.sqrt(BUDGET / (w * h))) * (opts.q || 1);
      var pw = Math.round(w * d), ph = Math.round(h * d); if (cv.width !== pw || cv.height !== ph) { cv.width = pw; cv.height = ph; }
      W0 = w; H0 = h;
    }
    function setShore(img, view) {
      var data = profile(img, view.x || 0, view.z || 0, view.eyeUp || 8, view.near0 || 900);
      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, texP);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1024, 2, 0, gl.RGBA, gl.UNSIGNED_BYTE, data);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.REPEAT); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    }
    function setMedal(img) {
      gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, texM);
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
      try { gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img); } catch (e) {}
    }
    function dirOf(az, el) { var a = az * Math.PI / 180, e = el * Math.PI / 180; return [Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)]; }
    function draw(t) {
      if (!alive || !CAM) return;
      gl.viewport(0, 0, cv.width, cv.height); gl.useProgram(pr);
      var L = LOOKS[look]; for (var k in L) { var n = "c" + k.charAt(0).toUpperCase() + k.slice(1); gl.uniform3fv(u(n), L[k]); }
      var night = look.indexOf("night") > 0;
      gl.uniform1f(u("uT"), t % 3600); gl.uniform1f(u("uN"), night ? 1 : 0); gl.uniform1f(u("uAur"), night ? aur : 0);
      gl.uniform1f(u("uWS"), CAM.ws || 1); gl.uniform1f(u("uSc"), CAM.s); gl.uniform1f(u("uAz0"), CAM.az0 || 0);
      gl.uniform2f(u("uRes"), W0, H0); gl.uniform2f(u("uC"), CAM.cx, CAM.cy);
      gl.uniform3fv(u("uCP"), CAM.p); gl.uniform3fv(u("uF"), CAM.f); gl.uniform3fv(u("uR"), CAM.r); gl.uniform3fv(u("uU"), CAM.u);
      /* the light in the scene's own frame: the sun by day (from the left, behind, as Vesta's), the moon by night; the moon drawn where the
         view's own moon stands; the Milky Way across the view */
      gl.uniform3fv(u("uL"), CAM.light || [-0.5, 0.35, -0.8]);
      gl.uniform3fv(u("uMoon"), CAM.moon || dirOf(-18, 6)); gl.uniform3fv(u("uMw"), CAM.mw || [0.3, 0.55, 0.78]);
      gl.uniform4fv(u("uSt"), ST); gl.uniform4fv(u("uSt2"), ST2);
      var r = []; for (var j = 0; j < 6; j++) { var R = RIPS[j]; if (R) r.push(R[0], R[1], R[2] % 3600, R[3]); else r.push(0, 0, -99, 0); }
      gl.uniform4fv(u("uRp[0]"), new Float32Array(r));
      if (MED) { gl.uniform4f(u("uMed"), MED.cx, MED.cy, MED.r, MED.a == null ? 0.85 : MED.a); gl.uniform4f(u("uMed2"), MED.wy, MED.k || 26, MED.rh || MED.r, 0); } else gl.uniform4f(u("uMed"), 0, 0, 0, 0);
      gl.uniform4fv(u("uFire"), FIRE); gl.uniform1f(u("uFtOn"), FEET ? 1 : 0); if (FEET) gl.uniform2fv(u("uFt[0]"), new Float32Array(FEET));
      if (CITY) {   /* 3.35: the city across the water */
        var C = CITY, tn = C.tint && C.tint[look] || [1, 1, 1];
        gl.uniform4f(u("uCB"), C.lon, C.latMin, C.latMax, C.az); gl.uniform4f(u("uCX"), 1, C.H, C.disp, C.haze);
        gl.uniform4f(u("uCZ"), C.shore, night && C.meteors ? 1 : 0, night && C.glow ? 1 : 0, 0); gl.uniform3fv(u("uCT"), tn);
      } else { gl.uniform4f(u("uCX"), 0, 1, 1, 1); gl.uniform4f(u("uCZ"), 0, 0, 0, 0); }
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    resize();
    return {
      draw: draw, resize: resize, setShore: setShore, setMedal: setMedal,
      look: function (night, pal, aurora) { look = (pal === "blush" ? "blush" : "sky") + (night ? "_night" : "_day"); aur = typeof aurora === "number" ? aurora : (aurora ? 1 : 0); },
      /* 3.35: the city's planes (any of Y, C, A, D: grey pictures, loaded) and its settings, or null to draw none */
      setPlanes: function (o) { var ok = true; ["Y", "C", "A", "D"].forEach(function (k, i) { if (o[k]) ok = setPlane(i, o[k]) && ok; }); return ok; },
      city: function (c) { CITY = c || null; },
      camera: function (c) { CAM = c; }, stone: function (a, b2) { ST = a; ST2 = b2; }, medal: function (m) { MED = m; },
      fire: function (f) { FIRE = f; }, feet: function (a) { FEET = a; },
      ring: function (x, z, amp, t) { RIPS.push([x, z, t, amp]); if (RIPS.length > 6) RIPS.shift(); },
      clear: function () { RIPS = []; FEET = null; FIRE = [0, 0, 0, 0]; MED = null; CAM = null; CITY = null; },
      lost: function () { try { return gl.isContextLost(); } catch (e) { return true; } },
      size: function () { return [W0, H0]; },
      dispose: function () { alive = false; try { var x = gl.getExtension("WEBGL_lose_context"); if (x) x.loseContext(); } catch (e) {} }
    };
  }

  /* ---------- a page's head: the pool filling its card behind the words, its instrument standing in it or mirrored in it ----------
     The views from the palace of Phaistos (the bearing of the card's middle, in compass degrees): Home, Ida to the north; Mentes, Ida's
     western shoulder; Concordia, the Messara running east; the Guide, the Gulf of Messara; Settings, the Asterousia to the south. The
     outline of the land (W.PHX_HEIGHTS, land_dem.py) is read once for each view. Drawn in the fire's own loop (runtime.js Fire.addSky):
     only while its card can be seen and the window is in front, at most 24 frames a second, and still after 30 seconds untouched. */
  var VIEWS = { hearth: { head: 356 }, summit: { head: 333 }, ridge2: { head: 92 }, sea: { head: 236 }, ridge: { head: 162 } };
  var HIMG = null, PROF = {}, lastIn = Date.now();
  /* 3.35: Babylon's grey planes (W.PHX_CITY: its settings and six pictures), loaded once for the page, the first time Home is drawn */
  var CIMG = null, D2R = Math.PI / 180, TLIM = 1.05;
  function cityImgs() {
    if (CIMG) return CIMG; var C = W.PHX_CITY; if (!C || !C.planes || !C.meta) return null;
    CIMG = { n: 0, all: 0, bad: 0, im: {} };
    Object.keys(C.planes).forEach(function (k) { var im = new Image(); CIMG.all++; im.onload = function () { CIMG.n++; }; im.onerror = function () { CIMG.bad = 1; }; im.src = C.planes[k]; CIMG.im[k] = im; });
    return CIMG;
  }
  /* the city's colour in each look: as rendered by Light blue's day and night, a touch warmer with Blush */
  var CTINT = { sky_day: [1, 1, 1], blush_day: [1.03, 0.985, 0.985], sky_night: [1, 1, 1], blush_night: [1.02, 0.975, 0.975] };
  function rotY(v, b) { var c = Math.cos(b), s = Math.sin(b); return [c * v[0] + s * v[2], v[1], -s * v[0] + c * v[2]]; }
  function turned(c, b) { var o = {}; for (var k in c) o[k] = c[k]; o.p = rotY(c.p, b); o.f = rotY(c.f, b); o.r = rotY(c.r, b); o.u = rotY(c.u, b); return o; }
  ["pointerdown", "pointermove", "keydown", "wheel", "touchstart"].forEach(function (ev) { W.addEventListener(ev, function () { lastIn = Date.now(); }, { passive: true, capture: true }); });
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; } function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function nrm(a) { var l = Math.sqrt(dot(a, a)) || 1; return [a[0] / l, a[1] / l, a[2] / l]; } function crs(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function add(a, b, k) { return [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k]; }
  function rayAt(c, x, y) { return nrm(add(add(c.f, c.r, (x - c.cx) * c.s), c.u, (c.cy - y) * c.s)); }
  function project(c, P) { var v = sub(P, c.p), z = dot(v, c.f); return [c.cx + dot(v, c.r) / z / c.s, c.cy - dot(v, c.u) / z / c.s, z]; }
  function finish(c, w, h, V, night) {
    var mid = rayAt(c, w / 2, h / 2), fa = Math.atan2(mid[0], -mid[2]); c.az0 = V.head * Math.PI / 180 - fa;
    var fr = nrm([mid[0], 0, mid[2]]), lf = [fr[2], 0, -fr[0]];
    c.light = nrm(add(add(add([0, 0, 0], fr, 0.80), lf, 0.50), [0, 1, 0], 0.35));
    var mr = rayAt(c, w * 0.58, h * 0.065); c.moon = mr; if (night) c.light = nrm([mr[0], Math.max(0.10, mr[1]), mr[2]]);
    var a1 = rayAt(c, w * 0.04, h * 0.42), a2 = rayAt(c, w * 0.96, -h * 0.25); c.mw = nrm(crs(a1, a2));
    return c;
  }
  /* 3.16: one drawing for every head (her words, 2 December 2026: "The 3D headers for the Mentes, Concordia, Guide and Settings pages are
     blank and empty and only show the gold medaillon on the Windows app"). Each head had a canvas and a graphics context of its own, five
     beside the tripod's and the fire's; on a PC (Edge's WebView2 draws through Direct3D) a context can be refused, or lost and never given
     back, and nothing then stood behind the words. Now a single canvas, with one context, moves to the head in view (only one page is seen at
     a time); a lost context is waited for, then made again on a new canvas; and where none can be had, each head shows a still picture of its
     own water and land (W.PHX_POOL_STILLS, made from this file by pool_stills.js), so no head is ever blank. Why the live water is missing,
     when it is, is kept in W.__phxPoolWhy for About's "What is running". */
  var SH = { cv: null, P: null, owner: null, seenAt: 0, gen: 0, lostAt: 0, tries: 0, failed: "" };
  function shared() {
    if (SH.P) return SH.P;
    if (SH.failed || SH.lostAt) return null;
    var cv = D.createElement("canvas"); cv.className = "phx-pool-cv"; cv.setAttribute("aria-hidden", "true");
    cv.addEventListener("webglcontextlost", function (e) {
      e.preventDefault(); if (SH.cv !== cv) return; SH.P = null; SH.owner = null; SH.lostAt = Date.now(); W.__phxPoolWhy = "the WebGL context was lost";
      /* given back within three seconds, it is used again; otherwise a new canvas is made, three times at most */
      setTimeout(function () { if (SH.cv === cv && !SH.P && SH.lostAt) { SH.lostAt = 0; SH.cv = null; try { cv.remove(); } catch (x) {} if (++SH.tries > 3) SH.failed = "lost again and again"; } }, 3000);
    }, false);
    cv.addEventListener("webglcontextrestored", function () {
      if (SH.cv !== cv) return; SH.lostAt = 0; var P = make(cv, { budget: 900000, ratio: 1.25 }); if (P) { SH.P = P; SH.gen++; W.__phxPoolWhy = ""; } else SH.failed = W.__phxPoolWhy || "not restored";
    }, false);
    var P = make(cv, { budget: 900000, ratio: 1.25 });
    if (!P) { SH.failed = W.__phxPoolWhy || "no WebGL"; return null; }
    SH.cv = cv; SH.P = P; SH.gen++; W.__phxPoolWhy = ""; return P;
  }
  function head(host, kind) {
    if (!host || !W.PHX_HEIGHTS) return null;
    var slot = D.createElement("div"); slot.className = "phx-pool phx-pool-slot"; slot.setAttribute("aria-hidden", "true"); slot.setAttribute("data-k", kind);
    host.insertBefore(slot, host.firstChild);
    var V = VIEWS[kind] || VIEWS.ridge, look = "", CAM = null, sizeKey = "", medSrc = "", foot = [0.4, 0], lastRing = 0, drawnAt = 0, dirty = true, T3 = null, tcv = null, WATER = -1.372;
    var under = false;   /* 3.85: in a narrower window the words stand under the medallion, where its mirror would run through them: no mirror there */
    var me = { slot: slot }, gen = -1, shored = false;
    /* 3.35: Home's city: shown once its planes are loaded; TURN: how far the eye has walked round the tripod (radians, to the left), where it is
       going, and the drag that moves it */
    var CITYON = false, cup = { gen: -1, look: "" }, TURN = { a: 0, to: 0, at: 0, t3: null, drag: null };
    if (!HIMG) { HIMG = new Image(); HIMG.onload = function () { HIMG.ok = 1; }; HIMG.src = W.PHX_HEIGHTS; }
    function night() { return D.body.getAttribute("data-theme") === "night"; }
    function pal() { return D.documentElement.getAttribute("data-phx-pal") === "blush" ? "blush" : "sky"; }
    /* the head's own still picture, beneath the canvas: what shows where the canvas cannot draw */
    function still() { var k = kind + "_" + pal() + "_" + (night() ? "night" : "day"); if (slot.__still === k) return; slot.__still = k;
      var u = W.PHX_POOL_STILLS && W.PHX_POOL_STILLS[k]; slot.style.backgroundImage = u ? "url(" + u + ")" : ""; }
    function shore(P) { if (!HIMG.ok) return false; if (!PROF[kind]) { PROF[kind] = 1; } P.setShore(HIMG, { x: 0, z: 0, eyeUp: 9, near0: 900 }); return true; }
    function tripod() { var el = host.querySelector(".phx-t3d"); if (el && el.__t3d) { T3 = el.__t3d; tcv = el.querySelector("canvas");
      if (!T3.__pool) { T3.__pool = 1; try { T3.scene.traverse(function (o) { if (o.isMesh && o.geometry && o.geometry.type === "PlaneGeometry" && o.material && o.material.isMeshBasicMaterial) o.visible = false; }); } catch (e) {} } } return T3; }
    function layout(P) {
      P.resize(); var sz = P.size(), w = sz[0], h = sz[1], cr = host.getBoundingClientRect(); if (w < 40 || h < 40) return false;
      if (kind === "hearth" && tripod() && tcv) {
        var cam = T3.camera; cam.updateMatrixWorld(); var m = cam.matrixWorld.elements, br = tcv.getBoundingClientRect(); if (br.height < 20) return false;
        var c0 = { p: [cam.position.x, cam.position.y - WATER, cam.position.z], f: [-m[8], -m[9], -m[10]], r: [m[0], m[1], m[2]], u: [m[4], m[5], m[6]],
          s: Math.tan(cam.fov * Math.PI / 360) / (br.height / 2), cx: br.left - cr.left + br.width / 2, cy: br.top - cr.top + br.height / 2, ws: 2.6 };
        /* 3.35: the bearings, the sun, the moon and the Milky Way are those of the eye before it walked round the tripod, so they stay where they
           are while she looks along the city; by day the sun is the city's own (rendered behind the eye on the left) */
        var b = TURN.at ? turned(c0, -TURN.at) : c0; finish(b, w, h, V, night());
        if (CITYON && !night()) { var sn = W.PHX_CITY.meta.sun || [142, 34], mid = rayAt(b, w / 2, h / 2), fr = nrm([mid[0], 0, mid[2]]), lf = [fr[2], 0, -fr[0]];
          var ph = sn[0] * D2R, el = sn[1] * D2R; b.light = nrm(add(add([0, Math.sin(el), 0], fr, Math.cos(el) * Math.cos(ph)), lf, Math.cos(el) * Math.sin(ph))); }
        c0.az0 = b.az0; c0.light = b.light; c0.moon = b.moon; c0.mw = b.mw; CAM = c0;
        foot = [0, 0];
      } else {
        var art = host.querySelector(".phx-pl-art"), ab = art ? art.getBoundingClientRect() : null;
        var cx = ab && ab.width ? ab.left - cr.left + ab.width / 2 : w * 0.72, cy = ab && ab.height ? ab.top - cr.top + ab.height / 2 : h / 2;
        /* 3.35: on Home with the city, the eye looks level over the water, so Babylon stands whole in the frame (Etemenanki's top was cut) */
        var CP = [0.12, 1.12, 5.7], TG = [0.32, kind === "hearth" && CITYON ? 1.0 : 0.55, -1.0], F = nrm(sub(TG, CP)), R = nrm(crs(F, [0, 1, 0])), U = crs(R, F);
        CAM = finish({ p: CP, f: F, r: R, u: U, s: 2 * Math.tan(31 * Math.PI / 360) / h, cx: cx, cy: h / 2 - h * 0.06, ws: 1 }, w, h, V, night());
        var rr = rayAt(CAM, cx, cy), M = add(CAM.p, rr, 4.4 / dot(rr, CAM.f)); foot = [M[0], M[2]]; CAM.medFoot = [M[0], 0, M[2]];
      }
      P.camera(CAM); return true;
    }
    var lastT = 0, lastTs = Date.now();
    function tnow() { return lastT + (Date.now() - lastTs) / 1000; }
    function mine() { return SH.P && SH.owner === me && gen === SH.gen ? SH.P : null; }
    function press() { var P = mine(); if (!P) return; P.ring(foot[0], foot[1], 0.013, tnow()); setTimeout(function () { var Q = mine(); if (Q) Q.ring(foot[0], foot[1], 0.008, tnow()); }, 360); lastIn = Date.now(); }
    still();   /* 3.16: its still picture beneath it from the start, before anything is drawn */
    /* 3.35: dragged across the water (or across the tripod, once the pointer has moved more than a press would), the eye walks round the
       tripod and looks along the city; the text, the compose card and its keys keep their own pointer. Never on a passing pointer. */
    function ownPointer(t) { if (!t || !t.closest) return true; if (t.closest(".phx-t3d")) return false;
      if (t.closest("button,a,input,textarea,select,label,summary,[contenteditable],[role=textbox],[role=button],.phx-ask,.phx-keys")) return true;
      var wd = t.closest(".phx-pl-words"); return !!(wd && t !== wd); }
    host.addEventListener("pointerdown", function (e) {
      if (kind !== "hearth" || !CITYON || e.button !== 0 || e.isPrimary === false || ownPointer(e.target)) return;
      TURN.drag = { id: e.pointerId, x: e.clientX, y: e.clientY, a: TURN.to, on: false };
    }, true);
    host.addEventListener("pointermove", function (e) {
      var g = TURN.drag; if (!g || e.pointerId !== g.id) return;
      var dx = e.clientX - g.x, dy = e.clientY - g.y;
      if (!g.on) { if (Math.abs(dx) < 7 || Math.abs(dx) < Math.abs(dy)) return;
        g.on = true; g.x = e.clientX; g.a = TURN.to; dx = 0; try { host.setPointerCapture(g.id); } catch (x) {}
        host.classList.add("phx-turning"); [].forEach.call(host.querySelectorAll(".phx-down,.phx-hov"), function (el) { el.classList.remove("phx-down", "phx-hov"); }); }
      TURN.to = Math.max(-TLIM, Math.min(TLIM, g.a + dx * (CAM && CAM.s ? CAM.s : 0.0015))); dirty = true; lastIn = Date.now(); e.stopPropagation();
    }, true);
    function endTurn(e) { var g = TURN.drag; if (!g || (e && e.pointerId !== g.id)) return; TURN.drag = null;
      if (g.on) { host.classList.remove("phx-turning"); try { host.releasePointerCapture(g.id); } catch (x) {} if (e) e.stopPropagation(); } }
    host.addEventListener("pointerup", endTurn, true); host.addEventListener("pointercancel", endTurn, true);
    host.addEventListener("keydown", function (e) {   /* on the tripod, the arrow keys look along the city, ten degrees a press; Home looks back */
      if (kind !== "hearth" || !CITYON || !e.target || !e.target.closest || !e.target.closest(".phx-t3d")) return;
      var k = e.key === "ArrowLeft" ? 1 : e.key === "ArrowRight" ? -1 : 0; if (!k && e.key !== "Home") return;
      TURN.to = k ? Math.max(-TLIM, Math.min(TLIM, TURN.to + k * 0.1745)) : 0; dirty = true; lastIn = Date.now(); e.preventDefault();
    });
    /* the city's planes on the canvas (once for each graphics context; the day's or the night's colours as the look changes) */
    function cityOn(P) {
      var ci = kind === "hearth" ? cityImgs() : null, ok = !!(ci && !ci.bad && ci.n === ci.all && ci.all > 0);
      if (ok !== CITYON) { CITYON = ok; dirty = true; try { host.classList.toggle("phx-city", ok); } catch (e) {} }
      if (!ok) { P.city(null); return; }
      var M = W.PHX_CITY.meta, lk = night() ? "night" : "day";
      if (cup.gen !== SH.gen) { cup.gen = SH.gen; cup.look = ""; if (!P.setPlanes({ A: ci.im.A, D: ci.im.D })) { ci.bad = 1; CITYON = false; host.classList.remove("phx-city"); P.city(null); return; } }
      if (cup.look !== lk) { cup.look = lk; P.setPlanes({ Y: ci.im["Y_" + lk], C: ci.im["C_" + lk] }); }
      P.city({ lon: M.lon * D2R, latMin: M.latMin * D2R, latMax: M.latMax * D2R, az: V.head * D2R, H: M.H, disp: M.disp, haze: M.haze || 9000, shore: M.shore,
        meteors: 1, glow: 1, tint: CTINT });
    }
    host.addEventListener("pointerup", function (e) { if (e.target && e.target.closest && e.target.closest(".phx-pl-art .phx-gold,.phx-t3d")) press(); });
    host.addEventListener("keydown", function (e) { if ((e.key === "Enter" || e.key === " ") && e.target && e.target.closest && e.target.closest(".phx-pl-art .phx-gold,.phx-t3d")) press(); });
    function draw(t) {
      still();
      var P = shared(); if (!P) return;
      if (SH.owner !== me || gen !== SH.gen) {
        /* the canvas is another head's: taken, unless that head is in view and drawn a moment ago (two heads are seen together only while
           a page gives way to another) */
        var o = SH.owner; if (o && o !== me && o.slot.offsetParent && Date.now() - SH.seenAt < 400 && gen === SH.gen) return;
        if (SH.cv.parentNode !== slot) slot.appendChild(SH.cv);
        SH.owner = me; gen = SH.gen; look = ""; sizeKey = ""; medSrc = ""; shored = false; dirty = true; drawnAt = 0; P.clear();
      }
      SH.seenAt = Date.now();
      var st = false; try { st = W.matchMedia("(prefers-reduced-motion: reduce)").matches || D.body.getAttribute("data-motion") === "minimal"; } catch (e) {}
      /* 3.31: a tripod made again (runtime.js) is followed: its new drawing is the one mirrored in the water */
      if (kind === "hearth") { var te = host.querySelector(".phx-t3d"), tn = (te && te.__t3d) || null; if (tn !== T3) { T3 = null; tcv = null; dirty = true; } }
      var r = host.getBoundingClientRect(), key = Math.round(r.width) + "x" + Math.round(r.height) + (T3 ? 1 : 0);
      if (kind === "hearth") cityOn(P);
      var lk = night() + pal() + CITYON; if (lk !== look) { look = lk; P.look(night(), pal(), CITYON ? 0.15 : false); dirty = true; }
      if (kind === "hearth" && T3 && T3.orbit) {   /* 3.35: the eye walking round the tripod, eased toward where she drags it */
        if (TURN.t3 !== T3) { TURN.t3 = T3; TURN.at = 0; }
        var dd = TURN.to - TURN.a; TURN.a = st || Math.abs(dd) < 0.0004 ? TURN.to : TURN.a + dd * (TURN.drag ? 0.55 : 0.25);
        if (TURN.a !== TURN.at) { try { T3.orbit(TURN.a); TURN.at = TURN.a; } catch (e) {} dirty = true; }
      }
      if (key !== sizeKey || dirty) { if (layout(P)) { sizeKey = key; } var wd = host.querySelector(".phx-pl-words,.tr-words,.bx-words"); under = !!wd && getComputedStyle(wd).display === "contents"; }
      if (!shored) shored = shore(P);
      if (!CAM || !shored) return;
      /* still after 30 seconds untouched (her rule), and under Minimal motion: drawn once, again only when something changes */
      /* 3.36: never at rest while seen (her answer, 9 December 2026); still only under Reduce motion or Minimal motion, drawn once, and again
         when something changes */
      if (st && !dirty && drawnAt) return;
      var tt = st ? 12 : t;
      if (!st && tt - lastRing > 7) { lastRing = tt; P.ring(foot[0], foot[1], 0.009, tt); }   /* a ring every seven seconds, Home's clock */
      if (kind === "hearth" && T3 && tcv) {
        var nt = night(), fk = nt ? 1.0 + 0.12 * Math.sin(tt * 7.3) + 0.06 * Math.sin(tt * 13.1) : 0, th = 0, fe = [];
        try { th = T3.scene.children[0].rotation.y; } catch (e) {}
        [90, 210, 330].forEach(function (d) { var a = d * Math.PI / 180 - th; fe.push(Math.cos(a) * 0.92, Math.sin(a) * 0.92); });   /* its three feet, as the tripod turns */
        P.fire([0, 0, 0, fk * 0.55]); P.feet(fe);
        var br = tcv.getBoundingClientRect(), cr = host.getBoundingClientRect(), wl = project(CAM, [0, 0, 0]);
        P.setMedal(tcv); P.medal({ cx: br.left - cr.left + br.width / 2, cy: br.top - cr.top + br.height / 2, r: br.width / 2, rh: br.height / 2, wy: wl[1], k: 30, a: nt ? 0.75 : 0.62 });
      } else {
        var im = host.querySelector(".phx-pl-art .phx-gold-pic");
        if (!under && im && im.complete && im.naturalWidth) {
          if (im.src !== medSrc) { medSrc = im.src; P.setMedal(im); }
          var mr = im.getBoundingClientRect(), cr2 = host.getBoundingClientRect(), w2 = project(CAM, CAM.medFoot);
          P.medal({ cx: mr.left - cr2.left + mr.width / 2, cy: mr.top - cr2.top + mr.height / 2, r: mr.width / 2, rh: mr.height / 2, wy: w2[1], k: 22, a: night() ? 0.7 : 0.6 });
        } else P.medal(null);
      }
      lastT = tt; lastTs = Date.now(); P.draw(tt); drawnAt = Date.now(); dirty = false;
    }
    /* under Minimal motion the loop draws each head once; a head whose canvas has gone to another page's head asks to be drawn again */
    function needs() { return !(SH.P && SH.owner === me && gen === SH.gen && SH.cv && SH.cv.parentNode === slot) || dirty; }
    return { cv: slot, draw: draw, needs: needs, pool: null };
  }
  /* what About's "What is running" says of the heads' water */
  function state() { return SH.P ? "live (one canvas for every head)" : ("still pictures" + (SH.failed || W.__phxPoolWhy ? ": " + (SH.failed || W.__phxPoolWhy) : "")); }
  W.PhxPool = { make: make, LOOKS: LOOKS, head: head, state: state, VIEWS: VIEWS };

})(window);

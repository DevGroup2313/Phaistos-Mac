"""The Quiet Screen 5.1, part one: a place may be all round (29 December 2026).

Her answer (29 December 2026), of how the places become navigable: "Views first, then 3D": the places rendered all round, by Day and by
Night, so that the eye can turn and look every way, and step from one spot on the water to another.
A place's pictures used to be a band 80 or 90 degrees wide, faded out at its two ends, and the view could turn only along it. Now a
place whose band goes all round (its note's bearings span 359 degrees or more, from -180 to 180) is drawn all round:
  - the land's picture wraps at the back with no end and no fade, in the sharp drawing (OFS) and in the water's mirror and the scene's
    own drawing (FS);
  - the view turns without a limit (navHalf), and the sharp drawing's band follows the view all round (ovBand);
  - the small pictures for the water's mirror are four times as wide (4096 points), so the mirror stays as sharp all round;
  - a picture wider than the device's graphics chip can hold is drawn smaller first (all round, the land is 16384 points wide at
    its full sharpness; a chip that holds 8192 gets it at half), so a phone or tablet never fails to show it.
A band of 80 or 90 degrees is drawn exactly as before.

    python3 patch_qs51_ring.py <file holding the Quiet Screen's module>      (each change is found exactly once, or nothing is written)"""
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "landRing()" in s:
    sys.exit("%s: already all round" % p)


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:100]))
    s = s.replace(old, new)


# ---- the shaders: the main scene (the water's mirror, the land where the sharp drawing is not) and the sharp drawing
rep('"  float lu=(az-uLd.x)/(uLd.y-uLd.x),wB=smoothstep(0.0,0.025,lu)*smoothstep(1.0,0.975,lu);",',
    '"  float lsp=uLd.y-uLd.x,lu=(az-uLd.x)/lsp,wB;if(lsp>6.2){lu=fract(lu);wB=1.0;}else wB=smoothstep(0.0,0.025,lu)*smoothstep(1.0,0.975,lu);",')
rep('"  vec2 t=vec2((az-uLd.x)/(uLd.y-uLd.x),(uLd.z-el)/(uLd.z-uLd.w));",',
    '"  float lsp=uLd.y-uLd.x;vec2 t=vec2((az-uLd.x)/lsp,(uLd.z-el)/(uLd.z-uLd.w));if(lsp>6.2)t.x=fract(t.x);",')
rep('"  float wB=smoothstep(0.0,0.025,t.x)*smoothstep(1.0,0.975,t.x)*step(0.0,t.y)*step(t.y,1.0)*uF.x;",',
    '"  float wB=(lsp>6.2?1.0:smoothstep(0.0,0.025,t.x)*smoothstep(1.0,0.975,t.x))*step(0.0,t.y)*step(t.y,1.0)*uF.x;",')

# ---- the view: no limit to its turn all round; the sharp drawing's band follows it
rep('function navHalf(z){var tz=TANYB/z,hx=Math.atan(ASP*tz),M=LD&&LD.meta&&!LD.failed?LD.meta:null;',
    'function navHalf(z){var tz=TANYB/z,hx=Math.atan(ASP*tz),M=LD&&LD.meta&&!LD.failed?LD.meta:null;if(M&&landRing())return Infinity;')
rep('hx=Math.atan(ASP*TANY)+0.03,lo=Math.max(a0,NV.yaw-hx),hi=Math.min(a1,NV.yaw+hx),y0=1e9,y1=-1e9;',
    'hx=Math.atan(ASP*TANY)+0.03,rg=a1-a0>6.2,lo=rg?NV.yaw-hx:Math.max(a0,NV.yaw-hx),hi=rg?NV.yaw+hx:Math.min(a1,NV.yaw+hx),y0=1e9,y1=-1e9;')

# ---- the small pictures, four times as wide all round
rep('function small(img){var c=document.createElement("canvas");c.width=1024;c.height=256;var x=c.getContext("2d");\n'
    '    x.imageSmoothingEnabled=true;try{x.imageSmoothingQuality="high";}catch(e){}x.drawImage(img,0,0,1024,256);return c;}',
    '/* 5.1: a place all round (its band spans 359 degrees or more): its small pictures are four times as wide */\n'
    '  function landRing(){var M=LD&&LD.meta;return !!(M&&M.az&&M.az[1]-M.az[0]>=359);}\n'
    '  function smallW(){return landRing()?4096:1024;}\n'
    '  function small(img){var w=smallW(),c=document.createElement("canvas");c.width=w;c.height=256;var x=c.getContext("2d");\n'
    '    x.imageSmoothingEnabled=true;try{x.imageSmoothingQuality="high";}catch(e){}x.drawImage(img,0,0,w,256);return c;}')
rep('function mirrorPic(img,el,kind){var w=1024,h=256,',
    'function mirrorPic(img,el,kind){var w=smallW(),h=256,')
rep('1024,k==="rg"?768:512,gl.CLAMP_TO_EDGE,false);dirty=true;return k==="rg";}',
    'smallW(),k==="rg"?768:512,gl.CLAMP_TO_EDGE,false);dirty=true;return k==="rg";}')

# ---- a picture wider than the graphics chip holds is drawn smaller first (all round: 16384 points wide at full sharpness)
rep('function texImg(g,src,mip){var t=g.createTexture();',
    'function fitTex(g,src){try{var mx=g.getParameter(g.MAX_TEXTURE_SIZE)||4096,w=src.width||0,h=src.height||0;if(w<=mx&&h<=mx)return src;\n'
    '    var k=Math.min(mx/w,mx/h),c=document.createElement("canvas");c.width=Math.max(1,Math.floor(w*k));c.height=Math.max(1,Math.floor(h*k));\n'
    '    var x=c.getContext("2d");x.imageSmoothingEnabled=true;try{x.imageSmoothingQuality="high";}catch(e){}x.drawImage(src,0,0,c.width,c.height);return c;}catch(e){return src;}}\n'
    '  function texImg(g,src,mip){src=fitTex(g,src);var t=g.createTexture();')

open(p, "w", encoding="utf-8").write(s)
print("all round:", p)

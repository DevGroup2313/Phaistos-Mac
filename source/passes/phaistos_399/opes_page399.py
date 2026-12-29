"""Phaistos 3.99: Opes's page (the Opes page) gains the programs beside Blender: Krita, Inkscape, FFmpeg and glTF
Transform, got by the computer app (opes_app399.py), each with where it comes from, its own keys, and a work's film and its
picture in Krita in Made in Opes. Anchors are code, not comments (Phaistos's page keeps no comments).
    python3 opes904_page.py <r433.js or the page holding it>"""
import os, sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
HERE = os.path.dirname(os.path.abspath(__file__))


def rep(old, new, n=1):
    global s
    c = s.count(old)
    if c != n:
        sys.exit("%s: expected %d, found %d: %r" % (p, n, c, old[:90]))
    s = s.replace(old, new)


if "function has904()" in s:
    sys.exit("%s: the programs are in it already" % p)
FROM = {
    "krita": "From KDE's own server, download.kde.org, which sends each download on to one of KDE's mirrors: its size and fingerprint, written into Opes from KDE's own list, decide. On a Mac, KDE's signature is checked too.",
    "inkscape": "From Inkscape's own server, media.inkscape.org, checked against the fingerprint Inkscape lists beside each file. On a Mac, Inkscape's signature is checked too; on Windows, Windows's own installer unpacks Inkscape's signed package into Opes's folder, and nothing is installed.",
    "ffmpeg": "FFmpeg's makers publish its source only. On a Mac, Opes gets the build signed by Martin Riedl, for Apple silicon and Intel; on Windows, the build by gyan.dev, which FFmpeg's own page names. Each is checked against its builder's fingerprint.",
    "gltf": "From npm's own registry, run by Node.js from nodejs.org, which Opes keeps for it alone, in its folder. Node.js is checked against its makers' fingerprint list, and npm checks each package against the registry's.",
}
rep('{id:"inkscape",kind:"prog",name:"Inkscape",g:"pen",what:"Vector drawing: seals, logos and diagrams that stay sharp at any size.",lic:"GPL",src:"inkscape.org"}',
    '{id:"inkscape",kind:"prog",name:"Inkscape",g:"pen",what:"Vector drawing: seals, logos and diagrams that stay sharp at any size.",lic:"GPL",src:"inkscape.org",listAt:"media.inkscape.org",app:true,p9:true,from:"%s"}' % FROM["inkscape"])
rep('{id:"gimp",kind:"prog",name:"GIMP",g:"pic",what:"Photographs and pictures: retouching, layers and colour.",lic:"GPL",src:"gimp.org"}',
    '{id:"gimp",kind:"prog",name:"GIMP",g:"pic",what:"Photographs and pictures: retouching, layers and colour.",lic:"GPL",src:"gimp.org",later:"GIMP comes in a later build. Krita already paints and retouches photos in Opes."}')
rep('{id:"krita",kind:"prog",name:"Krita",g:"brush",what:"Painting and drawing, with brushes made for it.",lic:"GPL",src:"krita.org"}',
    '{id:"krita",kind:"prog",name:"Krita",g:"brush",what:"Painting and drawing, with brushes made for it.",lic:"GPL",src:"krita.org",listAt:"download.kde.org",app:true,p9:true,from:"%s"}' % FROM["krita"])
rep('{id:"ffmpeg",kind:"prog",name:"FFmpeg",g:"film",what:"Video and sound converted, trimmed and joined in the background.",lic:"LGPL or GPL",src:"ffmpeg.org"}',
    '{id:"ffmpeg",kind:"prog",name:"FFmpeg",g:"film",what:"Video and sound converted, trimmed and joined in the background.",lic:"LGPL or GPL",src:"ffmpeg.org",listAt:{mac:"ffmpeg.martin-riedl.de",win:"www.gyan.dev"},app:true,p9:true,from:"%s"},\n'
    '{id:"gltf",kind:"prog",name:"glTF Transform",g:"gem",what:"Models made lighter for live pages: their meshes packed, their textures made WebP.",lic:"MIT",src:"gltf-transform.dev and npmjs.com",listAt:"nodejs.org",app:true,p9:true,from:"%s"}' % (FROM["ffmpeg"], FROM["gltf"]))
rep('''  if(!t.app){key("Get it",true,function(){toast(t.later||t.name+" comes to Opes in a later build: Blender, Blender 4.5 LTS and MPFB are the first.");});}''',
    '''  if(!t.app||(t.p9&&hasApp()&&!has904())){key("Get it",true,function(){toast(t.later||(t.p9?t.name+" comes to this computer app in a coming build.":t.name+" comes to Opes in a later build: Blender, Blender 4.5 LTS and MPFB are the first."));});}''')
rep('''  else if(k){key("Open",true,function(){call("tools_open",t.id)''', '''  else if(k&&t.p9){keys904(t,key);}
  else if(k){key("Open",true,function(){call("tools_open",t.id)''')
rep('''  box.appendChild(acts);
  if(t.app&&k&&!t.rides)renderCard(box,t);}''', '''  if(t.p9&&t.from)box.appendChild(fromCard904(t));
  box.appendChild(acts);
  if(t.app&&k&&!t.rides&&!t.p9)renderCard(box,t);}''')
rep('''  key(mac9()?"Show in the Finder":"Show in the Explorer",false,function(){call("tools_work_show",w.id);});''',
    '''  workKeys904(w,v,lk,key);
  key(mac9()?"Show in the Finder":"Show in the Explorer",false,function(){call("tools_work_show",w.id);});''')
rep('''s.textContent=m.what==="Blender"?"Free software (GPL): what you make with it is yours.":"It built the scene from its recipe: no code of the model ran.";p.appendChild(s);mo.appendChild(p);});''',
    '''s.textContent=m.what==="Blender"?"Free software (GPL): what you make with it is yours.":"It built the scene from its recipe: no code of the model ran.";p.appendChild(s);mo.appendChild(p);});madeLines904(w,mo);''')
rep('(sha?"The SHA-256 of the download matched the list on "+t.src+". Press to see it.":"The download\'s SHA-256 must match the list its makers publish on "+t.src+", or nothing is kept.")',
    '(sha?"The SHA-256 of the download matched the list on "+listAt904(t)+". Press to see it.":"The download\'s SHA-256 must match the list its makers publish on "+listAt904(t)+", or nothing is kept.")')
js = open(os.path.join(HERE, "opes_page399.js"), encoding="utf-8").read()
rep('function feed(){var f=$("insFeed");', js + "\n" + 'function feed(){var f=$("insFeed");')
open(p, "w", encoding="utf-8").write(s)
print("the programs beside Blender:", p)

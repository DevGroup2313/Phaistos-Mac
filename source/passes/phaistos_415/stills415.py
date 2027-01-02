# the stills: the clock's picture laid on its stone; the deep blues kept from purple; each as WebP; measured
from PIL import Image
import glob, io, os, sys, numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","make")); import no_purple as NP
src,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True); tot=0; worst=[]
ids=["seal","waterclock","armillary","libra","lyre","bells","pharos","scroll","disc","winds","sundial","balance"]; rows=["_day","_night","_blush_day","_blush_night"]; W=150; o=Image.new("RGB",(W*12+20,W*4),(120,130,140))
def true_blue(im):
    a=np.asarray(im).astype(np.float32); al=a[...,3:]; c=a[...,:3]
    mx,mn=c.max(2),c.min(2); d=np.maximum(mx-mn,1e-6); r,g,b=c[...,0],c[...,1],c[...,2]
    h=np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60; bad=(mx-mn>=4)&(h>=226.5)&(h<=334); t=np.where(h<285,223.5,342.0); x=(t/60)%6; C=mx-mn; X=C*(1-np.abs(x%2-1))
    n=np.stack([np.where(x>=5,C,0)+mn,np.where(x<4,X,0)+mn,np.where(x<5,C,X)+mn],2); raw=100*bad[al[...,0]>20].mean(); return Image.fromarray(np.concatenate([np.where(bad[...,None],n,c),al],2).clip(0,255).astype(np.uint8)),raw
for f in sorted(glob.glob(src+"/*.png")):
    n=os.path.basename(f)[:-4]; im=Image.open(f).convert("RGBA"); c=f[:-4]+".clock.webp"
    if os.path.exists(c):
        w,h=im.size; k=Image.open(c).convert("RGBA").resize((round(w*.996),round(h*.996)),Image.LANCZOS); t=Image.new("RGBA",im.size,(0,0,0,0)); t.paste(k,(round(w*.002),round(-h*.064))); im.alpha_composite(t)
    im=im.resize((round(im.width*520/im.height),520),Image.LANCZOS); im,raw=true_blue(im); b=io.BytesIO(); im.save(b,"WEBP",quality=74,method=6,alpha_quality=80); v=b.getvalue(); open(out+"/"+n+".webp","wb").write(v); tot+=len(v); p=NP.purple_pixels(v); worst.append((100*p[0]/max(1,p[1]),round(raw,1),n))
    i,r=n.split("_",1); q=im.resize((round(W*im.width/im.height*.9),round(W*.9))); o.paste(q,(ids.index(i)*W+(W-q.width)//2,rows.index("_"+r)*W),q)
o.save(out+"/../shots/stills.png"); worst.sort(reverse=True); print(len(worst),"stills",tot//1024,"KB; purple after, and as drawn live:",[(n,"%.1f%%"%a,"%s%%"%r) for a,r,n in worst[:9]]); print("as drawn live, most:",sorted([(r,n) for a,r,n in worst],reverse=True)[:14])

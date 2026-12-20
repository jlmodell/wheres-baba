import sys
from PIL import Image, ImageDraw
import numpy as np, glob, os
from scipy import ndimage
def holes(a, thr=246, minarea=40):
    op=a[...,3]>200
    pure=(a[...,:3].min(2)>=thr)&op
    lab,n=ndimage.label(pure)
    ids=[i for i in range(1,n+1) if (lab==i).sum()>=minarea]
    return lab, ids
def viz(files, out, cols=8, tileh=300, thr=246):
    tiles=[]
    for f in files:
        a=np.asarray(Image.open(f).convert('RGBA')).astype(int)
        lab, ids = holes(a, thr)
        if not ids: continue
        rgb=a[...,:3]; al=a[...,3]/255
        im=Image.fromarray((rgb*al[...,None]+128*(1-al[...,None])).astype(np.uint8)); d=ImageDraw.Draw(im)
        for k,i in enumerate(ids):
            ys,xs=np.where(lab==i)
            d.rectangle([xs.min()-2,ys.min()-2,xs.max()+2,ys.max()+2], outline=(255,0,255))
            d.text((xs.max()+3, ys.min()), str(k), fill=(0,0,220))
        s=tileh/im.height
        im=im.resize((max(1,int(im.width*s)),tileh), Image.LANCZOS)
        tiles.append((f.split('sprites/')[-1].replace('new/',''), im))
    if not tiles: print('none'); return
    cw=max(i.width for _,i in tiles)+12
    rows=(len(tiles)+cols-1)//cols
    S=Image.new('RGB',(cols*cw, rows*(tileh+26)),(100,100,100)); d=ImageDraw.Draw(S)
    for t,(n,im) in enumerate(tiles):
        x=(t%cols)*cw; y=(t//cols)*(tileh+26)
        S.paste(im,(x+4,y+24)); d.text((x+3,y+4),n[-40:],fill=(255,255,0))
    S.save(out); print(out, S.size, len(tiles))
if __name__=='__main__':
    out=sys.argv[1]; files=sorted(glob.glob(sys.argv[2]))
    viz(files,out)

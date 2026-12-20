import cv2, numpy as np, json, os
from scipy import ndimage
K='/tmp/wheres-baba-hs-build/kits/parks-sprite-kit/sprites/'
def extract(sheet, names, outdir, min_area=300):
    im=cv2.imread(sheet); H,W=im.shape[:2]
    g=im.min(axis=2)
    fg=(g<240).astype(np.uint8)
    closed=cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(closed)
    comps=[i for i in range(1,n) if st[i,4]>min_area]
    comps.sort(key=lambda i:(st[i,1]+st[i,3]//2)//150)
    rows=[];
    for i in sorted(comps,key=lambda i: st[i,1]+st[i,3]//2):
        cy=st[i,1]+st[i,3]//2
        for r in rows:
            if abs(r[0]-cy)<150: r[1].append(i); break
        else: rows.append([cy,[i]])
    ordered=[]
    for _,r in rows: ordered+=sorted(r,key=lambda i: st[i,0])
    assert len(ordered)==len(names),(len(ordered),len(names))
    os.makedirs(outdir,exist_ok=True)
    meta={}
    rgbf=im.astype(np.float32)
    dist=255-g
    for name,i in zip(names,ordered):
        x,y,w,h,_=st[i]; pad=4
        x0,y0,x1,y1=max(0,x-pad),max(0,y-pad),min(W,x+w+pad),min(H,y+h+pad)
        comp=(lab[y0:y1,x0:x1]==i)
        # fill interior holes of the component: anything enclosed by the closed comp belongs to sprite
        filled=ndimage.binary_fill_holes(comp)
        sub=rgbf[y0:y1,x0:x1].copy(); d=dist[y0:y1,x0:x1].astype(np.float32)
        alpha=np.where(filled,1.0,0.0)
        # soft edge: boundary pixels of filled
        edge=filled & ndimage.binary_dilation(~filled,iterations=1)
        alpha[edge]=np.clip(d[edge]/60.0,0.3,1.0)
        ea=edge&(alpha<0.999); al=alpha[ea][:,None]
        sub[ea]=np.clip((sub[ea]-255*(1-al))/np.maximum(al,1e-3),0,255)
        rgba=np.dstack([sub.astype(np.uint8),(alpha*255).astype(np.uint8)])
        a=rgba[:,:,3]; ys,xs=np.nonzero(a>20)
        rgba=rgba[ys.min():ys.max()+1, xs.min():xs.max()+1]
        # foot anchor: bottom-most opaque row; x = median x of opaque pixels in bottom 8% rows
        a=rgba[:,:,3]; hh=a.shape[0]; band=a[int(hh*0.92):]>20
        fx=float(np.median(np.nonzero(band)[1])) if band.any() else rgba.shape[1]/2
        cv2.imwrite(outdir+name+'.png',rgba)
        meta[name]=dict(width=int(rgba.shape[1]),height=int(rgba.shape[0]),foot_anchor=[round(fx,1),int(rgba.shape[0])],sheet_box=[int(x),int(y),int(x+w),int(y+h)])
    return meta
fam=extract('family_tiedye_sheet.jpg',['F1_baba_tiedye','F2_mimi_tiedye','F3_jeff_tiedye','F4_meagan_tiedye','F5_hannah_tiedye','F6_alex_tiedye','F7_joey_tiedye','F8_jon_tiedye','F9_pretzel_tiedye_bandana'],K+'family_tiedye/')
sp=extract('hs_mcu_specials_sheet.jpg',['peter_parker_spiderman_suit_backpack','kid_iron_man_mask','kid_doctor_doom_mask','ff_tracksuit_dad','ff_tracksuit_mom','ff_tracksuit_boy','ff_tracksuit_girl','thor_hulk_turkey_legs','groot_rocket_pretzel','boy_mickey_pretzel_extra','cap_black_panther_shield','doctor_strange_ice_cream_portals','deadpool_chimichanga','loki_mickey_balloon','iron_man_coffee'],K+'hs_specials/')
json.dump(dict(family_tiedye=fam,hs_specials=sp),open(K+'hs_generated_sprites.json','w'),indent=1)
print(json.dumps(fam,indent=0)); print(json.dumps(sp,indent=0))

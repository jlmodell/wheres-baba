# Combinable retro-futuristic accessory mixin compositor for Tomorrowland sprites.
# Usage: from mixin_tl import apply_mixins
import cv2, numpy as np
EX='/workspace/tl-work/ex'
def _load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
ACC={f'acc_{i:02d}':_load(f'{EX}/acc_{i:02d}.png') for i in range(16)}
# slot specs: width as fraction of sprite width, anchor relative to sprite box
# anchor: 'head_top' centers accessory on head and sits it over the top; 'face' over eyes; 'hand_r'/'hand_l' beside body
SLOTS={
 'helmet':   dict(acc=['acc_00','acc_01'], w=0.42, mode='head_top', dy=-0.02),
 'antenna':  dict(acc=['acc_05'],         w=0.34, mode='above_head', dy=0.0),
 'ears':     dict(acc=['acc_06'],         w=0.40, mode='above_head', dy=0.01),
 'glasses':  dict(acc=['acc_02','acc_03'],w=0.26, mode='face', dy=0.0),
 'visor':    dict(acc=['acc_13'],         w=0.30, mode='face', dy=-0.01),
 'jetpack':  dict(acc=['acc_04','acc_14'],w=0.30, mode='back', dy=0.0),
 'handheld': dict(acc=['acc_07','acc_08','acc_09','acc_10','acc_11','acc_12'], w=0.20, mode='hand', dy=0.0),
 'headphones':dict(acc=['acc_15'],        w=0.30, mode='head_top', dy=0.0),
}
def _head_center(spr):
    a=spr[:,:,3]>40; h,w=a.shape
    band=a[:max(3,int(h*0.10))]
    xs=np.nonzero(band.any(0))[0]
    return int((xs.min()+xs.max())/2) if len(xs) else w//2
def _overlay(canvas, acc, x, y, behind=False):
    H,W=canvas.shape[:2]; h,w=acc.shape[:2]
    x0,y0=int(round(x)),int(round(y))
    cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if cx1<=cx0 or cy1<=cy0: return canvas
    sub=acc[cy0-y0:cy1-y0, cx0-x0:cx1-x0].astype(np.float32)
    a=sub[:,:,3:4]/255.
    reg=canvas[cy0:cy1,cx0:cx1].astype(np.float32)
    if behind:
        ra=reg[:,:,3:4]/255.
        out_rgb=sub[:,:,:3]*a+reg[:,:,:3]*(1-a)
        out_a=np.maximum(a,ra)*255
        # sprite stays in front
        out_rgb=reg[:,:,:3]*ra+out_rgb*(1-ra)
    else:
        ra=reg[:,:,3:4]/255.
        out_a=(a+ra*(1-a))*255
        out_rgb=(sub[:,:,:3]*a+reg[:,:,:3]*ra*(1-a))/np.maximum(a+ra*(1-a),1e-6)
    canvas[cy0:cy1,cx0:cx1]=np.dstack([out_rgb,out_a]).clip(0,255).astype(np.uint8)
    return canvas
def apply_mixins(spr, mixins, rng=None, head_frac=0.13):
    """mixins: list of slot names (or (slot, acc_name)). Returns new BGRA sprite (canvas may grow)."""
    import random
    rng=rng or random
    spr=spr.copy(); h,w=spr.shape[:2]
    pad_top=int(h*0.25); pad_side=int(w*0.45)
    canvas=np.zeros((h+pad_top, w+2*pad_side, 4),np.uint8)
    canvas[pad_top:, pad_side:pad_side+w]=spr
    for m in mixins:
        slot,accname=(m if isinstance(m,tuple) else (m,None))
        spec=SLOTS[slot]
        acc=ACC[accname or rng.choice(spec['acc'])]
        tw=max(4,int(w*spec['w'])); th=max(3,int(acc.shape[0]*tw/acc.shape[1]))
        acc=cv2.resize(acc,(tw,th),interpolation=cv2.INTER_AREA)
        hx=_head_center(spr)+pad_side
        top=pad_top
        mode=spec['mode']; dy=spec['dy']*h
        behind=False
        if mode=='head_top':   x=hx-tw/2; y=top+dy-th*0.18
        elif mode=='above_head':x=hx-tw/2; y=top+dy-th*0.55
        elif mode=='face':     x=hx-tw/2; y=top+head_frac*h*0.42+dy
        elif mode=='back':     x=hx-tw*1.15; y=top+h*0.20; behind=True
        elif mode=='hand':     x=pad_side+w*0.98-tw*0.3; y=top+h*0.42
        canvas=_overlay(canvas,acc,x,y,behind)
    a=canvas[:,:,3]; ys,xs=np.nonzero(a>20)
    return canvas[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
if __name__=='__main__':
    import random,glob,os
    rng=random.Random(3)
    os.makedirs('/workspace/tl-work/mix',exist_ok=True)
    combos=[['helmet'],['antenna'],['ears'],['glasses'],['visor'],['jetpack'],['handheld'],['headphones'],
            ['helmet','jetpack'],['antenna','glasses'],['ears','handheld'],['visor','jetpack'],['glasses','handheld'],['helmet','handheld']]
    bases=['cr_00','cr_03','mo_02','ride_01','cr_06','mo_05','sp_00','cr_09','ride_06','mo_07','cr_02','ride_09','sp_08','mo_01']
    tiles=[]
    for i,(b,c) in enumerate(zip(bases,combos)):
        s=_load(f'{EX}/{b}.png')
        m=apply_mixins(s,c,rng)
        cv2.imwrite(f'/workspace/tl-work/mix/mix_{i:02d}_{b}.png',m)
        hh,ww=m.shape[:2]; bg=np.full((hh,ww,3),(80,80,80),np.uint8); a=m[...,3:4]/255.
        v=(m[...,:3]*a+bg*(1-a)).astype(np.uint8); sc=260/hh; v=cv2.resize(v,None,fx=sc,fy=sc)
        cv2.putText(v,'+'.join(c),(2,14),0,0.4,(0,255,255),1); tiles.append(v)
    H=max(t.shape[0] for t in tiles)
    cv2.imwrite('/workspace/tl-work/MIX_ALL.jpg',np.hstack([np.pad(t,((0,H-t.shape[0]),(0,4),(0,0))) for t in tiles]))

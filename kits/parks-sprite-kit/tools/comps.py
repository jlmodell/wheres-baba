import sys
import numpy as np
from PIL import Image
from scipy import ndimage
def comps(path, tol=28, merge_gap=2, min_area=150):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    dist = np.abs(a - 255).max(axis=2)
    nearwhite = dist <= tol
    lab, n = ndimage.label(nearwhite)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
    bg = np.isin(lab, list(border))
    fg = ~bg
    fl, fn = ndimage.label(ndimage.binary_dilation(fg, iterations=merge_gap))
    out=[]
    for i in range(1, fn+1):
        m = (fl == i) & fg
        if m.sum() < min_area: continue
        ys, xs = np.where(m)
        out.append(dict(i=i, area=int(m.sum()), box=[int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1]))
    return im, fg, fl, dist, out
if __name__=="__main__":
    for p in sys.argv[1:]:
        im, fg, fl, dist, out = comps(p)
        out.sort(key=lambda c:(c['box'][1]//200, c['box'][0]))
        print(p, im.size, len(out))
        for c in out: print('  ', c)

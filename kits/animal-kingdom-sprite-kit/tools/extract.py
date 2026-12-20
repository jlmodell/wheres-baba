import sys, json, os
import numpy as np
from PIL import Image
from scipy import ndimage

def extract(path, outdir, names, exclude_boxes=(), min_area=800, pad=4, tol=28, merge_gap=2):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    H, W = a.shape[:2]
    # background candidates: near white
    dist = np.abs(a - 255).max(axis=2)
    nearwhite = dist <= tol
    # flood from borders
    lab, n = ndimage.label(nearwhite)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
    bg = np.isin(lab, list(border))
    fg = ~bg
    # remove tiny specks
    fl, fn = ndimage.label(ndimage.binary_dilation(fg, iterations=merge_gap))
    os.makedirs(outdir, exist_ok=True)
    comps = []
    for i in range(1, fn+1):
        m = (fl == i) & fg
        if m.sum() < min_area: continue
        ys, xs = np.where(m)
        box = [int(xs.min()), int(ys.min()), int(xs.max())+1, int(ys.max())+1]
        cx, cy = (box[0]+box[2])/2, (box[1]+box[3])/2
        if any(b[0] <= cx <= b[2] and b[1] <= cy <= b[3] for b in exclude_boxes): continue
        comps.append((box, m, i))
    # sort by rows: cluster by vertical center
    comps.sort(key=lambda c: (c[0][1]+c[0][3])/2)
    rows = []
    for c in comps:
        cy = (c[0][1]+c[0][3])/2
        for r in rows:
            if abs(r[0]-cy) < H*0.15: r[1].append(c); break
        else: rows.append([cy, [c]])
    ordered = []
    for _, r in sorted(rows, key=lambda r: r[0]):
        ordered += sorted(r, key=lambda c: c[0][0])
    out = []
    rgb = np.asarray(im).astype(np.float32)
    for k, (box, m, i) in enumerate(ordered):
        x0, y0, x1, y1 = box
        x0p, y0p = max(0, x0-pad), max(0, y0-pad)
        x1p, y1p = min(W, x1+pad), min(H, y1+pad)
        comp = (fl == i)
        sub_fg = fg[y0p:y1p, x0p:x1p] & comp[y0p:y1p, x0p:x1p]
        # alpha: opaque inside; soft edge from distance-to-white for boundary pixels
        d = dist[y0p:y1p, x0p:x1p].astype(np.float32)
        alpha = np.where(sub_fg, 1.0, 0.0)
        edge = sub_fg & ndimage.binary_dilation(~sub_fg, iterations=1)
        alpha[edge] = np.clip(d[edge] / 90.0, 0.35, 1.0)
        sub = rgb[y0p:y1p, x0p:x1p].copy()
        # decontaminate semi-transparent edge from white
        ea = edge & (alpha < 0.999)
        al = alpha[ea][:, None]
        sub[ea] = np.clip((sub[ea] - 255*(1-al)) / np.maximum(al, 1e-3), 0, 255)
        rgba = np.dstack([sub.astype(np.uint8), (alpha*255).astype(np.uint8)])
        name = names[k] if k < len(names) else f"extra_{k}"
        Image.fromarray(rgba, "RGBA").save(os.path.join(outdir, name + ".png"))
        out.append(dict(name=name, box=box, size=[x1p-x0p, y1p-y0p]))
    return out

if __name__ == "__main__":
    pass

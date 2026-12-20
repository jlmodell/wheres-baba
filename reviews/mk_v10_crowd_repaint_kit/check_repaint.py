#!/usr/bin/env python3
"""Check a crowd repaint against v10: nothing outside the mask may change.
Usage: python3 check_repaint.py NEW_4K.png   (run from the repo root; needs Pillow + numpy)"""
import sys, json
import numpy as np
from PIL import Image
base = "spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_4k_v10.png"
kit = "reviews/mk_v10_crowd_repaint_kit/"
a = np.asarray(Image.open(base).convert("RGB")).astype(int)
b = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(int)
m = np.asarray(Image.open(kit + "mask_full_3840x2160.png")) > 0
d = np.abs(a - b).max(axis=2) > 12
out = int((d & ~m).sum()); inside = float((d & m).sum()) / max(1, int(m.sum()))
print(f"changed outside mask: {out} px (must be 0, a soft feather of a few px at mask edges aside)")
print(f"changed inside mask: {inside:.0%} of masked area")
for r in json.load(open(kit + "regions.json")):
    x0, y0, x1, y1 = r["box"]; mm = m[y0:y1, x0:x1]
    print(f'  {r["region"]}: {float((d[y0:y1, x0:x1] & mm).sum()) / max(1, int(mm.sum())):.0%} repainted')
sys.exit(1 if out > 2000 else 0)

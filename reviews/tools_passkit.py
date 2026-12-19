import sys, json, os
from PIL import Image, ImageDraw
img, key, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
im = Image.open(img).convert('RGB')
for r in range(3):
    for c in range(4):
        im.crop((c*960, r*720, c*960+960, r*720+720)).save(f'{out}/t_{r}{c}.jpg', quality=92)
k = json.load(open(key))
ov = im.copy(); d = ImageDraw.Draw(ov)
for t in k['targets']:
    b = t['box']; d.rectangle(b, outline=(255, 0, 255), width=5)
    print(t['id'], b)
    pad = 110
    ov_c = None
os.makedirs(f'{out}/k', exist_ok=True)
for t in k['targets']:
    b = t['box']; pad = 120
    ov.crop((max(0, b[0]-pad), max(0, b[1]-pad), min(3840, b[2]+pad), min(2160, b[3]+pad))).save(f"{out}/k/{t['id']}.jpg", quality=88)

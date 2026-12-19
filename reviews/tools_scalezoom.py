import sys, json, os
from PIL import Image, ImageDraw, ImageFont
img, key, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
im = Image.open(img).convert('RGB')
k = json.load(open(key))
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
Z = 3
for t in k['targets']:
    if not t['id'].startswith('F'): continue
    b = t['box']; pad = 150
    x0, y0, x1, y1 = max(0, b[0]-pad), max(0, b[1]-pad), min(3840, b[2]+pad), min(2160, b[3]+pad)
    c = im.crop((x0, y0, x1, y1)); c = c.resize((c.width*Z, c.height*Z), Image.LANCZOS)
    d = ImageDraw.Draw(c, 'RGBA')
    y = (y0 // 25 + 1) * 25
    while y < y1:
        yy = (y - y0) * Z
        d.line([(0, yy), (c.width, yy)], fill=(255, 255, 255, 110 if y % 50 else 200), width=1)
        if y % 50 == 0:
            d.rectangle([0, yy-10, 46, yy+10], fill=(0, 0, 0, 200)); d.text((3, yy-9), str(y), fill='white', font=f)
        y += 25
    d.rectangle([(b[0]-x0)*Z, (b[1]-y0)*Z, (b[2]-x0)*Z, (b[3]-y0)*Z], outline=(255, 0, 255, 255), width=3)
    c.save(f"{out}/s_{t['id'].split('_')[0]}.jpg", quality=88)
    print(t['id'], b, c.size)

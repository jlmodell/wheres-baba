import sys, json, os; sys.path.insert(0,'.')
from placements3 import P
from PIL import Image, ImageDraw, ImageFilter
S = 3.0
os.makedirs('kit/bg', exist_ok=True)
def adult_h(y):  # y in source coords
    t = max(0.0, min(1.0, (y - 120) / (680 - 120)))
    return 90 + t * 100
boxes = {}
for n, L in P.items():
    bg = Image.open(f'kit/bg/{n}_blank_bg_4k.png').convert('RGBA')
    items = []
    for sp, x, y, hr, area in L:
        spr = Image.open(f'out/{sp}.png').convert('RGBA')
        bb = spr.getchannel('A').point(lambda a: 255 if a > 16 else 0).getbbox()
        spr = spr.crop(bb)
        H = adult_h(y) * hr
        sc = H / spr.height
        w = max(1, round(spr.width * sc)); h = max(1, round(H))
        spr = spr.resize((w, h), Image.LANCZOS)
        fx, fy = x * S, y * S
        x1 = round(fx - w / 2); y1 = round(fy - h)
        items.append(dict(sprite=sp, spr=spr, x1=x1, y1=y1, x2=x1 + w, y2=y1 + h, fy=fy, fx=fx, area=area, hr=hr, H=H))
    items.sort(key=lambda d: d['fy'])
    out = []
    for it in items:
        spr = it['spr']; w = spr.width; h = spr.height
        # foot span: opaque columns in bottom 8% of sprite
        a = spr.getchannel('A')
        band = a.crop((0, int(h * 0.92), w, h))
        cols = [i for i in range(w) if max(band.crop((i, 0, i + 1, band.height)).getdata()) > 40]
        if cols: fl, fr = cols[0], cols[-1]
        else: fl, fr = 0, w
        fw = max(12, fr - fl)
        cx = it['x1'] + (fl + fr) / 2
        sw = fw * 1.25; sh = max(6, fw * 0.32)
        pad = 20
        sh_img = Image.new('RGBA', (int(sw + 2 * pad), int(sh + 2 * pad)), (0, 0, 0, 0))
        ImageDraw.Draw(sh_img).ellipse([pad, pad, pad + sw, pad + sh], fill=(30, 25, 20, 82))
        sh_img = sh_img.filter(ImageFilter.GaussianBlur(max(2, sh * 0.28)))
        bg.alpha_composite(sh_img, (round(cx - sw / 2 - pad), round(it['fy'] - sh / 2 - pad + sh * 0.1)))
        bg.alpha_composite(spr, (it['x1'], it['y1']))
        out.append({"sprite": f"sprites/{it['sprite']}.png", "area": it['area'],
                    "x1": it['x1'], "y1": it['y1'], "x2": it['x2'], "y2": it['y2'],
                    "foot_x": round(it['fx']), "foot_y": round(it['fy']),
                    "height_px": h, "height_ratio": it['hr']})
    bg.convert('RGB').save(f'kit/bg/{n}_prepopulated_4k.png')
    boxes[f"bg/{n}_prepopulated_4k.png"] = out
    print(n, len(out))
json.dump({"note": "Boxes of pre-placed themed sprites on the prepopulated 4K backgrounds (3840x2160). Do not paste crowd sprites overlapping these boxes.", "canvas": [3840, 2160], "scenes": boxes}, open('kit/preplaced_boxes.json', 'w'), indent=1)

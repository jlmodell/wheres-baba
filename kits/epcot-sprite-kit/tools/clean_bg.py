import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src = Image.open('bg_src.jpg').convert('RGB')
# (dest box x0,y0,x1,y1, dx, dy) : copy pixels from (x+dx, y+dy)
clones = [
  # pagoda plaza, blue person -> pavement above-left
  ((1116,266,1131,293), (-16,-4)),
  # tiny figure by pagoda railing -> pavement left
  ((1117,341,1126,351), (-14,0)),
  # morocco garden, purple figure -> garden to the right
  ((1009,451,1025,482), (16,-2)),
  # morocco right, group of blue figures -> pavement left
  ((1121,459,1149,491), (-24,0)),
  # UK cottages garden cluster -> garden strip to the right along the fence
  ((694,549,746,584), (0,0)),  # placeholder, handled specially
  # UK right small reddish figure -> hedge left
  ((810,562,820,577), (-12,0)),
  # UK bottom right blue figure -> fence/path left
  ((826,590,840,610), (-16,0)),
  # round 2
  ((1094,256,1127,279), (0,22)),
  ((757,607,771,631), (-20,0)),
  ((854,589,868,613), (-20,4)),
  ((855,565,871,587), (-16,0)),
  ((739,566,753,587), (0,0)),
  ((1119,260,1133,286), (-22,4)),
  # France bottom: blue + brown figures -> pavement left
  ((1057,697,1074,717), (-22,0)),
  ((1082,696,1100,718), (-40,0)),
]
out = src.copy()
def paste_clone(box, dx, dy):
    x0,y0,x1,y1 = box
    patch = src.crop((x0+dx,y0+dy,x1+dx,y1+dy))
    m = Image.new('L', patch.size, 0)
    ImageDraw.Draw(m).rectangle((1,1,patch.size[0]-2,patch.size[1]-2), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(1.0))
    out.paste(patch, (x0,y0), m)
for box, (dx,dy) in clones:
    if box == (694,549,746,584):
        continue
    if box == (739,566,753,587):
        paste_clone(box, -6, -16)
        continue
    paste_clone(box, dx, dy)
# cottage cluster: fill with garden texture sampled from left hedge, mirrored tiles
x0,y0,x1,y1 = (694,549,746,584)
donor = src.crop((668,549,694,584)).transpose(Image.FLIP_LEFT_RIGHT)
patch = Image.new('RGB', (x1-x0, y1-y0))
patch.paste(donor, (0,0)); patch.paste(donor.transpose(Image.FLIP_LEFT_RIGHT), (26,0))
m = Image.new('L', patch.size, 0)
ImageDraw.Draw(m).rectangle((1,1,patch.size[0]-2,patch.size[1]-2), fill=255)
m = m.filter(ImageFilter.GaussianBlur(1.0))
out.paste(patch, (x0,y0), m)
out.save('bg_clean.png')

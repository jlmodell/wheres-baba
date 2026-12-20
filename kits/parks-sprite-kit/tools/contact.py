import sys, glob, os
from PIL import Image, ImageDraw
def contact(files, out, cols=6, cw=260, ch=380, bg=(128,128,128)):
    rows=(len(files)+cols-1)//cols
    S=Image.new('RGB',(cols*cw, rows*ch), bg); d=ImageDraw.Draw(S)
    for t,f in enumerate(files):
        im=Image.open(f).convert('RGBA')
        h=ch-30; w=round(im.width*h/im.height)
        if w>cw-10: w=cw-10; h=round(im.height*w/im.width)
        r=im.resize((w,h), Image.LANCZOS)
        x=(t%cols)*cw; y=(t//cols)*ch
        S.paste(r,(x+(cw-w)//2, y+26+(ch-30-h)), r)
        d.text((x+4,y+4), os.path.basename(f)[:-4], fill=(255,255,0))
    S.save(out)
if __name__=='__main__':
    contact(sorted(glob.glob(sys.argv[1]+'/*.png')), sys.argv[2], cols=int(sys.argv[3]) if len(sys.argv)>3 else 6)

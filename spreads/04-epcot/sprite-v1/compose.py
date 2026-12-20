import cv2, numpy as np, json, glob, os, random, sys
KIT='/home/claude/wheres-baba/kits/epcot-sprite-kit/'
OUT=sys.argv[1] if len(sys.argv)>1 else 'out'
os.makedirs(OUT,exist_ok=True)
rng=random.Random(7); nrng=np.random.default_rng(7)
bg=cv2.imread(KIT+'bg/epcot_blank_bg_4k.png'); H,W=bg.shape[:2]
walk=cv2.imread('walk.png',0)>0
man={os.path.basename(s['path']):s for s in json.load(open(KIT+'manifest.json'))['sprites']}

def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    im[:,:,3]=cv2.erode(im[:,:,3],np.ones((3,3),np.uint8)); a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1]
def recolor(im, shift, skin=0):
    if shift==0 and skin==0: return im
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV).astype(np.int16)
    h,s,v=hsv[:,:,0],hsv[:,:,1],hsv[:,:,2]
    cloth=(((h>26)&(s>55)&(v>140))|((h>32)|(h<3)|(h>170))&(s>70)|((h>=20)&(h<=26)&(s>170)&(v>200)))   # clothes incl. yellow; skin/hair left alone
    h[cloth]=(h[cloth]+shift)%180
    if skin:                                      # darken skin+hair tones a little
        sk=(h>=5)&(h<=24)&(s>40)&(s<170)&(v>120)
        v[sk]=np.clip(v[sk]*(1-0.12*skin),0,255); s[sk]=np.clip(s[sk]*(1+0.10*skin),0,255)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    return out
def adult_h(y): return 92+(y-330)/(H-330)*78          # Jeff=1.0 height in px at foot y
def snap(x,y):
    if walk[int(y),int(x)]: return int(x),int(y)
    ys,xs=np.nonzero(walk[::8,::8]); d=(xs*8-x)**2+(ys*8-y)**2; i=d.argmin(); return int(xs[i]*8),int(ys[i]*8)

canvas=bg.copy(); placed=[]   # dict: x,y(foot centre),h,w,name,im
def put(name, im, x, y, ratio, flip=False, kind='crowd', tid=None, label=None, hmul=1.0):
    th=max(12,int(adult_h(y)*ratio*hmul)); sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(im.shape[1]*sc)),th),interpolation=cv2.INTER_AREA)
    if flip: s=s[:,::-1]
    placed.append(dict(name=name,im=s,x=x,y=y,kind=kind,id=tid,label=label))
def render():
    key=[]
    for p in sorted(placed,key=lambda p:p['y']):
        s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
        if p['kind']!='item':
            sh=np.zeros((H,W),np.float32)  # contact shadow (local roi)
            rx,ry=int(w*0.34)+2,max(3,int(h*0.055)); X0,X1,Y0,Y1=max(0,p['x']-rx*2),min(W,p['x']+rx*2),max(0,p['y']-ry*4),min(H,p['y']+ry*4)
            roi=np.zeros((Y1-Y0,X1-X0),np.float32); cv2.ellipse(roi,(p['x']-X0+int(w*0.06),p['y']-Y0-1),(rx,ry),0,0,360,0.42,-1,cv2.LINE_AA)
            roi=cv2.GaussianBlur(roi,(0,0),max(1.5,h*0.02))
            canvas[Y0:Y1,X0:X1]=(canvas[Y0:Y1,X0:X1]*(1-roi[:,:,None])).astype(np.uint8)
        cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
        rgb=sub[:,:,:3]; g=rgb.mean(axis=2,keepdims=True); rgb=g+(rgb-g)*0.90        # tone match: a little less saturated, warmer
        rgb=rgb*np.array([0.93,0.97,1.0],np.float32)
        a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)[:,:,None]; rgb=cv2.GaussianBlur(rgb,(0,0),0.45)
        canvas[cy0:cy1,cx0:cx1]=(canvas[cy0:cy1,cx0:cx1]*(1-a)+rgb*a).astype(np.uint8)
        p['box']=[cx0,cy0,cx1,cy1]
    return key

# ---------- family ----------
FAM=[('F1','baba','Baba',(2560,1640)),('F2','mimi','Mimi',(900,1300)),('F3','jeff','Jeff',(2260,470)),('F4','meagan','Meagan',(1420,2010)),
     ('F5','hannah','Hannah',(2960,1300)),('F6','alex','Alex',(820,720)),('F7','joey','Joey & Pretzel',(1820,1790)),('F8','jon','Jon',(2740,1960))]
fam_pts=[]
for tid,f,label,(x,y) in FAM:
    x,y=snap(x,y); im=load(KIT+f'sprites/family/{f}.png'); put(f,im,x,y,man[f+'.png']['height_ratio'],flip=rng.random()<0.5,kind='family',tid=tid,label=label)
    fam_pts.append((x,y,adult_h(y)))
    if f=='joey':
        pim=load(KIT+'sprites/family/pretzel.png'); px=x+int(adult_h(y)*0.62); put('pretzel',pim,px,y+6,0.42,kind='family',tid='F7',label=label); fam_pts.append((px,y+6,adult_h(y)*0.7))
# ---------- bonus items ----------
ITEMS=[('B1','donut','Bitten pink donut toy',(1150,1650),0.22),('B2','wand','Star-tipped wand',(3050,1800),0.30),('B3','shoes_mirror','Dance shoes and mirror',(2050,2060),0.20),
       ('B4','vacuum','Mini table vacuum',(700,1050),0.22),('B5','airpods','AirPods case',(2450,1130),0.17),('B6a','pizza','Pizza slice',(1700,560),0.24),('B6b','pizza','Pizza slice',(1000,1900),0.24),('B6c','pizza','Pizza slice',(2850,1560),0.24)]
item_pts=[]
for tid,f,label,(x,y),r in ITEMS:
    x,y=snap(x,y); put(f,load(KIT+f'sprites/bonus/{f}.png'),x,y,r,kind='item',tid=tid,label=label); item_pts.append((x,y))
# ---------- themed whimsical ----------
THEME={'mariachi_guitar_sombrero':(660,930),'canadian_mountie':(1250,1880),'gondolier_boater_oar':(2520,560),'french_painter_easel':(2950,1720),'taiko_drummer':(2720,1080),
       'viking_reenactor':(1280,640),'accordion_player_lederhosen':(2220,440),'chinese_plate_acrobat':(1900,420),'moroccan_storyteller_lantern':(640,1480),'astronaut_helmet_under_arm':(700,620),'robot_tour_guide':(900,560)}
ORIG_X=['aerobics_instructor_80s_boombox','caveman_smartphone_selfie','conductor_tuxedo_baton','deep_sea_diver_brass_helmet','detective_magnifying_glass','knight_ice_cream','medic_puzzled_map','medic_stethoscope_kit','pirate_captain_treasure_map','roman_centurion_churro','tourist_penguin_hawaiian_shirt']
occupied=[]  # (x,y,r)
def free(x,y,r):
    for (ox,oy,orr) in occupied:
        if (ox-x)**2+((oy-y)*1.6)**2 < (r+orr)**2: return False
    return True
for (x,y,h) in fam_pts: occupied.append((x,y,h*0.33))
for (x,y) in item_pts: occupied.append((x,y,46))
specials=[]
for n,(x,y) in THEME.items():
    x,y=snap(x,y); specials.append(('whimsical',n,x,y))
ys,xs=np.nonzero(walk[::6,::6]); pts=np.stack([xs*6,ys*6],1)
def rand_free(r_fn,tries=400):
    for _ in range(tries):
        x,y=pts[nrng.integers(len(pts))]; r=r_fn(y)
        if y<H-8 and free(x,y,r): return int(x),int(y)
    return None
rest_w=[os.path.basename(f)[:-4] for f in sorted(glob.glob(KIT+'sprites/whimsical/*.png')) if os.path.basename(f)[:-4] not in THEME and 'tumbling' not in f]
for n in rest_w:
    p=rand_free(lambda y:adult_h(y)*0.36);  specials.append(('whimsical',n,*p))
for n in ORIG_X:
    p=rand_free(lambda y:adult_h(y)*0.36);  specials.append(('crossover',n,*p)); occupied.append((p[0],p[1],adult_h(p[1])*0.3))
for cat,n,x,y in specials:
    im=load(KIT+f'sprites/{cat}/{n}.png'); r=man[n+'.png'].get('height_ratio') or 1.0
    put(n,im,x,y,r,flip=rng.random()<0.5,kind='special'); occupied.append((x,y,adult_h(y)*0.34))
# ---------- props ----------
hsvbg=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV)
def water(x,y):
    h_,s_,v_=hsvbg[y,x]; return 95<=h_<=120 and s_>90
for n,(x,y),r in [('float_pink_flamingo',(2250,1180),0.55),('float_yellow_rubber_duck_ring',(1520,760),0.5),('scooter_vintage_vespa',(3150,820),0.62),('scooter_mobility_ecv_red_blue',(1050,2040),0.62),('scooter_foldup_kick',(2330,1560),0.5)]:
    if 'float' in n:
        ok=water(x,y)
        if not ok: print('not water',n); continue
    else: x,y=snap(x,y)
    put(n,load(KIT+f'sprites/props/{n}.png'),x,y,r,kind='item' if 'float' in n else 'special'); occupied.append((x,y,60))
# ---------- crowd ----------
crowd=[(os.path.basename(f)[:-4],load(f)) for f in sorted(glob.glob(KIT+'sprites/crowd/*.png')) if 'seated_sideways' not in f and 'tumbling' not in f]  # seat-less sitter held back until seat sprites arrive
crowd=crowd+[c for c in crowd if c[0].startswith('dyn_') and not any(k in c[0] for k in ('tumbling','yoga','climbing','jogging'))]
def cput(name,im,x,y):
    shift=rng.choice([0,0,18,35,60,85,110,140,160]); skin=rng.choice([0,0,0,1,2,3])
    ratio=(man[name+'.png'].get('height_ratio') or 1.0)*rng.uniform(0.93,1.05)
    put(name,recolor(im,shift,skin),x,y,ratio,flip=rng.random()<0.5); occupied.append((x,y,adult_h(y)*0.27)); last.setdefault(name,[]).append((x,y))
last={}
# bridge walkers
walkers=[c for c in crowd if not any(k in c[0] for k in ('seated','crosslegged','kneeling','tumbling','yoga','climbing','stool','wheelchair','stroller'))]
deck=[d for d in json.load(open('deck.json')) if 1260<=d[0]<=2640 and d[2]-d[1]<85]
_c=np.array([(d[1]+d[2])/2 for d in deck]); _m=np.array([np.median(_c[max(0,i-4):i+5]) for i in range(len(deck))]); deck=[d for d,a,b in zip(deck,_c,_m) if abs(a-b)<14]
for i in range(15):
    d=deck[int((i+rng.uniform(0.1,0.9))/15*len(deck))]
    x=d[0]+rng.randint(-8,8); y=int(d[1]+(d[2]-d[1])*rng.uniform(0.45,0.8))
    name,im=walkers[rng.randrange(len(walkers))]; cput(name,im,x,y)
N=int(sys.argv[2]) if len(sys.argv)>2 else 300; n=0; fails=0
while n<N and fails<4000:
    name,im=crowd[rng.randrange(len(crowd))]
    x,y=pts[nrng.integers(len(pts))]; x,y=int(x),int(y); r=adult_h(y)*0.27
    if y>H-6 or not free(x,y,r) or any((px-x)**2+(py-y)**2<235**2 for px,py in last.get(name,[])): fails+=1; continue
    cput(name,im,x,y); n+=1
print('crowd placed',n,'specials',len(specials))
render()
# leash Joey -> Pretzel
j=[p for p in placed if p['name']=='joey'][0]; pz=[p for p in placed if p['name']=='pretzel'][0]
jb,pb=j['box'],pz['box']
cv2.line(canvas,(int(jb[2]-0.12*(jb[2]-jb[0])),int(jb[1]+0.56*(jb[3]-jb[1]))),(int(pb[0]+0.30*(pb[2]-pb[0])),int(pb[1]+0.40*(pb[3]-pb[1]))),(40,40,150),2,cv2.LINE_AA)
cv2.imwrite(OUT+'/spread_04_epcot_sprite_v1.png',canvas)
cv2.imwrite(OUT+'/preview.jpg',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
# key
tg={}
for p in placed:
    if p['id']:
        b=p['box']; t=tg.setdefault(p['id'],dict(id=p['id'],category='family' if p['kind']=='family' else 'bonus_item',name=p['label'],box=list(b)))
        t['box']=[min(t['box'][0],b[0]),min(t['box'][1],b[1]),max(t['box'][2],b[2]),max(t['box'][3],b[3])]
json.dump(dict(spread='04-epcot',version='sprite-v1',image='spread_04_epcot_sprite_v1.png',width=W,height=H,note='Boxes written from actual sprite placements.',targets=list(tg.values()),
     figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box']) for p in placed]),open(OUT+'/key.json','w'),indent=1)
ks=canvas.copy()
for t in tg.values():
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.4,(255,0,255),4)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
for i,(x0,y0) in enumerate([(1400,1500),(400,500),(1500,700),(2500,900)]):
    cv2.imwrite(OUT+f'/native_{i}.jpg',canvas[y0:y0+660,x0:x0+1100],[cv2.IMWRITE_JPEG_QUALITY,90])

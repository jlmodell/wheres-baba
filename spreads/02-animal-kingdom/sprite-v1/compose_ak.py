import cv2, numpy as np, json, glob, os, random, sys
R='/home/claude/wheres-baba/kits/'; EK=R+'epcot-sprite-kit/'; AK=R+'animal-kingdom-sprite-kit/'
OUT=sys.argv[1]; N=int(sys.argv[2]); os.makedirs(OUT,exist_ok=True)
rng=random.Random(11); nrng=np.random.default_rng(11)
bg=cv2.imread(AK+'bg/animal_kingdom_blank_bg_4k.png'); H,W=bg.shape[:2]
hsvbg=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV)
walk=cv2.erode((cv2.imread(AK+'bg/walkable_mask.png',0)>200).astype(np.uint8),np.ones((13,13),np.uint8))>0
# keep only paving-coloured walkable pixels (drops railings, rocks, benches)
blur=cv2.cvtColor(cv2.GaussianBlur(bg,(0,0),3),cv2.COLOR_BGR2HSV)
pav=cv2.inRange(blur,(8,40,110),(24,125,235))>0
walk&=pav
_t=np.zeros((H,W),np.uint8); cv2.ellipse(_t,(1920,720),(530,370),0,0,360,1,-1); walk&=(_t==0)
hab=cv2.imread(AK+'bg/habitat_mask.png')
watermask=(np.abs(hab.astype(int)-np.array([0xE0,0x98,0x1B])).sum(2)<60)&(hsvbg[:,:,0]>92)&(hsvbg[:,:,0]<122)&(hsvbg[:,:,1]>90)
watermask=cv2.erode(watermask.astype(np.uint8),np.ones((25,25),np.uint8))>0
man={os.path.basename(s['path']):s for k in (EK,AK) for s in json.load(open(k+'manifest.json'))['sprites']}
def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED); im[:,:,3]=cv2.erode(im[:,:,3],np.ones((3,3),np.uint8)); a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1]
def recolor(im, shift, skin=0):
    if shift==0 and skin==0: return im
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV).astype(np.int16); h,s,v=hsv[:,:,0],hsv[:,:,1],hsv[:,:,2]
    cloth=(((h>26)&(s>55)&(v>140))|((h>32)|(h<3)|(h>170))&(s>70)|((h>=20)&(h<=26)&(s>170)&(v>200)))
    h[cloth]=(h[cloth]+shift)%180
    if skin:
        sk=(h>=5)&(h<=24)&(s>40)&(s<170)&(v>120); v[sk]=np.clip(v[sk]*(1-0.12*skin),0,255); s[sk]=np.clip(s[sk]*(1+0.10*skin),0,255)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR); return out
def adult_h(y): return 95+(max(y,300)-300)/(H-300)*88
def snap(x,y,mask=None):
    mask=walk if mask is None else mask
    x=min(max(int(x),0),W-1); y=min(max(int(y),0),H-1)
    if mask[y,x]: return x,y
    ys,xs=np.nonzero(mask[::8,::8]); d=(xs*8-x)**2+(ys*8-y)**2; i=d.argmin(); return int(xs[i]*8),int(ys[i]*8)
canvas=bg.copy(); placed=[]
def put(name, im, x, y, ratio, flip=False, kind='crowd', tid=None, label=None, shadow=True, foliage=False, anchor='foot'):
    th=max(12,int(adult_h(y)*ratio)); sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(im.shape[1]*sc)),th),interpolation=cv2.INTER_AREA)
    if flip: s=s[:,::-1]
    placed.append(dict(name=name,im=s,x=x,y=y,kind=kind,id=tid,label=label,shadow=shadow,foliage=foliage,anchor=anchor))
def render():
    for p in sorted(placed,key=lambda p:p['y']):
        s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
        if p['anchor']=='right': x0=p['x']-w
        if p['anchor']=='left': x0=p['x']
        if p['shadow']:
            rx,ry=int(w*0.36)+2,max(3,int(h*0.05)); X0,X1,Y0,Y1=max(0,p['x']-rx*2),min(W,p['x']+rx*2),max(0,p['y']-ry*4),min(H,p['y']+ry*4)
            roi=np.zeros((Y1-Y0,X1-X0),np.float32); cv2.ellipse(roi,(p['x']-X0+int(w*0.05),p['y']-Y0-1),(rx,ry),0,0,360,0.42,-1,cv2.LINE_AA)
            roi=cv2.GaussianBlur(roi,(0,0),max(1.5,h*0.02)); canvas[Y0:Y1,X0:X1]=(canvas[Y0:Y1,X0:X1]*(1-roi[:,:,None])).astype(np.uint8)
        cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
        rgb=sub[:,:,:3]; g=rgb.mean(axis=2,keepdims=True); rgb=(g+(rgb-g)*0.92)*np.array([0.94,0.97,1.0],np.float32)
        a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5); rgb=cv2.GaussianBlur(rgb,(0,0),0.45)
        if p['foliage']:   # stand behind foliage: keep background where it is green leaves, in the lower part of the sprite
            hb=hsvbg[cy0:cy1,cx0:cx1]; leaf=((hb[:,:,0]>30)&(hb[:,:,0]<90)&(hb[:,:,1]>55)).astype(np.uint8)
            leaf=cv2.morphologyEx(leaf,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32)
            ramp=np.clip((np.arange(cy0-y0,cy1-y0)/h-p['foliage'])*8,0,1)[:,None]
            a=a*(1-cv2.GaussianBlur(leaf*ramp,(0,0),1.2))
        a=a[:,:,None]; canvas[cy0:cy1,cx0:cx1]=(canvas[cy0:cy1,cx0:cx1]*(1-a)+rgb*a).astype(np.uint8); p['box']=[cx0,cy0,cx1,cy1]
occupied=[]
def free(x,y,r):
    return all((ox-x)**2+((oy-y)*1.6)**2 >= (r+orr)**2 for ox,oy,orr in occupied)
P=lambda x,y:(int(x*2.4),int(y*2.4))      # coords read off the 1600x900 preview
# ---------- family ----------
FAM=[('F1','baba','Baba',P(1130,470)),('F2','mimi','Mimi',P(420,330)),('F3','jeff','Jeff',P(960,215)),('F4','meagan','Meagan',P(640,840)),
     ('F5','hannah','Hannah',P(1290,520)),('F6','alex','Alex',P(560,420)),('F7','joey','Joey & Pretzel',P(800,720)),('F8','jon','Jon',P(1090,860))]
for tid,f,label,(x,y) in FAM:
    x,y=snap(x,y); put(f,load(EK+f'sprites/family/{f}.png'),x,y,man[f+'.png']['height_ratio'],flip=rng.random()<0.5,kind='family',tid=tid,label=label); occupied.append((x,y,adult_h(y)*0.33))
    if f=='joey':
        px=x+int(adult_h(y)*0.62); put('pretzel',load(EK+'sprites/family/pretzel.png'),px,y+6,0.42,kind='family',tid='F7',label=label); occupied.append((px,y+6,adult_h(y)*0.25))
ITEMS=[('B1','donut','Bitten pink donut toy',P(500,560),0.24),('B2','wand','Star-tipped wand',P(1230,700),0.32),('B3','shoes_mirror','Dance shoes and mirror',P(860,860),0.22),
       ('B4','vacuum','Mini table vacuum',P(330,390),0.26),('B5','airpods','AirPods case',P(1010,500),0.22),('B6a','pizza','Pizza slice',P(720,250),0.26),('B6b','pizza','Pizza slice',P(430,820),0.26),('B6c','pizza','Pizza slice',P(1330,430),0.26)]
for tid,f,label,(x,y),r in ITEMS:
    x,y=snap(x,y); put(f,load(EK+f'sprites/bonus/{f}.png'),x,y,r,kind='item',tid=tid,label=label,shadow=False); occupied.append((x,y,48))
# ---------- animals: fixed spots ----------
A=lambda n:load(AK+f'sprites/animals/{n}.png')
def animal(n,x,y,flip=False,shadow=True,foliage=False,anchor='foot',mul=1.0,snapto=None,block=True):
    if snapto is not None: x,y=snap(x,y,snapto)
    put(n,A(n),x,y,man[n+'.png']['height_ratio']*mul,flip=flip,kind='animal',shadow=shadow,foliage=foliage,anchor=anchor)
    if block: occupied.append((x,y,adult_h(y)*0.45*min(1.6,max(0.5,man[n+'.png']['height_ratio']))))
FIX=[('giraffe_standing',*P(60,235)),('giraffe_head_lowered_eating',*P(860,100)),('elephant_adult_walking',*P(330,300)),('elephant_calf_walking',*P(255,318)),
     ('zebra_grazing',*P(450,235)),('zebra_walking_side',*P(905,60)),('lion_male_walking',*P(130,215)),('wildebeest_standing',*P(40,160)),
     ('hyena_prowling',*P(1330,740)),('hyena_sitting_laughing',*P(1480,790)),('hyena_standing',*P(1250,810)),('lioness_resting',*P(1440,300)),
     ('tiger_bengal_walking',*P(1300,400)),('tiger_bengal_lying_down',*P(1470,470)),('komodo_dragon_standing',*P(1180,330)),('gorilla_seated',*P(700,450)),
     ('warthog_standing',*P(1000,650)),('gazelle_standing_a',*P(240,420)),('gazelle_standing_b',*P(275,440)),('goat_standing',*P(590,640)),
     ('tortoise_giant',*P(900,560)),('peacock_tail_spread',*P(1150,600)),('meerkat_sentry_a',*P(660,610)),('meerkat_sentry_b',*P(1060,300)),('ibis_white_walking',*P(380,640)),
     ('monkey_running',*P(760,790)),('monkey_holding_banana',*P(520,300)),('partial_tiger_tail_behind_rock',*P(1215,455))]
for n,x,y in FIX: animal(n,x,y,flip=rng.random()<0.5)
animal('ostrich_walking',*P(1010,255),snapto=walk); animal('rhino_white_standing',*P(1140,215),snapto=walk)
for i,x in enumerate([905,935,965]): animal(['duck_mallard_hen','duck_mallard_drake_a','duck_mallard_drake_b'][i],*P(x,690+i*4),mul=1.6)
# tree of life canopy
for n,x,y in [('monkey_hanging_from_branch',700,215),('sloth_hanging_from_branch',880,170),('python_coiled_on_branch',770,150),('macaw_scarlet_perched',930,235),('toucan_perched',660,270),('monkey_sitting',820,235)]:
    put(n,A(n),*P(x,y),man[n+'.png']['height_ratio']*2.0,flip=rng.random()<0.5,kind='animal',shadow=False)
# partials
put('partial_giraffe_head_neck',A('partial_giraffe_head_neck'),*P(1500,560),man['partial_giraffe_head_neck.png']['height_ratio'],kind='animal',shadow=False,foliage=0.45)
put('partial_elephant_trunk_reaching',A('partial_elephant_trunk_reaching'),W,int(700*2.4),man['partial_elephant_trunk_reaching.png']['height_ratio'],kind='animal',shadow=False,anchor='right')
put('partial_monkey_arm_reaching_snack',A('partial_monkey_arm_reaching_snack')[:,::-1],0,int(455*2.4),man['partial_monkey_arm_reaching_snack.png']['height_ratio'],kind='animal',shadow=False,anchor='left',flip=True)
# water animals
wy,wx=np.nonzero(watermask[::6,::6]); wpts=np.stack([wx*6,wy*6],1); wocc=[]
def wput(n,mul=1.0,min_d=150):
    for _ in range(300):
        x,y=wpts[nrng.integers(len(wpts))]
        if all((x-a)**2+(y-b)**2>min_d**2 for a,b in wocc): break
    wocc.append((x,y)); put(n,A(n),int(x),int(y)+10,man[n+'.png']['height_ratio']*mul,flip=rng.random()<0.5,kind='animal',shadow=False)
for n in ['hippo_eyes_ears_peeking_water','alligator_back_eyes_peeking_water','partial_crocodile_eyes_water','hippo_eyes_ears_peeking_water']+['flamingo_standing','flamingo_pair','flamingo_dipping_head_drinking','flamingo_walking_left','flamingo_walking_right','flamingo_wings_stretched']*3+['pelican_standing','river_otter_sitting']:
    wput(n,min_d=120)
wput('hippo_full_body_walking',min_d=200); animal('alligator_full_body_crawling',*P(1010,760),snapto=walk)
# ---------- safari staff, props, oddballs ----------
S=lambda n:load(AK+f'sprites/safari/{n}.png')
for n,x,y in [('drummers_trio',700,215),('safari_guide_binoculars',400,285),('zoo_keeper_with_bucket',380,320),('vet_with_clipboard',930,575),('wildlife_photographer_telephoto',700,660),('safari_keeper_cart',1100,240)]:
    x,y=snap(*P(x,y)); put(n,S(n),x,y,man[n+'.png']['height_ratio'],kind='special'); occupied.append((x,y,adult_h(y)*(0.9 if 'truck' in n or 'cart' in n or 'trio' in n else 0.34)))
for n,x,y in [('caveman_smartphone_selfie',1290,660),('detective_magnifying_glass',1380,560),('tourist_penguin_hawaiian_shirt',840,820),('deep_sea_diver_brass_helmet',560,760)]:
    x,y=snap(*P(x,y)); put(n,load(EK+f'sprites/crossover/{n}.png'),x,y,man[n+'.png'].get('height_ratio') or 1.0,flip=rng.random()<0.5,kind='special'); occupied.append((x,y,adult_h(y)*0.34))
# ---------- crowd ----------
ys,xs=np.nonzero(walk[::6,::6]); pts=np.stack([xs*6,ys*6],1)
crowd=[(os.path.basename(f)[:-4],load(f)) for f in sorted(glob.glob(EK+'sprites/crowd/*.png')) if 'seated_sideways' not in f and 'tumbling' not in f and 'climbing' not in f]
crowd=crowd+[c for c in crowd if c[0].startswith('dyn_') and not any(k in c[0] for k in ('yoga','jogging'))]
last={}; n=0; fails=0
while n<N and fails<6000:
    name,im=crowd[rng.randrange(len(crowd))]; x,y=pts[nrng.integers(len(pts))]; x,y=int(x),int(y); r=adult_h(y)*0.27
    if y>H-6 or not free(x,y,r) or any((px-x)**2+(py-y)**2<235**2 for px,py in last.get(name,[])): fails+=1; continue
    ratio=(man[name+'.png'].get('height_ratio') or 1.0)*rng.uniform(0.93,1.05)
    put(name,recolor(im,rng.choice([0,0,18,35,60,85,110,140,160]),rng.choice([0,0,0,1,2,3])),x,y,ratio,flip=rng.random()<0.5); occupied.append((x,y,r)); last.setdefault(name,[]).append((x,y)); n+=1
print('crowd',n,'animals',sum(p['kind']=='animal' for p in placed))
render()
j=[p for p in placed if p['name']=='joey'][0]['box']; pb=[p for p in placed if p['name']=='pretzel'][0]['box']
cv2.line(canvas,(int(j[2]-0.12*(j[2]-j[0])),int(j[1]+0.56*(j[3]-j[1]))),(int(pb[0]+0.30*(pb[2]-pb[0])),int(pb[1]+0.40*(pb[3]-pb[1]))),(40,40,150),2,cv2.LINE_AA)
cv2.imwrite(OUT+'/spread_02_animal_kingdom_sprite_v1.png',canvas)
cv2.imwrite(OUT+'/preview.jpg',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
tg={}
for p in placed:
    if p['id']:
        b=p['box']; t=tg.setdefault(p['id'],dict(id=p['id'],category='family' if p['kind']=='family' else 'bonus_item',name=p['label'],box=list(b)))
        t['box']=[min(t['box'][0],b[0]),min(t['box'][1],b[1]),max(t['box'][2],b[2]),max(t['box'][3],b[3])]
json.dump(dict(spread='02-animal-kingdom',version='sprite-v1',image='spread_02_animal_kingdom_sprite_v1.png',width=W,height=H,note='Boxes written from actual sprite placements.',targets=list(tg.values()),
     figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box']) for p in placed]),open(OUT+'/key.json','w'),indent=1)
ks=canvas.copy()
for t in tg.values():
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.4,(255,0,255),4)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
for i,(x0,y0) in enumerate([(1300,700),(0,300),(2700,900),(1400,150)]):
    cv2.imwrite(OUT+f'/native_{i}.jpg',canvas[y0:y0+700,x0:x0+1140],[cv2.IMWRITE_JPEG_QUALITY,88])

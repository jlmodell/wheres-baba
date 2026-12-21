# Animal Kingdom sprite-v2 compositor (Where's Baba).
# Walkable-mask-first: uses ak_walk_mask_v2.png (water/foliage buffers, inward erosion, benches & temple excluded,
# wooden bridge decks added) and ak_occluders_v2.npz (per-column foreground runs with their own base y).
import cv2, numpy as np, json, glob, os, random, sys
from collections import Counter
WD=os.path.dirname(os.path.abspath(__file__))
R=os.path.abspath(os.path.join(WD,'..','..','..'))
EK=R+'/kits/epcot-sprite-kit/'; AK=R+'/kits/animal-kingdom-sprite-kit/'; PK=R+'/kits/parks-sprite-kit/'
OUT=sys.argv[1] if len(sys.argv)>1 else WD
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 11
NCROWD=int(sys.argv[3]) if len(sys.argv)>3 else 250
rng=random.Random(SEED); nrng=np.random.default_rng(SEED)
bg=cv2.imread(AK+'bg/animal_kingdom_blank_bg_4k.png'); H,W=bg.shape[:2]
hsvbg=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV)
walk=cv2.imread(WD+'/ak_walk_mask_v2.png',0)>0
_z=np.load(WD+'/ak_occluders_v2.npz'); OCCL=_z['labels']; BASEY=_z['basey']; WATER=_z['water']>0; GREEN=_z['green']>0
hb=cv2.imread(AK+'bg/habitat_mask.png')
def hcol(c,tol=30): return (np.abs(hb.astype(int)-np.array(c)).sum(2)<tol)
SAV=hcol([41,194,230])          # yellow = safari savanna / dirt habitats
JUNGLE=hcol([50,125,46])        # green habitat
man={}
for k in (EK,AK,PK):
    for s in json.load(open(k+'manifest.json'))['sprites']: man.setdefault(os.path.basename(s['path']),s)

def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    im[:,:,3]=cv2.erode(im[:,:,3],np.ones((3,3),np.uint8)); a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def naturalize_purple(im, target=None):
    if target is None: return im
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV)
    h,s_,v=hsv[:,:,0].astype(np.int16),hsv[:,:,1],hsv[:,:,2]
    pur=(h>=130)&(h<=172)&(s_>35)&(v>40)
    if not pur.any(): return im
    h[pur]=target; s_[pur]=np.clip(s_[pur]*0.8,0,150).astype(np.uint8); hsv[:,:,0]=h.astype(np.uint8)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR); return out
PURPLE_FIX={'dyn_elderly_woman_back_pointing_up':40,'mother_purple_dress_with_child':105,'girl_pink_cotton_candy':100}
def adult_h(y): return 95+(max(y,300)-300)/(H-300)*88

placed=[]; warn=[]
def put(name, im, x, y, ratio, flip=False, kind='crowd', tid=None, label=None, shadow=True, foliage=None, anchor='foot', occl=True):
    th=max(12,int(round(adult_h(y)*ratio))); sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(round(im.shape[1]*sc))),th),interpolation=cv2.INTER_AREA)
    if flip: s=np.ascontiguousarray(s[:,::-1])
    p=dict(name=name,im=s,x=int(x),y=int(y),kind=kind,id=tid,label=label,shadow=shadow,foliage=foliage,anchor=anchor,occl=occl)
    placed.append(p); return p
def pbox(p):
    h,w=p['im'].shape[:2]; x0=p['x']-w//2
    if p['anchor']=='right': x0=p['x']-w
    if p['anchor']=='left': x0=p['x']
    return [x0,p['y']-h,x0+w,p['y']]
def overlap(a,b,m=0): return not (a[2]+m<=b[0] or b[2]+m<=a[0] or a[3]+m<=b[1] or b[3]+m<=a[1])
def on_walk(x,y): return 0<=x<W and 0<=y<H and walk[y,x]
def snapw(x,y,name,lim=120):
    if on_walk(x,y): return x,y
    ys,xs=np.nonzero(walk[::2,::2]); d=(xs*2-x)**2+(ys*2-y)**2; i=int(d.argmin())
    nx,ny=int(xs[i]*2),int(ys[i]*2)
    warn.append(('snap',name,(x,y),'->',(nx,ny),int(d[i]**0.5))); return nx,ny
WIDE=('stroller','wheelchair','two_kids','cart','jogger','running','scooter','racing','couple','safari_shirts','senior_couple','arm_in_arm','shoulders','piggyback','holding_toddler','drummers','trio')
def wide(name): return any(k in name.lower() for k in WIDE)
def feet_ok(x,y,w,name,extra=False):
    f=0.38 if (wide(name) or extra) else 0.28
    hw=max(5,int(round(w*f)))
    return on_walk(x-hw,y) and on_walk(x+hw,y) and on_walk(x,max(0,y-4)) and on_walk(x-hw//2,min(H-1,y+3)) and on_walk(x+hw//2,min(H-1,y+3))
def box_of(im,x,y,ratio):
    th=max(12,int(round(adult_h(y)*ratio))); w=int(round(im.shape[1]*th/im.shape[0]))
    return [x-w//2,y-th,x-w//2+w,y],w
def occl_clip_frac(box,y):
    x0,y0,x1,y1=max(0,box[0]),max(0,box[1]),min(W,box[2]),min(H,box[3])
    if x1<=x0 or y1<=y0: return 1.0
    ol=OCCL[y0:y1,x0:x1]; ob=BASEY[y0:y1,x0:x1]
    return float(((ol>0)&(y<ob-4)).mean())
occupied=[]
def free(x,y,r,extra=0):
    return all((ox-x)**2+((oy-y)*1.5)**2 >= (r+orr+extra)**2 for ox,oy,orr in occupied)
CURY=[0]; DEPTH=[0.28]
def hits_placed(box,frac=0.12,kinds=None):
    a=(box[2]-box[0])*(box[3]-box[1])
    for q in placed:
        if kinds and q['kind'] not in kinds: continue
        b=pbox(q)
        ix=max(0,min(box[2],b[2])-max(box[0],b[0])); iy=max(0,min(box[3],b[3])-max(box[1],b[1]))
        if ix*iy<=frac*min(a,(b[2]-b[0])*(b[3]-b[1])): continue
        if abs(q['y']-CURY[0])>DEPTH[0]*max(box[3]-box[1],b[3]-b[1]): continue
        return True
    return False
TARGETS={'F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c'}
CANDS=[(dx,dy) for rr in range(0,10) for dx in range(-rr*12,rr*12+1,12) for dy in range(-rr*8,rr*8+1,8) if max(abs(dx)//12,abs(dy)//8)==rr]
def place_fixed(path,name,xy,ratio,kind,tid=None,label=None,flip=False,sep=0.30,max_ov=None,extra_wide=False):
    x,y=int(xy[0]),int(xy[1]); x,y=snapw(x,y,name)
    im=load(path)
    for dx,dy in CANDS:
        xx,yy=x+dx,y+dy
        if not on_walk(xx,yy): continue
        box,w=box_of(im,xx,yy,ratio); CURY[0]=yy
        if not feet_ok(xx,yy,w,name,extra_wide): continue
        if occl_clip_frac(box,yy)>0.02: continue
        ov_lim=max_ov if max_ov is not None else (0.05 if kind=='item' else 0.10)
        if hits_placed(box,ov_lim): continue
        if tid not in TARGETS and any(q['id'] in TARGETS and overlap(box,pbox(q),m=6) for q in placed): continue
        if (dx or dy): warn.append(('nudge',name,(x,y),'->',(xx,yy)))
        q=put(name,im,xx,yy,ratio,flip=flip,kind=kind,tid=tid,label=label)
        occupied.append((xx,yy,adult_h(yy)*sep)); return q
    warn.append(('FAILED',name,xy)); return None

# ---------------- family ----------------
FAM=[('F1','baba','Baba',(2768,1224),0.96),('F2','mimi','Mimi',(1008,792),0.93),('F3','jeff','Jeff',(2328,464),1.0),
     ('F4','meagan','Meagan',(1592,2024),0.85),('F5','hannah','Hannah',(3096,1248),0.82),('F6','alex','Alex',(1344,1008),0.765),
     ('F7','joey','Joey & Pretzel',(1920,1734),0.985),('F8','jon','Jon',(2616,2064),0.985)]
for tid,f,label,xy,r in FAM:
    q=place_fixed(EK+f'sprites/family/{f}.png',f,xy,r,'family',tid,label,flip=rng.random()<0.5,sep=0.28)
    if f=='joey' and q is not None:
        pim=load(EK+'sprites/family/pretzel.png')
        px=q['x']+int(adult_h(q['y'])*0.62); py=q['y']+6
        for ddx in (int(adult_h(q['y'])*0.62),-int(adult_h(q['y'])*0.62)):
            if on_walk(q['x']+ddx,py): px=q['x']+ddx; break
        pq=put('pretzel',pim,px,py,0.42,kind='family',tid='F7',label=label); occupied.append((px,py,adult_h(py)*0.25))
        if px<q['x']: pq['im']=np.ascontiguousarray(pq['im'][:,::-1])
ITEMS=[('B1','donut','Bitten pink donut toy',(1168,1344),0.24),('B2','wand','Star-tipped wand',(2896,1888),0.32),
       ('B3','shoes_mirror','Dance shoes and mirror',(2064,2064),0.22),('B4','vacuum','Mini table vacuum',(792,936),0.26),
       ('B5','airpods','AirPods case',(2408,1176),0.22),('B6a','pizza','Pizza slice',(1584,384),0.26),
       ('B6b','pizza','Pizza slice',(1032,1968),0.26),('B6c','pizza','Pizza slice',(3192,1032),0.26)]
for tid,f,label,xy,r in ITEMS:
    place_fixed(EK+f'sprites/bonus/{f}.png',f,xy,r,'item',tid,label,sep=0.22)

# ---------------- Pandora crew (on the Pandora walkways west of Discovery River, as in the prepopulated base) ----------------
PAN=[('navi_archer_with_bow_3q',954,786,1.3),('navi_warrior_spear_walking',978,990,1.3),('navi_banshee_rider_gear_3q',1020,1260,1.3),
     ('navi_sitting_crosslegged',1116,1458,1.3),('banshee_ikran_standing',1176,1800,0.95),('woodsprite_glowing',990,1950,0.55),
     ('navi_kneeling_touching_flora',900,2070,1.3),('navi_walking_away_back',1155,2070,1.3),('rda_amp_mech_suit',1800,2070,1.55)]
for n,x,y,r in PAN:
    q=place_fixed(PK+f'sprites/pandora/{n}.png','pandora/'+n,(x,y),r,'pandora',sep=0.42,extra_wide=(n=='rda_amp_mech_suit'))
    if q is not None and n=='woodsprite_glowing': q['shadow']=False

# ---------------- animals ----------------
A=lambda n:load(AK+f'sprites/animals/{n}.png')
def animal(n,x,y,flip=False,shadow=True,foliage=None,anchor='foot',mul=1.0,block=True,kind='animal'):
    q=put(n,A(n),x,y,man[n+'.png']['height_ratio']*mul,flip=flip,kind=kind,shadow=shadow,foliage=foliage,anchor=anchor,occl=False)
    if block:
        b=pbox(q); occupied.append((x,y,max(24,(b[2]-b[0])*0.42)))
    return q
# safari savanna (top-left dirt) -- animals stay in their habitat, off guest paths
SAVANNA=[('giraffe_standing',145,564),('giraffe_head_lowered_eating',190,290),('elephant_adult_walking',440,680),('elephant_calf_walking',300,760),
     ('zebra_grazing',1080,564),('zebra_walking_side',470,150),('lion_male_walking',312,516),('wildebeest_standing',96,384),
     ('gazelle_standing_a',330,700),('gazelle_standing_b',585,845)]
for n,x,y in SAVANNA: animal(n,x,y,flip=rng.random()<0.5)
# Asia: tigers & komodo in the tiger habitat / ruins slope
for n,x,y in [('lioness_resting',3555,602),('tiger_bengal_walking',3430,1400),('tiger_bengal_lying_down',3390,1640),('komodo_dragon_standing',3450,1560)]:
    animal(n,x,y,flip=rng.random()<0.5)
# DinoLand dig: hyenas
for n,x,y in [('hyena_prowling',3192,1776),('hyena_sitting_laughing',3552,1896),('hyena_standing',3070,1820)]:
    animal(n,x,y,flip=rng.random()<0.5)
# Tree of Life canopy
for n,x,y in [('monkey_hanging_from_branch',1680,516),('sloth_hanging_from_branch',2112,408),('python_coiled_on_branch',1848,360),('macaw_scarlet_perched',2232,564),('toucan_perched',1584,648),('monkey_sitting',1968,564)]:
    put(n,A(n),x,y,man[n+'.png']['height_ratio']*2.0,flip=rng.random()<0.5,kind='animal',shadow=False,occl=False)
# partials peeking from edges
put('partial_giraffe_head_neck',A('partial_giraffe_head_neck'),3600,1344,man['partial_giraffe_head_neck.png']['height_ratio'],kind='animal',shadow=False,foliage=0.45)
# hidden by occluders, dropped: put('partial_elephant_trunk_reaching',A('partial_elephant_trunk_reaching'),W,1680,man['partial_elephant_trunk_reaching.png']['height_ratio'],kind='animal',shadow=False,anchor='right')
# hidden by occluders, dropped: put('partial_monkey_arm_reaching_snack',A('partial_monkey_arm_reaching_snack')[:,::-1],0,1092,man['partial_monkey_arm_reaching_snack.png']['height_ratio'],kind='animal',shadow=False,anchor='left')
put('partial_tiger_tail_behind_rock',A('partial_tiger_tail_behind_rock'),2916,1092,man['partial_tiger_tail_behind_rock.png']['height_ratio'],kind='animal',shadow=False)

# water animals: Discovery River (habitat blue) eroded, excluding bridge decks
river=hcol([224,152,27]) & WATER
river[:, :1040]=False   # keep Pandora waterfalls/pools free of river animals
river=cv2.erode(river.astype(np.uint8),np.ones((21,21),np.uint8))>0
wy,wx=np.nonzero(river[::4,::4]); wpts=np.stack([wx*4,wy*4],1); wocc=[]
def wput(n,mul=1.0,min_d=150):
    x=y=0
    for _ in range(600):
        x,y=wpts[nrng.integers(len(wpts))]; x,y=int(x),int(y)
        if all((x-a)**2+(y-b)**2>min_d**2 for a,b in wocc): break
    wocc.append((x,y)); put(n,A(n),x,y+10,man[n+'.png']['height_ratio']*mul,flip=rng.random()<0.5,kind='animal',shadow=False)
for n in ['hippo_eyes_ears_peeking_water','alligator_back_eyes_peeking_water','partial_crocodile_eyes_water','hippo_eyes_ears_peeking_water']:
    wput(n,min_d=150)
for n in ['flamingo_standing','flamingo_pair','flamingo_dipping_head_drinking','flamingo_walking_left','flamingo_walking_right','flamingo_wings_stretched']*3:
    wput(n,min_d=120)
for n in ['pelican_standing','river_otter_sitting']: wput(n,min_d=120)
for i in range(3): wput(['duck_mallard_hen','duck_mallard_drake_a','duck_mallard_drake_b'][i],mul=1.3,min_d=60)
print('water pts',len(wpts))

# ---------------- safari staff & cameos on walkways ----------------
S=lambda n:load(AK+f'sprites/safari/{n}.png')
for n,xy in [('drummers_trio',(1230,790)),('safari_guide_binoculars',(960,684)),('zoo_keeper_with_bucket',(912,768)),('vet_with_clipboard',(2232,1392)),('wildlife_photographer_telephoto',(1680,1584))]:
    place_fixed(AK+f'sprites/safari/{n}.png',n,xy,man[n+'.png']['height_ratio'],'special',sep=0.5 if n=='drummers_trio' else 0.32,extra_wide=(n=='drummers_trio'))
for n,xy in [('caveman_smartphone_selfie',(3096,1584)),('detective_magnifying_glass',(3312,1344)),('tourist_penguin_hawaiian_shirt',(2016,1968)),('deep_sea_diver_brass_helmet',(1344,1992)),
             ('cameo_waldo',(2500,1500)),('cameo_wenda',(2900,600)),('cameo_odlaw',(1500,650)),
             ('gargoyle_purple_leader',(3300,1000)),('ninja_turtle_orange_pizza',(2200,2050)),('duck_pilot_aviator_scarf',(1150,520))]:
    r=man.get(n+'.png',{}).get('height_ratio') or 1.0
    place_fixed(EK+f'sprites/crossover/{n}.png',n,xy,r,'cameo' if n.startswith('cameo') else 'special',sep=0.30)

# ---------------- crowd ----------------
CROWD_BAN={'dyn_kid_tumbling_side','elderly_woman_seated_stool_fan','dyn_man_seated_sideways_eating_sandwich','crowd_pack2_56_senior_man_safari_vest_camp_stool_side',
           'dyn_woman_crosslegged_drinking_iced','crowd_new_kid_orange_tee_crosslegged_toy','crowd_pack2_32_kid_striped_bucket_hat_sitting_popcorn_3q',
           'dyn_boy_climbing_steps_3q_side','dyn_woman_tree_yoga_side'}
crowd=[(os.path.basename(f)[:-4],naturalize_purple(load(f),PURPLE_FIX.get(os.path.basename(f)[:-4]))) for f in sorted(glob.glob(EK+'sprites/crowd/*.png')) if os.path.basename(f)[:-4] not in CROWD_BAN]
CAP=3; MIN_SAME_DIST=850
ys,xs=np.nonzero(walk[::4,::4]); pts=np.stack([xs*4,ys*4],1)
uses={}; spots={}; n=0; fails=0; order=[]
while n<NCROWD and fails<9000:
    if not order:
        order=[c for c in crowd if uses.get(c[0],0)<CAP]
        if not order: break
        mn=min(uses.get(c[0],0) for c in order); order=[c for c in order if uses.get(c[0],0)==mn]; rng.shuffle(order)
    name,im=order.pop(); ok=False
    for _t in range(70):
        x,y=pts[nrng.integers(len(pts))]; x,y=int(x),int(y); r=adult_h(y)*0.26
        if y>H-6 or not free(x,y,r,3): continue
        if box_of(im,x,y,1.1*(man.get(name+'.png',{}).get('height_ratio') or 1.0))[0][1]<6: continue   # never let heads run off the top edge
        if any((px-x)**2+(py-y)**2<MIN_SAME_DIST**2 for px,py in spots.get(name,[])): continue
        ratio=(man.get(name+'.png',{}).get('height_ratio') or 1.0)*rng.uniform(0.94,1.05)
        box,w=box_of(im,x,y,ratio)
        if not feet_ok(x,y,w,name): continue
        CURY[0]=y
        if hits_placed(box,0.30): continue
        if any(q['id'] in TARGETS and y>=q['y']-30 and overlap(box,pbox(q),m=8) for q in placed): continue
        if any(q['id'] in TARGETS and overlap(box,pbox(q),m=4) for q in placed): continue
        if occl_clip_frac(box,y)>0.02: continue
        k=uses.get(name,0)
        flip=(k%2==1) if rng.random()<0.85 else (k%2==0)
        put(name,im,x,y,ratio,flip=flip)
        occupied.append((x,y,r)); spots.setdefault(name,[]).append((x,y)); uses[name]=k+1; n+=1; ok=True; break
    if not ok: fails+=1
print('crowd placed',n,'unique',len(uses),'max repeats',max(uses.values()),'pool',len(crowd))

# ---------------- render ----------------
canvas=bg.copy()
def render():
    for p in sorted(placed,key=lambda p:p['y']):
        s=p['im']; h,w=s.shape[:2]; x0=pbox(p)[0]; y0=p['y']-h
        cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        if cx1<=cx0 or cy1<=cy0: continue
        if p['shadow']:
            rx,ry=int(w*0.34)+2,max(3,int(h*0.05))
            X0,X1,Y0,Y1=max(0,p['x']-rx*2),min(W,p['x']+rx*2),max(0,p['y']-ry*4),min(H,p['y']+ry*4)
            roi=np.zeros((Y1-Y0,X1-X0),np.float32)
            cv2.ellipse(roi,(p['x']-X0+int(w*0.05),p['y']-Y0-1),(rx,ry),0,0,360,0.38,-1,cv2.LINE_AA)
            roi=cv2.GaussianBlur(roi,(0,0),max(1.5,h*0.02))
            if p['occl']:
                ol=OCCL[Y0:Y1,X0:X1]; ob=BASEY[Y0:Y1,X0:X1]; roi=np.where((ol>0)&(p['y']<ob-4),0,roi)
            canvas[Y0:Y1,X0:X1]=(canvas[Y0:Y1,X0:X1]*(1-roi[:,:,None])).astype(np.uint8)
        sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
        rgb=sub[:,:,:3]; g=rgb.mean(axis=2,keepdims=True); rgb=(g+(rgb-g)*0.92)*np.array([0.94,0.97,1.0],np.float32)
        a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)
        if p['foliage'] is not None:
            hb_=hsvbg[cy0:cy1,cx0:cx1]; leaf=((hb_[:,:,0]>30)&(hb_[:,:,0]<90)&(hb_[:,:,1]>55)).astype(np.uint8)
            leaf=cv2.morphologyEx(leaf,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)).astype(np.float32)
            ramp=np.clip((np.arange(cy0-y0,cy1-y0)/h-p['foliage'])*8,0,1)[:,None]
            a=a*(1-cv2.GaussianBlur(leaf*ramp,(0,0),1.2))
        if p['occl']:
            ol=OCCL[cy0:cy1,cx0:cx1]; ob=BASEY[cy0:cy1,cx0:cx1]
            a=np.where((ol>0)&(p['y']<ob-4),0,a)
        a3=a[:,:,None]; canvas[cy0:cy1,cx0:cx1]=(canvas[cy0:cy1,cx0:cx1]*(1-a3)+rgb*a3).astype(np.uint8)
        vis=a>0.2; yy,xx=np.nonzero(vis)
        if len(xx): p['box']=[int(cx0+xx.min()),int(cy0+yy.min()),int(cx0+xx.max()+1),int(cy0+yy.max()+1)]
        else: p['box']=[int(cx0),int(cy0),int(cx1),int(cy1)]
render()
os.makedirs(OUT,exist_ok=True)
cv2.imwrite(OUT+'/spread_02_animal_kingdom_sprite_v2.png',canvas)
cv2.imwrite(OUT+'/preview.jpg',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
tg={}
for p in placed:
    if p['id']:
        b=p['box']; t=tg.setdefault(p['id'],dict(id=p['id'],category='family' if p['kind']=='family' else 'bonus_item',name=p['label'],box=list(b)))
        t['box']=[min(t['box'][0],b[0]),min(t['box'][1],b[1]),max(t['box'][2],b[2]),max(t['box'][3],b[3])]
order=['F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c']
targets=[tg[i] for i in order if i in tg]
json.dump(dict(spread='02-animal-kingdom',version='sprite-v2',image='spread_02_animal_kingdom_sprite_v2.png',width=W,height=H,
  note='Boxes written from actual sprite placements. Walkable-mask-first v2 (ak_walk_mask_v2.png + per-column occluder runs).',
  targets=targets,counts=dict(Counter(p['kind'] for p in placed)),total_sprites=len(placed),
  crowd_variety=dict(pool=len(crowd),unique_used=len(uses),max_repeats=max(uses.values())),
  figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),
  open(OUT+'/spread_02_animal_kingdom_sprite_v2_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.4,(255,0,255),4)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
print('warnings',warn); print('targets',len(targets),'total',len(placed),dict(Counter(p['kind'] for p in placed)))

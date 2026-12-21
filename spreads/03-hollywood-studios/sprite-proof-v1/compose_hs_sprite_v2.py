# Hollywood Studios sprite-proof-v1 compositor (Where's Baba).
# Reuses the Magic Kingdom sprite-proof-v1 pipeline (depth scaling, soft contact shadows,
# warm watercolour grade, back-to-front painter order) and adds structure occluders plus
# rectangle-overlap rejection against the 44 pre-placed Star Wars / Droid / Toy Story figures.
# Coordinates in the placement tables are 1280x720 "design" coords (x3 = 4K pixels).
import cv2, numpy as np, json, glob, os, random, sys
from collections import Counter
WD=os.path.dirname(os.path.abspath(__file__))
R=os.path.abspath(os.path.join(WD,'..','..','..'))
KIT=R+'/kits/epcot-sprite-kit/'; PK=R+'/kits/parks-sprite-kit/'
BG=PK+'bg/hs_blank_bg_v2_4k.png'   # v2: fresh empty base (Sorcerer Hat, Slinky Dog Dash, vibrant Monsters Inc)
OUT=sys.argv[1] if len(sys.argv)>1 else WD
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 7
NCROWD=int(sys.argv[3]) if len(sys.argv)>3 else 225
rng=random.Random(SEED); nrng=np.random.default_rng(SEED)
bg=cv2.imread(BG); H,W=bg.shape[:2]
walk=cv2.imread(WD+'/hs_walk_mask_v2.png',0)>0
_z=np.load(WD+'/hs_occluders_v2.npz'); OCCL=_z['labels']; OCCB=_z['base']
man={os.path.basename(s['path']):s for s in json.load(open(KIT+'manifest.json'))['sprites']}
pre=[]   # v2 base is empty: Star Wars / Droids / Toy Story are placed below as sprites

def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    im[:,:,3]=cv2.erode(im[:,:,3],np.ones((3,3),np.uint8)); a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def naturalize_purple(im, target=None):
    """Crowd recolor (v2): NO free hue rotation. Sprites keep their natural hand-painted colours.
    Only pixels that are already purple/violet/magenta/pink (OpenCV hue 130..172, ~260..345 deg) and
    saturated are remapped onto a curated natural hue (target, OpenCV units), keeping their
    watercolour shading. Nothing is ever shifted INTO the purple/pink range."""
    if target is None: return im
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV)
    h,s_,v=hsv[:,:,0].astype(np.int16),hsv[:,:,1],hsv[:,:,2]
    pur=(h>=130)&(h<=172)&(s_>35)&(v>40)
    if not pur.any(): return im
    h[pur]=target
    s_[pur]=np.clip(s_[pur]*0.8,0,150).astype(np.uint8)
    hsv[:,:,0]=h.astype(np.uint8)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    return out
# curated natural replacement hues (OpenCV 0..179) for crowd sprites whose own clothes are purple/pink
PURPLE_FIX={'dyn_elderly_woman_back_pointing_up':40,   # purple cardigan -> sage green
            'mother_purple_dress_with_child':105,      # purple dress -> denim blue
            'elderly_woman_seated_stool_fan':12,       # -> warm rust
            'dyn_woman_crosslegged_drinking_iced':90,  # -> teal
            'girl_pink_cotton_candy':100}              # pink dress -> light blue
def adult_h(y): return 68.0+0.0601*y
def P(x,y): return int(round(x*3)),int(round(y*3))

placed=[]; warn=[]
def put(name, im, x, y, ratio, flip=False, kind='crowd', tid=None, label=None, hpx=None):
    th=hpx if hpx else max(12,int(round(adult_h(y)*ratio)))
    sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(round(im.shape[1]*sc))),th),interpolation=cv2.INTER_AREA)
    if flip: s=np.ascontiguousarray(s[:,::-1])
    p=dict(name=name,im=s,x=int(x),y=int(y),kind=kind,id=tid,label=label); placed.append(p); return p
def pbox(p):
    h,w=p['im'].shape[:2]; return [p['x']-w//2,p['y']-h,p['x']-w//2+w,p['y']]

def overlap(a,b,m=0):
    return not (a[2]+m<=b[0] or b[2]+m<=a[0] or a[3]+m<=b[1] or b[3]+m<=a[1])
PRE=[(b['x1']-6,b['y1']-6,b['x2']+6,b['y2']+6) for b in pre]
def hits_pre(box): return any(overlap(box,q) for q in PRE)

def on_walk(x,y): return 0<=x<W and 0<=y<H and walk[y,x]
def snapw(x,y,name,lim=90):
    if on_walk(x,y): return x,y
    ys,xs=np.nonzero(walk[::2,::2]); d=(xs*2-x)**2+(ys*2-y)**2; i=int(d.argmin())
    nx,ny=int(xs[i]*2),int(ys[i]*2)
    warn.append(('snap',name,(x//3,y//3),'->',(nx//3,ny//3),int(d[i]**0.5)))
    return nx,ny

occupied=[]
for b in pre: occupied.append((b['foot_x'],b['foot_y'],max(30,int((b['x2']-b['x1'])*0.55))))
def free(x,y,r,extra=0):
    for (ox,oy,orr) in occupied:
        if (ox-x)**2+((oy-y)*1.5)**2 < (r+orr+extra)**2: return False
    return True

def box_of(im,x,y,ratio):
    th=max(12,int(round(adult_h(y)*ratio))); w=int(round(im.shape[1]*th/im.shape[0]))
    return [x-w//2,y-th,x-w//2+w,y]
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
def occl_clip_frac(box, y):
    x0, y0, x1, y1 = max(0, box[0]), max(0, box[1]), min(W, box[2]), min(H, box[3])
    if x1 <= x0 or y1 <= y0: return 1.0
    ol = OCCL[y0:y1, x0:x1]
    ob = OCCB[np.clip(ol, 0, len(OCCB)-1)]
    hid = (ol > 0) & (y < ob - 4)
    return float(hid.mean())

CANDS=[(dx,dy) for rr in range(0,9) for dx in range(-rr*12,rr*12+1,12) for dy in range(-rr*8,rr*8+1,8) if max(abs(dx)//12,abs(dy)//8)==rr]

def place_fixed(path, name, xy, ratio, kind, tid=None, label=None, flip=False, snap=True, sep=0.30, max_ov=None):
    x,y=P(*xy)
    if snap: x,y=snapw(x,y,name)
    im=load(path)
    # nudge sideways if it would overlap a pre-placed figure or be clipped by an occluder
    for dx,dy in CANDS:
            xx,yy=x+dx*3//2,y+dy*3//2
            if not on_walk(xx,yy): continue
            box=box_of(im,xx,yy,ratio); CURY[0]=yy
            if hits_pre(box): continue
            if occl_clip_frac(box, yy) > 0.02: continue
            ov_lim = max_ov if max_ov is not None else (0.05 if kind=='item' else 0.10)
            if hits_placed(box, ov_lim): continue
            if kind != 'family' and name != 'ninja_turtle_blue_katana' and any(q['id'] in {'F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c'} and overlap(box, pbox(q), m=4) for q in placed): continue
            if (dx or dy): warn.append(('nudge',name,(x//3,y//3),'->',(xx//3,yy//3)))
            q=put(name,im,xx,yy,ratio,flip=flip,kind=kind,tid=tid,label=label)
            occupied.append((xx,yy,adult_h(yy)*sep)); return q
    warn.append(('FAILED',name,xy)); return None

FAM=[('F1','F1_baba_tiedye','Baba (rainbow tie-dye Mickey tee, pizza slice)',(700,690),0.96),
     ('F2','F2_mimi_tiedye','Mimi / Lori (tie-dye Mickey tee, park map)',(905,300),0.93),
     ('F3','F3_jeff_tiedye','Jeff (tie-dye Mickey tee, pointing up)',(950,312),1.0),
     ('F4','F4_meagan_tiedye','Meagan (tie-dye Mickey tee, LEGO bag)',(505,478),0.85),
     ('F5','F5_hannah_tiedye','Hannah (tie-dye Mickey tee, snack)',(612,641),0.82),
     ('F6','F6_alex_tiedye','Alex (tie-dye Mickey tee, toy lightsaber)',(428,672),0.765),
     ('F7','F7_joey_tiedye','Joey (tie-dye Mickey tee, iced coffee)',(840,628),0.985),
     ('F8','F8_jon_tiedye','Jon (tie-dye Mickey tee, laughing)',(862,648),0.985),
     ('F9','F9_pretzel_tiedye_bandana','Pretzel (tie-dye bandana)',(862,694),0.40)]
for tid,f,label,xy,r in FAM:
    place_fixed(PK+f'sprites/family_tiedye/{f}.png',f,xy,r,'family',tid,label,sep=0.28)

ITEMS=[('B1','donut',"Pretzel's bitten donut toy",(468,612),0.22),
       ('B2','wand',"Alex's star wand",(150,440),0.30),
       ('B3','shoes_mirror',"Hannah's dance shoes and mirror",(748,480),0.20),
       ('B4','vacuum',"Mimi's mini table vacuum",(755,162),0.22),
       ('B5','airpods',"Baba's AirPods case",(625,612),0.17),
       ('B6a','pizza','Pizza slice',(492,572),0.24),
       ('B6b','pizza','Pizza slice',(772,585),0.24),
       ('B6c','pizza','Pizza slice',(872,520),0.24)]
for tid,f,label,xy,r in ITEMS:
    place_fixed(KIT+f'sprites/bonus/{f}.png',f,xy,r,'item',tid,label)


# ---------- v2: Star Wars (22) + Droids (12) in Galaxy's Edge, Toy Story (10) in Toy Story Land ----------
# positions reuse the approved prepopulated-background layout (4K feet), snapped to the v2 walk mask
_theme=json.load(open(PK+'preplaced_boxes.json'))['scenes']['bg/hs_prepopulated_4k.png']
theme_placed=[]
for b in _theme:
    f=PK+b['sprite']; n=os.path.basename(f)[:-4]
    x,y=int(b['foot_x']),int(b['foot_y'])
    q=place_fixed(f,n,(x/3,y/3),b['height_ratio'],'theme',sep=0.22)
    if q is not None: theme_placed.append(q)
print('theme placed',len(theme_placed),'of',len(_theme))

# ---------- v2: Monsters Inc crew + Monstropolis props around the Monsters Inc plaza ----------
MI=PK+'sprites/hs_monsters/'
MONSTERS=[
 ('mi_sulley',(852,598),1.15,'special'),
 ('mi_mike_wazowski',(875,612),0.72,'special'),
 ('mi_boo',(815,612),0.62,'special'),
 ('mi_roz',(792,576),0.85,'special'),
 ('mi_scream_canisters',(846,552),0.62,'item'),
 ('mi_pennants',(800,530),0.40,'item'),
 ('mi_banner',(884,572),0.70,'item'),
]
for n,xy,r,kind in MONSTERS:
    place_fixed(MI+n+'.png',n,xy,r,kind,sep=0.22)

HS=PK+'sprites/hs_specials/'
SPECIALS=[
 ('S_peter','peter_parker_spiderman_suit_backpack','Peter Parker (Spider-Man suit hanging out of his backpack)',(640,640),0.95),
 ('S_imkid','kid_iron_man_mask','Kid in an Iron Man mask',(760,640),0.72),
 ('S_doomkid','kid_doctor_doom_mask','Kid in a Doctor Doom mask & cape',(812,646),0.72),
 ('S_ff_dad','ff_tracksuit_dad','Fantastic Four tracksuit family - Dad',(638,556),0.78),
 ('S_ff_mom','ff_tracksuit_mom','Fantastic Four tracksuit family - Mom',(670,558),0.76),
 ('S_ff_boy','ff_tracksuit_boy','Fantastic Four tracksuit family - Boy',(608,562),0.56),
 ('S_ff_girl','ff_tracksuit_girl','Fantastic Four tracksuit family - Girl',(698,564),0.55),
 ('S_thorhulk','thor_hulk_turkey_legs','Thor & Hulk clinking turkey legs',(540,600),1.0),
 ('S_groot','groot_rocket_pretzel','Groot with Rocket stealing a Mickey pretzel',(330,470),1.05),
 ('S_capbp','cap_black_panther_shield','Captain America & Black Panther tossing the shield',(600,205),0.98),
 ('S_strange','doctor_strange_ice_cream_portals','Doctor Strange conjuring portals around an ice cream',(795,480),0.95),
 ('S_deadpool','deadpool_chimichanga','Deadpool eating a chimichanga',(905,585),1.0),
 ('S_loki','loki_mickey_balloon','Loki sneaking off with a Mickey balloon',(870,470),1.0),
 ('S_ironman','iron_man_coffee','Iron Man with a coffee cup',(962,316),1.0),
]
for tid,f,label,xy,r in SPECIALS:
    place_fixed(HS+f+'.png',f,xy,r,'special',tid,label,sep=0.30)

FIXED=[
 ('duck_pilot_aviator_scarf',(300,560)),('duck_girl_red_hair_green_sweater',(330,575)),('duck_wealthy_tophat_cane',(280,590)),
 ('duck_nephew_red_cap',(396,576)),('duck_nephew_blue_cap',(330,606)),('duck_nephew_green_cap',(352,598)),
 ('duck_superhero_purple_cape_hat',(1240,300)),
 ('ninja_turtle_orange_pizza',(465,698)),('ninja_turtle_blue_katana',(422,698)),('ninja_turtle_red_sai',(500,696)),('ninja_turtle_purple_bo_staff',(532,688)),
 ('gargoyle_purple_leader',(918,468)),('gargoyle_green_teal',(800,560)),('gargoyle_red_spiky_hair',(722,505)),
 ('medic_stethoscope_kit',(520,300)),('medic_puzzled_map',(545,306)),
 ('knight_ice_cream',(690,170)),('pirate_captain_treasure_map',(415,638)),('detective_magnifying_glass',(760,330)),
 ('deep_sea_diver_brass_helmet',(378,522)),('caveman_smartphone_selfie',(560,250)),('conductor_tuxedo_baton',(720,440)),
 ('tourist_penguin_hawaiian_shirt',(450,560)),('aerobics_instructor_80s_boombox',(728,652)),('roman_centurion_churro',(690,560)),
 ('walt_frozen_head',(590,680)),
 ('cameo_waldo',(515,155)),('cameo_wenda',(800,640)),('cameo_odlaw',(250,500)),('cameo_wizard_whitebeard',(760,250)),('cameo_woof_dog',(836,676)),
 ('balloon_vendor',(660,470)),('gold_living_statue',(600,600)),('jester_red_blue',(380,500)),('robot_tour_guide',(880,490)),
 ('astronaut_helmet_under_arm',(928,288)),('chef_pastry_tray',(560,682)),('dyn_mime_3q_back_invisible_wall',(836,600)),
 ('dyn_kimono_woman_parasol_back_3q',(720,200)),('dyn_mariachi_3q_back_guitar',(180,560)),('dyn_lederhosen_man_walking_left_pretzel',(540,600)),
 ('dyn_astronaut_running_right_side',(960,325)),('dyn_chef_running_left_pastry_tray',(458,590)),('dyn_detective_crouched_magnifying_side',(520,660)),
 ('mariachi_guitar_sombrero',(895,560)),('victorian_lamplighter',(748,520)),('professor_labcoat_gadget',(678,495)),
 ('canadian_mountie',(388,300)),('gondolier_boater_oar',(940,250)),('french_painter_easel',(790,470)),('taiko_drummer',(1010,330)),
 ('viking_reenactor',(440,240)),('accordion_player_lederhosen',(690,240)),('chinese_plate_acrobat',(800,180)),
 ('moroccan_storyteller_lantern',(390,455)),('mime',(960,450)),
]
for n,xy in FIXED:
    cat='whimsical' if os.path.exists(KIT+f'sprites/whimsical/{n}.png') else 'crossover'
    f=KIT+f'sprites/{cat}/{n}.png'
    if not os.path.exists(f):
        alt=[c for c in ('crowd','props') if os.path.exists(KIT+f'sprites/{c}/{n}.png')]
        if not alt: warn.append(('MISSING',n)); continue
        f=KIT+f'sprites/{alt[0]}/{n}.png'
    if n=='walt_frozen_head':
        place_fixed(f,n,xy,0.34,'item'); continue
    r=man.get(n+'.png',{}).get('height_ratio') or 1.0
    if n=='cameo_woof_dog': r=0.45
    tid='C_'+n if n.startswith('cameo_') or n=='walt_frozen_head' else None
    place_fixed(f,n,xy,r,'cameo' if tid else 'special',tid,n,max_ov=(0.45 if n=='ninja_turtle_blue_katana' else None))


PROPS=[('scooter_vintage_vespa',(760,690),0.60),('scooter_mobility_ecv_red_blue',(880,700),0.55),('scooter_electric_standing',(800,520),0.65),
       ('scooter_foldup_kick',(590,470),0.55),('mother_pushing_stroller',(480,600),0.95)]
for n,xy,r in PROPS:
    f=(KIT+f'sprites/crowd/{n}.png') if n=='mother_pushing_stroller' else KIT+f'sprites/props/{n}.png'
    if os.path.exists(f): place_fixed(f,n,xy,r,'item')
    else: warn.append(('MISSING PROP',n))

# ---------- crowd (v2: doubled pool, natural colours, anti-clone rules) ----------
# Full shared crowd pool (61 unique: 29 original + 32 crowd_new_*), natural colours only.
CROWD_BAN={'dyn_kid_tumbling_side','elderly_woman_seated_stool_fan','dyn_man_seated_sideways_eating_sandwich','crowd_pack2_56_senior_man_safari_vest_camp_stool_side'}
crowd=[(os.path.basename(f)[:-4],naturalize_purple(load(f),PURPLE_FIX.get(os.path.basename(f)[:-4]))) for f in sorted(glob.glob(KIT+'sprites/crowd/*.png')) if os.path.basename(f)[:-4] not in CROWD_BAN]
CAP_DEFAULT=4
CAPS={'dyn_elderly_woman_back_pointing_up':1,   # the purple-cardigan pointing grandma: at most once
      'mother_purple_dress_with_child':2,'grandma_sunhat_map':3}
MIN_SAME_DIST=900   # 4K px between two instances of the same base sprite
ys,xs=np.nonzero(walk[::4,::4]); pts=np.stack([xs*4,ys*4],1)
# keep the foreground in front of Alex (F6), Hannah (F5) and Peter Parker (S_peter) clear
CLEAR_IDS=('F6','F5','S_peter')
clear_boxes=[]
for q in placed:
    if q.get('id') in CLEAR_IDS:
        b=pbox(q); clear_boxes.append((q['id'],b,q['y']))
def blocks_clear(box,y):
    for cid,b,fy in clear_boxes:
        if y<=fy-6: continue   # behind the target: fine
        ix=max(0,min(box[2],b[2]+8)-max(box[0],b[0]-8)); iy=max(0,min(box[3],b[3])-max(box[1],b[1]))
        if ix>0 and iy>0: return True
    return False
# Chinese Theatre side-wing roofs / upper ledges: never stand crowd there (4K boxes)
NO_STAND=[(1450,560,1780,800),(2300,560,2560,800)]
def on_ledge(x,y):
    return any(x0<=x<=x1 and y0<=y<=y1 for x0,y0,x1,y1 in NO_STAND)
uses={}; spots={}; n=0; fails=0; cy_n=0; cy_fails=0
order=[]
courtyard_pts = np.array([[x,y] for x,y in pts if 40 <= x <= 1140 and 950 <= y <= 1400])
print('courtyard walkable pts:', len(courtyard_pts))
while n < NCROWD and fails < 8000:
    # least-used-first with random tie-break -> every unique sprite gets used before repeats pile up
    if not order:
        order=[c for c in crowd if uses.get(c[0],0)<CAPS.get(c[0],CAP_DEFAULT)]
        if not order: break
        mn=min(uses.get(c[0],0) for c in order); order=[c for c in order if uses.get(c[0],0)==mn]
        rng.shuffle(order)
    name,im=order.pop()
    placed_ok=False
    for _try in range(60):
        in_cy = (cy_n < 18 and cy_fails < 40 and len(courtyard_pts) > 0)
        pool_pts = courtyard_pts if in_cy else pts
        x,y=pool_pts[nrng.integers(len(pool_pts))]; x,y=int(x),int(y); r=adult_h(y)*0.25
        if y>H-6 or y<200 or not free(x,y,r,3): continue
        if on_ledge(x,y): continue
        if any((px-x)**2+(py-y)**2<MIN_SAME_DIST**2 for px,py in spots.get(name,[])): continue
        ratio=(man.get(name+'.png',{}).get('height_ratio') or 1.0)*rng.uniform(0.94,1.05)
        th=max(12,int(round(adult_h(y)*ratio))); w=int(round(im.shape[1]*th/im.shape[0]))
        box=[x-w//2,y-th,x-w//2+w,y]
        if hits_pre(box): continue
        CURY[0]=y
        if hits_placed(box,0.35): continue
        if blocks_clear(box,y): continue
        if any(q['id'] in {'F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c'} and y >= q['y']-30 and overlap(box, pbox(q), m=8) for q in placed): continue
        if occl_clip_frac(box,y) > 0.02: continue
        k=uses.get(name,0)
        flip=(k%2==1) if rng.random()<0.85 else (k%2==0)   # alternate mirroring on repeats
        put(name,im,x,y,ratio,flip=flip)
        placed[-1]['flip']=flip
        occupied.append((x,y,r)); spots.setdefault(name,[]).append((x,y)); uses[name]=k+1; n+=1
        if in_cy: cy_n+=1
        placed_ok=True; break
    if not placed_ok:
        if in_cy: cy_fails+=1
        else: fails+=1
print('crowd placed',n,'total pasted',len(placed),'unique crowd sprites used',len(uses),'max repeats',max(uses.values()))
# ---------- render ----------
def render(canvas):
    for p in sorted(placed,key=lambda p:p['y']):
        s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
        layer=np.zeros((H,W,4),np.uint8)
        if p['kind'] not in ('item','float'):
            rx,ry=int(w*0.34)+2,max(3,int(h*0.05))
            sh=np.zeros((H,W),np.float32)
            cv2.ellipse(sh,(p['x']+int(w*0.05),p['y']-1),(rx,ry),0,0,360,0.38,-1,cv2.LINE_AA)
            sh=cv2.GaussianBlur(sh,(0,0),max(1.5,h*0.02))
        else: sh=None
        cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
        rgb=sub[:,:,:3]; g=rgb.mean(axis=2,keepdims=True); rgb=g+(rgb-g)*0.92
        rgb=rgb*np.array([0.95,0.98,1.0],np.float32)
        a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)
        # occluders: hide parts of a sprite that lie on a structure whose base is in front of the sprite's feet
        ol=OCCL[cy0:cy1,cx0:cx1]; ob=OCCB[np.clip(ol,0,len(OCCB)-1)]
        hidden=(ol>0)&(p['y']<ob-4)
        a=np.where(hidden,0,a)
        if sh is not None:
            shl=OCCL; shb=OCCB[np.clip(shl,0,len(OCCB)-1)]
            sh=np.where((shl>0)&(p['y']<shb-4),0,sh)
            canvas[:]=(canvas*(1-sh[:,:,None])).astype(np.uint8)
        reg=canvas[cy0:cy1,cx0:cx1]
        canvas[cy0:cy1,cx0:cx1]=(reg*(1-a[:,:,None])+rgb*a[:,:,None]).astype(np.uint8)
        vis=a>0.2; yy,xx=np.nonzero(vis)
        if len(xx): p['box']=[int(cx0+xx.min()),int(cy0+yy.min()),int(cx0+xx.max()+1),int(cy0+yy.max()+1)]
        else: p['box']=[int(cx0),int(cy0),int(cx1),int(cy1)]
        p['full_box']=[int(cx0),int(cy0),int(cx1),int(cy1)]

canvas=bg.copy(); render(canvas)
cv2.imwrite(OUT+'/hs_sprite_v1_4k.png',canvas)
cv2.imwrite(OUT+'/hs_sprite_v1_full.png',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA))

def norm(b): return [round(b[0]/W,4),round(b[1]/H,4),round(b[2]/W,4),round(b[3]/H,4)]
targets=[]
for p in placed:
    if p['id']:
        cat={'family':'family','item':'bonus_item'}.get(p['kind'],'special' if p['kind']=='special' else 'cameo')
        targets.append(dict(id=p['id'],category=cat,name=p['label'],sprite=p['name'],box=p['box'],box_norm=norm(p['box']),foot=[p['x'],p['y']]))
order=['F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c']
extra_targets=[t for t in targets if t['id'] not in order]   # F9, cameos, S_* kept separately
targets=[t for t in targets if t['id'] in order]   # the 16 game targets: F1-F8, B1-B5, B6a-c
targets.sort(key=lambda t:(order.index(t['id']) if t['id'] in order else 100, t['id']))
prel=[dict(sprite=b['sprite'].split('/')[-1][:-4],group=b['sprite'].split('/')[-2],area=b['area'],box=[b['x1'],b['y1'],b['x2'],b['y2']],box_norm=norm([b['x1'],b['y1'],b['x2'],b['y2']])) for b in pre]
json.dump(dict(spread='03-hollywood-studios',version='sprite-proof-v2',image='hs_sprite_v1_4k.png',width=W,height=H,
  note='Boxes [x1,y1,x2,y2] in 4K pixels (box_norm = fractions of width/height), written from the actual placements; occluded parts are excluded from a box. F1-F9 are the Modell family in matching rainbow tie-dye Mickey tees (F9 = Pretzel with tie-dye bandana). S_* are the Hollywood Studios MCU specials. v2 is composed on the fresh empty base kits/parks-sprite-kit/bg/hs_blank_bg_v2_4k.png; the 44 Star Wars / Droid / Toy Story figures are placed as sprites (theme_characters). targets holds exactly the 16 game targets.',
  targets=targets,extra_targets=extra_targets,theme_characters=[dict(sprite=p['name'],box=p['box'],foot=[p['x'],p['y']]) for p in theme_placed],preplaced=prel,
  counts=dict(Counter(p['kind'] for p in placed),preplaced=len(pre)),
  total_sprites_pasted=len(placed),
  crowd_variety=dict(unique_crowd_pool=len(crowd),unique_crowd_used=len(uses),max_repeats_per_crowd_sprite=max(uses.values()),uses_per_crowd_sprite=dict(sorted(uses.items(),key=lambda kv:-kv[1])),min_same_sprite_distance_px=MIN_SAME_DIST,crowd_recolor='natural colours only; no hue rotation; purple/pink cloth pixels remapped to curated natural hues'),total_sprites_including_preplaced=len(placed)+len(pre),
  figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),open(OUT+'/answer_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.2,(255,0,255),4)
for b in pre: cv2.rectangle(ks,(b['x1'],b['y1']),(b['x2'],b['y2']),(0,255,255),3)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
print('warnings',warn)
print('targets',len(targets))

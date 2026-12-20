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
BG=PK+'bg/hs_prepopulated_4k.png'
OUT=sys.argv[1] if len(sys.argv)>1 else WD
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 7
NCROWD=int(sys.argv[3]) if len(sys.argv)>3 else 225
rng=random.Random(SEED); nrng=np.random.default_rng(SEED)
bg=cv2.imread(BG); H,W=bg.shape[:2]
walk=cv2.imread(WD+'/hs_walk_mask.png',0)>0
_z=np.load(WD+'/hs_occluders.npz'); OCCL=_z['labels']; OCCB=_z['base']
man={os.path.basename(s['path']):s for s in json.load(open(KIT+'manifest.json'))['sprites']}
pre=json.load(open(PK+'preplaced_boxes.json'))['scenes']['bg/hs_prepopulated_4k.png']

def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    im[:,:,3]=cv2.erode(im[:,:,3],np.ones((3,3),np.uint8)); a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def recolor(im, shift, sat=1.0):
    if shift==0 and sat==1.0: return im
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV).astype(np.int16)
    h,s,v=hsv[:,:,0],hsv[:,:,1],hsv[:,:,2]
    cloth=((s>60)&(v>60)&~((h>=4)&(h<=24)&(s<150)))
    h2=(h+shift)%180
    # keep the shift from landing on neon green / cyan (hue 40..95) - nudge those to warm tones
    cloth2=cloth.copy()
    h[cloth]=(h[cloth]+shift)%180
    neon=cloth&(h>=38)&(h<=96); h[neon]=(h[neon]+60)%180
    s[cloth]=np.clip(s[cloth]*sat,0,190)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    return out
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
CANDS=[(dx,dy) for rr in range(0,9) for dx in range(-rr*12,rr*12+1,12) for dy in range(-rr*8,rr*8+1,8) if max(abs(dx)//12,abs(dy)//8)==rr]

def place_fixed(path, name, xy, ratio, kind, tid=None, label=None, flip=False, snap=True, sep=0.30):
    x,y=P(*xy)
    if snap: x,y=snapw(x,y,name)
    im=load(path)
    # nudge sideways if it would overlap a pre-placed figure
    for dx,dy in CANDS:
            xx,yy=x+dx*3//2,y+dy*3//2
            if not on_walk(xx,yy): continue
            box=box_of(im,xx,yy,ratio); CURY[0]=yy
            if hits_pre(box): continue
            if kind=='item':
                if hits_placed(box,0.05): continue
            elif hits_placed(box,0.10): continue
            if (dx or dy): warn.append(('nudge',name,(x//3,y//3),'->',(xx//3,yy//3)))
            q=put(name,im,xx,yy,ratio,flip=flip,kind=kind,tid=tid,label=label)
            occupied.append((xx,yy,adult_h(yy)*sep)); return q
    warn.append(('FAILED',name,xy)); return None

FAM=[('F1','F1_baba_tiedye','Baba (rainbow tie-dye Mickey tee, pizza slice)',(700,690),0.96),
     ('F2','F2_mimi_tiedye','Mimi / Lori (tie-dye Mickey tee, park map)',(905,300),0.93),
     ('F3','F3_jeff_tiedye','Jeff (tie-dye Mickey tee, pointing up)',(950,312),1.0),
     ('F4','F4_meagan_tiedye','Meagan (tie-dye Mickey tee, LEGO bag)',(560,400),0.85),
     ('F5','F5_hannah_tiedye','Hannah (tie-dye Mickey tee, snack)',(470,665),0.82),
     ('F6','F6_alex_tiedye','Alex (tie-dye Mickey tee, toy lightsaber)',(330,640),0.765),
     ('F7','F7_joey_tiedye','Joey (tie-dye Mickey tee, iced coffee)',(850,630),0.985),
     ('F8','F8_jon_tiedye','Jon (tie-dye Mickey tee, laughing)',(884,646),0.985),
     ('F9','F9_pretzel_tiedye_bandana','Pretzel (tie-dye bandana)',(862,694),0.40)]
for tid,f,label,xy,r in FAM:
    place_fixed(PK+f'sprites/family_tiedye/{f}.png',f,xy,r,'family',tid,label,sep=0.28)

ITEMS=[('B1','donut',"Pretzel's bitten donut toy",(250,680),0.22),
       ('B2','wand',"Alex's star wand",(150,440),0.30),
       ('B3','shoes_mirror',"Hannah's dance shoes and mirror",(640,300),0.20),
       ('B4','vacuum',"Mimi's mini table vacuum",(700,150),0.22),
       ('B5','airpods',"Baba's AirPods case",(560,560),0.17),
       ('B6a','pizza','Pizza slice',(420,640),0.24),
       ('B6b','pizza','Pizza slice',(830,560),0.24),
       ('B6c','pizza','Pizza slice',(872,520),0.24)]
for tid,f,label,xy,r in ITEMS:
    place_fixed(KIT+f'sprites/bonus/{f}.png',f,xy,r,'item',tid,label)

HS=PK+'sprites/hs_specials/'
SPECIALS=[
 ('S_peter','peter_parker_spiderman_suit_backpack','Peter Parker (Spider-Man suit hanging out of his backpack)',(640,640),0.95),
 ('S_imkid','kid_iron_man_mask','Kid in an Iron Man mask',(760,640),0.72),
 ('S_doomkid','kid_doctor_doom_mask','Kid in a Doctor Doom mask & cape',(812,646),0.72),
 ('S_ff_dad','ff_tracksuit_dad','Fantastic Four tracksuit family - Dad',(640,520),0.98),
 ('S_ff_mom','ff_tracksuit_mom','Fantastic Four tracksuit family - Mom',(676,524),0.92),
 ('S_ff_boy','ff_tracksuit_boy','Fantastic Four tracksuit family - Boy',(606,530),0.72),
 ('S_ff_girl','ff_tracksuit_girl','Fantastic Four tracksuit family - Girl',(706,534),0.70),
 ('S_thorhulk','thor_hulk_turkey_legs','Thor & Hulk clinking turkey legs',(540,600),1.0),
 ('S_groot','groot_rocket_pretzel','Groot with Rocket stealing a Mickey pretzel',(330,470),1.05),
 ('S_capbp','cap_black_panther_shield','Captain America & Black Panther tossing the shield',(600,205),0.98),
 ('S_strange','doctor_strange_ice_cream_portals','Doctor Strange conjuring portals around an ice cream',(800,420),1.0),
 ('S_deadpool','deadpool_chimichanga','Deadpool eating a chimichanga',(905,585),1.0),
 ('S_loki','loki_mickey_balloon','Loki sneaking off with a Mickey balloon',(870,470),1.0),
 ('S_ironman','iron_man_coffee','Iron Man with a coffee cup',(1010,300),1.0),
 ('S_pretzelboy','boy_mickey_pretzel_extra','Boy with a Mickey pretzel',(520,620),0.72),
]
for tid,f,label,xy,r in SPECIALS:
    place_fixed(HS+f+'.png',f,xy,r,'special',tid,label,sep=0.30)

FIXED=[
 ('duck_pilot_aviator_scarf',(300,560)),('duck_girl_red_hair_green_sweater',(330,575)),('duck_wealthy_tophat_cane',(280,590)),
 ('duck_nephew_red_cap',(305,600)),('duck_nephew_blue_cap',(330,606)),('duck_nephew_green_cap',(352,598)),
 ('duck_superhero_purple_cape_hat',(1240,300)),
 ('ninja_turtle_orange_pizza',(400,690)),('ninja_turtle_blue_katana',(372,686)),('ninja_turtle_red_sai',(430,694)),('ninja_turtle_purple_bo_staff',(455,684)),
 ('gargoyle_purple_leader',(905,410)),('gargoyle_green_teal',(800,560)),('gargoyle_red_spiky_hair',(845,440)),
 ('medic_stethoscope_kit',(520,300)),('medic_puzzled_map',(545,306)),
 ('knight_ice_cream',(690,170)),('pirate_captain_treasure_map',(200,650)),('detective_magnifying_glass',(760,330)),
 ('deep_sea_diver_brass_helmet',(150,600)),('caveman_smartphone_selfie',(560,250)),('conductor_tuxedo_baton',(720,440)),
 ('tourist_penguin_hawaiian_shirt',(450,560)),('aerobics_instructor_80s_boombox',(840,640)),('roman_centurion_churro',(690,560)),
 ('walt_frozen_head',(590,680)),
 ('cameo_waldo',(560,170)),('cameo_wenda',(800,640)),('cameo_odlaw',(250,500)),('cameo_wizard_whitebeard',(760,250)),('cameo_woof_dog',(836,676)),
 ('balloon_vendor',(660,470)),('gold_living_statue',(600,600)),('jester_red_blue',(380,500)),('robot_tour_guide',(880,490)),
 ('astronaut_helmet_under_arm',(860,360)),('chef_pastry_tray',(300,700)),('dyn_mime_3q_back_invisible_wall',(836,600)),
 ('dyn_kimono_woman_parasol_back_3q',(720,200)),('dyn_mariachi_3q_back_guitar',(180,560)),('dyn_lederhosen_man_walking_left_pretzel',(540,600)),
 ('dyn_astronaut_running_right_side',(930,340)),('dyn_chef_running_left_pastry_tray',(458,590)),('dyn_detective_crouched_magnifying_side',(520,660)),
 ('mariachi_guitar_sombrero',(895,560)),('victorian_lamplighter',(748,520)),('professor_labcoat_gadget',(836,424)),
 ('canadian_mountie',(388,300)),('gondolier_boater_oar',(940,250)),('french_painter_easel',(790,470)),('taiko_drummer',(1010,330)),
 ('viking_reenactor',(440,240)),('accordion_player_lederhosen',(690,240)),('chinese_plate_acrobat',(800,180)),
 ('moroccan_storyteller_lantern',(196,612)),('mime',(960,450)),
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
    place_fixed(f,n,xy,r,'cameo' if tid else 'special',tid,n)

PROPS=[('scooter_vintage_vespa',(760,690),0.60),('scooter_mobility_ecv_red_blue',(880,700),0.55),('scooter_electric_standing',(800,520),0.65),
       ('scooter_foldup_kick',(590,470),0.55),('mother_pushing_stroller',(480,600),0.95)]
for n,xy,r in PROPS:
    f=(KIT+f'sprites/crowd/{n}.png') if n=='mother_pushing_stroller' else KIT+f'sprites/props/{n}.png'
    if os.path.exists(f): place_fixed(f,n,xy,r,'item')
    else: warn.append(('MISSING PROP',n))

# ---------- crowd ----------
BAD=('seated','crosslegged','kneeling','tumbling','yoga','climbing','stool')
crowd=[(os.path.basename(f)[:-4],load(f)) for f in sorted(glob.glob(KIT+'sprites/crowd/*.png')) if not any(k in f for k in BAD)]
crowd=crowd+[c for c in crowd if c[0].startswith('dyn_')]
ys,xs=np.nonzero(walk[::4,::4]); pts=np.stack([xs*4,ys*4],1)
SHIFTS=[0,0,0,0,8,170,162,14,110,128,140]
last={}; n=0; fails=0
while n<NCROWD and fails<40000:
    name,im=crowd[rng.randrange(len(crowd))]
    x,y=pts[nrng.integers(len(pts))]; x,y=int(x),int(y); r=adult_h(y)*0.25
    if y>H-6 or y<200 or not free(x,y,r,3): fails+=1; continue
    if any((px-x)**2+(py-y)**2<240**2 for px,py in last.get(name,[])): fails+=1; continue
    shift=rng.choice(SHIFTS); sat=rng.choice([0.85,0.9,0.95,1.0])
    ratio=(man.get(name+'.png',{}).get('height_ratio') or 1.0)*rng.uniform(0.94,1.05)
    rc=recolor(im,shift,sat); flip=rng.random()<0.5
    th=max(12,int(round(adult_h(y)*ratio))); w=int(round(rc.shape[1]*th/rc.shape[0]))
    if hits_pre([x-w//2,y-th,x-w//2+w,y]): fails+=1; continue
    CURY[0]=y
    if hits_placed([x-w//2,y-th,x-w//2+w,y],0.35): fails+=1; continue
    # don't crowd the key targets too tightly
    put(name,rc,x,y,ratio,flip=flip)
    occupied.append((x,y,r)); last.setdefault(name,[]).append((x,y)); n+=1
print('crowd placed',n,'total pasted',len(placed))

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
order=['F1','F2','F3','F4','F5','F6','F7','F8','F9','B1','B2','B3','B4','B5','B6a','B6b','B6c']
targets.sort(key=lambda t:(order.index(t['id']) if t['id'] in order else 100, t['id']))
prel=[dict(sprite=b['sprite'].split('/')[-1][:-4],group=b['sprite'].split('/')[-2],area=b['area'],box=[b['x1'],b['y1'],b['x2'],b['y2']],box_norm=norm([b['x1'],b['y1'],b['x2'],b['y2']])) for b in pre]
json.dump(dict(spread='03-hollywood-studios',version='sprite-proof-v1',image='hs_sprite_v1_4k.png',width=W,height=H,
  note='Boxes [x1,y1,x2,y2] in 4K pixels (box_norm = fractions of width/height), written from the actual placements; occluded parts are excluded from a box. F1-F9 are the Modell family in matching rainbow tie-dye Mickey tees (F9 = Pretzel with tie-dye bandana). S_* are the Hollywood Studios MCU specials. preplaced lists the 44 Star Wars / Droid / Toy Story figures already painted into the background.',
  targets=targets,preplaced=prel,
  counts=dict(Counter(p['kind'] for p in placed),preplaced=len(pre)),
  total_sprites_pasted=len(placed),total_sprites_including_preplaced=len(placed)+len(pre),
  figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),open(OUT+'/answer_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.2,(255,0,255),4)
for b in pre: cv2.rectangle(ks,(b['x1'],b['y1']),(b['x2'],b['y2']),(0,255,255),3)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
print('warnings',warn)
print('targets',len(targets))

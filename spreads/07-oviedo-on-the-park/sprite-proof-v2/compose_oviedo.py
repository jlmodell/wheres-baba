# Oviedo on the Park sprite-proof-v2 compositor (Where's Baba).
# Walkable-mask-first placement on the diagonal day/night 4K scene (oviedo_scene_base_4k.png).
# Placement coordinates are 4K pixels (feet).
import cv2, numpy as np, json, glob, os, random, sys
from collections import Counter
WD=os.path.dirname(os.path.abspath(__file__))
R=os.path.abspath(os.path.join(WD,'..','..','..'))
KIT=R+'/kits/epcot-sprite-kit/'; PK=R+'/kits/parks-sprite-kit/'
BG=WD+'/oviedo_scene_base_4k.png'
OUT=sys.argv[1] if len(sys.argv)>1 else WD
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 11
NCROWD=int(sys.argv[3]) if len(sys.argv)>3 else 225
rng=random.Random(SEED); nrng=np.random.default_rng(SEED)
bg=cv2.imread(BG); H,W=bg.shape[:2]
walk=cv2.imread(WD+'/oviedo_walk_mask.png',0)>0
NIGHT=cv2.imread(WD+'/night_amount.png',0).astype(np.float32)/255.0
_z=np.load(WD+'/oviedo_occluders.npz'); OCCL=_z['labels']; OCCB=_z['base']
man={os.path.basename(s['path']):s for s in json.load(open(KIT+'manifest.json'))['sprites']}
DT=cv2.distanceTransform(walk.astype(np.uint8),cv2.DIST_L2,5)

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
    h[pur]=target; s_[pur]=np.clip(s_[pur]*0.8,0,150).astype(np.uint8)
    hsv[:,:,0]=h.astype(np.uint8)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR); return out
PURPLE_FIX={'dyn_elderly_woman_back_pointing_up':40,'mother_purple_dress_with_child':105,'elderly_woman_seated_stool_fan':12,
            'dyn_woman_crosslegged_drinking_iced':90,'girl_pink_cotton_candy':100}
def adult_h(y): return 68.0+0.0601*y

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
def on_walk(x,y): return 0<=x<W and 0<=y<H and walk[y,x]
def feet_ok(x,y,hw):
    # full foot / stroller width must stand on walkable ground (3 samples across the feet + a little above)
    hw=max(6,int(hw))
    for dx in np.linspace(-hw,hw,5):
        for dy in (0,-4,-9):
            if not on_walk(int(round(x+dx)),int(round(y+dy))): return False
    return True
def snapw(x,y,name,lim=120):
    if on_walk(x,y): return x,y
    ys,xs=np.nonzero(walk[::2,::2]); d=(xs*2-x)**2+(ys*2-y)**2; i=int(d.argmin())
    nx,ny=int(xs[i]*2),int(ys[i]*2)
    warn.append(('snap',name,(x,y),'->',(nx,ny),int(d[i]**0.5))); return nx,ny
occupied=[]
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
    x0,y0,x1,y1=max(0,box[0]),max(0,box[1]),min(W,box[2]),min(H,box[3])
    if x1<=x0 or y1<=y0: return 1.0
    ol=OCCL[y0:y1,x0:x1]; ob=OCCB[np.clip(ol,0,len(OCCB)-1)]
    return float(((ol>0)&(y<ob-4)).mean())
CANDS=[(dx,dy) for rr in range(0,10) for dx in range(-rr*12,rr*12+1,12) for dy in range(-rr*8,rr*8+1,8) if max(abs(dx)//12,abs(dy)//8)==rr]
TARGETS={'F1','F2','F3','F4','F5','F6','F7','F8','F9','B1','B2','B3','B4','B5','B6a','B6b','B6c'}
def place_fixed(path, name, xy, ratio, kind, tid=None, label=None, flip=False, sep=0.30, max_ov=None, hwf=0.32):
    x,y=int(xy[0]),int(xy[1]); x,y=snapw(x,y,name)
    im=load(path)
    for dx,dy in CANDS:
        xx,yy=x+dx,y+dy
        box=box_of(im,xx,yy,ratio)
        hw=(box[2]-box[0])*hwf
        if not feet_ok(xx,yy,hw): continue
        CURY[0]=yy
        if occl_clip_frac(box,yy)>0.02: continue
        ov_lim=max_ov if max_ov is not None else (0.05 if kind=='item' else 0.10)
        if hits_placed(box,ov_lim): continue
        if (dx or dy): warn.append(('nudge',name,(x,y),'->',(xx,yy)))
        q=put(name,im,xx,yy,ratio,flip=flip,kind=kind,tid=tid,label=label)
        occupied.append((xx,yy,adult_h(yy)*sep)); return q
    warn.append(('FAILED',name,xy)); return None

FAMDIR=KIT+'sprites/family/'
FAM=[('F1','baba','Baba (gray hair & gray beard, black tee, blue shorts, carrying a giant pretzel)',(760,1240),0.96),
     ('F2','mimi','Mimi / Lori (short brown hair, gray jacket, white pants)',(1900,1640),0.93),
     ('F3','jeff','Jeff (bald, beard, blue Buffalo Bills shirt, jeans)',(2870,1060),1.0),
     ('F4','meagan','Meagan (wavy brown hair, glasses, blue tee, jeans, LEGO)',(1560,1620),0.92),
     ('F5','hannah','Hannah (curly hair, pink tee, denim shorts)',(2620,1640),0.82),
     ('F6','alex','Alex (blue Mickey-ear hat, castle tee, blue shorts)',(3030,1640),0.765),
     ('F7','joey','Joey (blue cap, glasses, beard, blue plaid shirt)',(1300,1880),0.985),
     ('F8','jon','Jon (short brown hair, beard, olive tee, jeans)',(1440,1900),0.985),
     ('F9','pretzel','Pretzel (curly reddish-brown goldendoodle in a hot-dog costume)',(640,1950),0.42)]
for tid,f,label,xy,r in FAM:
    place_fixed(FAMDIR+f+'.png',f,xy,r,'family',tid,label,sep=0.28)
ITEMS=[('B1','donut',"Pretzel's bitten donut toy",(520,1700),0.22),
       ('B2','wand',"Alex's star wand",(2300,1640),0.30),
       ('B3','shoes_mirror',"Hannah's dance shoes and mirror",(3450,1150),0.20),
       ('B4','vacuum',"Mimi's mini table vacuum",(1100,1000),0.22),
       ('B5','airpods',"Baba's AirPods case",(2120,1560),0.17),
       ('B6a','pizza','Pizza slice',(1640,880),0.24),
       ('B6b','pizza','Pizza slice',(2960,1860),0.24),
       ('B6c','pizza','Pizza slice',(1960,2040),0.24)]
for tid,f,label,xy,r in ITEMS:
    place_fixed(KIT+f'sprites/bonus/{f}.png',f,xy,r,'item',tid,label,hwf=0.4)

# ---------- cameos / park life / gag characters ----------
C=KIT+'sprites/crossover/'; WH=KIT+'sprites/whimsical/'; CR=KIT+'sprites/crowd/'
FIXED=[
 # Bruster's melted-ice-cream-trail gag (night town promenade): kid walking away with a melting cone, custodian mopping
 (CR+'dyn_teen_boy_walking_left_eating_icecream.png','dyn_teen_boy_walking_left_eating_icecream',(735,1330),0.78,'gag',False),
 (CR+'crowd_pack2_54_icecream_server_striped_shirt_scoop_side.png','crowd_pack2_54_icecream_server_striped_shirt_scoop_side',(480,1010),0.95,'gag',True),
 (CR+'crowd_new_custodian_white_uniform_sweeping.png','crowd_new_custodian_white_uniform_sweeping',(600,1440),0.95,'gag',False),
 (CR+'crowd_new_boy_red_cap_mickey_ice_cream.png','crowd_new_boy_red_cap_mickey_ice_cream',(900,1460),0.62,'gag',False),
 (C+'knight_ice_cream.png','knight_ice_cream',(850,1090),1.0,'special',False),
 (C+'green_hero_tiny_ice_cream.png','green_hero_tiny_ice_cream',(1130,1060),1.0,'special',False),
 # Waldo-universe cameos
 (C+'cameo_waldo.png','cameo_waldo',(1980,880),1.0,'cameo',False),
 (C+'cameo_wenda.png','cameo_wenda',(3300,1230),1.0,'cameo',False),
 (C+'cameo_odlaw.png','cameo_odlaw',(560,1560),1.0,'cameo',False),
 (C+'cameo_wizard_whitebeard.png','cameo_wizard_whitebeard',(2450,900),1.0,'cameo',False),
 (C+'cameo_woof_dog.png','cameo_woof_dog',(2120,1740),0.45,'cameo',False),
 # crossover fun
 (C+'ninja_turtle_orange_pizza.png','ninja_turtle_orange_pizza',(1700,1740),1.0,'special',False),
 (C+'ninja_turtle_blue_katana.png','ninja_turtle_blue_katana',(1820,1760),1.0,'special',False),
 (C+'ninja_turtle_red_sai.png','ninja_turtle_red_sai',(1600,1800),1.0,'special',False),
 (C+'ninja_turtle_purple_bo_staff.png','ninja_turtle_purple_bo_staff',(1900,1820),1.0,'special',False),
 (C+'duck_pilot_aviator_scarf.png','duck_pilot_aviator_scarf',(1500,1440),1.0,'special',False),
 (C+'duck_nephew_red_cap.png','duck_nephew_red_cap',(1560,1470),0.6,'special',False),
 (C+'duck_nephew_blue_cap.png','duck_nephew_blue_cap',(1440,1470),0.6,'special',False),
 (C+'duck_girl_red_hair_green_sweater.png','duck_girl_red_hair_green_sweater',(2900,1300),1.0,'special',False),
 (C+'duck_wealthy_tophat_cane.png','duck_wealthy_tophat_cane',(1000,1560),1.0,'special',False),
 (C+'gargoyle_purple_leader.png','gargoyle_purple_leader',(3150,1000),1.0,'special',False),
 (C+'detective_magnifying_glass.png','detective_magnifying_glass',(2300,1560),1.0,'special',False),
 (C+'pirate_captain_treasure_map.png','pirate_captain_treasure_map',(1240,1300),1.0,'special',False),
 (C+'caveman_smartphone_selfie.png','caveman_smartphone_selfie',(2700,1240),1.0,'special',False),
 (C+'tourist_penguin_hawaiian_shirt.png','tourist_penguin_hawaiian_shirt',(2500,1700),1.0,'special',False),
 (WH+'astronaut_helmet_under_arm.png','astronaut_helmet_under_arm',(3260,1880),1.0,'special',False),
 (C+'thunder_god_winged_helmet_pretzel.png','thunder_god_winged_helmet_pretzel',(2150,1900),1.0,'special',False),
 (C+'roman_centurion_churro.png','roman_centurion_churro',(3560,1230),1.0,'special',False),
 (C+'deep_sea_diver_brass_helmet.png','deep_sea_diver_brass_helmet',(2000,1640),1.0,'special',False),
 (C+'aerobics_instructor_80s_boombox.png','aerobics_instructor_80s_boombox',(820,1860),1.0,'special',False),
 (C+'hero_star_shield_map.png','hero_star_shield_map',(2900,780),1.0,'special',False),
 (C+'masked_acrobat_hero_pointing.png','masked_acrobat_hero_pointing',(1700,760),1.0,'special',False),
 (WH+'balloon_vendor.png','balloon_vendor',(3000,900),1.0,'special',False),
 (WH+'gold_living_statue.png','gold_living_statue',(1300,800),1.0,'special',False),
 (WH+'jester_red_blue.png','jester_red_blue',(2100,800),1.0,'special',False),
 (WH+'mime.png','mime',(3450,1020),1.0,'special',False),
 (WH+'mariachi_guitar_sombrero.png','mariachi_guitar_sombrero',(2560,1500),1.0,'special',False),
 (WH+'taiko_drummer.png','taiko_drummer',(3440,740),1.0,'special',False),
 (WH+'victorian_lamplighter.png','victorian_lamplighter',(1420,760),1.0,'special',False),
 (WH+'chef_pastry_tray.png','chef_pastry_tray',(2260,860),1.0,'special',False),
 (WH+'robot_tour_guide.png','robot_tour_guide',(2780,1500),1.0,'special',False),
 (WH+'french_painter_easel.png','french_painter_easel',(960,1680),1.0,'special',False),
 (WH+'canadian_mountie.png','canadian_mountie',(3700,1860),1.0,'special',False),
 (WH+'accordion_player_lederhosen.png','accordion_player_lederhosen',(1080,1860),1.0,'special',False),
]
for path,n,xy,r,kind,flip in FIXED:
    if not os.path.exists(path):
        alt=WH+n+'.png'
        if os.path.exists(alt): path=alt
        else: warn.append(('MISSING',n)); continue
    rr=r if r!=1.0 else (man.get(n+'.png',{}).get('height_ratio') or 1.0)
    tid=('C_'+n) if kind=='cameo' else None
    place_fixed(path,n,xy,rr,kind,tid,n,flip=flip,sep=0.26)

# ---------- crowd ----------
CROWD_BAN={'dyn_kid_tumbling_side','elderly_woman_seated_stool_fan','dyn_man_seated_sideways_eating_sandwich',
           'crowd_pack2_56_senior_man_safari_vest_camp_stool_side','dyn_woman_crosslegged_drinking_iced','dyn_wizard_crosslegged_drinking_tea',
           'dyn_pirate_seated_sideways_drinking_mug','dyn_woman_tree_yoga_side','crowd_pack2_32_kid_striped_bucket_hat_sitting_popcorn_3q',
           'dyn_teen_boy_walking_left_eating_icecream','crowd_pack2_54_icecream_server_striped_shirt_scoop_side','crowd_new_custodian_white_uniform_sweeping',
           'crowd_new_boy_red_cap_mickey_ice_cream'}
crowd=[(os.path.basename(f)[:-4],naturalize_purple(load(f),PURPLE_FIX.get(os.path.basename(f)[:-4]))) for f in sorted(glob.glob(CR+'*.png')) if os.path.basename(f)[:-4] not in CROWD_BAN]
CAP_DEFAULT=3
MIN_SAME_DIST=850
ys,xs=np.nonzero(walk[::3,::3]); pts=np.stack([xs*3,ys*3],1)
uses={}; spots={}; n=0; fails=0; order=[]
while n<NCROWD and fails<12000:
    if not order:
        order=[c for c in crowd if uses.get(c[0],0)<CAP_DEFAULT]
        if not order: break
        mn=min(uses.get(c[0],0) for c in order); order=[c for c in order if uses.get(c[0],0)==mn]; rng.shuffle(order)
    name,im=order.pop(); ok=False
    for _ in range(80):
        x,y=pts[nrng.integers(len(pts))]; x,y=int(x),int(y)
        if y>H-8 or y<560: continue
        ratio=(man.get(name+'.png',{}).get('height_ratio') or 1.0)*rng.uniform(0.94,1.05)
        th=max(12,int(round(adult_h(y)*ratio))); w=int(round(im.shape[1]*th/im.shape[0]))
        if not feet_ok(x,y,w*0.32): continue
        r=adult_h(y)*0.25
        if not free(x,y,r,3): continue
        if any((px-x)**2+(py-y)**2<MIN_SAME_DIST**2 for px,py in spots.get(name,[])): continue
        box=[x-w//2,y-th,x-w//2+w,y]; CURY[0]=y
        if hits_placed(box,0.30): continue
        if any(q['id'] in TARGETS and y>=q['y']-30 and overlap(box,pbox(q),m=8) for q in placed): continue
        if occl_clip_frac(box,y)>0.02: continue
        k=uses.get(name,0)
        flip=(k%2==1) if rng.random()<0.85 else (k%2==0)
        put(name,im,x,y,ratio,flip=flip)
        occupied.append((x,y,r)); spots.setdefault(name,[]).append((x,y)); uses[name]=k+1; n+=1; ok=True; break
    if not ok: fails+=1
print('crowd placed',n,'total pasted',len(placed),'unique crowd used',len(uses),'max repeats',max(uses.values()) if uses else 0)

# ---------- render with diagonal day/dusk/night sprite lighting ----------
def light_sprite(rgb,a,x,y):
    t=float(NIGHT[min(H-1,max(0,y)),min(W-1,max(0,x))])
    if t<=0.01: return rgb
    f=rgb.astype(np.float32)
    # night: cool moonlit ambient, slightly darker, gentle blue cast; dusk band gets warm rosy tint
    night=f*np.array([1.02,0.90,0.80],np.float32)*0.70+np.array([34,16,8],np.float32)*0.25
    # warm lamp glow on the lit side (subtle)
    night=night+np.array([0,10,26],np.float32)*0.35
    dusk=f*np.array([0.96,0.90,1.03],np.float32)
    band=max(0.0,1-abs(t-0.5)*2)
    out=f*(1-t)+night*t
    out=out*(1-0.3*band)+dusk*0.3*band
    return np.clip(out,0,255)

def render(canvas):
    for p in sorted(placed,key=lambda p:p['y']):
        s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
        t=float(NIGHT[min(H-1,p['y']),min(W-1,p['x'])])
        if p['kind']!='float':
            rx,ry=int(w*0.34)+2,max(3,int(h*0.05))
            sh=np.zeros((H,W),np.float32)
            # contact shadow: daytime sun shadow falls down-right; at night softer & shorter under lamps
            cv2.ellipse(sh,(p['x']+int(w*0.05),p['y']-1),(rx,ry),0,0,360,0.38-0.08*t,-1,cv2.LINE_AA)
            sh=cv2.GaussianBlur(sh,(0,0),max(1.5,h*0.02))
            shb=OCCB[np.clip(OCCL,0,len(OCCB)-1)]
            sh=np.where((OCCL>0)&(p['y']<shb-4),0,sh)
            canvas[:]=(canvas*(1-sh[:,:,None])).astype(np.uint8)
        cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
        rgb=sub[:,:,:3]; g=rgb.mean(axis=2,keepdims=True); rgb=g+(rgb-g)*0.92
        rgb=rgb*np.array([0.95,0.98,1.0],np.float32)
        rgb=light_sprite(rgb,None,p['x'],p['y'])
        a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)
        ol=OCCL[cy0:cy1,cx0:cx1]; ob=OCCB[np.clip(ol,0,len(OCCB)-1)]
        a=np.where((ol>0)&(p['y']<ob-4),0,a)
        reg=canvas[cy0:cy1,cx0:cx1]
        canvas[cy0:cy1,cx0:cx1]=(reg*(1-a[:,:,None])+rgb*a[:,:,None]).astype(np.uint8)
        vis=a>0.2; yy,xx=np.nonzero(vis)
        if len(xx): p['box']=[int(cx0+xx.min()),int(cy0+yy.min()),int(cx0+xx.max()+1),int(cy0+yy.max()+1)]
        else: p['box']=[int(cx0),int(cy0),int(cx1),int(cy1)]
canvas=bg.copy(); render(canvas)
cv2.imwrite(OUT+'/oviedo_sprite_v2_4k.png',canvas)
cv2.imwrite(OUT+'/oviedo_sprite_v2_full.png',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA))
def norm(b): return [round(b[0]/W,4),round(b[1]/H,4),round(b[2]/W,4),round(b[3]/H,4)]
targets=[]
for p in placed:
    if p['id']:
        cat={'family':'family','item':'bonus_item'}.get(p['kind'],'cameo' if p['kind']=='cameo' else 'special')
        targets.append(dict(id=p['id'],category=cat,name=p['label'],sprite=p['name'],box=p['box'],box_norm=norm(p['box']),foot=[p['x'],p['y']],
                            lighting='night' if NIGHT[p['y'],p['x']]>0.66 else ('dusk' if NIGHT[p['y'],p['x']]>0.33 else 'day')))
order=['F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c']
extra=[t for t in targets if t['id'] not in order]
targets=sorted([t for t in targets if t['id'] in order],key=lambda t:order.index(t['id']))
json.dump(dict(spread='07-oviedo-on-the-park',version='sprite-proof-v2',image='oviedo_sprite_v2_4k.png',width=W,height=H,
  note='Boxes [x1,y1,x2,y2] in 4K pixels from actual placements. Diagonal day/night split (upper-left/town = night, lower-right/playground = day). F9 = Pretzel.',
  targets=targets,extra_targets=extra,counts=dict(Counter(p['kind'] for p in placed)),total_sprites_pasted=len(placed),
  crowd_variety=dict(unique_crowd_pool=len(crowd),unique_crowd_used=len(uses),max_repeats_per_crowd_sprite=max(uses.values()) if uses else 0,min_same_sprite_distance_px=MIN_SAME_DIST),
  figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),open(OUT+'/answer_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets+extra:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.2,(255,0,255),4)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
print('warnings',warn)
print('targets',len(targets),'extra',len(extra))

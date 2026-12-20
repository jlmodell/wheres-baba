import cv2, numpy as np, json, glob, os, random, sys
R='/tmp/wbcheck-parks/'; KIT=R+'kits/epcot-sprite-kit/'; BG=R+'kits/parks-sprite-kit/bg/mk_prepopulated_4k.png'
WD=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1] if len(sys.argv)>1 else WD+'/out'
os.makedirs(OUT,exist_ok=True)
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 11
rng=random.Random(SEED); nrng=np.random.default_rng(SEED)
bg=cv2.imread(BG); H,W=bg.shape[:2]
walk=cv2.imread(WD+'/mk_walk_mask.png',0)>0
water=cv2.imread(WD+'/mk_water_mask.png',0)>0
man={os.path.basename(s['path']):s for s in json.load(open(KIT+'manifest.json'))['sprites']}
pre=json.load(open(R+'kits/parks-sprite-kit/preplaced_boxes.json'))['scenes']['bg/mk_prepopulated_4k.png']

def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    im[:,:,3]=cv2.erode(im[:,:,3],np.ones((3,3),np.uint8)); a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def recolor(im, shift, sat=1.0):
    if shift==0 and sat==1.0: return im
    hsv=cv2.cvtColor(im[:,:,:3],cv2.COLOR_BGR2HSV).astype(np.int16)
    h,s,v=hsv[:,:,0],hsv[:,:,1],hsv[:,:,2]
    cloth=((s>60)&(v>60)&~((h>=4)&(h<=24)&(s<150)))   # keep skin/hair tones
    h[cloth]=(h[cloth]+shift)%180
    s[cloth]=np.clip(s[cloth]*sat,0,255)
    out=im.copy(); out[:,:,:3]=cv2.cvtColor(np.clip(hsv,0,255).astype(np.uint8),cv2.COLOR_HSV2BGR)
    return out
def adult_h(y): return 68.0+0.0601*y
def P(x,y): return int(round(x*3)),int(round(y*3))

placed=[]
def put(name, im, x, y, ratio, flip=False, kind='crowd', tid=None, label=None, hpx=None):
    th=hpx if hpx else max(12,int(round(adult_h(y)*ratio)))
    sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(round(im.shape[1]*sc))),th),interpolation=cv2.INTER_AREA)
    if flip: s=np.ascontiguousarray(s[:,::-1])
    p=dict(name=name,im=s,x=int(x),y=int(y),kind=kind,id=tid,label=label); placed.append(p); return p

def render(canvas):
    for p in sorted(placed,key=lambda p:p['y']):
        s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
        if p['kind'] not in ('item','float'):
            rx,ry=int(w*0.34)+2,max(3,int(h*0.05))
            X0,X1,Y0,Y1=max(0,p['x']-rx*2),min(W,p['x']+rx*2),max(0,p['y']-ry*4),min(H,p['y']+ry*4)
            roi=np.zeros((Y1-Y0,X1-X0),np.float32)
            cv2.ellipse(roi,(p['x']-X0+int(w*0.05),p['y']-Y0-1),(rx,ry),0,0,360,0.38,-1,cv2.LINE_AA)
            roi=cv2.GaussianBlur(roi,(0,0),max(1.5,h*0.02))
            canvas[Y0:Y1,X0:X1]=(canvas[Y0:Y1,X0:X1]*(1-roi[:,:,None])).astype(np.uint8)
        cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
        rgb=sub[:,:,:3]; g=rgb.mean(axis=2,keepdims=True); rgb=g+(rgb-g)*0.92
        rgb=rgb*np.array([0.95,0.98,1.0],np.float32)
        a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)[:,:,None]
        canvas[cy0:cy1,cx0:cx1]=(canvas[cy0:cy1,cx0:cx1]*(1-a)+rgb*a).astype(np.uint8)
        p['box']=[int(cx0),int(cy0),int(cx1),int(cy1)]

occupied=[]   # (x,y,r) foot circles, r in px
def free(x,y,r,extra=0):
    for (ox,oy,orr) in occupied:
        if (ox-x)**2+((oy-y)*1.5)**2 < (r+orr+extra)**2: return False
    return True
warn=[]
def snapw(x,y,name,lim=75):
    if on_walk(x,y): return x,y
    ys,xs=np.nonzero(walk[::2,::2]); d=(xs*2-x)**2+(ys*2-y)**2; i=int(d.argmin())
    nx,ny=int(xs[i]*2),int(ys[i]*2)
    warn.append(('snap',name,(x//3,y//3),'->',(nx//3,ny//3),int(d[i]**0.5)))
    return nx,ny
def on_walk(x,y):
    return 0<=x<W and 0<=y<H and walk[y,x]

# preplaced villains
for b in pre:
    occupied.append((b['foot_x'],b['foot_y'],max(30,int((b['x2']-b['x1'])*0.55))))

BABA=WD+'/baba_dole_whip_sprite.png'
FAM=[('F1','baba','Baba (Dole Whip shirt)',(350,612)),
     ('F2','mimi','Mimi',(300,315)),
     ('F3','jeff','Jeff',(700,440)),
     ('F4','meagan','Meagan',(905,300)),
     ('F5','hannah','Hannah',(650,168)),
     ('F6','alex','Alex',(1060,640)),
     ('F7','joey','Joey & Pretzel',(470,612)),
     ('F8','jon','Jon',(560,525))]
fam_pts=[]
for tid,f,label,(x,y) in FAM:
    x,y=P(x,y); x,y=snapw(x,y,f)
    im=load(BABA if f=='baba' else KIT+f'sprites/family/{f}.png')
    put(f,im,x,y,man[f+'.png']['height_ratio'],kind='family',tid=tid,label=label)
    fam_pts.append((x,y))
    occupied.append((x,y,adult_h(y)*0.36))
    if f=='joey':
        pim=load(KIT+'sprites/family/pretzel.png'); px=x+int(adult_h(y)*0.70); py=y+8
        assert on_walk(px,py)
        put('pretzel',pim,px,py,0.42,kind='family',tid='F7',label=label)
        occupied.append((px,py,adult_h(y)*0.30)); fam_pts.append((px,py))

ITEMS=[('B1','donut',"Pretzel's bitten donut toy",(262,575),0.22),
       ('B2','wand',"Alex's star wand",(1215,660),0.30),
       ('B3','shoes_mirror',"Hannah's dance shoes and mirror",(470,205),0.20),
       ('B4','vacuum',"Mimi's mini table vacuum",(850,225),0.22),
       ('B5','airpods',"Baba's AirPods case",(754,476),0.17),
       ('B6a','pizza','Pizza slice',(372,392),0.24),
       ('B6b','pizza','Pizza slice',(985,300),0.24),
       ('B6c','pizza','Pizza slice',(905,605),0.24)]
for tid,f,label,(x,y),r in ITEMS:
    x,y=P(x,y); x,y=snapw(x,y,tid)
    put(f,load(KIT+f'sprites/bonus/{f}.png'),x,y,r,kind='item',tid=tid,label=label)
    occupied.append((x,y,40))

# themed crews, fixed spots (1280 coords)
FIXED=[
 # DuckTales + Darkwing, Frontierland
 ('duck_pilot_aviator_scarf',(335,300)),('duck_girl_red_hair_green_sweater',(362,318)),('duck_wealthy_tophat_cane',(300,330)),
 ('duck_nephew_red_cap',(330,338)),('duck_nephew_blue_cap',(350,345)),('duck_nephew_green_cap',(370,340)),
 ('duck_superhero_purple_cape_hat',(318,372)),
 # TMNT near pizza B6a, Frontierland south
 ('ninja_turtle_orange_pizza',(352,364)),('ninja_turtle_blue_katana',(334,362)),('ninja_turtle_red_sai',(376,360)),('ninja_turtle_purple_bo_staff',(397,378)),
 # Avengers-style heroes, Tomorrowland
 ('hero_red_gold_armor_iced_coffee',(945,262)),('hero_star_shield_map',(975,278)),('thunder_god_winged_helmet_pretzel',(925,282)),
 ('green_hero_tiny_ice_cream',(958,300)),('masked_acrobat_hero_pointing',(990,252)),('archer_purple_bow_quiver',(912,250)),
 # Gargoyles, Fantasyland behind castle
 ('gargoyle_purple_leader',(765,205)),('gargoyle_green_teal',(738,214)),('gargoyle_red_spiky_hair',(792,212)),
 # medics
 ('medic_stethoscope_kit',(612,455)),('medic_puzzled_map',(640,462)),
 # originals
 ('knight_ice_cream',(560,200)),('pirate_captain_treasure_map',(232,590)),('detective_magnifying_glass',(824,470)),
 ('deep_sea_diver_brass_helmet',(262,580)),('caveman_smartphone_selfie',(420,300)),('conductor_tuxedo_baton',(700,530)),
 ('tourist_penguin_hawaiian_shirt',(470,400)),('aerobics_instructor_80s_boombox',(1012,462)),('roman_centurion_churro',(800,390)),
 ('walt_frozen_head',(846,590)),
 # cameos, far from Baba
 ('cameo_waldo',(575,160)),('cameo_wenda',(1040,300)),('cameo_odlaw',(345,235)),('cameo_wizard_whitebeard',(770,170)),('cameo_woof_dog',(1210,640)),
 # whimsical crowd flavour
 ('balloon_vendor',(640,530)),('gold_living_statue',(520,440)),('jester_red_blue',(380,400)),('robot_tour_guide',(1050,444)),
 ('astronaut_helmet_under_arm',(860,260)),('chef_pastry_tray',(300,640)),('dyn_mime_3q_back_invisible_wall',(1130,600)),
 ('dyn_kimono_woman_parasol_back_3q',(720,190)),('dyn_mariachi_3q_back_guitar',(205,600)),('dyn_lederhosen_man_walking_left_pretzel',(548,586)),
 ('dyn_astronaut_running_right_side',(930,340)),('dyn_chef_running_left_pastry_tray',(458,590)),('dyn_detective_crouched_magnifying_side',(520,620)),
 ('mariachi_guitar_sombrero',(1180,660)),('victorian_lamplighter',(748,520)),('professor_labcoat_gadget',(836,424)),
 ('canadian_mountie',(388,340)),('gondolier_boater_oar',(420,190)),('french_painter_easel',(1150,560)),('taiko_drummer',(1010,330)),
 ('viking_reenactor',(380,230)),('accordion_player_lederhosen',(690,205)),('chinese_plate_acrobat',(800,180)),
 ('moroccan_storyteller_lantern',(196,612)),('mime',(960,450)),
]
warn=[]
for n,(x,y) in FIXED:
    x,y=P(x,y); x,y=snapw(x,y,n)
    cat='whimsical' if os.path.exists(KIT+f'sprites/whimsical/{n}.png') else 'crossover'
    im=load(KIT+f'sprites/{cat}/{n}.png')
    if n=='walt_frozen_head':
        put(n,im,x,y,0.34,kind='item'); occupied.append((x,y,36)); continue
    r=man[n+'.png'].get('height_ratio') or 1.0
    if n=='cameo_woof_dog': r=0.45
    if not free(x,y,adult_h(y)*0.25): warn.append(('CROWDED',n,x//3,y//3))
    put(n,im,x,y,r,flip=False,kind='special'); occupied.append((x,y,adult_h(y)*0.30))

# props: scooters / hoverboards on pavement
PROPS=[('scooter_vintage_vespa',(440,640),0.60),('scooter_mobility_ecv_red_blue',(800,640),0.55),('scooter_electric_standing',(985,620),0.65),
       ('scooter_foldup_kick',(590,470),0.55),('hoverboard_80s_neon_pink',(905,345),0.15),('hoverboard_silver_futuristic',(720,470),0.15),
       ('hoverboard_two_wheel_teal_orange_pair',(330,590),0.15)]
for n,(x,y),r in PROPS:
    x,y=P(x,y); x,y=snapw(x,y,n)
    put(n,load(KIT+f'sprites/props/{n}.png'),x,y,r,kind='item'); occupied.append((x,y,45))
# floats in moat / river
FLOATS=[('float_pink_flamingo',(560,300)),('float_yellow_rubber_duck_ring',(760,320)),('float_striped_inner_tube',(575,322)),
        ('float_frosted_donut_bitten',(120,320)),('float_pink_flamingo',(60,300)),('float_yellow_rubber_duck_ring',(200,215))]
for n,(x,y) in FLOATS:
    x,y=P(x,y)
    if not water[y,x]:
        ys,xs=np.nonzero(water[::4,::4]); d=(xs*4-x)**2+(ys*4-y)**2; i=d.argmin(); warn.append(('SNAP WATER',n,x//3,y//3,'->',int(xs[i]*4)//3,int(ys[i]*4)//3)); x,y=int(xs[i]*4),int(ys[i]*4)
    r=man[n+'.png'].get('height_ratio') or 0.5
    put(n,load(KIT+f'sprites/props/{n}.png'),x,y,r*0.8,kind='float')

# crowd
BAD=('seated','crosslegged','kneeling','tumbling','yoga','climbing','stool')
crowd=[(os.path.basename(f)[:-4],load(f)) for f in sorted(glob.glob(KIT+'sprites/crowd/*.png')) if not any(k in f for k in BAD)]
crowd_dyn=[c for c in crowd if c[0].startswith('dyn_')]
crowd=crowd+crowd_dyn
ys,xs=np.nonzero(walk[::4,::4]); pts=np.stack([xs*4,ys*4],1)
SP=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
last={}
N=int(sys.argv[3]) if len(sys.argv)>3 else 245; n=0; fails=0
while n<N and fails<20000:
    name,im=crowd[rng.randrange(len(crowd))]
    x,y=pts[nrng.integers(len(pts))]; x,y=int(x),int(y); r=adult_h(y)*0.25
    if y>H-6 or not free(x,y,r*SP,3): fails+=1; continue
    if any((px-x)**2+(py-y)**2<260**2 for px,py in last.get(name,[])): fails+=1; continue
    shift=rng.choice([0,0,0,15,30,50,75,100,125,150]); sat=rng.choice([0.9,1.0,1.0,1.1])
    ratio=(man[name+'.png'].get('height_ratio') or 1.0)*rng.uniform(0.94,1.05)
    put(name,recolor(im,shift,sat),x,y,ratio,flip=rng.random()<0.5)
    occupied.append((x,y,r)); last.setdefault(name,[]).append((x,y)); n+=1
print('crowd placed',n,'total',len(placed)); print('warnings',warn)

canvas=bg.copy(); render(canvas)
# leash Joey -> Pretzel (single leash)
j=[p for p in placed if p['name']=='joey'][0]; pz=[p for p in placed if p['name']=='pretzel'][0]
jb,pb=j['box'],pz['box']
a=(int(jb[2]-0.10*(jb[2]-jb[0])),int(jb[1]+0.55*(jb[3]-jb[1]))); b=(int(pb[0]+0.12*(pb[2]-pb[0])),int(pb[1]+0.42*(pb[3]-pb[1])))
mid=((a[0]+b[0])//2, max(a[1],b[1])+int(0.12*(jb[3]-jb[1])))
curve=np.array([ (1-t)**2*np.array(a)+2*(1-t)*t*np.array(mid)+t*t*np.array(b) for t in np.linspace(0,1,30)],np.int32)
cv2.polylines(canvas,[curve],False,(40,40,150),3,cv2.LINE_AA)

cv2.imwrite(OUT+'/mk_sprite_v1_4k.png',canvas)
cv2.imwrite(OUT+'/mk_sprite_v1_full.png',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA))
# answer key
tg={}
for p in placed:
    if p['id']:
        b=p['box']; t=tg.setdefault(p['id'],dict(id=p['id'],category='family' if p['kind']=='family' else 'bonus_item',name=p['label'],box=list(b),sprites=[]))
        t['box']=[min(t['box'][0],b[0]),min(t['box'][1],b[1]),max(t['box'][2],b[2]),max(t['box'][3],b[3])]; t['sprites'].append(p['name'])
order=['F1','F2','F3','F4','F5','F6','F7','F8','B1','B2','B3','B4','B5','B6a','B6b','B6c']
targets=[tg[k] for k in order if k in tg]
from collections import Counter
json.dump(dict(spread='01-magic-kingdom',version='sprite-proof-v1',image='mk_sprite_v1_4k.png',width=W,height=H,
  note='Boxes [x1,y1,x2,y2] in 4K pixels, written from the actual sprite placements. F1 is the custom Baba in the black "BABA WANTS A DOLE WHIP" shirt. F7 covers Joey and Pretzel together.',
  targets=targets,counts=dict(Counter(p['kind'] for p in placed)),total_sprites_pasted=len(placed),
  preplaced_villains=[dict(sprite=b['sprite'],box=[b['x1'],b['y1'],b['x2'],b['y2']]) for b in pre],
  figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),open(OUT+'/answer_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.4,(255,0,255),4)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])

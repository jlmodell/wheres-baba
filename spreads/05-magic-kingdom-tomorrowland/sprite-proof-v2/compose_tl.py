# Tomorrowland sprite-v2 compositor
import cv2, numpy as np, json, glob, os, random, sys
from collections import Counter
WD='/workspace/tl-work'
EX=WD+'/ex'
BG=WD+'/tomorrowland_blank_bg_4k.png'
OUT=sys.argv[1] if len(sys.argv)>1 else WD+'/out'
os.makedirs(OUT,exist_ok=True)
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 5
rng=random.Random(SEED)
bg=cv2.imread(BG); H,W=bg.shape[:2]
walk=cv2.imread(WD+'/'+os.environ.get('WALK','walk19.png'),0)>0

def load(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def adult_h(y):
    # perspective: ~95 px at y=1000, ~200 px at y=2100
    return 95.0+0.095*(y-1000)

placed=[]
def put(name, im, x, y, ratio=1.0, flip=False, kind='crowd', tid=None, label=None, hpx=None, shadow=True, anchor='feet'):
    th=hpx if hpx else max(12,int(round(adult_h(y)*ratio)))
    sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(round(im.shape[1]*sc))),th),interpolation=cv2.INTER_AREA)
    if flip: s=np.ascontiguousarray(s[:,::-1])
    p=dict(name=name,im=s,x=int(x),y=int(y),kind=kind,id=tid,label=label,shadow=shadow,anchor=anchor)
    placed.append(p); return p
def pbox(p):
    h,w=p['im'].shape[:2]
    return [p['x']-w//2,p['y']-h,p['x']-w//2+w,p['y']]

# ---------- special foreground restorations (applied after all sprites) ----------
restore=[]  # masks where original background is redrawn on top
def car_fg_mask():
    fg=np.zeros((H,W),np.uint8)
    poly=np.array([
     (3048,1428),(3060,1436),(3080,1444),(3110,1454),(3145,1466),(3175,1478),(3200,1490),(3210,1500),
     (3215,1560),(3180,1575),(3100,1560),(3040,1520),(3035,1460)],np.int32)
    cv2.fillPoly(fg,[poly],255)
    seat=np.array([(3158,1462),(3170,1456),(3195,1460),(3212,1472),(3210,1515),(3190,1522),(3162,1510),(3155,1485)],np.int32)
    cv2.fillPoly(fg,[seat],255)
    return fg

# ---------- FAMILY ----------
F={}
F['F1']=put('baba_doc_brown',load(EX+'/famC_00.png'),1250,1100,1.0,kind='family',tid='F1',label='Baba (Doc Brown)')
F['F2']=put('mimi_hoverboard',load(EX+'/mimi_a.png'),3150,1046,1.05,hpx=112,kind='family',tid='F2',label='Mimi on hoverboard to TRON',shadow=False)
# Jeff & Meagan standing on dry Tomorrowland plaza pavement (PeopleMover left empty)
F['F3']=put('jeff_tomorrowland',load(EX+'/jeff_standing_v1.png'),2535,1740,1.05,kind='family',tid='F3',label='Jeff')
F['F4']=put('meagan_tomorrowland',load(EX+'/famA_03.png'),2615,1748,0.89,kind='family',tid='F4',label='Meagan')
F['F5']=put('hannah',load(EX+'/pmh_01.png'),1560,1860,0.98,kind='family',tid='F5',label='Hannah')
put('princess_parade',load(EX+'/pr_00.png'),1560+330,1872,0.98,kind='special',label='Princess parade')
F['F6']=put('alex',load(EX+'/famS_alex.png'),900,1760,0.82,kind='family',tid='F6',label='Alex')
put('robot_breakdance',load(EX+'/robot_a.png'),1032,1782,0.8,hpx=112,kind='special',label='Robot')
F['F7']=put('joey',load(EX+'/famS_joey.png'),560,1960,1.05,kind='family',tid='F7',label='Joey')
F['F8']=put('jon',load(EX+'/famS_jon.png'),720,1975,1.05,kind='family',tid='F8',label='Jon')
F['F9']=put('pretzel',load(EX+'/famS_pretzel.png'),640,2060,0.35,kind='family',tid='F9',label='Pretzel')
# Ffej cameo + OFF box
ff=put('ffej_evil_jeff',load(EX+'/ffej_a.png'),1875,1380,kind='cameo',tid='E1',label='Ffej (Evil Jeff engineer)',hpx=134)
put('off_control_box',load(WD+'/off_box11.png'),1815,1378,kind='prop',hpx=87)

# ---------- BONUS ITEMS ----------
BON='/workspace/wb-tomorrowland-work/kits/epcot-sprite-kit/sprites/bonus/'
items=[('B1','donut',"Pretzel's pink donut",(860,2040),0.20),
       ('B2','wand',"Alex's star wand",(1062,1712),0.28),
       ('B3','shoes_mirror','Dance shoes & compact',(2150,1900),0.22),
       ('B4','vacuum',"Mimi's mini vacuum",(1330,1560),0.22),
       ('B5','airpods',"Baba's AirPods",(1400,1240),0.20),
       ('B6a','pizza','Pizza slice',(1760,1700),0.22),
       ('B6b','pizza','Pizza slice',(2500,1960),0.22),
       ('B6c','pizza','Pizza slice',(420,1560),0.22)]
for tid,f,label,(x,y),r in items:
    put(f,load(BON+f+'.png'),x,y,r,kind='item',tid=tid,label=label)

# ---------- BENCH SITTERS & PEOPLEMOVER RIDERS ----------
def poly_mask(polys):
    m=np.zeros((H,W),np.uint8)
    for p in polys: cv2.fillPoly(m,[np.array(p,np.int32)],255)
    return m
# sitters: (sprite, feet_x, feet_y, pixel_height, flip, bench_front_polys restored on top)
SITTERS=[
 ('sit_01',172,1590,92,False,[[(140,1562),(236,1564),(246,1572),(244,1586),(150,1588),(138,1576)]]),
 ('sit_03',214,1592,92,True, [[(140,1562),(236,1564),(246,1572),(244,1586),(150,1588),(138,1576)]]),
 ('sit_07',312,1600,92,False,[[(280,1570),(368,1568),(382,1576),(378,1592),(286,1594),(272,1582)]]),
 ('sit_09',350,1601,92,True, [[(280,1570),(368,1568),(382,1576),(378,1592),(286,1594),(272,1582)]]),
 ('sit_00',905,1452,80,False,[[(884,1434),(958,1422),(990,1428),(990,1440),(960,1448),(890,1456),(882,1446)]]),
 ('sit_04',1046,1456,78,False,[[(1032,1432),(1074,1426),(1098,1432),(1096,1446),(1056,1454),(1032,1450)]]),
]
SITTERS=[]  # all bench sitters removed (legless/cropped)
for n,x,y,h,fl,polys in SITTERS:
    put(n,load(EX+f'/{n}.png'),x,y,kind='sitter',hpx=h,flip=fl,shadow=False)
    restore.append(poly_mask(polys))
# riders in other PeopleMover cars: (sprite, center_x, bottom_y, pixel_height, flip, car-body fg polys)
RIDERS=[
 ('ride_04',2958,1372,58,False,[]),
 ('ride_02',3006,1376,56,True, []),
 ('ride_07',2716,1256,54,False,[]),
 ('ride_09',2756,1260,52,True, []),
 ('ride_01',2594,1214,46,False,[]),
 ('ride_06',2172,1102,40,True, []),
 ('ride_10',2212,1104,38,False,[]),
 # new riders in the empty frontmost car (side window), seated, clipped to window interior
 ('ride_09',3432,1648,72,False,[]),
 ('ride_04',3486,1652,74,True, []),
]
RIDERS=[]  # all PeopleMover riders removed
for n,x,y,h,fl,polys in RIDERS:
    put(n,load(EX+f'/{n}.png'),x,y,kind='rider',hpx=h,flip=fl,shadow=False)


# ---------- PEOPLEMOVER CAR-WINDOW INTERIOR CLIP MASKS ----------
# For each car: riders may only be visible inside the window-interior polygon(s).
# Everywhere else inside the car's outer region, the original background (roof canopy,
# pillars/mullions, lower body wall, track) is restored on top of the riders.
PM_CLIPS=[
 # Jeff & Meagan car: windshield + side window interior
 dict(allow=[[(3068,1382),(3080,1364),(3100,1352),(3130,1350),(3160,1356),(3190,1366),(3208,1378),(3212,1400),(3210,1440),(3206,1478),(3180,1482),(3150,1474),(3110,1462),(3080,1450),(3064,1440),(3060,1410)]],
      region=[(3010,1310),(3240,1310),(3240,1600),(3010,1600)],
      fg=[[(3158,1462),(3170,1456),(3195,1460),(3212,1472),(3210,1515),(3190,1522),(3162,1510),(3155,1485)]]),
 # car behind Jeff & Meagan: front windshield interior
 dict(allow=[[(2936,1290),(2950,1274),(2972,1266),(3000,1264),(3026,1268),(3040,1278),(3042,1300),(3040,1330),(3038,1352),(3020,1358),(2990,1358),(2960,1352),(2938,1344),(2930,1320),(2930,1300)]],
      region=[(2880,1215),(3062,1215),(3062,1440),(2880,1440)], fg=[]),
 # frontmost car: side window interior
 dict(allow=[[(3392,1558),(3406,1544),(3428,1540),(3456,1544),(3488,1554),(3516,1566),(3526,1576),(3528,1600),(3526,1630),(3520,1646),(3500,1650),(3460,1644),(3414,1632),(3394,1622),(3386,1600),(3386,1574)]],
      region=[(3340,1490),(3540,1490),(3540,1800),(3340,1800)], fg=[]),
 # farther cars
 dict(allow=[[(2682,1188),(2700,1178),(2730,1174),(2760,1178),(2782,1188),(2790,1200),(2792,1225),(2790,1250),(2775,1258),(2740,1258),(2705,1252),(2684,1242),(2678,1220),(2678,1200)]],
      region=[(2650,1130),(2820,1130),(2820,1320),(2650,1320)], fg=[]),
 dict(allow=[[(2562,1168),(2576,1159),(2590,1156),(2612,1158),(2626,1165),(2632,1174),(2633,1192),(2632,1210),(2620,1215),(2590,1213),(2566,1208),(2559,1198),(2558,1182)]],
      region=[(2520,1090),(2660,1090),(2660,1260),(2520,1260)], fg=[]),
 dict(allow=[[(2156,1064),(2170,1056),(2195,1054),(2218,1058),(2230,1066),(2232,1080),(2230,1100),(2210,1104),(2185,1104),(2160,1100),(2152,1088),(2152,1074)]],
      region=[(2110,1000),(2250,1000),(2250,1140),(2110,1140)], fg=[]),
]
PM_MASKS=[]
PM_CLIPS=[]  # no PeopleMover riders to clip
for c in PM_CLIPS:
    allow=poly_mask(c['allow']); region=poly_mask([c['region']])
    m=((region>0)&(allow==0)).astype(np.uint8)*255
    for p in c['fg']: cv2.fillPoly(m,[np.array(p,np.int32)],255)
    PM_MASKS.append(m); restore.append(m)

# ---------- BACK TO THE FUTURE hidden Easter eggs (visual only; NOT in answer_key targets) ----------
BTTF=[]
def bttf(name,x,y,ratio,flip=False,hpx=None):
    p=put(name,load(EX+f'/{name}.png'),x,y,ratio,flip=flip,kind='easter',hpx=hpx,shadow=False)
    BTTF.append(p); return p
_st_y=1610
bttf('bttf_strickland',202,_st_y,0.78)
bttf('bttf_marty_1985',560,1450,0.92)
bttf('bttf_marty_2015',2095,1640,0.92)
bttf('bttf_marty_1885',2990,2010,0.92)
bttf('bttf_biff',1080,1880,1.05)

# ---------- CROWD ----------
import json as _json
# mixin_tl disabled: no programmatic head/face mixins
NAT='/workspace/wb-tomorrowland-work/kits/epcot-sprite-kit/sprites/crowd/'
for _b in os.environ.get('CROWD_BAN_EXTRA','').split(','):
    if _b: CROWD_BAN.add(_b)
CROWD_BAN={'dyn_kid_tumbling_side','elderly_woman_seated_stool_fan','dyn_man_seated_sideways_eating_sandwich',
  'crowd_pack2_56_senior_man_safari_vest_camp_stool_side','dyn_woman_crosslegged_drinking_iced','dyn_woman_tree_yoga_side',
  'crowd_pack2_32_kid_striped_bucket_hat_sitting_popcorn_3q','crowd_new_kid_orange_tee_crosslegged_toy',
  'dyn_teen_boy_walking_left_eating_icecream','crowd_pack2_54_icecream_server_striped_shirt_scoop_side',
  'crowd_new_custodian_white_uniform_sweeping','crowd_new_boy_red_cap_mickey_ice_cream'}
hr={}
def _walkm(o):
    if isinstance(o,dict):
        if 'path' in o and '/crowd/' in o['path']: hr[os.path.basename(o['path'])[:-4]]=o.get('height_ratio') or 1.0
        for v in o.values(): _walkm(v)
    elif isinstance(o,list):
        for v in o: _walkm(v)
_walkm(_json.load(open('/workspace/wb-tomorrowland-work/kits/epcot-sprite-kit/manifest.json')))
# crouching/kneeling sprites: scale by the crouching body, 0.62-0.70x standing adult
for _b,_r in {
    'crowd_pack2_25_boy_orange_polo_tying_shoe_crouch_side':0.46,
    'dyn_man_kneeling_tying_shoe_3q_back':0.64,
    'crowd_new_man_navy_hoodie_tying_sneaker':0.64,
    'crowd_pack2_27_toddler_balloon_string_waddle_side':0.72,
    'girl_pink_cotton_candy':0.58,
    'crowd_new_boy_mickey_ears_pointing':0.62,
    'crowd_new_girl_overalls_plush_back':0.60,
    'boy_red_balloon':0.66,
    'boy_red_cap_pretzel':0.62,
    'crowd_pack2_20_girl_yellow_tee_denim_skirt_twirl_side':0.60,
    'crowd_pack2_26_girl_green_tee_pigtails_teddy_bear_3q_back':0.60,
    'crowd_pack2_17_boy_green_striped_pinwheel_skip_side':0.60,
    'crowd_pack2_18_girl_red_overalls_sunhat_pointing_up_3q':0.60,
    'crowd_pack2_19_boy_blue_jersey_turkey_leg_3q':0.62,
    'crowd_pack2_21_boy_explorer_hat_binoculars_3q':0.58,
    'crowd_pack2_22_girl_teal_dress_lollipop_walk_side':0.58,
    'crowd_pack2_28_kid_mustard_raincoat_boots_splash_3q':0.58,
    'crowd_pack2_29_boy_charcoal_tee_sunglasses_walk_3q':0.62,
    'crowd_pack2_30_girl_coral_sundress_churro_side':0.60,
    'crowd_pack2_31_two_kids_racing_side':0.62,
    'crowd_new_boy_mustard_airplane_arms':0.60,
    'crowd_new_girl_teal_windbreaker_cotton_candy':0.60,
    'crowd_new_girl_yellow_sundress_bubbles':0.58,
    'dyn_boy_climbing_steps_3q_side':0.62,
    'dyn_girl_running_left_chasing_hat':0.60,
}.items(): hr[_b]=_r
# sprite record: name, im, ratio, cap, natural, base
SPR={}
for f in sorted(glob.glob(NAT+'*.png')):
    b=os.path.basename(f)[:-4]
    if b in CROWD_BAN: continue
    SPR['nat_'+b]=dict(im=load(f),ratio=hr.get(b,1.0),cap=2,natural=True,base='nat_'+b)
CUSTOM_BAN=set(os.environ.get('CUSTOM_BAN','cr_00,cr_01,cr_02,cr_03,cr_04,cr_05,cr_06,cr_07,cr_08,cr_09,cr_10,cr_11,mo_00,mo_01,mo_02,mo_03,mo_04,mo_05,mo_06,mo_07,mo_08,mo_09,sp_00,sp_01,sp_02,sp_03,sp_04,sp_05,sp_06,sp_07,sp_08,sp_09,sp_10,sp_11').split(','))-{''}  # cropped-feet cr_/mo_/sp_ sprites banned
CUSTOM_CAP1={'cr_01','cr_02','cr_03','sp_00','sp_01','sp_08','sp_09','sp_10'}
CUSTOM_RATIO={'cr_00':0.7,'cr_08':1.18,'mo_02':1.0,'mo_03':0.66,'sp_00':0.9,'sp_01':0.45}
for pre in ['cr','mo','sp']:
    for f in sorted(glob.glob(EX+f'/{pre}_*.png')):
        b=os.path.basename(f)[:-4]
        if b in ('sp_02','sp_03','sp_04','sp_05','sp_06','sp_07','sp_11'): continue
        if b in CUSTOM_BAN: continue
        SPR[b]=dict(im=load(f),ratio=CUSTOM_RATIO.get(b,1.0),cap=1 if b in CUSTOM_CAP1 else 2,natural=False,base=b)
POOL=list(SPR)
print('crowd pool unique',len(POOL),'natural',sum(SPR[n]['natural'] for n in POOL))

def feet_ok(x,y,hw):
    hw=max(5,int(hw))
    for dx in np.linspace(-hw,hw,5):
        for dy in (0,-4,-8,-12):
            xx=int(round(x+dx)); yy=int(round(y+dy))
            if not(0<=xx<W and 0<=yy<H) or not walk[yy,xx]: return False
    for dx in np.linspace(-hw,hw,3):
        for dy in (4,8):
            xx=int(round(x+dx)); yy=int(round(y+dy))
            if not(0<=xx<W and 0<=yy<H) or not walk[yy,xx]: return False
    return True
def boxes_overlap(a,b,m=0):
    return not (a[2]+m<=b[0] or b[2]+m<=a[0] or a[3]+m<=b[1] or b[3]+m<=a[1])
NCROWD=int(os.environ.get('NCROWD','152'))
MIN_SAME_DIST=int(os.environ.get('MSD','750'))
OV=float(os.environ.get('OV','0.16'))
MIX_FRAC=0.26
ys,xs=np.nonzero(walk)
mr=random.Random(SEED+100)
MIX_COMBOS=[['helmet'],['antenna'],['ears'],['glasses'],['visor'],['jetpack'],['handheld'],['headphones'],
            ['helmet','jetpack'],['antenna','glasses'],['ears','handheld'],['visor','jetpack'],['glasses','handheld'],['antenna','handheld'],['ears','jetpack'],['helmet','handheld']]
uses=Counter(); spots={}; placed_c=0; nat_placed=0; mixed_n=0; fails=0
nat_names=[n for n in POOL if SPR[n]['natural']]
order=[]
os.makedirs(WD+'/mix',exist_ok=True)
while placed_c<NCROWD and fails<4000:
    if not order:
        order=[n for n in POOL if uses[SPR[n]['base']]<SPR[n]['cap']]
        if not order: break
        mn=min(uses[SPR[n]['base']] for n in order); order=[n for n in order if uses[SPR[n]['base']]==mn]; rng.shuffle(order)
    name=order.pop(); S=SPR[name]; base=S['base']
    im=S['im']; mixname=''
    want_mix = False and S['natural'] and (mixed_n < MIX_FRAC*max(1,nat_placed+1) + 0.5) and rng.random()<0.6
    if want_mix:
        combo=mr.choice(MIX_COMBOS); mixname=''  # mixins disabled
    ok=False
    for _ in range(120):
        i=rng.randrange(len(ys)); x=int(xs[i]); y=int(ys[i])
        if y<1010 or y>H-6: continue
        ratio=S['ratio']*rng.uniform(0.94,1.04)
        th=max(12,int(round(adult_h(y)*ratio)))
        sc=th/S['im'].shape[0]
        w=int(im.shape[1]*sc); hh=int(im.shape[0]*sc)
        if not feet_ok(x,y,w*0.30 if not mixname else S['im'].shape[1]*sc*0.3): continue
        if any((px-x)**2+(py-y)**2<MIN_SAME_DIST**2 for px,py in spots.get(base,[])): continue
        box=[x-w//2,y-hh,x-w//2+w,y]
        bad=False
        for q in placed:
            qb=pbox(q)
            if q['kind'] in ('family','item','cameo','prop','special','easter'):
                if boxes_overlap(box,qb,14): bad=True;break
            elif q['kind'] in ('sitter','rider'):
                if boxes_overlap(box,qb,6): bad=True;break
            else:
                ix=max(0,min(box[2],qb[2])-max(box[0],qb[0])); iy=max(0,min(box[3],qb[3])-max(box[1],qb[1]))
                if ix*iy>OV*(box[2]-box[0])*(box[3]-box[1]): bad=True;break
                # keep heads of nearer figures from covering farther figures' faces badly: ok
        if bad: continue
        p=put(name+mixname,im,x,y,ratio=th/im.shape[0]*im.shape[0]/ (adult_h(y)) ,flip=rng.random()<0.5,kind='crowd',hpx=hh)
        p['base']=base; p['natural']=S['natural']; p['mixed']=bool(mixname)
        uses[base]+=1; spots.setdefault(base,[]).append((x,y)); placed_c+=1
        if S['natural']: nat_placed+=1
        if mixname: mixed_n+=1
        ok=True; break
    if not ok: fails+=1
print('crowd placed',placed_c,'fails',fails,'unique base used',len(uses),'max repeats',max(uses.values()),
      'natural placed',nat_placed,'mixed',mixed_n, 'mix frac of natural', round(mixed_n/max(1,nat_placed),3))
print('repeats hist',Counter(uses.values()))
# Joey (F7) shifted right after crowd placement so the crowd layout (seed 5) stays identical
F['F7']['x']=588
# Redrawn fuller-build Joey/Jon sprites: swap in AFTER crowd placement so the
# seed-5 crowd layout stays identical (placement only sees the original boxes).
def _swap_sprite(p,path):
    im=load(path); h=p['im'].shape[0]
    sc=h/im.shape[0]
    p['im']=cv2.resize(im,(max(4,int(round(im.shape[1]*sc))),h),interpolation=cv2.INTER_AREA)
_swap_sprite(F['F7'],EX+'/famS_joey_v3.png')
_swap_sprite(F['F8'],EX+'/famS_jon_v2.png')
# ---------- FOLLOWUP_13_FIXES_START ----------
def _rescale(p, new_h):
    im = p['im']
    sc = new_h / im.shape[0]
    p['im'] = cv2.resize(im, (max(4, int(round(im.shape[1] * sc))), int(round(new_h))), interpolation=cv2.INTER_AREA)

def _rescale_from_src(p, new_h):
    nm = p['name']
    src_im = SPR[nm]['im'] if nm in SPR else None
    if src_im is None or new_h <= p['im'].shape[0]:
        _rescale(p, new_h); return
    sc = new_h / src_im.shape[0]
    s = cv2.resize(src_im, (max(4, int(round(src_im.shape[1] * sc))), int(round(new_h))), interpolation=cv2.INTER_AREA)
    t0 = cv2.resize(src_im, (p['im'].shape[1], p['im'].shape[0]), interpolation=cv2.INTER_AREA)
    d_norm = np.abs(t0.astype(np.int16) - p['im'].astype(np.int16)).mean()
    d_flip = np.abs(t0[:,::-1].astype(np.int16) - p['im'].astype(np.int16)).mean()
    if d_flip < d_norm:
        s = np.ascontiguousarray(s[:,::-1])
    p['im'] = s

# Removals (Fixes #1, #2, #3, #4, #12)
_REMOVE_EXACT = {
    ('nat_crowd_pack2_63_grandpa_red_striped_shirt_laughing_3q', 1189, 1675),
    ('nat_crowd_pack2_35_college_guy_navy_varsity_pin_lanyard_3q', 1276, 1751),
    ('nat_crowd_pack2_24_teen_girl_cream_sweater_guidebook_walk_3q', 1169, 1785),
    ('nat_crowd_pack2_22_girl_teal_dress_lollipop_walk_side', 1192, 1874),
    ('nat_crowd_pack2_61_man_brown_rain_jacket_fedora_pocket_watch_3q', 2238, 1897),
    ('nat_crowd_pack2_03_dad_denim_adjusting_kid_cap_crouch_side', 2486, 1905),
    ('nat_crowd_new_man_navy_hoodie_tying_sneaker', 214, 1963),
    ('nat_crowd_new_boy_mickey_ears_pointing', 310, 2019),
    ('nat_crowd_pack2_36_young_woman_rust_jumpsuit_phone_photo_side', 98, 1429),
    ('nat_crowd_new_tourist_hawaiian_camera', 1738, 1305),
}
placed[:] = [p for p in placed if (p['name'], p['x'], p['y']) not in _REMOVE_EXACT]

for p in placed:
    key = (p['name'], p['x'], p['y'])
    # Fix #1: move explorer binoculars boy cleanly to open pavement right of Palm #1
    if key == ('nat_crowd_pack2_21_boy_explorer_hat_binoculars_3q', 1339, 1866):
        p['x'], p['y'] = 1392, 1882
    # Fix #2: nudge Palm #2 neighbors cleanly off fronds/planter
    elif key == ('nat_crowd_new_guy_red_varsity_headphones', 2164, 1846):
        p['x'], p['y'] = 2142, 1846
    elif key == ('nat_crowd_new_senior_couple_windbreakers_map', 2375, 1898):
        p['x'], p['y'] = 2490, 1885
    # Fix #5: move old plaid-shirt camera guy down onto dry walking path + match depth scale
    elif key == ('nat_crowd_pack2_06_grandpa_plaid_suspenders_camera_side', 3344, 1342):
        p['x'], p['y'] = 2700, 1755
        _rescale_from_src(p, int(round(adult_h(1755) * 0.96)))
    # Fix #6: move coral-sundress churro girl off pillar onto dry tan walkway + match depth scale
    elif key == ('nat_crowd_pack2_30_girl_coral_sundress_churro_side', 2819, 1727):
        p['x'], p['y'] = 3050, 1985
        _rescale_from_src(p, int(round(adult_h(1985) * 0.58)))
    # Fix #7: nudge Marty McFly 2015 cleanly off water-feature rim onto dry plaza pavement
    elif p['name'] == 'bttf_marty_2015':
        p['x'], p['y'] = 2138, 1644
    # Fix #8: scale down green-plaid beanie mug guy
    elif key == ('nat_crowd_pack2_41_guy_green_flannel_beanie_coffee_walk_side', 922, 1547):
        _rescale_from_src(p, 118)
    # Fix #9: scale up teal-windbreaker cotton-candy girl
    elif key == ('nat_crowd_new_girl_teal_windbreaker_cotton_candy', 979, 2149):
        _rescale_from_src(p, 156)
    # Fix #10: scale down red-hoodie scooter boy
    elif key == ('nat_crowd_pack2_23_teen_boy_red_hoodie_scooter_side', 1463, 2147):
        _rescale_from_src(p, 132)
    # Fix #11: swap 5 princesses to Wreck-It Ralph comfy princesses + Rapunzel
    elif p['name'] == 'princess_parade':
        _swap_sprite(p, EX + '/pr_comfy_v1.png')
    # Fix #13: nudge blue-shirt churro vendor left away from curved white wall
    elif key == ('nat_crowd_pack2_49_churro_vendor_tan_apron_visored_cap_3q', 1571, 1138):
        p['x'], p['y'] = 1536, 1138
# ---------- FOLLOWUP_13_FIXES_END ----------

# ---------- RENDER ----------
canvas=bg.copy()
for p in sorted(placed,key=lambda p:p['y']):
    s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
    if p['shadow']:
        rx,ry=int(w*0.34)+2,max(3,int(h*0.045))
        sh=np.zeros((H,W),np.float32)
        cv2.ellipse(sh,(p['x']+int(w*0.05),p['y']-1),(rx,ry),0,0,360,0.34,-1,cv2.LINE_AA)
        sh=cv2.GaussianBlur(sh,(0,0),max(1.5,h*0.02))
        canvas=(canvas*(1-sh[:,:,None])).astype(np.uint8)
    cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
    a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)
    reg=canvas[cy0:cy1,cx0:cx1]
    canvas[cy0:cy1,cx0:cx1]=(reg*(1-a[:,:,None])+sub[:,:,:3]*a[:,:,None]).astype(np.uint8)
for m in restore:
    canvas[m>0]=bg[m>0]
# ---------- foreground globe lamp posts (bottom-right & bottom-left) ----------
# Pixel-tight occluder masks traced on tomorrowland_blank_bg_4k.png (globe + blue band +
# collar + pole + base). Any sprite whose feet are above the lamp base bottom stands
# behind the lamp, so the lamp's background pixels are restored on top of it.
LAMP_OCCLUDERS=[  # (mask file, base_y = bottom of the lamp base or palm trunk)
    ('lamp_occ_br.png',2160),
    ('lamp_occ_bl.png',2143),
    ('palm_occ_1.png',1965),
    ('palm_occ_2.png',2000),
]
LAMP_MASKS={fn:cv2.imread(WD+'/'+fn,0) for fn,_ in LAMP_OCCLUDERS}
for fn,lamp_base_y in LAMP_OCCLUDERS:
    lm=LAMP_MASKS[fn]
    if lm is None: raise FileNotFoundError(fn)
    # only sprites standing behind this lamp (foot_y < lamp_base_y) get occluded by it;
    # nothing is drawn after this step, so sprites with foot_y >= lamp_base_y stay in front.
    behind=np.zeros((H,W),bool)
    for p in placed:
        if p['y']<lamp_base_y:
            s_=p['im']; h,w=s_.shape[:2]; x0=max(0,p['x']-w//2); y0=max(0,p['y']-h)
            behind[y0:p['y'],x0:p['x']-w//2+w]=True
    sel=(lm>0)&behind
    canvas[sel]=bg[sel]
# visible boxes
for p in placed:
    s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
    a=s[:,:,3]>40
    for m in restore:
        mm=m[max(0,y0):y0+h, max(0,x0):x0+w]
        a[:mm.shape[0],:mm.shape[1]] &= ~(mm>0)
    for fn,lamp_base_y in LAMP_OCCLUDERS:
        if p['y']<lamp_base_y:
            lm=LAMP_MASKS[fn]
            mm=lm[max(0,y0):y0+h, max(0,x0):x0+w]
            a[:mm.shape[0],:mm.shape[1]] &= ~(mm>0)
    yy,xx=np.nonzero(a)
    if len(xx): p['box']=[int(x0+xx.min()),int(y0+yy.min()),int(x0+xx.max()+1),int(y0+yy.max()+1)]
    else: p['box']=pbox(p)
cv2.imwrite(OUT+'/tomorrowland_sprite_v2_4k.png',canvas)
cv2.imwrite(OUT+'/tomorrowland_v2_full.png',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA))

def norm(b): return [round(b[0]/W,4),round(b[1]/H,4),round(b[2]/W,4),round(b[3]/H,4)]
targets=[]; extra=[]
for p in placed:
    if not p['id']: continue
    cat={'family':'family','item':'bonus_item','cameo':'cameo'}[p['kind']]
    t=dict(id=p['id'],category=cat,name=p['label'],sprite=p['name'],box=p['box'],box_norm=norm(p['box']),foot=[p['x'],p['y']])
    (extra if p['kind']=='cameo' else targets).append(t)
order=['F1','F2','F3','F4','F5','F6','F7','F8','F9','B1','B2','B3','B4','B5','B6a','B6b','B6c']
targets=sorted(targets,key=lambda t:order.index(t['id']))
json.dump(dict(spread='magic-kingdom-tomorrowland',version='sprite-v2',image='tomorrowland_sprite_v2_4k.png',width=W,height=H,
  note='Boxes [x1,y1,x2,y2] in 4K pixels. F9 = Pretzel. E1 = Ffej cameo (Odlaw-style Evil Jeff engineer by the PeopleMover station).',
  targets=targets,extra_targets=extra,counts=dict(Counter(p['kind'] for p in placed)),
  crowd_variety=dict(unique_crowd_pool=len(POOL),unique_crowd_used=len(uses),max_repeats_per_crowd_sprite=max(uses.values()),min_same_sprite_distance_px=MIN_SAME_DIST,
     natural_crowd_placed=nat_placed,natural_with_retro_mixins=mixed_n,mixin_fraction_of_natural=round(mixed_n/max(1,nat_placed),3),repeats_histogram={str(k):v for k,v in Counter(uses.values()).items()}),total_sprites_pasted=len(placed),
  figures=[dict(sprite=p['name'],kind=p['kind'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),open(OUT+'/answer_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets+extra:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.2,(255,0,255),4)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
print('targets',len(targets),'extra',len(extra), dict(Counter(p['kind'] for p in placed)))
for t in targets+extra: print(t['id'],t['box'],t['foot'])

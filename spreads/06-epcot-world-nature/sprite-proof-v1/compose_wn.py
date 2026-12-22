# Epcot World Nature sprite compositor
import cv2, numpy as np, json, glob, os, random, sys
from collections import Counter
from PIL import Image
WD='/workspace/epcotwn'
REPO='/workspace/wb-epcot-wn-work'
TL='/workspace/tl-work/ex'
KIT=REPO+'/kits/epcot-sprite-kit/sprites'
OUT=sys.argv[1] if len(sys.argv)>1 else WD+'/out'
os.makedirs(OUT,exist_ok=True)
SEED=int(sys.argv[2]) if len(sys.argv)>2 else 5
rng=random.Random(SEED)
bg=cv2.imread(WD+'/epcotwn_blank_bg_4k.png'); H,W=bg.shape[:2]
walk=cv2.imread(WD+'/work/walk.png',0)>0

def load(p):
    im=np.array(Image.open(p).convert('RGBA'))[:,:,[2,1,0,3]].copy()
    a=im[:,:,3]; ys,xs=np.nonzero(a>20)
    return im[ys.min():ys.max()+1, xs.min():xs.max()+1].copy()
def adult_h(y):
    return 95.0+0.095*(y-1000)

placed=[]
def put(name, im, x, y, ratio=1.0, flip=False, kind='crowd', tid=None, label=None, hpx=None, shadow=True, layer='ground'):
    th=hpx if hpx else max(12,int(round(adult_h(y)*ratio)))
    sc=th/im.shape[0]
    s=cv2.resize(im,(max(4,int(round(im.shape[1]*sc))),th),interpolation=cv2.INTER_AREA)
    if flip: s=np.ascontiguousarray(s[:,::-1])
    p=dict(name=name,im=s,x=int(x),y=int(y),kind=kind,id=tid,label=label,shadow=shadow,layer=layer)
    placed.append(p); return p
def pbox(p):
    h,w=p['im'].shape[:2]
    return [p['x']-w//2,p['y']-h,p['x']-w//2+w,p['y']]

S=WD+'/spr/'
# ---------- FAMILY ----------
FAM=[
 ('F1','baba',KIT+'/family/baba.png',470,1560,0.97,'Baba'),
 ('F2','mimi',KIT+'/family/mimi.png',1120,1660,0.945,'Mimi (Lori)'),
 ('F3','jeff',KIT+'/family/jeff.png',2700,1840,1.015,'Jeff'),
 ('F4','meagan',KIT+'/family/meagan.png',2810,1820,0.86,'Meagan'),
 ('F5','hannah',KIT+'/family/hannah.png',2940,1860,0.835,'Hannah'),
 ('F6','alex',KIT+'/family/alex.png',2560,1870,0.78,'Alex'),
 ('F7','joey',TL+'/famS_joey_v3.png',640,1830,1.0,'Joey'),
 ('F8','jon',TL+'/famS_jon_v2.png',800,1845,1.0,'Jon'),
 ('F9','pretzel',TL+'/famS_pretzel.png',725,1865,0.35,'Pretzel'),
]
for tid,n,p,x,y,r,l in FAM:
    put(n,load(p),x,y,r,kind='family',tid=tid,label=l)

# ---------- CHARACTERS ----------
put('patrick_warburton_soarin_chief_flight_attendant',load(S+'puddy_00.png'),760,1330,1.03,kind='special',label="Patrick Warburton - Soarin' Chief Flight Attendant")
put('dreamfinder',load(S+'dreamfinder.png'),3140,1790,1.06,kind='special',label='Dreamfinder')
put('figment',load(S+'figment.png'),3060,1935,0.95,kind='special',label='Figment')
# Ffej + OFF console
put('ffej_evil_jeff',load(TL+'/ffej_a.png'),2150,1830,kind='cameo',tid='E1',label='Ffej (Evil Jeff engineer)',hpx=int(adult_h(1830)*1.0))
put('off_control_box',load('/workspace/tl-work/off_box11.png'),2075,1828,kind='prop',hpx=int(adult_h(1828)*0.66))

# ---------- BONUS ITEMS ----------
BON=KIT+'/bonus/'
items=[('B1','donut',"Pretzel's pink donut",(880,1900),0.20),
       ('B2','wand',"Alex's star wand",(2470,1900),0.28),
       ('B3','shoes_mirror','Dance shoes & compact',(350,1500),0.22),
       ('B4','vacuum',"Mimi's mini vacuum",(1210,1600),0.22),
       ('B5','airpods',"Baba's AirPods",(560,1640),0.20),
       ('B6a','pizza','Pizza slice',(1160,1690),0.22),
       ('B6b','pizza','Pizza slice',(3010,1880),0.22),
       ('B6c','pizza','Pizza slice',(3100,1595),0.22)]
for tid,f,label,(x,y),r in items:
    put(f,load(BON+f+'.png'),x,y,r,kind='item',tid=tid,label=label)
exec(open(WD+'/extra_place.py').read()) if os.path.exists(WD+'/extra_place.py') else None

# ---------- CROWD ----------
NAT=KIT+'/crowd/'
CROWD_BAN={'dyn_kid_tumbling_side','elderly_woman_seated_stool_fan','dyn_man_seated_sideways_eating_sandwich',
  'crowd_pack2_56_senior_man_safari_vest_camp_stool_side','dyn_woman_crosslegged_drinking_iced','dyn_woman_tree_yoga_side',
  'crowd_pack2_32_kid_striped_bucket_hat_sitting_popcorn_3q','crowd_new_kid_orange_tee_crosslegged_toy',
  'dyn_teen_boy_walking_left_eating_icecream','crowd_pack2_54_icecream_server_striped_shirt_scoop_side',
  'crowd_new_custodian_white_uniform_sweeping','crowd_new_boy_red_cap_mickey_ice_cream',
  'crowd_pack2_23_teen_boy_red_hoodie_scooter_side','young_man_wheelchair','crowd_pack2_64_guest_wheelchair_tan_jacket_waving_map_3q',
  'crowd_new_mom_denim_stroller','mother_pushing_stroller','crowd_pack2_02_mom_sage_dress_pushing_stroller_side','crowd_pack2_08_dad_mustard_tee_double_stroller_3q_back'}
hr={}
def _walkm(o):
    if isinstance(o,dict):
        if 'path' in o and '/crowd/' in o['path']: hr[os.path.basename(o['path'])[:-4]]=o.get('height_ratio') or 1.0
        for v in o.values(): _walkm(v)
    elif isinstance(o,list):
        for v in o: _walkm(v)
_walkm(json.load(open(REPO+'/kits/epcot-sprite-kit/manifest.json')))
for _b,_r in {'crowd_pack2_25_boy_orange_polo_tying_shoe_crouch_side':0.64,'dyn_man_kneeling_tying_shoe_3q_back':0.68,'crowd_new_man_navy_hoodie_tying_sneaker':0.68,'crowd_pack2_03_dad_denim_adjusting_kid_cap_crouch_side':0.7}.items(): hr[_b]=_r
SPR={}
for f in sorted(glob.glob(NAT+'*.png')):
    b=os.path.basename(f)[:-4]
    if b in CROWD_BAN: continue
    SPR['nat_'+b]=dict(im=load(f),ratio=hr.get(b,1.0),cap=2,base='nat_'+b)
POOL=list(SPR)
print('crowd pool unique',len(POOL))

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
NCROWD=int(os.environ.get('NCROWD','170'))
MIN_SAME_DIST=int(os.environ.get('MSD','900'))
OV=float(os.environ.get('OV','0.22'))
YMIN=int(os.environ.get('YMIN','1120'))
YMAX=int(os.environ.get('YMAX','2010'))
ys,xs=np.nonzero(walk)
uses=Counter(); spots={}; placed_c=0; fails=0
order=[]
while placed_c<NCROWD and fails<6000:
    if not order:
        order=[n for n in POOL if uses[SPR[n]['base']]<SPR[n]['cap']]
        if not order: break
        mn=min(uses[SPR[n]['base']] for n in order); order=[n for n in order if uses[SPR[n]['base']]==mn]; rng.shuffle(order)
    name=order.pop(); Sp=SPR[name]; base=Sp['base']; im=Sp['im']
    ok=False
    for _ in range(150):
        i=rng.randrange(len(ys)); x=int(xs[i]); y=int(ys[i])
        if y<YMIN or y>YMAX: continue
        ratio=Sp['ratio']*rng.uniform(0.94,1.04)
        th=max(12,int(round(adult_h(y)*ratio)))
        sc=th/im.shape[0]
        w=int(im.shape[1]*sc); hh=th
        if not feet_ok(x,y,w*0.30): continue
        if any((px-x)**2+(py-y)**2<MIN_SAME_DIST**2 for px,py in spots.get(base,[])): continue
        box=[x-w//2,y-hh,x-w//2+w,y]
        bad=False
        for q in placed:
            qb=pbox(q)
            if q['layer']!='ground': continue
            if q['kind'] in ('family','item','cameo','prop','special'):
                m=14 if q['kind']!='family' or q['name']!='pretzel' else 4
                if q['name']=='pretzel':
                    # Pretzel must never be hidden: keep crowd fully clear and never in front overlapping
                    if boxes_overlap(box,qb,10): bad=True;break
                elif boxes_overlap(box,qb,m): bad=True;break
            elif q['kind'] in ('rider','balcony'):
                if boxes_overlap(box,qb,6): bad=True;break
            else:
                ix=max(0,min(box[2],qb[2])-max(box[0],qb[0])); iy=max(0,min(box[3],qb[3])-max(box[1],qb[1]))
                if ix*iy>OV*(box[2]-box[0])*(box[3]-box[1]): bad=True;break
        if bad: continue
        p=put(name,im,x,y,ratio=ratio,flip=rng.random()<0.5,kind='crowd',hpx=hh)
        p['base']=base
        uses[base]+=1; spots.setdefault(base,[]).append((x,y)); placed_c+=1
        ok=True; break
    if not ok: fails+=1
print('crowd placed',placed_c,'fails',fails,'unique used',len(uses),'max repeats',max(uses.values()),'hist',Counter(uses.values()))

# ---------- RENDER ----------
restore=[]
if os.path.exists(WD+'/masks_restore.npz'):
    z=np.load(WD+'/masks_restore.npz'); restore=[z[k] for k in z.files]
canvas=bg.copy()
def blend(p):
    global canvas
    s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
    if p['shadow']:
        rx,ry=int(w*0.34)+2,max(3,int(h*0.045))
        sh=np.zeros((H,W),np.float32)
        cv2.ellipse(sh,(p['x']+int(w*0.05),p['y']-1),(rx,ry),0,0,360,0.30,-1,cv2.LINE_AA)
        sh=cv2.GaussianBlur(sh,(0,0),max(1.5,h*0.02))
        canvas=(canvas*(1-sh[:,:,None])).astype(np.uint8)
    cx0,cy0,cx1,cy1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if cx1<=cx0 or cy1<=cy0: return
    sub=s[cy0-y0:cy1-y0,cx0-x0:cx1-x0].astype(np.float32)
    a=cv2.GaussianBlur(sub[:,:,3]/255.,(0,0),0.5)
    reg=canvas[cy0:cy1,cx0:cx1]
    canvas[cy0:cy1,cx0:cx1]=(reg*(1-a[:,:,None])+sub[:,:,:3]*a[:,:,None]).astype(np.uint8)
for layer in ('balcony','boat','ground'):
    for p in sorted([p for p in placed if p['layer']==layer],key=lambda p:p['y']):
        blend(p)
for m in restore:
    canvas[m>0]=bg[m>0]
for p in sorted([p for p in placed if p['layer']=='fg'],key=lambda p:p['x']):
    blend(p)
for p in placed:
    s=p['im']; h,w=s.shape[:2]; x0=p['x']-w//2; y0=p['y']-h
    a=np.zeros((h,w),bool)
    yy0,xx0=max(0,y0),max(0,x0)
    a[yy0-y0:min(H,y0+h)-y0, xx0-x0:min(W,x0+w)-x0]=s[yy0-y0:min(H,y0+h)-y0, xx0-x0:min(W,x0+w)-x0,3]>40
    if p['layer'] in ('balcony','boat'):
        for m in restore:
            mm=m[yy0:min(H,y0+h), xx0:min(W,x0+w)]
            a[yy0-y0:min(H,y0+h)-y0, xx0-x0:min(W,x0+w)-x0] &= ~(mm>0)
    yy,xx=np.nonzero(a)
    if len(xx): p['box']=[int(x0+xx.min()),int(y0+yy.min()),int(x0+xx.max()+1),int(y0+yy.max()+1)]
    else: p['box']=pbox(p)
cv2.imwrite(OUT+'/epcot_world_nature_4k.png',canvas)
cv2.imwrite(OUT+'/epcot_world_nature_preview.png',cv2.resize(canvas,(1920,1080),interpolation=cv2.INTER_AREA))
def norm(b): return [round(b[0]/W,4),round(b[1]/H,4),round(b[2]/W,4),round(b[3]/H,4)]
targets=[]; extra=[]
for p in placed:
    if not p['id']: continue
    cat={'family':'family','item':'bonus_item','cameo':'cameo'}[p['kind']]
    t=dict(id=p['id'],category=cat,name=p['label'],sprite=p['name'],box=p['box'],box_norm=norm(p['box']),foot=[p['x'],p['y']])
    (extra if p['kind']=='cameo' else targets).append(t)
order=['F1','F2','F3','F4','F5','F6','F7','F8','F9','B1','B2','B3','B4','B5','B6a','B6b','B6c']
targets=sorted(targets,key=lambda t:order.index(t['id']))
crowd=[p for p in placed if p['kind']=='crowd']
json.dump(dict(spread='epcot-world-nature',version='sprite-proof-v1',image='epcot_world_nature_4k.png',width=W,height=H,
  note="Boxes [x1,y1,x2,y2] in 4K pixels. F9 = Pretzel. E1 = Ffej cameo with the OFF console. Specials: Figment, the original Dreamfinder, Patrick Warburton (Soarin' Chief Flight Attendant), Living with the Land boat riders.",
  targets=targets,extra_targets=extra,counts=dict(Counter(p['kind'] for p in placed)),
  crowd_variety=dict(unique_crowd_pool=len(POOL),unique_crowd_used=len(uses),max_repeats_per_crowd_sprite=max(uses.values()),min_same_sprite_distance_px=MIN_SAME_DIST,
     repeats_histogram={str(k):v for k,v in Counter(uses.values()).items()}),
  total_sprites_pasted=len(placed),
  figures=[dict(sprite=p['name'],kind=p['kind'],layer=p['layer'],box=p['box'],foot=[p['x'],p['y']]) for p in sorted(placed,key=lambda p:p['y'])]),open(OUT+'/answer_key.json','w'),indent=1)
ks=canvas.copy()
for t in targets+extra:
    b=t['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(255,0,255),4); cv2.putText(ks,t['id'],(b[0]-6,b[1]-14),cv2.FONT_HERSHEY_SIMPLEX,1.2,(255,0,255),4)
for p in placed:
    if p['kind']=='special':
        b=p['box']; cv2.rectangle(ks,(b[0]-6,b[1]-6),(b[2]+6,b[3]+6),(0,255,255),3)
cv2.imwrite(OUT+'/keysheet.jpg',cv2.resize(ks,(1920,1080),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
print('targets',len(targets),'extra',len(extra), dict(Counter(p['kind'] for p in placed)), 'total',len(placed))
for t in targets+extra: print(t['id'],t['box'],t['foot'])

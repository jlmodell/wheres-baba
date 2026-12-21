# Builds pixel-tight oviedo_walk_mask.png (where sprite FEET may stand) and oviedo_occluders.npz
# (foreground silhouettes that hide sprites standing behind them) from the clean 4K Oviedo base.
# Colour classification runs on the DAYTIME clean base so the night grade cannot shift colours.
import cv2, numpy as np, os
WD=os.path.dirname(os.path.abspath(__file__))
bg=cv2.imread(WD+'/oviedo_base_clean_4k.png'); SCENE=cv2.imread(WD+'/oviedo_scene_base_4k.png'); H,W=bg.shape[:2]
assert (W,H)==(3840,2160)
hsv=cv2.cvtColor(cv2.GaussianBlur(bg,(0,0),3),cv2.COLOR_BGR2HSV)
h,s,v=[hsv[...,i].astype(int) for i in range(3)]
def P(pts): return np.array([[int(x),int(y)] for x,y in pts],np.int32)

# brick / tile promenade pavement (warm tan)
pav=((h>=8)&(h<=20)&(s>=55)&(s<=135)&(v>=140)).astype(np.uint8)*255
pav=cv2.morphologyEx(pav,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
# lawn grass (amphitheater lawn only, via polygon below)
grs=((h>=25)&(h<=42)&(s>=60)&(v>=60)&(v<150)).astype(np.uint8)*255
# wooden dock / bridge decking (warm brown planks)
wood=((h>=6)&(h<=20)&(s>=60)&(v>=70)&(v<140)).astype(np.uint8)*255

def poly_mask(polys):
    m=np.zeros((H,W),np.uint8)
    for p in polys: cv2.fillPoly(m,[P(p)],255)
    return m

LAWN=[[(120,1720),(300,1660),(520,1625),(760,1620),(980,1650),(1150,1720),(1240,1820),(1260,1940),(1200,2060),(1060,2130),(900,2160),(300,2160),(140,2100),(60,1980),(50,1860)]]
DOCK=[[(960,1560),(1060,1470),(1200,1360),(1330,1290),(1400,1300),(1500,1340),(1560,1330),(1560,1420),(1440,1450),(1330,1500),(1230,1570),(1130,1660),(1060,1660),(960,1610)]]
BRIDGE=[[(1880,950),(1960,935),(2060,950),(2070,1300),(2090,1470),(1990,1490),(1900,1470),(1880,1300)]]
lawn=poly_mask(LAWN); dock=poly_mask(DOCK); bridge=poly_mask(BRIDGE)
walk0=((pav>0)|(  (lawn>0)&(grs>0) )|((dock>0)&((wood>0)|(pav>0)))|((bridge>0)&((wood>0)|(pav>0)))).astype(np.uint8)*255
walk0=cv2.morphologyEx(walk0,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))

# ---------- strict non-walkable exclusions (4K px, traced on the clean base) ----------
EXC=[
 # sky + upper treeline (whole top band down to the back of the town buildings)
 [(0,0),(3840,0),(3840,420),(0,420)],
 # LEFT town-centre block: buildings + awnings + outdoor cafe seating (front edge of seating ~ y 940-1000)
 [(0,380),(760,380),(760,560),(700,640),(640,720),(640,800),(600,860),(520,905),(420,935),(330,960),(200,985),(90,1000),(0,1010)],
 # cafe seating jutting onto the promenade in front of the left block (tables/umbrellas)
 [(0,860),(330,860),(330,1000),(0,1010)],
 # CENTRE-LEFT brick building + patio seating
 [(1140,330),(1780,330),(1780,560),(1700,600),(1500,640),(1500,720),(1380,760),(1230,760),(1160,700),(1140,600)],
 [(1200,600),(1560,600),(1560,800),(1200,800)],
 # OVIEDO arch + pillars
 [(1760,380),(2150,380),(2150,700),(2060,700),(2060,560),(1870,560),(1870,710),(1760,710)],
 # CENTRE-RIGHT buildings + patio seating
 [(2150,330),(2720,330),(2760,560),(2760,720),(2700,780),(2560,800),(2300,800),(2180,760),(2150,640)],
 # AMPHITHEATER shell + stage + side palms
 [(3080,330),(3700,330),(3720,560),(3660,720),(3560,760),(3200,770),(3100,700),(3060,560)],
 # LEFT cafe awnings/patios reaching the left edge (striped awnings down to y~1130)
 [(0,880),(470,880),(470,1150),(0,1150)],
 # clock tower + kiosk
 [(290,1230),(430,1230),(430,1520),(290,1520)],
 [(370,1290),(490,1290),(490,1420),(370,1420)],
 # bottom-left gazebo/pavilion
 [(0,1430),(330,1430),(330,1760),(0,1760)],
 # PLAYGROUND oval + equipment (incl. blurred cleanup patches)
 [(3040,1330),(3300,1270),(3560,1290),(3760,1360),(3840,1420),(3840,1760),(3700,1830),(3450,1860),(3200,1830),(3060,1740),(3020,1560)],
 # big tree right edge mid
 [(3560,860),(3840,860),(3840,1300),(3640,1300),(3560,1150)],
 # big oak right of amphitheater lawn
 [(3640,560),(3840,560),(3840,900),(3700,900),(3640,760)],
 # amphitheater lawn blankets (picnic blankets on the lawn)
]
BL=[]
exc=poly_mask(EXC)
# lake water + ~35px buffer
water=((h>=85)&(h<=115)&(s>=70)).astype(np.uint8)*255
water=cv2.morphologyEx(water,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(water,8)
wm=np.zeros_like(water)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]>3000 and st[i,cv2.CC_STAT_TOP]>600: wm[lab==i]=255
wm=cv2.morphologyEx(wm,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
# fill interior of lake (boats, fountain) via contours
cnt,_=cv2.findContours(wm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
lake=np.zeros_like(wm); cv2.drawContours(lake,cnt,-1,255,-1)
lake_buf=cv2.dilate(lake,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(71,71)))
cv2.imwrite('/tmp/lake.png',lake_buf)
walk=((walk0>0)&(exc==0)&(lake_buf==0)).astype(np.uint8)*255
cv2.imwrite('/tmp/walk1.png',walk)
vis=bg.copy(); m=walk>0
vis[m]=(vis[m]*0.55+np.array([0,255,0])*0.45).astype(np.uint8)
for x in range(0,3840,200):
    cv2.line(vis,(x,0),(x,2160),(0,0,255),2); cv2.putText(vis,str(x),(x+4,40),0,1.2,(255,255,255),6); cv2.putText(vis,str(x),(x+4,40),0,1.2,(0,0,200),2)
for y in range(0,2160,200):
    cv2.line(vis,(0,y),(3840,y),(0,0,255),2); cv2.putText(vis,str(y),(4,y+36),0,1.2,(255,255,255),6); cv2.putText(vis,str(y),(4,y+36),0,1.2,(0,0,200),2)
# benches, lamp posts, small props: hand-traced boxes (4K)
num_l,lbls,stats,_=cv2.connectedComponentsWithStats(walk,8)
cw=np.zeros_like(walk)
for i in range(1,num_l):
    if stats[i,cv2.CC_STAT_AREA]>=1500: cw[lbls==i]=255
cw=cv2.erode(cw,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
walk=cw
cv2.imwrite(WD+'/oviedo_walk_mask.png',walk)
print('walkable',int((walk>0).sum()), round(100*(walk>0).mean(),1))
vis=SCENE.copy(); m=walk>0
vis[m]=(vis[m]*0.55+np.array([0,255,0])*0.45).astype(np.uint8)
for x in range(0,3840,200):
    cv2.line(vis,(x,0),(x,2160),(0,0,255),2); cv2.putText(vis,str(x),(x+4,40),0,1.2,(255,255,255),6); cv2.putText(vis,str(x),(x+4,40),0,1.2,(0,0,200),2)
for y in range(0,2160,200):
    cv2.line(vis,(0,y),(3840,y),(0,0,255),2); cv2.putText(vis,str(y),(4,y+36),0,1.2,(255,255,255),6); cv2.putText(vis,str(y),(4,y+36),0,1.2,(0,0,200),2)
cv2.imwrite(WD+'/mask_preview.png',cv2.resize(vis,(1920,1080)))

# ---------- PIXEL-TIGHT OCCLUDERS ----------
# (base_y, polygon). A sprite whose feet are behind base_y (feet_y < base_y - 4) is hidden where it overlaps
# the occluder. Occluder pixels = polygon minus walkable pixels, further tightened by colour for trees/lamps.
OCCL=[
 (1010,[(0,380),(760,380),(760,560),(700,640),(640,720),(640,800),(600,860),(520,905),(420,935),(330,960),(200,985),(90,1000),(0,1010)]),
 (1150,[(0,860),(470,880),(470,1150),(0,1150)]),
 (770,[(1140,330),(1780,330),(1780,560),(1700,600),(1560,640),(1560,800),(1200,800),(1160,700),(1140,600)]),
 (715,[(1760,380),(2150,380),(2150,700),(2060,700),(2060,560),(1870,560),(1870,710),(1760,710)]),
 (805,[(2150,330),(2760,330),(2760,560),(2760,720),(2700,780),(2560,800),(2300,800),(2180,760),(2150,640)]),
 (775,[(3060,330),(3720,330),(3720,560),(3660,720),(3560,770),(3200,770),(3100,700),(3060,560)]),
 (1520,[(290,1230),(430,1230),(430,1520),(290,1520)]),   # clock tower
 (1420,[(370,1290),(490,1290),(490,1420),(370,1420)]),
 (1760,[(0,1430),(330,1430),(330,1760),(0,1760)]),       # gazebo
 (1860,[(3040,1330),(3300,1270),(3560,1290),(3760,1360),(3840,1420),(3840,1760),(3700,1830),(3450,1860),(3200,1830),(3060,1740),(3020,1560)]),  # playground
 (1300,[(3560,860),(3840,860),(3840,1300),(3640,1300),(3560,1150)]),
 (900,[(3640,560),(3840,560),(3840,900),(3700,900),(3640,760)]),
 # palm tree in planter, town promenade left of lake
 (1260,[(690,960),(1000,960),(1010,1260),(690,1260)]),
 # planters/bushes along lake north edge
 (900,[(1060,760),(1300,760),(1300,910),(1060,910)]),
 (905,[(1330,780),(1480,780),(1480,905),(1330,905)]),
 (890,[(1560,770),(1700,770),(1700,890),(1560,890)]),
 (860,[(2080,760),(2200,760),(2200,860),(2080,860)]),
 (850,[(2260,740),(2400,740),(2400,850),(2260,850)]),
 (880,[(2450,780),(2600,780),(2600,880),(2450,880)]),
 # palm on lake west shore
 (1300,[(1000,1110),(1160,1110),(1160,1300),(1000,1300)]),
 # palms between lake lobes / south shore
 (1660,[(2090,1400),(2240,1400),(2240,1660),(2090,1660)]),
 (1700,[(2280,1450),(2440,1450),(2440,1700),(2280,1700)]),
 # oak right of bridge
 (1640,[(2980,1260),(3280,1260),(3280,1640),(2980,1640)]),
 # planters lower middle
 (1930,[(1490,1660),(1730,1660),(1730,1930),(1490,1930)]),
 (1900,[(2150,1630),(2380,1630),(2380,1900),(2150,1900)]),
 # bottom trees
 (2160,[(0,1980),(260,1980),(260,2160),(0,2160)]),
 (2160,[(1640,2040),(2040,2040),(2040,2160),(1640,2160)]),
 (2160,[(2700,1990),(3200,1990),(3200,2160),(2700,2160)]),
 (2160,[(3560,1880),(3840,1880),(3840,2160),(3560,2160)]),
 # oak lower-left lawn edge
 (2040,[(1300,1720),(1560,1720),(1560,2040),(1300,2040)]),
 # planter lower left of lawn
 (1990,[(700,1840),(880,1840),(880,1990),(700,1990)]),
 # small planter near clock tower
 (1500,[(440,1340),(600,1340),(600,1500),(440,1500)]),
 # planter left of gazebo
 (1720,[(300,1560),(440,1560),(440,1720),(300,1720)]),
]
labels=np.zeros((H,W),np.uint8); base=[0]
walkd=cv2.dilate(walk,np.ones((3,3),np.uint8))
for idx,(by,poly) in enumerate(OCCL,start=1):
    m=poly_mask([poly]); m[walkd>0]=0
    labels[(m>0)&(labels==0)]=idx; base.append(int(by))
# lamp posts: thin dark verticals standing on walkable surroundings -> occluders with base at their foot
g=cv2.cvtColor(bg,cv2.COLOR_BGR2GRAY)
base=np.array(base,np.int32)
np.savez_compressed(WD+'/oviedo_occluders.npz',labels=labels,base=base)
print('occluders',len(OCCL))
vis=SCENE.copy()
vis[walk>0]=(vis[walk>0]*0.6+np.array([0,255,0])*0.4).astype(np.uint8)
vis[labels>0]=(vis[labels>0]*0.6+np.array([0,0,255])*0.4).astype(np.uint8)
cv2.imwrite(WD+'/occl_preview.png',cv2.resize(vis,(1920,1080)))

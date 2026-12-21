# Animal Kingdom v2 masks: walkable foot area + pixel-tight foreground occluders,
# built directly from the blank 4K base kits/animal-kingdom-sprite-kit/bg/animal_kingdom_blank_bg_4k.png
# and the hand-labelled habitat mask (white = guest walkways/pavement/boardwalks).
import cv2, numpy as np, os
WD=os.path.dirname(os.path.abspath(__file__))
R=os.path.abspath(os.path.join(WD,'..','..','..'))
bg=cv2.imread(R+'/kits/animal-kingdom-sprite-kit/bg/animal_kingdom_blank_bg_4k.png'); H,W=bg.shape[:2]
hb=cv2.imread(R+'/kits/animal-kingdom-sprite-kit/bg/habitat_mask.png')
hsv=cv2.cvtColor(cv2.GaussianBlur(bg,(0,0),3),cv2.COLOR_BGR2HSV)
h,s,v=[hsv[...,i].astype(int) for i in range(3)]
K=lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def poly(lst):
    m=np.zeros((H,W),np.uint8)
    for p in lst: cv2.fillPoly(m,[np.array(p,np.int32)],1)
    return m

white=(hb.min(2)>240).astype(np.uint8)
water=((h>=88)&(h<=112)&(s>=50)&(v>=40)).astype(np.uint8)
water=cv2.morphologyEx(water,cv2.MORPH_OPEN,K(5))
n,lab,st,_=cv2.connectedComponentsWithStats(water,8); wat=np.zeros_like(water)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]>1500: wat[lab==i]=1
water=cv2.morphologyEx(wat,cv2.MORPH_CLOSE,K(9))
green=((h>=24)&(h<=86)&(s>=35)).astype(np.uint8)
green=cv2.morphologyEx(green,cv2.MORPH_OPEN,K(3))

walk=white.copy()
# water buffer: feet stay >= ~9px from any water edge
walk[cv2.dilate(water,K(19))>0]=0
# foliage buffer: feet stay >= ~5px from bushes/planters/jungle
walk[cv2.dilate(green,K(11))>0]=0

EXC=[
 # Asia temple ruins: habitat white wrongly climbs the carved facades/steps
 [(2970,760),(3140,740),(3260,780),(3260,905),(3300,905),(3330,860),(3420,830),(3500,800),(3560,830),(3600,860),
  (3660,880),(3700,950),(3700,1110),(3560,1130),(3440,1060),(3380,1000),(3300,930),(3260,930),(3230,930),(3140,900),(3030,890),(2970,850)],
 # benches (habitat white includes bench seats)
 [(1115,1935),(1235,1935),(1235,2045),(1115,2045)],
 [(1240,1975),(1375,1975),(1375,2085),(1240,2085)],
 [(1435,1970),(1555,1970),(1555,2085),(1435,2085)],
 [(2335,1975),(2485,1975),(2485,2090),(2335,2090)],
 [(2505,1930),(2645,1930),(2645,2050),(2505,2050)],
 # Tree of Life island benches
 [(1475,1105),(1600,1105),(1600,1215),(1475,1215)],
 [(1645,1140),(1750,1140),(1750,1255),(1645,1255)],
]
walk[poly(EXC)>0]=0

# wooden bridge decks (habitat mask labels them brown, but guests walk on them) -- decks traced inside the railings
BRIDGES=[
 # Pandora diagonal bridge (lower left)
 [(1262,1570),(1285,1578),(1310,1598),(1332,1616),(1350,1632),(1344,1654),(1316,1684),(1288,1714),(1262,1744),(1236,1772),(1212,1802),(1190,1830),(1170,1860),(1150,1886),(1132,1906),(1104,1892),(1078,1870),(1056,1850),(1064,1828),(1090,1798),(1116,1768),(1142,1738),(1168,1708),(1194,1678),(1218,1650),(1240,1622),(1254,1598)],
 # left junction: upper-left deck
 [(1000,1092),(1042,1124),(1082,1160),(1112,1194),(1132,1222),(1128,1246),(1102,1256),(1072,1232),(1038,1198),(1004,1164),(1000,1150)],
 # left junction: upper-right deck
 [(1300,1098),(1332,1124),(1316,1148),(1286,1176),(1254,1202),(1222,1228),(1190,1252),(1162,1270),(1138,1262),(1124,1240),(1146,1216),(1178,1190),(1210,1164),(1242,1138),(1272,1114)],
 # left junction: landing
 [(1098,1246),(1140,1250),(1162,1272),(1150,1296),(1110,1300),(1082,1284),(1080,1262)],
 # south arched bridge from the Tree of Life island
 [(2362,1140),(2400,1140),(2440,1144),(2480,1154),(2520,1168),(2560,1186),(2600,1208),(2640,1232),(2678,1258),(2682,1280),(2660,1300),(2624,1288),(2584,1266),(2544,1244),(2500,1224),(2460,1206),(2420,1194),(2382,1186),(2360,1182)],
 # DinoLand diagonal bridge (lower right)
 [(2586,1556),(2622,1586),(2660,1622),(2700,1664),(2740,1706),(2780,1750),(2820,1794),(2860,1836),(2894,1872),(2882,1904),(2850,1904),(2812,1876),(2774,1838),(2736,1800),(2698,1762),(2660,1722),(2622,1682),(2584,1644),(2562,1616),(2562,1584)],
]
BRIDGE_M=poly(BRIDGES)
walk[BRIDGE_M>0]=1
walk=cv2.morphologyEx(walk,cv2.MORPH_OPEN,K(5))
walk=cv2.erode(walk,K(9))   # inward pavement erosion (~4px) so feet/wheels never hang off edges
n,lab,st,_=cv2.connectedComponentsWithStats(walk,8); keep=np.zeros_like(walk)
for i in range(1,n):
    if st[i,cv2.CC_STAT_AREA]>1500: keep[lab==i]=1
walk=keep
cv2.imwrite(WD+'/ak_walk_mask_v2.png',walk*255)

# ---------- occluders ----------
# Foreground objects: everything that is neither walkable pavement nor open water
# (buildings, railings, bridge sides, rocks, jungle, tree trunk, benches, temple...).
fg=((white==0)&(water==0)&(BRIDGE_M==0)).astype(np.uint8)
# Occluders: split the foreground into vertical runs per column; each run gets its own id and its
# bottom y as base. A sprite is hidden by a run only when its feet are BEHIND that run's bottom
# (p['y'] < base - 4). Keeps front railings/benches/buildings separate from background jungle.
runs=np.zeros((H,W),np.int32); basey=np.zeros((H,W),np.int32)
rid=0
for cx in range(W):
    col=fg[:,cx]
    y=0
    while y<H:
        if col[y]:
            y2=y
            while y2+1<H and col[y2+1]: y2+=1
            if y2-y+1>=4:
                rid+=1; runs[y:y2+1,cx]=rid; basey[y:y2+1,cx]=y2
            y=y2+1
        else: y+=1
labels=runs; nid=rid
np.savez_compressed(WD+'/ak_occluders_v2.npz',labels=labels,basey=basey,water=water,green=green)
print('walk %.4f  occluder blobs %d  fg %.3f'%(walk.mean(),nid,fg.mean()))

vis=(bg*0.55).astype(np.uint8)
vis[walk>0]=(vis[walk>0]*0.4+np.array([0,230,0])*0.6).astype(np.uint8)
oc=(fg>0)&(walk==0)
vis[oc]=(vis[oc]*0.65+np.array([0,0,230])*0.35).astype(np.uint8)
edge=cv2.morphologyEx(water,cv2.MORPH_GRADIENT,K(3)); vis[edge>0]=(255,120,0)
cv2.imwrite('/tmp/ak_masks_v2_verify.png',cv2.resize(vis,(1920,1080),interpolation=cv2.INTER_AREA))
for x in range(0,3840,200):
  cv2.line(vis,(x,0),(x,2160),(255,255,255),1); cv2.putText(vis,str(x),(x+3,20),0,0.6,(255,255,255),2)
for y in range(0,2160,100):
  cv2.line(vis,(0,y),(3840,y),(255,255,255),1); cv2.putText(vis,str(y),(3,y+18),0,0.6,(255,255,255),2)
for i,(x,y) in enumerate([(0,0),(1920,0),(0,1080),(1920,1080)]):
  cv2.imwrite(f'/workspace/ak-v2/m{i}.jpg',vis[y:y+1080,x:x+1920],[cv2.IMWRITE_JPEG_QUALITY,85])

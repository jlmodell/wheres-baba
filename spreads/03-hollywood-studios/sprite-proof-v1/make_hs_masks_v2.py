# Walk + occluder masks for the fresh EMPTY Hollywood Studios base hs_blank_bg_v2_4k.png
# (Sorcerer Mickey Hat in the theatre courtyard, Slinky Dog Dash on the Toy Story Land track,
#  vibrant Monsters Inc factory). Starts from the pavement colour filter, removes hand-traced
# structures, the sorcerer hat and the Slinky Dog train.
import cv2, numpy as np, os
WD=os.path.dirname(os.path.abspath(__file__))
R=os.path.abspath(os.path.join(WD,'..','..','..'))
bg=cv2.imread(os.path.join(R,'kits','parks-sprite-kit','bg','hs_blank_bg_v2_4k.png'))
H,W=bg.shape[:2]
hsv=cv2.cvtColor(cv2.GaussianBlur(bg,(0,0),3),cv2.COLOR_BGR2HSV)
h,s,v=[hsv[...,i].astype(int) for i in range(3)]
pav=((h>=8)&(h<=24)&(s>=35)&(s<=125)&(v>=140)).astype(np.uint8)*255
def P3(p): return np.array([[int(x),int(y)] for x,y in p],np.int32)
# exclusions in 4K pixels
EXC=[
 # sorcerer hat: cone + ears + brim + glove base
 [(1922,770),(1840,1000),(1770,1130),(1740,1180),(1662,1120),(1656,1230),(1740,1258),(1748,1280),(1780,1310),(1790,1330),(1800,1380),(1812,1470),(1830,1500),(1850,1525),(2040,1525),(2065,1500),(2075,1470),(2080,1380),(2090,1330),(2110,1300),(2130,1280),(2140,1258),(2200,1230),(2205,1120),(2130,1180),(2100,1130),(2010,1000)],
 # Slinky Dog Dash train + the track it rides on (right side of Toy Story Land)
 [(560,1790),(640,1700),(760,1620),(880,1560),(960,1500),(1060,1470),(1130,1500),(1130,1620),(1060,1720),(960,1810),(860,1900),(800,1990),(760,2040),(560,2040),(540,1900)],
 [(880,1540),(1000,1450),(1110,1420),(1150,1470),(1130,1560),(1000,1620)],
]
exc=np.zeros((H,W),np.uint8)
for p in EXC: cv2.fillPoly(exc,[P3(p)],255)
walk=((pav>0)&(exc==0)).astype(np.uint8)*255
# also reuse the old walk mask's structure exclusions where the layouts match (same composition)
old=cv2.imread(os.path.join(WD,'hs_walk_mask.png'),0)
cv2.imwrite(os.path.join(WD,'dbg_pav.png'),pav)
cv2.imwrite(os.path.join(WD,'dbg_walk_raw.png'),walk)

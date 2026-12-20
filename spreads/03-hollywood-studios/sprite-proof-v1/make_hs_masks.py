# Builds hs_walk_mask.png (where sprite FEET may stand) and hs_occluder_mask.png (building/structure
# pixels that hide sprites standing BEHIND them) for the Hollywood Studios prepopulated 4K background.
import cv2, numpy as np, os, json
WD=os.path.dirname(os.path.abspath(__file__))
R=os.path.abspath(os.path.join(WD,'..','..','..'))
bg=cv2.imread(os.path.join(R,'kits','parks-sprite-kit','bg','hs_blank_bg_4k.png'))
H,W=bg.shape[:2]; S=3
hsv=cv2.cvtColor(cv2.GaussianBlur(bg,(0,0),3),cv2.COLOR_BGR2HSV)
h,s,v=[hsv[...,i].astype(int) for i in range(3)]
pav=((h>=8)&(h<=22)&(s>=40)&(s<=120)&(v>=140)).astype(np.uint8)*255
def poly(lst,val=255,m=None):
    if m is None: m=np.zeros((H,W),np.uint8)
    for p in lst: cv2.fillPoly(m,[np.array([[int(x*S),int(y*S)] for x,y in p],np.int32)],val)
    return m
# hand-traced exclusions (1280x720 coords): structures whose 'pavement-coloured' pixels are roofs/walls/tops,
# plus the sky strip, trees and planters.
EXC=[
 [(0,0),(1280,0),(1280,58),(1180,58),(1100,52),(980,50),(900,50),(800,56),(700,62),(600,62),(500,58),(420,56),(330,50),(0,50)],  # sky + horizon haze
 # Galaxy's Edge rock spires (left)
 [(0,22),(60,22),(75,60),(60,120),(40,150),(20,190),(30,240),(0,260)],
 [(75,22),(150,22),(160,120),(150,200),(120,250),(80,250),(70,180)],
 [(160,22),(250,22),(250,150),(230,240),(180,250),(160,200)],
 [(250,22),(330,22),(330,160),(320,250),(290,270),(260,250),(250,150)],
 [(330,40),(380,40),(385,160),(370,250),(340,250),(330,160)],
 [(0,250),(110,250),(110,360),(0,360)],                                 # rock base / foliage left edge
 # Millennium Falcon hull + mandibles
 [(88,182),(150,168),(230,166),(300,176),(345,200),(350,240),(330,290),(300,320),(250,335),(180,335),(120,320),(95,290),(85,240)],
 [(340,215),(372,222),(372,300),(345,300),(335,260)],
 # domed Galaxy's Edge building
 [(330,80),(360,62),(385,80),(392,150),(385,215),(330,215),(326,150)],
 # Chinese Theatre
 [(424,212),(470,196),(520,190),(560,196),(560,300),(520,330),(470,330),(430,300)],      # left wing
 [(636,190),(690,196),(742,212),(770,240),(770,320),(740,356),(690,356),(640,330)],      # right wing
 [(556,40),(640,40),(650,120),(640,200),(600,214),(556,200),(548,120)],                 # central red roof
 [(470,196),(556,190),(560,250),(470,250)],
 [(636,190),(650,250),(640,250)],
 # theatre front courtyard garden beds
 [(380,262),(424,262),(430,330),(392,356),(380,330)],
 [(770,262),(806,262),(812,340),(780,360),(766,330)],
 # Sunset Blvd guitar + planter
 [(790,70),(800,40),(830,10),(880,4),(905,20),(905,70),(880,100),(940,90),(975,120),(985,170),(960,210),(900,225),(840,215),(800,180),(790,120)],
 [(800,200),(960,200),(975,240),(940,262),(820,262),(795,240)],
 # Tower of Terror
 [(996,44),(1010,30),(1100,28),(1126,50),(1126,300),(1150,330),(1148,470),(1110,520),(1000,520),(986,440),(990,300),(996,120)],
 [(1126,250),(1162,262),(1162,470),(1140,480)],
 [(1100,470),(1210,470),(1240,500),(1210,530),(1120,530)],
 # Toy Story Land blocks + slinky track (approx hull; colour filter handles track)
 [(0,420),(20,400),(50,392),(80,378),(120,372),(200,376),(260,392),(295,420),(300,480),(295,545),(285,585),(260,605),(200,612),(120,610),(60,600),(20,585),(0,575)],
 # Monsters Inc building
 [(905,478),(915,455),(960,440),(1010,432),(1100,436),(1160,430),(1210,440),(1280,455),(1280,720),(905,720)],   # Monsters Inc building only
 # top-right sky / distant haze behind the palms (east of Tower of Terror)
 [(1162,50),(1280,50),(1280,186),(1240,188),(1200,184),(1166,170)],
 # Slinky Dog Dash coaster track + the ground strip right under it (east side)
 [(905,372),(960,392),(1040,404),(1120,408),(1200,398),(1280,378),(1280,414),(1200,432),(1120,440),(1040,438),(960,428),(905,412)],
 [(1205,414),(1280,402),(1280,432),(1205,436)],
 # ground strip BEHIND the Slinky coaster, east of Tower of Terror (sprites there draw over the cars)
 [(1178,196),(1280,190),(1280,372),(1178,392)],
 # sky gap between two Galaxy's Edge rock spires
 [(136,40),(172,40),(172,96),(136,96)],
 # Chinese Theatre side-wing ledge / wall strip (sprites were standing on the ledge)
 [(466,312),(508,312),(510,416),(466,416)],
]
INC_FORCE=[]
exc=poly(EXC)
walk=((pav>0)&(exc==0)).astype(np.uint8)*255
walk=cv2.morphologyEx(walk,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
n,lab,st,_=cv2.connectedComponentsWithStats(walk)
for i in range(1,n):
    if st[i,4]<1200: walk[lab==i]=0
# keep feet away from mask edges a bit (avoid standing half on a kerb/planter edge)
cv2.imwrite(os.path.join(WD,'hs_walk_mask.png'),walk)
# Occluders: structures in front of which nothing can stand 'behind'. Each polygon is tagged with the
# ground-line y (1280 coords) of its base; a sprite whose feet are above that line and whose body overlaps
# the polygon is hidden by it.
OCC=[
 ([(88,182),(150,168),(230,166),(300,176),(345,200),(350,240),(330,290),(300,320),(250,335),(180,335),(120,320),(95,290),(85,240)],336),
 ([(340,215),(372,222),(372,300),(345,300),(335,260)],336),
 ([(996,44),(1010,30),(1100,28),(1126,50),(1126,300),(1150,330),(1148,470),(1110,520),(1000,520),(986,440),(990,300),(996,120)],522),
 ([(1126,250),(1162,262),(1162,470),(1140,480)],522),
 ([(424,212),(470,196),(520,190),(560,196),(560,300),(520,330),(470,330),(430,300)],332),
 ([(636,190),(690,196),(742,212),(770,240),(770,320),(740,356),(690,356),(640,330)],358),
 ([(556,40),(640,40),(650,120),(640,200),(600,214),(556,200),(548,120)],214),
 ([(790,70),(800,40),(830,10),(880,4),(905,20),(905,70),(880,100),(940,90),(975,120),(985,170),(960,210),(900,225),(840,215),(800,180),(790,120)],262),
 ([(905,478),(915,455),(960,440),(1010,432),(1100,436),(1160,430),(1210,440),(1280,455),(1280,720),(905,720)],721),
 ([(0,420),(20,400),(50,392),(80,378),(120,372),(200,376),(260,392),(295,420),(300,480),(295,545),(285,585),(260,605),(200,612),(120,610),(60,600),(20,585),(0,575)],592),
 ([(0,22),(60,22),(75,60),(60,120),(40,150),(20,190),(30,240),(0,260)],300),
 ([(75,22),(150,22),(160,120),(150,200),(120,250),(80,250),(70,180)],300),
 ([(160,22),(250,22),(250,150),(230,240),(180,250),(160,200)],300),
 ([(250,22),(330,22),(330,160),(320,250),(290,270),(260,250),(250,150)],300),
]
occ=np.zeros((H,W),np.uint8)
for k,(pg,base) in enumerate(OCC, start=1):
    cv2.fillPoly(occ,[np.array([[int(x*S),int(y*S)] for x,y in pg],np.int32)],k)
np.savez_compressed(os.path.join(WD,'hs_occluders.npz'),labels=occ,base=np.array([0]+[b*S for _,b in OCC]))
print('occluders',len(OCC))
print('walk frac',round(float((walk>0).mean()),4))

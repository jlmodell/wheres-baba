import cv2,numpy as np
bg=cv2.imread('/home/claude/wheres-baba/kits/epcot-sprite-kit/bg/epcot_blank_bg_4k.png')
hsv=cv2.cvtColor(cv2.GaussianBlur(bg,(0,0),4),cv2.COLOR_BGR2HSV)
m=cv2.inRange(hsv,(11,50,118),(20,110,220))
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(33,33)))
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
# manual exclusions (4K): tan buildings
ex=[[(0,480),(560,500),(640,1060),(0,1080)],            # pyramid
    [(0,1060),(350,1080),(350,1400),(620,1400),(620,1800),(0,1800)],          # morocco gate
    [(3040,1000),(3840,1000),(3840,1500),(3040,1500)],    # italy-ish block
    [(3360,1400),(3840,1400),(3840,2160),(3360,2160)],  # france block
    [(2850,0),(3840,0),(3840,430),(2850,430)],          # top right
    [(0,0),(3840,0),(3840,330),(0,330)],[(0,0),(960,0),(960,530),(0,530)],[(1100,1420),(1280,1420),(1280,1620),(1100,1620)],[(2060,1620),(2260,1620),(2260,1790),(2060,1790)],[(1150,880),(2760,880),(2760,1190),(1150,1190)]]
for p in ex: cv2.fillPoly(m,[np.array(p)],0)
# keep big components only
n,lab,st,_=cv2.connectedComponentsWithStats(m)
for i in range(1,n):
    if st[i,4]<5000: m[lab==i]=0
cv2.imwrite('walk.png',m)
ov=bg.copy(); ov[m>0]=(ov[m>0]*0.5+np.array([0,255,0])*0.5).astype(np.uint8)
cv2.imwrite('walk_ov.jpg',cv2.resize(ov,(1600,900)),[cv2.IMWRITE_JPEG_QUALITY,85]); print((m>0).mean())

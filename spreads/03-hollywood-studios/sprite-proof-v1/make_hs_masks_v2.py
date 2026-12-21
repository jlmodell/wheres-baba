# Builds pixel-tight hs_walk_mask_v2.png (where sprite FEET may stand) and
# hs_occluders_v2.npz (foreground structure silhouettes that occlude sprites behind them)
# directly from kits/parks-sprite-kit/bg/hs_blank_bg_v2_4k.png (3840x2160).
import cv2, numpy as np, os

WD = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(WD, '..', '..', '..'))
bg = cv2.imread(os.path.join(R, 'kits', 'parks-sprite-kit', 'bg', 'hs_blank_bg_v2_4k.png'))
H, W = bg.shape[:2]
assert (W, H) == (3840, 2160), f"Unexpected bg size: {W}x{H}"

# 1. Base pavement color filter on smoothed bg
hsv = cv2.cvtColor(cv2.GaussianBlur(bg, (0, 0), 3), cv2.COLOR_BGR2HSV)
h, s, v = [hsv[..., i].astype(int) for i in range(3)]
# Warm tan/ochre tiled plaza pavement
pav = ((h >= 8) & (h <= 24) & (s >= 35) & (s <= 130) & (v >= 135)).astype(np.uint8) * 255

# Remove dark ink lines/tiny dark specks inside tiled pavement by closing small gaps,
# then eroding slightly so feet stay away from dark edges/curbs.
pav = cv2.morphologyEx(pav, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))

def P(pts):
    return np.array([[int(x), int(y)] for x, y in pts], np.int32)

# 2. Strict non-walkable exclusions (4K pixel coordinates traced directly from hs_blank_bg_v2_4k.png)
EXC = [
    # --- TOP SKY / HORIZON BAND + UPPER TREELINE ---
    [(0,0),(3840,0),(3840,390),(2980,390),(2980,655),(2370,655),(2370,405),(2110,405),(2110,640),(1750,640),(1750,395),(1200,395),(1200,530),(0,530)],

    # --- GALAXY'S EDGE SPIRES, DOME BUILDING & LEFT ROCK WALL/FOLIAGE ---
    [(0,0),(1245,0),(1245,525),(1130,565),(1055,515),(920,515),(600,515),(315,570),(265,750),(315,915),(375,1010),(210,1095),(0,1150)],
    # Small dome/rock planter bulge near (1120, 500)
    [(1070,400),(1265,400),(1265,555),(1070,555)],

    # --- MILLENNIUM FALCON (hull + mandibles) ---
    [(295,630),(385,540),(535,500),(745,495),(930,540),(1070,645),(1125,795),(1090,910),(960,985),(790,985),(630,978),(475,965),(355,885),(295,760)],

    # --- CHINESE THEATRE (pagoda roof, side wings, turrets, walls, front steps, side planters & palms) ---
    [(1235,660),(1315,575),(1475,515),(1645,465),(1745,335),(1825,145),(2025,145),(2105,335),(2205,465),(2385,515),(2545,575),(2660,665),
     (2675,1275),(2610,1385),(2425,1405),(2225,1405),(2180,1270),(1670,1270),(1625,1405),(1425,1405),(1310,1385),(1235,1275)],
    # Flanking palms & planters around Chinese Theatre
    [(1130,1010),(1310,1010),(1310,1555),(1130,1555)],   # left front palm + bush
    [(1500,1000),(1670,1000),(1670,1450),(1500,1450)],   # inner-left palm
    [(2195,1000),(2375,1000),(2375,1450),(2195,1450)],   # inner-right palm
    [(2415,1120),(2690,1120),(2690,1625),(2415,1625)],   # right front palm + planter

    # --- SORCERER MICKEY HAT (cone + ears + glove + red base) ---
    [(1925,725),(1855,895),(1790,1090),(1745,1135),(1665,1115),(1642,1190),(1670,1270),(1745,1290),(1735,1355),(1785,1420),
     (1805,1525),(1855,1578),(2015,1578),(2065,1525),(2080,1420),(2125,1355),(2120,1290),(2188,1270),(2215,1190),(2190,1115),
     (2108,1135),(2065,1090),(2000,895)],

    # --- ROCK 'N' ROLLER COASTER + GIANT RED GUITAR + BASE PLANTER ---
    [(2355,0),(2990,0),(2990,565),(2865,660),(2660,675),(2470,630),(2370,515)],

    # --- HOLLYWOOD TOWER HOTEL (TOWER OF TERROR) + HEDGES + RIGHT-EDGE TREES ---
    [(2955,0),(3840,0),(3840,1055),(3510,1055),(3350,995),(3155,905),(2985,775),(2885,660),(2925,445)],

    # --- DOOR COASTER TRACK, HANGING DOORS & CONCRETE SUPPORT PILLARS ---
    [(2640,930),(2850,1045),(3090,1075),(3430,1035),(3745,965),(3840,965),(3840,1290),(3500,1340),(3115,1340),(2815,1270),(2640,1130)],
    [(2725,1195),(2905,1195),(2905,1535),(2725,1535)],   # left pillar + bush planter
    [(2950,1245),(3120,1245),(3120,1475),(2950,1475)],   # middle pillar

    # --- MONSTERS, INC. FACTORY (PIXEL-TIGHT ANGLED SILHOUETTE) ---
    [(3205,1265),(3840,1265),(3840,2160),(2710,2160),(2720,1925),(2755,1775),(2830,1625),(2945,1495),(3075,1365)],

    # --- TOY STORY LAND BLOCKS + SLINKY DOG DASH COASTER + SLINKY DOG + CRATES ---
    [(0,1320),(210,1240),(310,1175),(515,1145),(635,1075),(710,1145),(750,1255),(855,1285),(905,1455),(1085,1485),
     (1215,1605),(1205,1775),(1105,1945),(1010,2110),(990,2160),(0,2160)],
    # Wooden toy crates / props at bottom-left of center plaza
    [(1075,1990),(1215,1990),(1215,2145),(1075,2145)],

    # --- INDIVIDUAL STANDALONE PALM TREES & BUSHES ---
    [(865,1035),(1015,1035),(1015,1415),(865,1415)],     # palm between Falcon & Toy Story
    [(2365,1755),(2545,1755),(2545,2155),(2365,2155)],   # bottom-right plaza palm
    [(2800,515),(2960,515),(2960,820),(2800,820)],       # palm between RNRC & ToT

    # --- LAMPPOSTS ---
    [(1335,1755),(1465,1755),(1465,2115),(1335,2115)],   # left plaza lamppost
    [(2615,1785),(2725,1785),(2725,2120),(2615,2120)],   # right plaza lamppost

    # --- WOODEN PARK BENCHES (keep sprite feet off bench seats/backs!) ---
    # Galaxy's Edge - Toy Story courtyard benches (3)
    [(30,1215),(170,1215),(170,1325),(30,1325)],
    [(380,1135),(505,1135),(505,1225),(380,1225)],
    [(390,1025),(510,1025),(510,1120),(390,1120)],
    [(555,1005),(680,1005),(680,1100),(555,1100)],
    # Upper-left & behind Chinese Theatre benches
    [(1085,685),(1200,685),(1200,775),(1085,775)],
    [(1185,560),(1290,560),(1290,645),(1185,645)],
    [(1335,495),(1445,495),(1445,575),(1335,575)],
    [(1605,445),(1710,445),(1710,525),(1605,525)],
    [(2155,405),(2255,405),(2255,485),(2155,485)],
    [(2370,550),(2475,550),(2475,635),(2370,635)],
    # Right walkway benches (near ToT)
    [(2745,690),(2865,690),(2865,785),(2745,785)],
    [(2695,805),(2805,805),(2805,895),(2695,895)],
    [(2960,895),(3080,895),(3080,990),(2960,990)],
    # Main front plaza benches
    [(1080,1445),(1205,1445),(1205,1560),(1080,1560)],
    [(1340,1495),(1480,1495),(1480,1605),(1340,1605)],
    [(1570,1500),(1705,1500),(1705,1610),(1570,1610)],
    [(2145,1495),(2280,1495),(2280,1605),(2145,1605)],
    [(1490,1690),(1625,1690),(1625,1795),(1490,1795)],
    [(2190,1695),(2330,1695),(2330,1800),(2190,1800)],
    [(2550,1675),(2685,1675),(2685,1785),(2550,1785)],
    [(1500,1985),(1650,1985),(1650,2100),(1500,2100)],
    [(2200,1990),(2355,1990),(2355,2105),(2200,2105)],
]

exc = np.zeros((H, W), np.uint8)
for poly in EXC:
    cv2.fillPoly(exc, [P(poly)], 255)

walk = ((pav > 0) & (exc == 0)).astype(np.uint8) * 255
# Clean up tiny isolated speckles (< 600 px^2) and erode by 6px so feet stay safely inside pavement
num_l, lbls, stats, _ = cv2.connectedComponentsWithStats(walk, connectivity=8)
clean_walk = np.zeros_like(walk)
for i in range(1, num_l):
    if stats[i, cv2.CC_STAT_AREA] >= 600:
        clean_walk[lbls == i] = 255
clean_walk = cv2.erode(clean_walk, np.ones((9, 9), np.uint8))

cv2.imwrite(os.path.join(WD, 'hs_walk_mask_v2.png'), clean_walk)
print(f'Saved hs_walk_mask_v2.png: walkable pixels = {(clean_walk > 0).sum():,} ({100*(clean_walk>0).mean():.1f}%)')

# 3. PIXEL-TIGHT OCCLUDERS (ZERO rectangular bounding boxes!)
# Each occluder only hides parts of a sprite whose feet are BEHIND its base_y (p['y'] < base_y - 4).
# We refine each polygon by excluding pure-pavement pixels on its outer rim where needed,
# and NEVER include open pavement inside any occluder!
OCCL_DEFS = [
    # 1: Millennium Falcon hull (base y=975)
    (975, [(305,630),(390,545),(535,505),(745,500),(925,545),(1065,645),(1115,795),(1085,905),(960,978),(795,978),(635,972),(475,960),(360,880),(305,760)]),
    # 2: Chinese Theatre pagoda + side wings (base y=1355)
    (1355, [(1245,675),(1320,585),(1475,525),(1645,475),(1745,345),(1830,155),(2020,155),(2100,345),(2200,475),(2380,525),(2540,585),(2650,675),
            (2660,1270),(2590,1360),(2240,1360),(2190,1240),(1660,1240),(1610,1360),(1315,1360),(1245,1270)]),
    # 3: Sorcerer Mickey Hat (base y=1565)
    (1565, [(1925,735),(1860,900),(1795,1095),(1750,1140),(1670,1120),(1650,1190),(1675,1265),(1750,1285),(1740,1345),(1790,1410),
            (1810,1515),(1860,1565),(2005,1565),(2055,1515),(2070,1410),(2115,1345),(2110,1285),(2180,1265),(2205,1190),(2185,1120),
            (2105,1140),(2060,1095),(1995,900)]),
    # 4: Rock 'n' Roller Coaster + giant guitar (base y=655)
    (655, [(2370,15),(2975,15),(2975,550),(2850,645),(2660,660),(2480,620),(2385,510)]),
    # 5: Tower of Terror (base y=940)
    (940, [(2970,15),(3620,15),(3620,960),(3360,960),(3160,895),(2995,770),(2940,520)]),
    # 6: Door Coaster elevated track & doors (base y=1440 for pillars/track)
    (1440, [(2650,940),(2850,1050),(3090,1080),(3430,1040),(3745,975),(3840,975),(3840,1275),(3500,1325),(3115,1325),(2815,1260),(2650,1120)]),
    # 7: Monsters, Inc. Factory — PIXEL-TIGHT ANGLED FACADE (base y=2160)
    (2160, [(3210,1270),(3840,1270),(3840,2160),(2715,2160),(2725,1930),(2760,1780),(2835,1630),(2950,1500),(3080,1370)]),
    # 8: Toy Story Land blocks & Slinky Dog Dash (base y=2150)
    (2150, [(0,1330),(210,1245),(310,1180),(515,1150),(635,1080),(710,1150),(750,1260),(855,1290),(905,1460),(1085,1490),
            (1210,1605),(1200,1770),(1100,1940),(1005,2105),(985,2160),(0,2160)]),
    # 9: Standalone palm tree in bottom-right plaza (trunk + canopy, base y=2120)
    (2120, [(2420,1850),(2485,1850),(2485,2120),(2420,2120)]),
]

labels = np.zeros((H, W), np.uint8)
base = [0]
for idx, (by, poly) in enumerate(OCCL_DEFS, start=1):
    m = np.zeros((H, W), np.uint8)
    cv2.fillPoly(m, [P(poly)], 255)
    # Never let an occluder overwrite walkable pixels!
    m[clean_walk > 0] = 0
    labels[m > 0] = idx
    base.append(int(by))
base = np.array(base, np.int32)

np.savez_compressed(os.path.join(WD, 'hs_occluders_v2.npz'), labels=labels, base=base)
print(f'Saved hs_occluders_v2.npz with {len(OCCL_DEFS)} tight occluders')

# Visual verification overlay: green = walkable, red = occluders
vis = bg.copy()
green = np.zeros_like(vis); green[:, :, 1] = 255
red = np.zeros_like(vis); red[:, :, 2] = 255
wm = (clean_walk > 0)[:, :, None]
om = (labels > 0)[:, :, None]
vis = np.where(wm, (vis * 0.65 + green * 0.35).astype(np.uint8), vis)
vis = np.where(om, (vis * 0.72 + red * 0.28).astype(np.uint8), vis)
cv2.imwrite('/tmp/hs_masks_v2_verify.png', cv2.resize(vis, (1920, 1080), interpolation=cv2.INTER_AREA))

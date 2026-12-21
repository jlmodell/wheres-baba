import cv2, numpy as np, os

_R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
_WD = os.path.dirname(os.path.abspath(__file__))
bg = cv2.imread(os.path.join(_R, 'kits', 'parks-sprite-kit', 'bg', 'mk_blank_bg_v2_4k.png'))
assert bg is not None, "mk_blank_bg_v2_4k.png not found"
H, W = bg.shape[:2]
hsv = cv2.cvtColor(cv2.GaussianBlur(bg, (0, 0), 3), cv2.COLOR_BGR2HSV)
h, s, v = [hsv[..., i].astype(int) for i in range(3)]

# Warm tan/beige cobblestone & brick pavement
pavement = ((h >= 7) & (h <= 25) & (s >= 32) & (s <= 135) & (v >= 110)).astype(np.uint8) * 255
# Stone bridges & wooden boardwalks (slightly warmer/grayer or darker wood)
bridge_col = ((h >= 5) & (h <= 30) & (s >= 12) & (s <= 155) & (v >= 55)).astype(np.uint8) * 255
# Water (blue moat & river)
waterc = ((h >= 84) & (h <= 118) & (s >= 45) & (v >= 45)).astype(np.uint8) * 255
# Green bushes / shrubs / foliage (exclude with buffer so feet/strollers never sit on bushes)
bushc = ((h >= 35) & (h <= 88) & (s >= 42) & (v <= 185)).astype(np.uint8) * 255

S = 3
def poly(lst):
    m = np.zeros((H, W), np.uint8)
    for p in lst:
        cv2.fillPoly(m, [np.array([[int(x * S), int(y * S)] for x, y in p], np.int32)], 255)
    return m

# Inclusion polygons in 1280x720 coords (multiplied by S=3)
INC = [
    # 1. Villains Land entrance plaza & steps (under VILLAINS LAND archway)
    [(158, 198), (222, 198), (235, 250), (175, 255)],
    # 2. West Frontierland / Liberty Square wide brick walkway (left of moat, up to carousel)
    [(350, 410), (370, 320), (380, 260), (410, 210), (455, 185), (538, 182), (545, 215),
     (500, 225), (455, 240), (425, 275), (410, 320), (425, 365), (465, 395), (430, 430), (365, 425)],
    # 3. Carousel front & west Fantasyland path
    [(420, 175), (542, 175), (545, 210), (420, 210)],
    # 4. East Fantasyland path (strictly east of castle x >= 752, staying well north of the NE moat bushes & wall!)
    [(752, 178), (855, 192), (935, 215), (960, 255), (925, 272), (860, 236), (762, 220)],
    # 5. Castle front entrance courtyard & straight bridge to hub
    [(616, 298), (666, 298), (670, 360), (612, 360)],
    # 6. Central Hub Plaza (wide circle around fountain & benches)
    [(425, 365), (505, 355), (600, 352), (700, 352), (785, 360), (855, 378),
     (890, 415), (875, 460), (805, 488), (720, 500), (560, 500), (485, 480), (430, 445), (415, 405)],
    # 7. BIG OPEN BRICK PLAZA ON THE RIGHT (Tomorrowland -> Tudor tavern -> Hub -> Main St East)
    [(835, 218), (940, 228), (1015, 265), (1010, 315), (960, 345), (945, 405),
     (995, 440), (1070, 475), (1045, 515), (965, 485), (885, 455), (835, 420), (860, 360), (885, 305), (850, 265)],
    # 8. Main Street center plaza (north of MAIN STREET train station)
    [(530, 475), (750, 475), (765, 545), (745, 595), (535, 595), (515, 545)],
    # 9. Left Main Street & DOLE WHIP Shack front plaza (Adventureland)
    [(215, 635), (270, 595), (335, 575), (430, 595), (535, 580), (545, 685),
     (445, 695), (345, 695), (245, 685), (205, 665)],
    # 10. Right Main Street & lower-right promenade (east of train station, south of yellow building, up between shops)
    [(740, 575), (830, 585), (900, 615), (985, 560), (1045, 485), (1105, 525),
     (1175, 585), (1255, 635), (1265, 688), (1120, 690), (960, 685), (820, 675), (740, 665)],
    # 11. Path behind yellow Main Street building connecting right plaza to right Main St
    [(920, 420), (1010, 445), (1085, 505), (1040, 545), (960, 515), (900, 465)],
]

# Tightened bridge deck polygons (ONLY the walkable center plank/stone footpath, strictly inside railings & above arch walls!)
BRIDGES = [
    # Upper wooden boardwalk bridge (Villains Land / Big Thunder -> Frontierland)
    [(212, 265), (222, 260), (350, 315), (342, 325)],
    # Lower wooden boardwalk bridge (Riverboat pier -> Adventureland / Main St West)
    [(202, 400), (212, 392), (300, 433), (292, 443)],
    # Left arched stone bridge over moat (strictly top walkway deck, above front stone arch wall!)
    [(480, 355), (514, 335), (560, 325), (610, 327), (612, 336), (562, 334), (518, 343), (488, 362)],
    # Right arched stone bridge over moat (strictly top walkway deck, stopping before eastern bush bank!)
    [(668, 327), (722, 325), (766, 335), (792, 350), (784, 359), (760, 344), (720, 334), (668, 336)],
]

# Exclusion polygons (buildings, roofs, awnings, castle, fountain, benches, trees, moat walls & bush rims)
EXC = [
    # Cinderella Castle full footprint (extra generous so ZERO sprites stand on walls/turrets/spires!)
    [(538, 0), (760, 0), (760, 305), (674, 305), (670, 294), (612, 294), (608, 305), (538, 305)],
    # NE curved moat stone wall & bushes (Jeff's screenshot area!)
    [(760, 224), (835, 232), (885, 255), (922, 302), (898, 330), (842, 295), (775, 265)],
    # Carousel
    [(405, 110), (528, 110), (528, 182), (405, 182)],
    # Main Street front train station (bottom center)
    [(520, 565), (760, 565), (760, 720), (520, 720)],
    # Train station two pointed roof spires
    [(548, 525), (582, 525), (585, 575), (545, 575)],
    [(696, 525), (730, 525), (733, 575), (693, 575)],
    # Left Victorian Main Street building + striped awning
    [(270, 415), (435, 415), (520, 460), (520, 555), (445, 595), (340, 575), (270, 540)],
    # Dole Whip Shack & Adventureland thatched huts
    [(0, 470), (265, 470), (335, 545), (330, 625), (225, 675), (0, 720)],
    # Yellow Victorian Main Street building (right of hub) + striped awnings
    [(755, 425), (895, 415), (985, 475), (985, 575), (885, 615), (795, 585), (755, 520)],
    # Tudor tavern building (mid-right)
    [(945, 285), (1095, 285), (1125, 365), (1085, 430), (960, 405), (945, 345)],
    # Far-right Main Street Victorian shops + striped awnings
    [(1050, 355), (1280, 355), (1280, 645), (1185, 585), (1095, 505), (1045, 445)],
    # Tomorrowland Space Mountain & Rocket
    [(955, 130), (1280, 130), (1280, 355), (1020, 315), (955, 235)],
    # Palm tree in right plaza
    [(882, 370), (922, 370), (922, 425), (882, 425)],
    # Bottom palm tree & bushes left of train station
    [(340, 605), (420, 605), (420, 720), (340, 720)],
    # Bottom foliage & tracks
    [(0, 692), (1280, 692), (1280, 720), (0, 720)],
    [(960, 655), (1140, 655), (1140, 720), (960, 720)],
    # Hub 4 wooden benches
    [(552, 415), (582, 415), (588, 438), (558, 438)],
    [(592, 440), (624, 440), (626, 462), (594, 462)],
    [(652, 440), (684, 440), (686, 462), (654, 462)],
    [(696, 415), (726, 415), (732, 438), (702, 438)],
    # Lamp posts in hub
    [(548, 462), (566, 462), (566, 512), (548, 512)],
    [(712, 462), (730, 462), (730, 512), (712, 512)],
]

inc_m = poly(INC)
br_m = poly(BRIDGES)
exc_m = poly(EXC)

# Water mask (river + moat, excluding bridges & boat)
WAT = [
    [(0, 140), (390, 140), (390, 520), (0, 520)],
    [(420, 235), (865, 235), (865, 395), (420, 395)],
]
wm = ((poly(WAT) > 0) & (waterc > 0) & (br_m == 0)).astype(np.uint8) * 255
wm = cv2.morphologyEx(wm, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
cv2.imwrite(os.path.join(_WD, 'mk_water_mask.png'), wm)

# Generous buffers around water (covers stone moat walls & wrought-iron railings!) and bushes
water_buf = cv2.dilate(wm, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (75, 75)))  # ~37px radius around moat/river
bush_buf = cv2.dilate(bushc, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))  # ~8px radius around true green bushes

# Non-bridge pavement: strictly inside INC, outside EXC, outside water_buf & bush_buf, AND eroded inward 10px
walk_pave = ((inc_m > 0) & (exc_m == 0) & (pavement > 0) & (water_buf == 0) & (bush_buf == 0)).astype(np.uint8) * 255
walk_pave = cv2.morphologyEx(walk_pave, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
walk_pave = cv2.erode(walk_pave, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))  # 4px inward safety margin (plus full foot-width check in compositor)

# Bridge walkways: strictly inside tightened BRIDGES deck polygons, outside bushes & water, slightly eroded
bush_buf_sm = cv2.dilate(bushc, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
walk_br = ((br_m > 0) & (exc_m == 0) & (bridge_col > 0) & (waterc == 0) & (bush_buf_sm == 0)).astype(np.uint8) * 255
walk_br = cv2.morphologyEx(walk_br, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
walk_br = cv2.erode(walk_br, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))

walk = cv2.bitwise_or(walk_pave, walk_br)
# Central hub fountain exclusion ellipse (slightly more generous)
cv2.ellipse(walk, (640 * S, 408 * S), (46 * S, 27 * S), 0, 0, 360, 0, -1)

# Drop tiny noise specks (< 1200 px)
n, lab, st, _ = cv2.connectedComponentsWithStats(walk)
for i in range(1, n):
    if st[i, 4] < 1200:
        walk[lab == i] = 0

cv2.imwrite(os.path.join(_WD, 'mk_walk_mask.png'), walk)

# Cinderella Castle foreground occluder mask (pixel-accurate spires + towers + stone walls)
castle_roi = poly([
    [(538, 175), (558, 155), (585, 140), (610, 95), (635, 70), (660, 5), (678, 5),
     (695, 75), (725, 130), (755, 175), (758, 298), (538, 298)]
])
sky = ((v > 185) & ((s < 45) | ((h >= 88) & (h <= 115) & (s < 115))))
trees = ((h >= 28) & (h <= 82) & (s >= 40))
castle_occ = ((castle_roi > 0) & (~sky) & (~trees)).astype(np.uint8) * 255
castle_occ = cv2.morphologyEx(castle_occ, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
castle_occ = cv2.morphologyEx(castle_occ, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
cv2.imwrite(os.path.join(_WD, 'mk_castle_occluder.png'), castle_occ)

# Visual QA overlay at 1280x720
vis = cv2.resize(bg, (1280, 720), interpolation=cv2.INTER_AREA).astype(np.float32)
w1280 = cv2.resize(walk, (1280, 720), interpolation=cv2.INTER_NEAREST) > 0
wt1280 = cv2.resize(wm, (1280, 720), interpolation=cv2.INTER_NEAREST) > 0
c1280 = cv2.resize(castle_occ, (1280, 720), interpolation=cv2.INTER_NEAREST) > 0
vis[w1280] = vis[w1280] * 0.55 + np.array([0, 220, 0]) * 0.45
vis[wt1280] = vis[wt1280] * 0.60 + np.array([255, 200, 0]) * 0.40
vis[c1280] = vis[c1280] * 0.50 + np.array([255, 0, 255]) * 0.50
cv2.imwrite('/tmp/mk_v2_masks_qa.png', vis.astype(np.uint8))

print('walk', round(float((walk > 0).mean()), 4), 'water', round(float((wm > 0).mean()), 4), 'castle_occ', round(float((castle_occ > 0).mean()), 4))

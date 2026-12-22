import cv2, numpy as np, json, glob, os, random, sys
from collections import Counter

WD = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(WD, '..', '..', '..')) + '/'
KIT = R + 'kits/epcot-sprite-kit/'
PKIT = R + 'kits/parks-sprite-kit/'
BG = PKIT + 'bg/mk_blank_bg_v2_4k.png'
OUT = sys.argv[1] if len(sys.argv) > 1 else WD
os.makedirs(OUT, exist_ok=True)
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 42
rng = random.Random(SEED)
nrng = np.random.default_rng(SEED)

bg = cv2.imread(BG)
assert bg is not None, f"Missing background: {BG}"
H, W = bg.shape[:2]
walk = cv2.imread(WD + '/mk_walk_mask.png', 0) > 0
water = cv2.imread(WD + '/mk_water_mask.png', 0) > 0
castle_occ = cv2.imread(WD + '/mk_castle_occluder.png', 0) > 0
man = {os.path.basename(s['path']): s for s in json.load(open(KIT + 'manifest.json'))['sprites']}

def load(p):
    im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    assert im is not None, f"Missing sprite: {p}"
    if im.shape[2] == 3:
        im = np.dstack([im, np.full(im.shape[:2], 255, np.uint8)])
    im[:, :, 3] = cv2.erode(im[:, :, 3], np.ones((3, 3), np.uint8))
    a = im[:, :, 3]
    ys, xs = np.nonzero(a > 20)
    return im[ys.min():ys.max() + 1, xs.min():xs.max() + 1].copy()

def natural_tint(im, v_scale=1.0, sat_scale=1.0):
    # Strictly natural watercolor variation ONLY: NO hue rotation (eliminates neon-green/purple spam!)
    if abs(v_scale - 1.0) < 1e-3 and abs(sat_scale - 1.0) < 1e-3:
        return im
    hsv = cv2.cvtColor(im[:, :, :3], cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * sat_scale, 0, 255)
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * v_scale, 0, 255)
    out = im.copy()
    out[:, :, :3] = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    return out

def adult_h(y):
    return 68.0 + 0.0601 * y

def P(x, y):
    return int(round(x * 3)), int(round(y * 3))

placed = []
def put(name, im, x, y, ratio, flip=False, kind='crowd', tid=None, label=None, hpx=None):
    th = hpx if hpx else max(12, int(round(adult_h(y) * ratio)))
    sc = th / im.shape[0]
    s = cv2.resize(im, (max(4, int(round(im.shape[1] * sc))), th), interpolation=cv2.INTER_AREA)
    if flip:
        s = np.ascontiguousarray(s[:, ::-1])
    p = dict(name=name, im=s, x=int(x), y=int(y), kind=kind, id=tid, label=label)
    placed.append(p)
    return p

def draw_sprite(canvas, p):
    s = p['im']
    h, w = s.shape[:2]
    x0 = p['x'] - w // 2
    y0 = p['y'] - h
    if p['kind'] != 'float':
        if p['kind'] == 'item':
            rx, ry = max(4, int(w * 0.42) + 1), max(2, int(h * 0.14))
            opac = 0.32
        else:
            rx, ry = int(w * 0.34) + 2, max(3, int(h * 0.05))
            opac = 0.38
        X0, X1 = max(0, p['x'] - rx * 2), min(W, p['x'] + rx * 2)
        Y0, Y1 = max(0, p['y'] - ry * 4), min(H, p['y'] + ry * 4)
        if X1 > X0 and Y1 > Y0:
            roi = np.zeros((Y1 - Y0, X1 - X0), np.float32)
            cv2.ellipse(roi, (p['x'] - X0 + int(w * 0.05), p['y'] - Y0 - 1), (rx, ry), 0, 0, 360, opac, -1, cv2.LINE_AA)
            roi = cv2.GaussianBlur(roi, (0, 0), max(1.2, h * 0.02))
            canvas[Y0:Y1, X0:X1] = (canvas[Y0:Y1, X0:X1] * (1 - roi[:, :, None])).astype(np.uint8)
    cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if cx1 <= cx0 or cy1 <= cy0:
        p['box'] = [int(cx0), int(cy0), int(cx1), int(cy1)]
        return
    sub = s[cy0 - y0:cy1 - y0, cx0 - x0:cx1 - x0].astype(np.float32)
    rgb = sub[:, :, :3]
    g = rgb.mean(axis=2, keepdims=True)
    rgb = g + (rgb - g) * 0.92
    rgb = rgb * np.array([0.95, 0.98, 1.0], np.float32)
    a = cv2.GaussianBlur(sub[:, :, 3] / 255., (0, 0), 0.5)[:, :, None]
    canvas[cy0:cy1, cx0:cx1] = (canvas[cy0:cy1, cx0:cx1] * (1 - a) + rgb * a).astype(np.uint8)
    p['box'] = [int(cx0), int(cy0), int(cx1), int(cy1)]

def render(canvas):
    # Physically accurate 3D occlusion:
    # 1) Render all sprites behind the castle base (foot_y < 304*3)
    # 2) Re-composite the pixel-exact Cinderella Castle spires/towers/walls occluder on top
    # 3) Render all foreground sprites (foot_y >= 304*3)
    CASTLE_Y_SPLIT = 304 * 3
    back = sorted([p for p in placed if p['y'] < CASTLE_Y_SPLIT], key=lambda p: p['y'])
    front = sorted([p for p in placed if p['y'] >= CASTLE_Y_SPLIT], key=lambda p: p['y'])
    for p in back:
        draw_sprite(canvas, p)
    # Soft-feathered castle foreground occluder pass
    occ_f = cv2.GaussianBlur(castle_occ.astype(np.float32), (3, 3), 0.6)[:, :, None]
    canvas[:] = (canvas.astype(np.float32) * (1.0 - occ_f) + bg.astype(np.float32) * occ_f).astype(np.uint8)
    for p in front:
        draw_sprite(canvas, p)

occupied = []
def free(x, y, r, extra=0):
    for (ox, oy, orr) in occupied:
        if (ox - x) ** 2 + ((oy - y) * 1.5) ** 2 < (r + orr + extra) ** 2:
            return False
    return True

def on_walk(x, y):
    return 0 <= x < W and 0 <= y < H and walk[y, x]

warn = []
def snapw(x, y, name):
    if on_walk(x, y):
        return x, y
    ys, xs = np.nonzero(walk[::2, ::2])
    d = (xs * 2 - x) ** 2 + (ys * 2 - y) ** 2
    i = int(d.argmin())
    nx, ny = int(xs[i] * 2), int(ys[i] * 2)
    warn.append(('snap', name, (x // 3, y // 3), '->', (nx // 3, ny // 3), int(d[i] ** 0.5)))
    return nx, ny

# 1) All 10 Disney Villains gathered around Villains Land & nearby paths (+ Gaston by Tudor tavern!)
VILLAINS = [
    ('villain_maleficent_staff', (194, 224), 1.12),
    ('villain_hades_flaming_hair', (214, 244), 1.12),
    ('villain_ursula_tentacles', (256, 278), 1.10),
    ('villain_jafar_cobra_staff', (290, 290), 1.12),
    ('villain_evil_queen_apple', (334, 312), 1.05),
    ('villain_captain_hook', (382, 304), 1.08),
    ('villain_dr_facilier', (400, 256), 1.10),
    ('villain_cruella_de_vil', (392, 355), 1.05),
    ('villain_scar_lion', (460, 360), 0.88),
    ('villain_gaston_flexing', (930, 386), 1.10),
]
villain_records = []
for vname, (vx, vy), vr in VILLAINS:
    x, y = snapw(*P(vx, vy), vname)
    vim = load(PKIT + f'sprites/villains/{vname}.png')
    p = put(vname, vim, x, y, vr, kind='villain')
    occupied.append((x, y, adult_h(y) * 0.34))
    villain_records.append(p)

# 2) All 9 Family Members (Targets F1-F8; Baba in his custom gold-on-black 'BABA WANTS A DOLE WHIP' tee near Dole Whip Shack!)
BABA = PKIT + 'sprites/family/baba_dole_whip.png'
if not os.path.exists(BABA):
    BABA = WD + '/baba_dole_whip_sprite.png'

FAM = [
    ('F1', 'baba', 'Baba (Dole Whip shirt)', (342, 638)),
    ('F2', 'mimi', 'Mimi', (440, 224)),
    ('F3', 'jeff', 'Jeff', (682, 468)),
    ('F4', 'meagan', 'Meagan', (902, 286)),
    ('F5', 'hannah', 'Hannah', (496, 196)),
    ('F6', 'alex', 'Alex', (1088, 646)),
    ('F7', 'joey', 'Joey', (466, 632)),
    ('F8', 'jon', 'Jon', (592, 522)),
]
for tid, f, label, (fx, fy) in FAM:
    x, y = snapw(*P(fx, fy), f)
    im = load(BABA if f == 'baba' else KIT + f'sprites/family/{f}.png')
    put(f, im, x, y, man[f + '.png']['height_ratio'], kind='family', tid=tid, label=label)
    occupied.append((x, y, adult_h(y) * 0.44))
    if f == 'joey':
        pim = load(KIT + 'sprites/family/pretzel.png')
        px, py = snapw(x + int(adult_h(y) * 0.68), y + 6, 'pretzel')
        put('pretzel', pim, px, py, 0.42, kind='family', tid='F9', label='Pretzel')
        occupied.append((px, py, adult_h(y) * 0.30))

# 3) All 8 Bonus Items (Targets B1-B5 + 3 Pizza Slices B6a-c)
ITEMS = [
    ('B1', 'donut', "Pretzel's bitten donut toy", (264, 654), 0.22),
    ('B2', 'wand', "Alex's star wand", (1214, 668), 0.30),
    ('B3', 'shoes_mirror', "Hannah's dance shoes and mirror", (462, 206), 0.20),
    ('B4', 'vacuum', "Mimi's mini table vacuum", (885, 224), 0.22),
    ('B5', 'airpods', "Baba's AirPods case", (762, 466), 0.17),
    ('B6a', 'pizza', 'Pizza slice', (405, 396), 0.24),
    ('B6b', 'pizza', 'Pizza slice', (950, 326), 0.24),
    ('B6c', 'pizza', 'Pizza slice', (912, 634), 0.24),
]
for tid, f, label, (ix, iy), r in ITEMS:
    x, y = snapw(*P(ix, iy), tid)
    put(f, load(KIT + f'sprites/bonus/{f}.png'), x, y, r, kind='item', tid=tid, label=label)
    occupied.append((x, y, 40))

# 4) Themed Crossover Crews, Cameos, & Whimsical Characters (zero overlap with castle!)
FIXED = [
    # DuckTales + Darkwing Duck (Frontierland)
    ('duck_pilot_aviator_scarf', (385, 328)), ('duck_girl_red_hair_green_sweater', (412, 342)),
    ('duck_wealthy_tophat_cane', (368, 376)), ('duck_nephew_red_cap', (386, 386)),
    ('duck_nephew_blue_cap', (402, 372)), ('duck_nephew_green_cap', (420, 382)),
    ('duck_superhero_purple_cape_hat', (362, 410)),
    # TMNT near pizza B6a (Frontierland south)
    ('ninja_turtle_orange_pizza', (422, 406)), ('ninja_turtle_blue_katana', (438, 394)),
    ('ninja_turtle_red_sai', (448, 418)), ('ninja_turtle_purple_bo_staff', (468, 406)),
    # Avengers-style heroes (Tomorrowland & big right plaza)
    ('hero_red_gold_armor_iced_coffee', (932, 258)), ('hero_star_shield_map', (968, 272)),
    ('thunder_god_winged_helmet_pretzel', (918, 296)), ('green_hero_tiny_ice_cream', (948, 306)),
    ('masked_acrobat_hero_pointing', (982, 292)), ('archer_purple_bow_quiver', (885, 252)),
    # Gargoyles (East Fantasyland, strictly east of castle x >= 780)
    ('gargoyle_purple_leader', (815, 212)), ('gargoyle_green_teal', (784, 216)), ('gargoyle_red_spiky_hair', (848, 222)),
    # Medics (Hub)
    ('medic_stethoscope_kit', (616, 476)), ('medic_puzzled_map', (646, 482)),
    # Originals & fun classics
    ('knight_ice_cream', (524, 198)), ('pirate_captain_treasure_map', (282, 616)),
    ('detective_magnifying_glass', (822, 456)), ('deep_sea_diver_brass_helmet', (252, 424)),
    ('caveman_smartphone_selfie', (422, 272)), ('conductor_tuxedo_baton', (692, 540)),
    ('tourist_penguin_hawaiian_shirt', (512, 418)), ('aerobics_instructor_80s_boombox', (1012, 476)),
    ('roman_centurion_churro', (862, 396)), ('walt_frozen_head', (846, 612)),
    # Waldo crew cameos (all cleanly clear of castle & Baba!)
    ('cameo_waldo', (518, 186)), ('cameo_wenda', (966, 446)), ('cameo_odlaw', (414, 240)),
    ('cameo_wizard_whitebeard', (776, 198)), ('cameo_woof_dog', (1202, 650)),
    # Whimsical crowd flavour (including bridges & right brick plaza!)
    ('balloon_vendor', (642, 534)), ('gold_living_statue', (534, 446)), ('jester_red_blue', (496, 392)),
    ('robot_tour_guide', (1024, 498)), ('astronaut_helmet_under_arm', (906, 344)),
    ('chef_pastry_tray', (1070, 560)), ('dyn_mime_3q_back_invisible_wall', (1132, 612)),
    ('dyn_kimono_woman_parasol_back_3q', (798, 232)), ('dyn_mariachi_3q_back_guitar', (244, 636)),
    ('dyn_lederhosen_man_walking_left_pretzel', (556, 332)), # on left arched stone bridge!
    ('dyn_astronaut_running_right_side', (918, 356)),        # in big right brick plaza!
    ('dyn_chef_running_left_pastry_tray', (430, 618)),
    ('dyn_detective_crouched_magnifying_side', (1035, 600)),
    ('mariachi_guitar_sombrero', (1180, 668)), ('victorian_lamplighter', (736, 518)),
    ('professor_labcoat_gadget', (852, 424)), ('canadian_mountie', (394, 334)),
    ('gondolier_boater_oar', (474, 214)), ('french_painter_easel', (1152, 578)),
    ('taiko_drummer', (982, 316)), ('viking_reenactor', (428, 256)),
    ('accordion_player_lederhosen', (732, 332)),             # on right arched stone bridge!
    ('chinese_plate_acrobat', (834, 206)), ('moroccan_storyteller_lantern', (232, 654)),
    ('mime', (958, 466)),
]
for n, (fx, fy) in FIXED:
    x, y = snapw(*P(fx, fy), n)
    cat = 'whimsical' if os.path.exists(KIT + f'sprites/whimsical/{n}.png') else 'crossover'
    im = load(KIT + f'sprites/{cat}/{n}.png')
    if n == 'walt_frozen_head':
        put(n, im, x, y, 0.34, kind='item')
        occupied.append((x, y, 36))
        continue
    r = man.get(n + '.png', {}).get('height_ratio') or 1.0
    if n == 'cameo_woof_dog':
        r = 0.45
    put(n, im, x, y, r, flip=False, kind='special')
    occupied.append((x, y, adult_h(y) * 0.28))

# 5) Props (scooters / hoverboards)
PROPS = [
    ('scooter_vintage_vespa', (442, 664), 0.60),
    ('scooter_mobility_ecv_red_blue', (802, 646), 0.55),
    ('scooter_electric_standing', (992, 622), 0.65),
    ('scooter_foldup_kick', (586, 488), 0.55),
    ('hoverboard_80s_neon_pink', (902, 368), 0.15),
    ('hoverboard_silver_futuristic', (716, 476), 0.15),
    ('hoverboard_two_wheel_teal_orange_pair', (356, 610), 0.15),
]
for n, (px, py), r in PROPS:
    x, y = snapw(*P(px, py), n)
    put(n, load(KIT + f'sprites/props/{n}.png'), x, y, r, kind='item')
    occupied.append((x, y, 42))

# 6) Floats in moat & river
FLOATS = [
    ('float_pink_flamingo', (515, 295)),
    ('float_yellow_rubber_duck_ring', (785, 305)),
    ('float_striped_inner_tube', (565, 355)),
    ('float_frosted_donut_bitten', (125, 300)),
    ('float_pink_flamingo', (60, 355)),
    ('float_yellow_rubber_duck_ring', (275, 255)),
]
for n, (fx, fy) in FLOATS:
    x, y = P(fx, fy)
    if not water[y, x]:
        ys, xs = np.nonzero(water[::4, ::4])
        d = (xs * 4 - x) ** 2 + (ys * 4 - y) ** 2
        i = int(d.argmin())
        x, y = int(xs[i] * 4), int(ys[i] * 4)
    r = man.get(n + '.png', {}).get('height_ratio') or 0.5
    put(n, load(KIT + f'sprites/props/{n}.png'), x, y, r * 0.8, kind='float')

# 7) Natural-colored Crowd Guests (~255 guests from ALL 93 unique sprites, min_dist >= 800px, max 4 uses!)
BAD = ('seated', 'crosslegged', 'kneeling', 'tumbling', 'yoga', 'climbing', 'stool', 'sitting')
crowd = [(os.path.basename(f)[:-4], load(f)) for f in sorted(glob.glob(KIT + 'sprites/crowd/*.png'))
         if not any(k in os.path.basename(f).lower() for k in BAD)]
print(f'Unique crowd pool: {len(crowd)} sprites')

last = {}
usage = Counter()
MIN_DIST_SQ = 800 ** 2
MAX_USES = 4

def place_crowd_at(x, y, sp=1.0):
    r = adult_h(y) * 0.25
    if y > H - 10 or not free(x, y, r * sp, 3):
        return False
    # Shuffle candidate order preferring least-used sprites
    cands = [c for c in crowd if usage[c[0]] < MAX_USES]
    rng.shuffle(cands)
    cands.sort(key=lambda c: usage[c[0]])
    for name, im in cands:
        if any((px - x) ** 2 + (py - y) ** 2 < MIN_DIST_SQ for px, py in last.get(name, [])):
            continue
        ratio = (man.get(name + '.png', {}).get('height_ratio') or 1.0) * rng.uniform(0.95, 1.04)
        th = max(12, int(round(adult_h(y) * ratio)))
        sw = max(4, int(round(im.shape[1] * (th / im.shape[0]))))
        # Ensure full foot/stroller width sits on solid walkable pavement (never hanging over moat walls/bushes!)
        nl = name.lower()
        fw_frac = 0.38 if any(k in nl for k in ('stroller', 'wheelchair', 'two_kids', 'cart', 'jogger', 'running', 'scooter')) else 0.28
        hw = max(5, int(round(sw * fw_frac)))
        if not (on_walk(x - hw, y) and on_walk(x + hw, y) and on_walk(x, max(0, y - 4))):
            continue
        # Strictly natural tint (no hue rotation!)
        v_sc = rng.choice([0.96, 1.0, 1.0, 1.03])
        s_sc = rng.choice([0.94, 1.0, 1.0, 1.04])
        put(name, natural_tint(im, v_sc, s_sc), x, y, ratio, flip=rng.random() < 0.5, kind='crowd')
        occupied.append((x, y, r))
        last.setdefault(name, []).append((x, y))
        usage[name] += 1
        return True
    return False

# First: explicitly seed lively guests on the bridges, Dole Whip Shack plaza, and big right brick plaza!
PRIORITY_ZONES = [
    # Left arched stone bridge
    ((485, 322, 608, 365), 8),
    # Right arched stone bridge
    ((672, 322, 800, 365), 8),
    # Upper wooden boardwalk bridge
    ((205, 248, 348, 325), 6),
    # Lower wooden boardwalk bridge
    ((200, 388, 300, 446), 5),
    # Castle front straight bridge
    ((612, 300, 670, 355), 5),
    # Dole Whip Shack front plaza (fun queue!)
    ((215, 585, 365, 675), 14),
    # Big open right brick plaza (Tomorrowland -> Tudor tavern -> Hub -> Main St East)
    ((845, 255, 1055, 515), 36),
    # Main Street center plaza
    ((540, 480, 745, 575), 22),
    # Right Main Street lower promenade
    ((760, 580, 1240, 685), 34),
]

seeded = 0
for (x1, y1, x2, y2), target_n in PRIORITY_ZONES:
    sub = walk[y1 * 3:y2 * 3:3, x1 * 3:x2 * 3:3]
    zys, zxs = np.nonzero(sub)
    if len(zys) == 0:
        continue
    zpts = np.stack([zxs * 3 + x1 * 3, zys * 3 + y1 * 3], 1)
    got = 0
    tries = 0
    while got < target_n and tries < target_n * 80:
        tries += 1
        x, y = zpts[nrng.integers(len(zpts))]
        if place_crowd_at(int(x), int(y), sp=0.84):
            got += 1
            seeded += 1

# Then fill the rest of the walkable park uniformly up to N total crowd guests
ys, xs = np.nonzero(walk[::4, ::4])
pts = np.stack([xs * 4, ys * 4], 1)
N = int(sys.argv[3]) if len(sys.argv) > 3 else 255
n = seeded
fails = 0
while n < N and fails < 25000:
    x, y = pts[nrng.integers(len(pts))]
    if place_crowd_at(int(x), int(y), sp=0.82):
        n += 1
    else:
        fails += 1

print(f'crowd placed: {n} (seeded={seeded}, unique_used={len(usage)}, max_repeat={max(usage.values()) if usage else 0}), total placed: {len(placed)}')
if warn:
    print(f'snap warnings ({len(warn)}):', warn[:8])

# ===== Magic Kingdom fixes (Dec 22, 2026) =====
NEWKIT = KIT + 'sprites/'
def _find_placed(name, fx, fy):
    c = [p for p in placed if p['name'] == name and abs(p['x'] - fx) <= 3 and abs(p['y'] - fy) <= 3]
    assert len(c) == 1, (name, fx, fy)
    return c[0]

def _swap_clean(p, rel, flip=False):
    # Replace with the cleaned kit sprite (trapped white pockets removed), same on-canvas size.
    s = load(NEWKIT + rel)
    h, w = p['im'].shape[:2]
    s = cv2.resize(s, (w, h), interpolation=cv2.INTER_AREA)
    if flip:
        s = np.ascontiguousarray(s[:, ::-1])
    p['im'] = s

GIRL_D = (25, 45)
DIVER_D = (25, 35)
BRIDGE_DY = 18
TUBE_DY = 24

# 1) Riverboat dock: pink cotton-candy girl + deep-sea diver down & right onto the flat dock planks
for nm, fx, fy in [('girl_pink_cotton_candy', 702, 1236), ('deep_sea_diver_brass_helmet', 758, 1270)]:
    p = _find_placed(nm, fx, fy)
    p["x"] += (GIRL_D if nm.startswith("girl") else DIVER_D)[0]
    p["y"] += (GIRL_D if nm.startswith("girl") else DIVER_D)[1]

# 2) Bridge: crouching navy-hoodie guy - cleaned sprite (no white pocket between legs), moved down onto walkway
p = _find_placed('crowd_new_man_navy_hoodie_tying_sneaker', 2259, 1014)
_swap_clean(p, 'crowd/crowd_new_man_navy_hoodie_tying_sneaker.png')
p['y'] += BRIDGE_DY

# 3) Swim ring under the bridge: cleaned sprite (no pale bottom fringe), moved down into open water
p = _find_placed('float_striped_inner_tube', 1695, 1065)
_swap_clean(p, 'props/float_striped_inner_tube.png')
p['y'] += TUBE_DY

# 4) Corndog boy left of Wizard Whitebeard: cleaned sprite (no white pockets at arm/hip)
p = _find_placed('crowd_pack2_19_boy_blue_jersey_turkey_leg_3q', 2296, 552)
_swap_clean(p, 'crowd/crowd_pack2_19_boy_blue_jersey_turkey_leg_3q.png')
# ===== end fixes =====

canvas = bg.copy()
render(canvas)

# Single curved leash from Joey -> Pretzel
j = [p for p in placed if p['name'] == 'joey'][0]
pz = [p for p in placed if p['name'] == 'pretzel'][0]
jb, pb = j['box'], pz['box']
a = (int(jb[2] - 0.10 * (jb[2] - jb[0])), int(jb[1] + 0.55 * (jb[3] - jb[1])))
b = (int(pb[0] + 0.12 * (pb[2] - pb[0])), int(pb[1] + 0.42 * (pb[3] - pb[1])))
mid = ((a[0] + b[0]) // 2, max(a[1], b[1]) + int(0.12 * (jb[3] - jb[1])))
curve = np.array([(1 - t) ** 2 * np.array(a) + 2 * (1 - t) * t * np.array(mid) + t ** 2 * np.array(b) for t in np.linspace(0, 1, 30)], np.int32)
cv2.polylines(canvas, [curve], False, (40, 40, 150), 3, cv2.LINE_AA)

cv2.imwrite(OUT + '/mk_sprite_v1_4k.png', canvas)
full_1080 = cv2.resize(canvas, (1920, 1080), interpolation=cv2.INTER_AREA)
cv2.imwrite(OUT + '/mk_sprite_v1_full.png', full_1080)
cv2.imwrite('/workspace/mk_castle_fix_full.png', full_1080)

# Build 2x3 1:1 close-up QA sheet (/workspace/mk_castle_fix_zoom.png)
def crop1to1(cx, cy, cw=760, ch=520, title=''):
    x0 = max(0, min(W - cw, cx - cw // 2))
    y0 = max(0, min(H - ch, cy - ch // 2))
    c = canvas[y0:y0 + ch, x0:x0 + cw].copy()
    cv2.rectangle(c, (0, 0), (cw, 34), (20, 20, 20), -1)
    cv2.putText(c, title, (10, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.72, (255, 255, 255), 2, cv2.LINE_AA)
    return c

baba_p = [p for p in placed if p['name'] == 'baba'][0]
z1 = crop1to1(650 * 3, 180 * 3, 760, 520, '1. Cinderella Castle & Spires (ZERO clipping)')
z2 = crop1to1(225 * 3, 215 * 3, 760, 520, '2. Villains Land & Disney Villains')
z3 = crop1to1(baba_p['x'], baba_p['y'] - 40, 760, 520, '3. Dole Whip Shack & Baba (Dole Whip Shirt)')
z4 = crop1to1(640 * 3, 355 * 3, 760, 520, '4. Arched Stone Bridges & Hub')
z5 = crop1to1(945 * 3, 385 * 3, 760, 520, '5. Right Brick Plaza & Gaston')
z6 = crop1to1(640 * 3, 615 * 3, 760, 520, '6. MAIN STREET Station Sign')
zoom_sheet = np.vstack([np.hstack([z1, z2, z3]), np.hstack([z4, z5, z6])])
cv2.imwrite('/workspace/mk_castle_fix_zoom.png', zoom_sheet)
cv2.imwrite(OUT + '/mk_sprite_v1_zooms.png', zoom_sheet)

# Answer key (preserving all 16 game targets F1-F8, B1-B5, B6a-B6c)
tg = {}
for p in placed:
    if p['id']:
        b = p['box']
        t = tg.setdefault(p['id'], dict(id=p['id'], category='family' if p['kind'] == 'family' else 'bonus_item', name=p['label'], box=list(b), sprites=[]))
        t['box'] = [min(t['box'][0], b[0]), min(t['box'][1], b[1]), max(t['box'][2], b[2]), max(t['box'][3], b[3])]
        t['sprites'].append(p['name'])
order = ['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6a', 'B6b', 'B6c']
targets = [tg[k] for k in order if k in tg]
assert len(targets) == 17, f"Expected 17 targets, got {len(targets)}"

json.dump(dict(
    spread='01-magic-kingdom',
    version='sprite-proof-v1',
    image='mk_sprite_v1_4k.png',
    width=W,
    height=H,
    note='Boxes [x1,y1,x2,y2] in 4K pixels, written from the actual sprite placements on mk_blank_bg_v2_4k.png (with Villains Land, Dole Whip Shack, MAIN STREET sign, and Cinderella Castle occluder). F1 is Baba in the black "BABA WANTS A DOLE WHIP" shirt. F7 is Joey and F9 is Pretzel (separate family targets).',
    targets=targets,
    counts=dict(Counter(p['kind'] for p in placed)),
    total_sprites_pasted=len(placed),
    preplaced_villains=[dict(sprite=p['name'] + '.png', box=p['box']) for p in villain_records],
    figures=[dict(sprite=p['name'], kind=p['kind'], box=p['box'], foot=[p['x'], p['y']]) for p in sorted(placed, key=lambda p: p['y'])]
), open(OUT + '/answer_key.json', 'w'), indent=1)

ks = canvas.copy()
for t in targets:
    b = t['box']
    cv2.rectangle(ks, (b[0] - 6, b[1] - 6), (b[2] + 6, b[3] + 6), (255, 0, 255), 4)
    cv2.putText(ks, t['id'], (b[0] - 6, b[1] - 14), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (255, 0, 255), 4)
cv2.imwrite(OUT + '/keysheet.jpg', cv2.resize(ks, (1920, 1080), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 85])
print("DONE! 17 targets verified, total sprites:", len(placed))

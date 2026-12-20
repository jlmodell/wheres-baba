import sys, glob, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0,'.')
from holeviz import holes
REMOVE = {
 'bonus/donut.png':[0],
 'crossover/aerobics_instructor_80s_boombox.png':[0,1,2],
 'crossover/archer_purple_bow_quiver.png':[0,1],
 'crossover/cameo_waldo.png':[3],
 'crossover/cameo_wenda.png':[2],
 'crossover/caveman_smartphone_selfie.png':[0],
 'crossover/conductor_tuxedo_baton.png':[0],
 'crossover/gargoyle_green_teal.png':[0],
 'crossover/green_hero_tiny_ice_cream.png':[0],
 'crossover/hero_red_gold_armor_iced_coffee.png':[1],
 'crossover/knight_ice_cream.png':[0,1],
 'crossover/masked_acrobat_hero_pointing.png':[0],
 'crossover/rat_villain_sparkplug_helmet.png':[3],
 'crossover/roman_centurion_churro.png':[0,1],
 'crowd/couple_holding_hands.png':[0],
 'crowd/elderly_woman_seated_stool_fan.png':[0,1,2,3],
 'crowd/girl_pink_cotton_candy.png':[0],
 'crowd/mother_pushing_stroller.png':[0,1,2],
 'crowd/young_man_wheelchair.png':[0,1,2,3],
 'whimsical/french_painter_easel.png':[0],
 'whimsical/gold_living_statue.png':[0,1,2],
 'crowd/dyn_boy_climbing_steps_3q_side.png':[0],
 'crowd/dyn_elderly_woman_back_pointing_up.png':[0],
 'crowd/dyn_man_kneeling_tying_shoe_3q_back.png':[0],
 'crowd/dyn_man_seated_sideways_eating_sandwich.png':[0],
 'crowd/dyn_woman_crosslegged_drinking_iced.png':[0],
 'crowd/dyn_woman_walking_right_drinking_bottle.png':[0],
 'whimsical/dyn_jester_tumbling_side.png':[0],
 'whimsical/dyn_kimono_woman_parasol_back_3q.png':[0],
 'heads/head_girl_braids_smile.png':[3,4],
 'heads/head_girl_two_braids_surprised.png':[2,3],
 'heads/head_teen_girl_ponytail_laughing.png':[1],
 'props/float_frosted_donut_bitten.png':[0],
 'props/float_pink_flamingo.png':[1],
 'props/float_striped_inner_tube.png':[0],
 'props/float_yellow_rubber_duck_ring.png':[0],
 'props/scooter_mobility_ecv_red_blue.png':[0],
 'props/scooter_vintage_vespa.png':[2,4],
}
root=sys.argv[1]
report={}
for rel, ks in REMOVE.items():
    p=os.path.join(root, rel)
    a=np.asarray(Image.open(p).convert('RGBA')).astype(int)
    lab, ids = holes(a)
    m=np.zeros(lab.shape,bool)
    for k in ks: m |= (lab==ids[k])
    # grow into pale anti-aliased fringe of the pocket, never into ink
    light=(a[...,:3].min(2)>=225)
    grown=m.copy()
    for _ in range(3):
        grown = grown | (ndimage.binary_dilation(grown) & light)
    a[...,3][grown]=0
    Image.fromarray(a.astype(np.uint8),'RGBA').save(p)
    report[rel]=int(grown.sum())
print(json.dumps(report, indent=0))

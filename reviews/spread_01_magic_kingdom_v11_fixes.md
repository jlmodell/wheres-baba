# Spread 01 (Magic Kingdom): unified 4K v11 fixes, crowd repaint Region 1

**Base:** `spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_4k_v10.png` (current v10, including the `fccca04` plaza edit)
**Output:** `spreads/01-magic-kingdom/unified-4k-v11/spread_01_mk_unified_4k_v11.png` (3840x2160), plus `spread_01_mk_unified_v11_preview.png` (half size) and the unchanged key `spread_01_mk_unified_v10_key.json` (byte-identical copy).
**Scope:** Region 1 (`01_awnings_lamp_post`, box x 2380-2900, y 1460-2080) only. Regions 2-10 are not started, pending Claude's review.

## Region 1: under the red awnings, around the lamp post

Native-resolution, unscaled crop from the v11 PNG (520x620):

![Region 1 after v11](unified-4k-v11/region_01_awnings_native.png)

What was done:

- The kit crop `01_awnings_lamp_post_crop.png` was made before `fccca04`, which edited v10 in place (it added the stroller, among other changes). The edit therefore started from the current v10 region, not the older kit crop, so the `fccca04` changes are kept.
- One image-edit pass redrew the crowd. The result was scaled back to 520x620 and shifted 3 px down to line up with the buildings and awnings.
- The weird red round-headed figure just right of the black lamp post, and the red boxy figure with the blank white face below it, are replaced by a woman in a teal shirt holding an ice cream and a boy in a yellow shirt pointing up.
- The guests are inked, faced figures with hands and shoes. Most are still standing; the varied poses are mostly on the right side (ice cream, pointing). The left and lower guests are still largely standing with arms down.
- Compositing: the Region 1 mask is white over the whole 520x620 box. Alpha is a soft ramp over about 6 px, computed from the distance to the outside of the box and kept strictly 0 everywhere the mask is black, so the box edge blends into the surrounding v10 art.

### check_repaint.py output

```
$ python3 reviews/mk_v10_crowd_repaint_kit/check_repaint.py spreads/01-magic-kingdom/unified-4k-v11/spread_01_mk_unified_4k_v11.png
changed outside mask: 0 px (must be 0, a soft feather of a few px at mask edges aside)
changed inside mask: 14% of masked area
  01_awnings_lamp_post: 66% repainted
  02_hub_west: 0% repainted
  03_band_below_castle_bridge: 0% repainted
  04_fantasyland_forecourt: 0% repainted
  05_villains_queue_foot: 0% repainted
  06_pineapple_stand: 0% repainted
  07_frontierland_dock: 0% repainted
  08_rocket_ramp: 0% repainted
  09_shop_right_of_emporium: 0% repainted
  10_hub_to_tavern_path: 0% repainted
```

Exit code 0. An exact check (any channel differs) also finds 0 changed pixels outside the Region 1 box.

## Notes / not done

- Regions 2-10 are untouched.
- Many Region 1 guests are still standing rather than in varied actions; this is for Claude to judge.
- The kid in the lower middle wears blue-and-white horizontal stripes (not red-and-white). No red-and-white striped shirts, bobble hats or dogs were seen in the crop.
- The 36x24 poster file and the web app images were not regenerated for v11.
- The key is copied unchanged. It is not claimed to be verified.

## Region 1 follow-up: extra-hand / melted-legs figure left of the lamp post (Jeff's catch)

Jeff spotted that the woman in the pink/orange shirt just left of the black lamp post had an extra hand sticking out of the back of her thigh, melted blue/grey blob legs and feet, a smeared green merged figure behind her, and a melted olive blob on top of the lamp post. Claude's v11 review (`89effb4`) listed the same woman (about 2690-2740, 1700-1860).

What was done:

- One image-edit pass on a tight sub-crop, x 2610-2810, y 1620-1900 (200x280), fully inside Region 1.
- The result was scaled back to 200x280. It lined up with the background, but the redrawn woman and lamp sat slightly differently, so only the bad cluster was taken from it: a soft local mask (about 2 px feather) over the woman, the smear behind her and the lamp-post top and upper pole. Everything else in the sub-crop, including the woman with the pink ice cream, the pointing boy, the stroller and the awnings, is the untouched previous v11 pixel data.
- The pink/orange woman is redrawn as a clean guest with two arms, two legs in blue trousers and white sneakers, holding a folded park map and looking left.
- The smeared green figure behind her is replaced by dark shopfront shadow and foliage.
- The melted olive top of the lamp post is now a crisp black Victorian lantern, and the old scroll/bracket remnant on the pole below it is replaced by a clean black pole.
- Changed pixels vs the previous v11: 18,041 px, bounding box x 2627-2739, y 1713-1891, all inside Region 1.
- The half-size preview and `reviews/unified-4k-v11/region_01_awnings_native.png` were regenerated.
- Not changed: the other Region 1 leftovers in Claude's review (dark figures under the left awning, the stroller pusher, the teal-and-white torso, the red-and-white figure under the balloons, the blue-robe figure), regions 2-10, the web images and the poster.

### check_repaint.py output after this fix

```
$ python3 reviews/mk_v10_crowd_repaint_kit/check_repaint.py spreads/01-magic-kingdom/unified-4k-v11/spread_01_mk_unified_4k_v11.png
changed outside mask: 0 px (must be 0, a soft feather of a few px at mask edges aside)
changed inside mask: 15% of masked area
  01_awnings_lamp_post: 66% repainted
  02_hub_west: 0% repainted
  03_band_below_castle_bridge: 0% repainted
  04_fantasyland_forecourt: 0% repainted
  05_villains_queue_foot: 0% repainted
  06_pineapple_stand: 0% repainted
  07_frontierland_dock: 0% repainted
  08_rocket_ramp: 0% repainted
  09_shop_right_of_emporium: 0% repainted
  10_hub_to_tavern_path: 0% repainted
```

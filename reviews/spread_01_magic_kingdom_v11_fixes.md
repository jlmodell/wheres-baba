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

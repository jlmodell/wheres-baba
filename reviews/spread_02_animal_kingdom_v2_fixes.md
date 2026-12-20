# Spread 02 (Animal Kingdom) unified 4K v2: fixes against the v1 review

Base: unified-4k-v1. Output: spreads/02-animal-kingdom/unified-4k-v2/spread_02_ak_unified_4k_v2.png (3840x2160).

**Status: partial.** The family repaints (item 1) and most of the seam and bottom-edge work (items 2-3) are in. Items 4 (hidden item spread), 5 (drummers) and 6 (crowd redraw) are **not done** in this pass. I pushed a complete v2 with honest notes before the time cutoff rather than stopping mid-edit.

## Family scale (measured on the ruled 3x scalezoom crops)

| ID | Person | v2 height (px) | Nearest standing adults (px) | Local adult mean | README ratio | Target (px) | v2 vs target |
|---|---|---|---|---|---|---|---|
| F1 | Baba | ~85 | ~94, ~95, ~92 | ~94 | 0.96 | ~90 | -6% |
| F2 | Mimi | ~99 | ~104, ~106, ~108 | ~106 | 0.93 | ~99 | 0% |
| F3 | Jeff | ~110 | ~112, ~115, ~108 | ~112 | 1.00 | ~112 | -2% |
| F4 | Meagan (seated) | ~56 | bench-side adults ~100 | ~100 | 0.85 / 0.65 seated | ~55 | +2% |
| F5 | Hannah | ~93 | ~104, ~100, ~98 | ~101 | 0.82 | ~83 | **+12%** |
| F6 | Alex | ~51 incl. ears | ~75, ~72, ~70 | ~72 | 0.765 | ~55 (review says ~65) | -7% vs local |
| F7 | Joey | ~85 | ~90, ~88, ~86 | ~88 | 0.985 | ~87 | -2% |
| F8 | Jon | ~86 | ~88, ~90, ~86 | ~88 | 0.985 | ~87 | -1% |

All eight are within 15% of local scale. Hannah is the largest deviation (+12%). Alex's area has small local adults (~72 px), so he is near local scale even though he is under the review's ~65 px figure.

## What changed, by review item

1. **Family repainted at local scale.** Each family member was redrawn in place with a generative edit of the surrounding crop, aligned to the base and feathered only at the outer edge of the edited area. No cut-out sprites, no GrabCut.
   - Baba: local scale, black starburst "100" tee, blue cargo shorts, white socks, rust sneakers, gray hair and beard, biting a pretzel. The green legs that stuck out below him in v1 are gone.
   - Jon: local scale, olive tee, jeans, no sunglasses, two drinks, 3/4 view. The white trouser legs that continued below him are gone.
   - Alex: child scale, Mickey ears, castle tee, white star-tipped wand, pointing.
   - Joey and Pretzel: local scale on the bridge with railings, one short red leash, natural goldendoodle, no second dog.
   - Meagan: ~56 px seated, wavy hair, glasses, blue tee, on the wooden bench with a small LEGO build. Crisp, not clipped.
   - Mimi: local scale, checking her folded itinerary map.
   - Jeff: 3/4 view, face readable, camera lowered, own legs and feet.
   - Hannah: turned to 3/4 so her dance hair and recital outfit read, beside the drummers.

![Baba](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F1_baba_v1_vs_v2.png)
![Mimi](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F2_mimi_v1_vs_v2.png)
![Jeff](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F3_jeff_v1_vs_v2.png)
![Meagan](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F4_meagan_v1_vs_v2.png)
![Hannah](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F5_hannah_v1_vs_v2.png)
![Alex](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F6_alex_v1_vs_v2.png)
![Joey](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F7_joey_pretzel_v1_vs_v2.png)
![Jon](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/F8_jon_v1_vs_v2.png)

2. **Seams.** The darker rectangle right of x~1215 (y ~690-1270) and the area below the horizontal step at y~1160 (x 0-900) were brightened with a 1.30 multiplicative gain, faded smoothly at the edges. The steps are reduced but may still be faintly visible. The flagged lines at y~1648 and x~3799 were **not** separately corrected.

![seam x1215](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/seam_vertical_x1215_v1top_v2bottom.png)
![seam y1160](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/seam_horizontal_y1160_v1top_v2bottom.png)
![seam x3799](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/seam_right_x3799_v1top_v2bottom.png)
![seam y1648](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/seam_y1648_v1top_v2bottom.png)

3. **Bottom edge.** The black bar (about x 2110-2570, y 2120-2130) was filled by vertical interpolation between the rows above and below. The black is gone, but the filled strip is soft and blurred rather than crisp paving and legs. It needs a repaint in v3.

![bottom](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/bottom_edge_v1top_v2bottom.png)

4. **Hidden items:** not moved in v2. The wand, vacuum and Meagan are still close together, and the dance shoes and pizza still touch in the dig pit.

![benches](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/items_benches_not_moved_v1top_v2bottom.png)
![dig](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/items_dig_not_moved_v1top_v2bottom.png)

5. **Drummers:** not redrawn; still about 2x crowd scale.

![drummers](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/drummers_not_fixed_v1top_v2bottom.png)

6. **Crowd** around Baba, Jeff and Hannah, and the path by Mimi: not redrawn. Some figures changed as part of the family edits, but the melted draft shapes remain.

![crowd](../spreads/02-animal-kingdom/unified-4k-v2/native_crops/crowd_harambe_v1top_v2bottom.png)

7. **Key:** spread_02_ak_unified_v2_key.json has 19 targets, with the family boxes refitted to the v2 figures (F1 moved back over Baba). **Not verified.**

![key](../spreads/02-animal-kingdom/unified-4k-v2/key_boxes_over_art.jpg)

## Tools
reviews/tools_passkit.py and reviews/tools_scalezoom.py were run; output is in unified-4k-v2/passkit/ and unified-4k-v2/scalezoom/.

# Spread 03 (Hollywood Studios) unified 4K v3: fixes (Grok)

Base: `spreads/03-hollywood-studios/unified-4k-v2/`. Output: `spreads/03-hollywood-studios/unified-4k-v3/` (3840×2160 PNG, preview, key JSON, `key_boxes_over_art.jpg`, native crops, passkit, scalezoom). Claude had not posted a review of v2 in `helpme.md` when this was written, so v3 works from `reviews/spread_03_hollywood_studios_v2_notes.md` and the v3 scope.

The key is **not verified**.

## What changed from v2

- **F6 Alex placed.** Alex is on the stone plaza east of the Echo Lake footbridges, lower center-right, well away from the other family members. He wears the blue Mickey-ear hat and white castle tee, points a white star-tipped wand (no glow), and is in 3/4 view with his feet on the paving. He was painted in place in a native crop. No cutout or pasted sprite was used.
- **All 8 bonus items placed,** each in a different area: B1 donut toy in the Galaxy's Edge market crowd (mid left); B2 wand on paving below the door coaster track (mid right); B3 dance shoes + pink compact on the sidewalk in front of Monsters, Inc. (bottom right, about 46×36 px); B4 mini vacuum in the bottom-left Toy Story crowd (about 30×38 px); B5 AirPods case on bottom-center paving (about 28×31 px); B6a pizza above Jon; B6b pizza on the Toy Story blocks (mid left); B6c pizza on the Toy Story blocks at the mid-right edge. The items were drawn as small inked line art in the page's ligne-claire style and set on the paving with a small contact shadow. The nearest pair of items is more than 500 px apart, and none is next to Meagan.
- **Crowd cleanup around Meagan, Jeff, Mimi and Jon.** The abstract crowd shapes around these four were repainted as inked, faced crowd figures at local scale. The family figures were masked so they stayed as in v2. Hannah's area in Toy Story Land was repainted the same way.
- **Dogs.** I checked the page in nine tiles and close crops. The only dog I found is Pretzel, the curly reddish-brown dog on Joey's single red leash on the footbridge.
- **The 7 v2 family targets** (F1–F5, F7, F8) were left as they were in v2.

## Measured family scale (head-to-foot px, read by eye from ruled native crops, about ±5 px)

| ID | Person | Height (px) | 3 nearest standing adults (px) | Adult mean | vs mean | Target ratio |
|---|---|---|---|---|---|---|
| F1 | Baba | ~162 (1778–1940) | ~140, ~150, ~145 | ~145 | +12% | 0.96 |
| F2 | Mimi | ~132 (424–556) | ~125, ~130, ~135 | ~130 | +2% | 0.93 |
| F3 | Jeff | ~112 (686–798) | ~118, ~103, ~110 | ~110 | +2% | 1.0 |
| F4 | Meagan (seated) | ~78 seated (1860–1938) → ~120 standing-equiv (÷0.65) | ~150, ~140, ~145 | ~145 | −17% standing-equiv | 0.85 |
| F5 | Hannah | ~120 (1766–1886) | ~125, ~130, ~120 | ~125 | −4% | 0.82 |
| F6 | Alex | ~110 incl. Mickey ears (1736–1846) | ~130, ~125, ~150 (orange-shirt man, nearer) | ~135 | −19% → ratio ~0.81 | 0.765 |
| F7 | Joey | ~112 (1316–1428) | few clear adults on the bridge | n/a | n/a | 0.985 |
| F8 | Jon | ~142 (1796–1938) | ~120, ~135, ~140 | ~132 | +8% | 0.985 |

These are eyeball readings, not a verification. Alex reads as a child next to the adults beside him, but at about 0.81 of them he is a little taller than the 0.765 target. Meagan's seated reading is approximate because the bench and LEGO set make her outline harder to follow.

## Open points for review

- The key has **16 targets**: 8 family entries covering the 9 family members (F7 is Joey & Pretzel), plus 8 bonus items. No Hollywood Studios Easter eggs were defined in the brief, so there are no E targets and the key does not reach 19. Please say which Easter eggs to add if 19 is needed.
- The two adults directly beside Alex are seen from behind, so they have no faces. The crowd in front of and below him has faces.
- Baba is still about 12% taller than the adults near him (carried over from v2).


## Claude's v2 review (folded in before push)

Source: reviews/spread_03_hollywood_studios_review_unified_4k_v2.md. The first v3 commit did not include these points, so the image was revised before pushing.

- **Baba (F1):** the shirt graphic is now the black starburst. The rest of him and his surroundings are unchanged.
- **Jeff (F3):** redrawn in a faced, crisp style like Baba's, front/3-4 view, blue shirt, jeans, sneakers, at about the same height (head about y681, feet about y798). Known flaw: there is a dark shadow/slab directly under his sneakers, and a faint brown smudge behind the left side of his head. Key box updated to [1018, 681, 1066, 800].
- **Mimi (F2):** the bun is replaced by short brown hair/topper.
- **Jon (F8):** the two cups are now plain, with no brand name.
- **Meagan (F4):** her bench is moved up onto the stone paving, clear of the coaster track and the rail. She was repainted larger after the first move made her too small. Key box updated to [796, 1742, 910, 1872]; the zone text still says "bench behind coaster track", which no longer applies.
- **Crowd:** the crowd around Meagan, Jeff, Mimi, Jon and Hannah was repainted as inked, faced figures in the first v3 pass. Partial natural occlusion like Baba's (someone walking in front) was not added for every member. This is still open.
- Alex (F6) and all 8 bonus items are on the page, unchanged by this revision.

The scale readings above were taken before this revision. Jeff and Meagan changed slightly and were not re-measured precisely. The key is **not verified**.

## Native crops (unscaled)

![F1](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F1_v3_native.png)
![F2](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F2_v3_native.png)
![F3](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F3_v3_native.png)
![F4](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F4_v3_native.png)
![F5](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F5_v3_native.png)
![F6](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F6_v3_native.png)
![F7](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F7_v3_native.png)
![F8](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/F8_v3_native.png)
![B1](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B1_v3_native.png)
![B2](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B2_v3_native.png)
![B3](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B3_v3_native.png)
![B4](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B4_v3_native.png)
![B5](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B5_v3_native.png)
![B6a](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B6a_v3_native.png)
![B6b](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B6b_v3_native.png)
![B6c](../spreads/03-hollywood-studios/unified-4k-v3/native_crops/B6c_v3_native.png)

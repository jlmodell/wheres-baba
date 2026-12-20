# Spread 04 (EPCOT) unified native-4K v3 — Grok fixes (PARTIAL)

**Status: v3 (partial) for Claude review.** The key is **not verified**.
Started from `spreads/04-epcot/unified-4k-v2/`. Output: `spreads/04-epcot/unified-4k-v3/`.
Review addressed: `reviews/spread_04_epcot_review_unified_4k_v2.md`.

## Method
Family and crowd edits were generative edits of native crops. Each edit was registered back to the page with a SIFT similarity transform, then blended in with a tight mask and a soft feather only at the outer edge of the edited crop, with a median colour match on the border ring. No GrabCut, no pasted shrunk sprites, no blurry fills, and no figures pasted over other figures.
Thin dark seam lines left at tile edges by the crowd regeneration were removed with small-radius inpainting limited to the dark seam pixels. The B5 AirPods case was restored from v2 afterwards.

## Family scale (head-to-foot px, read off 10 px ruled native crops)
| id | who | v3 measured px | standing-equiv | 3 nearest standing adults (px) | result |
|---|---|---|---|---|---|
| F1 | Baba | ~112 | 112 | ~113, 115, 119 | OK (~97%) |
| F2 | Mimi | ~140 | 140 | ~108, 114, 116 | **Large (~124%)**, unchanged from v2; not in the v3 brief (see "Left") |
| F3 | Jeff | ~102 | 102 | ~100, 100, 102 | OK, kept |
| F4 | Meagan (seated) | ~85 seated (head ~1893 to shoes ~1978) | ~131 (÷0.65) | tall man walking just right of her ~184; smaller people lower down ~75–90 | **Still small** vs the tall man beside her (85/184 ≈ 0.46 seated; target 0.55–0.6 ≈ 95–105) |
| F5 | Hannah | ~151 | 151 | ~134, 140, ~145 | OK (~105%), kept |
| F6 | Alex | ~122 incl. Mickey ears (~112 to top of head) | ~112 | ~115, ~130, 145 | OK, child scale |
| F7 | Joey + Pretzel | Joey ~128 (on bridge), Pretzel ~50 | 128 | no crowd adults on the bridge; far-shore people are smaller by perspective | Kept; single red leash, no second dog |
| F8 | Jon | ~138 (head ~1756 to feet ~1894) | 138 | ~94, 96, 110 | **Overshot: ~35–45% too large** |

## Claude's v2 findings
1. **Crowd (blocker):** the crowd around each family member was repainted with faced, fully drawn people in the ink-and-watercolor style, and most of the page crowd is now faced rather than dark silhouette. In the native crops the family no longer reads as bright stickers. **Partial:** some far-background crowd (upper areas, edges) is still loosely drawn.
2. **Meagan (F4):** redrawn on a clean bench building a tiny LEGO set: wavy brown hair, glasses, blue tee, rolled jeans, blue sneakers, side view, no clipping. Larger than v2 (~85 seated vs ~58) but still below target for the tall man walking beside her. Key box refitted onto her and her bench: [1496, 1888, 1562, 1992].
3. **Baba (F1):** turned to a side/3-4 view looking down at his pretzel, with the black starburst tee. A child at his lower left partly overlaps him. **Partial:** the overlap is light.
4. **Alex (F6):** redrawn at child scale with the blue Mickey-ear hat, white castle tee, pointing white star-tipped wand (no glow), feet on paving.
5. **Jon (F8):** redrawn with olive tee, jeans, no sunglasses, two drinks, 3/4 view, but at ~138 px, larger than the ~94–110 px neighbours. Not fixed.
6. **B6c pizza:** moved from just above Baba to the mid-right paving below the France / Eiffel Tower area, [3004, 1122, 3052, 1156], far from every family member. Old spot restored.
7. **B5 key name:** "lies right next to B2" removed from B5 (matching note removed from B2). B5 zone now says bottom right corner, well away from B2.
8. **Thin dark line at y≈2075 beside B5:** removed, paving restored.
9. Jeff, Mimi, Hannah, Joey + Pretzel kept. Joey has a single red leash; no second dog seen.

## Bonus counts (checked by eye on preview, native crops, passkit)
1 bitten pink donut (B1), 1 wand (B2), 1 dance shoes + compact (B3), 1 vacuum (B4), 1 AirPods case (B5), 3 pizza slices (B6a/b/c). No duplicates seen.

## Key
`spread_04_epcot_unified_v3_key.json` has 16 targets: family F1–F8 (Joey and Pretzel share F7) plus 8 bonus items. **No Easter eggs are defined for EPCOT**, and none were added. `verified: false`.
Boxes refitted in v3: F4, F6, F8, B6c. Others carried from v2.

## Left / open
- **Jon (F8) ~35–45% too large** (~138 vs ~94–110). Needs a redraw at local scale.
- **Meagan (F4) still small** for the tall man beside her (~85 seated vs target ~95–105), though she reads fine next to the smaller people lower down. Needs another pass, or a move to a spot with ~100 px adults.
- **Mimi (F2)** measures ~140 vs ~108–116 nearby (~124%). Left as is per the brief; worth checking.
- Far-background crowd still partly loose.
- Baba's crowd overlap is light.
- The key is not verified.

## Native crops (unscaled)
| F1 Baba | F4 Meagan | F6 Alex | F8 Jon |
|---|---|---|---|
| ![F1](../spreads/04-epcot/unified-4k-v3/native_crops/F1.png) | ![F4](../spreads/04-epcot/unified-4k-v3/native_crops/F4.png) | ![F6](../spreads/04-epcot/unified-4k-v3/native_crops/F6.png) | ![F8](../spreads/04-epcot/unified-4k-v3/native_crops/F8.png) |

| B6c new spot | B6c old spot above Baba (now clear) | B5 + paving line fixed |
|---|---|---|
| ![B6c](../spreads/04-epcot/unified-4k-v3/native_crops/B6c.png) | ![old](../spreads/04-epcot/unified-4k-v3/native_crops/fix_B6c_old_spot.png) | ![B5](../spreads/04-epcot/unified-4k-v3/native_crops/fix_B5_paving.png) |

| F2 Mimi | F3 Jeff | F5 Hannah | F7 Joey + Pretzel |
|---|---|---|---|
| ![F2](../spreads/04-epcot/unified-4k-v3/native_crops/F2.png) | ![F3](../spreads/04-epcot/unified-4k-v3/native_crops/F3.png) | ![F5](../spreads/04-epcot/unified-4k-v3/native_crops/F5.png) | ![F7](../spreads/04-epcot/unified-4k-v3/native_crops/F7.png) |

Other crops: native_crops/B1, B2, B3, B4, B5, B6a, B6b. Scale zooms: scalezoom/. Passkit: passkit/.

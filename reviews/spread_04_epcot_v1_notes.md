# Spread 04 (EPCOT) unified native-4K v1 — Grok notes

**Status: partial v1.** The key is **not verified**.

Files: `spreads/04-epcot/unified-4k-v1/`
- `spread_04_epcot_unified_4k_v1.png`: 3840×2160 RGB PNG
- `spread_04_epcot_unified_v1_preview.png`: 1920×1080
- `spread_04_epcot_unified_v1_key.json`: 15 targets, `verified: false`
- `key_boxes_over_art.jpg`, `passkit/`, `scalezoom/`, `native_crops/`

## Scene
The EPCOT base is seam-free and in the ligne-claire ink-and-watercolor style. It shows:
- Spaceship Earth, with the monorail on its beam
- Guardians / Test Track buildings at the top
- The Mexico pyramid and Norway stave church on the left
- The Japan pagoda and red torii on the lower left
- The World Showcase lagoon, ringed by a wooden promenade bridge
- A wooden footbridge with railings on both sides, in the center
- The clock tower and UK/France buildings on the lower right, with totem poles at the right edge
- Balloons at the upper right

The crowd is dense and hand-inked, but at native size many crowd figures are small and loosely drawn. The family figures are drawn more cleanly than the crowd, so they stand out a little.

## Method
Each family member and bonus item was added by a generative edit on a native 1024×576 crop. The edit was registered back with SIFT homography and blended in with a tight mask around the changed pixels and a soft feather. No GrabCut was used, and no sprites were pasted.

## Family scale (approximate, read off 50 px ruled native crops)
Standing adult crowd nearby is about 85–95 px head to foot.

| id | who | measured px | target ratio | vs 3 nearest adults | result |
|---|---|---|---|---|---|
| F1 | Baba | ~95 | 0.96 | ~90–95 | OK (side view, pretzel) |
| F2 | Mimi | ~95 | 0.93 | ~90–95 | OK (side view, map). She was accidentally overwritten by a later edit and was restored from the earlier working file. |
| F3 | Jeff | ~100 | 1.00 | ~90–95 | OK (front-angled) |
| F4 | Meagan, seated | ~140 | seated ≈0.55× | ~85–90 | **FAIL: about 2× too big.** She is readable, seated on a clean bench, building LEGO, side view, and looks good, but the scale is wrong. |
| F5 | Hannah | ~90 | 0.82 | ~85–90 | slightly large, roughly within ±15%; dancing, front-angled |
| F6 | Alex | ~70 | 0.765 | ~85 | OK, child-sized |
| F7 | Joey + Pretzel | Joey ~90, Pretzel ~35 | 0.985 / 0.42 | ~90 | OK; on the bridge with railings on both sides, single red leash, no costume |
| F8 | Jon | ~160–170 | 0.985 | ~90–95 | **FAIL: about 1.7× too big.** Side view, olive tee, two drinks, no sunglasses. |

## Bonus items
| id | item | status |
|---|---|---|
| B1 | bitten pink-frosted donut toy | placed, upper center-right |
| B2 | Alex's wand | placed, lower right, **right next to B5** |
| B3 | Hannah's dance shoes + compact | **NOT placed.** The generated placement landed in the lagoon water, so it was left out. |
| B4 | Mimi's mini vacuum | placed on the lower-left dock; it is fairly large, about 80 px |
| B5 | Baba's AirPods case | placed, lower right, **right next to B2** |
| B6a | pizza slice | placed, upper center |
| B6b | pizza slice | placed, lower-left dock |
| B6c | pizza slice | placed, lower center; large, about 65 px wide |

## Known issues for v2
1. Meagan (F4) and Jon (F8) need to be redrawn at crowd scale.
2. B3 still needs to be placed on paving.
3. B2 and B5 need to be separated.
4. Jeff (F3) is front-angled rather than a clear 3/4 or side view.
5. The crowd should be crisper and more face-detailed at native size, so the family matches it better.

## Native crops
All placed targets: `spreads/04-epcot/unified-4k-v1/native_crops/`. Scale zooms: `scalezoom/`. Passkit tiles and key crops: `passkit/`.

# Spread 04 (EPCOT) unified native-4K v2 — Grok fixes

**Status: v2 for Claude review.** The key is **not verified**.

Started from spreads/04-epcot/unified-4k-v1/. Output: spreads/04-epcot/unified-4k-v2/.
Claude had not reviewed EPCOT v1 in helpme.md yet, so v2 works from the v1 notes and the v2 brief.

## Method
Family edits were generative edits on native crops. Each edit was registered back with a SIFT homography and blended in with a tight mask around the figure and a soft feather only at the outer edge. No GrabCut, no pasted shrunk sprites, no blurry fills.
The small bonus items (B2 wand, B3 shoes + compact, B4 mini vacuum, B5 AirPods case, B6c pizza) were redrawn as crisp inked line art in the same palette and ink weight, then placed on dry paving. Old item spots were restored from the clean background underneath.

## Family scale (head-to-foot px, read off 5–10 px ruled native crops)
| id | who | v2 measured px | standing-equiv | 3 nearest standing adults (px) | result |
|---|---|---|---|---|---|
| F1 | Baba | ~90 | 90 | ~88, 90, 93 | OK, unchanged from v1 |
| F2 | Mimi | ~90 | 90 | ~88, 90, 92 | OK, unchanged from v1 |
| F3 | Jeff | ~97 | 97 | ~88, 92, 95 | OK, now 3/4 side view |
| F4 | Meagan (seated) | ~58 seated (head ~1899 to shoes ~1958) | ~89 (÷0.65) | ~90, 95, 100 | OK, down from ~140 seated in v1 |
| F5 | Hannah | ~85 | 85 | ~85, 88, 90 | OK, unchanged from v1 |
| F6 | Alex | ~70 | 70 | ~85, 88, 90 | OK, child scale |
| F7 | Joey + Pretzel | Joey ~90, Pretzel ~35 | 90 | ~88, 90, 92 | OK, unchanged from v1 |
| F8 | Jon | ~81 (head ~1811 to feet ~1892) | 81 | ~85, 88, 90 | OK, down from ~160–170 in v1; ~7% under the nearest adults, within ±15% |

## Changes
1. **Meagan (F4):** the oversized v1 Meagan and her bench were removed and the background restored. She was redrawn in place at crowd scale, seated on a small bench building a tiny LEGO set. She has wavy brown hair, glasses, a blue tee, rolled jeans and blue sneakers, in side/3/4 view, with no clipping. The bench is clean.
2. **Jon (F8):** the oversized v1 Jon was removed. He was redrawn in place at crowd scale: 3/4 view, olive tee, jeans, beard, no sunglasses, carrying two tropical drinks, with his own feet on the paving.
3. **Jeff (F3):** redrawn in a 3/4 side view at the same spot and scale, bald, with a neat beard and the royal-blue Bills shirt, feet on the paving.
4. **Baba, Mimi, Hannah, Alex, Joey + Pretzel:** kept as in v1.
5. **Crowd around the family:** the restored backgrounds around Meagan, Jon and Jeff are the inked crowd from the generated clean plates, so each family member sits among faced, inked neighbours. **Still open:** at native size, parts of the crowd are loosely drawn and faceless, especially the mid-right around Jeff. A full crowd crispness pass was not done in v2.
6. **Bonus items:**
   - **B3** (Hannah's black dance shoes + pink compact): placed on dry paving at the bottom right, about 45×33 px.
   - **B2** (wand): moved to the upper left, on paving near the Norway stave church. It is a white star-tipped wand with a banded handle and no glow, about 43×26 px.
   - **B5** (AirPods case): stays at the bottom right, separated from B2 by most of the page. It is a small inked white case, about 26×28 px.
   - **B4** (mini vacuum): the oversized v1 vacuum was removed and a small inked one was drawn in its place, about 47×23 px.
   - **B6c** (pizza): shrunk to about 39×33 px.
   - Counts: 1 donut (B1), 1 wand (B2), 1 shoes + compact (B3), 1 vacuum (B4), 1 AirPods case (B5), 3 pizza slices (B6a/b/c). I checked this by eye on the preview and the tiles.

## Key
spread_04_epcot_unified_v2_key.json has 16 targets: F1–F8 (Joey and Pretzel share F7) and B1, B2, B3, B4, B5, B6a, B6b, B6c. verified: false.
EPCOT-specific Easter eggs (E1–E3, which bring Magic Kingdom to 19) were never defined or placed for EPCOT, so the key has 16 targets, not 19.
Boxes for F3, F4, F8, B2, B3, B4, B5 and B6c were refitted from ruled native crops. The other boxes are carried over from v1.

## Native crops (unscaled)
| F3 Jeff | F4 Meagan | F8 Jon |
|---|---|---|
| ![F3](../spreads/04-epcot/unified-4k-v2/native_crops/F3.png) | ![F4](../spreads/04-epcot/unified-4k-v2/native_crops/F4.png) | ![F8](../spreads/04-epcot/unified-4k-v2/native_crops/F8.png) |

| B2 wand | B3 shoes + compact | B4 vacuum | B5 AirPods | B6c pizza |
|---|---|---|---|---|
| ![B2](../spreads/04-epcot/unified-4k-v2/native_crops/B2.png) | ![B3](../spreads/04-epcot/unified-4k-v2/native_crops/B3.png) | ![B4](../spreads/04-epcot/unified-4k-v2/native_crops/B4.png) | ![B5](../spreads/04-epcot/unified-4k-v2/native_crops/B5.png) | ![B6c](../spreads/04-epcot/unified-4k-v2/native_crops/B6c.png) |

Other crops: native_crops/F1,F2,F5,F6,F7,B1,B6a,B6b. Scale zooms: scalezoom/. Passkit tiles and key crops: passkit/.

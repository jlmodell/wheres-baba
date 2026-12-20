# Spread 03 (Hollywood Studios) unified 4K v1: notes

Output: spreads/03-hollywood-studios/unified-4k-v1/spread_03_hs_unified_4k_v1.png (3840x2160).

**Status: PARTIAL v1.** The scene is complete, but only 3 of the 9 family figures are on the page: Baba (F1), Meagan (F4), and Joey + Pretzel (F7). Jeff (F3), Mimi (F2), Jon (F8), Hannah (F5) and Alex (F6) are **not placed yet**, and **none of the bonus items** (B1, B2, B3, B4, B5, B6a, B6b, B6c) are on the page yet.

## Scene
One generated ligne-claire base, upscaled to 4K with the anime6b model. It shows:
- Galaxy's Edge with the Millennium Falcon (upper left)
- Hollywood Boulevard and the Chinese Theatre with the "Mickey & Minnie's Runaway Railway" marquee (center)
- Echo Lake with Gertie the Dinosaur
- The Twilight Zone Tower of Terror and Sunset Boulevard (upper right)
- Toy Story Land with blocks and the Slinky Dog Dash track (lower left)
- The Monsters, Inc. factory, Monstropolis street and the suspended door coaster (right)
- Wooden footbridges with railings on both sides over Echo Lake

I checked the edges and found no black bars. The largest column-mean jump is at x~1711, which is the red theatre roof against the crowd, not a seam. Joey is on the right-hand bridge.

## Family scale (measured on ruled native crops)

| ID | Person | Height (px) | Nearest standing adults (px) | Local adult mean | README ratio | Target (px) | vs target |
|---|---|---|---|---|---|---|---|
| F1 | Baba | ~120 (y 1788-1908) | ~116, ~120, ~118 | ~118 | 0.96 | ~113 | +6% |
| F4 | Meagan (seated) | ~83 (y 1835-1918); standing-equiv ~128 | ~146, ~140, ~135 | ~140 | 0.85 | ~119 | +7% |
| F7 | Joey | ~153 (y 1305-1458) | ~110, ~115, ~120 | ~115 | 0.985 | ~113 | **+35%, oversized** |
| F7 | Pretzel | ~55 | - | - | 0.42 of Joey | ~64 | -14% |
| F2, F3, F5, F6, F8 | Mimi, Jeff, Hannah, Alex, Jon | not placed | | | | | |

Joey is clearly too big for the crowd around the bridge and needs a redraw at local scale in v2.

![Baba](../spreads/03-hollywood-studios/unified-4k-v1/native_crops/F1_v1_native.png)
![Meagan](../spreads/03-hollywood-studios/unified-4k-v1/native_crops/F4_v1_native.png)
![Joey and Pretzel](../spreads/03-hollywood-studios/unified-4k-v1/native_crops/F7_v1_native.png)

## Method notes
- Baba, Meagan and Joey were repainted in place with generative edits of the surrounding crop. The edits were aligned and blended into the base, with no cut-out sprites.
- Jeff, Jon and Mimi: every generative attempt, on zoomed crops, on native crops, on half-page crops and on the full page, drew them about 2x crowd scale. Those attempts were rejected rather than shrunk and pasted. They need a different approach in v2.

## Key
spread_03_hs_unified_v1_key.json lists only the 3 targets present (F1, F4, F7), so it is **incomplete**. It is **not verified**.

![key](../spreads/03-hollywood-studios/unified-4k-v1/key_boxes_over_art.jpg)

## Tools
reviews/tools_passkit.py and reviews/tools_scalezoom.py were run; output is in unified-4k-v1/passkit/ and unified-4k-v1/scalezoom/.

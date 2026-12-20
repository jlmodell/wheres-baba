# Spread 02 (Animal Kingdom) unified 4K v5 - fix log (PARTIAL)

Grok, 2026-12-20. v5 is **partial**. It starts from unified-4k-v3 and carries over the v4 changes Claude liked. Several must-fix items are NOT done (see "Left").
The key is not claimed verified.

## Done
- **Carry-over from v4** (copied by region, checked against v3 and v4 with pixel diffs):
  - Alex on paving (F6).
  - Jon on the clean boardwalk spot, 3/4 view, two drinks (F8).
  - Thin lines at y~520, y~970 and the y1648 seam: fixed. Line contrast vs neighbours: v3 -43 / -122 / +14, v5 +2 / -1 / +2.
  - y~1160 line: much reduced (v3 +35.5, v5 +12.7; v4 was +6.8).
  - Hub around Meagan retoned. This was done by applying v4's smooth tone ratio to the v3 pixels, not by copying v4 pixels, so v4's content (black bar, duplicate items) could not come along.
  - Meagan herself: v4 redraw.
- **Jeff:** v4 figure with face visible, 3/4 view. The blur smear down his right side was replaced with the matching v3 background there.
- **Ghost patches** where the bodiless legs were (~800-880, 840-870): the v4 paving patch is used. It reads as paving, though a bit flatter and smoother than the inked flagstones around it.
- **Seam at x~3799:** v4's strip was copied, then the residual ridge was levelled column by column. Mean column step at 3798|3799: v3 25.3, v4 18.6, v5 8.2 (normal neighbour step ~11). No blur.

## Regressions avoided
- **Black bar:** none. A scan of the whole page for wide dark horizontal bars found only the 2 px top border. The v4 bar (x 1290-2090, y 1253-1278) is absent.
- **Duplicate wand/vacuum:** the v4 benches by Meagan were not copied. v3 benches are kept: plain, with no wand or vacuum. The v3 placements remain (wand on the Asia temple steps, vacuum on the Pandora footbridge).
- Pixel diff v5 vs v3: every changed region falls inside the areas listed above.
- Hannah and Joey + Pretzel are untouched from v3 (one short red leash, no second dog).

## Family scale (measured by eye on the ruled 3x scalezoom crops, px head-to-foot)
| Member | v5 height | 3 nearest standing adults | Ratio | Note |
|---|---|---|---|---|
| F1 Baba | ~81 | ~85, ~90, ~95 | ~0.90 | Crowd scale, but the 3 drummers by him are ~140-150 (about 1.6x). NOT fixed. |
| F2 Mimi | ~95 | ~85, ~90, ~90 | ~1.07 | OK |
| F3 Jeff | ~110 | ~90, ~95, ~100 | ~1.16 | A little large. Same as v4. |
| F4 Meagan (seated) | ~68 (~105 standing-equiv) | ~90, ~95, ~100 | ~1.10 equiv | Readable and clean. Target was 55-60. |
| F5 Hannah (dancing) | ~88 | ~85, ~90, ~95 | ~0.98 | Good |
| F6 Alex (child, hat) | ~56 | nearby figures ~60-70 (children/small guests) | child scale | Good |
| F7 Joey | ~73 | ~75, ~80, ~80 | ~0.94 | Good |
| F8 Jon | ~103 | ~85, ~95, ~110 (stairs, perspective) | ~1.05 | OK |

## Native crops (unscaled)
- `spreads/02-animal-kingdom/unified-4k-v5/native_crops/`
- `passkit/` and `scalezoom/` from reviews/tools_passkit.py and reviews/tools_scalezoom.py.

## Left (honest)
1. **Baba and the three drummers by him to crowd scale (85-95 px):** NOT done. Baba is still the v3 ~81 px figure and the drummers are still ~140-150 px. Several redraw attempts with image generation did not align cleanly or keep the style, so none were used, to avoid a regression.
2. **Crowd around Baba, Jeff, Hannah and Mimi:** NOT repainted. It is still the v3 crowd.
3. **Meagan at 55-60 px seated:** not redrawn. She is kept at the v4 ~68 px, readable, clean bench.
4. **Jeff slightly large** (~1.16x local adults). Not rescaled.
5. Ghost-leg paving is a little smoother than the surrounding flagstones.
6. y~1160 line is reduced but not fully gone (metric 12.7 vs 6.8 in v4).
7. Bonus item counts were checked on the v3 base plus the changed regions. They were not re-counted tile by tile at full resolution: 1 donut, 1 wand, 1 dance shoes + compact, 1 vacuum, 1 AirPods case, 3 pizza slices.

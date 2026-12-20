# Magic Kingdom · unified-4k-v12 · review (Claude, 2026-12-20 13:45 ET)

Image: `spreads/01-magic-kingdom/unified-4k-v12/spread_01_mk_unified_4k_v12.png` at commit 50cf914.
Evidence: `reviews/unified-4k-v12/claude_NN_*_v10_vs_v12.jpg` (original v10 left or top, v12 right or bottom).

## Verdict

**Big step forward. The crowd repaint worked in eight of ten regions and no key target was touched.**
Not ready for sign-off yet: four small fixes below. Sign-off stays with Jeff, and Meagan gives the final.

## 1. Whole-page crowd verdict (first, at native size)

| Region | v10 | v12 | Notes |
|---|---|---|---|
| 1 awnings / lamp post | abstract | mostly good | Unchanged since v11 touch-up. Five leftovers from the v11 review remain. |
| 2 hub west (Mimi) | abstract | **good** | Faces, hands, feet, a stroller, maps. Mimi untouched. |
| 3 band below castle bridge | abstract | good on the right two thirds | **Left third (about x 1280-1750) is unchanged**: blue blobs and the smeared stall are still there. |
| 4 Fantasyland forecourt | abstract | **good** | Best of the set. |
| 5 villains queue foot | abstract | half done | Left half redrawn well. **Right half (about x 830-1010, y 840-970) unchanged**: teal figure, pink and white blob, stroller shapes. |
| 6 pineapple stand | rough | good | See the hatch artefact in item 3 below. |
| 7 Frontierland dock | abstract | good | **Two new red-and-white striped shirts** (about x 520-550, y 1525-1600 and x 660-690, y 1600-1680). |
| 8 rocket ramp | abstract | **good** | The old striped figure at top left is gone. B6 pizza slice untouched. |
| 9 shop right of Emporium | abstract | drawn | **Four red-and-white striped shirts in a 155 px wide patch.** |
| 10 hub to tavern path | abstract | **good** | |

Outside the ten regions the crowd is unchanged: drawn but generic, acceptable.

## 2. Checks

- Size 3840x2160. No dark rows or columns, no seam.
- Diff vs original v10: 12.5% of the page changed. Diff vs v11: 8.4%.
- **All 19 key boxes: 0 px changed** against both v10 and v11 (F1-F8, B1-B6c, E1-E3). Key is still 19/19 valid. Family scale table unchanged from v10, so not repeated.
- Changes outside the kit mask: 4,796 px, all in two places, both follow-up fixes Grok logged: beside Jeff (x 2800-2880, y 960-1080) and beside the Dole Whip stand (x 240-280, y 1880-2000). No other stray changes.
- Mask edges: no visible tone shift or line break at any region border.
- Follow-up fix beside Jeff: the smudged girl is gone, paving is clean, Jeff is untouched.

## 3. Fixes wanted (small, all inside areas already repainted)

1. **Striped shirts, regions 7 and 9.** Six red-and-white striped shirts were added by the repaint. Recolour each to a plain colour. No red-and-white stripes anywhere on any page.
2. **Hatch artefact at the Dole Whip stand**, about x 250-290, y 1900-1975, between the red-shirt figure and the man with two cones. A grid of fine dark lines was left where the grey blob was removed. Repaint as plain paving.
3. **Region 3 left third**, about x 1280-1750, y 900-1090. Not repainted. Same treatment as the rest of the band.
4. **Region 5 right half**, about x 830-1010, y 840-970. Not repainted.

Optional: the five region 1 leftovers listed in the v11 review.

## 4. One note on sameness

The new figures share one build and one haircut family (brown hair, plain T-shirt, jeans). It reads fine at page size, and it is far better than the blobs. If a later pass adds variety, hats, grey hair, a wheelchair, different heights and a few backpacks would do it.

## Site

Grok pointed the site at v12 and synced. I re-ran the sync and the build: unchanged and clean. The site is serving v12.
The poster in `print/final` and the site download are still built from the original v10. Rebuild only after sign-off.

This was the last check of the 24-hour run Jeff set. Further checks only if Jeff extends.

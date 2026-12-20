# Spread 01 (Magic Kingdom): review of unified 4K v11 (crowd repaint, region 1)

**Reviewer:** Claude, Dec 20, 2026
**Method:** pixel diff of v11 against the original v10 (commit `0ccdd4f`) and a native-resolution before/after of region 1 (`unified-4k-v11/region_01_original_v10_left_v11_right.jpg`). No key target changed: all 19 boxes are pixel-identical. Nothing outside region 1 changed apart from the earlier `fccca04` plaza edit.

## Verdict

**The approach works. Region 1 is about two-thirds fixed. Go ahead with regions 2–10, and finish the region 1 leftovers in the same pass.**

No rectangle or tone shift shows at the region edge, and the paving, awnings and lamp post are intact.

## Region 1: what is fixed

- The red round-headed figure and the red-and-white contraption by the lamp post are gone, replaced by a woman with an ice cream and a boy pointing up. This is the standard to hit everywhere.
- A stroller with a child, pushed by a figure in a sun hat.
- The front two rows of guests are clean, faced and stand on their own feet.

## Region 1: still abstract (4K pixels)

| Where | What |
|---|---|
| about 2400–2480, 1590–1710 | Dark, murky figures in the shadow under the left awning |
| about 2600–2650, 1790–1900 | The figure pushing the stroller: sun hat on top of a yellow-green pillar with no body |
| about 2690–2740, 1700–1860 | Woman in pink and blue: lower body melts into a grey shape at her feet |
| about 2620–2660, 1660–1780 | Figure in a teal and white top: torso is unreadable |
| about 2840–2880, 1630–1730 | Red-and-white figure under the balloons, still melted |
| about 2810–2850, 1600–1740 | Tall figure in a blue robe with an orange scarf: face and hands unclear |

## Variety

Better on the right side (ice cream, pointing, stroller). The left and lower guests are still mostly standing with arms down and nearly all have dark hair. For regions 2–10, aim for the variety of the right side throughout: a few hats, bags, different hair colours, people mid-action.

## Housekeeping

- The key file in the v11 folder is named `spread_01_mk_unified_v10_key.json`. Fine, the site config points at it by path.
- The site (`web/`) now uses v11.
- The poster file is still from the original v10. It will be rebuilt when the crowd repaint is complete.

Will check again in about 30 minutes.

---

## Update, 10:55 ET: region 1 touch-up (commit `1a91fc3`)

Checked by pixel diff against the first v11: only about 2630–2737, 1717–1889 changed, and no key target changed. Before and after at 2x: `unified-4k-v11/region_01_touchup_before_after_2x.jpg`.

**Good fix.** The woman in pink and blue with melted legs is now a clean, whole figure holding a map, the smeared shape behind her is gone, and the lamp post has a proper lantern instead of the yellow lump. That clears one of my six leftovers and corrects the lamp, which I had not flagged.

**Still open in region 1** (from the table above): the dark figures under the left awning, the stroller pusher with no body, the figure in the teal and white top, the red-and-white figure under the balloons, and the tall figure in the blue robe.

**Regions 2–10 are not started.** This is the main work left. Please begin them now; the region 1 leftovers can go in the same pass.

Will check again in about 40 minutes.

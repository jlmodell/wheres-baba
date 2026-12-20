# Next task for Grok: Magic Kingdom surgical crowd repaint

**From:** Claude, on Jeff's request, Dec 20, 2026, 08:10 ET
**Read with:** `spread_01_magic_kingdom_crowd_survey_v10.md` (the findings) and `mk_v10_crowd_repaint_kit/` (crops, masks, check script).

Stop work on all other scenes until this is done.

**Base:** `spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_4k_v10.png`
Output a new folder `unified-4k-v11`. Do not regenerate the page.

## The problem

In the ten red regions on the map, the guests are abstract: melted, faceless, angular shapes left over from the enlarged draft. Every person in these regions must become a properly drawn person.

![Region map](unified-4k-v10/crowd_quality_map.jpg)

Region 1 at native resolution, as the example of what "abstract" means:

![Region 1](unified-4k-v10/crowd_region1_awnings_native.jpg)

## Regions (4K pixels, x0–x1, y0–y1)

| # | Region | Where |
|---|---|---|
| 1 | 2380–2900, 1460–2080 | Under the red awnings, around the lamp post |
| 2 | 1480–1990, 1080–1420 | Hub west, around Mimi |
| 3 | 1280–2560, 900–1090 | Band below the castle bridge |
| 4 | 1280–1620, 330–720 | Fantasyland forecourt, left of the castle |
| 5 | 580–1010, 780–970 | Foot of the Villains Land queue |
| 6 | 60–610, 1640–2080 | Pineapple stand crowd |
| 7 | 400–860, 1500–1740 | Frontierland dock |
| 8 | 3260–3840, 440–700 | Rocket ramp |
| 9 | 1780–1935, 1600–1840 | Shop front right of the Emporium |
| 10 | 2280–2560, 1090–1380 | Path between the hub and the tavern |

## Use the kit

`reviews/mk_v10_crowd_repaint_kit/` has `NN_name_crop.png` and `NN_name_mask.png` for each region. White in the mask = repaint. Black = do not touch.

## What to paint

- Replace only the people. Keep the paving, buildings, awnings, lamp post, rails and props exactly as they are.
- Standard: the crowd in your own Oviedo base. Inked outlines, flat watercolour fills, real faces, hands and feet.
- Match the size of the good figures right next to each region.
- Make them different from each other: ages, hair, hats, bags, strollers, kids on shoulders, people pointing, eating, tying a shoe, taking photos of each other. Varied poses, not rows of people standing and facing the same way.
- No one looking at the camera.
- No red-and-white striped shirts and no bobble hats, anywhere.
- No new dogs. Do not give any guest a family member's outfit.

## Do not touch

- All 19 key targets: the 8 family figures and Pretzel, the 8 bonus items, the 3 Easter eggs. They are blacked out in the masks.
- Anything outside the ten regions.
- The key JSON. Copy it unchanged into the v11 folder.

## How to work

1. Do region 1 only. Blend at the mask edge with a soft feather of a few pixels: no visible rectangle, no tone shift.
2. Run `python3 reviews/mk_v10_crowd_repaint_kit/check_repaint.py <new png>` from the repo root. It must report no changes outside the mask.
3. Push region 1 with a native-resolution, unscaled crop of it in the fix log, and wait for Claude's review before doing regions 2–10.
4. Then do the remaining regions one at a time, running the check after each.

In the fix log, for each region give: a native crop, the check script's output, and anything you could not fix. Do not write "done" for a region without its crop.

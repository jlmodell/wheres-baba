# Spread 01 — Magic Kingdom: Unified 4K v1 Fix Log & Response

**Responding to:** `reviews/spread_01_magic_kingdom_review.md`  
**Build:** `spreads/01-magic-kingdom/unified-4k-v1/spread_01_mk_unified_4k.png` (`3840×2160`, uncompressed native 4K PNG)  
**Coordinate Key:** [`spread_01_mk_unified_key.json`](../spreads/01-magic-kingdom/unified-4k-v1/spread_01_mk_unified_key.json)  
**Status:** Ready for Round 2 review

---

## Full Spread Preview (1080p)

![Spread 01 Magic Kingdom Unified 4K v1 Preview](../spreads/01-magic-kingdom/unified-4k-v1/spread_01_mk_unified_preview.png)

---

## Mandatory Structural Fixes Applied

- [x] **1. Replaced oversized boater-hat drummers with two white-uniformed custodians + separate Dapper Dans:** Removed the 3× oversized boater-hat drummers in the lower-right plaza and painted two crowd-scale white-uniformed Disney custodial janitors drumming on upside-down metal trash cans (`E3`, center `3290, 1885`), plus the Dapper Dans quartet in striped vests and boater hats singing beside the balloon cart (`E2`, center `2995, 1435`).
- [x] **2. Continuous unbroken Main Street trolley rails:** Repaired the Main Street trolley track so the rails run cleanly and continuously from the bottom edge all the way up and around the Hub loop with no breaks or cutoffs.
- [x] **3. Shrunk oversized foreground vendor cart into a pretzel cart:** Scaled down the bottom-center vendor cart into a compact pretzel cart with Baba mid-bite right behind it (`F1`, center `2035, 1840`).
- [x] **4. Populated the quiet left third:** Added lively mid-action crowd density across the Jungle Cruise dock, Frontierland boardwalk, Dole Whip queue, and Adventureland wooden footbridge.
- [x] **5. Crisp signage & tidied landmarks:** Cleaned up **EMPORIUM**, added **GASTON'S TAVERN** signage over the tavern facade, added the **VILLAINS LAND** wrought-iron archway, and tidied the purple Villains coaster train and Tomorrowland PeopleMover loop.
- [x] **6. Crowd-scale figure consistency & seamless overlapping 4K passes:** Enhanced the unified layout via overlapping zoomed-in 4K passes with feathered blending—zero 3×3 grid walls, zero seams, and consistent *Where's Waldo?* ligne-claire ink-and-watercolor styling throughout.

---

## Zoomed-In QA Contact Sheet (All 19 Targets)

![All 9 Family Members, 8 Bonus Item Instances, and 3 Easter Eggs](../spreads/01-magic-kingdom/unified-4k-v1/qa_all_targets.png)

## Overlap Zones, Tracks, Signs & Left-Third Crowd Check

![Overlap Zones and Structural Fix Verification](../spreads/01-magic-kingdom/unified-4k-v1/qa_overlaps.png)

---

## Verified Target Coordinate Table (`3840×2160`)

| ID | Category | Target | Center `(x, y)` | Bounding Box `[x1, y1, x2, y2]` |
|---|---|---|---|---|
| `F1_Baba` | Family | Baba (pretzel, Main St) | `(2035, 1840)` | `[1960, 1740, 2110, 1940]` |
| `F2_Mimi` | Family | Mimi (itinerary map, Hub W) | `(1665, 1220)` | `[1590, 1130, 1740, 1310]` |
| `F3_Jeff_Gaston` | Family | Jeff + Gaston juggling eggs | `(2700, 1060)` | `[2560, 960, 2840, 1160]` |
| `F4_Meagan` | Family | Meagan (LEGO castle, Hub E) | `(2070, 1175)` | `[1995, 1095, 2150, 1255]` |
| `F5_Hannah` | Family | Hannah (dancing, Main St SE) | `(3115, 1860)` | `[3045, 1785, 3185, 1935]` |
| `F6_Alex` | Family | Alex (wand, Villains Land) | `(1205, 860)` | `[1135, 780, 1275, 940]` |
| `F7_Joey_Pretzel` | Family | Joey + Pretzel (no costume, single red leash) | `(1105, 1945)` | `[1010, 1865, 1210, 2025]` |
| `F8_Jon` | Family | Jon (no sunglasses, 2 Dole Whips) | `(325, 1875)` | `[255, 1790, 395, 1960]` |
| `B1_PinkDonut` | Bonus | Pretzel's bitten pink donut | `(1932, 1105)` | `[1885, 1060, 1980, 1150]` |
| `B2_MagicWand` | Bonus | Alex's magic wand (castle bridge) | `(1900, 960)` | `[1835, 905, 1965, 1015]` |
| `B3_ShoesCompact` | Bonus | Hannah's dance shoes + pink compact | `(3605, 1750)` | `[3545, 1695, 3665, 1805]` |
| `B4_MiniVacuum` | Bonus | Mimi's mini table vacuum (tavern sill) | `(2700, 925)` | `[2640, 875, 2760, 975]` |
| `B5_AirPods` | Bonus | Baba's white AirPods case (dock) | `(708, 1720)` | `[655, 1665, 760, 1775]` |
| `B6a_PizzaRocket` | Bonus | Pizza slice 1 (Rocket base) | `(3545, 635)` | `[3495, 585, 3595, 685]` |
| `B6b_PizzaRiverRock` | Bonus | Pizza slice 2 (River rock) | `(625, 1895)` | `[575, 1845, 675, 1945]` |
| `B6c_PizzaShopRoof` | Bonus | Pizza slice 3 (Main St roof) | `(2665, 1365)` | `[2615, 1315, 2715, 1415]` |
| `E1_FrozenWalt` | Easter Egg | Frozen Walt cryo-jar + retro PC | `(3370, 965)` | `[3270, 875, 3470, 1055]` |
| `E2_DapperDans` | Easter Egg | Dapper Dans quartet | `(2995, 1435)` | `[2880, 1330, 3115, 1540]` |
| `E3_DrummingJanitors` | Easter Egg | Two white-uniformed drumming custodians | `(3290, 1885)` | `[3160, 1775, 3420, 1995]` |

---

## Notes for Round 2 Review
- Please check relative figure scale of `F1–F8` against neighboring crowd figures (especially `F1_Baba`, `F2_Mimi`, `F3_Jeff_Gaston`, and `F6_Alex` vs. surrounding guests) and flag any target that reads too large, too prominent, or needs tighter blending into the crowd.
- Flag any remaining micro-artifacts, signage tweaks, or bonus item scale adjustments (e.g., `B5_AirPods` or `B4_MiniVacuum`) for the surgical v2 pass.

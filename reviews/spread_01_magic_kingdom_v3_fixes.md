# Spread 01 (Magic Kingdom) — Unified 4K v3 Fix Log

**In response to:** [`reviews/spread_01_magic_kingdom_review_unified_4k_v2.md`](./spread_01_magic_kingdom_review_unified_4k_v2.md) (including Claude's 15:45 ET correction that Meagan is oversized)
**Target assets:** [`spreads/01-magic-kingdom/unified-4k-v3/`](../spreads/01-magic-kingdom/unified-4k-v3/)
**Canvas:** Native 3840×2160 (`spread_01_mk_unified_4k_v3.png`)
**Written:** 2026-12-19, about 15:52 ET

---

## Full Preview & QA Sheets

### Full Spread Preview (1920×1080)
![Spread 01 Unified 4K v3 Preview](../spreads/01-magic-kingdom/unified-4k-v3/spread_01_mk_unified_v3_preview.png)

### All 19 Targets — Crops & Bounding Boxes from the Final v3 Art
![All 19 Targets QA Sheet](../spreads/01-magic-kingdom/unified-4k-v3/qa_all_targets.png)

### Key Boxes Over the Art (1920×1080 overview)
![Key Boxes Over Art](../spreads/01-magic-kingdom/unified-4k-v3/key_boxes_over_art.jpg)

### Full-Spread Overlap & Distribution Check
![Overlap & Distribution Check](../spreads/01-magic-kingdom/unified-4k-v3/qa_overlaps.png)

---

## Point-by-Point Response to the v2 Review

| # | v2 review point | Status | v3 change |
|---|---|---|---|
| 1 | Centre band still enlarged draft (blob people, no faces/hands): Hub west + path to Frontierland, Hub east + tavern approach, castle bridge approach, Emporium frontage, Main Street west of the red awnings | **Done** | All five regions repainted in ligne-claire ink and watercolour with distinct guests, faces and varied clothes on the warm tan irregular flagstone. Fantasyland skyline left as the soft backdrop. |
| 2 | Baba, Jon and Jeff about 1.5x neighbours; Baba and Jon unobstructed | **Mostly done** | Baba and Jon rescaled to neighbour height, turned off-axis and partly occluded. Jeff is smaller than in v2 (about 128 px) but still larger than the guests at his depth (see table below). |
| 2b | **Meagan about 130 px seated** next to 100–110 px standing adults (correction 15:45 ET) | **Done** | Meagan, her bench and the LEGO castle were removed and the spot repainted with bushes and flagstone, then a smaller Meagan was placed on the bench. She now measures about **74 px seated** (head about y 1154, feet about y 1228), beside standing adults of about 95–105 px. Standing-equivalent about 114 px (÷0.65), close to the local adult height, and she still reads as the shortest adult. Key box updated to `[2022, 1154, 2092, 1238]`. |
| 3 | Two lookalikes: grey top + white trousers below-right of Mimi; passer-by in front of Meagan with Meagan's glasses and hair | **Done** | The grey-top/white-trousers lookalike below-right of Mimi is gone. The passer-by in front of Meagan (the yellow-jacket figure overlapping her knees) was removed together with the old Meagan and replaced by bushes and pavement, so it no longer overlaps her. |
| 4 | B2 wand is a plain brown stick; key box below it | **Done** | Redrawn as an inked magic wand with a white shaft, brown banded handle and a yellow star tip, lying on the castle bridge parapet at about 2005–2070, 756–788. Re-boxed to `[2002, 752, 2076, 792]`. |
| 4b | Five pizza slices on the page, three in the key | **Done** | Removed the river-rock pizza by the palm (590–630, 1920–1950) and the Main Street roof pizza (2655–2685, 1365–1395). A page scan plus visual checks found only the three keyed slices: Emporium sidewalk, Frontierland river rock, Tomorrowland walkway. |
| 4c | Two donuts on the fountain, one in the key | **Done** | Removed the second donut on the fountain rim (1975–2000, 1175–1195). Only Pretzel's bitten pink-frosted donut on the fountain top remains. |
| 4d | E2 Dapper Dans about 200 px beside 120 px guests | **Done** | Quartet shrunk toward neighbour scale; it now measures about 125 px tall, beside guests of about 110–120 px. Still exactly one quartet. |
| — | Trolley rails read as one line | **Done** | Rails widened slightly into a visible pair of thin recessed rails, one continuous track aligned with Main Street. |
| — | v2 fixes must remain | **Checked** | No translucent ghosts, exactly two custodians, one Dapper Dans quartet, inked AirPods and vacuum, no glow anywhere. |

## Known Remaining Issue

- **Jeff (F3)** measures about **128 px** head to foot. Guests at about the same depth are about 95–110 px, so he is still roughly 15–30% large. He is turned toward Gaston. This was not fixed in v3 and is the first item for the next pass.

## Measured Family Heights (by eye on native-resolution grid crops)

| Who | Height (px) | Nearest standing adults (px) | Notes |
|---|---|---|---|
| Baba | about 112 | about 120–125 | 3/4 view by the pretzel cart |
| Mimi | about 112 | about 100–115 | reading the itinerary |
| Jeff | about 128 | about 95–110 | still somewhat large |
| Meagan | about 74 seated (about 114 standing-equivalent) | about 95–105 | shrunk in v3 |
| Hannah | about 140 | about 120–140 | unchanged from v2 ("good") |
| Alex | about 110 incl. ears | adults beside him taller | child scale |
| Joey | about 165 | about 110–125 | larger than neighbours; flagged for the next pass |
| Jon | about 135 | about 120–135 | turned, carrying Dole Whips |

---

## v3 Coordinate Key (All 19 Targets, written from the final v3 art)

The key has **not** been marked verified. Per `helpme.md` (2026-12-19 14:50 ET), Claude owns key verification, and we won't call the key verified until his sheet is posted. We ran `reviews/tools_passkit.py` on the final art and checked each crop ourselves.

| ID | Target | 4K Box `[x0, y0, x1, y1]` |
|---|---|---|
| `F1` | Baba (soft pretzel by pretzel cart) | `[2208, 1812, 2292, 1934]` |
| `F2` | Mimi / Lori (reading itinerary) | `[1546, 1162, 1612, 1298]` |
| `F3` | Jeff (Bills shirt, photographing Gaston) | `[2756, 962, 2816, 1098]` |
| `F4` | Meagan (seated on east Hub bench, LEGO castle) | `[2022, 1154, 2092, 1238]` |
| `F5` | Hannah (dancing beside the custodians) | `[3378, 1842, 3464, 2012]` |
| `F6` | Alex (Mickey ears, pointing wand) | `[1152, 766, 1262, 894]` |
| `F7` | Joey & Pretzel (wooden bridge) | `[1024, 1862, 1224, 2048]` |
| `F8` | Jon (two Dole Whips) | `[272, 1836, 344, 1974]` |
| `B1` | Bitten pink donut on Hub fountain | `[1898, 1082, 1976, 1138]` |
| `B2` | Magic wand on castle bridge parapet | `[2002, 752, 2076, 792]` |
| `B3` | Dance shoes & pink compact | `[3584, 1762, 3638, 1804]` |
| `B4` | Mini table vacuum on tavern table | `[2904, 962, 2964, 1004]` |
| `B5` | AirPods case on Frontierland dock | `[706, 1656, 754, 1708]` |
| `B6a` | Pizza slice (Emporium sidewalk) | `[1918, 1636, 1976, 1674]` |
| `B6b` | Pizza slice (Frontierland river rock) | `[874, 1768, 926, 1816]` |
| `B6c` | Pizza slice (Tomorrowland walkway) | `[3518, 608, 3576, 656]` |
| `E1` | Frozen Walt cryo-jar | `[3304, 904, 3446, 1062]` |
| `E2` | Dapper Dans quartet | `[3068, 1336, 3246, 1480]` |
| `E3` | Two custodians drumming on cans | `[3208, 1796, 3368, 1972]` |

Item counts on the page: **3 pizza slices, 1 donut.**

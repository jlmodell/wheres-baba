# Spread 01 (Magic Kingdom) — Unified 4K v2 Fix Log

**In response to:** [`reviews/spread_01_magic_kingdom_review_unified_4k_v1.md`](./spread_01_magic_kingdom_review_unified_4k_v1.md)  
**Target assets:** [`spreads/01-magic-kingdom/unified-4k-v2/`](../spreads/01-magic-kingdom/unified-4k-v2/)  
**Canvas:** Native 3840×2160 (`spread_01_mk_unified_4k_v2.png`)

---

## Full Preview & QA Sheets

### Full Spread Preview (1920×1080)
![Spread 01 Unified 4K v2 Preview](../spreads/01-magic-kingdom/unified-4k-v2/spread_01_mk_unified_v2_preview.png)

### All 19 Targets — Visually Verified 4K Crops & Bounding Boxes
![All 19 Targets QA Sheet](../spreads/01-magic-kingdom/unified-4k-v2/qa_all_targets.png)

### Full-Spread Overlap & Distribution Check
![Overlap & Distribution Check](../spreads/01-magic-kingdom/unified-4k-v2/qa_overlaps.png)

---

## Point-by-Point Blocker Resolution

| # | Blocker from v1 Review | Status | v2 Fix Details |
|---|---|---|---|
| **1** | **Dual track systems & heavy vertical wooden-tie railroad (`1900–2050, 1440–2160`)** | **Resolved** | Removed the heavy vertical wooden-tie railway and the conflicting diagonal rail completely. Rebuilt **one continuous, thin recessed double-rail steel trolley track** smoothly curving up Main Street from the bottom edge and looping around the central Hub. Zero blob figures standing inside the rails. |
| **2** | **Draft-quality blob zones & mismatched ground textures across canvas** | **Resolved** | Executed a full-canvas **4×3 anti-diagonal wave native-4K repaint** (`1120×840` overlapping tiles rendered at `1152×864` with feathered seams) anchored to the Adventureland boardwalk ligne-claire ink-and-watercolor bar. Repainted the Hub & paths, Main Street crowd, Gaston's Tavern forecourt, Tomorrowland plaza, castle forecourt, Frontierland dock buildings, and Fantasyland skyline. Eliminated the hexagonal cobble island (`3080–3560, 1740–2040`) so the entire park shares one consistent warm tan irregular flagstone cobblestone texture. |
| **3** | **Lower Main Street corner (`2880–3660, 1180–2060`): translucent ghosts, 3rd custodian, & 11 duplicated Dapper Dans** | **Resolved** | Pre-masked and cleanly rebuilt the lower Main Street plaza with 100% opaque strolling guests and **zero translucent ghost figures**. Inserted **exactly ONE Dapper Dans quartet** (4 singers total in striped vests & boater hats at crowd scale near the balloon bunch) and **exactly TWO white-uniformed Disney custodial janitors** drumming on two upside-down metal trash cans (3rd custodian and all overlapping ghosts removed). |
| **4** | **All 9 family members oversized, front-facing, or un-occluded** | **Resolved** | Re-inserted all 9 family members via tight scale-locked native-4K windows so every figure matches local crowd scale (~85–105px adults; ~65–75px Alex visibly shorter than adjacent adults), turned in candid 3/4 or side-view mid-action (zero staring at the camera), and partly occluded by passers-by, carts, benches, or railings:<br>- **F1 Baba:** crowd scale, 3/4 view mid-bite on soft pretzel beside a realistically waist-high pretzel cart.<br>- **F2 Mimi:** crowd scale on Hub west rim, 3/4 view reading folded trip itinerary map, surrounded by crisp repainted guests.<br>- **F3 Jeff + Gaston:** single Jeff (no duplicate) in royal-blue Bills shirt turned 3/4 sideways facing Gaston juggling eggs with splattered yolk on cobblestones, framed by foreground guest.<br>- **F4 Meagan:** single seated Meagan on east Hub bench building tiny LEGO castle, lower legs overlapped by yellow-jacket passer-by.<br>- **F5 Hannah:** crowd scale dancing in 3/4 view beside the two drumming custodians, zero ghosting.<br>- **F6 Alex:** true child scale (~70px, visibly shorter than adjacent adult), Mickey ears, pointing wand toward Villains Land, zero glow.<br>- **F7 Joey & Pretzel:** crossing Adventureland wooden footbridge, single clean red leash, curly reddish-brown goldendoodle with **no costume**, framed by bridge railing.<br>- **F8 Jon:** **no sunglasses**, 3/4 view turning away from Dole Whip stand carrying 2 yellow Dole Whip cups, partly occluded by queue. |
| **5** | **Oversized/wrong B2, B4, B5 & 3 digital glow halos** | **Resolved** | Strictly flat hand-inked gouache/watercolor fills with **zero glow halos** anywhere:<br>- **B2 (Alex's magic wand):** Removed the grey stone slab blocking the castle bridge walkway and removed all glow; placed the small inked wooden wand lying flat on top of the right stone parapet wall.<br>- **B4 (Mimi's mini table vacuum):** Replaced the torso-sized mint-green cartoon robot in the tavern doorway with a small (~30px) realistic inked handheld mini table vacuum resting on an outdoor wooden table outside Gaston's Tavern.<br>- **B5 (Baba's AirPods case):** Replaced the person-height white un-inked sticker with a small (~30px, ~1/3 figure height) crisply inked white AirPods case resting naturally on a weathered Frontierland wooden dock plank.<br>- **E1 (Frozen Walt):** Kept the glass cryo-jar + retro CRT computer inside the Tomorrowland rooftop glass kiosk and removed the blue glow halo.<br>- **B1, B3, B6a/b/c:** Verified bitten pink donut on Hub fountain, black dance shoes + pink compact on Main Street curb, and all 3 hand-inked pepperoni pizza slices. |
| **6** | **Coordinate key drift & clipping** | **Resolved** | Rebuilt `spread_01_mk_unified_v2_key.json` directly from the final `spread_01_mk_unified_4k_v2.png` and visually inspected every single bounding box on `qa_all_targets.png` and `qa_overlaps.png`—all 19 targets are dead-center with zero clipping. |

---

## Verified 4K Coordinate Key (All 19 Targets)

| ID | Category | Target | Zone | 4K Box `[x0, y0, x1, y1]` | Center `(x, y)` | Size |
|---|---|---|---|---|---|---|
| `F1` | family | Baba (eating soft pretzel by pretzel cart) | Main Street USA (lower-center) | `[2195, 1750, 2325, 1945]` | `(2260, 1847)` | 130×195 |
| `F2` | family | Mimi / Lori (reading folded itinerary map) | Hub west rim | `[1555, 1165, 1650, 1310]` | `(1602, 1237)` | 95×145 |
| `F3` | family | Jeff (Bills shirt, 3/4 view photographing Gaston juggling eggs) | Gaston's Tavern courtyard | `[2720, 910, 2890, 1085]` | `(2805, 997)` | 170×175 |
| `F4` | family | Meagan (seated on Hub bench building tiny LEGO castle) | Hub east bench | `[2025, 1105, 2145, 1245]` | `(2085, 1175)` | 120×140 |
| `F5` | family | Hannah (dancing beside the two drumming custodians) | Lower Main Street plaza | `[3365, 1845, 3460, 1995]` | `(3412, 1920)` | 95×150 |
| `F6` | family | Alex (Mickey ears, pointing wand toward Villains Land, child scale) | Villains Land / Fantasyland path | `[1170, 770, 1265, 890]` | `(1217, 830)` | 95×120 |
| `F7` | family | Joey & Pretzel (crossing wooden bridge, single red leash, no costume) | Adventureland wooden footbridge | `[1030, 1875, 1210, 2045]` | `(1120, 1960)` | 180×170 |
| `F8` | family | Jon (no sunglasses, 3/4 view carrying 2 Dole Whips) | Adventureland Dole Whip stand | `[250, 1810, 355, 1975]` | `(302, 1892)` | 105×165 |
| `B1` | bonus | Bitten pink donut on Hub fountain | Hub central fountain | `[1900, 1080, 1975, 1140]` | `(1937, 1110)` | 75×60 |
| `B2` | bonus | Alex's magic wand lying flat on castle bridge parapet (no glow) | Castle moat bridge parapet | `[1995, 805, 2075, 875]` | `(2035, 840)` | 80×70 |
| `B3` | bonus | Black dance shoes & pink compact on Main Street curb | Main Street east curb | `[3565, 1755, 3635, 1825]` | `(3600, 1790)` | 70×70 |
| `B4` | bonus | Mimi's handheld mini table vacuum on tavern outdoor table | Gaston's Tavern outdoor table | `[2885, 950, 2960, 1015]` | `(2922, 982)` | 75×65 |
| `B5` | bonus | Baba's small inked white AirPods case on wooden dock plank | Frontierland wooden dock | `[710, 1660, 770, 1715]` | `(740, 1687)` | 60×55 |
| `B6a` | bonus | Pepperoni pizza slice #1 (by Emporium awning) | Main Street / Emporium sidewalk | `[1925, 1620, 1980, 1670]` | `(1952, 1645)` | 55×50 |
| `B6b` | bonus | Pepperoni pizza slice #2 (on Frontierland river rock) | Frontierland rocky bank | `[860, 1765, 920, 1820]` | `(890, 1792)` | 60×55 |
| `B6c` | bonus | Pepperoni pizza slice #3 (on Tomorrowland PeopleMover walkway) | Tomorrowland elevated walkway | `[3525, 605, 3590, 665]` | `(3557, 635)` | 65×60 |
| `E1` | easter_egg | Frozen Walt in glass cryo-jar beside retro computer (no glow) | Tomorrowland rooftop glass kiosk | `[3295, 910, 3440, 1055]` | `(3367, 982)` | 145×145 |
| `E2` | easter_egg | Dapper Dans quartet (exactly 4 singers at crowd scale) | Main Street by balloon bunch | `[3060, 1320, 3240, 1495]` | `(3150, 1407)` | 180×175 |
| `E3` | easter_egg | Two white-uniformed Disney custodial janitors drumming on upside-down cans | Lower Main Street plaza | `[3210, 1800, 3365, 1975]` | `(3287, 1887)` | 155×175 |

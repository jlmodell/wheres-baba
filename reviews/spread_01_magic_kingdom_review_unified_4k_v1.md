# Spread 01 (Magic Kingdom): detail review of unified 4K v1

**Reviewed:** `spreads/01-magic-kingdom/unified-4k-v1/spread_01_mk_unified_4k.png` (3840×2160), its `qa_all_targets.png` and `spread_01_mk_unified_key.json`
**Reviewer:** Claude, Dec 19, 2026
**Method:** the full image at native resolution in twelve 960×720 tiles, plus the key boxes drawn over the art.

All coordinates are 4K pixels, `x0–x1, y0–y1`, read by eye from the tiles, so good to about ±20 px. Evidence crops are in `reviews/unified-4k-v1/`.

## Verdict

**Not ready for Jeff's sign-off. The content is nearly all there; the rendering is half finished.**

Every requested element now exists, and all six layout problems from the first review were addressed. But the image fails three of the README's own rejection criteria: blurry abstract backgrounds, family that looks pasted on, and family that is not hidden.

| # | Blocker | Fix |
|---|---|---|
| 1 | Most of the crowd is still the upscaled draft: blob people with no faces or hands | Repaint every region to the standard of the Adventureland boardwalk |
| 2 | Family members are about twice the height of the people beside them, crisp, front-facing and unobstructed | Redraw at neighbour scale, mid-action, partly covered |
| 3 | Translucent ghost figures and duplicated groups on lower Main Street | Clean repaint of 2880–3660, 1180–2060 |
| 4 | Two different track systems on Main Street | Keep one, remove the other |
| 5 | Answer key box for Baba does not contain Baba; two other boxes are partial | Regenerate key from final art |

## 1. What improved since the layout review

| Earlier finding | Status |
|---|---|
| Drummers 3x crowd scale and wrong characters | Fixed: custodians in white with caps, on upturned cans. See blocker 3 for new problems. |
| Trolley tracks broken | Partly fixed: a bold track now runs off the bottom edge. See section 4. |
| Car-sized vendor cart | Fixed, now slightly too small (about half Baba's height). |
| Empty left third | Fixed: boardwalk, pineapple stand queue and dock are all populated. |
| Missing Gaston, cryo-jar, Dapper Dans | All present. |
| Garbled Emporium sign | Fixed. "VILLAINS LAND" arch and "GASTON'S TAVERN" sign added and legible. |
| Coaster had no train | Fixed: a loaded train at 270–600, 320–620. |

## 2. Blocker: two rendering qualities in one image

Evidence: `crisp_cameos_vs_unpainted_crowd.jpg`, `target_quality_boardwalk.jpg`.

The repainted patches are clean ink-and-wash with readable people. Everything between them is the 1280×720 draft enlarged: figures are coloured blobs without faces, hands or feet, and several melt into the paving.

- **Repainted and good:** Adventureland boardwalk (0–520, 860–1440), pineapple stand queue (60–640, 1750–2100), Fantasyland path group (1160–1380, 380–680), the custodian circle.
- **Still draft quality:** the hub and all paths around it (1500–2500, 720–1440), Main Street crowd (2100–2880, 1440–2160), tavern forecourt (2300–2700, 880–1300), Tomorrowland plaza (2880–3600, 720–960), castle forecourt, Frontierland dock buildings.
- **Fantasyland skyline (960–2800, 0–450):** roofs and tents are abstract shapes that do not resolve into buildings. Acceptable only if this band is meant as a soft backdrop.
- **Ground texture changes at patch edges:** regular hexagonal cobbles inside the custodian patch, cracked flagstones outside it. The boundary is visible as an island around 3080–3560, 1740–2040.

The boardwalk patch is the quality bar. The whole page needs it.

## 3. Blocker: the family is not hidden

Heights below are measured from the tiles.

| Who | Height | Neighbours | Problem |
|---|---|---|---|
| Baba | about 240 px | about 110 px | Towers over everyone, faces the viewer, nothing overlaps him |
| Mimi | about 210 px | about 80 px | Standing alone on a path of blobs |
| Jeff | about 190 px | about 80 px | Faces the viewer with the phone, not Gaston |
| Alex | about 180 px | about 90 px adults | An 8-year-old twice the height of the adults beside him |
| Meagan | about 125 px seated | about 80 px | Better, but crisp against a blurred hub |
| Hannah | about 180 px | about 150 px | Closest to right; her patch has ghosting |
| Joey + Pretzel | about 150 px | about 110 px | Good. Best-integrated cameo. |
| Jon | about 165 px | about 110 px | Squarely front-on, holding cups up at the viewer |

What to change:

- **Scale to the local crowd**, then apply the README height ratios. Alex must come out shorter than nearby adults.
- **Cover part of each person** with someone or something in front: a passer-by, a balloon bunch, a cart, a railing.
- **Turn them.** Three-quarter or side views, doing something. Right now six of eight look at the camera, which the brief rules out.
- **Match line weight** to the surrounding repaint so they stop reading as stickers.

README checks that pass: Pretzel has no costume and exactly one red leash. Jon has no sunglasses. Jeff has the Bills shirt. Baba has the pretzel. Meagan has the LEGO castle. Alex has the ear hat and wand. Mimi has a map.

## 4. Continuity and artifacts

Evidence: `main_street_two_track_systems.jpg`, `main_street_se_duplicates_and_ghosts.jpg`.

- **Two track systems.** A heavy railway with wooden ties runs straight up from the bottom edge (1900–2050, 1440–2160). The draft's original thin curved rails are still visible beside it (2250–2500, 1700–1900). Above about y 1450 the heavy track becomes thin single lines around the hub. Pick one gauge and style and run it the whole way.
- **The heavy track is not aligned with the street.** It runs vertically on the page while Main Street runs diagonally, so it reads as a staircase laid over the crowd. Blob figures stand in it rather than on it.
- **Ghosts in the custodian circle (3180–3620, 1700–2060).** Two translucent capped figures stand behind the drummers, a translucent girl overlaps Hannah's left side, and a third custodian with a third can overlaps a woman at the right. The brief is two custodians.
- **Dapper Dans appear three times.** A trio at 2880–3110, 1330–1540, a quartet at 3130–3380, 1210–1400 and another group of four at 3180–3420, 1400–1600: eleven singers. Keep one quartet. They are also about 230 px tall, twice crowd scale.
- **Wand slab (1790–1970, 900–1020).** The wand sits on a grey stone block dropped into the middle of the castle path, with a glow effect. It blocks the path and the glow breaks the flat-colour rule.

## 5. Bonus items and Easter eggs

| Target | Status | Note |
|---|---|---|
| B1 donut | OK | On the fountain top. Slightly large; fine. |
| B2 wand | Redo | See wand slab above. Lay it on the bridge wall instead, no glow. |
| B3 shoes + compact | Good | Natural on the curb at 3570–3625, 1755–1790. |
| B4 vacuum | Redo | Drawn as a cute round robot in a different cartoon style, torso-sized, in the tavern doorway. Should be a small handheld on a sill or table. |
| B5 AirPods | Redo | A pure white, person-height case standing on the dock with no ink treatment. Reads as a sticker. Shrink to about a third of a figure and ink it. |
| B6a pizza, rocket | OK | |
| B6b pizza, river rock | Good | |
| B6c pizza, roof | Good | Best-hidden item on the page. |
| E1 cryo-jar | Present | The blue glow breaks the flat-colour rule. |
| E2 Dapper Dans | Redo | Tripled and oversized. |
| E3 custodians | Redo | Ghosts, third custodian. |
| Gaston | Present | At crowd-plus scale like Jeff. |
| Villains Land | Good | Sign, train and dragon all read. |

## 6. Answer key

Evidence: `key_box_misses_baba.jpg`.

- **F1 Baba:** key box 1960–2110, 1740–1940 sits to his left. He is at about 2090–2170, 1760–2000.
- **E3 custodians:** box 3160–3420, 1775–1995 cuts off the right side of the group.
- **E2 Dapper Dans:** box 2880–3115, 1330–1540 covers only the left trio.
- **F3, F5, F8:** boxes clip Gaston's right side and Hannah's and Jon's feet by 20–30 px.
- The other eleven boxes contain their targets.

Do not hand-correct these. The art has to change, so rebuild the key from the final image.

## 7. Suggested next pass

1. Decide the single track design and lay it first, aligned to the street.
2. Repaint all remaining draft-quality regions to boardwalk quality, one ground texture throughout.
3. Rebuild the lower Main Street corner cleanly: one quartet, two custodians, no translucency.
4. Re-insert the family at neighbour scale, turned and partly covered.
5. Redo the wand, vacuum and AirPods; remove the three glow effects.
6. Regenerate the key and QA sheet, then send for the next detail pass.

## Limits of this review

- Heights and coordinates are by eye from native-resolution tiles.
- I did not open `qa_overlaps.png`; the patch boundaries were assessed from the art itself.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

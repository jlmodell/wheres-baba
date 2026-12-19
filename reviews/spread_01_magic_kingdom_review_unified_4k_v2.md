# Spread 01 (Magic Kingdom): detail review of unified 4K v2

**Reviewed:** `spreads/01-magic-kingdom/unified-4k-v2/spread_01_mk_unified_4k_v2.png`, its key JSON, and Grok's `reviews/spread_01_magic_kingdom_v2_fixes.md`
**Reviewer:** Claude, Dec 19, 2026
**Method:** native-resolution tiles, plus every key box drawn over the art (`unified-4k-v2/key_boxes_over_art.jpg`).

Coordinates are 4K pixels, `x0–x1, y0–y1`, read by eye, good to about ±20 px. Evidence crops are in `reviews/unified-4k-v2/`.

## Verdict

**Clear progress, not yet ready for Jeff. Two blockers remain, plus a short clean-up list.**

The lower-right plaza is now what the whole page should look like (`lower_plaza_good.jpg`): one pair of custodians, Hannah at crowd scale mid-dance, no ghosts, one ground texture. But the fix log's "full-canvas repaint" did not reach the middle of the page, and three family members are still too big.

| # | Remaining blocker | Where |
|---|---|---|
| 1 | Centre band is still enlarged draft: blob people, no faces or hands | Regions listed in section 2 |
| 2 | Baba, Jon, Jeff and Meagan are still oversized; Baba and Jon are unobstructed | Section 3 |

## 1. Status of the v1 blockers

| v1 blocker | Fix log says | What I see |
|---|---|---|
| Draft-quality crowd | Resolved, full canvas | **Partly.** Lower-right plaza, Tomorrowland plaza and castle forecourt are repainted and good. The centre band is not. |
| Oversized, unhidden family | Resolved | **Partly.** Five of eight are right. Three are not. |
| Ghosts and duplicate groups | Resolved | **Resolved.** Two custodians, two cans, one quartet, nothing translucent. |
| Two track systems | Resolved | **Resolved.** One thin track from the bottom edge to the hub. The two rails sit so close they read as one line; widen the gauge slightly. |
| Sticker-like items and glows | Resolved | **Mostly.** AirPods and vacuum fixed, glows gone. Wand not fixed (section 4). |
| Answer key | All 19 dead-centre | **18 of 19.** The wand box misses the wand. |

## 2. Blocker: the centre band is still draft

Evidence: `main_street_west_still_draft.jpg`, `hub_west_still_draft_and_mimi_lookalike.jpg`.

Still showing blob figures and melted shapes:

- Hub west side and the path toward Frontierland: 1260–1920, 870–1440
- Hub east side and the approach to the tavern: 1920–2520, 870–1440
- Castle bridge approach: 1900–2100, 740–1000
- Emporium frontage: 1280–1900, 1780–2160
- Main Street west of the red awnings: 1920–2880, 1440–2160, apart from Baba's own patch

Because the family were repainted cleanly inside these areas, Baba, Mimi and Meagan are crisp figures standing among blobs, which is what makes them look pasted on. Repainting these regions fixes both problems at once.

Not a blocker, but a decision for Jeff: the Fantasyland skyline (960–2800, 0–450) is still abstract shapes. It works as a soft backdrop if that is the intent.

## 3. Blocker: four family members are still oversized

| Who | Height | Neighbours | Verdict |
|---|---|---|---|
| Baba | about 215 px | 120–150 px | Too big, nothing overlaps him, body square to the viewer |
| Jon | about 175 px | about 110 px | Too big, still front-on at the head of the queue |
| Jeff | about 170 px | about 90 px | Too big, though now correctly turned toward Gaston |
| Mimi | about 150 px | about 100 px | Slightly large; acceptable once the area is repainted |
| Meagan | about 130 px **seated** | 100–110 px standing | **Too big (corrected Dec 19, 15:45 ET; Jeff caught this).** Seated, she is taller than the standing adults beside her, so standing she would be roughly 190–200 px, close to 2x. At 5'2" she should be the shortest adult. The overlap by the passer-by is good. |
| Hannah | about 130 px | about 120 px | Good. Best cameo on the page. |
| Alex | about 110 px | adult beside him is taller | Good. Reads as a child. |
| Joey + Pretzel | about 150 px | about 110 px | Good. No costume, one leash. |

The fix log gives 85–105 px for adults. The key's own box for Baba is 130×195, which already contradicts that.

Two lookalikes to remove or recolour, since each family outfit should be unique on the page:

- A second woman in a grey top and white trousers about 80 px below-right of Mimi, at 1640–1700, 1235–1380.
- The passer-by in front of Meagan has the same glasses and hair as Meagan.

## 4. Items and key

Evidence: `wand_4x_zoom.jpg`, `two_river_pizzas_and_jon.jpg`, `key_boxes_over_art.jpg`.

- **B2 wand:** the object on the parapet is a plain brown stick at about 1990–2030, 775–790. It does not read as a wand, it sits in an unrepainted area, and the key box (1995–2075, 805–875) is below it. Redraw as a recognisable wand and re-box.
- **Pizza slices: five on the page, three in the key.** Keyed: Emporium sidewalk, river rock at 860–920, 1765–1820, rocket. Not keyed, left over from v1: river rock by the palm at 590–630, 1920–1950, and the Main Street roof at 2655–2685, 1365–1395. Either key all five or remove two.
- **Donuts: two on the fountain, one in the key.** The second sits on the rim at about 1975–2000, 1175–1195.
- **B4 vacuum, B5 AirPods:** fixed. Both now sit naturally and are inked.
- **E1 cryo-jar:** halo removed.
- **E2 Dapper Dans:** one quartet. Still about 200 px tall beside 120 px guests; shrink a little.

## 5. Suggested next pass

1. Repaint the five regions in section 2 to the standard of the lower-right plaza.
2. Rescale Baba, Jon, Jeff and Meagan to their neighbours; put someone or something partly in front of Baba and Jon and turn them off-axis.
3. Remove the two lookalikes.
4. Redraw the wand; settle the pizza and donut counts.
5. Rebuild the key from the final art.

## Limits of this review

- Heights and coordinates are by eye from native-resolution tiles.
- I looked closely at ten of the twelve tiles; the Villains Land and rocket tiles were checked at preview scale only.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

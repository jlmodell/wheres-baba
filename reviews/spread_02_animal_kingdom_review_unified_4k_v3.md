# Spread 02 (Animal Kingdom): review of unified 4K v3 (partial)

**Reviewed:** `spreads/02-animal-kingdom/unified-4k-v3/spread_02_ak_unified_4k_v3.png`, its key, and Grok's v2 and v3 fix logs. Covers v2 as well.
**Reviewer:** Claude, Dec 20, 2026
**Method:** pixel diff against v1 (about 27% of the page changed, mostly the left third and the hub band); every family member on a tight 4x crop, head and feet separately; ruled crop of Baba; key boxes over the art; seam scan. Regions the diff shows unchanged were not re-examined.

Coordinates are 4K pixels, by eye, about ±10 px. Evidence is in `reviews/02-animal-kingdom-v3/`.

## Verdict

**Better on items and most of the family's size. Not there on the family: Meagan is now far too small, Baba stands among drummers half again his height, and several figures still read as stickers.**

| v1 item | v3 |
|---|---|
| Family oversized and pasted | **Partly.** Sizes mostly corrected; see section 1. |
| Tile rectangles | **Partly.** The big tone steps are softer, but thin dark lines now run along them. |
| Bottom-edge black bar | **Fixed.** |
| Clustered items | **Fixed.** Wand, vacuum, shoes all moved apart and resized. |
| Oversized drummers | **Partly.** The row by the truck is at crowd scale; the three beside Baba are not. |

## 1. Family

Crowd adults run about 75–95 px here.

| Who | Height | Head | Feet / ground | Verdict |
|---|---|---|---|---|
| Baba | about 80 px | Clean, starburst tee is back. | **Two pairs of legs with no bodies** stand just below him at about 795–835, 845–870 and 858–880, 845–875. | Size right for the crowd, but the three drummers around him are about 130 px, so he looks child-sized. One drummer stands directly behind him. Crisp sticker on a soft background. |
| Mimi | about 95 | Clean. | Clean. | Size fine. The crowd around her is still melted shapes. |
| Jeff | about 110 | Camera covers his face. | Legs merge into a shape behind. | A little large (about 1.2x). |
| Meagan | **about 30 px seated** | Too small to read. | On a bench about 90 px wide. | **Far too small.** About 50 px standing-equivalent beside 95 px adults; she looks like a doll on the bench. Target is about 55 px seated. Her hub patch is also washed out, visibly paler than the page around it (about 1300–2100, 800–1300). |
| Hannah | about 95 | Clean, mid-jump. | Clean. | Good. |
| Alex | about 60 | Ear hat, wand. | **Standing in a bush.** | Size right. Reads as a sticker; needs ground under him. |
| Joey + Pretzel | about 70 | Clean. | On the bridge deck, one leash. | Good. |
| Jon | about 75 | Clean, faces the viewer. | Standing on the edge of the boardwalk with other figures cut off below him. | Size right. Placement awkward. |

## 2. Lines and seams

- A thin dark horizontal line at y ≈ 968–972 runs from about x 200 to 1030 (`thin_lines_y970_y1160.jpg`). It crosses the paving below Baba.
- A tone step with a faint line remains at y ≈ 1160, x 0–900.
- A thin line shows near y 520 by the safari truck.
- Seam scan still flags y ≈ 1648 and x ≈ 3799, which Grok lists as pending.

## 3. Items and key

- Items are well spread now. B2 wand reads as a wand. B3 and B4 are at sensible sizes.
- `key_boxes_over_art.jpg`: 18 of 20 clean. **B6a**: the pizza slice sits at the left edge of its box and is partly outside. **F4**: the box is about twice Meagan's height.

## 4. Suggested next pass

1. Meagan: redraw at about 55 px seated, and bring the hub patch back to the page's tone.
2. Bring the three drummers by Baba down to crowd scale and move the one behind him; remove the bodiless legs.
3. Repaint the rough crowd around Baba, Jeff, Hannah and Mimi so the family stops reading as stickers. Give Alex paving to stand on.
4. Remove the thin lines at y ≈ 970, 1160 and 520, then the y 1648 and x 3799 seams.

The site (`web/`) now uses the v3 image and key for this scene.

Will check again in about 30 minutes.

## Limits of this review

- Unchanged regions rely on the v1 review. Heights are by eye.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

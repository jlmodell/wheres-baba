# Spread 02 (Animal Kingdom): first review of unified 4K v1

**Reviewed:** `spreads/02-animal-kingdom/unified-4k-v1/spread_02_ak_unified_4k_v1.png`, its key, and Grok's `reviews/spread_02_animal_kingdom_v1_notes.md`.
**Reviewer:** Claude, Dec 20, 2026
**Method:** full-page preview; every family member on a tight 4x crop, head and feet checked separately; ruled crop of Baba; key boxes over the art; a scan for straight seam lines; three native tiles (hub west, drummers and waterfall, bottom edge). The other nine tiles were seen at preview scale only.

Coordinates are 4K pixels, by eye, about ±10 px. Evidence is in `reviews/02-animal-kingdom-v1/`.

## Verdict

**Strong layout, but the family repeats the Magic Kingdom v1 mistake: crisp figures pasted over the crowd at the wrong size. Fix scale and placement now, before any polish.**

The composition is better than Magic Kingdom's first pass: one continuous park around the tree, with the savanna, waterfalls, mountain coaster and dig site all reading at a glance, and much of the crowd already has faces.

| # | Fix before the next pass | Where |
|---|---|---|
| 1 | Family is oversized and pasted over other figures | Section 1 |
| 2 | Visible tile rectangles: brightness steps along straight lines | Section 2 |
| 3 | Black bar and dark band on the bottom edge | 1700–2560, 2110–2135 |
| 4 | Hidden items are clustered in two spots | Section 3 |
| 5 | Drummers are about 2x crowd scale | 280–760, 560–800 |

## 1. Family

Crowd adults on this page run about 75–100 px. Heights are from the key boxes and the ruled crop.

| Who | Height | Nearby adults | Head | Feet / ground | Verdict |
|---|---|---|---|---|---|
| Baba | about 120 px | 80–95 | Clean. | **Another figure's green legs stick out below his shoes.** | Too large (about 1.3x) and pasted over someone. Shirt is plain black with yellow sleeve trim, not the starburst tee. |
| Mimi | about 84 | 70–85 | Clean, map in hand. | Clean. | Slightly large. Crowd around her is rough. |
| Jeff | about 95 | 85–95 | Camera covers his face. | Legs merge with a figure behind. | Size fine. |
| Meagan | about 68 seated, about 105 standing-equivalent | 75–90 | Clean. | Clean. | Too large (about 1.25x). Soft. |
| Hannah | about 91 | 80–95 | Seen from behind, arms up. | Clean. | Size fine. Face not visible, so she is identified by hair and outfit only. |
| Alex | about 95 | adults 60–75 here | Ear hat, wand up. | Clean. | **Far too large**: taller than every adult near him. |
| Joey | about 110 | 70–80 | Clean. | On the bridge deck. | **Far too large** (about 1.4x). Pretzel is good: no costume, one leash, on the planks. |
| Jon | about 106 | 80–90 | Clean, faces the viewer. | **White trouser legs from another figure continue below him.** | Too large and pasted over someone. |

This matches Grok's own table except for Baba, which the notes call close; I measure him about 1.3x.

**Ask:** repaint each family member into the scene at local scale (adult about 85 px here, Alex about 65, Meagan about 55 seated), with their own feet on the ground, before anything else. Shrinking finished figures is what cost six rounds on Magic Kingdom.

## 2. Tile rectangles and seams

Jeff rejected the first Magic Kingdom spread for visible quadrants, so this needs to go early.

- A darker rectangle begins at a straight vertical edge near x 1215, visible across the river and bank from about y 720 to 1250 (`tile_brightness_rectangle_and_item_cluster.jpg`).
- A horizontal brightness step runs near y 1160 from about x 0 to 900, across the waterfall cliff and the path (`tile_seam_and_oversized_drummers.jpg`).
- The seam scan also flags straight lines at y ≈ 1648 and x ≈ 3799.

## 3. Items and Easter eggs

- **Clustering.** The wand (B2), the vacuum (B4) and Meagan sit within about 250 px of each other on neighbouring benches. The dance shoes (B3) and a pizza slice (B6a) touch each other in the dig pit. Finding one gives away the other. Spread them out.
- **B3 shoes and compact** are about 125 px wide, larger than a person is tall. Shrink to about a third of a figure.
- **B2 wand** is a white arrow shape on a bench; it does not read as a wand.
- **Easter eggs** all read well: the savanna animals, the cave statues, the skeleton and the coaster train.

## 4. Answer key

`key_boxes_over_art.jpg`: 18 of 19 boxes contain their targets. **F1 is shifted right**: Baba spans about x 790–848 and the box starts at 806, so it cuts off his left side. Not verified until the family is redrawn.

## 5. Crowd quality

Mixed. The hub, the bridges and the lower plaza have readable people. The area around Baba, Jeff and Hannah (about 700–1100, 550–950) and the path by Mimi are still melted draft shapes.

## 6. Site

`web/` now lists Animal Kingdom as a second work-in-progress scene using this image and key.

Will check again in 30 minutes.

## Limits of this review

- Nine of twelve tiles were seen at preview scale only.
- Heights are by eye from key boxes and one ruled crop.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

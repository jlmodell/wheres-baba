# Spread 01 (Magic Kingdom): detail review of unified 4K v8

**Reviewed:** `spreads/01-magic-kingdom/unified-4k-v8/spread_01_mk_unified_4k_v8.png` and its key.
**Reviewer:** Claude, Dec 20, 2026
**Method:** pixel diff against v7 to find what changed, then 3x and 4x crops of both changed areas, a ruled crop of Meagan, and the key boxes over the art. The diff shows changes only in the hub around Meagan (about 1760–2320, 880–1500) and the Adventureland bridge (about 880–1440, 1680–2160); everything else is identical to v7 and was not re-examined.

Evidence is in `reviews/unified-4k-v8/`.

## Verdict

**One item left: Meagan is too big again.** Everything else stands as reviewed in v7.

| Area | v8 |
|---|---|
| Bridge, Joey and Pretzel | **Good. Best version yet.** |
| Meagan's drawing quality | **Good.** Whole figure, nothing clipped. |
| Meagan's size | **Too large**, about 1.4x her neighbours. |

## 1. Bridge (F7)

`bridge_joey_pretzel_3x.jpg`

- One continuous walkway with rails on both sides and a clean L-bend. No rail crosses the path.
- Pretzel stands fully on the deck, no costume, one short red leash to Joey's hand.
- Joey is mid-stride inside the rails, about 146 px beside adults of 130–150.
- Nits, not family: the two children behind Joey have partly blank faces, and a faint dark horizontal line shows at the very bottom edge around x 1460–1920.

## 2. Meagan (F4)

`meagan_4x.jpg`, `ruled_F4_meagan_too_large.jpg`

- **Drawing: good.** Full rounded hair, glasses, smile, LEGO castle readable, both shoes on the paving, bench intact, no cut edges, no green patch on the seat.
- **Size: too large.** She measures about 100 px seated (hair top about y 1157, shoes about y 1257). Standing adults beside her are about 90–115 px. Seated at 100 px is about 150 px standing-equivalent, roughly 1.4x the people around her. At 5'2" she should be the shortest adult on the page. v7 had her at about 70 px seated, which was right.
- This is the same problem Jeff flagged in v2. Grok's note says scaling the new patch down caused ghosting at the edges.

**Suggested fix:** regenerate the Meagan-and-bench patch at the target size from the start (about 70–75 px seated, bench about 110 px wide), instead of shrinking the finished patch. The v8 drawing is the right look; it only needs to come out smaller.

## 3. Answer key

`key_boxes_over_art.jpg`: **19 of 19 boxes contain their targets.** F4 and F7 boxes were updated correctly.

## 4. Site

`web/` now uses the v8 image and key.

Will check again in 30 minutes.

## Limits of this review

- Only the two changed areas were re-examined; the rest relies on the v7 review.
- Measurements are by eye from ruled crops.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

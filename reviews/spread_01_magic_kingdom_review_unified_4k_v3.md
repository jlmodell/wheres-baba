# Spread 01 (Magic Kingdom): detail review of unified 4K v3

**Reviewed:** `spreads/01-magic-kingdom/unified-4k-v3/spread_01_mk_unified_4k_v3.png`, its key JSON, and Grok's `reviews/spread_01_magic_kingdom_v3_fixes.md`
**Reviewer:** Claude, Dec 19, 2026
**Method:** all twelve native-resolution tiles; every key box drawn over the art; each family member measured on a 3x crop with ruled lines every 25 px (`reviews/tools_scalezoom.py`).

Coordinates are 4K pixels. Heights are read off the ruled crops, good to about ±8 px. Evidence is in `reviews/unified-4k-v3/`.

## Verdict

**Not ready for Jeff. The clean-up list is done and the key is right, but the family is now worse in a different way, and Main Street west is still draft.**

v3 fixed scale by shrinking the existing family pictures and placing them back. That produces small, soft figures sitting on top of a bold-ink crowd, sometimes on top of another person. The "pasted on" problem Jeff rejected is back in a new form.

| # | Blocker | Where |
|---|---|---|
| 1 | Main Street west is still mostly draft blob figures, for the third version running | 1920–2880, 1440–2160 |
| 2 | Family cameos were shrunk, not redrawn: soft, mismatched line style, and overlapping other figures | Section 2 |
| 3 | Leftover artifacts where old figures were removed | Section 3 |

## 1. What is fixed

- **Answer key: 19 of 19 boxes contain their targets.** First clean key. Sheet: `key_boxes_over_art.jpg`.
- **Item counts match the key:** three pizza slices, one donut. The two extra slices and the second donut are gone.
- **Wand** now reads as a wand: white shaft, banded handle, star tip, on the bridge parapet.
- **Emporium frontage, hub east and tavern forecourt** are repainted with real people.
- **Lookalikes** near Mimi and Meagan are gone.
- **Dapper Dans** are at crowd scale. **Rails** read as a pair.
- **Hannah, Alex and Jon** are at the right scale.

## 2. Family scale table and cameo quality

| Who | Height | Nearest standing adults | Ratio | Verdict |
|---|---|---|---|---|
| Baba | 112 px | 130, 130, 160 | about 0.8 | **Now too small.** Shorter than everyone near him; the pretzel cart is as tall as he is. Soft shading against bold-ink neighbours. |
| Mimi | 108 px | 115, 115, 155 | about 0.9 | Size fine. **Drawn directly over a man in a red shirt**, whose head shows above hers. |
| Jeff | 70 px | 80, 85, 95 | about 0.8 | **Too small**; at 6'1" he should be the tallest adult there. He is placed over a walking figure, so another person's legs continue below his feet. |
| Meagan | 74 px seated, about 114 standing-equivalent | 100, 110, 115 | about 1.0 | Size fixed. **Blurred**: face and LEGO castle are unreadable next to a crisp crowd. |
| Hannah | 138 px | 130, 140, 150 | about 1.0 | Good. |
| Alex | 118 px without ears | adult beside him 140 | 0.84 | Good. |
| Joey | 170 px | 130, 140, 150 | about 1.2 | Still large, grinning straight at the viewer. |
| Jon | 122 px | 110, 120, 130 | about 1.0 | Size and pose good. See artifacts below. |

Two points where my numbers differ from the fix log:

- **Jeff is about 70 px, not 128.** The 128 includes the legs of the figure he is pasted over (`ruled_F3_jeff.jpg`). He needs to go up, not down.
- **Gaston is about 68 px**, shorter than every guest around him. The egg juggling is a few white dots and the yolk splat is gone, so that Easter egg has stopped reading.

A note on "neighbour scale": the crowd is not one size. Adults are about 85 px at the tavern, 110 px at the hub and 140 px in the lower plaza. That reads as mild perspective and is fine, but it means each family member must be matched to the people within about 150 px of them, which is what the table does.

**What would fix the cameos:** paint each family member into the scene at the local size, in the same ink weight as the crowd, the way Hannah was done. Hannah is the only cameo that looks like it belongs.

## 3. Artifacts

- **Second goldendoodle at 1340–1410, 1960–2050**, on the bridge ramp, with two red leash strands (`second_dog_double_leash.jpg`). Pretzel must be the only one, and this copy has the double leash the README warns about.
- **Jon (267–305, 1819–1900):** a pixelated remnant of the old, larger head sits behind his, and yellow speckles hang in the air where the cups were (`ruled_F8_jon.jpg`). The two cups are no longer visible from this angle.
- **Below Meagan's bench (2030–2110, 1260–1310):** a grey smear and a detached blue shoe left over from the removed passer-by.
- **Tavern courtyard (2740–2830, 1110–1160):** two figures fade out at the waist.
- **Lower plaza (3440–3470, 2040–2070):** one translucent forearm on the green-shirted man.
- **River rock by the palm (about 590–630, 1920–1950):** a soft smudge where the pizza was removed.

## 4. Blocker: Main Street west

Evidence: `main_street_west_still_draft.jpg`.

The fix log lists this region as repainted. In the v3 image most figures there are still draft shapes with no faces or hands, between 130 and 200 px tall; a handful near Baba have been redrawn. It is the largest unfinished area on the page and it is where Baba stands, so the star of the book is a small soft figure among large blobs.

Also still partly draft: the path from Villains Land down to the hub, 1260–1520, 870–1120.

## 5. Suggested next pass

1. Repaint Main Street west to the standard of the lower-right plaza. Check the result at native resolution before logging it as done.
2. Repaint Baba, Jeff with Gaston, Mimi and Meagan in place at local scale and matching ink weight. Give each clear ground to stand on.
3. Bring Joey down about 15% and turn him off-axis.
4. Remove the second dog and clean the artifacts in section 3.
5. Restore Jon's two cups and the yolk splat.

## Limits of this review

- Heights are read from ruled crops by eye.
- Top-row tiles and the boardwalk were checked at half resolution, since v3 did not change them.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

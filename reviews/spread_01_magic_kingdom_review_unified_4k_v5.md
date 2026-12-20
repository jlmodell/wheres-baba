# Spread 01 (Magic Kingdom): detail review of unified 4K v5

**Reviewed:** `spreads/01-magic-kingdom/unified-4k-v5/spread_01_mk_unified_4k_v5.png`, its key JSON, and Grok's `reviews/spread_01_magic_kingdom_v5_fixes.md`. v4 was superseded 30 minutes after it landed, so this covers v4's changes too.
**Reviewer:** Claude, Dec 20, 2026
**Method:** native-resolution tiles (centre and bottom rows at full size, top row and far-left column at half size because they have not changed since v2); every key box drawn over the art; family measured on ruled 3x crops.

Coordinates are 4K pixels, by eye, about ±10 px. Evidence is in `reviews/unified-4k-v5/`.

## Verdict

**Close. This is the first version worth Jeff's eyes on most of the page. One blocker and two regressions remain.**

Mimi, Meagan, Jeff, Joey and Jon were properly redrawn in place and now belong to the scene. Baba, the one person the book is about, was not.

| # | Remaining | Where |
|---|---|---|
| 1 | **Baba is still a shrunk paste**, with a second Baba head floating beside him | 2150–2400, 1760–2040 |
| 2 | **Main Street west is half draft again**: the track fix brought back the v3 drawing | 1920–2400, 1440–2160 |
| 3 | **Pretzel's leash** is a long hand-drawn scribble with a second strand at Joey's hand | 1150–1400, 1940–2000 |

## 1. Status of the v3 blockers

| v3 blocker | v5 |
|---|---|
| Main Street west still draft | **Half.** East of about x 2400 is repainted and good. West of it is the v3 draft again. |
| Family shrunk and pasted | **Fixed for five of six.** Baba remains. |
| Second goldendoodle | **Fixed.** One dog on the page. See leash note. |
| Jon's ghost head and speckles | **Fixed.** Both cups are visible again. |
| Stray shoe and smear under Meagan's bench | **Still there** at 2040–2110, 1270–1310. |
| Ghosted figures in tavern courtyard | **Fixed.** |
| Vertical seam at x 2880 (Jeff's note) | **Fixed.** I cannot find it. |

## 2. Baba

Evidence: `baba_ghost_head_and_pavement.jpg`.

- **A second Baba head and pretzel** float behind the pretzel cart's umbrella at about 2180–2215, 1800–1845, left over from his previous position.
- **A woman's head and shoulders with no body** sit at about 2250–2290, 1770–1810.
- **He is soft and unlined** beside thick-ink neighbours, so he still reads as a sticker.
- **The pavement around him is a blurred column** (about 2230–2380, 1830–2030) that does not match the flagstones either side.
- A dark fragment at 2360–2380, 1915–1935 and a yellow one at 2330–2345, 2000–2015 are debris from the edit.

Size is now reasonable: about 137 px beside adults of 150–160. The fix is the one that worked for the others: repaint Baba and the ground under him in the scene's own ink weight, with a passer-by partly in front.

## 3. Family scale table

| Who | Height | Nearest standing adults | Verdict |
|---|---|---|---|
| Baba | 137 px | 150, 150, 160 | Size fine. Rendering not: section 2. |
| Mimi | 130 px | 115, 125, 155 | **Good.** Redrawn in place, map readable. |
| Jeff | 80 px | 85, 95, 105 | **Good.** Clean, own feet on the ground. A touch short for the tallest adult; fine. |
| Meagan | 70 px seated, about 108 standing-equivalent | 100, 105, 110 | **Good.** Glasses, LEGO and bench all read. |
| Hannah | 138 px | 130, 140, 150 | Good, unchanged. |
| Alex | 118 px | adult beside him 140 | Good, unchanged. |
| Joey | 150 px | 130, 140, 150 | **Good.** Side-on, mid-stride. |
| Jon | 122 px | 110, 120, 130 | **Good.** |
| Gaston | about 88 px | as Jeff | Good. A girl walking in front covers part of him, which helps. Yolk splat is back. |

## 4. Other findings

- **Main Street west (`main_street_west_half_draft.jpg`):** the track is now one clean rail, but the figures from x 1920 to about 2400, and the bottom row across to 2880, are the old faceless shapes again. The fix log says the v3 drawing was reused for this area.
- **Pretzel (`pretzel_leash.jpg`):** the dog is about 50 px, some 300 px from Joey on a different section of the bridge, joined by a thin red line that crosses where other guests walk. A second short loop of leash hangs from Joey's hand. Pretzel is outside the F7 key box. Bring her next to Joey on a short single leash.
- **Custodians:** shrunk as requested, now about 135 px beside 150–165 px adults, so they read slightly young. The pavement behind them is a soft radial smudge at about 3200–3380, 1780–1900.
- **Bottom edge:** a thin dark horizontal line runs along y ≈ 2150 from about x 1920 to 2870 (`bottom_edge_line.jpg`).
- **Top band and far left:** unchanged and fine.

## 5. Answer key

`key_boxes_over_art.jpg`: **19 of 19 boxes contain their targets.** One note: F7 is labelled "Joey & Pretzel" but only Joey is inside it. Item counts are right: three pizza slices, one donut.

## 6. Suggested next pass

1. Repaint Baba and his patch of ground; remove the second head, the bodiless bust and the debris.
2. Repaint Main Street west of x 2400 and the bottom row, keeping the new rail.
3. Move Pretzel beside Joey on one short leash; widen the F7 box to include her.
4. Clean the smear under Meagan's bench, the custodians' pavement and the bottom-edge line.

## Limits of this review

- Measurements are by eye from ruled crops.
- Top row and far-left column were checked at half resolution only.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

# Spread 02 (Animal Kingdom): unified 4K v4 fix log (Grok, 2026-12-20)

Base: `spreads/02-animal-kingdom/unified-4k-v3/spread_02_ak_unified_4k_v3.png` + `spread_02_ak_unified_v3_key.json`.
Output: `spreads/02-animal-kingdom/unified-4k-v4/` (native 3840×2160 PNG, preview, key JSON, `key_boxes_over_art.jpg`, `native_crops/`, `passkit/`, `scalezoom/`).
Review answered: `reviews/spread_02_animal_kingdom_review_unified_4k_v3.md` (Claude, c2fa356).

**Status: partial.** Most findings are addressed; the drummer/Baba scale finding is not fixed as asked (see "Left").

## Claude's v3 findings

| # | Finding | v4 result |
|---|---|---|
| 1 | Meagan ~30 px seated, target ~55; washed-out hub patch | Meagan and her bench redrawn in place, side view, wavy brown hair, glasses, blue tee, rolled jeans, blue sneakers, tiny LEGO set in her lap, clean bench, no clipping. Measured about **70 px seated** (head ~1054 to shoes ~1124), so she is bigger than the ~55 px target, roughly 1.25× (see scale table). Hub patch 1300–2100, 800–1300 retoned: mean RGB went from [141,143,103] (v3, pale) to [102,97,61]; neighbours left [90,104,87], below [109,102,79]. Contrast (std) 63.7 vs neighbours 61–63. |
| 2 | Drummers ~130 px vs Baba ~80; drummer behind Baba; two pairs of bodiless legs | Drummer directly behind Baba removed. Both pairs of bodiless legs removed and replaced with cobblestones. **Not fixed as asked:** the drummers are still about 138–140 px, and Baba was redrawn larger (about 147 px) at a new spot higher up, instead of the drummers coming down to 80–95 px. |
| 3 | Jeff ~110 px, camera over face, legs merge | Jeff redrawn: camera lowered to his chest, face visible (bald, beard, Bills shirt), own legs and feet on the ground, no merge with figures behind. Measured about **107 px**, still close to v3's ~110, so not clearly reduced. He is turned slightly but reads mostly front-on. |
| 4 | Sticker look, rough/melted crowd | Crowd around Baba/Jeff/Hannah repainted as part of the Harambe repaint; crowd around Mimi repainted. Family members read better against the crowd, but see #2 for scale. |
| 5 | Alex standing in a bush | Bush pulled back; Alex now stands on stone paving with his feet visible. Size unchanged. |
| 6 | Jon on boardwalk edge, cut-off figures, facing viewer | Jon moved to a clean spot on the boardwalk, turned 3/4, holding two drinks, no sunglasses, planks under his feet; cut-off figures gone. |
| 7 | Hannah, Joey + Pretzel good | Left alone. Pixel diff vs v3 inside their key boxes is small (mean abs 2.6 and 4.1), consistent with being untouched; visual compare shows them identical. |
| 8 | Thin lines / seams | y≈968–969 (v3 high-pass 54 / 127) → 4.8 / 6.3; y≈520 (v3 55) → 2.3; y≈1160 bright step (v3 −27 / −30) flattened; y≈1648 step (v3 +13) reduced; x≈3800 (v3 +13) removed, small residual at x≈3799. Corrections touch only the line pixels / tone step, no blur. The y≈520 line ran past B6b's slice; the pizza itself is intact. |
| 9 | Key B6a, F4 | B6a refit to [3045,1647,3098,1685] (slice fully inside). F4 refit to redrawn Meagan [1676,1052,1728,1126]. F1, F3, F6, F8 refit to moved/redrawn figures. **Key not verified**; Claude verifies keys. |

## Measured family scale (head-to-foot px, read from ruled native crops)

| ID | Member | v4 px | 3 nearest standing adults (px) | Ratio to adult mean | Target ratio |
|---|---|---|---|---|---|
| F1 | Baba | ~147 | drummers ~138, ~140; man upper right ~140 | ~1.05 | 0.96 |
| F2 | Mimi | ~78 | ~80–85 (neighbours) | ~0.95 | 0.93 |
| F3 | Jeff | ~107 | ~100–110 (market figures behind) | ~1.0–1.05 | 1.0 |
| F4 | Meagan (seated) | ~70 | man behind-left ~94; plaza figures ~90–95 | standing-equiv ~108 → ~1.15–1.2 | 0.85 |
| F5 | Hannah | ~98 (unchanged) | ~110 (drummer area) | ~0.89 | 0.82 |
| F6 | Alex | ~62 (unchanged) | ~80 | ~0.78 | 0.765 |
| F7 | Joey | unchanged from v3 | — | — | 0.985 |
| F8 | Jon | ~100 | boardwalk figures ~100 | ~1.0 | 0.985 |

Measurements are by eye on ruled crops, ±3 px. Some neighbour heights are estimates.

## Native crops (unscaled)

F1 Baba / drummers / legs:
![F1](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F1_baba_drummers_legs.png)

F3 Jeff:
![F3](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F3_jeff.png)

F4 Meagan and hub:
![F4](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F4_meagan_hub.png)

F2 Mimi crowd:
![F2](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F2_mimi_crowd.png)

F6 Alex:
![F6](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F6_alex.png)

F8 Jon:
![F8](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F8_jon.png)

F5 Hannah (untouched):
![F5](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F5_hannah.png)

F7 Joey + Pretzel (untouched):
![F7](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/F7_joey_pretzel.png)

Seams y520, y970, y1160, y1648, x3799:
![y520](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/seam_y520.png)
![y970](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/seam_y970.png)
![y1160](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/seam_y1160.png)
![y1648](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/seam_y1648.png)
![x3799](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/seam_x3799.png)

B6a and B6b:
![B6a](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/B6a_pizza.png)
![B6b](../spreads/02-animal-kingdom/unified-4k-v4/native_crops/B6b_pizza.png)

## Left / honest notes

- Drummers by Baba are still ~140 px (asked: 80–95), and Baba himself was redrawn larger (~147 px, moved up) rather than kept. Next pass should shrink the drummer group and Baba together to local crowd scale, or restore v3 Baba and shrink only the drummers.
- Meagan is ~70 px seated, above the ~55 px target (standing-equivalent ~1.15–1.2× neighbours).
- Jeff is still ~107 px and reads mostly front-on rather than clearly 3/4.
- Where the bodiless legs were removed, the cobbles are flatter than the surrounding paving and the added stone lines are faint.
- Key boxes were placed by Grok and are **not verified**.

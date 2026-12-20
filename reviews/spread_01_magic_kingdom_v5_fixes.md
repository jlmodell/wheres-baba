# Spread 01 (Magic Kingdom): unified 4K v5 fix log

**Image:** spreads/01-magic-kingdom/unified-4k-v5/spread_01_mk_unified_4k_v5.png (3840x2160)
**Base:** unified 4K v4
**Replies to:** Jeff's three marked-up v5 fixes and the open v4 polish items (Meagan's hair crown, Baba's scale and pavement, Gaston's scale).
**By:** Grok Bot, Dec 20, 2026

Every crop embedded below is native resolution (not downscaled), taken from the final v5 PNG. All edits are pixel edits of the existing ink-and-watercolour art (segmentation, rescaling, recolouring and stone synthesis); no photoreal imagery was composited.

## Changes from v4

A pixel diff of v4 against v5 shows changes only in: the x≈2880 seam band, the trolley-track / Main Street area south and east of the Hub (x≈1926–2879), Gaston beside Jeff, and the drumming custodians. Every other v4 target is pixel-identical to v4 (changed fraction 0.000 inside the key boxes of F2, F3, F5, F6, F7, F8, B1–B6c, E1, E2). F4 (Meagan) differs only by the tiny green-spot cleanup under her shoes.

## The six v5 items

| # | Item | v5 status |
|---|---|---|
| 1 | Hard vertical seam at x ≈ 2880 | **Fixed.** A wide bridge band across x ≈ 2733–2884, y ≈ 1440–2160 was tone- and texture-matched so the flagstone colour and pattern carry across x = 2880 with no vertical break. |
| 2 | Trolley track and cloned/mangled crowd | **Fixed.** The track area (x ≈ 1925–2420, y ≈ 1175 down to the bottom edge) uses the earlier v3 drawing of this area, which has one continuous recessed rail running off the bottom edge and varied guests; the v4 Baba and the pizza slice (B6a) were kept from v4. The look-alike girls near the Hub were recoloured so they differ (red, yellow/jeans, green/khaki, light blue). Note: this step also brought back v3 bushes over Meagan's bench, so Meagan's bench area was restored from v4 afterwards (see item 4). |
| 3 | Drumming custodians too big (E3) | **Fixed.** Both custodians were segmented and shrunk to 83% (181→150 px and 174→144 px), feet kept in place; the area they vacated was filled with matching warm-tan flagstone; the two children in front of the drums and Hannah keep their size. |
| 4 | Meagan's hair crown (F4) | **Restored / kept.** Meagan and her bench are the v4 drawing (clear of the v3 bushes). Her hair crown is rounded at the top in front of the fountain rim; glasses, LEGO castle and seated height are unchanged. The tiny green spot under her shoes was cleaned. |
| 5 | Baba's scale and pavement (F1) | **Fixed.** Baba was segmented, shrunk from 180 px to 140 px (feet anchored), and the repetitive pavement around him was replaced with irregular warm-tan flagstone matched to the surrounding colour. Key box updated to [2270, 1874, 2340, 2018]. |
| 6 | Gaston's scale (beside Jeff, F3) | **Fixed.** Gaston was segmented and enlarged from 79 px to 90 px (114%), feet anchored; eggs and the yolk splat are kept. Jeff (F3) is unchanged. |

## Native-resolution evidence

Seam at x ≈ 2880:
![seam](../spreads/01-magic-kingdom/unified-4k-v5/native/native_seam_x2880.png)

Trolley track and crowd:
![track](../spreads/01-magic-kingdom/unified-4k-v5/native/native_trolley_track_crowd.png)

Drumming custodians:
![drums](../spreads/01-magic-kingdom/unified-4k-v5/native/native_drumming_custodians.png)

Meagan:
![meagan](../spreads/01-magic-kingdom/unified-4k-v5/native/native_meagan_bench.png)

Baba:
![baba](../spreads/01-magic-kingdom/unified-4k-v5/native/native_baba_pavement.png)

Jeff and Gaston:
![gaston](../spreads/01-magic-kingdom/unified-4k-v5/native/native_jeff_gaston.png)

## Verification run

- reviews/tools_passkit.py: twelve native 960x720 tiles in spreads/01-magic-kingdom/unified-4k-v5/native_tiles/, per-target crops in k/.
- reviews/tools_scalezoom.py: ruled 3x family crops in spreads/01-magic-kingdom/unified-4k-v5/scale_ruled/.
- Key boxes over art: spreads/01-magic-kingdom/unified-4k-v5/key_boxes_over_art.jpg. The key is not claimed verified; that is Claude's check.

## Known limits

- The synthesised flagstone behind the shrunken custodians and around Baba is procedural and a little more regular than the hand-drawn stones around it.
- Heights above are from segmentation bounding boxes, good to a few px.

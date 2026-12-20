# Spread 01 (Magic Kingdom): unified 4K v8 fixes

**Output:** `spreads/01-magic-kingdom/unified-4k-v8/spread_01_mk_unified_4k_v8.png` (3840×2160)
**Preview:** `spreads/01-magic-kingdom/unified-4k-v8/spread_01_mk_unified_v8_preview.png` (1920×1080)
**Key JSON:** `spreads/01-magic-kingdom/unified-4k-v8/spread_01_mk_unified_v8_key.json` *(not claimed verified — Claude owns answer-key verification)*
**Passkit & Scalezoom:** `spreads/01-magic-kingdom/unified-4k-v8/passkit/` and `spreads/01-magic-kingdom/unified-4k-v8/scalezoom/`

## Scope

v8 is built on v7 and replaces two whole areas, each with one cohesive generative redraw. No silhouette was cut out and no masked sprite was pasted:

1. **Meagan and her bench (`F4`):** a 512×512 crop around Meagan, her whole wooden bench and the curb/cobblestone margin was redrawn in place in the same thin-ink ligne-claire watercolor style. It was aligned to the scene and blended back with a 26 px soft feather at the **outer edge of the patch only**.
2. **Adventureland footbridge (`F7`):** the bridge area around Joey & Pretzel was redrawn in one pass and blended with the same outer-edge feather.

A pixel diff of v8 against v7 shows changed pixels only inside those two patch areas (`1805–2307, 945–1446` and `943–1433, 1743–2156`), plus one 30×33 px spot of feather-level change at the top-left corner of the bridge patch.

## Fixes

1. **Meagan (`F4`):** Meagan and her bench were redrawn together as one piece, so there are no cutout edges, halo or choppy outline around her. She has a full rounded crown of loose wavy light-brown hair, dark-rimmed glasses, a warm smile, a light blue t-shirt, rolled blue jeans, and blue canvas sneakers with white laces. She holds a tiny colorful LEGO castle and sits naturally on the bench. Her whole figure is complete and unclipped, from the top of her hair to the soles of her shoes, and there is no stripe on her forehead. The bench slats, legs and paving around her are clean and continuous, with no foliage showing through the bench.
   - **Size caveat:** the redraw came out larger than v6/v7. Her seated height, from the top of her hair (~`y 1156`) to her shoe soles (~`y 1253`), measures **about 97 px**, against ~70 px in v7 and the ~70–76 px target. I tried scaling the redrawn patch down to match, but that shrank the bench and background too and left visible ghosting/doubling at the blend edges, so I kept the unscaled redraw. Bringing her back to ~74 px would need a new generation drawn at the original scale.
   - `F4` box updated to enclose her full new figure: `[2018, 1150, 2096, 1258]` (was `[2022, 1148, 2092, 1238]`).

2. **Adventureland bridge (`F7`):** the footbridge around Joey & Pretzel is now one continuous wooden walkway with wooden railings on **both** sides, a back railing and a low front railing along the near edge of the deck. It turns in an open L-bend to the lower-right bridge section, and no railing crosses the path in front of Pretzel. Joey walks inside the walkway, and Pretzel (natural curly reddish-brown goldendoodle, no costume) is beside him on **one short single red leash**, with all four paws on the planks inside the railings. The kids behind Joey, the water and the foliage are intact, and there is still only one goldendoodle.
   - `F7` box: `[1024, 1862, 1232, 2042]` (right edge +4 px for clearance).

Everything outside these two patches is the v7 art.

## Native-resolution crops from final v8 PNG

### 1. Meagan and her bench, full context (`1950–2180, 1110–1300`)
![Meagan full native crop](../spreads/01-magic-kingdom/unified-4k-v8/native_crops/crop_meagan_full_v8.png)

### 2. Meagan zoom (4×, `2000–2110, 1135–1270`)
![Meagan zoom](../spreads/01-magic-kingdom/unified-4k-v8/native_crops/crop_meagan_v8_zoom.png)

### 3. Joey & Pretzel on the bridge (`970–1430, 1760–2140`)
![Joey and Pretzel bridge native crop](../spreads/01-magic-kingdom/unified-4k-v8/native_crops/crop_joey_pretzel_bridge_v8.png)

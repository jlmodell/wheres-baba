# Spread 01 (Magic Kingdom): unified 4K v7 surgical fix

**Output:** `spreads/01-magic-kingdom/unified-4k-v7/spread_01_mk_unified_4k_v7.png` (3840×2160)
**Preview:** `spreads/01-magic-kingdom/unified-4k-v7/spread_01_mk_unified_v7_preview.png` (1920×1080)
**Key JSON:** `spreads/01-magic-kingdom/unified-4k-v7/spread_01_mk_unified_v7_key.json` *(not claimed verified — Claude owns answer-key verification)*
**Passkit & Scalezoom:** `spreads/01-magic-kingdom/unified-4k-v7/passkit/` and `spreads/01-magic-kingdom/unified-4k-v7/scalezoom/`

## Scope

v7 is a surgical pass on top of v6 for the two spots Jeff flagged: Meagan's hair crown and Pretzel on the bridge. Both patches came from generative inpainting of small crops, composited back through tight feathered masks. A pixel diff of v7 against `unified-4k-v6` shows **0 changed pixels outside** the two fix areas (`2035–2085, 1140–1180` for Meagan's crown and `1060–1235, 1905–2030` for Pretzel and the leash). In total 13,077 pixels changed: 418 in Meagan's crown and 12,659 around Pretzel and the leash.

## Fixes

1. **Meagan's hair crown (`F4`, changed pixels `2043–2075, 1151–1172`):** Inpainted a small square crop around Meagan's head and bench. Only the crown was composited back from that result. The flat, chopped top of her wavy brown hair, where it met the stone rim behind the bench, is now a full rounded crown that rises about 8 px above her forehead and sits cleanly in front of the stone. Her glasses, face, wavy side hair, blue shirt, LEGO castle, rolled jeans, shoes, seated scale (~70 px), bench and curb are the v6 pixels unchanged. The `F4` box top moved from `y 1154` to `y 1148`, so the new crown sits comfortably inside it: `[2022, 1148, 2092, 1238]`.
   - The small green speck beside her calves was left as it was. It is background foliage showing through the gap beside the bench seat, and the generated crop still showed it. Changing it would have meant touching bench or leg pixels outside the requested hair fix.

2. **Pretzel on the wooden bridge (`F7`, changed pixels `1066–1230, 1911–2023`):** Inpainted a crop of Joey, Pretzel and the bridge. In v6 Pretzel's front paws hung over the front edge of the bridge deck above the bushes. The repainted Pretzel stands slightly up and to the left, closer to Joey, with all four paws planted on the brown wooden planks and a clear strip of deck between the paws and the front edge. One short, clean single red leash runs from Joey's hand to Pretzel's collar. Joey, the kids behind him, the single goldendoodle, and the bridge railings are the v6 pixels. In v7, Pretzel's nose reaches about `x 1218`, just past the old `F7` right edge at `1214`, so the `F7` right edge moved to `1228`: `[1024, 1862, 1228, 2042]`. Joey and Pretzel are both squarely inside it.

## Measured family scale table (from ruled 3× crops)

No figure changed size in v7. Meagan's body is untouched, and Pretzel was repainted at the same size, only repositioned.

| Who | Measured height (px) | Standing-equiv (px) | 3 nearest standing adults (px) | Ratio vs local adult avg | README target | v7 note |
|---|---|---|---|---|---|---|
| **Baba (F1)** | 152 | 152 | 155, 151, 146 (avg 150.7) | 1.01 | 0.96 | Unchanged from v6 |
| **Mimi (F2)** | 130 | 130 | 115, 125, 155 (avg 131.7) | 0.99 | 0.93 | Unchanged |
| **Jeff (F3)** | 80 | 80 | 85, 95, 105 (avg 95.0) | 0.84 | 1.00 | Unchanged |
| **Meagan (F4)** | 70 (seated) | 108 (÷0.65) | 100, 105, 110 (avg 105.0) | 1.03 | 0.85 | Body unchanged; only the hair crown was rounded |
| **Hannah (F5)** | 138 | 138 | 130, 140, 150 (avg 140.0) | 0.99 | 0.82 | Unchanged |
| **Alex (F6)** | 118 | 118 | 140 (adjacent adult) | 0.84 | 0.765 | Unchanged |
| **Joey (F7)** | 146 | 146 | 130, 140, 150 (avg 140.0) | 1.04 | 0.985 | Unchanged |
| **Pretzel (F7)** | ~64 | ~64 | vs Joey 146 | ~0.44 (vs Joey) | 0.42 | Same size as v6; moved up-left onto the bridge deck |
| **Jon (F8)** | 122 | 122 | 110, 120, 130 (avg 120.0) | 1.02 | 0.985 | Unchanged |

## Native-resolution unscaled crops from final v7 PNG

### 1. Meagan's hair crown (`1990–2120, 1115–1265`)
![Meagan hair crown native crop](../spreads/01-magic-kingdom/unified-4k-v7/native_crops/crop_meagan_hair_v7.png)

### 2. Joey & Pretzel on the wooden bridge (`1000–1250, 1845–2060`)
![Joey and Pretzel bridge native crop](../spreads/01-magic-kingdom/unified-4k-v7/native_crops/crop_joey_pretzel_bridge_v7.png)

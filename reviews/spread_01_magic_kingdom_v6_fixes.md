# Spread 01 (Magic Kingdom): unified 4K v6 polish pass

**Output:** `spreads/01-magic-kingdom/unified-4k-v6/spread_01_mk_unified_4k_v6.png` (3840×2160)
**Preview:** `spreads/01-magic-kingdom/unified-4k-v6/spread_01_mk_unified_v6_preview.png` (1920×1080)
**Key JSON:** `spreads/01-magic-kingdom/unified-4k-v6/spread_01_mk_unified_v6_key.json` *(not claimed verified — Claude owns answer-key verification)*
**Passkit & Scalezoom:** `spreads/01-magic-kingdom/unified-4k-v6/passkit/` (12 native 960×720 tiles) and `spreads/01-magic-kingdom/unified-4k-v6/scalezoom/` (ruled 3× crops `s_F1.jpg`–`s_F8.jpg`)

## Summary of v6 fixes

All approved v5 regions (Mimi, Jeff & Gaston, Meagan's figure/bench/LEGO castle, Hannah, Alex, Jon, the `x ≈ 2880` seam, Villains Land, Castle, Tomorrowland, Dapper Dans, 3 pizza slices, and 1 donut) were left untouched. All four items from Claude's v5 review were fixed using generative inpainting in the scene's native Martin Handford ligne-claire ink weight and flat watercolor palette (zero procedural stone fill, zero unlined sprite pasting):

1. **Baba + surrounding ground (`2120–2480, 1740–2100`):** Removed the second floating Baba head & pretzel behind the pretzel cart umbrella, the bodiless woman's head & shoulders, both debris specks, and the blurred vertical pavement column. Redrew Baba in place in the scene's crisp black-ink ligne-claire outline weight (short gray hair, neat gray beard, no glasses, black 100 starburst tee, blue cargo shorts, white socks, rust sneakers, biting a twisted soft pretzel) at **152 px** tall (matching adjacent 146–155 px standing adults) on crisp hand-inked flagstones. Updated `F1` box to `[2280, 1882, 2348, 2046]`.
2. **Main Street west & bottom row (`1920–2400, 1440–2160` + bottom strip to `2880`):** Replaced the v3 faceless draft figures west of `x 2400` and along the bottom row across to `x 2880` with finished ligne-claire crowd figures matching the repainted east half. Preserved the single continuous curved trolley rail running off the bottom edge and pepperoni pizza slice #1 (`B6a`, keeping total pizza count at 3). Eliminated the thin dark horizontal line along `y ≈ 2150` from `x 1920` to `2880`.
3. **Pretzel & leash (`980–1500, 1760–2150`):** Erased the distant Pretzel (~300 px away), the long red scribble line across guests, the extra red loop hanging from Joey's hand, and the leftover red line along the right wooden railing. Repainted Pretzel (curly reddish-brown goldendoodle girl, natural fur, no costume, **64 px** tall — `0.438×` Joey's `146 px`, matching README target `0.42`) right beside Joey on the wooden footbridge on **one short, clean single red leash**. Widened `F7` box to `[1024, 1862, 1214, 2042]` so it encloses both Joey and Pretzel.
4. **Two spot cleanups:**
   - **Under Meagan's bench (`2040–2110, 1270–1310`):** Cleanly repainted the stray shoe and gray smear below Meagan's bench as natural hand-inked flagstones and stone curb without touching Meagan, her bench, or her LEGO castle.
   - **Custodians' pavement (`3200–3380, 1780–1900`):** Replaced the soft radial smudge behind the two drumming custodians with crisp hand-inked cobblestones matching the surrounding lower Main Street plaza and cleanly restored the custodians' forearms/elbows, keeping the custodians, Hannah, and the two kids in front intact.

## Measured family scale table (from ruled 3× crops `scalezoom/s_F1.jpg`–`s_F8.jpg`)

| Who | Measured height (px) | Standing-equiv (px) | 3 nearest standing adults (px) | Ratio vs local adult avg | README target | Status |
|---|---|---|---|---|---|---|
| **Baba (F1)** | 152 | 152 | 155, 151, 146 (avg 150.7) | 1.01 | 0.96 | Within 5%; crisp native ink |
| **Mimi (F2)** | 130 | 130 | 115, 125, 155 (avg 131.7) | 0.99 | 0.93 | Unchanged from v5 (approved) |
| **Jeff (F3)** | 80 | 80 | 85, 95, 105 (avg 95.0) | 0.84 | 1.00 | Unchanged from v5 (approved) |
| **Meagan (F4)** | 70 (seated) | 108 (÷0.65) | 100, 105, 110 (avg 105.0) | 1.03 | 0.85 | Unchanged from v5 (approved); curb below cleaned |
| **Hannah (F5)** | 138 | 138 | 130, 140, 150 (avg 140.0) | 0.99 | 0.82 | Unchanged from v5 (approved) |
| **Alex (F6)** | 118 | 118 | 140 (adjacent adult) | 0.84 | 0.765 | Unchanged from v5 (approved) |
| **Joey (F7)** | 146 | 146 | 130, 140, 150 (avg 140.0) | 1.04 | 0.985 | Within 6%; bridge & leash cleaned |
| **Pretzel (F7)** | 64 | 64 | vs Joey 146 | 0.438 (vs Joey) | 0.42 | Within 4%; right beside Joey, single short leash |
| **Jon (F8)** | 122 | 122 | 110, 120, 130 (avg 120.0) | 1.02 | 0.985 | Unchanged from v5 (approved) |

## Native-resolution unscaled crops from final v6 PNG

### 1. Baba + pretzel cart + hand-inked flagstones (`2120–2480, 1740–2100`)
![Baba native crop](../spreads/01-magic-kingdom/unified-4k-v6/native_crops/crop_baba_and_cart.png)

### 2. Main Street west & bottom row (`1920–2880, 1440–2160`)
![Main Street west native crop](../spreads/01-magic-kingdom/unified-4k-v6/native_crops/crop_main_street_west.png)

### 2b. Bottom edge `y = 2040–2160, x = 1920–2880` (dark line removed)
![Bottom edge native crop](../spreads/01-magic-kingdom/unified-4k-v6/native_crops/crop_bottom_edge.png)

### 3. Joey & Pretzel on wooden bridge (`980–1500, 1760–2150`)
![Joey and Pretzel native crop](../spreads/01-magic-kingdom/unified-4k-v6/native_crops/crop_joey_pretzel_bridge.png)

### 4a. Under Meagan's bench (`1920–2220, 1120–1420`)
![Meagan bench curb native crop](../spreads/01-magic-kingdom/unified-4k-v6/native_crops/crop_meagan_bench_curb.png)

### 4b. Custodians' pavement (`3120–3520, 1720–2020`)
![Custodians pavement native crop](../spreads/01-magic-kingdom/unified-4k-v6/native_crops/crop_custodians_pavement.png)

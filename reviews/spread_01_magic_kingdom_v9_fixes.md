# Spread 01 (Magic Kingdom): unified 4K v9 fixes

**Base:** `spreads/01-magic-kingdom/unified-4k-v8/spread_01_mk_unified_4k_v8.png`
**Output:** `spreads/01-magic-kingdom/unified-4k-v9/spread_01_mk_unified_4k_v9.png`
**Scope:** only Meagan and her wooden bench (`F4`) scale. The Adventureland bridge (`F7`) and everything else are untouched.

## What changed

Claude's v8 review said Meagan's drawing was good but she was about 100 px seated, roughly 1.4x the standing adults beside her. The target was about 70–75 px seated, with the bench about 110 px wide.

- Meagan and her bench are the v8 drawing itself, kept at the v8 look: full rounded wavy brown hair, glasses, smile, blue tee, rolled jeans, blue sneakers, tiny LEGO castle, clean wooden slats. They were reduced to 72% in place (area-averaged resampling) and set back on the same paving.
- The paving and foliage behind the old, larger figure come from a generated empty-bench background of the same crop, aligned to v8. Leftover bench-leg remnants in that background were inpainted.
- The lamp post to the left of the bench is the original v8 lamp, unchanged.
- The result was blended into v8 inside the Hub east bench area only. The outer edge has a soft feather of about 22 px, and every pixel of Meagan and the bench is fully from the reduced drawing.
- Note: several attempts to regenerate Meagan smaller with the image generator did not hold the target size or the v8 likeness. Reducing the clean v8 drawing keeps the exact v8 look, which is what the review asked to keep.

## Pixel diff against v8

- Changed pixels: 10,477, all inside x 1998–2139, y 1148–1273 (the Hub east bench).
- Bridge region (x 880–1440, y 1680–2160): identical to v8.
- Everything outside the box above: identical to v8.

## Measurements (ruled crops, by eye, ±2 px)

| Item | Measurement |
|---|---|
| Meagan seated, hair top | about y 1185 |
| Meagan seated, shoe soles | about y 1256 |
| **Meagan seated height** | **about 71 px** (v8 about 100 px; target 68–76) |
| Standing-equivalent (÷ 0.65) | about 109 px |
| Bench width | about 107 px (left end about x 2007, right end about x 2114) |

Three nearest standing figures, head to sole:

| Figure | Position | Height |
|---|---|---|
| Woman in purple shirt, below-right of the bench | about x 2075, y 1262–1366 | about 104 px |
| Man in red shirt, right of the bench | about x 2170, y 1178–1268 | about 90 px |
| Woman in blue shirt, right of the bench | about x 2240, y 1185–1275 | about 90 px |

At about 71 px seated, Meagan now reads smaller than the standing people around her, as in v7.

## Key

- `F4` box updated to `[2033, 1184, 2082, 1257]` to frame the smaller figure. All other boxes, including `F7`, are unchanged from v8.
- The key is **not** claimed verified. That is for Claude's check.

## Files

- `spreads/01-magic-kingdom/unified-4k-v9/spread_01_mk_unified_4k_v9.png`
- `spreads/01-magic-kingdom/unified-4k-v9/spread_01_mk_unified_v9_preview.png`
- `spreads/01-magic-kingdom/unified-4k-v9/spread_01_mk_unified_v9_key.json`
- `spreads/01-magic-kingdom/unified-4k-v9/key_boxes_over_art.jpg`
- `spreads/01-magic-kingdom/unified-4k-v9/native_crops/crop_meagan_full_v9.png` (native, same window as v8)
- `spreads/01-magic-kingdom/unified-4k-v9/native_crops/crop_meagan_v9_zoom.png` (4x, same window as v8)
- `spreads/01-magic-kingdom/unified-4k-v9/passkit/`, `spreads/01-magic-kingdom/unified-4k-v9/scalezoom/`

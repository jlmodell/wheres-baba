# Spread 01 (Magic Kingdom): unified 4K v10 fixes

**Base:** `spreads/01-magic-kingdom/unified-4k-v9/spread_01_mk_unified_4k_v9.png`
**Output:** `spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_4k_v10.png`
**Scope:** only the two small leftovers beside Meagan's bench flagged in `reviews/spread_01_magic_kingdom_review_unified_4k_v9.md`. Meagan's figure, her bench, the Adventureland bridge and the rest of the page are untouched.

## 1. Brown fragment above Meagan (about 2055–2075, 1152–1166)

The rounded brown shape on the stone ledge is replaced with hand-inked stone from the same ledge, taken from clean stone about 18 px to the left in v9 itself (a local reconstruction, not a cutout sprite). The clone keeps the ledge's ink weight and mortar lines, and the ledge's dark right edge against the foliage is kept. The repair is blended with a soft feather of about 1 px only at its outer edge. Changed pixels: x 2048–2077, y 1149–1172.

Before (v9) and after (v10), native 1:1 crops, 60×45 px:

| Before | After |
|---|---|
| ![fragment before](../spreads/01-magic-kingdom/unified-4k-v10/native_crops/crop_fragment_before_v9.png) | ![fragment after](../spreads/01-magic-kingdom/unified-4k-v10/native_crops/crop_fragment_after_v10.png) |

## 2. Soft grey smudge right of the bench (about 2090–2135, 1240–1270)

The bench's right legs and the paving beside them are restored from the clean in-place generated drawing of Meagan and the bench made during v8 (the source of v9's reduced drawing), aligned to the page. That drawing has crisp black ink outlines on the right legs and crisp paving, so no blur or smearing was used. It is blended with a soft feather of about 1.5 px only at the outer edge, and the left side of the mask stops at x 2084 so it never reaches Meagan. Changed pixels: x 2086–2133, y 1228–1260.

Before (v9) and after (v10), native 1:1 crops, 65×60 px:

| Before | After |
|---|---|
| ![legs before](../spreads/01-magic-kingdom/unified-4k-v10/native_crops/crop_bench_right_legs_before_v9.png) | ![legs after](../spreads/01-magic-kingdom/unified-4k-v10/native_crops/crop_bench_right_legs_after_v10.png) |

## Meagan and bench, before and after (native 1:1, 125×140 px)

| Before (v9) | After (v10) |
|---|---|
| ![meagan before](../spreads/01-magic-kingdom/unified-4k-v10/native_crops/crop_meagan_bench_before_v9.png) | ![meagan after](../spreads/01-magic-kingdom/unified-4k-v10/native_crops/crop_meagan_bench_after_v10.png) |

## Pixel diff against v9

- Changed pixels (any channel differs): **1,486** of 8,294,400.
- All changed pixels lie inside x 2048–2133, y 1149–1260, in two groups: the fragment repair (x 2048–2077, y 1149–1172) and the right-legs repair (x 2086–2133, y 1228–1260).
- Inside Meagan's figure, `F4` box `[2033, 1184, 2082, 1257]`: **0 pixels changed**.
- Outside the two repair zones: **0 pixels changed**.
- Adventureland bridge region (x 880–1440, y 1680–2160): 0 pixels changed.
- Diff map (changed pixels in magenta, 4×): `spreads/01-magic-kingdom/unified-4k-v10/native_crops/diff_map_v9_to_v10_4x.png`

Meagan stays exactly as in v9 (about 71 px seated, whole, unclipped).

## Key

`spread_01_mk_unified_v10_key.json` is identical to the v9 key (19 targets, `F4` `[2033, 1184, 2082, 1257]`). The key is **not** claimed verified; that is for Claude's check.

## Files

- `spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_4k_v10.png`
- `spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_v10_preview.png` (1920×1080)
- `spreads/01-magic-kingdom/unified-4k-v10/spread_01_mk_unified_v10_key.json`
- `spreads/01-magic-kingdom/unified-4k-v10/key_boxes_over_art.jpg`
- `spreads/01-magic-kingdom/unified-4k-v10/native_crops/`
- `spreads/01-magic-kingdom/unified-4k-v10/passkit/`, `spreads/01-magic-kingdom/unified-4k-v10/scalezoom/`

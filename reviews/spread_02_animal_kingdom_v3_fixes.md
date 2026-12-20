# Spread 02 (Animal Kingdom) — unified native-4K v3 fixes

Base: `spreads/02-animal-kingdom/unified-4k-v2/spread_02_ak_unified_4k_v2.png`.
Output: `spreads/02-animal-kingdom/unified-4k-v3/spread_02_ak_unified_4k_v3.png` (3840×2160), preview `spread_02_ak_unified_v3_preview.png` (1920×1080), key `spread_02_ak_unified_v3_key.json` (20 targets, same as v2; `verified: false`).
No new Claude review of v2 was on `main` when this started (latest was `49f6d5e`, Hollywood Studios partial v1), so the v3 scope comes from the v2 fixes log and helpme.md.

**This is a partial v3.** Finished: bonus items, drummers, the bottom-edge repaint, and some seam work. Not done: the crowd cleanup around Baba/Jeff/Hannah and around Mimi, and the seams at y≈1648 and x≈3799. Details are under "Left for the next pass".

No GrabCut cutouts were used. The only composites from v2 are the tight restores of Baba, Jeff and Hannah (see section 3).

## Family scale (ruled 3x scalezoom crops, compared with the 3 nearest standing adults)

The v3 family figures are the v2 figures. F2, F4, F6, F7 and F8 are pixel-identical to v2. F1 (Baba), F3 (Jeff) and F5 (Hannah) were restored from v2 after the drummer repaint overwrote them, so their heights match v2.

| ID | Person | v3 height (px) | Nearest standing adults (px) | Local adult mean | Ratio to local adult | v2 vs target |
|---|---|---|---|---|---|---|
| F1 | Baba | ~85 | ~94, ~95, ~92 | ~94 | ~0.90 | -6% |
| F2 | Mimi | ~99 | ~104, ~106, ~108 | ~106 | ~0.93 | 0% |
| F3 | Jeff | ~110 | ~112, ~115, ~108 | ~112 | ~0.98 | -2% |
| F4 | Meagan (seated) | ~56 | bench-side adults ~100 | ~100 | seated ~0.56 | +2% |
| F5 | Hannah | ~93 | ~104, ~100, ~98 | ~101 | ~0.92 | +12% |
| F6 | Alex | ~51 incl. ears | ~75, ~72, ~70 | ~72 | ~0.71 | -7% vs local |
| F7 | Joey | ~85 | ~90, ~88, ~86 | ~88 | ~0.97 | -2% |
| F8 | Jon | ~86 | ~88, ~90, ~86 | ~88 | ~0.98 | -1% |

All eight are intact and within 15% of local scale, as in v2. Hannah is still the largest deviation (+12%).

Caveat on F1: one of the new crowd-scale drummers stands directly behind Baba, and his djembe is right beside Baba's legs. Baba himself is the untouched v2 figure, but the overlap makes him harder to pick out. This needs a look in review.

## What changed

### 1. Bonus items: spread out, resized, counts
- **B2, Alex's magic wand.** Moved off the Discovery Island bench near Meagan (F4) and B4 to the Asia temple steps, box [3058, 800, 3158, 868]. It is a white shaft with a banded handle and a white star tip, with no glow. The old bench spot was repainted with plain wooden bench slats (compare `native_crops/old_bench_items_cleared_v2top_v3bottom.png`).
- **B4, Mimi's mini table vacuum.** Moved to the wooden footbridge near Pandora, box [1328, 1688, 1366, 1732], about 38×44 px. It is drawn as a small light-blue dome on a dark brush-ring base, with an ink outline.
- **B3, Hannah's dance shoes and pink compact.** Moved out of the DinoLand dig pit, where it touched B6a, onto Discovery Island paving, box [2286, 1558, 2328, 1586]. It was shrunk from ~125 px wide to 42×28 px, about a third of a nearby standing figure. B6a stays alone in the dig pit.
- B2, B4 and F4 are now in different areas of the park. In v2 they were within ~250 px of each other.
- Visual count on the v3 page from the passkit crops: 1 donut (B1), 1 wand (B2), 1 dance shoes + compact (B3), 1 vacuum (B4), 1 AirPods case (B5), 3 pizza slices (B6a/b/c). The key is **not** claimed verified.

### 2. Drummers at crowd scale (x 280–760, y 560–800)
The oversized drummer row was repainted in place with a row of smaller djembe drummers in patterned ochre, rust and brown Harambe performer dress. They are drawn in ink-and-watercolor style on the stone paving, and the ground blends into the surroundings. The drummers are about 70–105 px tall on the page, against ~90–100 px for nearby standing visitors.

Caveats:
- The right-hand drummers (next to Baba) are at the top of that range, about 100–105 px. The left-hand drummers are smaller, about 70–80 px. The row is therefore not uniform.
- Some drummer faces are a little soft compared with the crispest crowd figures.

### 3. Family protection
The drummer/Harambe repaint covered the whole area around Baba, Jeff and Hannah and replaced or softened them: Baba was painted over by a drummer, and Jeff and Hannah were softened. All three were restored from v2 with tight silhouette masks and a 1.6 px feather. They are visually identical to v2; small pixel differences remain only along the feathered mask edges. F2, F4, F6, F7 and F8 are unchanged from v2.

### 4. Bottom edge (x 1700–2560, y 2110–2135)
The soft bottom strip was repainted with crisp hand-inked paving stones and crisp lower legs, shoes and cast shadows that match the crowd above it.

### 5. Seams
- **x≈1215 (measured at x=1217).** Smoothed with a local tone correction. A faint vertical tone step is still visible in parts of the water and bridge area (`native_crops/seam_x1217_v2top_v3bottom.png`). Partly improved.
- **y≈1160 (measured at y=1162).** Tone-corrected. The step is reduced but not fully gone.
- **y≈1648 and x≈3799.** Not corrected in v3.

## Left for the next pass
1. Crowd cleanup around Baba/Jeff/Hannah (x 700–1100, y 550–950). Candidate repaints were generated, but none was committed because the drummer pass had overwritten the family. Apart from the new drummers, the background crowd there is still the v2 crowd.
2. Crowd cleanup around Mimi. Not applied; the Mimi area is identical to v2.
3. Seams at y≈1648 and x≈3799. Not done. Residual tone steps remain at x≈1217 and y≈1162.
4. Even out the drummer sizes and separate the drummer standing behind Baba from him.

## Files
- `native_crops/`: unscaled native crops of every fixed area. The before/after pairs show v2 on top and v3 below, separated by a red line.
- `passkit/`: output of `reviews/tools_passkit.py`.
- `scalezoom/`: ruled crops from `reviews/tools_scalezoom.py`.

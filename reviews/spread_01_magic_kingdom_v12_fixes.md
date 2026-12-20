# Spread 01 (Magic Kingdom): unified 4K v12, crowd repaint Regions 2-10

**Base:** `spreads/01-magic-kingdom/unified-4k-v11/spread_01_mk_unified_4k_v11.png` (v11 with Region 1 and its touch-up)
**Output:** `spreads/01-magic-kingdom/unified-4k-v12/spread_01_mk_unified_4k_v12.png` (3840x2160), plus `spread_01_mk_unified_v12_preview.png` (half size) and the key `spread_01_mk_unified_v10_key.json` (byte-identical copy, not claimed verified).
**Scope:** Regions 2-10, one image-edit pass each (9 passes total). Region 1 is carried over from v11 unchanged; the five Region 1 leftovers in the review were left as they are because Jeff said Region 1 was "good enough". Claude's 10:55 ET note asked for a new `unified-4k-v12` folder, so the result is saved there and v11 is untouched.

## Method

- Each region started from the current v11 pixels (identical to the kit crops for regions 2-10). The crop was padded with a mirror border to the nearest supported aspect ratio (4:3, 16:9, 1:1 or 9:16) so nothing is stretched.
- One image-edit pass per region asked for the abstract crowd to be redrawn as inked, faced Where's Waldo?-style guests, with the paving, buildings, rails, water and props kept.
- Each result was scaled back to the padded size, unpadded to the exact region size, and pasted only where the region's `NN_*_mask.png` is white. Alpha ramps over about 6 px from the mask edge, measured inward from the black pixels, and is strictly 0 wherever the mask is black, so protected targets stay as they were.

## Native crops (unscaled, from the v12 PNG)

### Region 02: hub west, around Mimi (Mimi and B1 are black in the mask)

![Region 02](unified-4k-v12/region_02_hub_west_native.png)

### Region 03: band below the castle bridge

![Region 03](unified-4k-v12/region_03_band_below_castle_bridge_native.png)

### Region 04: Fantasyland forecourt

![Region 04](unified-4k-v12/region_04_fantasyland_forecourt_native.png)

### Region 05: foot of the villains queue

![Region 05](unified-4k-v12/region_05_villains_queue_foot_native.png)

### Region 06: pineapple stand

![Region 06](unified-4k-v12/region_06_pineapple_stand_native.png)

### Region 07: Frontierland dock

![Region 07](unified-4k-v12/region_07_frontierland_dock_native.png)

### Region 08: rocket ramp

![Region 08](unified-4k-v12/region_08_rocket_ramp_native.png)

### Region 09: shop right of the Emporium

![Region 09](unified-4k-v12/region_09_shop_right_of_emporium_native.png)

### Region 10: hub-to-tavern path

![Region 10](unified-4k-v12/region_10_hub_to_tavern_path_native.png)

## Notes

- The crowds in regions 2-10 are now drawn guests with faces, hair and varied clothing, at about the local figure size. Poses are mostly walking or standing; a few strollers and snack moments appear (for example region 06).
- Known leftovers from the single passes: Region 07 (Frontierland dock) and Region 09 (shop right of the Emporium) each contain a few guests in red-and-white striped shirts, which the brief said to avoid. Some guests still stand with arms down. These were not re-edited, to stay within one pass per region.
- The web app now serves v12 (`web/spreads.config.json`, `web/data/spreads.json`, `web/public/spreads/magic-kingdom/*-b1sr2yo.webp`). The 36x24 poster was not regenerated.

## check_repaint.py output

```
$ python3 reviews/mk_v10_crowd_repaint_kit/check_repaint.py spreads/01-magic-kingdom/unified-4k-v12/spread_01_mk_unified_4k_v12.png
changed outside mask: 0 px (must be 0, a soft feather of a few px at mask edges aside)
changed inside mask: 61% of masked area
  01_awnings_lamp_post: 66% repainted
  02_hub_west: 63% repainted
  03_band_below_castle_bridge: 66% repainted
  04_fantasyland_forecourt: 63% repainted
  05_villains_queue_foot: 57% repainted
  06_pineapple_stand: 45% repainted
  07_frontierland_dock: 61% repainted
  08_rocket_ramp: 71% repainted
  09_shop_right_of_emporium: 73% repainted
  10_hub_to_tavern_path: 54% repainted
```

## Touch-up: Gaston / Jeff (F3) scene

Jeff circled a smudged girl in a purple/pink shirt walking right in front of Gaston, just right of Jeff (F3, bald, royal-blue Bills shirt, taking a photo); her head merged into Gaston's hand/egg.

- One image-edit pass on a tight 152x204 crop (x 2806-2958, y 930-1134). The girl was removed and replaced with cobblestone paving, and Gaston was redrawn standing cleanly with his full lower body: red tunic, dark pants, brown boots, holding his eggs, with a clear face.
- Only a feathered mask around the girl and Gaston was pasted back (changed area x 2806-2864, y 970-1076, 5,716 px, about 6 px feather). Jeff (F3) has 0 changed pixels, and so do all the other 18 key targets. Gaston is not a key target (E1-E3 are elsewhere).
- Preview regenerated at half size. Web images resynced to `*-b1fj2yo.webp`.

![Jeff and Gaston after fix](unified-4k-v12/gaston_jeff_fix_native.png)

Family-scene audit (F1-F8), visual only, nothing else edited: F8 Jon (Dole Whip stand) has a glaring oddity right beside him. Just left of Jon there is a small pale grey/white figure with no clear face, next to the girl in the red vest. F1, F2, F4, F5, F6 and F7 look clean around the family member. F3 is fixed as above.

## Touch-up: Jon (F8) Dole Whip stand scene

The family-scene audit found a small pale grey/white faceless blob figure just left of Jon (F8, green shirt, carrying 2 Dole Whips), between Jon and the girl in the red shirt.

- One image-edit pass on a tight 152x202 crop (x 190-342, y 1836-2038). The blob was removed and replaced with the stand's background paving/shadow, and the girl's right arm (previously hidden behind the blob) came out clean.
- Only a feathered mask traced to the blob was pasted back (changed area x 246-271, y 1899-1974, 1,406 px). The blob's pale shoe tip reaches x 272-273, which is inside Jon's key box [272, 1836, 344, 1974], so that ~2x3 px sliver was deliberately left untouched to keep F8 at 0 changed pixels; it reads as a tiny pale speck at the foot of the thin background pole.
- Jon (F8) and all 19 key targets: 0 changed pixels.
- Preview regenerated at half size. Web images resynced to `*-b1g52yo.webp`.

![Jon and the Dole Whip stand after fix](unified-4k-v12/jon_dole_whip_fix_native.png)

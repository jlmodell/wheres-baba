# Magic Kingdom v10 crowd repaint kit

For the ten regions in `../spread_01_magic_kingdom_crowd_survey_v10.md`.

- `NN_name_crop.png`: the region from v10 at native resolution.
- `NN_name_mask.png`: white = repaint, black = keep. Family and hidden-item boxes (with a 24 px margin) are black, so they cannot be overwritten.
- `mask_full_3840x2160.png`: the same mask for the whole page.
- `regions.json`: region boxes in 4K pixels and which key targets sit inside each.
- `check_repaint.py NEW.png`: fails if anything outside the mask changed, and reports how much of each region was actually repainted.

Target look for the repaint: the Oviedo base crowd. Drawn, faced, varied people at the local figure size, with different hair, hats, bags, ages and poses, and small bits of activity. Keep the same paving, buildings and props; replace only the people.

Suggested order: region 01 first, alone, then run the check and post a native crop before doing the rest.

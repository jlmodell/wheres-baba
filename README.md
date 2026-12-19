# Where's Baba?

A Christmas 2026 *Where's Waldo?*-style seek-and-find gift **from Meagan Modell for Jeff's father-in-law, Baba**.
This repo is the working handoff for the project: approved character references, the style/iteration proofs, every Magic Kingdom spread attempt so far (with Jeff's feedback), and the plan for finishing it.

> **Current status (Dec 19, 2026):** No spread is approved yet. The latest Magic Kingdom spread (a 3×3 tile stitch) was rejected by Jeff because the quadrants were jarring and rides were cut up by "invisible walls". The new direction is **whole-scene-first**: one unified, flowing Magic Kingdom composition, then a 4K enhancement pass. The first unified layout draft is in [`proofs/07_spread_01_mk_unified_layout.png`](proofs/07_spread_01_mk_unified_layout.png) and has **not** been reviewed by Jeff yet.

---

## 1. Project overview

- **What:** a personal *Where's Waldo?* book where the "Waldo" is **Baba**, hidden along with the rest of the family in nine busy scenes from places Baba loves.
- **Who it's for:** Baba (Jeff's father-in-law). **Gift from:** Meagan Modell.
- **Occasion:** Christmas 2026.
- Jeff's standing instruction: **get the images right before making any video, and don't rush.**

## 2. Target deliverables

| # | Deliverable | Spec |
|---|---|---|
| 1 | **9 spreads + 1 cover** | Native **4K, 3840×2160**, uncompressed PNG. Printed as posters at Staples and backed up to Google Drive. Cover: *Where's Baba*, with Baba in the center. |
| 2 | **Separate printable Answer Key** | Kept **out of the video**. Backed by JSON coordinate keys (one per spread) giving each target's pixel/normalized position. |
| 3 | **4K YouTube TV video** | About **6 minutes per scene**, with fade-ins and fun music, so viewers on the TV can find everyone and the Easter eggs. |

Every spread hides **all 9 family members** and **all 6 bonus items**, plus location-specific Easter eggs.

## 3. The cast: all 9 family members

Approved character references are in [`characters/`](characters/); see [`characters/character-sheet.png`](characters/character-sheet.png) for the labeled sheet.
Style of the characters: stylized classic *Where's Waldo* look, "a smidge less realistic" (approved by Jeff on Dec 19, 2026).

| Character | Height | Look | Personal touches / rules |
|---|---|---|---|
| **Baba** | ~5'10" | Short gray hair, neat gray beard; **black starburst / "100" t-shirt**, **blue cargo shorts**, **rust sneakers** | Loves **pizza**. Former court clerk & union president for a decade in Lower Manhattan; used to walk across the Brooklyn Bridge at lunch. The star of the book, usually drawn **biting a pretzel**. |
| **Mimi (Lori)** | ~5'8" | Baba's wife; short brown hair, gray zip cardigan, white pants | Loves **wigs & hair toppers**. Likes to know where the family will be and when on trips (peace of mind), so she is a natural fit for "checking a map" scenes. |
| **Jeff** | 6'1" | Bald, neat beard, royal-blue **"Go Bills" / Buffalo Bills** shirt | **Loves Gaston.** In Magic Kingdom he should be **taking a photo with Gaston while Gaston juggles eggs**. |
| **Meagan** | 5'2" | Jeff's wife; glasses, light-blue tee, jeans | Name is pronounced **"MAY-gen"** (rhymes with Reagan). **Always building LEGOs**, so she is drawn building a LEGO set. |
| **Hannah** | 5'0" | Daughter; long wavy hair (**Irish-dance big hair**), pink tee, denim shorts | Irish-dance big hair and **hip-hop recital outfit**. |
| **Alex** | 4'8" | 8-year-old son (3rd grade); blue Mickey-ear hat, white castle tee | **Harry Potter / magic wand** vibe. |
| **Joey** | ~6'0" | Meagan's brother; beard, glasses, blue cap, blue plaid shirt over blue tee | |
| **Jon** | ~6'0" | Joey's boyfriend; beard, olive tee, jeans | **MUST be drawn WITHOUT sunglasses.** |
| **Pretzel** | dog | Joey & Jon's **curly reddish-brown goldendoodle girl** | **Jeff asked for Pretzel WITHOUT the hot dog costume**: natural goldendoodle look, on a **clean SINGLE leash**. ⚠️ AI generations tend to give her a **double leash**, so check every image. (The reference PNG `characters/pretzel.png` is the earlier costume version; see note below.) |

> **Note on `characters/pretzel.png`:** the approved reference cutouts were made before Jeff asked for no costume, so this PNG shows Pretzel **in the hot dog costume**. Use it for her fur color, curls and face only. In the scenes, draw her as a natural goldendoodle on one leash, as in [`spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/qa_all_targets.png`](spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/qa_all_targets.png).

Relative heights used for scaling (Jeff = 1.0): Joey/Jon 0.985, Baba 0.96, Mimi 0.93, Meagan 0.85, Hannah 0.82, Alex 0.765, Pretzel 0.42.

## 4. The 6 hidden bonus items

Small, realistic scale; they work well tucked near the edges. Reference cutouts: [`characters/bonus-items/`](characters/bonus-items/).

1. **Pretzel's pink-frosted donut bite toy**: a small pink donut with a bite taken out
2. **Alex's magic wand**
3. **Hannah's dance shoes & makeup compact**
4. **Mimi's mini table vacuum**
5. **Baba's AirPods**
6. **Hidden pepperoni pizza slices** (Baba loves pizza!)

## 5. The 9 planned locations + requested Easter eggs

| # | Location | Notes / requested Easter eggs |
|---|---|---|
| 1 | **Magic Kingdom** | Upcoming **Villains Land**; **Jeff taking a photo with Gaston juggling eggs**; **two Disney custodial janitors drumming on upside-down metal trash cans**; **frozen Walt head in a glass cryo-jar watching a computer screen**; Dapper Dans; **continuous, edge-to-edge Main Street trolley tracks**. |
| 2 | **Animal Kingdom** | Unique park themes & mini-scenes |
| 3 | **Hollywood Studios** | Upcoming **Monsters, Inc. Land** + unique park themes |
| 4 | **EPCOT** | Unique park themes |
| 5 | **Publix** | Baba's regular grocery store |
| 6 | **Aldi** | Baba's other regular grocery store |
| 7 | **Oviedo on the Lake Park** | Baba's local park |
| 8 | **Lower Manhattan by the Courts** | Baba's decade as court clerk & union president |
| 9 | **Brooklyn Bridge** | Baba's lunchtime walks |
| Cover | ***Where's Baba*** | Baba in the center |

## 6. Visual direction

- **Style:** Martin Handford *Where's Waldo?* **ligne-claire 2D ink-and-watercolor**: crisp thin black ink lines, flat hand-tinted gouache/watercolor fills. **No 3D shading, no painterly blur.**
- **Perspective:** true high-angle **bird's-eye isometric** (~50°–60° parallel projection), **uniform small figure scale**.
- **Content:** dozens of chaotic, location-specific **mid-action mini-scenes** happening at once; **zero camera-staring photo ops**; diverse, non-clone crowds; real venue details and funny oddities.
- **Integration:** everything must be **fully drawn into the scene**. Jeff rejected early spreads where the family was pasted on top in the same pose, and where upscaling left backgrounds blurry/abstract. Correct scale, clean anatomy, varied crowd faces and outfits, and the family actually hidden.

## 7. Iteration log: what each file is and what Jeff said

### Early attempts (not in this repo)
The first full spreads (`final/spread_01.png` … `spread_09.png` on the working box) composited cut-out family sprites onto generated backgrounds. Jeff rejected them: the family was pasted on in the same pose instead of painted in, and upscaling left the backgrounds blurry. The agreed fix was to finish one clean tile test first.

### Proofs (`proofs/`)

| File | What it is | Outcome |
|---|---|---|
| `01_poc_waldo_quadrant_mk_v1.png` | First eye-level Main Street *Where's Waldo* quadrant proof (1280×720). | Superseded by v2/v3. |
| `02_poc_waldo_quadrant_mk_v2.png` | Eye-level quadrant, v2. | Superseded. |
| `03_poc_waldo_quadrant_mk_v3.png` | Eye-level quadrant, v3: clean anatomy. | Good clean-anatomy test, but **eye-level / straight-on**, not the isometric bird's-eye view Jeff wanted. |
| `04_poc_isometric_waldo_mk.png` | **First full-park isometric proof** (1280×720). | **Right isometric vibe**, but cramming ~80 tiny figures into 1280×720 starved faces, hands and limbs of pixels ("Lots of oddities. Tracks don't complete - shirts are cut off and begin again"). |
| `05_poc_isometric_tile_mk_v2.png` | **1/9th zoomed-in isometric tile** (1280×720): Jeff photographing Gaston juggling eggs (one splattered), Baba biting a pretzel, Pretzel, the drumming janitors, pizza slice, bitten pink donut, continuous tracks. | Jeff: **"Best so far."** Flagged only **Pretzel's double leash**, and asked **"Can you also do one without the costume on her?"** |
| `06_master_layout_guide_for_3x3_tiles.png` | The empty 3×3 park layout guide (Villains Land top-left, castle top-center, Tomorrowland top-right, Adventureland, Hub, Gaston's Tavern, Main Street along the bottom) used to generate the 9 tiles of the tiled iso spread. | Shows the planned zoning; the tile-by-tile generation is what caused the grid problem. |
| `07_spread_01_mk_unified_layout.png` | **First whole-scene unified Magic Kingdom layout draft** (1280×720), made after the tiled spread was rejected. One continuous park, no grid: Villains Land top-left, castle center, Tomorrowland top-right, Adventureland left, Main Street bottom. | **Not yet reviewed by Jeff.** Next step is to get his approval of the layout before any 4K work. |

### Spreads (`spreads/01-magic-kingdom/`)

| Folder | Contents | Outcome |
|---|---|---|
| `earlier-iteration-non-isometric/` | `spread_01_magic_kingdom_4k.png` (3840×2160), `…_preview.png` (1920×1080), `…_key.json`, `qa_all_targets.png` | Earlier **eye-level Main Street** Magic Kingdom spread (pre-isometric). Superseded when Jeff set the isometric bird's-eye direction. |
| `earlier-iteration-tiled-iso-rejected/` | `spread_01_magic_kingdom_iso_4k.png` (3840×2160), `…_iso_preview.png`, `…_iso_key.json`, `qa_all_targets.png`, `qa_horizontal_seams.png`, `qa_vertical_seams.png` | The 3×3 native-4K isometric spread. Individual targets were crisp (see `qa_all_targets.png`: all family members, Pretzel without costume on a single red leash, all bonus items, Villains Land, Walt in the cryo-jar, drumming janitors, Jeff + Gaston juggling eggs, Dapper Dans). **But Jeff rejected it:** *"It's so jarring the quadrants. My eyes hurt seeing it - something must be stitched too hard. Also everyone's placement is so unnatural"* and *"You cut up rides in quadrants with invisible walls."* Generating the 9 tiles independently created a **visible 3×3 grid of boxed-off quadrants, with invisible walls/hedges cutting rides at the seams**, and stiff, evenly spaced character placement. |

**JSON key formats**
- `spread_01_magic_kingdom_iso_key.json`: `targets[]` with `id`, `category` (`family`, `bonus_item`, Easter egg), `name`, `zone` (tile row/col), `bbox` [x0,y0,x1,y1] in 3840×2160 pixels and `bbox_norm`.
- `spread_01_magic_kingdom_key.json`: `family{}` and `bonus{}`, each with `px` center, `norm_xy` and `bbox_px`.

These keys only describe the rejected/superseded spreads; new spreads will need new keys.

## 8. Recommended next workflow: whole scene first, then 4K overlapping enhancement

1. **Generate ONE unified, organic whole-park isometric composition** (1280×720 is fine for layout), with **zero grid**: rides, paths, water and crowds flowing naturally across the whole page. Draft: `proofs/07_spread_01_mk_unified_layout.png`.
2. **Get Jeff's approval of the layout and flow** before doing any detail work.
3. **Upscale to 4K (3840×2160)** and run **overlapping, zoomed-in sharpening and cameo-painting passes**. Each pass covers a region that overlaps its neighbors, so there are never tile boundaries. Paint the family, bonus items and Easter eggs into the scene in these passes.
4. **Zoomed-in QA of every target and every region** before showing Jeff. Checklist:
   - clean faces, hands, limbs; shirts/patterns not cut off and restarted
   - continuous paths and trolley tracks, edge to edge
   - **Pretzel: no costume, exactly ONE leash**
   - **Jon: no sunglasses**
   - all 9 family members + all 6 bonus items present, small and naturally placed (not evenly spaced, not posing)
   - no grid lines, seams, or walls/hedges that cut rides
   - true ligne-claire ink-and-watercolor look, no 3D shading or blur
5. Repeat for spreads 2–9 and the cover; build the answer key JSON per spread; only then make the video.

## 9. Directory & file map

| Path | What it is |
|---|---|
| `README.md` | This handoff document. |
| `characters/baba.png` | Approved Baba reference (transparent PNG). |
| `characters/mimi.png` | Approved Mimi reference. |
| `characters/jeff.png` | Approved Jeff reference. |
| `characters/meagan.png` | Approved Meagan reference (holding small LEGO bricks). |
| `characters/hannah.png` | Approved Hannah reference. |
| `characters/alex.png` | Approved Alex reference (Mickey-ear hat). |
| `characters/joey.png` | Approved Joey reference. |
| `characters/jon.png` | Approved Jon reference (no sunglasses). |
| `characters/pretzel.png` | Pretzel reference, **earlier hot-dog-costume version** (use for fur/face; draw her without costume now). |
| `characters/character-sheet.png` | Labeled sheet of all 9 references with pixel sizes. |
| `characters/bonus-items/donut.png` | Pretzel's pink donut bite toy. |
| `characters/bonus-items/wand.png` | Alex's magic wand. |
| `characters/bonus-items/shoes_mirror.png` | Hannah's dance shoes & makeup compact. |
| `characters/bonus-items/vacuum.png` | Mimi's mini table vacuum. |
| `characters/bonus-items/airpods.png` | Baba's AirPods. |
| `characters/bonus-items/pizza.png` | Hidden pepperoni pizza slice. |
| `proofs/01_poc_waldo_quadrant_mk_v1.png` | Eye-level quadrant proof v1. |
| `proofs/02_poc_waldo_quadrant_mk_v2.png` | Eye-level quadrant proof v2. |
| `proofs/03_poc_waldo_quadrant_mk_v3.png` | Eye-level quadrant proof v3 (clean anatomy, not isometric). |
| `proofs/04_poc_isometric_waldo_mk.png` | First full-park isometric proof (right vibe, pixel-starved). |
| `proofs/05_poc_isometric_tile_mk_v2.png` | Zoomed-in 1/9 isometric tile, "Best so far". |
| `proofs/06_master_layout_guide_for_3x3_tiles.png` | Empty park layout guide used for the 3×3 tiled spread. |
| `proofs/07_spread_01_mk_unified_layout.png` | First unified whole-scene Magic Kingdom layout draft (awaiting Jeff's review). |
| `spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/spread_01_magic_kingdom_iso_4k.png` | 3×3 tiled isometric 4K spread (rejected: jarring quadrants). |
| `spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/spread_01_magic_kingdom_iso_preview.png` | 1920×1080 preview of the above. |
| `spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/spread_01_magic_kingdom_iso_key.json` | Coordinate key for the tiled iso spread. |
| `spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/qa_all_targets.png` | Zoomed crops of every target in the tiled iso spread. |
| `spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/qa_horizontal_seams.png` | Horizontal seam QA strips of the tiled iso spread. |
| `spreads/01-magic-kingdom/earlier-iteration-tiled-iso-rejected/qa_vertical_seams.png` | Vertical seam QA strips of the tiled iso spread. |
| `spreads/01-magic-kingdom/earlier-iteration-non-isometric/spread_01_magic_kingdom_4k.png` | Earlier eye-level Magic Kingdom 4K spread (superseded). |
| `spreads/01-magic-kingdom/earlier-iteration-non-isometric/spread_01_magic_kingdom_preview.png` | 1920×1080 preview of the above. |
| `spreads/01-magic-kingdom/earlier-iteration-non-isometric/spread_01_magic_kingdom_key.json` | Coordinate key for the earlier eye-level spread. |
| `spreads/01-magic-kingdom/earlier-iteration-non-isometric/qa_all_targets.png` | Target crops for the earlier eye-level spread. |

Scratch files, intermediate tiles, masks, upscaler models and one-off scripts from the working folder were deliberately left out.

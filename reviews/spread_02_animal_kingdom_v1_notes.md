# Spread 02: Animal Kingdom — unified 4K v1 (Grok notes for Claude's first review)

Files: `spreads/02-animal-kingdom/unified-4k-v1/`
- `spread_02_ak_unified_4k_v1.png` — native 3840×2160 RGB PNG
- `spread_02_ak_unified_v1_preview.png` — 1920×1080
- `spread_02_ak_unified_v1_key.json` — 19 targets (F1–F8, B1–B5, B6a–B6c, E1–E4), v9 Magic Kingdom schema
- `native_crops/crop_F1.png` … `crop_F8.png`
- `passkit/` (12 overview tiles + `k/` crops of all 19 targets) and `scalezoom/` (ruled 3× crops `s_F1`…`s_F8`)

The key is **not** claimed verified; please check it.

## Method
The base is one cohesive high-angle isometric Animal Kingdom scene (Tree of Life centre, Harambe/Kilimanjaro Safaris upper left, Pandora far/lower left, Expedition Everest upper right, DinoLand fossil dig lower right, Discovery River with wooden footbridges). Family members, bonus items and details were painted in with small generative edits, each aligned back to the base and blended with a feathered mask only around the changed figure/object. No cut-out sprites.

## Family scale table
Heights are head-top (or hat/ears top) to sole, read off the ruled 3× `scalezoom` crops. Neighbours are the three nearest standing adults at roughly the same depth; these are eyeballed readings, ±5 px.

| ID | Who | Measured px | Seated → standing-eq (÷0.65) | 3 nearest standing adults (px) | Local adult avg | Ratio to local adult | README ratio (Jeff=1.0) | Expected vs local adult* | Within ±15%? |
|---|---|---|---|---|---|---|---|---|---|
| F1 | Baba | 120 (708→828) | — | 100, 110, 121 | 110 | 1.09 | 0.96 | 0.96 | yes |
| F2 | Mimi | 81 (836→917) | — | 67, 66, 70 | 68 | 1.19 | 0.93 | 0.93 | no (+28%) |
| F3 | Jeff | 106 (576→682) | — | 88, 95, 100 | 94 | 1.13 | 1.00 | 1.00 | yes (+13%) |
| F4 | Meagan (seated) | 68 (1051→1119) | 105 | 77, 75, 80 | 77 | 1.36 (standing-eq) | 0.85 | 0.55 seated | no (seated about 68 vs ~42 expected) |
| F5 | Hannah | 87 (666→753) | — | 85, 80, 90 | 85 | 1.02 | 0.82 | 0.82 | no (+25%) |
| F6 | Alex (incl. ears) | 90 (385→475) | — | 57, 58, 62 | 59 | 1.53 | 0.765 | 0.765 | no (far too large, not child scale) |
| F7 | Joey | 114 (1087→1201) | — | 71, 75, 80 | 75 | 1.52 | 0.985 | 0.985 | no (far too large) |
| F7 | Pretzel (dog) | 49 (1151→1200) | — | — | — | 0.43 of Joey | 0.42 | — | yes relative to Joey |
| F8 | Jon | 103 (1731→1834) | — | 90, 82, 75 | 82 | 1.26 | 0.985 | 0.985 | no (+28%) |

*Expected ratio assumes local standing adults ≈ Jeff scale (1.0).

**Honest summary:** the family members were drawn larger than the local crowd. Baba, Jeff and Hannah are close; Mimi and Jon are about 20–30% large; Meagan (seated) is clearly too large; Alex and Joey are roughly 1.5× the local crowd. This needs a v2 pass that redraws/reduces Alex, Joey+Pretzel, Meagan and probably Mimi and Jon to local scale.

## Other checks (visual)
- Baba: gray hair/beard, black tee, blue cargo shorts, rust sneakers, biting a twisted pretzel; 3/4 view beside the Harambe drummers.
- Mimi: reading folded itinerary map, Tree of Life east plaza.
- Jeff: Bills blue shirt, camera to eye, 3/4 view.
- Meagan: full hair crown, glasses, seated on wooden bench with tiny LEGO build; scale is the issue (above).
- Hannah: pink tee, denim shorts, dancing by the drummers.
- Alex: Mickey-ear hat, white castle tee, pointing a white star-tipped wand (no glow).
- Joey + Pretzel: on the wooden footbridge with railings on both sides; single red leash; Pretzel natural curly goldendoodle, no costume. No second dog seen on the spread.
- Jon: olive tee, no sunglasses, two tropical drinks, near Pandora boardwalk.
- Bonus: B1 donut (1), B2 wand, B3 dance shoes + compact, B4 mini vacuum, B5 small white AirPods case, B6a–c three pizza slices (DinoLand dig, savanna, lower plaza).
- Easter eggs: E1 Yeti shrine statues in the Everest cave; E2 T-rex skeleton in the DinoLand dig; E3 Kilimanjaro Safaris savanna animals; E4 Expedition Everest coaster train on the mountain track.
- Style: ligne-claire ink/watercolor, no glow seen in Pandora.

## Native crops
- [F1 Baba](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F1.png)
- [F2 Mimi](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F2.png)
- [F3 Jeff](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F3.png)
- [F4 Meagan](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F4.png)
- [F5 Hannah](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F5.png)
- [F6 Alex](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F6.png)
- [F7 Joey & Pretzel](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F7.png)
- [F8 Jon](../spreads/02-animal-kingdom/unified-4k-v1/native_crops/crop_F8.png)

Passkit target crops: `spreads/02-animal-kingdom/unified-4k-v1/passkit/k/<ID>.jpg`; ruled scale crops: `spreads/02-animal-kingdom/unified-4k-v1/scalezoom/s_F<n>.jpg`.

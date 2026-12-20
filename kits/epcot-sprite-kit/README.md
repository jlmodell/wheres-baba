# EPCOT Sprite Kit

A blank EPCOT background plus transparent character cutouts, so the crowd can be placed one figure at a time instead of being painted into the scene (which produced the melted, abstract people).

## Contents

| Path | What |
|---|---|
| bg/epcot_blank_bg_4k.png | 3840x2160 empty EPCOT: World Showcase lagoon, Spaceship Earth, monorail, pavilions. No people or animals. |
| sprites/family/ | 9 family cutouts (F1-F8 plus Pretzel), from the approved character sheet |
| sprites/bonus/ | 6 bonus-item cutouts (B1-B6; the pizza slice is placed 3 times) |
| sprites/crowd/ | 17 everyday park guests (includes a wheelchair user, a stroller, a seated elder, kids, couples) |
| sprites/whimsical/ | 18 original whimsical characters (chef, mime, robot, performers, pavilion characters...) |
| sprites/crossover/ | 37 out-of-place Easter eggs, reusable in **both Magic Kingdom and EPCOT** |
| manifest.json | Every sprite: path, category, pixel size, suggested height ratio, notes |
| source_sheets/ | The generated white-background sheets the sprites were cut from |
| tools/extract.py | White-background removal (border flood fill, keeps enclosed whites such as shirts and eyes) |
| tools/contact.py | Contact-sheet builder used for the grey verification sheets |
| tools/clean_bg.py | Clone-stamp cleanup that removed stray figures from the background |

## Crossover sprites (Magic Kingdom and EPCOT)

37 Easter eggs in sprites/crossover/:
- Out-of-place characters: two field medics, three winged gargoyles, knight with ice cream, brass-helmet diver, detective, tourist penguin, Roman centurion with a churro.
- Superhero-style figures: red-and-gold armored hero with iced coffee, star-shield hero with map, winged-helmet hero with pretzel, green strongman with tiny ice cream, masked acrobat, archer, 80s aerobics instructor, pirate captain, caveman with phone, conductor.
- Duck crew: top-hatted wealthy duck with cane, three duck nephews (red, blue, green caps), aviator duck, purple-caped masked duck, red-haired duck girl, spark-plug-helmet rat villain.
- Turtle ninjas: blue, red, orange (with pizza), purple.
- Book cameos Jeff asked for: cameo_waldo, cameo_wenda, cameo_odlaw, cameo_wizard_whitebeard, cameo_woof. Place Waldo far from Baba. Woof is an intentional cameo and is not Pretzel.

Use a handful per scene, not all of them; they are meant to be surprising finds.

## How to composite

1. Load bg/epcot_blank_bg_4k.png as the base layer.
2. Place the family first (F1-F8, Pretzel), then bonus items, then crowd, whimsical and a few crossover sprites.
3. **Depth scaling.** Scale each sprite by the y of its feet. Suggested adult (Jeff = 1.0) height: about 200 px near the bottom edge, about 110 px at the far side of the lagoon, linear in between. Multiply by the sprite's height_ratio in manifest.json.
4. Resize with Lanczos. Most sprites are 220-370 px tall, so foreground placement is near 1:1 and background placement shrinks them. Do not enlarge sprites past about 1.2x.
5. **Contact shadow:** draw a soft dark ellipse under the feet (about 60% of sprite width, 10-15% of height, black at 25-35% opacity, blurred 3-5 px) before pasting the sprite. The sprites themselves have no shadows.
6. Draw back-to-front: sort by foot y ascending so nearer figures overlap farther ones. Let figures stand partly behind railings, hedges and benches where it helps.
7. Paste with the sprite's own alpha (Image.alpha_composite). Do not feather the sprite edges.
8. Keep clear space around each family member so they stay findable but not obvious.
9. Write answer_key.json from the actual pasted bounding boxes (alpha bbox after scaling), using the same target ids as v4 (F1-F8, B1-B6c).

## Known limitations

- The background was rendered at 1280x720 and upscaled 3x, so it is softer than a native 4K render. It is empty, which was the goal.
- Crowd and whimsical sheets were generated at 1280x720, so those sprites are about 220-260 px tall. Crossover sprites are about 290-370 px tall.
- sprites/family/pretzel.png still shows the hot-dog costume. Jeff asked for Pretzel without it.
- Family cutouts are the standing poses from the character sheet, not the scene-specific poses in v4.
- Four generated sheets also contained a copy of the reference figure (Jeff); those copies were excluded.

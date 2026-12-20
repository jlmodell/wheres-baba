# Animal Kingdom Safari & Animals Sprite Kit

Empty 4K Animal Kingdom background, walkable and habitat masks, and 62 transparent cutouts: 55 animals (savanna, water, jungle/canopy, Asia, loose path animals, partial hiding animals) and 7 safari staff/props.

## Contents

| Path | What |
|---|---|
| bg/animal_kingdom_blank_bg_4k.png | 3840x2160 empty Animal Kingdom, no people or animals (copy of `kits/parks-sprite-kit/bg/ak_blank_bg_4k.png`). The 9 Pandora crew are pre-placed in `kits/parks-sprite-kit/bg/ak_prepopulated_4k.png`; their boxes are in `kits/parks-sprite-kit/preplaced_boxes.json`. |
| bg/walkable_mask.png | 3840x2160, white = paved walkways, plazas and bridges where guests walk. |
| bg/habitat_mask.png | 3840x2160 flat colours: savanna `#E6C229`, water `#1B98E0`, trees/canopy `#2E7D32`, rocks/buildings/dino dig fallback `#8D6E63`, paths `#FFFFFF`. |
| sprites/animals/ | 55 animals: male lion, lioness, 3 hyenas, adult elephant + calf, 2 giraffes, 2 zebras, white rhino, wildebeest, 2 gazelles, ostrich, warthog, hippo (full + eyes/ears), alligator (full + back/eyes), 6 flamingo sprites (standing, drinking, walking left, walking right, wings stretched, pair), pelican, otter, 3 ducks, ibis, gorilla, 4 monkeys, sloth, python, macaw, toucan, 2 tigers, komodo, peacock, tortoise, goat, 2 meerkat sprites (sentry trio), and 5 partials (giraffe head/neck, elephant trunk, tiger tail behind rock, monkey arm, crocodile eyes). |
| sprites/safari/ | 7: open-canopy safari truck, keeper cart, guide with binoculars, keeper with bucket, vet with clipboard, photographer with telephoto lens, drummers trio. |
| manifest.json | Every sprite: path, category (`animals` / `safari`), size, `height_ratio` (Jeff = 1.0), `habitat_zone`, `partial` flag; mask colour legend. |
| contact_sheet.png | Mid-grey contact sheet of all 62 sprites. |
| source_sheets/ | The 4 generated white-background sheets. |
| tools/ | extract.py (white removal) and holeviz.py (trapped-white check). |

## How to use

- Put habitat animals inside their zone on `habitat_mask.png` (savanna animals on savanna, hippos/gators/flamingos/ducks in water, monkeys/sloth/birds in canopy). Loose path animals (peacock, ibis, goat, tortoise, meerkats) and safari staff go on `walkable_mask.png`. Partials can peek from behind rocks, hedges, trunks or water edges.
- Depth scaling: adult (1.0) is about 90-100 px tall on the far/top walkways, 130-140 px mid-ground, 180-190 px foreground on the 4K canvas. Multiply by `height_ratio`.
- Soft contact shadow under feet; draw back-to-front by foot y. Water animals that are peeking already include a small ripple.

## Not included (from Claude's 15:15 list)

Giraffe seen from behind, third zebra pose, fruit bats, runaway chicken, gibbon, second peacock, stilt walker, birdwatcher, child in lion-ears hat. Everything else on that list, plus Jeff's lions, hyenas, hippos, gators, elephants and lots of flamingos, is here.

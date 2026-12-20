# Parks Sprite Kit

Three empty 4K park backgrounds (Magic Kingdom, Hollywood Studios, Animal Kingdom), pre-populated copies with the themed crews already placed, and 63 transparent character cutouts: Toy Story, Pandora / Na'vi, Star Wars, Star Wars droids, and Disney Villains.

## Contents

| Path | What |
|---|---|
| bg/mk_blank_bg_4k.png | 3840x2160 empty Magic Kingdom: Cinderella Castle, Main Street, Hub, Fantasyland, Frontierland, Adventureland, riverboat, Space Mountain. No people or animals. |
| bg/hs_blank_bg_4k.png | 3840x2160 empty Hollywood Studios: Chinese Theatre, Tower of Terror, Rock 'n' Roller Coaster, Galaxy's Edge (Millennium Falcon, rock spires), Toy Story Land, Monsters, Inc. No people or animals. |
| bg/ak_blank_bg_4k.png | 3840x2160 empty Animal Kingdom: Tree of Life, Discovery River and bridges, Pandora, Expedition Everest, Harambe, Kilimanjaro Safaris gateway, Asia temple. No people or animals. |
| bg/mk_prepopulated_4k.png | Magic Kingdom with the 10 Disney Villains placed on walkways and plazas (Fantasyland behind the castle, Frontierland, Hub, Tomorrowland, Main Street). |
| bg/hs_prepopulated_4k.png | Hollywood Studios with all 22 Star Wars characters + all 12 droids around Galaxy's Edge and nearby walkways, and all 10 Toy Story characters on the plaza by Toy Story Land. |
| bg/ak_prepopulated_4k.png | Animal Kingdom with all 9 Pandora crew sprites on the walkways west of Discovery River, the Pandora bridge and walkway, and the plaza south of the Tree of Life. |
| preplaced_boxes.json | Exact (x1, y1, x2, y2) box of every pre-placed sprite on each *_prepopulated_4k.png, plus foot point, height and area. Do not paste crowd sprites over these boxes. |
| sprites/toy_story/ | 10: Woody, Buzz, Jessie, Rex, Hamm, Mr. Potato Head, Bo Peep, Slinky Dog, Bullseye, Little Green Aliens |
| sprites/pandora/ | 9: 6 Na'vi (archer, spear warrior, banshee-rider gear, sitting, kneeling, walking away), banshee, woodsprite, RDA AMP suit |
| sprites/star_wars/ | 22: Luke, Leia, Han, Chewbacca, Vader, 2 stormtroopers, Boba Fett, Mandalorian + Grogu pod, Yoda, Obi-Wan, Ahsoka, Rey, Kylo Ren, Maul, Palpatine, Lando, 2 Jawas, 2 Ewoks, Tusken Raider |
| sprites/droids/ | 12: R2-D2, C-3PO, BB-8, K-2SO, IG-11, Chopper, BD-1, Gonk, Mouse Droid, Pit Droid, B1 Battle Droid, Imperial Probe Droid |
| sprites/villains/ | 10: Maleficent, Ursula, Captain Hook, Jafar, Hades, Cruella, Gaston, Scar, Evil Queen, Dr. Facilier |
| manifest.json | Every sprite: path, category, pixel size, suggested height_ratio, notes; background list |
| source_sheets/ | The generated white-background sheets the sprites were cut from |
| tools/ | extract.py (white removal), contact.py, holeviz.py, and composite_prepopulated.py + placements_prepopulated.py (rebuild the prepopulated scenes) |

## How to use

- Start from a blank background and place any sprites, or start from a *_prepopulated_4k.png and add the regular crowd, family and items around the pre-placed crews, avoiding the boxes in preplaced_boxes.json.
- Depth scaling: scale by foot y. Adult (1.0) is about 90-100 px tall on the far/top walkways, about 130-140 px mid-ground and about 180-190 px in the foreground on the 4K canvas. Multiply by height_ratio.
- Contact shadow: soft ellipse under the feet, rgba(30,25,20,0.32), slightly blurred. Draw back-to-front by foot y. Paste with the sprite alpha.

## Known limitations

- Backgrounds and sheets were rendered at 1280x720; backgrounds were Lanczos-upscaled 3x, so they are softer than native 4K.
- Sprites are about 160-340 px tall, so foreground placement is near 1:1.

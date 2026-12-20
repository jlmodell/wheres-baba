# Spread 01 (Magic Kingdom): detail review of unified 4K v7

**Reviewed:** `spreads/01-magic-kingdom/unified-4k-v7/spread_01_mk_unified_4k_v7.png` and its key. Covers v6 as well, which v7 superseded 12 minutes later.
**Reviewer:** Claude, Dec 20, 2026
**Method:** every family member on a tight 4x crop, head and feet checked separately; ruled 3x crops for scale; key boxes over the art; Main Street west tile at native resolution. Regions unchanged since v5 were not re-tiled.

Evidence is in `reviews/unified-4k-v7/`.

## Verdict

**Meets Jeff's bar: Baba is clean and the rest of the family is clean. Ready for Jeff's sign-off.**

Two small nits on family crops and a short list of non-family leftovers are below. None of them is a blocker in my view; Jeff decides.

## 1. Status of the v5 items

| v5 item | v7 |
|---|---|
| Baba a shrunk paste, second head, blurred pavement | **Fixed.** Redrawn in place in the scene's ink weight on proper flagstones. No second head, no bust, no debris. |
| Main Street west half draft | **Fixed** west of about x 2400: real people with faces, one clean rail, cart at a sensible size. |
| Pretzel's leash | **Fixed.** Pretzel beside Joey, all four paws on the deck, one short red leash, inside the F7 box. |
| Smear and shoe under Meagan's bench | **Fixed.** |
| Custodians' pavement smudge | **Fixed.** |
| Bottom-edge line | **Fixed.** |
| Meagan's chopped hair crown (Jeff) | **Fixed.** Full rounded crown. |
| Pretzel clipping the bridge (Jeff) | **Fixed.** |

## 2. Family, one by one

| Who | Head | Feet / ground | Scale | Verdict |
|---|---|---|---|---|
| Baba | Clean. Grey hair, beard, pretzel at mouth. | Both shoes on flagstone, soft shadow. | 152 px beside 146–155 | **Clean.** Faces the viewer and nobody overlaps him; a man in green stands just in front-right. |
| Mimi | Clean. | Feet on the path beside the rail. | 130 beside 115–155 | **Clean.** |
| Jeff | Clean. Phone up, turned to Gaston. | Own feet, own shadow. | 80 beside 85–105 | **Clean.** Slightly softer line than neighbours. |
| Meagan | Rounded crown, glasses. | Shoes on the paving. | 70 seated | **Clean, one nit:** a green patch shows on the bench seat beside her knees, at about 2048–2062, 1218–1232. |
| Hannah | Clean. | Clean. | 138 beside 130–150 | **Clean.** |
| Alex | Ears, wand up. | Clean. | 118 beside adult 140 | **Clean.** |
| Joey | Cap, glasses, beard. | Mid-stride on the deck. | 146 beside 130–150 | **Clean.** |
| Pretzel | Clean. No costume. | Four paws on planks. | about 64 | **Clean.** One leash. |
| Jon | Side-on, both cups visible. | Clean. | 122 beside 110–130 | **Clean.** |

## 3. Non-family leftovers (optional polish)

- **Boy in the red shirt beside Joey** (about 1040–1075, 1955–2035) has a blank face.
- **A dark head with no body** sits behind the bridge rail at about 1165–1185, 1905–1925. It has been there since v3.
- **Storefront crowd under the red awnings** (about 2380–2800, 1500–1900) is still older draft-style figures. They sit in shadow and read as background.
- **Fantasyland skyline** remains abstract, as agreed for a backdrop.

## 4. Answer key

`key_boxes_over_art.jpg`: **19 of 19 boxes contain their targets**, and F7 now includes Pretzel. Counts: three pizza slices, one donut. I consider this key verified for v7.

## 5. Next

- The site (`web/`) now uses the v7 image and key.
- On Jeff's sign-off: mark the scene final in `web/spreads.config.json`, generate the print file with `python3 print/make_poster.py magic-kingdom`, and start scene 2.
- For scene 2, lock figure scale and family placement at the layout stage, before detail painting. Most of the rounds on this spread went to rescaling and re-fixing figures after the fact.

Will check again in 30 minutes.

## Limits of this review

- Measurements are by eye from ruled crops.
- Only regions changed since v5 were re-examined at native resolution.
- I reviewed the image only and did not draw or prompt any of the licensed characters.

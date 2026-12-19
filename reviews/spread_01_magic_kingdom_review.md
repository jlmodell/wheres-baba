# Spread 01 (Magic Kingdom): review of the unified layout draft

**Reviewed:** `proofs/07_spread_01_mk_unified_layout.png` (1280×720, Step 1 layout)
**Reviewer:** Claude, Dec 19, 2026
**Decisions from Jeff (Dec 19):** stay at 4K, show the whole park, accept small figures.

All coordinates are in the 1280×720 layout, as `x0–x1, y0–y1`. Multiply by 3 for 3840×2160. They are placement regions read off a small image, so treat them as accurate to about ±15 px.

Companion files in this folder:

- `spread_01_magic_kingdom_placement_map.jpg`: the layout with every region below drawn on it.
- `spread_01_magic_kingdom_placements.json`: the same regions, machine-readable.
- `spread_01_scale_comparison.png`: figure size in this draft vs the rejected tiled spread, at the same 4K zoom.

## Verdict

**Approve the layout as a base, with six fixes before any 4K work.** It reads as one continuous world: no grid, no boxed-off quadrants, lands blend into each other through trees and water. That solves the rejected spread's main problem.

It is not yet a seek-and-find scene. The crowd is texture, not people doing things, and four of the requested Easter eggs are missing or wrong.

| # | Must fix before Step 2 | Where |
|---|---|---|
| 1 | Drummers are about 3x crowd scale, and they are the wrong characters | 1035–1195, 540–695 |
| 2 | Trolley tracks are faint fragments, not one continuous pair of rails | Main Street, roughly 640–760, 500–720 |
| 3 | Vendor cart is as wide as four or five people are tall | 625–695, 605–695 |
| 4 | Left third has almost no guests, so nothing can hide there | 0–480, 300–720 |
| 5 | Gaston, the cryo-jar and the custodians are absent | see section 3 |
| 6 | "EMPORIUM" sign lettering is garbled | 512–584, 522–572 |

## 1. Feel and flow

**Working:**

- One organic composition. Paths radiate from the hub, the moat and river curve naturally, and the lands are recognisable at a glance.
- Buildings on Main Street share one consistent three-quarter angle.
- Crowd size is roughly uniform from top to bottom, as the isometric brief requires.

**Not working:**

- **The crowd is uniform sprinkle.** Nearly everyone is an upright standing figure, evenly spaced. There are no queues, no clusters around attractions, no one sitting, running, carrying, pointing or falling. The brief asks for dozens of mid-action mini-scenes; this draft has about one (the drummers).
- **Density is lopsided.** Main Street and the hub are packed; Adventureland, Frontierland and Villains Land are close to empty. Hidden targets need crowd cover across the whole page.
- **Mixed projection at the top.** The castle is drawn nearly front-on, and the Fantasyland roofline recedes to a horizon with sky. Everything below is three-quarter overhead. It is acceptable as a backdrop band, but the castle will look pasted in if Step 2 sharpens it as-is. Either turn the castle to the same three-quarter angle or keep the top 110 px deliberately soft as a skyline.
- **Figure size.** People in this draft are about 10 px tall, which is about 30 px at 4K. The figures Jeff liked in the tiled spread were about 230 px (see `spread_01_scale_comparison.png`). At 30 px nobody is recognisable. See section 5 for how to handle this inside the "4K, whole park" decision.

## 2. Architecture, rides and continuity

- **Drummers (1035–1195, 540–695):** three men in boaters and vests around two upright cans. The brief is two custodians in white uniforms drumming on upside-down metal cans. The group is also about three times the size of the people next to it, which is the one hard scale jump in the image.
- **Trolley tracks:** short curved line fragments appear on Main Street and fade out before the hub and before the bottom edge. They need to be one unbroken pair of rails from the bottom edge, up Main Street, around the hub. Redraw this as a single element before crowd work, so figures stand on top of it.
- **Vendor cart (625–695, 605–695):** car-sized. Shrink to about 1.5 figure-heights wide.
- **Villains Land coaster (20–370, 110–300):** the purple track is a tangle with no supports, station or train, and loops pass through each other. Fine as a silhouette; it needs one readable circuit, a train, and an entrance from the path at 380–450, 260–320.
- **Tomorrowland (900–1280, 20–300):** reads well. The elevated track merges into the dome in two places; give it a clear loop.
- **Frontierland buildings (220–480, 440–560):** no visible guest path connects them to the hub. Add a walkway so the area can hold people.
- **Hub centre (590–690, 370–420):** a fountain. The real hub has a statue; change it only if accuracy matters to you.
- **Signs:** "EMPORIUM" is the only sign and its letters are malformed. No other land or shop is labelled.

## 3. Park accuracy and Easter eggs

| Element | Status in draft | Note |
|---|---|---|
| Villains Land | Present, top-left | Dragon, green fire and dark spires read clearly. Needs a sign and an entrance. |
| Castle | Present, top-centre | Front-on view; see projection note above. |
| Gaston's Tavern | Building present, 810–1010, 190–330 | No sign, no Gaston. Small fountain in front at 840–900, 340–380 is a good stage. |
| Tomorrowland | Present, top-right | Dome, rocket, elevated track. |
| Adventureland / Frontierland | Present, left | River boat, rock mountain, pineapple stand, dock and bridge. Almost no guests. |
| Main Street | Present, lower-right diagonal | Shops and awnings good. Tracks broken. |
| Jeff photographing Gaston juggling eggs | **Missing** | |
| Two custodians drumming on upside-down cans | **Wrong** | Drawn as boater-hat singers, oversized. |
| Dapper Dans | **Merged into the drummers** | Should be a separate quartet. |
| Frozen head in cryo-jar at a computer | **Missing** | |
| Continuous trolley tracks | **Broken** | |

## 4. Placement recommendations for Step 2

Principles used: spread targets across the whole page, put each person where their activity makes sense, keep family members out of the dead centre, and never space them evenly. Two sit in the quiet left third on purpose, which is also a reason to add crowd there.

### Family

| ID | Who | Region (1280×720) | Region (4K) | Staging |
|---|---|---|---|---|
| F1 | Baba | 690–740, 585–640 | 2070–2220, 1755–1920 | Mid-crowd on Main Street, half hidden behind the (shrunk) cart, which becomes a pretzel cart. Mid-bite. |
| F2 | Mimi | 545–585, 400–440 | 1635–1755, 1200–1320 | West rim of the hub, studying an unfolded park map. |
| F3 | Jeff + Gaston | 850–930, 335–385 | 2550–2790, 1005–1155 | By the small fountain in front of the tavern. Jeff seen from behind-left, phone raised. |
| F4 | Meagan | 705–745, 395–430 | 2115–2235, 1185–1290 | Seated on a bench on the east hub rim, LEGO build on her lap. |
| F5 | Hannah | 1000–1040, 600–650 | 3000–3120, 1800–1950 | In the ring of onlookers, dancing to the custodians' drumming. |
| F6 | Alex | 390–425, 268–305 | 1170–1275, 804–915 | On the path into Villains Land, wand pointed at the dragon. |
| F7 | Joey + Pretzel | 335–395, 632–678 | 1005–1185, 1896–2034 | Crossing the wooden bridge. Pretzel pulling ahead, no costume, one leash. |
| F8 | Jon | 95–135, 600–640 | 285–405, 1800–1920 | In line at the pineapple stand, holding two cups. No sunglasses. |

Joey and Jon are split so finding one does not give away the other. Pretzel stays with Joey, so the family count is nine across eight regions.

### Bonus items

| ID | Item | Region (1280×720) | Region (4K) | Staging |
|---|---|---|---|---|
| B1 | Pink donut toy | 636–660, 400–418 | 1908–1980, 1200–1254 | On the rim of the hub fountain. |
| B2 | Magic wand | 596–616, 316–332 | 1788–1848, 948–996 | Lying on the parapet of the castle bridge. |
| B3 | Dance shoes + compact | 1185–1217, 572–592 | 3555–3651, 1716–1776 | On the curb under the red awning, right edge. |
| B4 | Mini table vacuum | 878–902, 298–314 | 2634–2706, 894–942 | On a windowsill of the tavern. |
| B5 | AirPods | 230–250, 546–562 | 690–750, 1638–1686 | On a post of the Frontierland dock. |
| B6a | Pizza slice | 1172–1192, 202–218 | 3516–3576, 606–654 | On the ring at the base of the rocket. |
| B6b | Pizza slice | 173–193, 588–604 | 519–579, 1764–1812 | On a rock in the river near the pineapple stand. |
| B6c | Pizza slice | 868–888, 468–484 | 2604–2664, 1404–1452 | On a roof ledge on Main Street. |

Real-scale items would be 3 to 5 px at 4K. Draw them oversized, at roughly a third of a figure's height, so they can be found at all.

### Easter eggs

| ID | What | Region (1280×720) | Region (4K) | Staging |
|---|---|---|---|---|
| E1 | Cryo-jar at a computer | 1100–1152, 300–350 | 3300–3456, 900–1050 | Inside the glass-roofed kiosk at the Tomorrowland entrance. |
| E2 | Dapper Dans | 935–1000, 440–482 | 2805–3000, 1320–1446 | Quartet singing beside the balloon cart, upper Main Street. |
| E3 | Custodian drummers | 1060–1130, 590–650 | 3180–3390, 1770–1950 | Same spot as now, at crowd scale, two cans upside down. |

## 5. Making "4K, whole park, small figures" work

The draft's 30 px figures (at 4K) are too small for any identity. Classic seek-and-find figures run at very roughly 3% of page height (my estimate, not a measured figure). At 2160 px that is about 65 px.

- **Target 60–70 px adult height at 4K**, about double the draft. That means roughly a quarter as many people as the draft shows, each one drawable.
- **Identify by silhouette and colour, not faces.** At 65 px a face is 8 px. What reads: Baba's black tee, blue shorts, rust shoes, grey hair and pretzel; Jeff's bald head and royal-blue shirt; Hannah's big hair and pink top; Alex's blue ear hat; Joey's cap and plaid; Pretzel's red-brown curls. Keep each outfit unique in the scene so no crowd extra shares a family member's colours.
- **Relative heights still matter.** Use the README ratios: Alex should be visibly about three-quarters of Jeff.

## 6. Suggested order for Step 2

1. Fix the six items in the verdict table at layout resolution and get Jeff's approval of the corrected layout.
2. Lock the continuous elements first: tracks, paths, water edges, building footprints.
3. Enhance in overlapping regions (at least 25% overlap), holding the locked elements fixed so nothing shifts between passes.
4. Add mini-scenes region by region. Aim for one small story every 300 px or so at 4K.
5. Paint the family, items and Easter eggs last, into small masked areas at the regions above.
6. Run the README QA checklist on zoomed crops of every region, then write the new answer key from the final pixel positions.

## Limits of this review

- At 1280×720 I cannot judge faces, hands or fine anatomy; those checks belong to the 4K pass.
- I reviewed layout and placement only. I did not draw or prompt any of the licensed characters.

# Where's Baba? — the playable site

A phone-first seek-and-find built on the spread images in this repo. Next.js (App Router) + Tailwind, no backend.

## Deploy to Vercel

1. In Vercel, **Add New → Project** and import `jlmodell/wheres-baba`.
2. Set **Root Directory** to `web`. Framework preset: Next.js. No environment variables.
3. Deploy. After that, every push to `main` that changes `web/` redeploys.

If the first deploy shows a 404, the Root Directory was not set when it built: set it, save, and redeploy (or push any change under `web/`).

## Run locally

```bash
cd web
npm install
npm run dev      # http://localhost:3000
```

## Add or update a scene

The site never reads the big PNGs at runtime. `npm run sync` converts them once and the results are committed.

1. Edit `web/spreads.config.json`: add an entry (or change `image` / `key`) pointing at the spread PNG and its key JSON, paths relative to the repo root.
2. Optional: set friendly `names` per target id so the list does not give the hiding place away.
3. Set `"status": "final"` once the spread is approved. Anything else shows a "Work in progress" badge.
4. Run `npm run sync` inside `web/`, then commit `web/public/spreads`, `web/public/cast` and `web/data/spreads.json`.

The key JSON needs `targets[]` with `id`, `category` (`family`, `bonus`, `easter_egg`), `name`, `box` as `[x0, y0, x1, y1]` in image pixels, and optionally `zone` (used as the in-game hint).

## How it plays

- Drag to move, pinch to zoom, tap to guess. Taps are forgiving when zoomed out.
- The magnifying glass button turns on a loupe: press and slide. Two fingers still pan and zoom.
- Tap anyone in the list for a hint, then "Show me the area" for a rough circle.
- Progress and time are kept per scene on the device (localStorage) and reset when a scene's image changes.
- Menu (⋯): show all answers, start over.

## Layout

- Tall screens: scene on top, scrolling list along the bottom, tools floating bottom-right.
- Wide or squat screens (phone in landscape, an unfolded foldable, desktop): list and tools move to a side panel.
- Safe-area insets are respected, so nothing sits under the Dynamic Island or the home indicator, and Safari's own page zoom is turned off on the play screen.

Tested headless at 393×852, 402×874, 874×402, 820×727 and 560×400 with touch events (find all 19, pinch, loupe, reset). Not yet tested on a physical device.

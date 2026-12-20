#!/usr/bin/env python3
"""Lay a 16:9 spread onto a 36x24 in poster with a title strip and a "find these" strip.

Usage (from the repo root):  python3 print/make_poster.py magic-kingdom
Reads web/spreads.config.json and web/data/spreads.json (run `npm run sync` in web/ first).
Writes print/out/<slug>_36x24in_200dpi.png and a small _preview.jpg.  Needs Pillow.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DPI = 200
W, H = 36 * DPI, 24 * DPI            # 7200 x 4800
PAPER, INK, FLAME, MUTED = (247, 239, 225), (26, 22, 20), (236, 98, 12), (110, 98, 86)
SAFE = int(0.3 * DPI)                # keep text this far from the trim edge

def font(names, size):
    dirs = [os.path.join(ROOT, "print", "fonts"), "/usr/share/fonts", "/Library/Fonts", os.path.expanduser("~/Library/Fonts"), "C:/Windows/Fonts"]
    for d in dirs:
        for base, _, files in os.walk(d):
            for n in names:
                if n in files:
                    return ImageFont.truetype(os.path.join(base, n), size)
    return ImageFont.truetype("DejaVuSans-Bold.ttf", size)

DISPLAY = ["ArchivoBlack-Regular.ttf", "Anton-Regular.ttf", "Arial Black.ttf", "ariblk.ttf"]
TEXT = ["Poppins-Bold.ttf", "Poppins-SemiBold.ttf", "Arial Bold.ttf", "arialbd.ttf"]

def main(slug):
    cfg = json.load(open(os.path.join(ROOT, "web", "spreads.config.json")))
    data = json.load(open(os.path.join(ROOT, "web", "data", "spreads.json")))
    sc = next(s for s in cfg["spreads"] if s["slug"] == slug)
    sd = next(s for s in data if s["slug"] == slug)
    cast = cfg.get("cast", {})

    art = Image.open(os.path.join(ROOT, sc["image"])).convert("RGB")
    img_h = round(W * art.height / art.width)          # 4050 for 16:9
    spare = H - img_h                                  # 750
    head = round(spare * 0.38)                         # title strip
    foot = spare - head                                # find-these strip
    page = Image.new("RGB", (W, H), PAPER)
    page.paste(art.resize((W, img_h), Image.LANCZOS), (0, head))
    d = ImageDraw.Draw(page)
    d.rectangle([0, head - 8, W, head], fill=INK)
    d.rectangle([0, head + img_h, W, head + img_h + 8], fill=INK)

    # ---- title strip ----
    f_big = font(DISPLAY, int(head * 0.66))
    y = (head - 8) // 2
    x = SAFE + 40
    for word, col in (("WHERE\u2019S ", INK), ("BABA?", FLAME)):
        d.text((x, y), word, font=f_big, fill=col, anchor="lm")
        x += d.textlength(word, font=f_big)
    f_scene = font(TEXT, int(head * 0.36))
    f_tag = font(TEXT, int(head * 0.17))
    fam = [t for t in sd["targets"] if t["category"] == "family"]
    extras = [t for t in sd["targets"] if t["category"] != "family"]
    d.text((W - SAFE - 40, y - int(head * 0.13)), sd["title"], font=f_scene, fill=INK, anchor="rm")
    d.text((W - SAFE - 40, y + int(head * 0.24)), f"Find Baba, the family and {len(extras)} hidden extras", font=f_tag, fill=MUTED, anchor="rm")

    # ---- find-these strip ----
    cells, seen = [], set()
    for t in sd["targets"]:
        base = t["id"].rstrip("abcdefghijklmnopqrstuvwxyz")
        src = cast.get(t["id"]) or cast.get(base)
        if not src:
            continue
        if base != t["id"]:                           # B6a/B6b/B6c -> one cell with a count
            if base in seen:
                continue
            seen.add(base)
            n = sum(1 for q in sd["targets"] if q["id"].startswith(base))
            label = f"{n} pizza slices" if "pizza" in t["name"].lower() else f"{n} x {t['name']}"
        else:
            label = t["name"]
        cells.append((t["category"], label, os.path.join(ROOT, src)))
    eggs = [t["name"] for t in sd["targets"] if t["category"] == "easter_egg"]

    top = head + img_h + 8
    pad = int(foot * 0.07)
    f_lab = font(TEXT, int(foot * 0.085))
    art_h = foot - pad * 2 - int(foot * 0.24) - int(0.12 * DPI)
    egg_w = int(W * 0.17) if eggs else 0
    x0, x1 = SAFE + 20, W - SAFE - 20 - egg_w
    gap_after_family = int(foot * 0.25)
    n_f = sum(1 for c in cells if c[0] == "family")
    cw = (x1 - x0 - (gap_after_family if 0 < n_f < len(cells) else 0)) / max(1, len(cells))
    x = x0
    for i, (cat, label, src) in enumerate(cells):
        if i == n_f and 0 < n_f < len(cells):
            d.rectangle([x + gap_after_family // 2 - 3, top + pad, x + gap_after_family // 2 + 3, top + foot - pad - int(0.12 * DPI)], fill=(200, 188, 170))
            x += gap_after_family
        im = Image.open(src).convert("RGBA")
        im = im.crop(im.getbbox())
        s = min(art_h / im.height, (cw * 0.86) / im.width)
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
        cx = int(x + cw / 2)
        page.paste(im, (cx - im.width // 2, top + pad + (art_h - im.height)), im)
        # wrap the label onto at most two lines
        words, lines, cur = label.split(), [], ""
        for w in words:
            if d.textlength((cur + " " + w).strip(), font=f_lab) <= cw * 0.96 or not cur:
                cur = (cur + " " + w).strip()
            else:
                lines.append(cur); cur = w
        lines.append(cur)
        for j, ln in enumerate(lines[:2]):
            d.text((cx, top + pad + art_h + int(foot * 0.045) + j * int(foot * 0.1)), ln, font=f_lab, fill=INK, anchor="mt")
        x += cw
    if eggs:
        ex = W - SAFE - 20 - egg_w + int(foot * 0.12)
        d.rectangle([ex - int(foot * 0.08), top + pad, ex - int(foot * 0.08) + 6, top + foot - pad - int(0.12 * DPI)], fill=(200, 188, 170))
        f_h = font(TEXT, int(foot * 0.1)); f_e = font(TEXT, int(foot * 0.092))
        d.text((ex, top + pad + int(foot * 0.04)), "ALSO HIDING", font=f_h, fill=FLAME)
        for j, e in enumerate(eggs):
            d.text((ex, top + pad + int(foot * 0.2) + j * int(foot * 0.135)), "\u2022 " + e, font=f_e, fill=INK)

    out = os.path.join(ROOT, "print", "out"); os.makedirs(out, exist_ok=True)
    full = os.path.join(out, f"{slug}_36x24in_{DPI}dpi.png")
    page.save(full, dpi=(DPI, DPI))
    prev = page.resize((2400, 1600), Image.LANCZOS); prev.save(os.path.join(out, f"{slug}_preview.jpg"), quality=88)
    print("wrote", full, page.size)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "magic-kingdom")

// Turns each spread's source PNG + key JSON into web-sized images and game data.
// Run from web/:  npm run sync
import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const here = path.dirname(fileURLToPath(import.meta.url));
const web = path.resolve(here, "..");
const repo = path.resolve(web, "..");
const cfg = JSON.parse(await fs.readFile(path.join(web, "spreads.config.json"), "utf8"));

const shortName = (n) => String(n).split(" (")[0].trim();

// Cast thumbnails (who and what to look for).
const castDir = path.join(web, "public", "cast");
await fs.mkdir(castDir, { recursive: true });
const cast = {};
for (const [id, rel] of Object.entries(cfg.cast ?? {})) {
  const src = path.join(repo, rel);
  try {
    const out = `${id}.webp`;
    await sharp(src).trim().resize({ width: 160, height: 160, fit: "contain", background: { r: 0, g: 0, b: 0, alpha: 0 } }).webp({ quality: 86 }).toFile(path.join(castDir, out));
    cast[id] = `/cast/${out}`;
  } catch (e) {
    console.warn(`cast: skipped ${id} (${rel}): ${e.message}`);
  }
}

const out = [];
for (const s of cfg.spreads) {
  const img = path.join(repo, s.image);
  const key = JSON.parse(await fs.readFile(path.join(repo, s.key), "utf8"));
  const meta = await sharp(img).metadata();
  const dir = path.join(web, "public", "spreads", s.slug);
  await fs.mkdir(dir, { recursive: true });
  // Version the file names so phones never show a stale cached image after an update.
  const stat = await fs.stat(img);
  const v = Math.round(stat.size % 1e6).toString(36) + meta.width.toString(36);
  for (const f of await fs.readdir(dir)) await fs.rm(path.join(dir, f));
  await sharp(img).webp({ quality: 84 }).toFile(path.join(dir, `full-${v}.webp`));
  await sharp(img).resize({ width: 1920 }).webp({ quality: 78 }).toFile(path.join(dir, `mid-${v}.webp`));
  await sharp(img).resize({ width: 720 }).webp({ quality: 74 }).toFile(path.join(dir, `thumb-${v}.webp`));

  const targets = (key.targets ?? []).map((t) => {
    const box = t.box ?? t.bbox;
    if (!box || box.length !== 4) throw new Error(`${s.slug}: target ${t.id} has no box`);
    const base = t.id.replace(/[a-z]$/, "");
    return {
      id: t.id,
      category: t.category === "bonus_item" ? "bonus" : t.category,
      name: s.names?.[t.id] ?? shortName(t.name ?? t.label ?? t.id),
      hint: t.zone ?? null,
      box,
      art: cast[t.id] ?? cast[base] ?? null,
    };
  });
  // Optional print-ready poster, offered as a download on the site.
  let poster = null;
  if (s.poster) {
    const pdir = path.join(web, "public", "posters");
    await fs.mkdir(pdir, { recursive: true });
    const pst = await fs.stat(path.join(repo, s.poster));
    const pname = `Wheres-Baba-${s.slug}-poster-36x24-${Math.round(pst.size % 1e6).toString(36)}.jpg`;
    for (const f of await fs.readdir(pdir)) if (f.startsWith(`Wheres-Baba-${s.slug}-poster`)) await fs.rm(path.join(pdir, f));
    await fs.copyFile(path.join(repo, s.poster), path.join(pdir, pname));
    poster = { href: `/posters/${pname}`, mb: Math.round(pst.size / 1e5) / 10 };
  }
  out.push({
    poster,
    slug: s.slug,
    title: s.title,
    order: s.order ?? 99,
    status: s.status ?? "draft",
    width: meta.width,
    height: meta.height,
    full: `/spreads/${s.slug}/full-${v}.webp`,
    mid: `/spreads/${s.slug}/mid-${v}.webp`,
    thumb: `/spreads/${s.slug}/thumb-${v}.webp`,
    targets,
  });
  console.log(`${s.slug}: ${meta.width}x${meta.height}, ${targets.length} targets`);
}
out.sort((a, b) => a.order - b.order);
await fs.mkdir(path.join(web, "data"), { recursive: true });
await fs.writeFile(path.join(web, "data", "spreads.json"), JSON.stringify(out, null, 2) + "\n");
console.log(`wrote data/spreads.json (${out.length} spread${out.length === 1 ? "" : "s"})`);

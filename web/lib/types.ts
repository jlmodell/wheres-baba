export type Category = "family" | "bonus" | "easter_egg";

export type Target = {
  id: string;
  category: Category;
  name: string;
  hint: string | null;
  box: [number, number, number, number];
  art: string | null;
};

export type Spread = {
  slug: string;
  title: string;
  order: number;
  status: "draft" | "final";
  width: number;
  height: number;
  full: string;
  mid: string;
  thumb: string;
  targets: Target[];
  poster?: { href: string; mb: number } | null;
};

export const storageKey = (s: Pick<Spread, "slug" | "full">) => `wheres-baba:${s.slug}:${s.full}`;

export type Saved = { found: string[]; ms: number };

export function loadSaved(s: Pick<Spread, "slug" | "full">): Saved {
  try {
    const raw = window.localStorage.getItem(storageKey(s));
    if (!raw) return { found: [], ms: 0 };
    const v = JSON.parse(raw);
    return { found: Array.isArray(v.found) ? v.found : [], ms: typeof v.ms === "number" ? v.ms : 0 };
  } catch {
    return { found: [], ms: 0 };
  }
}

export function saveSaved(s: Pick<Spread, "slug" | "full">, v: Saved) {
  try {
    window.localStorage.setItem(storageKey(s), JSON.stringify(v));
  } catch {
    /* private mode or storage full: progress just won't persist */
  }
}

export const fmtTime = (ms: number) => {
  const t = Math.floor(ms / 1000);
  const m = Math.floor(t / 60);
  const s = t % 60;
  return `${m}:${String(s).padStart(2, "0")}`;
};

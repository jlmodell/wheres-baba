import raw from "@/data/spreads.json";
import type { Spread } from "./types";

export const spreads = raw as unknown as Spread[];
export const getSpread = (slug: string) => spreads.find((s) => s.slug === slug);

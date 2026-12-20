"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { loadSaved, type Spread } from "@/lib/types";

export default function HomeCards({ spreads, comingSoon }: { spreads: Spread[]; comingSoon: string[] }) {
  const [progress, setProgress] = useState<Record<string, number>>({});
  useEffect(() => {
    const p: Record<string, number> = {};
    for (const s of spreads) p[s.slug] = loadSaved(s).found.filter((id) => s.targets.some((t) => t.id === id)).length;
    setProgress(p);
  }, [spreads]);

  return (
    <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
      {spreads.map((s) => {
        const n = progress[s.slug] ?? 0;
        const total = s.targets.length;
        const done = n >= total && total > 0;
        return (
          <div key={s.slug} className="flex flex-col gap-2">
          <Link
            href={`/play/${s.slug}`}
            className="group block overflow-hidden rounded-2xl border border-ash bg-coal active:scale-[0.99] transition-transform"
          >
            <div className="relative aspect-video overflow-hidden bg-black">
              {/* eslint-disable-next-line @next/next/no-img-element */}
              <img src={s.thumb} alt="" className="h-full w-full object-cover" />
              {s.status !== "final" && (
                <span className="absolute left-2 top-2 rounded-full bg-black/75 px-2.5 py-1 text-[11px] font-semibold uppercase tracking-wide text-ember">
                  Work in progress
                </span>
              )}
            </div>
            <div className="flex items-center justify-between gap-3 px-4 py-3.5">
              <div className="min-w-0">
                <div className="truncate text-lg font-bold">{s.title}</div>
                <div className="text-sm text-sand">
                  {done ? "All found" : n > 0 ? `${n} of ${total} found` : `${total} to find`}
                </div>
              </div>
              <span className="flex h-11 min-w-20 items-center justify-center rounded-full bg-flame px-4 text-base font-bold text-ink">
                {done ? "Replay" : n > 0 ? "Resume" : "Play"}
              </span>
            </div>
            <div className="h-1 bg-ash">
              <div className="h-full bg-flame" style={{ width: `${total ? (100 * n) / total : 0}%` }} />
            </div>
          </Link>
          {s.poster && (
            <a
              href={s.poster.href}
              download
              className="flex h-12 items-center justify-center gap-2 rounded-2xl border border-ash bg-coal px-4 text-[15px] font-semibold text-cream active:bg-ash"
            >
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M12 4v11M7 11l5 5 5-5M5 20h14" /></svg>
              Download poster (36 × 24 in, {s.poster.mb} MB)
            </a>
          )}
          </div>
        );
      })}
      {comingSoon.map((name) => (
        <div key={name} className="flex items-center justify-between rounded-2xl border border-dashed border-ash px-4 py-4 text-sand">
          <span className="font-semibold">{name}</span>
          <span className="text-xs uppercase tracking-wide">Coming soon</span>
        </div>
      ))}
    </div>
  );
}

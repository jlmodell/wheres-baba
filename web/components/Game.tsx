"use client";

import Link from "next/link";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { fmtTime, loadSaved, saveSaved, type Category, type Spread, type Target } from "@/lib/types";

type Tool = "hand" | "loupe";
type View = { s: number; x: number; y: number };

const GROUPS: { key: Category; label: string }[] = [
  { key: "family", label: "Family" },
  { key: "bonus", label: "Extras" },
  { key: "easter_egg", label: "Easter eggs" },
];

const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

export default function Game({ spread }: { spread: Spread }) {
  const W = spread.width;
  const H = spread.height;
  const targets = spread.targets;

  const stageRef = useRef<HTMLDivElement>(null);
  const layerRef = useRef<HTMLDivElement>(null);
  const lensRef = useRef<HTMLDivElement>(null);
  const view = useRef<View>({ s: 1, x: 0, y: 0 });
  const size = useRef({ w: 0, h: 0, ready: false });
  const pointers = useRef(new Map<number, { x: number; y: number }>());
  const gesture = useRef({ mode: "none" as "none" | "pan" | "pinch" | "loupe", moved: 0, t0: 0, dist: 0, mx: 0, my: 0, noTap: false });
  const missId = useRef(0);
  const flyTimer = useRef<number | null>(null);

  const [tool, setTool] = useState<Tool>("hand");
  const toolRef = useRef<Tool>("hand");
  toolRef.current = tool;

  const [found, setFound] = useState<string[]>([]);
  const foundRef = useRef<string[]>([]);
  foundRef.current = found;
  const [justFound, setJustFound] = useState<string | null>(null);
  const [misses, setMisses] = useState<{ id: number; x: number; y: number }[]>([]);
  const [nudge, setNudge] = useState<{ id: number; cx: number; cy: number; r: number } | null>(null);
  const [toast, setToast] = useState<{ id: number; text: string } | null>(null);
  const [sheet, setSheet] = useState<Target | null>(null);
  const [hintShown, setHintShown] = useState(false);
  const [menu, setMenu] = useState(false);
  const [answers, setAnswers] = useState(false);
  const [hires, setHires] = useState(false);
  const [loaded, setLoaded] = useState(false);
  const [ms, setMs] = useState(0);
  const msRef = useRef(0);
  const [celebrate, setCelebrate] = useState(false);

  const total = targets.length;
  const done = found.length >= total && total > 0;
  const doneRef = useRef(false);
  doneRef.current = done;

  // ---------- view maths ----------
  const limits = useCallback(() => {
    const { w, h } = size.current;
    const min = Math.min(w / W, h / H);
    const max = Math.max(1.6, min * 3);
    return { min, max };
  }, [W, H]);

  const apply = useCallback(() => {
    const { w, h } = size.current;
    const v = view.current;
    const { min, max } = limits();
    v.s = clamp(v.s, min, max);
    const iw = W * v.s;
    const ih = H * v.s;
    // When zoomed in, let the right and bottom edges be pulled clear of the floating buttons.
    const slack = 84;
    v.x = iw <= w ? (w - iw) / 2 : clamp(v.x, w - iw - slack, 0);
    v.y = ih <= h ? (h - ih) / 2 : clamp(v.y, h - ih - (ih > h * 1.05 ? slack : 0), 0);
    const el = layerRef.current;
    if (el) {
      el.style.transform = `translate3d(${v.x}px, ${v.y}px, 0) scale(${v.s})`;
      el.style.setProperty("--inv", String(1 / v.s));
    }
  }, [W, H, limits]);

  const zoomAt = useCallback(
    (px: number, py: number, next: number) => {
      const v = view.current;
      const { min, max } = limits();
      const s = clamp(next, min, max);
      const ix = (px - v.x) / v.s;
      const iy = (py - v.y) / v.s;
      v.s = s;
      v.x = px - ix * s;
      v.y = py - iy * s;
      apply();
    },
    [apply, limits],
  );

  const stopFly = useCallback(() => {
    if (flyTimer.current) window.clearTimeout(flyTimer.current);
    flyTimer.current = null;
    if (layerRef.current) layerRef.current.style.transition = "";
  }, []);

  const flyTo = useCallback(
    (cx: number, cy: number, s: number) => {
      const { w, h } = size.current;
      const { min, max } = limits();
      const ns = clamp(s, min, max);
      stopFly();
      if (layerRef.current) layerRef.current.style.transition = "transform 420ms cubic-bezier(0.2, 0.8, 0.2, 1)";
      view.current = { s: ns, x: w / 2 - cx * ns, y: h / 2 - cy * ns };
      apply();
      flyTimer.current = window.setTimeout(stopFly, 460);
    },
    [apply, limits, stopFly],
  );

  const fit = useCallback(
    (animate: boolean) => {
      const { w, h } = size.current;
      const { min } = limits();
      // Start filled top-to-bottom so figures are a useful size; the fit button shows the whole scene.
      const s = Math.max(min, h / H);
      if (animate) flyTo(W / 2, H / 2, s);
      else {
        view.current = { s, x: w / 2 - (W / 2) * s, y: h / 2 - (H / 2) * s };
        apply();
      }
    },
    [W, H, apply, flyTo, limits],
  );

  // ---------- setup ----------
  useEffect(() => {
    const el = stageRef.current;
    if (!el) return;
    const ro = new ResizeObserver(() => {
      const r = el.getBoundingClientRect();
      const first = !size.current.ready;
      const prev = { ...size.current };
      size.current = { w: r.width, h: r.height, ready: true };
      if (first) fit(false);
      else {
        // keep the same image point centred through rotations and fold/unfold
        const v = view.current;
        const cx = (prev.w / 2 - v.x) / v.s;
        const cy = (prev.h / 2 - v.y) / v.s;
        v.x = r.width / 2 - cx * v.s;
        v.y = r.height / 2 - cy * v.s;
        apply();
      }
    });
    ro.observe(el);
    return () => ro.disconnect();
  }, [apply, fit]);

  useEffect(() => {
    const saved = loadSaved(spread);
    const ids = saved.found.filter((id) => targets.some((t) => t.id === id));
    setFound(ids);
    msRef.current = saved.ms;
    setMs(saved.ms);
    setLoaded(true);
    setToast({ id: Date.now(), text: ids.length ? "Welcome back. Keep looking!" : "Pinch to zoom. Tap when you spot someone." });
    // Load the full-resolution image in the background, then swap it in.
    const img = new Image();
    img.onload = () => setHires(true);
    img.src = spread.full;
    // If the page is older than the latest deploy, its image file no longer exists. Reload once to pick up the new scene.
    const probe = new Image();
    probe.onerror = () => {
      try {
        const k = `wb-reload-${spread.slug}`;
        const last = Number(sessionStorage.getItem(k) || 0);
        if (Date.now() - last > 30000) {
          sessionStorage.setItem(k, String(Date.now()));
          window.location.reload();
        }
      } catch {
        window.location.reload();
      }
    };
    probe.src = spread.mid;
  }, [spread, targets]);

  useEffect(() => {
    if (!toast) return;
    const t = window.setTimeout(() => setToast(null), 2600);
    return () => window.clearTimeout(t);
  }, [toast]);

  // timer: runs only while the page is visible and the scene is unfinished
  useEffect(() => {
    if (!loaded) return;
    let last = performance.now();
    const tick = () => {
      const now = performance.now();
      if (!document.hidden && !doneRef.current) {
        msRef.current += now - last;
        setMs(msRef.current);
      }
      last = now;
    };
    const id = window.setInterval(tick, 1000);
    const save = () => saveSaved(spread, { found: foundRef.current, ms: msRef.current });
    document.addEventListener("visibilitychange", save);
    window.addEventListener("pagehide", save);
    return () => {
      window.clearInterval(id);
      document.removeEventListener("visibilitychange", save);
      window.removeEventListener("pagehide", save);
      save();
    };
  }, [loaded, spread]);

  // stop Safari's own page pinch and rubber-banding on this screen
  useEffect(() => {
    const stop = (e: Event) => e.preventDefault();
    document.addEventListener("gesturestart", stop, { passive: false } as AddEventListenerOptions);
    document.addEventListener("gesturechange", stop, { passive: false } as AddEventListenerOptions);
    return () => {
      document.removeEventListener("gesturestart", stop);
      document.removeEventListener("gesturechange", stop);
    };
  }, []);

  // ---------- magnifier ----------
  const hideLens = useCallback(() => {
    if (lensRef.current) lensRef.current.style.display = "none";
  }, []);

  const showLens = useCallback(
    (px: number, py: number) => {
      const el = lensRef.current;
      if (!el) return;
      const { w, h } = size.current;
      const v = view.current;
      const D = clamp(Math.min(w, h) * 0.46, 150, 240);
      const ls = clamp(v.s * 2.6, 0.9, 2.0); // lens scale in CSS px per image px
      const ix = (px - v.x) / v.s;
      const iy = (py - v.y) / v.s;
      // sit above the finger; near the top edge, slide to the side instead
      let cx = px;
      let cy = py - D / 2 - 44;
      if (cy - D / 2 < 6) {
        cy = py - D / 4;
        cx = px > w / 2 ? px - D / 2 - 56 : px + D / 2 + 56;
      }
      cx = clamp(cx, D / 2 + 6, w - D / 2 - 6);
      cy = clamp(cy, D / 2 + 6, h - D / 2 - 6);
      el.style.display = "block";
      el.style.width = el.style.height = `${D}px`;
      el.style.transform = `translate3d(${cx - D / 2}px, ${cy - D / 2}px, 0)`;
      el.style.backgroundSize = `${W * ls}px ${H * ls}px`;
      // the border is 4px, so the padding box centre is D/2 - 4
      el.style.backgroundPosition = `${D / 2 - 4 - ix * ls}px ${D / 2 - 4 - iy * ls}px`;
    },
    [W, H],
  );

  // ---------- guessing ----------
  const guess = useCallback(
    (px: number, py: number) => {
      const v = view.current;
      const ix = (px - v.x) / v.s;
      const iy = (py - v.y) / v.s;
      if (ix < 0 || iy < 0 || ix > W || iy > H) return;
      const tol = Math.max(8, 20 / v.s); // forgiving for fingers when zoomed out
      let best: Target | null = null;
      let bestArea = Infinity;
      for (const t of targets) {
        if (foundRef.current.includes(t.id)) continue;
        const [x0, y0, x1, y1] = t.box;
        if (ix >= x0 - tol && ix <= x1 + tol && iy >= y0 - tol && iy <= y1 + tol) {
          const a = (x1 - x0) * (y1 - y0);
          if (a < bestArea) {
            best = t;
            bestArea = a;
          }
        }
      }
      if (best) {
        const next = [...foundRef.current, best.id];
        foundRef.current = next;
        setFound(next);
        setJustFound(best.id);
        setNudge(null);
        saveSaved(spread, { found: next, ms: msRef.current });
        try {
          navigator.vibrate?.(30);
        } catch {
          /* not supported */
        }
        if (next.length >= total) {
          setToast(null);
          window.setTimeout(() => setCelebrate(true), 650);
        } else {
          setToast({ id: Date.now(), text: `Found ${best.name}!  ${next.length} of ${total}` });
        }
      } else {
        const id = ++missId.current;
        setMisses((m) => [...m, { id, x: ix, y: iy }]);
        window.setTimeout(() => setMisses((m) => m.filter((q) => q.id !== id)), 650);
      }
    },
    [W, H, spread, targets, total],
  );

  // ---------- pointer handling ----------
  const local = (e: React.PointerEvent) => {
    const r = stageRef.current!.getBoundingClientRect();
    return { x: e.clientX - r.left, y: e.clientY - r.top };
  };

  const onDown = (e: React.PointerEvent) => {
    if (e.pointerType === "mouse" && e.button !== 0) return;
    stopFly();
    const p = local(e);
    stageRef.current?.setPointerCapture(e.pointerId);
    pointers.current.set(e.pointerId, p);
    const g = gesture.current;
    if (pointers.current.size === 1) {
      g.mode = toolRef.current === "loupe" ? "loupe" : "pan";
      g.moved = 0;
      g.t0 = performance.now();
      g.noTap = false;
      if (g.mode === "loupe") showLens(p.x, p.y);
    } else if (pointers.current.size === 2) {
      const [a, b] = [...pointers.current.values()];
      g.mode = "pinch";
      g.noTap = true;
      g.dist = Math.hypot(a.x - b.x, a.y - b.y);
      g.mx = (a.x + b.x) / 2;
      g.my = (a.y + b.y) / 2;
      hideLens();
    }
  };

  const onMove = (e: React.PointerEvent) => {
    const prev = pointers.current.get(e.pointerId);
    if (!prev) return;
    const p = local(e);
    pointers.current.set(e.pointerId, p);
    const g = gesture.current;
    if (g.mode === "pinch" && pointers.current.size >= 2) {
      const [a, b] = [...pointers.current.values()];
      const dist = Math.hypot(a.x - b.x, a.y - b.y);
      const mx = (a.x + b.x) / 2;
      const my = (a.y + b.y) / 2;
      if (g.dist > 0) zoomAt(mx, my, view.current.s * (dist / g.dist));
      view.current.x += mx - g.mx;
      view.current.y += my - g.my;
      apply();
      g.dist = dist;
      g.mx = mx;
      g.my = my;
    } else if (g.mode === "pan") {
      const dx = p.x - prev.x;
      const dy = p.y - prev.y;
      g.moved += Math.abs(dx) + Math.abs(dy);
      if (g.moved > 6) {
        view.current.x += dx;
        view.current.y += dy;
        apply();
      }
    } else if (g.mode === "loupe") {
      g.moved += Math.abs(p.x - prev.x) + Math.abs(p.y - prev.y);
      showLens(p.x, p.y);
    }
  };

  const onUp = (e: React.PointerEvent, cancelled = false) => {
    const p = pointers.current.get(e.pointerId);
    if (!p) return;
    pointers.current.delete(e.pointerId);
    const g = gesture.current;
    if (pointers.current.size === 0) {
      const quick = performance.now() - g.t0 < 400;
      const still = g.moved < 12;
      if (!cancelled && !g.noTap && quick && still && (g.mode === "pan" || g.mode === "loupe")) guess(p.x, p.y);
      g.mode = "none";
      hideLens();
    } else if (pointers.current.size === 1) {
      // one finger lifted after a pinch: keep panning, but never treat the lift as a tap
      g.mode = "pan";
      g.noTap = true;
      g.moved = 99;
    }
  };

  const onWheel = (e: React.WheelEvent) => {
    const r = stageRef.current!.getBoundingClientRect();
    stopFly();
    zoomAt(e.clientX - r.left, e.clientY - r.top, view.current.s * Math.exp(-e.deltaY * 0.0015));
  };

  const zoomBy = (f: number) => {
    const { w, h } = size.current;
    const v = view.current;
    flyTo((w / 2 - v.x) / v.s, (h / 2 - v.y) / v.s, v.s * f);
  };

  // ---------- actions ----------
  const openTarget = (t: Target) => {
    if (found.includes(t.id) || answers) {
      const [x0, y0, x1, y1] = t.box;
      flyTo((x0 + x1) / 2, (y0 + y1) / 2, Math.max(view.current.s, 0.9));
      setJustFound(t.id);
    } else {
      setHintShown(false);
      setSheet(t);
    }
  };

  const giveNudge = (t: Target) => {
    const [x0, y0, x1, y1] = t.box;
    const r = Math.max(260, (x1 - x0 + y1 - y0) * 1.2);
    // offset the circle so the target is somewhere inside it, not dead centre
    const a = Math.random() * Math.PI * 2;
    const d = r * 0.45 * Math.random();
    const cx = clamp((x0 + x1) / 2 + Math.cos(a) * d, r * 0.6, W - r * 0.6);
    const cy = clamp((y0 + y1) / 2 + Math.sin(a) * d, r * 0.6, H - r * 0.6);
    setNudge({ id: Date.now(), cx, cy, r });
    setSheet(null);
    const { w, h } = size.current;
    flyTo(cx, cy, Math.min(w, h) / (r * 2.6));
  };

  const reset = () => {
    foundRef.current = [];
    setFound([]);
    setJustFound(null);
    setNudge(null);
    setAnswers(false);
    setCelebrate(false);
    msRef.current = 0;
    setMs(0);
    saveSaved(spread, { found: [], ms: 0 });
    setMenu(false);
    fit(true);
  };

  const grouped = useMemo(
    () => GROUPS.map((g) => ({ ...g, items: targets.filter((t) => t.category === g.key) })).filter((g) => g.items.length),
    [targets],
  );

  const ringFor = (t: Target) => {
    const [x0, y0, x1, y1] = t.box;
    const pad = Math.max(14, (x1 - x0 + y1 - y0) * 0.12);
    return { left: x0 - pad, top: y0 - pad, width: x1 - x0 + pad * 2, height: y1 - y0 + pad * 2 };
  };

  const toggleLoupe = () => {
    const next = tool === "loupe" ? "hand" : "loupe";
    setTool(next);
    setToast({ id: Date.now(), text: next === "loupe" ? "Magnifier on: press and slide. Two fingers still move the scene." : "Magnifier off" });
  };

  // Floating over the scene on tall screens; in the side panel on wide ones, so nothing is covered.
  const tools = (variant: "float" | "bar") => {
    const col = variant === "float";
    const btn = "flex h-11 w-11 items-center justify-center active:bg-white/15";
    return (
      <div className={`flex items-center gap-2 ${col ? "flex-col" : "flex-row justify-between"}`}>
        <div className={`flex overflow-hidden rounded-full ring-1 ring-white/15 ${col ? "flex-col bg-black/75" : "flex-row bg-ink"}`}>
          <button type="button" aria-label="Zoom in" onClick={() => zoomBy(1.6)} className={`${btn} text-xl font-bold`}>+</button>
          <button type="button" aria-label="Zoom out" onClick={() => zoomBy(1 / 1.6)} className={`${btn} text-xl font-bold`}>&minus;</button>
          <button type="button" aria-label="Show whole scene" onClick={() => flyTo(W / 2, H / 2, 0)} className={btn}>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" /></svg>
          </button>
        </div>
        <button
          type="button"
          aria-label="Magnifying glass"
          aria-pressed={tool === "loupe"}
          onClick={toggleLoupe}
          className={`flex items-center justify-center rounded-full ring-2 transition-colors ${col ? "h-16 w-16 shadow-xl" : "h-12 w-12"} ${tool === "loupe" ? "bg-flame text-ink ring-cream" : col ? "bg-black/80 text-cream ring-white/25" : "bg-ink text-cream ring-white/25"}`}
        >
          <svg width={col ? 30 : 24} height={col ? 30 : 24} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round"><circle cx="10.5" cy="10.5" r="6.5" /><path d="M15.5 15.5L21 21" /></svg>
        </button>
      </div>
    );
  };

  return (
    <div className="play-root">
      {/* top bar */}
      <div className="play-top flex-none bg-coal border-b border-ash">
        <div className="flex h-12 items-center gap-1 px-1.5">
          <Link href="/" aria-label="All scenes" className="flex h-11 w-11 flex-none items-center justify-center rounded-full active:bg-ash">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.4" strokeLinecap="round" strokeLinejoin="round"><path d="M15 5l-7 7 7 7" /></svg>
          </Link>
          <div className="min-w-0 flex-1">
            <div className="truncate text-[15px] font-bold leading-tight">{spread.title}</div>
            <div className="text-[11px] leading-tight text-sand">
              {spread.status !== "final" ? "Work in progress" : "Where's Baba?"}
            </div>
          </div>
          <div className="flex-none rounded-full bg-ash px-3 py-1.5 text-sm font-bold tabular-nums" aria-label={`${found.length} of ${total} found`}>
            <span className="text-flame">{found.length}</span>
            <span className="text-sand">/{total}</span>
          </div>
          <div className="w-12 flex-none text-center text-sm tabular-nums text-sand" aria-label="Time">{fmtTime(ms)}</div>
          <button type="button" aria-label="Menu" onClick={() => setMenu(true)} className="flex h-11 w-11 flex-none items-center justify-center rounded-full active:bg-ash">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="12" r="2" /><circle cx="12" cy="12" r="2" /><circle cx="19" cy="12" r="2" /></svg>
          </button>
        </div>
      </div>

      <div className="play-body">
        {/* stage */}
        <div
          ref={stageRef}
          className="play-stage"
          data-tool={tool}
          role="application"
          aria-label={`${spread.title} scene. Drag to move, pinch to zoom, tap to guess.`}
          onPointerDown={onDown}
          onPointerMove={onMove}
          onPointerUp={(e) => onUp(e)}
          onPointerCancel={(e) => onUp(e, true)}
          onWheel={onWheel}
        >
          <div ref={layerRef} className="layer" style={{ width: W, height: H }}>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={hires ? spread.full : spread.mid} alt="" draggable={false} decoding="async" />
            {nudge && (
              <div key={nudge.id} className="nudge" style={{ left: nudge.cx - nudge.r, top: nudge.cy - nudge.r, width: nudge.r * 2, height: nudge.r * 2 }} />
            )}
            {targets.map((t) => {
              const isFound = found.includes(t.id);
              if (!isFound && !answers) return null;
              return <div key={t.id} className={`ring ${isFound ? "" : "answer"} ${justFound === t.id ? "pop" : ""}`} style={ringFor(t)} />;
            })}
            {misses.map((m) => (
              <div key={m.id} className="miss" style={{ left: m.x, top: m.y }} />
            ))}
          </div>

          <div ref={lensRef} className="lens" style={{ backgroundImage: `url(${hires ? spread.full : spread.mid})` }} />

          {toast && (
            <div key={toast.id} className="toast pointer-events-none absolute inset-x-0 top-3 z-30 flex justify-center px-3">
              <div className="max-w-full rounded-full bg-black/85 px-4 py-2 text-center text-sm font-semibold text-cream shadow-lg ring-1 ring-white/10">{toast.text}</div>
            </div>
          )}

          <div className="tools-float absolute bottom-3 right-3 z-30" onPointerDown={(e) => e.stopPropagation()}>
            {tools("float")}
          </div>
        </div>

        {/* target list */}
        <div className="play-tray flex-none">
          <div className="tools-bar border-b border-ash px-2.5 py-2">{tools("bar")}</div>
          <div className="tray-scroll">
            {grouped.map((g) => (
              <div key={g.key} className="tray-group">
                <div className="tray-label">{g.label}</div>
                {g.items.map((t) => {
                  const isFound = found.includes(t.id);
                  return (
                    <button
                      key={t.id}
                      type="button"
                      onClick={() => openTarget(t)}
                      aria-label={`${t.name}${isFound ? ", found" : ", not found yet"}`}
                      className={`chip relative flex flex-col items-center gap-1 rounded-xl border px-1 pb-1.5 pt-1.5 text-center active:scale-95 transition-transform ${isFound ? "border-flame/60 bg-flame/15" : "border-ash bg-ink"}`}
                    >
                      <div className="flex h-12 w-12 items-center justify-center">
                        {t.art ? (
                          // eslint-disable-next-line @next/next/no-img-element
                          <img src={t.art} alt="" className={`max-h-12 max-w-12 object-contain ${isFound ? "opacity-45" : ""}`} draggable={false} />
                        ) : (
                          <span className={`text-2xl ${isFound ? "opacity-45" : ""}`} aria-hidden>★</span>
                        )}
                      </div>
                      <div className={`line-clamp-2 w-full text-[10.5px] font-semibold leading-[1.15] ${isFound ? "text-ember" : "text-cream"}`}>{t.name}</div>
                      {isFound && (
                        <span className="absolute right-1 top-1 flex h-5 w-5 items-center justify-center rounded-full bg-flame text-ink">
                          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="4" strokeLinecap="round" strokeLinejoin="round"><path d="M5 13l4 4L19 7" /></svg>
                        </span>
                      )}
                    </button>
                  );
                })}
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* target sheet */}
      {sheet && (
        <div className="absolute inset-0 z-40 flex items-end justify-center bg-black/55 sm:items-center" onClick={() => setSheet(null)}>
          <div
            className="w-full max-w-md rounded-t-3xl bg-coal p-5 ring-1 ring-ash sm:rounded-3xl"
            style={{ paddingBottom: "max(env(safe-area-inset-bottom), 20px)" }}
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center gap-4">
              <div className="flex h-24 w-24 flex-none items-center justify-center rounded-2xl bg-ink">
                {sheet.art ? (
                  // eslint-disable-next-line @next/next/no-img-element
                  <img src={sheet.art} alt="" className="max-h-20 max-w-20 object-contain" />
                ) : (
                  <span className="text-4xl" aria-hidden>★</span>
                )}
              </div>
              <div className="min-w-0">
                <div className="text-xs font-semibold uppercase tracking-wide text-sand">Still hiding</div>
                <div className="text-2xl font-black leading-tight">{sheet.name}</div>
              </div>
            </div>
            {hintShown && sheet.hint && (
              <div className="mt-4 rounded-2xl bg-ink px-4 py-3 text-base">
                <span className="text-sand">Look around: </span>
                <span className="font-semibold">{sheet.hint}</span>
              </div>
            )}
            <div className="mt-4 grid grid-cols-2 gap-3">
              {sheet.hint && !hintShown ? (
                <button type="button" onClick={() => setHintShown(true)} className="h-13 rounded-2xl bg-ash py-3.5 text-base font-bold active:bg-ash/70">Give me a hint</button>
              ) : (
                <button type="button" onClick={() => giveNudge(sheet)} className="h-13 rounded-2xl bg-ash py-3.5 text-base font-bold active:bg-ash/70">Show me the area</button>
              )}
              <button type="button" onClick={() => setSheet(null)} className="h-13 rounded-2xl bg-flame py-3.5 text-base font-bold text-ink active:opacity-80">Keep looking</button>
            </div>
          </div>
        </div>
      )}

      {/* menu */}
      {menu && (
        <div className="absolute inset-0 z-40 flex items-end justify-center bg-black/55 sm:items-center" onClick={() => setMenu(false)}>
          <div
            className="w-full max-w-md rounded-t-3xl bg-coal p-5 ring-1 ring-ash sm:rounded-3xl"
            style={{ paddingBottom: "max(env(safe-area-inset-bottom), 20px)" }}
            onClick={(e) => e.stopPropagation()}
          >
            <div className="text-xl font-black">How to play</div>
            <ul className="mt-2 space-y-1.5 text-[15px] text-sand">
              <li><span className="text-cream">Drag</span> to move and <span className="text-cream">pinch</span> to zoom.</li>
              <li><span className="text-cream">Tap</span> a person or item when you spot it.</li>
              <li>Turn on the <span className="text-cream">magnifying glass</span>, then press and slide to look closer.</li>
              <li>Tap anyone in the list for a hint.</li>
            </ul>
            <div className="mt-5 grid gap-3">
              <button
                type="button"
                onClick={() => {
                  setAnswers((a) => !a);
                  setMenu(false);
                  if (!answers) flyTo(W / 2, H / 2, 0);
                }}
                className="rounded-2xl bg-ash py-3.5 text-base font-bold active:bg-ash/70"
              >
                {answers ? "Hide the answers" : "Show all the answers"}
              </button>
              <button type="button" onClick={reset} className="rounded-2xl bg-ash py-3.5 text-base font-bold text-ember active:bg-ash/70">Start this scene over</button>
              {spread.poster && (
                <a href={spread.poster.href} download className="rounded-2xl bg-ash py-3.5 text-center text-base font-bold active:bg-ash/70">
                  Download poster (36 × 24 in)
                </a>
              )}
              <button type="button" onClick={() => setMenu(false)} className="rounded-2xl bg-flame py-3.5 text-base font-bold text-ink active:opacity-80">Back to the scene</button>
            </div>
          </div>
        </div>
      )}

      {/* all found */}
      {celebrate && (
        <div className="absolute inset-0 z-50 flex items-center justify-center bg-black/70 p-5">
          <div className="w-full max-w-sm rounded-3xl bg-coal p-6 text-center ring-1 ring-flame/50">
            <div className="text-5xl" aria-hidden>🥨</div>
            <div className="mt-2 text-3xl font-black">You found everyone!</div>
            <div className="mt-1 text-base text-sand">
              All {total} in <span className="font-bold text-cream tabular-nums">{fmtTime(ms)}</span>
            </div>
            <div className="mt-5 grid gap-3">
              <button type="button" onClick={() => setCelebrate(false)} className="rounded-2xl bg-ash py-3.5 text-base font-bold active:bg-ash/70">Admire the scene</button>
              <button type="button" onClick={reset} className="rounded-2xl bg-ash py-3.5 text-base font-bold active:bg-ash/70">Play it again</button>
              <Link href="/" className="rounded-2xl bg-flame py-3.5 text-base font-bold text-ink active:opacity-80">More scenes</Link>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

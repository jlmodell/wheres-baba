import HomeCards from "@/components/HomeCards";
import { spreads } from "@/lib/spreads";
import config from "@/spreads.config.json";

export default function Home() {
  const comingSoon = (config as { comingSoon?: string[] }).comingSoon ?? [];
  return (
    <main
      className="mx-auto min-h-dvh max-w-5xl px-4 pb-10"
      style={{
        paddingTop: "max(env(safe-area-inset-top), 20px)",
        paddingLeft: "max(env(safe-area-inset-left), 16px)",
        paddingRight: "max(env(safe-area-inset-right), 16px)",
        paddingBottom: "max(env(safe-area-inset-bottom), 40px)",
      }}
    >
      <header className="pb-6 pt-4">
        <h1 className="text-[2.6rem] font-black leading-none tracking-tight">
          Where&rsquo;s <span className="text-flame">Baba?</span>
        </h1>
        <p className="mt-3 max-w-md text-base text-sand">
          Baba, the whole family and a few of their favorite things are hiding in every scene. Pinch to zoom, use the
          magnifying glass, and tap when you spot someone.
        </p>
      </header>
      <HomeCards spreads={spreads} comingSoon={comingSoon} />
    </main>
  );
}

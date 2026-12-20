import type { Metadata } from "next";
import { notFound } from "next/navigation";
import Game from "@/components/Game";
import { getSpread, spreads } from "@/lib/spreads";

export const dynamicParams = false;

export function generateStaticParams() {
  return spreads.map((s) => ({ slug: s.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ slug: string }> }): Promise<Metadata> {
  const { slug } = await params;
  const s = getSpread(slug);
  return { title: s ? `${s.title} · Where's Baba?` : "Where's Baba?" };
}

export default async function PlayPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const spread = getSpread(slug);
  if (!spread) notFound();
  return <Game spread={spread} />;
}

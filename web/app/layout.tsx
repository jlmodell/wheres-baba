import type { Metadata, Viewport } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Where's Baba?",
  description: "A family seek-and-find. Find Baba, the family and the hidden extras in every scene.",
  appleWebApp: { capable: true, title: "Where's Baba?", statusBarStyle: "black-translucent" },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  maximumScale: 1,
  userScalable: false, // the game has its own pinch zoom
  viewportFit: "cover",
  themeColor: "#0d0c0b",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="font-sans antialiased">{children}</body>
    </html>
  );
}

/** @type {import('next').NextConfig} */
const nextConfig = {
  // Game images are pre-sized by `npm run sync`, so the image optimizer is not used.
  images: { unoptimized: true },
};
export default nextConfig;

import variants from '../data/imageVariants.json';

/**
 * Phone-sized photo copies. scripts/make-image-variants.py writes
 * foo-480w.jpg / foo-800w.jpg / foo-1200w.jpg next to each photo and lists
 * them in imageVariants.json; these helpers turn that into srcset/sizes so
 * a phone downloads the copy that fits its screen instead of the full
 * 1920px original. (.htaccess then swaps in the .webp copy of whichever
 * file is picked, for browsers that accept WebP.)
 */
const table = variants as Record<string, { w: number; v: number[] }>;

/** Default `sizes`: "auto" lets Chrome use each lazy image's real laid-out
 *  width. Browsers without "auto" fall back to "full width on phones,
 *  1200px on bigger screens" — generous on desktop on purpose, so a photo
 *  there is never softer than the original would have been. */
export const DEFAULT_SIZES = 'auto, (max-width: 900px) 100vw, 1200px';

/** srcset for a photo URL (with or without the deploy base), or undefined
 *  when the photo has no smaller copies. */
export function srcSetFor(src: string): string | undefined {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const key = base && src.startsWith(base) ? src.slice(base.length) : src;
  const entry = table[key];
  if (!entry) return undefined;
  const dot = src.lastIndexOf('.');
  const stem = src.slice(0, dot);
  const ext = src.slice(dot);
  return [...entry.v.map((w) => `${stem}-${w}w${ext} ${w}w`), `${src} ${entry.w}w`].join(', ');
}

/** Spread onto an <img>: `<img {...responsive(src)} alt="…" />`. */
export function responsive(src: string, sizes: string = DEFAULT_SIZES): { src: string; srcSet?: string; sizes?: string } {
  const srcSet = srcSetFor(src);
  return srcSet ? { src, srcSet, sizes } : { src };
}

/** The same as HTML attributes, for pages written as template strings. */
export function responsiveAttrs(src: string, sizes: string = DEFAULT_SIZES): string {
  const srcSet = srcSetFor(src);
  return srcSet ? `src="${src}" srcset="${srcSet}" sizes="${sizes}"` : `src="${src}"`;
}

/** URL of the copy closest to (at least) `width`, for CSS backgrounds that
 *  never fill more than about that many pixels; the original if none. */
export function variantUrl(src: string, width: number): string {
  const base = import.meta.env.BASE_URL.replace(/\/$/, '');
  const entry = table[base && src.startsWith(base) ? src.slice(base.length) : src];
  const pick = entry?.v.find((w) => w >= width);
  if (!pick) return src;
  const dot = src.lastIndexOf('.');
  return `${src.slice(0, dot)}-${pick}w${src.slice(dot)}`;
}

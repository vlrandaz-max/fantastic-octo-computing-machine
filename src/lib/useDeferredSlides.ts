import { useEffect, useRef, useState } from 'react';

/**
 * Crossfading background slideshows (.classic-bg-slide) used to download
 * every slide's full-size photo up front, competing with the first photo
 * a visitor actually sees. This hook says which slides may have their
 * background set yet: only the first at first, then all of them — after
 * the page has finished loading, or (with `whenNear`) once the slideshow
 * scrolls within reach. The second slide doesn't fade in until 6s.
 */
export function useDeferredSlides<T extends Element>(whenNear = false) {
  const ref = useRef<T>(null);
  const [all, setAll] = useState(false);

  useEffect(() => {
    if (all) return;
    if (whenNear && ref.current && 'IntersectionObserver' in window) {
      const io = new IntersectionObserver(
        (entries) => {
          if (entries.some((e) => e.isIntersecting)) {
            setAll(true);
            io.disconnect();
          }
        },
        { rootMargin: '600px 0px' },
      );
      io.observe(ref.current);
      return () => io.disconnect();
    }
    const go = () => setAll(true);
    if (document.readyState === 'complete') {
      const t = window.setTimeout(go, 300);
      return () => window.clearTimeout(t);
    }
    window.addEventListener('load', go, { once: true });
    return () => window.removeEventListener('load', go);
  }, [all, whenNear]);

  /** Whether slide `i` may load its photo now. */
  const show = (i: number) => all || (!whenNear && i === 0);
  return { ref, show };
}

import { useEffect, useRef, useState } from 'react';
import { ClassicNav } from './ClassicNav';
import { ClassicFooter } from './ClassicFooter';
import { ExploreTiles } from './ExploreTiles';
import { Reveal, useReveal, type RevealType } from '../Reveal';
import { COMPANY } from '../../data/site';
import { withBase } from '../../lib/url';
import { usePrefersReducedMotion } from '../../hooks/usePrefersReducedMotion';
import { TextSection } from './TextSection';
import { HOME_ABOUT } from '../../data/pageCopy';
import { responsive, variantUrl } from '../../lib/responsive';
import { useDeferredSlides } from '../../lib/useDeferredSlides';

const kicker: React.CSSProperties = {
  fontFamily: "'Jost', var(--font-body)",
  fontSize: 13,
  fontWeight: 500,
  letterSpacing: '0.2em',
  textTransform: 'uppercase',
  color: 'var(--color-brand-gold-dark)',
};

const heading: React.CSSProperties = {
  fontFamily: "'Cormorant Garamond', var(--font-display)",
  fontWeight: 300,
  textTransform: 'uppercase',
  letterSpacing: '0.04em',
  fontSize: 'clamp(2.5rem, 4.5vw, 3.6rem)',
  color: 'var(--color-brand-dark)',
  lineHeight: 1.05,
  margin: '16px 0 22px',
  overflowWrap: 'break-word',
};

const CTA_SLIDES = [
  withBase('/assets/home/coachwood-aerial-twilight-2.jpg'),
  withBase('/assets/home/grandeur-kitchen-optimized.jpg'),
  withBase('/assets/home/coachwood-rear-aerial-mls-2.jpg'),
  withBase('/assets/home/grandeur-primary-suite.jpg'),
  withBase('/assets/home/coachwood-rear-aerial-mls.jpg'),
  withBase('/assets/home/family-room-3-staged.jpg'),
];

const ACCORDION_ITEMS = [
  { label: 'Functional Live/Work Space', image: withBase('/assets/home/library-staged.jpg') },
  { label: 'Chef-Ready Kitchens', image: withBase('/assets/home/kitchen-staged-1.jpg') },
  { label: 'Timeless Exteriors', image: withBase('/assets/home/coachwood-aerial-twilight-2.jpg') },
  { label: 'Serene Primary Suites', image: withBase('/assets/home/grandeur-primary-suite.jpg') },
  { label: 'Gathering Spaces', image: withBase('/assets/home/family-room-3-staged.jpg') },
];

/** An accordion panel that slides in from alternating sides as it scrolls into
 * view, then hover-expands like the rest of the accordion once settled. */
function AccordionPanel({ label, image, direction, delay }: { label: string; image: string; direction: RevealType; delay: number }) {
  const { ref, visible } = useReveal<HTMLDivElement>();

  return (
    <div
      ref={ref}
      className={`classic2-accordion-item reveal ${direction}${visible ? ' is-visible' : ''}`}
      style={{ backgroundImage: `url('${variantUrl(image, 1200)}')`, animationDelay: `${delay}ms` }}
      role="img"
      aria-label={label}
    >
      <span className="classic2-accordion-caption">{label}</span>
    </div>
  );
}

const HERO_POSTER_HOLD_MS = 2000;

/**
 * A side-by-side variant of /classic: identical nav, hero video, Explore
 * row, CTA slideshow, and footer, but with the section right after the
 * hero replaced by (1) a scroll-animated About block built around a
 * staged kitchen photo and (2) a hover-expand horizontal image accordion
 * — recreating the entrance-animation and ElementsKit "Image Accordion"
 * motion from lassalehomes.com's own homepage, in L&R's own copy and
 * photography, for comparison against /classic's current middle section.
 */
export function Classic2HomePage() {
  const heroVideoRef = useRef<HTMLVideoElement>(null);
  const reducedMotion = usePrefersReducedMotion();
  const ctaSlides = useDeferredSlides<HTMLDivElement>(true);
  const [videoPlaying, setVideoPlaying] = useState(false);

  // Visitors who ask their device for reduced motion see the still poster;
  // everyone else gets the tour after a short hold. Either way the button
  // in the hero corner pauses or plays it.
  useEffect(() => {
    if (reducedMotion) return;
    const timer = window.setTimeout(() => {
      heroVideoRef.current?.play().catch(() => {});
    }, HERO_POSTER_HOLD_MS);
    return () => window.clearTimeout(timer);
  }, [reducedMotion]);

  const toggleVideo = () => {
    const v = heroVideoRef.current;
    if (!v) return;
    if (v.paused) v.play().catch(() => {});
    else v.pause();
  };

  return (
    <div style={{ background: '#FFFFFF' }}>
      <ClassicNav homeHref={withBase('/')} />

      <main id="main-content" tabIndex={-1}>
      {/* Hero — identical to /classic */}
      <section style={{ position: 'relative', minHeight: '90vh', display: 'flex', alignItems: 'center', overflow: 'hidden' }}>
        <video
          ref={heroVideoRef}
          muted
          loop
          playsInline
          aria-hidden="true"
          onPlay={() => setVideoPlaying(true)}
          onPause={() => setVideoPlaying(false)}
          poster={withBase('/assets/home/coachwood-aerial-twilight-2.jpg')}
          style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover' }}
        >
          {/* Phones held upright get a 608x1080 center crop (1.6 MB instead of
              5.5 MB) — same sharpness there, since cover-cropping a 16:9 video
              into a tall screen only ever shows its middle. Browsers that ignore
              `media` on <source> take the first one: the full video. */}
          <source src={withBase('/assets/video/household-tour.mp4')} type="video/mp4" media="(min-aspect-ratio: 2/3)" />
          <source src={withBase('/assets/video/household-tour-portrait.mp4')} type="video/mp4" />
        </video>
        <div style={{ position: 'absolute', inset: 0, background: 'rgba(11,11,11,0.48)' }} />
        <button
          type="button"
          className="hero-video-toggle"
          onClick={toggleVideo}
          aria-label={videoPlaying ? 'Pause background video' : 'Play background video'}
        >
          <span aria-hidden="true">{videoPlaying ? '\u275A\u275A' : '\u25B6'}</span>
        </button>
        <div style={{ position: 'relative', zIndex: 2, maxWidth: 1150, margin: '0 auto', textAlign: 'center', padding: '0 24px' }}>
          {/* The big tagline is the visual headline; the small line under it
              is the page's <h1> so search engines read who and where. */}
          <p
            style={{
              fontFamily: "'Cormorant Garamond', var(--font-display)",
              fontWeight: 300,
              textTransform: 'uppercase',
              letterSpacing: '0.03em',
              fontSize: 'clamp(1.98rem, 5.06vw, 3.96rem)',
              color: '#F8F4EE',
              lineHeight: 1.15,
              marginBottom: 26,
              overflowWrap: 'break-word',
            }}
          >
            Time-Honored Craftsmanship, Thoughtfully Designed
          </p>
          <h1 className="classic-flanked" style={{ color: '#F8F4EE', lineHeight: 1.65, margin: '0 0 36px' }}>
            L&amp;R Homes &middot; Custom Home Builder &middot; Rochester Hills, MI
          </h1>
          <a href="#kitchen" className="classic-btn-outline classic-hover-float" style={{ color: '#F8F4EE' }} aria-label="Learn more about L&R Homes">
            Learn More
          </a>
        </div>
      </section>

      {/* USP bar — key facts at a glance, right below the hero */}
      <div
        style={{
          background: '#131210',
          padding: '18px 24px',
          display: 'flex',
          justifyContent: 'center',
          flexWrap: 'wrap',
          gap: '10px 28px',
          fontFamily: "'Jost', var(--font-body)",
          fontSize: 13,
          fontWeight: 500,
          letterSpacing: '0.04em',
          color: 'rgba(242,240,230,0.85)',
          textAlign: 'center',
        }}
      >
        <span>50+ Years Building</span>
        <span style={{ color: 'var(--color-brand-gold)' }}>&bull;</span>
        <span>Est. 1973</span>
        <span style={{ color: 'var(--color-brand-gold)' }}>&bull;</span>
        <span>Rochester Hills, MI</span>
        <span style={{ color: 'var(--color-brand-gold)' }}>&bull;</span>
        <span>Move-In Ready Homes</span>
      </div>

      {/* NEW — scroll-animated About block built around a staged kitchen photo */}
      <section id="kitchen" style={{ padding: '100px 32px' }}>
        <div className="classic-grid-2" style={{ maxWidth: 1280, margin: '0 auto', display: 'grid', gridTemplateColumns: '1fr 1fr', gap: 72, alignItems: 'center' }}>
          <div>
            <Reveal type="fade-in-down">
              <p style={kicker}>Custom Homebuilding</p>
            </Reveal>
            <Reveal type="fade-in-down" delay={120}>
              <h2 style={heading}>An Experience Built Around You</h2>
            </Reveal>
            <Reveal type="fade-in" delay={280}>
              <p style={{ fontFamily: "'Jost', var(--font-body)", fontSize: 16, lineHeight: 1.85, color: 'var(--fg2)', marginBottom: 16, maxWidth: 480 }}>
                Whether it&apos;s your first home or the one you&apos;ve always envisioned, you deserve nothing less than
                a home built to your exacting standards — one that reflects your personal style, fulfills every need,
                and exceeds all expectations.
              </p>
            </Reveal>
            <Reveal type="fade-in" delay={360}>
              <p style={{ fontFamily: "'Jost', var(--font-body)", fontSize: 16, lineHeight: 1.85, color: 'var(--fg2)', marginBottom: 16, maxWidth: 480 }}>
                From the kitchen to the study to the flex space that adapts as life changes, L&amp;R Homes crafts
                distinctive residences with meticulous care and an unrelenting commitment to excellence — fifty
                years of hands-on Rochester Hills craftsmanship, and time-honored design.
              </p>
            </Reveal>
            <Reveal type="fade-in-up" delay={480}>
              <a href={withBase('/homes-available')} className="classic-btn-underline" style={{ marginTop: 10 }} aria-label="Discover more homes available">
                Discover More
              </a>
            </Reveal>
          </div>
          <Reveal type="fade-in-right" delay={200}>
            <img
              {...responsive(withBase('/assets/home/grandeur-kitchen-staged.jpg'))}
              alt="A staged kitchen in an L&amp;R Homes residence"
              loading="lazy"
              style={{ width: '100%', height: 520, objectFit: 'cover', boxShadow: 'var(--shadow-3)' }}
            />
          </Reveal>
        </div>
      </section>

      {/* NEW — hover-expand horizontal image accordion */}
      <section style={{ padding: '0 32px 100px' }}>
        <div style={{ maxWidth: 1280, margin: '0 auto', textAlign: 'center' }}>
          <Reveal type="fade-in-down">
            <p className="classic-flanked" style={{ color: 'var(--color-brand-gold-dark)', marginBottom: 20 }}>
              Every Room, Considered
            </p>
          </Reveal>
          <Reveal type="fade-in-down" delay={120}>
            <h2 style={heading}>Designed For The Way You Live</h2>
          </Reveal>
          <div className="classic2-accordion" style={{ marginTop: 40 }}>
            {ACCORDION_ITEMS.map((item, i) => (
              <AccordionPanel
                key={item.label}
                label={item.label}
                image={item.image}
                direction={i % 2 === 0 ? 'fade-in-left' : 'fade-in-right'}
                delay={i * 100}
              />
            ))}
          </div>
        </div>
      </section>

      {/* Explore — full-photograph navigation tiles */}
      <section style={{ padding: '100px 32px', background: 'var(--bg1)' }}>
        <div style={{ maxWidth: 1280, margin: '0 auto', textAlign: 'center' }}>
          <p className="classic-flanked" style={{ color: 'var(--color-brand-gold-dark)', marginBottom: 20 }}>
            Where We Build
          </p>
          <h2 style={heading}>Explore Our Communities &amp; Homes</h2>
          <ExploreTiles />
        </div>
      </section>

      <TextSection copy={HOME_ABOUT} />

      {/* New Construction CTA — identical to /classic */}
      <section style={{ position: 'relative', minHeight: 540, display: 'flex', alignItems: 'center', overflow: 'hidden' }}>
        <div ref={ctaSlides.ref} style={{ position: 'absolute', inset: 0 }}>
          {CTA_SLIDES.map((src, i) => (
            <div key={src} className="classic-bg-slide" style={{ backgroundImage: ctaSlides.show(i) ? `url('${src}')` : undefined }} />
          ))}
        </div>
        <div style={{ position: 'absolute', inset: 0, background: 'rgba(11,11,11,0.66)' }} />
        <div style={{ position: 'relative', zIndex: 2, maxWidth: 1280, margin: '0 auto', padding: '0 32px', width: '100%', textAlign: 'center' }}>
          <p className="classic-flanked" style={{ color: 'var(--color-brand-gold-light)', marginBottom: 20 }}>
            New Construction
          </p>
          <h2 style={{ ...heading, color: '#F8F4EE', margin: '0 auto 24px' }}>Specializing In Move-In Ready Homes</h2>
          <p style={{ fontFamily: "'Jost', var(--font-body)", fontSize: 16, lineHeight: 1.85, color: 'rgba(248,244,238,0.82)', maxWidth: 640, margin: '0 auto 32px' }}>
            {COMPANY.ourStory.body[2]}
          </p>
          <a href={withBase('/homes-available')} className="classic-btn-primary classic-hover-float">
            View Homes
          </a>
        </div>
      </section>
      </main>

      <ClassicFooter homeHref={withBase('/')} />
    </div>
  );
}

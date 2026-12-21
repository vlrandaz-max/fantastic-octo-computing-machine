import { withBase } from '../lib/url';

/**
 * Longer-form copy for the site's shorter pages, so search engines and
 * buyers get a real description of each page. Every fact here is taken from
 * elsewhere on the site (site.ts, the home pages, the listing facts) — keep
 * it that way: no prices, distances or claims that aren't already published.
 *
 * Fair Housing: describe homes and places, never who should live in them.
 */
export interface PageCopy {
  eyebrow: string;
  heading: string;
  paragraphs: string[];
  facts?: { title: string; detail: string; href: string }[];
  closing?: { before: string; linkText: string; href: string; after: string };
}

const CALL_TO_TOUR = {
  before: 'To arrange a private showing, call (248) 656-8830, email info@landrhomes.com, or ',
  linkText: 'send us a message',
  href: withBase('/contact-us?intent=tour'),
  after: '.',
};

export const HOME_ABOUT: PageCopy = {
  eyebrow: 'About L&R Homes',
  heading: 'A Rochester Hills Home Builder Since 1973',
  paragraphs: [
    'L&R Homes, Inc. has been building new homes in Rochester Hills, Michigan, since 1973. More than fifty years later, the company still works the way it started: with close attention to detail and hands-on management of every home, from groundbreaking to move-in.',
    'Today L&R specializes in new construction on desirable sites throughout Metro Detroit, building move-in ready homes with the features buyers ask for most — so you can walk through a finished home instead of imagining one from a floor plan.',
    'Our current homes are in two Rochester Hills neighborhoods. Falcon Estates is a European-inspired subdivision nestled within a 10-acre nature preserve, built by L&R Homes, where The Grandeur is move-in ready. Pine Woods is a newer development built by our affiliate, Town Properties, LLC, where The Majestic and The Heritage are available for immediate occupancy.',
  ],
  closing: CALL_TO_TOUR,
};

export const HOMES_AVAILABLE_GUIDE: PageCopy = {
  eyebrow: 'Buying New Construction',
  heading: 'Finished Homes You Can Tour Today',
  paragraphs: [
    'Every home listed here is new construction in Rochester Hills, built to the same standard and made available as it nears completion. “Move-in ready” and “immediate occupancy” mean the home is finished or nearly finished: you tour the actual home, not a model or a rendering, and move in without waiting through a full build.',
    'Falcon Estates homes are built by L&R Homes, Inc.; Pine Woods homes are built by Town Properties, LLC, an L&R Homes affiliate. Falcon Estates is minutes from downtown Rochester, and Pine Woods has easy access to M-59, I-75 and Oakland University.',
  ],
  facts: [
    {
      title: 'The Grandeur · Falcon Estates',
      detail: '3836 Coachwood Lane · 4 bedrooms · 4.5 baths · 4,170 sq ft plus a 2,125 sq ft full basement · 3-car side-entry garage · Move-in ready',
      href: withBase('/grandeur'),
    },
    {
      title: 'The Majestic · Pine Woods',
      detail: '3093 Raffler Dr · 3 bedrooms · 3.1 baths · 2,662 sq ft · First-floor primary suite · 3-car garage · Immediate occupancy',
      href: withBase('/majestic'),
    },
    {
      title: 'The Heritage · Pine Woods',
      detail: '3110 Raffler Dr, Lot 7 · 4 bedrooms · 3 baths · 3,143 sq ft · Colonial with a stone elevation · 3-car garage · Immediate occupancy',
      href: withBase('/heritage'),
    },
  ],
  closing: {
    before: 'Availability changes as homes sell. For current details on any home, call (248) 656-8830 or ',
    linkText: 'schedule a private showing',
    href: withBase('/contact-us?intent=tour'),
    after: '.',
  },
};

export const CONTACT_VISITING: PageCopy = {
  eyebrow: 'Visiting a Home',
  heading: 'Private Showings in Rochester Hills',
  paragraphs: [
    'The best way to judge a new home is to walk through it. We arrange private showings of every available home, so you can take your time, ask questions and see the finishes in person.',
    'Our available homes are in two Rochester Hills neighborhoods: The Grandeur is at 3836 Coachwood Lane in Falcon Estates, and The Majestic and The Heritage are at 3093 and 3110 Raffler Drive in Pine Woods. Our office is at 2490 Walton Boulevard, Suite 103, Rochester Hills, MI 48309.',
    'Tell us which home you’re interested in and when you’d like to visit, and a member of our team will follow up to confirm. Can’t make it in person yet? The Grandeur’s page includes a 3D virtual tour you can walk through online.',
  ],
};

/** The parts every sold Falcon Estates home page shares, after its own paragraph. */
const FALCON_SHARED = [
  'Falcon Estates is an upscale, European-inspired subdivision in Rochester Hills, nestled within a 10-acre nature preserve. Its homes sit on generous lots framed by mature woodland, are served by municipal water and sewer, and are located in the Rochester school district, minutes from downtown Rochester.',
  'If you like what you see here, The Grandeur is available now in Falcon Estates: 4,170 square feet with 4 bedrooms, 4.5 baths, a 2,125 sq ft full basement and a 3-car side-entry garage at 3836 Coachwood Lane.',
];

function soldHome(own: string): PageCopy {
  return {
    eyebrow: 'Falcon Estates · Rochester Hills',
    heading: 'Built by L&R Homes in Falcon Estates',
    paragraphs: [own, ...FALCON_SHARED],
    closing: CALL_TO_TOUR,
  };
}

export const SOLD_HOME_COPY = {
  crestwood: soldHome(
    'The Crestwood is one of the homes L&R Homes has built and sold in Falcon Estates. Like every home in the neighborhood, it pairs a European-inspired stone-and-brick exterior with a practical interior — here, a formal dining room, a private study and a family room that opens to the dining area.',
  ),
  cambridge: soldHome(
    'The Cambridge is one of the homes L&R Homes has built and sold in Falcon Estates. Its plan opens from a soaring, light-filled foyer into formal living and dining rooms, a two-story great room and family room, a private study and a primary bedroom suite.',
  ),
  stratford: soldHome(
    'The Stratford is one of the homes L&R Homes has built and sold in Falcon Estates. It was planned around entertaining, with a bar between the kitchen nook and family room, a separate dining room, a study and a dedicated media room, plus a private bedroom and a Jack-and-Jill suite.',
  ),
  madison: soldHome(
    'The Madison is one of the homes L&R Homes has built and sold in Falcon Estates. Behind its stone-and-brick front and arched entry are a two-story great room with a stacked-stone fireplace, a vaulted gourmet kitchen with an island and breakfast nook, and a wet bar and butler’s pantry.',
  ),
} as const;

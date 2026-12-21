import { COMPANY, NAV_LINKS } from '../../data/site';
import { withBase } from '../../lib/url';
import { Memberships } from './Memberships';

const colHeading: React.CSSProperties = {
  fontFamily: "'Jost', var(--font-body)",
  fontWeight: 600,
  fontSize: 13,
  letterSpacing: '0.16em',
  textTransform: 'uppercase',
  color: 'var(--color-brand-dark)',
  marginBottom: 14,
};

const colText: React.CSSProperties = {
  fontFamily: "'Jost', var(--font-body)",
  fontSize: 14,
  lineHeight: 1.8,
  color: 'var(--fg2)',
};

/** Centered, multi-column contact footer matching rh.house's footer structure. */
export function ClassicFooter({ homeHref }: { homeHref?: string } = {}) {
  const year = new Date().getFullYear();
  const footerLinks = homeHref ? NAV_LINKS.map((l) => (l.label === 'Home' ? { ...l, href: homeHref } : l)) : NAV_LINKS;

  return (
    <footer style={{ background: 'var(--bg1)', borderTop: '1px solid var(--border)' }}>
      <div
        className="classic-footer-grid"
        style={{
          maxWidth: 1280,
          margin: '0 auto',
          padding: '72px 32px 48px',
          display: 'grid',
          gridTemplateColumns: 'repeat(3, 1fr)',
          gap: 40,
          textAlign: 'center',
        }}
      >
        <div>
          <p style={colHeading}>Address</p>
          <p style={colText}>{COMPANY.addressShort}</p>
        </div>
        <div>
          <p style={colHeading}>Contact</p>
          <p style={colText}>
            <a href={COMPANY.phoneHref} className="nav-link-hover" style={{ color: 'var(--fg2)' }}>
              {COMPANY.phone}
            </a>
            <br />
            <a href={COMPANY.facebook} target="_blank" rel="noopener noreferrer" className="nav-link-hover" style={{ color: 'var(--fg2)' }}>
              Facebook
            </a>
            <br />
            <a href={COMPANY.instagram} target="_blank" rel="noopener noreferrer" className="nav-link-hover" style={{ color: 'var(--fg2)' }}>
              Instagram
            </a>
          </p>
        </div>
        <div>
          <p style={colHeading}>Visit a Home</p>
          <a href={withBase('/contact-us?intent=tour')} className="classic-btn-outline classic-hover-float" style={{ color: 'var(--color-brand-dark)' }}>
            Schedule a Tour
          </a>
        </div>
      </div>
      <Memberships />
      <div
        style={{
          borderTop: '1px solid var(--border)',
          maxWidth: 1280,
          margin: '0 auto',
          padding: '18px 32px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: 12,
          fontFamily: "'Jost', var(--font-body)",
          fontSize: 12,
          color: 'var(--fg3)',
        }}
      >
        <span style={{ display: 'flex', alignItems: 'center', gap: 12, flexWrap: 'wrap' }}>
          <img
            src={withBase('/assets/equal-housing-opportunity.png')}
            alt="Equal Housing Opportunity"
            style={{ height: 44, width: 'auto', flexShrink: 0 }}
          />
          <span>
            {COMPANY.name} | {COMPANY.addressShort} | Telephone {COMPANY.phone} | Copyright &copy; {year}
          </span>
        </span>
        <nav aria-label="Footer" style={{ display: 'flex', gap: 20, flexWrap: 'wrap' }}>
          {footerLinks.map((link) => (
            <a key={link.label} href={link.href} className="nav-link-hover" style={{ color: 'var(--fg3)' }}>
              {link.label}
            </a>
          ))}
        </nav>
      </div>
    </footer>
  );
}

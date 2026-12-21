import { COMPANY, NAV_LINKS } from '../../data/site';
import { withBase } from '../../lib/url';
import { Memberships } from './Memberships';

/** Plain, light multi-column footer matching rh.house's structure. */
export function SimpleFooter() {
  const year = new Date().getFullYear();
  const col: React.CSSProperties = { minWidth: 180 };
  const heading: React.CSSProperties = {
    fontFamily: 'var(--font-body)',
    fontSize: 13,
    fontWeight: 700,
    letterSpacing: '0.08em',
    textTransform: 'uppercase',
    color: 'var(--color-brand-dark)',
    marginBottom: 14,
  };
  const line: React.CSSProperties = { fontSize: 14, color: 'var(--fg2)', lineHeight: 1.8 };

  return (
    <footer style={{ background: 'var(--bg1)', borderTop: '1px solid var(--border)' }}>
      <div
        style={{
          maxWidth: 1280,
          margin: '0 auto',
          padding: '56px 40px',
          display: 'flex',
          flexWrap: 'wrap',
          gap: 40,
          justifyContent: 'space-between',
        }}
      >
        <div style={col}>
          <p style={heading}>Address</p>
          <p style={line}>
            2490 Walton Boulevard, Suite 103
            <br />
            Rochester Hills, MI 48309
          </p>
        </div>
        <div style={col}>
          <p style={heading}>Contact</p>
          <p style={line}>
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
        <div style={col}>
          <p style={heading}>Service Area</p>
          <p style={line}>Rochester Hills &amp; surrounding communities</p>
        </div>
        <div style={col}>
          <p style={heading}>Visit a Home</p>
          <a
            href={withBase('/contact-us?intent=tour')}
            className="classic-btn-outline classic-hover-float"
            style={{
              display: 'inline-block',
              border: '1px solid var(--color-brand-gold)',
              color: 'var(--color-brand-dark)',
              fontSize: 12,
              fontWeight: 700,
              letterSpacing: '0.08em',
              textTransform: 'uppercase',
              padding: '13px 22px',
            }}
          >
            Schedule a Tour
          </a>
        </div>
      </div>
      <Memberships />
      <div
        style={{
          borderTop: '1px solid var(--border)',
          padding: '18px 40px',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          flexWrap: 'wrap',
          gap: 12,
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
          {NAV_LINKS.map((link) => (
            <a key={link.label} href={link.href} className="nav-link-hover" style={{ color: 'var(--fg3)' }}>
              {link.label}
            </a>
          ))}
        </nav>
      </div>
    </footer>
  );
}

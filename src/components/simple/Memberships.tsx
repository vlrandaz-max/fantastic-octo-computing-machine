import { MEMBERSHIPS } from '../../data/site';
import { withBase } from '../../lib/url';
import { responsive } from '../../lib/responsive';

/** "Proud member of" row for the site footers: logos when uploaded, names until then. */
export function Memberships() {
  return (
    <div
      style={{
        borderTop: '1px solid var(--border)',
        padding: '20px 32px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        flexWrap: 'wrap',
        gap: '12px 32px',
        fontSize: 12,
        color: 'var(--fg3)',
      }}
    >
      <span style={{ fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase' }}>Proud Member of</span>
      {MEMBERSHIPS.map((m) => (
        <a
          key={m.name}
          href={m.href}
          target="_blank"
          rel="noopener noreferrer"
          className="nav-link-hover"
          style={{ color: 'var(--fg2)', display: 'inline-flex', alignItems: 'center' }}
        >
          {m.logo ? <img {...responsive(withBase(m.logo))} alt={m.name} style={{ height: 72, width: 'auto' }} /> : m.name}
          <span className="visually-hidden"> (opens in new tab)</span>
        </a>
      ))}
    </div>
  );
}

import type { PageCopy } from '../../data/pageCopy';

/**
 * A plain, readable block of page copy — eyebrow, heading, paragraphs and an
 * optional list of facts with links. Used to give the shorter pages enough
 * real text for search engines (and buyers) to understand them.
 */
export function TextSection({ copy, background = '#FFFFFF' }: { copy: PageCopy; background?: string }) {
  return (
    <section style={{ padding: '88px 40px', background }}>
      <div style={{ maxWidth: 760, margin: '0 auto' }}>
        <p
          style={{
            fontFamily: 'var(--font-body)',
            fontSize: 12,
            fontWeight: 700,
            letterSpacing: '0.2em',
            textTransform: 'uppercase',
            color: 'var(--color-brand-gold-dark)',
            marginBottom: 12,
          }}
        >
          {copy.eyebrow}
        </p>
        <h2
          style={{
            fontFamily: 'var(--font-display)',
            fontWeight: 400,
            fontSize: 'clamp(1.75rem,3.5vw,2.5rem)',
            color: 'var(--fg1)',
            marginBottom: 28,
          }}
        >
          {copy.heading}
        </h2>
        {copy.paragraphs.map((p) => (
          <p key={p.slice(0, 40)} style={{ fontSize: 16, lineHeight: 1.8, color: 'var(--fg2)', marginBottom: 20 }}>
            {p}
          </p>
        ))}
        {copy.facts && (
          <ul style={{ listStyle: 'none', padding: 0, margin: '8px 0 28px', borderTop: '1px solid var(--border)' }}>
            {copy.facts.map((f) => (
              <li key={f.title} style={{ padding: '18px 0', borderBottom: '1px solid var(--border)' }}>
                <a href={f.href} style={{ fontFamily: 'var(--font-display)', fontSize: 22, color: 'var(--fg1)' }}>
                  {f.title}
                </a>
                <p style={{ fontSize: 15, lineHeight: 1.7, color: 'var(--fg2)', marginTop: 4 }}>{f.detail}</p>
              </li>
            ))}
          </ul>
        )}
        {copy.closing && (
          <p style={{ fontSize: 16, lineHeight: 1.8, color: 'var(--fg2)' }}>
            {copy.closing.before}
            <a href={copy.closing.href} style={{ color: 'var(--color-brand-gold-dark)', textDecoration: 'underline' }}>
              {copy.closing.linkText}
            </a>
            {copy.closing.after}
          </p>
        )}
      </div>
    </section>
  );
}

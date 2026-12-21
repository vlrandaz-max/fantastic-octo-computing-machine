import { COMPANY } from "../../data/site";

const link: React.CSSProperties = {
  display: "inline-flex",
  alignItems: "center",
  justifyContent: "center",
  width: 44,
  height: 44,
  color: "var(--fg2)",
};

/** Facebook and Instagram icon links for the footers. */
export function SocialLinks() {
  return (
    <span style={{ display: "block", marginTop: 6 }}>
      <span style={{ display: "inline-flex", gap: 4, margin: "0 -11px" }}>
        <a
          href={COMPANY.facebook}
          target="_blank"
          rel="noopener noreferrer"
          className="nav-link-hover"
          style={link}
          aria-label="L&R Homes on Facebook (opens in new tab)"
          title="Facebook"
        >
          <svg
            width="22"
            height="22"
            viewBox="0 0 24 24"
            aria-hidden="true"
            focusable="false"
          >
            <path
              fill="currentColor"
              d="M13.5 22v-8.2h2.8l.4-3.3h-3.2V8.4c0-.9.3-1.6 1.6-1.6h1.7V3.9c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.4H7.3v3.3h2.8V22h3.4z"
            />
          </svg>
        </a>
        <a
          href={COMPANY.instagram}
          target="_blank"
          rel="noopener noreferrer"
          className="nav-link-hover"
          style={link}
          aria-label="L&R Homes on Instagram (opens in new tab)"
          title="Instagram"
        >
          <svg
            width="22"
            height="22"
            viewBox="0 0 24 24"
            aria-hidden="true"
            focusable="false"
          >
            <rect
              x="2.5"
              y="2.5"
              width="19"
              height="19"
              rx="5.5"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
            />
            <circle
              cx="12"
              cy="12"
              r="4.3"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
            />
            <circle cx="17.4" cy="6.6" r="1.3" fill="currentColor" />
          </svg>
        </a>
      </span>
    </span>
  );
}

import { StrictMode } from 'react';
import { renderToString } from 'react-dom/server';
import { AppShell } from './App';

/**
 * Build-time renderer (not shipped to the browser). scripts/prerender-meta.mjs
 * calls this for every route and writes the result into that route's
 * index.html, so search engines, link previews and AI tools that don't run
 * JavaScript still get the page's full text. In the browser, main.tsx
 * renders the same app over it as before.
 */
export function render(path: string): string {
  return renderToString(
    <StrictMode>
      <AppShell path={path} />
    </StrictMode>,
  );
}

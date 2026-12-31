---
paths:
  - "apps/web/src/routes/**"
  - "apps/web/src/lib/components/**"
  - "apps/web/static/**"
---

# SEO and accessibility

## Accessibility (WCAG 2.2 AA is acceptance criteria)
- Semantic HTML first; ARIA only when no native element fits. One `<h1>` per page, logical headings, landmarks (`header/nav/main/footer`), skip link.
- Every control keyboard-operable with a visible focus ring; no keyboard traps; focus managed on route change and dialogs (use Bits UI primitives, which handle this).
- Labels for all inputs, errors associated via `aria-describedby`, error summary focused on submit failure, `aria-live` for async status.
- Colour contrast ≥ 4.5:1 text / 3:1 UI; never colour-only meaning; respect `prefers-reduced-motion` and `prefers-color-scheme`.
- Images: meaningful `alt` (empty for decorative); video captions; target size ≥ 24×24 CSS px.
- Verification: `@axe-core/playwright` on every route in e2e (zero serious/critical), keyboard-only e2e for each form, manual screen-reader checklist in the PR for new patterns.

## SEO
- Per-route unique `<title>` and meta description, canonical URL, `lang`, Open Graph + Twitter cards, `hreflang` for locales.
- SSR/prerender all indexable pages; no content that only exists after client JS. Clean, stable URLs; 301 for moves; proper 404/410 status codes.
- `sitemap.xml`, `robots.txt` (disallow private/app routes), `noindex` for authenticated/utility pages.
- Structured data (JSON-LD: Organization, Product, Article, FAQ, BreadcrumbList as relevant), validated in tests.
- Core Web Vitals budgets enforced by Lighthouse CI: LCP < 2.5s, INP < 200ms, CLS < 0.1; image dimensions set; fonts preloaded with `font-display`; minimal blocking JS.
- Audit command: `/audit-a11y` and `/audit-seo` (use the `a11y-seo-auditor` agent).

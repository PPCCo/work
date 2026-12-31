---
name: seo-a11y-audit
description: Audit and implement SEO (metadata, structured data, sitemap/robots, indexability, Core Web Vitals) and accessibility (WCAG 2.2 AA) for SvelteKit pages, with automated checks. Use when building public pages, before launch, or when asked to audit SEO or accessibility.
---

# SEO + accessibility audit/implementation

Rules: `.claude/rules/seo-a11y.md`. Agent: `a11y-seo-auditor`.

## Implement once
- `<Seo>` component (title template, description, canonical, OG/Twitter, hreflang, JSON-LD slot) fed by i18n messages.
- `sitemap.xml` + `robots.txt` routes (auth/app routes disallowed + `noindex`).
- Layout: skip link, landmarks, focus management on navigation, `lang` attribute.
- Playwright helper `expectAccessible(page)` wrapping axe; `expectSeo(page, {title, canonical})` asserting metadata.
- `lighthouserc.json` with budgets (LCP < 2.5s, CLS < 0.1, INP < 200ms, JS size limit) run against the Vercel preview.

## Audit procedure
1. Route inventory and indexability matrix. 2. Static scan of markup. 3. axe on each route + keyboard-only walks. 4. Lighthouse run. 5. Fix or list; add tests so regressions fail CI.

## Common findings to look for
Missing labels, click-on-div, low contrast tokens, focus lost after dialogs, duplicate titles, missing canonical on parameterised URLs, client-only rendering of indexable content, images without dimensions, render-blocking fonts, missing `alt`, non-descriptive link text, heading skips.

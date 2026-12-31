---
description: SEO and Core Web Vitals audit of web routes with fixes
argument-hint: [route or "all"]
allowed-tools: Bash, Read, Edit, Grep, Glob, Agent
---

Run the `a11y-seo-auditor` agent in SEO mode for `${ARGUMENTS:-all public routes}`: titles, descriptions, canonical, OG/Twitter, hreflang, JSON-LD, sitemap/robots, noindex on private routes, indexability/SSR, Lighthouse budgets. Apply fixes via the shared `<Seo>` component and add tests that assert metadata for each public route.

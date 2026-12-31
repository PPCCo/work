# Frontend: SvelteKit 3 on Cloudflare Workers

The framework's existing Svelte rules (runes) stay. These are the **SvelteKit 3** changes that
older standards, templates and model memory get wrong.

## Banned -> required
| Banned (SvelteKit 2 or Pages) | Required |
|---|---|
| `svelte.config.js` | options inside `sveltekit({...})` in `vite.config.ts` |
| `$lib/x` | `#lib/x.js` (declared in `package.json` `imports`, explicit extension) |
| `$app/stores` | `$app/state` |
| `$app/environment` | `$app/env` |
| `$env/*` | `$app/env/private`, `$app/env/public`, declared in `src/env.ts` |
| `invalidateAll` | `refreshAll` |
| `goto(u,{replaceState})`, `pushState` | `goto(u,{replace})`, `goto(u,{shallow})` |
| `error(404,{message})` | `error(404,'message')` |
| `event.platform.env` | `import { env } from 'cloudflare:workers'` |
| `$service-worker` | `$app/env`, `$app/manifest`, `$app/paths` |
| Cloudflare Pages, adapter `fallback` | Workers, `assets.not_found_handling` |

Also: `handleError` now receives expected errors too, so report only status >= 500 to Sentry.
Remote functions and async Svelte are experimental: banned until an ADR allows them.
Minimums: Node 22.17, TS 6, Svelte 5.57.1, Vite 8.0.12.

## Architecture
- The Worker proxies `/api/*` to the Hono API, so the browser sees one origin: first-party
  cookies and no CORS for web. Mobile calls the API hostname directly.
- The proxy strips inbound `x-client-ip`, sets it from `cf-connecting-ip`, and authenticates
  itself with a secret header. The API trusts `x-client-ip` only when that secret matches.
  Otherwise every SSR user shares the Worker's IP and rate limits misfire.
- Server `load` and form actions are the default data path. TanStack Query only with an ADR.
- No database, Redis or provider secrets in the Worker.
- One typed API client, generated; no hand-written `fetch` to our API.

## UI
- Tailwind 4 CSS-first config (`@theme`); no `tailwind.config.js`. Design tokens only.
- shadcn-svelte components live in the repo; review upstream fixes deliberately.
- `@lucide/svelte`, not `lucide-svelte`.
- WCAG 2.2 AA: keyboard, focus, labels, contrast, reduced motion.
- Loading, empty, error and success states for every data view.
- Performance budget in CI: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1.

## Security
- CSP with nonces or hashes, HSTS, `frame-ancestors`, `Referrer-Policy`, `Permissions-Policy`.
- `{@html}` banned without a sanitizer and a justification comment.
- Keep SvelteKit CSRF protection on; allow origins with `csrf.trustedOrigins`.
- Validate redirect targets (no open redirects).
- Never put personal or authenticated data in a shared cache.

## Analytics, errors, SEO
- PostHog: feature flags and analytics. Mask all inputs in replay; no PII in event properties;
  honor consent and Global Privacy Control.
- Sentry is the only error tracker, so events are not duplicated. Scrub PII; source maps
  uploaded in CI and not served publicly.
- svelte-meta-tags, canonical URLs, sitemap, robots; SSR or prerender indexable pages.

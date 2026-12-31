---
paths:
  - "apps/web/**"
---

# SvelteKit rules

## Data flow
- Reads in `+page.server.ts` / `+layout.server.ts` `load`; mutations in **form actions** validated with Superforms. Use `event.fetch`, run independent requests in parallel (`Promise.all`) to avoid waterfalls.
- Server code calls the API through the generated client in `$lib/server/api`. Browser code never receives the API base URL secrets or service tokens.
- Anything in `$lib/server/**`, `$env/static/private`, `$env/dynamic/private` is server-only. Only variables prefixed `PUBLIC_` reach the browser, and only from the documented allow-list. Never expose Supabase **service-role** key, Stripe secret/webhook secret, LLM keys.
- Return only serialisable, minimal data from `load` (never whole DB rows or user objects with private fields).

## Auth (Supabase SSR)
- Create the Supabase server client in `hooks.server.ts` with `@supabase/ssr` cookie handling. Expose `event.locals.safeGetSession()` that **validates** the user (`getUser()` / verified claims). Never base authorization on an unvalidated `getSession()` result on the server.
- Protect routes in `+layout.server.ts` groups (`(app)` requires auth, `(public)` does not). Deny-by-default: new routes live in the protected group unless deliberately public.
- Redirect targets must be same-origin allow-listed (no open redirects).

## Forms and mutations
- Use Superforms with the **contract schema** from `packages/contracts` — never a locally re-declared schema. Server validates (`superValidate(request, adapter(schema))`), returns `fail(400, { form })` when invalid, uses `message()`/`setError()` with **message keys**, not prose.
- SvelteKit's built-in CSRF origin check stays on. Do not disable `csrf.checkOrigin`.
- Progressive enhancement: forms work without JS (`use:enhance` / Superforms `enhance`).

## Security headers and CSP
- Configure `kit.csp` (nonce/hash mode) — no `unsafe-inline` for scripts. Add `Permissions-Policy`, `Referrer-Policy`, `X-Content-Type-Options`, HSTS in `hooks.server.ts` or Vercel config.
- Render user HTML only after server-side sanitisation; never `{@html}` untrusted input.

## SEO / performance
- Each page sets `<title>`, description, canonical, Open Graph/Twitter, `lang`. Use a shared `<Seo>` component. Generate `sitemap.xml` and `robots.txt`. Add JSON-LD where relevant.
- Prerender static pages (`export const prerender = true`); stream slow data; use `@sveltejs/enhanced-img`.

## Deployment
- `adapter-vercel`; set `runtime`/`regions` explicitly (default region `syd1`); ISR only with a documented cache-invalidation story.

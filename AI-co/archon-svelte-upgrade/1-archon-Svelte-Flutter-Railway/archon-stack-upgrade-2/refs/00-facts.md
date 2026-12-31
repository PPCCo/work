# Versions and facts, as of 2026-12-27

Grades: **P** = official docs or project page. **S** = third-party source. **U** = not researched
here; general knowledge that may be stale. Verify every S and U item before relying on it.

## Trust order when sources disagree
1. Installed code in `node_modules` / pub cache (types, CHANGELOG, bundled docs)
2. Registry metadata (`pnpm view <pkg> version peerDependencies engines`)
3. These files
4. Model memory (lowest; never use it for a version or an API signature)

## Versions

| Item | Finding | Grade | Decision |
|---|---|---|---|
| Node.js | 26 entered LTS Oct 2026; 22 ends 2027; from 27 one LTS major per year | P/S | 26, fall back to 24 if a dependency blocks |
| Hono | 5.0.0 on 8 Dec 2026, 5.0.4 on 21 Dec | S | 5.x. It is very new: run the Phase 0 check |
| @hono/zod-openapi | 1.6.x; peer range `hono >=4.10.0` admits 5 | S | Range only; prove it with tests |
| Drizzle | stable 0.45.4 (Oct 2026); 1.0.0-rc.6 (Nov 2026) | S | Stable line. ADR for the v1 move |
| drizzle-zod | Deprecated in v1; still the path on 0.45.x. `drizzle-orm/zod` exists only in v1 | P/S | Use only on the server side |
| Better Auth | 1.7.32 latest; 1.8 in beta | P | >=1.7.32, no beta |
| SvelteKit | 3.0 on 1 Oct 2026; 3.4+ required by adapter-cloudflare 10 | P/S | 3.x |
| Flutter / Dart | 3.50.4 / 3.14.4 (21 Dec 2026) | S | Pin in FVM or `.tool-versions` |
| TypeScript | 7.x is out; typescript-eslint and others still block on it | S | Pin 6.x |
| Vitest / Playwright | 5.1.x / 1.66.x | S | Verify in registry |
| BullMQ | Production guide requires `noeviction` and persistence | P | Not used (see 01) |

## Platform limits

| Item | Finding | Grade |
|---|---|---|
| Cloudflare Free WAF | 1 rate-limit rule, by IP, 10 s window, 10 s block; match on path and verified-bot only; 5 custom rules | S |
| Workers Free | 100,000 requests/day | S |
| Workers Paid | about $5/month with 10M requests | U |
| Railway | Free $0, Hobby $5 minimum, Pro $20. Sources disagree on free monthly credit ($1 or $5) | S |
| Railway volumes | 0.5 GB Free, 5 GB Hobby | S |
| Railway backups | Schedules available: daily (kept 6 days), weekly (27), monthly (89); billed | S |
| Railway regions | US West is California (`us-west2`), US East is Virginia (`us-east4`), Amsterdam, Singapore | S |
| Resend Free | 100/day, 3,000/month, 3 domains | P |

## Not researched (grade U)
Tailwind, shadcn-svelte, Bits UI, Superforms, svelte-meta-tags compatibility with SvelteKit 3;
PostHog and Sentry pricing and SDK APIs; hono-rate-limiter and rate-limit-redis versions;
pg-boss version and API; Zod version; Cloudflare Tunnel on Railway; Cloudflare cache behaviour
for API responses; app store policies; US privacy law details.

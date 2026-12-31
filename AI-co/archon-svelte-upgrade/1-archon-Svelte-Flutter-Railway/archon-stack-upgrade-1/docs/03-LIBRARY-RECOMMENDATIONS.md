# Library recommendations

Claude must **verify maintenance status, version compatibility (Svelte 5, Zod 4, Prisma 7) and licence** before adopting any of these, and record the result in `docs/framework/VERIFIED-VERSIONS.md`. Prefer platform features over libraries where the platform is good enough.

## Web (SvelteKit)

| Need | Pick | Notes |
|---|---|---|
| Forms | `sveltekit-superforms` + zod adapter matching installed zod major | Uses stores — allowed exception to "no stores" |
| i18n | Paraglide JS (inlang) | Compile-time, tree-shaken; feed from shared JSON |
| Styling | Tailwind CSS v4 | |
| UI primitives (headless/accessible) | **Bits UI** (headless) + **shadcn-svelte** (copy-in components on top) | Prefer these over heavy styled kits; both target Svelte 5 |
| Alternative component kit | Skeleton (Svelte 5 version) or Flowbite-Svelte | Only if design needs it |
| Icons | `@lucide/svelte` (or `lucide-svelte`) | Tree-shakeable |
| Data fetching in client | Generated orval client; `@tanstack/svelte-query` only for heavy client-side caching/polling | `load` functions cover most needs |
| Data grid / tables | **TanStack Table** (`@tanstack/table-core` with Svelte adapter) for custom grids; AG Grid Community for very large/enterprise grids | Verify Svelte 5 adapter status |
| Charts | LayerChart or Chart.js wrapper; ECharts for heavy dashboards | |
| Rich text editor | **Tiptap** (ProseMirror) via framework-agnostic core; Lexical as alternative | Sanitise HTML on output (DOMPurify server-side via `isomorphic-dompurify`) |
| Markdown rendering | `mdsvex` (static content), `marked` + DOMPurify (user content) | |
| Date handling | `@internationalized/date` (pairs with Bits UI) or `date-fns` | Always store UTC, format with `Intl` |
| Toasts | `svelte-sonner` | |
| Auth | `@supabase/ssr` + `@supabase/supabase-js` | Never trust `getSession()` on the server; use `getUser()`/verified claims |
| Payments (client) | `@stripe/stripe-js` | Elements / Payment Element; Checkout redirect when possible |
| SEO | `svelte-meta-tags` (or hand-rolled `<svelte:head>` helper), `super-sitemap` | |
| Images | `@sveltejs/enhanced-img` | |
| Animations | Svelte built-in transitions/motion first | |
| E2E | Playwright; `@axe-core/playwright` for a11y | |
| Component tests | Vitest browser mode + `vitest-browser-svelte`, or Testing Library for Svelte | Choose one via ADR |
| Docs/visual | Storybook for Svelte (optional) | |
| Lint/format | ESLint flat config + `eslint-plugin-svelte` + `typescript-eslint`; Prettier + `prettier-plugin-svelte` (or Biome for non-Svelte files) | |
| Error/perf | `@sentry/sveltekit` | |

## API (NestJS)

`nestjs-zod`, `@nestjs/swagger`, `@nestjs/config` (zod-validated), `@nestjs/throttler` (+ Redis storage), `@nestjs/terminus`, `nestjs-pino`, `helmet`, `jose` (JWKS verification), `@casl/ability` (only if policies get complex), `stripe`, `@prisma/adapter-pg`, `@nestjs/schedule` (non-serverless only), `unplugin-swc` (Vitest + decorator metadata), `supertest`, `@testcontainers/postgresql`.

Avoid: `class-validator`/`class-transformer` (one validation system only), `passport-*` strategies for Supabase JWT (use a small guard with `jose`), `typeorm`/`sequelize` (Prisma is the ORM), `moment`.

## Data, cache, AI

- Redis: `@upstash/redis` (serverless HTTP) or `ioredis` (persistent host). Key convention `app:{env}:{tenant}:{domain}:{id}`; always set TTLs.
- Vectors: `pgvector` in Supabase with HNSW; hybrid search with `tsvector` + RRF.
- AI layer: Vercel AI SDK (`ai` + provider packages) for provider-agnostic text/tool/structured output/streaming; native `@anthropic-ai/sdk`, `openai`, `@google/genai` when provider-specific features are needed. Kimi (Moonshot) through the OpenAI-compatible endpoint — verify base URL/model IDs.
- Evals/tracing: Vitest-based eval suites, promptfoo (optional), Langfuse or OpenTelemetry GenAI traces.

## Mobile (Flutter)

`flutter_riverpod` (+ `riverpod_generator` if adopted by ADR), `go_router`, `freezed` + `json_serializable` (or `dart_mappable`), `dio`, `supabase_flutter`, `flutter_secure_storage`, `flutter_stripe` (only where billing rules allow), `sentry_flutter`, `very_good_analysis`, `mocktail`, `alchemist` (goldens), `patrol` or `maestro` (e2e), `flutter_localizations` + ARB generated from shared JSON.

## Tooling

pnpm, Turborepo, `knip`, `dependency-cruiser`, `gitleaks`, `osv-scanner`, Renovate, CodeQL, `@changesets/cli`, `lint-staged` + `husky` (or `lefthook`), Lighthouse CI.

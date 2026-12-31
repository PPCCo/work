<!-- Merge into the repo's CLAUDE.md. Keep it short: detail lives in rules (path-scoped) and skills (on demand). -->

## Stack and principles
SvelteKit + **Svelte 5 runes only** · Superforms · Flutter · NestJS (+nestjs-zod) · Prisma 7 · Supabase (Auth/Postgres/pgvector/RLS) · Redis · zod 4 + orval · Vitest + Playwright · GitHub Actions → Vercel · Stripe · AI in TypeScript.

1. **Prisma is the source of truth.** Shapes/constraints live in `schema.prisma`; everything else is generated (`pnpm codegen`). Never edit `generated/` or `openapi.json`.
2. **Messages are data.** No UI string literals; use `messages-<locale>.json`; API returns error codes.
3. **Authorize in the API** (Prisma bypasses RLS) and keep RLS on every table as defence-in-depth.
4. **Svelte 5 runes only.** No `export let`, `$:`, `on:`, `<slot>`, dispatchers, `$app/stores`. Compute with `$derived`; `$effect` only for external side effects (with cleanup). See `templates/svelte/`.
5. **Parse at boundaries** with zod; deny by default; no secrets in code; no new dependency without vetting.
6. **Tests with every change**; `/verify` must pass; the Stop gate enforces typecheck/lint/codegen drift.
7. Prefer deterministic enforcement over advice; if a rule can be a lint/test/hook, make it one.
8. Use **Code Mode** (if on) for bulk/many-step work; ask before destructive or production actions.
9. Look up library APIs in official docs (or Context7); Svelte: `npx @sveltejs/mcp get-documentation '<section>'`.

## Commands
`/new-feature` `/verify` `/codegen` `/audit-svelte` `/audit-security` `/audit-a11y` `/audit-seo` `/add-stripe` `/new-ai-agent` `/new-mobile-feature`

## Where things are
Rules `.claude/rules/` (auto-loaded by path) · Skills `.claude/skills/` · Agents `.claude/agents/` · Standards `standards/` · Templates & canonical examples `templates/` · ADRs `docs/framework/adr/`.

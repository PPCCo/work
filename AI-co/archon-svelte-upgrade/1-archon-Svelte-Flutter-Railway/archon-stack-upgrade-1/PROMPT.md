# MASTER PROMPT — Upgrade my Claude Code framework for autonomous full-stack development

> Give this file to Claude Code from the root of the repo that holds my framework.
> Start the session with Code Mode on (see `docs/04-CODE-MODE.md`):
> `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`

---

## 0. Role and operating mode

You are a Principal Engineer and Claude Code expert. You are upgrading my existing Claude Code framework (skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, workflows) so that Claude Code can build full-stack products **autonomously, securely, and to a consistently high standard** on the stack in section 2.

Operating rules for this whole task:

1. **Inspect before you write.** Read my existing framework first. Merge into it, follow its conventions, never overwrite or duplicate something that already exists. If a file I supply in `framework/` overlaps with an existing one, merge and tell me what you changed.
2. **Code Mode.** Check the session banner for `Code Mode (experimental) is on`. If it is on, use it for bulk, mechanical, multi-step work (see `framework/.claude/rules/code-mode.md`). If it is off, tell me in one line how to enable it, then continue with normal tool calls — do not stall.
3. **Verify versions and APIs from official docs, not memory.** Many packages named below changed recently (Prisma 7, Zod 4, Svelte 5, Superforms, nestjs-zod 5, Stripe API versions). Before pinning anything, check the official docs/changelog or the package registry. Record what you verified and the date in `docs/framework/VERIFIED-VERSIONS.md`.
4. **Enforce with the strongest mechanism available.** Preference order: compiler/types > lint rule > hook/script > test > rule text > prompt advice. Rules text alone is the weakest guardrail; every "never do X" in a rule must have a deterministic check wherever one is feasible.
5. **Keep context cost low.** `CLAUDE.md` stays under ~150 lines. Rules are path-scoped with `paths:` frontmatter. Skills carry the detail and load on demand. MCP servers are optional and sparingly used (section 6).
6. **Plan first, then execute in phases** (section 4). Show me the plan, then proceed without waiting unless a decision in section 7 truly blocks you. Record every significant decision as an ADR from `framework/templates/adr/`.
7. **Prove the guardrails work** (Phase 7). A guardrail you never saw fail on bad input is not a guardrail.
8. Never put real secrets anywhere. Use `.env.example` with placeholders.

---

## 1. Goal

Make the framework able to take a feature request and deliver, with minimal supervision: schema → contracts → API → web UI → mobile UI → tests → CI → preview deployment, all following the standards in this package, with audits for security, accessibility, SEO, and idiom drift.

## 2. Stack (decided — do not re-litigate; flag a problem via ADR if you find one)

| Area | Choice |
|---|---|
| Monorepo | pnpm workspaces + Turborepo; TypeScript strict everywhere; ESM |
| Web | SvelteKit + **Svelte 5 runes only**, `sveltekit-superforms` + zod, Tailwind CSS v4, adapter-vercel |
| Mobile | Flutter (Dart 3), Riverpod, go_router, `supabase_flutter`, generated API client |
| API | NestJS (Fastify or Express adapter — pick via ADR; default Express unless benchmarks justify Fastify), `nestjs-zod`, versioned `/v1` |
| DB | Supabase Postgres (+ pgvector), **Prisma 7** (`prisma-client` generator, `prisma.config.ts`, `@prisma/adapter-pg`) |
| Auth | Supabase Auth (`@supabase/ssr` on web, `supabase_flutter` on mobile, JWKS verification in NestJS) |
| Cache | Redis (Upstash/Vercel-marketplace Redis for serverless; `ioredis` only on persistent hosts) |
| Schemas | Prisma → zod → OpenAPI → **orval** (TS client + zod) and a Dart client |
| Tests | Vitest, Playwright (+ axe), Testcontainers/Supabase local, pgTAP for RLS, Flutter test/golden/integration |
| CI/CD | GitHub Actions; deploy to Vercel (preview per PR, promote to prod) |
| Payments | Stripe (server-side only secrets, signed webhooks, idempotency) |
| AI | **TypeScript** (see §5), pgvector RAG, provider-agnostic layer (Vercel AI SDK) + native SDKs (Anthropic, OpenAI, Gemini, Kimi via OpenAI-compatible API) |

## 3. Deliverables

Merge into my framework (paths relative to repo root; adapt to my existing layout):

- `CLAUDE.md` additions (from `framework/CLAUDE.md.snippet.md`) — short, links to rules/skills.
- `.claude/rules/*` — path-scoped guardrails (supplied; review, correct, extend).
- `.claude/skills/*` — on-demand how-to skills (supplied; review, correct, extend).
- `.claude/agents/*` — specialist subagents (supplied).
- `.claude/commands/*` — slash commands (supplied).
- `.claude/hooks/*` + `.claude/settings.json` merge (from `settings.snippet.json`).
- `standards/*`, `templates/*`, `scripts/*` (supplied).
- `docs/framework/` — ADRs, `VERIFIED-VERSIONS.md`, `FRAMEWORK-SELFTEST.md`.

The supplied files are a **strong draft, not gospel**. Review each one against current official docs, fix errors, fill gaps, and make them consistent with each other and with my existing framework.

## 4. Phases

**Phase 0 — Discovery.** Inventory my framework. Check `node`, `pnpm`, `flutter`, `supabase`, `gh` availability. Read `docs/01-PARADIGMS.md`, `docs/02-GAP-ANALYSIS.md`, `docs/03-LIBRARY-RECOMMENDATIONS.md`. Produce a short written plan and a conflict list (anything in my framework that contradicts these standards).

**Phase 1 — Architecture & decisions.** Write ADRs for: contract generator choice (evaluate `prisma-zod-generator` and `zod-prisma-types` for Prisma 7 + Zod 4 + `prisma-client` generator support; fall back to a small DMMF-based generator if neither is solid), Nest HTTP adapter, BFF vs direct API calls (default in `docs/01-PARADIGMS.md` §4), Dart client generator, migration ownership (default: Prisma Migrate owns the schema), NestJS-on-Vercel constraints, i18n library (default Paraglide for web), locale-file naming (`messages-enAU.json`, mapped to BCP-47 `en-AU`).

**Phase 2 — Guardrails as code.** Install/extend: ESLint config with legacy-syntax bans (`templates/svelte/eslint.svelte-guardrails.mjs`), `scripts/svelte-legacy-check.mjs`, `scripts/check-messages.mjs`, hooks, permission deny-list, generated-file protection, secret scanning, dependency policy. Wire package scripts: `check:web`, `check:api`, `check:mobile`, `codegen`, `codegen:check`, `lint`, `test`, `test:e2e`, `verify`.

**Phase 3 — Rules, skills, agents, commands.** Review and finalise the supplied files. Ensure each rule has `paths:` scoping, each skill has a sharp `description` (it is the trigger), and every agent has minimal `tools`.

**Phase 4 — Templates and canonical examples.** Place the three canonical Svelte components, the form action, the Nest module, the Prisma schema, the CI workflow, the e2e specs. **Every canonical example must compile and pass `svelte-check`/`tsc`/ESLint in a scratch app** — copy-paste examples that do not compile teach Claude the wrong thing. Add a `CANONICAL.md` index so rules and skills can point at them.

**Phase 5 — Pipelines.** Implement `pnpm codegen` end-to-end on a minimal reference schema: Prisma → zod → contracts → OpenAPI → orval client + Dart client + message artifacts (JSON → Paraglide, JSON → ARB). `codegen:check` fails CI on drift.

**Phase 6 — Testing system.** Test pyramid, factories, Testcontainers or `supabase start` for integration, Schemathesis/OpenAPI contract run (optional, ADR), RLS tests via pgTAP, Playwright + axe, Flutter golden + integration tests, AI eval harness. Coverage gates (see `framework/standards/definition-of-done.md`).

**Phase 7 — Framework self-test.** A working baseline is supplied: `framework/scripts/selftest.mjs` + `framework/selftest-fixtures/` (28 checks covering the Svelte checker, edit guard and messages checker; run `node scripts/selftest.mjs` from the repo root after merging). Extend it for every guardrail you add (ESLint rules, RLS check, Stripe webhook, service-role-in-client, hard-coded strings). Create `docs/framework/FRAMEWORK-SELFTEST.md` and fixtures containing deliberately bad code (Svelte 4 syntax, `$effect` state-sync, `prisma-client-js`, service-role key in client code, missing RLS, unsigned Stripe webhook handler, hard-coded UI string). Run the hooks/lints/auditors against them and confirm each is **caught**. Fix any that are not. Include the output in your final report.

**Phase 8 — Report.** Summarise: what was added/merged, ADRs, verified versions, self-test results, remaining risks, and anything from `docs/02-GAP-ANALYSIS.md` you chose not to implement and why.

## 5. Decisions you must follow

**Python vs TypeScript for AI/RAG → TypeScript.** One language across web, API and agents; shared zod contracts; Vercel-friendly; first-class streaming into SvelteKit. Python is allowed only as an isolated, offline tool (bulk ingestion experiments, evaluation notebooks) behind an ADR. Details in `.claude/rules/ai-agents.md` and the `ai-agents-rag` skill.

**Prisma-first contracts.** Data shape and constraints live in `schema.prisma` (including `///` annotations). Everything else is generated or derived — never hand-duplicated. See `docs/01-PARADIGMS.md` §1.

**Shared messages.** One JSON per locale (`messages-enAU.json` first). The API returns stable error **codes**; the UI resolves codes to messages. No user-facing string literals in components. See `i18n-messages` skill.

**Authorization lives in the API; RLS is defence-in-depth.** Prisma connects with a privileged role and bypasses RLS, so NestJS guards/policies are the primary control; RLS is enabled on every exposed table anyway because Supabase clients, Realtime and Storage go through it.

## 6. Svelte guardrail package (the pain point I care most about)

Implement all of these:

1. `rules/svelte5.md` — runes only; bans `export let`, `$:`, `on:` directives, `<slot>`, `createEventDispatcher`, `$$props`, `$app/stores`; `$derived` for computed values; `$effect` only for side effects; stores only when shared across components or required by a library's API (Superforms).
2. ESLint `no-restricted-syntax` selectors for the legacy constructs plus `eslint-plugin-svelte` recommended rules.
3. `scripts/svelte-legacy-check.mjs` for template-level legacy syntax and the `$effect`-assigns-`$state` heuristic.
4. `svelte-auditor` agent that audits a directory and **fixes** drift, then re-runs checks until clean.
5. Hooks: fast checks after each `.svelte` edit; `svelte-check` at the Stop gate (toggle per-edit with `FRAMEWORK_SVELTE_CHECK_EVERY_EDIT=1`).
6. Three canonical components in `templates/svelte/`.
7. **Svelte MCP, used sparingly.** The Svelte team's `@sveltejs/mcp` exposes `list-sections`, `get-documentation`, `svelte-autofixer`, `playground-link` over MCP, **and the same three commands as a plain CLI** (`npx @sveltejs/mcp svelte-autofixer <file> --svelte-version <x.y.z>`). Prefer the CLI via Bash (no standing tool-definition tokens). Enable the MCP server only if I want interactive doc lookup. The SessionStart hook recommends it once when a Svelte project has no Svelte MCP configured. Verify the CLI flags against the installed version.

## 7. Ask me only if blocked

Ask (once, batched) only for things you cannot decide: hosting for long-running workers/websockets if the product needs them, target regions/data-residency (I am in Australia: default Sydney regions), whether the mobile app sells digital goods (App Store/Play billing rules), and multi-tenancy model if not obvious. Otherwise decide, record an ADR, and continue.

## 8. Definition of done for this task

- All phases complete; `pnpm verify` passes on the reference scaffold.
- Self-test fixtures are all caught.
- No existing framework file was silently overwritten.
- Final report delivered per Phase 8.

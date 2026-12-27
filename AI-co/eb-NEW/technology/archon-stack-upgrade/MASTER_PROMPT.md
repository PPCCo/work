# Upgrade this Claude Code framework for a new stack

You are a principal engineer maintaining this framework (skills, agents, commands, rules, hooks,
standards, patterns, scripts, templates, workflows). Upgrade it so that you can build, test and
ship applications on the stack below with high autonomy. This task changes the **framework**;
it does not build a product. A small reference slice is allowed to prove the framework works.

## Stack
pnpm monorepo | Node 26 LTS | TypeScript 6 strict | Hono 5 REST + @hono/zod-openapi | Zod |
Drizzle (stable) + Postgres | pg-boss | Redis (cache and rate limits only) | Better Auth +
@better-auth/sso | Resend | SvelteKit 3 on Cloudflare Workers, Tailwind 4, shadcn-svelte,
Superforms | Flutter | Railway | Cloudflare WAF, Tunnel, R2 | PostHog | Sentry | Pino |
GitHub Actions

Replaced: NestJS, Supabase, Prisma, Vercel. Find every reference to them. Remove it, or if other
projects in this framework still need it, scope it so it never loads for this stack. List what
you find before changing it.

## Ground rules
1. **No web search.** Read `upgrade-kit/refs/00-facts.md` first. Never write a version or API
   signature from memory. Confirm with `pnpm view`, installed types, CHANGELOGs and bundled
   docs. If you cannot confirm something, write `UNVERIFIED:` beside it and report it.
2. The refs record decisions and cautions. If installed code contradicts them, the installed
   code wins; record the difference in an ADR.
3. Existing Redis, CI/CD, SvelteKit, Flutter and Stripe skills and standards: **do not create
   new ones.** Audit and patch only where this stack contradicts them (SvelteKit 3, Redis eviction,
   Railway/Workers deploys, Stripe webhooks in Hono). Do not rewrite the Svelte runes rules.
4. Never weaken an existing guardrail, test or permission to make something pass.
5. Do not deploy, create paid resources, touch production, or push to a remote without my
   explicit approval. Never print or read secret values.

## How to work: Code Mode
If the `REPL` tool is available, Code Mode is on:
- use one script to search, filter and batch related reads, edits and independent checks
- return short summaries (counts, failing lines), not whole files or logs
- do not batch actions needing my approval (deploy, delete, push, migrate) into a script
- read a file fully before rewriting it
If `REPL` is not available, say so once, then work the same way with ordinary tools and subagents.
Do not try to enable it yourself. Do not make any framework component depend on it, because it
is experimental and works only in an interactive terminal.

Code Mode affects guardrails, so account for it:
- hooks still match the usual tool names; make command hooks check each part of a compound
  command (`cd x && git push`)
- add `Grep|Glob` to checks that restrict file searches
- set `"onFailure": "block"` on security hooks
- subagents with a `tools` list need `REPL` added to use it
- Bash deny rules match text and can be bypassed; rely on sandboxing and missing credentials
  for real limits

## Design principles for the framework
- **Enforce by the strongest mechanism available:** types and compiler > lint > hook > CI >
  rule > skill prose. If a machine can check it, do not only describe it.
- Keep always-loaded context small. `CLAUDE.md` is an index plus non-negotiables (aim for under
  150 lines). Rules are short and path-scoped. Skills load detail on demand.
- One owner per fact. Versions live in one file (`standards/versions.md`); others link to it.
- Every rule states what to do, what is banned, and how it is checked.

## Phases
Stop after Phase 0 for approval. After each later phase: run checks, commit locally, write a
short handoff to `docs/upgrade/STATUS.md`, and stop so I can start a fresh session.

### Phase 0: Audit and verify (no framework edits)
- Inventory components; map each to keep / patch / replace / remove; find conflicts and
  duplicate triggers.
- In a scratch directory, install the stack and prove: Hono 5 with @hono/zod-openapi and Better
  Auth; Drizzle with the Better Auth adapter; pg-boss transactional enqueue; SvelteKit 3 with
  Superforms, shadcn-svelte, Sentry and svelte-meta-tags on adapter-cloudflare; lint and check
  tools on the chosen TypeScript; OpenAPI to Dart generation.
- Report: results, version matrix, conflicts with refs, plan, questions.

### Phase 1: Standards and architecture
Turn `refs/01` to `04` into standards, path-scoped rules and patterns: `api-hono`, `contracts`,
`db-drizzle`, `jobs`, `redis-usage`, `auth`, `security`, `web-sveltekit3`, `observability`,
`infra`, `testing`. Add ADR template and initial ADRs for every "Decision" in refs.

Paradigms to make standard:
- contract-first, one `pnpm gen` command, drift check (refs/01)
- vertical slices with enforced layer boundaries; pure domain logic, I/O at the edges
- dependency injection by plain function arguments; adapters for every vendor (email, payments,
  storage, analytics)
- spec and acceptance criteria -> failing test -> code -> review
- RFC 9457 errors, idempotency, transactional outbox, expand/contract migrations
- tenancy and authorization in one policy layer
- feature flags with owner and removal date; trunk-based small changes

### Phase 2: Skills, agents, commands, templates
Reuse existing ones where possible. Each skill has a precise trigger description, steps,
a verification command and failure handling.
- Skills: `add-endpoint`, `change-schema`, `add-migration`, `add-job`, `add-email`,
  `add-auth-provider`, `configure-tenant-sso`, `add-web-page`, `add-mobile-screen`,
  `deploy-check`, `restore-drill`, `upgrade-dependency`
- Agents: planner, implementer, test-writer, security-reviewer, db-reviewer, contract-guardian.
  Reviewers are read-only and do not see the implementer's reasoning. Do not add agents that
  duplicate existing ones.
- Commands: `/feature`, `/verify`, `/audit-legacy`, `/security-review`
- Templates and 2-3 canonical examples per layer, taken from the compiled reference slice so
  they cannot rot: route, service, repository, policy, job, migration, form page, Flutter
  screen, and a test of each kind. Plus Dockerfile, Railway and Wrangler config, `env.ts`,
  workflows, PR template.

### Phase 3: Guardrails and hooks
- ESLint: layer boundaries, banned imports (NestJS, Prisma, Supabase, `$lib`, `$app/stores`,
  `$env/`, `lucide-svelte`), no `sql.raw`, no `console`, no floating promises, no `any`.
- `tsconfig`: `strict`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`.
- Post-edit hook: format and lint the changed file, fast and quiet. Typecheck and affected
  tests run at task end, not after every edit.
- Pre-tool hooks block: secret file reads, `drizzle-kit push` on non-local databases, edits to
  applied migrations or generated files, force push, production deploy or delete commands,
  `--no-verify`, adding `.skip` or `.only`.
- `scripts/audit-legacy`: scans for banned patterns in code **and** in framework files.
- **Prove each guard:** a fixture that violates it and a test showing it is blocked. A guard
  without a failing fixture is not done.

### Phase 4: Mobile
Apply `refs/05-mobile.md` to the existing Flutter skill. Ask me to confirm Flutter first.

### Phase 5: Testing system
| Level | Tool | Scope |
|---|---|---|
| Unit | Vitest, Flutter test | domain logic, validators, policies |
| Integration | Vitest + real Postgres and Redis containers | repositories, jobs, migrations |
| API | `app.request()` | status, schema, authz matrix, idempotency, limits |
| Contract | OpenAPI drift, breaking-change diff, schema fuzzing | server and clients agree |
| Component | Vitest browser mode, Flutter widget/golden | UI states |
| E2E | Playwright + axe; `integration_test` | critical journeys |
| Security | authz, injection, SSRF, webhook signature tests | abuse cases |
| Load | k6 | key endpoints, limiter behaviour |

Rules: a bug fix starts with a failing test; no network to third parties (fakes, plus separate
opt-in sandbox tests); deterministic time and data; no sleeps; OAuth and SSO tested against a
local Keycloak or mock OIDC provider; coverage floor 80% overall and 90% branch for auth,
payments and policy; consider mutation testing there. Never delete, skip or loosen a test to
go green; if a test seems wrong, explain and ask.

### Phase 6: Prove it
Build one slice end to end with only the new framework: sign-in, a tenant-scoped resource,
create form on web, list screen on mobile, a job that emails through the fake sender, tests at
every level, CI green, `docker build` succeeds. Fix the framework wherever you had to improvise.
Then have a fresh read-only agent review the framework for contradictions, stale references,
oversized context and unenforced rules.

## Definition of done (put this in the framework, for every future feature)
Acceptance criteria met; contracts regenerated with no drift; lint, types and tests pass;
authorization tests exist; errors and logs handled; migration safe to roll back or forward;
docs updated; no new `UNVERIFIED:` without a note. Report what was not run.

## Autonomy
Proceed without asking on reversible local work. Ask before: new runtime dependency, breaking
contract or schema change, weakening a security control, anything costing money, anything
touching production. After two failed attempts at the same problem, stop and report evidence.

## Start now with Phase 0.

# Development paradigms and strategies (framework-level)

These are the cross-cutting strategies Claude must follow when writing application code. Each has a **mechanism** (how it is enforced), because advice alone drifts.

## 1. Prisma-first contract pipeline (single source of truth)

```
schema.prisma  (shapes, constraints via /// annotations)
   │  prisma generate
   ├─► zod entity schemas      packages/contracts/generated/   (never hand-edited)
   │        │ compose with pick/omit/extend
   │        ▼
   │   API contracts           packages/contracts/src/*.ts     (hand-written, small, composed)
   │        │ createZodDto
   │        ▼
   │   NestJS DTOs + ZodValidationPipe + ZodSerializerInterceptor
   │        │ @nestjs/swagger + cleanupOpenApiDoc
   │        ▼
   │   openapi.json            (committed, deterministic)
   │        ├─► orval → TS client (+ zod response schemas) for web
   │        └─► Dart client generator for Flutter
   └─► Superforms: form schemas = contract schemas (client + server validation)
```

Rules:
- **Three layers of schema, no more:** *entity* (generated from Prisma), *contract* (what crosses the wire; composed from entities), *form* (contract, possibly refined for UX). Never write a fourth.
- Generated directories are read-only to Claude (PreToolUse hook blocks edits). Change the source, re-run `pnpm codegen`.
- `pnpm codegen:check` regenerates and fails on `git diff` — runs in the Stop gate and CI.
- Constraints that Prisma cannot express (cross-field rules, regex, business limits) live as **named refinements** in `packages/contracts/src/refinements.ts`, imported by both API and forms.
- Never validate the same rule twice in different code. Never trust client validation; the API always parses.
- Money = integer minor units + ISO currency. IDs = branded types at the contract layer.

## 2. Messages as data (i18n from day one)

- One file per locale: `packages/i18n/messages/messages-enAU.json` (ICU MessageFormat, nested keys, `domain.feature.element` naming).
- The **API never returns user-facing prose**. It returns RFC 9457 problem+json with a stable `code` (e.g. `auth.invalid_credentials`) and structured `params`. The UI maps `code → message key`.
- Build step compiles JSON → Paraglide (web) and JSON → ARB (Flutter). A check script enforces key parity and placeholder parity across locales and flags unused keys.
- Lint: no string literals in Svelte markup or Dart widgets except in the allowlist (test ids, CSS classes).
- Locale files use the compact name you asked for (`enAU`); a small map converts to BCP-47 (`en-AU`) for `Intl`, Paraglide and Flutter.

## 3. Feature-sliced, boundary-enforced architecture

- Organise by **feature** (`billing`, `profiles`, `documents`), not by technical layer, in API, web and mobile.
- Domain logic is framework-free TypeScript/Dart (pure functions, easy to unit test). Controllers/routes/widgets are thin adapters.
- Enforce import boundaries with `dependency-cruiser` (or ESLint boundaries): `web` and `mobile` may import `contracts` and `i18n`, never `db` or `api` internals; `api` may import `db` and `contracts`; nothing imports another feature's internals.

## 4. Server-authoritative, thin-client

- Default: **SvelteKit server is the BFF.** `+page.server.ts` / actions call NestJS through the generated client using the user's token held in httpOnly cookies. The browser never holds API tokens beyond the Supabase session cookie and never calls NestJS directly (except streaming endpoints, via a documented exception).
- Flutter calls NestJS directly with the Supabase JWT.
- Every authorization decision happens in NestJS (guard + policy). RLS is defence-in-depth for anything reaching Postgres through Supabase APIs.
- Escape hatch: ADR if a feature needs direct browser→API calls.

## 5. Spec → tests → implementation

For each feature: (1) acceptance criteria in `specs/<feature>.md` (Given/When/Then, includes a11y, i18n, security, error cases); (2) failing tests first for domain logic and API contract; (3) implementation; (4) e2e for the critical journey. Claude must show a red→green run for domain and API tests.

## 6. Secure by construction

- **Parse, don't validate** at every boundary (HTTP, env, webhooks, LLM output, queue messages, `localStorage`).
- Deny-by-default: global auth guard with explicit `@Public()`; RLS on every table; CSP strict; CORS allow-list.
- Validated config: `env.ts` with zod; the app refuses to boot on missing/invalid config. `PUBLIC_` variables are an explicit allow-list.
- Least privilege: separate DB roles for migrations, app runtime, and read-only analytics; service-role key only in server runtime of the API.

## 7. Errors as a taxonomy

Typed domain errors (`NotFound`, `Conflict`, `Forbidden`, `Validation`, `RateLimited`, `Upstream`) → one exception filter → problem+json with `code`. Client has one error-presenter component. No `catch (e) { console.log(e) }`.

## 8. Idempotency and the outbox pattern for money and side effects

Webhooks: verify signature → insert event id into `processed_events` (unique) in the same transaction as the effect → ack. Outbound emails/notifications/Stripe calls from a transactional outbox, with idempotency keys. Assume at-least-once delivery everywhere.

## 9. Expand / contract migrations

Never break running code with a migration. Add (expand) → deploy code that writes both → backfill → switch reads → remove (contract) in a later release. Applied migrations are immutable (hook-protected).

## 10. Trunk-based, small PRs, preview-first

Every PR gets a Vercel preview, a Supabase branch/ephemeral DB where practical, and runs the full gate. Feature flags for incomplete work. Conventional Commits; Changesets for shared packages.

## 11. Accessibility, SEO and performance as acceptance criteria

WCAG 2.2 AA, axe in Playwright on every route, keyboard-only e2e for critical flows, Lighthouse CI budgets (LCP, CLS, INP, JS size), structured data and metadata checked in tests — not afterthoughts.

## 12. Observability-driven

Structured logs (pino, redaction), request ids propagated web→API→DB→AI calls, OpenTelemetry traces, Sentry for web/API/Flutter, health + readiness endpoints, SLO-style alerts. Every new endpoint ships with a log/trace/metric story.

## 13. Agent-ops paradigms (how Claude itself works)

- **Guardrails-as-code hierarchy**: types > lint > hooks > tests > rules > prompts.
- **Golden-path scaffolds**: new feature = copy from `templates/` and canonical examples, not invent.
- **Plan → implement → verify loops**; a Stop gate runs checks so Claude self-corrects before finishing.
- **Subagents for isolation** (audits, reviews) so the main context stays small; **worktrees** for parallel features.
- **Deterministic first**: if a script can do it (codegen, formatting, bulk edits, audits), Claude writes/runs the script (ideally via Code Mode) instead of hand-editing 40 files.
- **Model routing**: stronger model for architecture/security review, faster model for mechanical edits and test writing.
- **Docs on demand**: use Context7 or official docs lookups for library APIs rather than relying on memory; Svelte via the CLI autofixer/docs.

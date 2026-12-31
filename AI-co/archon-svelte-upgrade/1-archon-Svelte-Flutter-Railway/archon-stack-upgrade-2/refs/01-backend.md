# Backend: Hono, contracts, Drizzle, jobs, Redis

## Hono 5
- ESM only; `"type": "module"`; TS `moduleResolution` bundler or nodenext.
- Runtime adapters come from `@hono/*` packages. `hono/cloudflare-pages` is gone.
- Removed: `app.fire()`, `app.mount()`, `req.matchedRoutes`, `req.routePath`.
- Signed cookies from Hono 4 no longer verify. Non-Error throws now reach `onError`.
- Ban: Express/Nest idioms, decorators, Hono 4 import paths, `require`.

## Layering (vertical slices)
`src/modules/<feature>/{routes,service,repository,policy}.ts`
- routes: HTTP only, `createRoute` + `app.openapi`
- service: business rules; no Hono `Context`
- repository: the only place that imports Drizzle
- policy: authorization decisions; every service method calls one
Enforce these imports with ESLint boundaries, not prose.

## Contract pipeline (single source of truth)
- `packages/contracts`: hand-written pure Zod. **Source of truth for API shapes and validation.**
  Isomorphic: no Drizzle, Node or secret imports.
- `packages/db`: Drizzle schema. Source of truth for storage.
- A type-level test per entity fails when the two drift. Do not ship table-derived schemas to
  the client: it bundles the ORM and exposes internal columns.
- `pnpm gen`: contracts + routes -> `openapi.json` -> TS types (openapi-typescript), typed
  client (openapi-fetch), Dart client. Generated files are committed, never hand-edited.
- CI: run `pnpm gen`, fail on any diff; fail on breaking spec changes (e.g. oasdiff).
- Superforms imports the same Zod from contracts.
- Cross-platform rules (Dart cannot import Zod): keep constraints expressible in JSON Schema;
  put shared valid/invalid examples in JSON and run them against Zod and Dart validators.
- No Hono RPC (`hc`): one contract mechanism only.

## API rules
- Prefix `/api/v1`. Versioning matters because installed mobile apps cannot be force-updated.
- Errors: RFC 9457 `application/problem+json`, stable `code`, request id, no stack traces.
- Cursor pagination with a maximum page size. Body size limits. Request timeouts.
- `Idempotency-Key` on non-idempotent writes, stored in Postgres.
- Response schemas are allow-lists; never return a DB row directly.
- Env parsed by Zod once at boot; the process exits on invalid config.

## Drizzle and Postgres
- `drizzle-kit generate` + reviewed SQL + `migrate`. Never `push` outside a throwaway database.
- Never edit an applied migration. Expand, backfill, contract for breaking changes.
- Run migrations as a pre-deploy step, not at app start in every replica.
- Parameterized queries only; `sql.raw` banned by lint.
- Every foreign key indexed; explicit `onDelete`; constraints in the database, not only in Zod.
- `timestamptz` in UTC; money as integer minor units.
- Explicit pool size, statement timeout and lock timeout.

## Jobs: pg-boss on Postgres (replaces BullMQ)
Why: BullMQ needs `noeviction` plus persistence; your Redis is an evicting, disposable cache.
- Enqueue in the same transaction as the business write (outbox). Verify pg-boss's API for
  passing your transaction before writing the helper.
- Separate worker process from the same image. Graceful shutdown on SIGTERM.
- Handlers idempotent; bounded retries with backoff; dead-letter queue with alerting.

## Email
- `EmailSender.send({to, subject, react|html, idempotencyKey})`; Resend behind it; a fake in tests.
- Only the worker sends. Daily cap reached -> reschedule after the UTC day resets, and alert.
- Keep priority capacity for auth mail over marketing.
- Send from a subdomain such as `mail.example.com` with SPF, DKIM, DMARC.
- Verify webhook signatures; suppress bounced and complained addresses.

## Redis (cache and rate limits only)
- `maxmemory` set, `allkeys-lru`, no persistence. Losing it must never lose data or log users out.
- Private network only, password required, TTL on every key, namespaced keys.
- Rate limits keyed by user, org or API key, falling back to IP.
- Redis down: auth, password reset and costly endpoints fail closed; public reads fail open
  with an alert.

## Logging
Add Pino (not built into Hono). Request id propagated to jobs. Redact authorization, cookies,
tokens, passwords, emails. `/healthz` (process) and `/readyz` (dependencies).

## Webhooks (Stripe, Resend)
Verify the signature over the raw body before parsing; store event id for dedupe; return fast
and process in a job.

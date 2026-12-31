---
paths:
  - "**/*.test.ts"
  - "**/*.spec.ts"
  - "**/*_test.dart"
  - "e2e/**"
  - "**/test/**"
  - "supabase/tests/**"
---

# Testing rules

## Pyramid and tooling
| Layer | Tool | Scope |
|---|---|---|
| Unit | Vitest | Pure domain logic, policies, mappers, refinements |
| Component | Vitest browser mode (+ `vitest-browser-svelte`) or Testing Library | Svelte components: props, events, a11y roles, states |
| API/integration | Vitest + supertest + real Postgres (Testcontainers or `supabase start`) | Controllers → services → Prisma; auth, tenant isolation, errors |
| Contract | OpenAPI drift check; optional Schemathesis | API matches `openapi.json`; clients compile |
| DB/RLS | pgTAP (`supabase test db`) | Every policy: allow, deny, anon, cross-tenant |
| E2E | Playwright (+ `@axe-core/playwright`) | Critical journeys; run against preview/local stack |
| Mobile | `flutter test` (unit/widget), goldens (`alchemist`), `integration_test` / Patrol / Maestro | |
| AI | Vitest eval suites | Tool-call correctness, retrieval quality, injection resistance, regression datasets |

## Rules
- **Test behaviour, not implementation.** Query by role/label (`getByRole`), not CSS/test-ids unless unavoidable.
- Every bug fix starts with a failing regression test. Every endpoint tests: success, validation error, 401, 403/other-tenant, and idempotent replay where applicable.
- Domain/API features: write tests first and show the red run before implementing.
- No sleeps; use auto-waiting/`expect.poll`. No test depends on order or shared mutable state; each test owns its data (factories in `packages/testing`).
- Mock only at system boundaries (network, clock, LLM, Stripe). Never mock the database for integration tests. LLM tests use recorded fixtures + a small live eval suite run on demand.
- Stripe: use test mode, `stripe-mock`/fixtures for unit tests, signed fixture payloads for webhook tests (including bad signature and replay).
- Playwright: one e2e per critical journey (sign-up/login, core create/edit flow, checkout, account deletion), run `axe` on every route visited, include a keyboard-only path for forms, run in Chromium + WebKit (+ mobile viewport).
- Snapshot tests only for small, stable output. Never snapshot generated files.
- Coverage gates (see `standards/definition-of-done.md`): meaningful thresholds on domain/policy code; do not chase 100% with trivial tests. Critical logic (billing, permissions) may add mutation testing (Stryker).
- Flaky test = bug: quarantine with an issue link within a day, fix within a week.
- A feature is not done until its tests pass **in CI**, not only locally.

---
name: testing-strategy
description: Plan and write the right automated tests (unit, component, API/integration, RLS pgTAP, contract, Playwright e2e + axe, Flutter, AI evals) for a feature, including test data, CI wiring and coverage gates. Use when starting a feature's test plan, adding tests, or fixing flaky tests.
---

# Testing strategy

Rules: `.claude/rules/testing.md`. Examples: `templates/nestjs/profiles.example.spec.ts`, `templates/e2e/a11y-and-journey.example.spec.ts`.

## Test plan template (put in the feature spec)
| Behaviour / risk | Layer | Test | Exists |
|---|---|---|---|
| Domain rule X | unit | `domain/x.test.ts` | |
| Endpoint validation, auth, tenant isolation | API | `*.spec.ts` (supertest + real DB) | |
| RLS policy | pgTAP | `supabase/tests/*.sql` | |
| Component states + a11y roles | component | `*.svelte.test.ts` | |
| Critical journey + axe + keyboard | e2e | `e2e/*.spec.ts` | |
| Mobile screen | widget/golden/integration | `test/` | |
| AI behaviour/injection | eval | `packages/ai/evals` | |

## Infrastructure to create once (Phase 6)
- `packages/testing`: factories (`seedProfile`, `seedOrg`), JWT signer for tests, DB reset/transaction helpers, Stripe signed-payload builder, fake clock, LLM fixture player.
- Vitest workspace config per package; `unplugin-swc` for Nest; browser-mode config for components.
- Playwright: global setup logging in seeded users to storage states; projects for Chromium/WebKit/mobile viewport; trace on first retry; against `supabase start` + local API/web.
- Coverage: `v8` provider; thresholds on domain/policy folders; report in CI; ratchet upward.
- Optional: Stryker on billing/permissions; Schemathesis nightly against `openapi.json`.

## Procedure for a feature
Spec acceptance criteria → test plan table → write failing tests (show red) → implement → green → add e2e → run `/verify`. For bugs: failing regression test first.

## Flakiness
Fix root cause (awaiting conditions, isolating data, fixed clock). Never add arbitrary timeouts or retries to mask races.

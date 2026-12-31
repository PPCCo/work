# Definition of Done

A change is done only when **all** apply (CI enforces what it can):

**Correctness & tests**
- [ ] Acceptance criteria met; spec updated.
- [ ] Tests at the right layers (see `rules/testing.md`); bug fixes have a regression test.
- [ ] Coverage: ≥ 80% lines/branches on touched domain/policy/service code (not a global vanity number); critical logic (billing, permissions) ≥ 90% or mutation-tested.
- [ ] e2e for each new critical journey; axe: zero serious/critical violations.

**Quality gates**
- [ ] `pnpm verify` green: lint, typecheck, svelte-check, `svelte-legacy-check --strict`, messages check, codegen drift, unit/API/RLS/e2e, Flutter analyze/test (when touched).
- [ ] No `any`, no ignore-comments without justification, no TODO without an issue link.

**Security & privacy**
- [ ] `security-reviewer` run on the diff; Critical/High resolved.
- [ ] New tables: RLS + pgTAP; tenant scoping tested.
- [ ] No new secrets/PII in logs; data-flow doc updated if a new third party receives data.
- [ ] New dependencies vetted and recorded.

**Product quality**
- [ ] i18n: no literals; all locales updated; error codes mapped.
- [ ] Accessibility (WCAG 2.2 AA) and SEO checks for new public pages; Lighthouse budgets pass.
- [ ] Loading/empty/error states; responsive; keyboard operable.

**Operability**
- [ ] Logs/traces/metrics for new critical paths; feature flag if incomplete; migration is expand/contract and reversible plan documented.
- [ ] Docs/ADR updated; OpenAPI diff reviewed for breaking changes.

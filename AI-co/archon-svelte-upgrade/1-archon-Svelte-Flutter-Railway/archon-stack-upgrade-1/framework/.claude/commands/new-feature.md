---
description: Implement a feature end-to-end (spec → schema → contracts → API → web → mobile → tests → audits)
argument-hint: <feature description>
allowed-tools: Bash, Read, Edit, Write, Grep, Glob, Agent
---

Feature: $ARGUMENTS

Follow this workflow; keep each step small and verified.

1. **Spec**: write `specs/<feature>.md` — user stories, acceptance criteria (Given/When/Then) including authorization, tenant isolation, validation, a11y, i18n, SEO, error states, analytics/logging. List open questions; decide sensible defaults and note them.
2. **Plan**: files per layer; migrations (expand/contract); contract changes; message keys; test plan per layer. Reuse templates/canonical examples.
3. **Schema**: edit `schema.prisma` (+ `///` contract annotations), create migration with RLS in the same migration, add pgTAP tests. Run `db-rls-reviewer`.
4. **Contracts & codegen**: `pnpm codegen`; compose request/response contracts; add message keys to `messages-enAU.json` (all locales).
5. **API**: tests first (red), then module/controller/service/policy; error codes; run `pnpm check:api`.
6. **Web**: routes/load/actions with Superforms + generated client; components per `rules/svelte5.md`; run `svelte-auditor`.
7. **Mobile** (if in scope): follow `skills/flutter-feature`.
8. **Tests**: `test-engineer` fills gaps (component, e2e + axe, keyboard path).
9. **Audits**: `/audit-security`, `a11y-seo-auditor` for new pages, `contract-guardian`.
10. **Verify**: `/verify` must be green. Summarise what shipped, decisions (ADRs), and follow-ups.

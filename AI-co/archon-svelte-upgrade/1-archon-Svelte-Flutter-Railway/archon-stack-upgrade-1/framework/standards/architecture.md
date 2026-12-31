# Reference architecture and repo layout

```
.
├─ apps/
│  ├─ web/            SvelteKit (BFF; calls API via generated client)
│  ├─ api/            NestJS (authorization, business logic, Stripe webhooks, AI endpoints)
│  └─ mobile/         Flutter
├─ packages/
│  ├─ db/             schema.prisma, prisma.config.ts, migrations, seed, generated client (read-only)
│  ├─ contracts/      generated/ (zod entities, read-only) + src/ (composed API contracts, refinements)
│  ├─ i18n/           messages/messages-enAU.json (+ locales), locales.ts, build scripts → Paraglide + ARB
│  ├─ ai/             model registry, agents, rag, guards, evals (TypeScript)
│  ├─ testing/        factories, JWT/Stripe/LLM test kits
│  └─ config/         eslint, tsconfig, prettier shared configs (incl. Svelte guardrails)
├─ supabase/          config.toml, seed, tests/ (pgTAP), edge functions (if any)
├─ specs/             per-feature specs (acceptance criteria)
├─ docs/              framework/ (ADRs, verified versions, selftest), privacy/data-flows.md
├─ scripts/           svelte-legacy-check.mjs, check-messages.mjs, codegen orchestration
├─ standards/  templates/  .claude/
└─ .github/workflows/ CI/CD
```

## Dependency rules (enforced by dependency-cruiser)
`web → contracts, i18n, ai(types only)` · `api → db, contracts, ai, config` · `mobile → generated Dart client + ARB` · `contracts → (nothing but zod)` · features never import other features' internals.

## Runtime topology
Browser → SvelteKit (Vercel, syd1) → NestJS (Vercel function or persistent host per ADR) → Postgres (Supabase, ap-southeast-2) ; Redis (HTTP/Upstash or persistent) ; Stripe webhooks → API ; Flutter → API directly with Supabase JWT ; AI providers called only from the API/server runtime.

## Environment matrix
| | local | preview | staging | prod |
|---|---|---|---|---|
| Supabase | CLI | branch/ephemeral | project | project |
| Stripe | test | test | test | live |
| Redis | local/Upstash dev | dev | staging | prod |
| Data | seeded | seeded | anonymised | real |

# VERSIONS_AND_FACTS.md

Research snapshot taken **2026-12-19** from official docs, changelogs and release pages. Your Claude Code has no WebSearch, so this file is the baseline it starts from. It is a starting point, not a pin: Phase 0 of the prompt makes Claude re-verify every version against the package registries before writing any rule.

Confidence tags: **[V]** seen in an official or primary source during this research. **[S]** secondary source (blog or aggregator). **[?]** could not confirm; Claude must verify locally.

---

## 1. Frontend: Svelte / SvelteKit

- **SvelteKit 3 exists** [V]. The release candidate shipped Sept 2026 and the migration guide now lives on the main svelte.dev docs, so it is probably stable [S]. Confirm with `npm view @sveltejs/kit dist-tags`.
- SvelteKit 3 breaking changes [V]:
  - `svelte.config.js` is no longer read. All config goes into the `sveltekit({...})` plugin call in `vite.config.ts`.
  - `$lib/foo` becomes the Node subpath import `#lib/foo.js` (explicit file extensions required).
  - `$app/stores` is removed. Use `$app/state`.
  - `$app/environment` and `$env/*` become `$app/env` and `$app/env/private` / `$app/env/public` [S].
  - `tsconfig.json` extends `$app/tsconfig` instead of `./.svelte-kit/tsconfig.json`.
  - Param matchers move to `src/params.ts` [S].
  - Shallow routing uses `goto` with a `shallow` option instead of `pushState`/`replaceState` [S].
  - `csrf.trustedOrigins` replaces `csrf.checkOrigin` [S].
  - Error boundaries work because Svelte 5 is required.
- SvelteKit 3 minimums [V, but sources disagree on the Svelte patch]: Node 22.17, TypeScript 6, Svelte 5.56.4 to 5.57.1, Vite 8.0.12 (Rolldown), `@sveltejs/vite-plugin-svelte` 7. Read the exact peer ranges from the installed package.
- Migration command: `npx sv migrate sveltekit-3`. Upgrade to the latest 2.x first and fix its deprecation warnings.
- **Remote functions** (`*.remote.ts`: `query`, `query.batch`, `form`, `command`, `prerender`) are stable in v3 [V/S]. They validate input with Standard Schema (Zod 4 and Valibot both qualify). `form` gained schema support, `input`/`issues` properties, and programmatic validation (kit 2.42 to 2.46). File uploads can be streamed (kit 2.49). **Auth guards must be written inside each remote function**; a remote function is a public endpoint.
- `sv` CLI [V]: `sv create --add ...`, `sv add` (official add-ons include `ai-tools`, `better-auth`, `vitest`, `paraglide`, `tailwindcss`, `playwright`, `eslint`, `prettier`, `storybook`, and others). Community add-ons are experimental and unreviewed, so **never use them without review**.
- TanStack Query for Svelte **v6 is runes-based** [S].
- Skeleton v5 exists [S]. shadcn-svelte, bits-ui, LayerChart and TanStack Table are the common stack [S].

### Svelte MCP and AI tooling [V]
- Package `@sveltejs/mcp`. Local (stdio): `npx -y @sveltejs/mcp`. Remote: `https://mcp.svelte.dev/mcp`.
- Claude Code install (stdio): `claude mcp add -t stdio -s project svelte npx -y @sveltejs/mcp`.
- Tools: `list-sections`, `get-documentation`, `svelte-autofixer`, `playground-link`.
- **The same package works as a plain CLI with no MCP and no tool-schema token cost.** Subcommands: `list-sections`, `get-documentation <section>`, `svelte-autofixer <file-or-code>`. The autofixer is designed to be run in a loop until it reports no issues or suggestions. **This is the cheapest integration: use the CLI via Bash in hooks and skills, and keep the MCP server optional.**
- The docs also publish llms.txt variants (`https://svelte.dev/docs/ai/llms.txt`, `https://svelte.dev/docs/kit/...` and so on), an AGENTS.md template, and subagent guidance. `sv add ai-tools` is the official add-on that wires these into a project.

## 2. Backend

### NestJS 12 (released 2026-08-27) [V]
- Core packages are ESM-first. CommonJS apps still work through `require(esm)`.
- Node >= 20.19 or >= 22.12. TypeScript 6. `nest upgrade` migrates v11 to v12 and does **not** convert to ESM, Vitest or oxlint.
- `nest new` asks CJS or ESM. **ESM projects default to Vitest and oxlint**; CJS projects keep Jest and ESLint. Jest 30 can only `require()` the ESM packages on Node 24.9+.
- **First-class Standard Schema validation** in `@Body`, `@Query`, `@Param` and in serialization. Zod 4 qualifies; Joi must be v18 or later.
- Rspack replaces webpack (`--builder rspack`). New official `@nestjs/observe` SDK for observability. GraphQL Playground becomes GraphiQL. NATS client v3. Lifecycle hook ordering changed.
- Known rough edges [S]: AWS Lambda needs `--experimental-require-module`, path aliases can break under ESM, and Fastify middleware exceptions can hang.

### Prisma [V]
- **Prisma 7** is the GA line (7.10.0 seen, Aug 2026). It is Rust-free and has `prisma.config.ts`. Driver adapters are required (for example `@prisma/adapter-pg`). The client is generated into your own source tree via the `prisma-client` generator with an explicit `output`. Minimum Node and TypeScript were raised. Mapped enums are supported.
- **Prisma 8 is a release candidate** (ground-up TypeScript rewrite: contract-based models, new query API, TypeScript migrations). As of the 2026-12-04 changelog it was still RC (`8.0.0-rc.26` to `rc.28`), and the changelog said GA was "expected October 2026", which has slipped. **`npm install prisma` currently installs the 8 RC**, and Prisma 7 is `prisma@prev`. Release candidates break between each other and need one-time database "signing" upgrades.
- Prisma 7 gets bug and security fixes for 18 months after 8.0 GA.
- **Framework decision: pin `prisma@7` and `@prisma/client@7` (exact versions) and never run bare `npx prisma` or `npm i prisma`. Revisit Prisma 8 by ADR after GA.** `@prisma/prisma7` allows side-by-side installs later.
- Prisma does not generate OpenAPI by itself. The pipeline in the prompt builds that bridge.

### Supabase [V]
- New API keys: `sb_publishable_...` (replaces `anon`) and `sb_secret_...` (replaces `service_role`). The legacy JWT-based keys are deprecated and projects restored after 2025-11-01 no longer have them.
- **JWT signing keys**: asymmetric (ES256 / RSA) via JWKS at `<project>/auth/v1/.well-known/jwks.json`. Verify tokens in NestJS with `jose` `createRemoteJWKSet` and `jwtVerify` with the issuer pinned. Never ship the legacy shared JWT secret.
- Secret keys are sent in the `apikey` header only, never as `Authorization: Bearer` for a user.
- Edge Functions environment exposes `SUPABASE_PUBLISHABLE_KEYS` and `SUPABASE_SECRET_KEYS` (JSON, named keys).
- **Prisma connects as a database role that bypasses RLS.** RLS therefore does not protect NestJS/Prisma queries. See the prompt's data-access decision.
- Region: use `ap-southeast-2` (Sydney) for AU data residency [?: confirm availability].
- `[?]` `supabase.auth.getClaims()` vs `getUser()` semantics in the current `@supabase/ssr`: read the installed package types and docs, then record the rule.

## 3. Schemas, codegen, testing

- **Zod 4** [V]. Superforms' Zod 4 adapter exists (`zod4` / `zod4Client`; the package also changed its default `zod` export in later versions [?]). Check the installed `sveltekit-superforms` exports. Latest seen: 2.30.x.
- **Orval 8.52.0** (2026-12-05) [V]. Requires **Node >= 22.18**. Zod v4 is the default for `@orval/zod` since 8.19.
- **Orval security: critical CVEs** (import-time RCE via crafted OpenAPI defaults and names, fixed in 8.21.0; generation-time SSRF and file inclusion via `$ref`, fixed in 8.22.0) [V]. Guardrails: pin >= 8.22, generate **only from a local spec file** produced by our own build, never from a remote URL or third-party spec, and run generation in CI with no secrets.
- Orval does **not** auto-call `schema.parse` before sending requests [V]. Add validation in the API wrapper.
- **Vitest 4** (Oct 2025) [V]: Browser Mode stable via separate provider packages (`@vitest/browser-playwright`), imports from `vitest/browser`, visual regression via `toMatchScreenshot`, Playwright traces, and `expect.schemaMatching` (Standard Schema). Check for a newer 4.x or 5 locally [?].
- Playwright: current version [?], so resolve with `npm view @playwright/test version`. Pair it with `@axe-core/playwright` for accessibility.
- Vitest for unit, component (browser mode) and API tests. Playwright for e2e and a11y. Schemathesis (Python, property-based tests from the OpenAPI spec) is a strong contract-test addition [S].

## 4. Mobile: Flutter [V]
- Stable: **Flutter 3.50 / Dart 3.14** (2026-11-11). Quarterly cadence: 3.41 (Feb), 3.44 (May), 3.47 (Aug), 3.50 (Nov).
- **3.44 started decoupling Material and Cupertino** from the core framework (separate packages) and made Impeller the default on Android [S]. Do not assume `package:flutter/material.dart` is the final home of design widgets. Check the migration notes in the installed SDK.
- Tooling for agents [S]: Flutter MCP server (`dart mcp-server`), agent skills, agentic hot reload, Widget Previewer (stable).
- `[?]` State-management and routing package picks (Riverpod, go_router, freezed or dart_mappable, dio). Verify the latest versions with `dart pub outdated` and `flutter pub add`, which resolve against pub.dev without WebSearch.
- Orval does not emit Dart. Use an OpenAPI Dart generator (openapi-generator `dart-dio`, or `swagger_parser`) [?: compare in an ADR; supply-chain-review whichever is chosen].

## 5. AI and payments

- **Vercel AI SDK 7 is current; 6 is supported; 5 is deprecated**. AI Gateway stops accepting AI SDK 5 requests on 2027-01-08 [V]. AI SDK 6 introduced the `ToolLoopAgent` abstraction.
- Anthropic: `@anthropic-ai/sdk` (TypeScript), also a tool runner (`BetaToolRunner`) and Claude Agent SDK. Current model IDs follow the pattern `claude-<family>-<n>-<m>`. **Never hard-code model IDs**; read them from config or env, and verify them against the Models API at build time.
- **Stripe API versions now use named releases**: `2026-03-25.dahlia`, `2026-06-24.dahlia`, `2026-10-28.endive` [V]. Pin the API version in the SDK client and the webhook endpoint, and upgrade the SDK and webhook version together. Use Checkout Sessions and Payment Element; never legacy Charges, Sources or Tokens.
- Kimi (Moonshot) exposes an OpenAI-compatible API [?: confirm the base URL and model names locally from provider docs supplied by the user].

## 6. Claude Code "Code Mode" [V]
- Experimental, **opt-in, off by default**, announced 2026-11-12. Claude writes JavaScript that makes several tool calls (including MCP tools) in one step and reads back only what it needs. Ctrl+O shows the code in the transcript viewer.
- The tool that runs the code is named `REPL`. A `PreToolUse` hook matching `REPL` can read the code from `tool_input.code`.
- In auto mode a classifier reviews each piece of code rather than each tool call. Passing `--tools` with tool names stops it starting. `UserPromptSubmit` hooks also run on code output.
- Best for: repeated change across many files, filtering large search results, MCP-heavy workflows. It does not change auth or audit layers; it changes how much output reaches the model.
- `[?]` I could not confirm the exact enabling switch (flag or setting name). Claude Code must read `claude --help`, `/help` or its own settings docs, or ask the `claude-code-guide` agent, and record the answer in `docs/framework/code-mode.md`.

## 7. Open questions Claude must settle locally (no web)
1. SvelteKit 3 stable? Exact peer ranges.
2. Superforms version and whether it supports SvelteKit 3 and Zod 4 (`npm view sveltekit-superforms peerDependencies`).
3. Prisma 8 GA status (`npm view prisma dist-tags`).
4. Latest Vitest, Playwright, Tailwind, shadcn-svelte, bits-ui, TanStack Query/Table, LayerChart, Tiptap versions.
5. Whether the Prisma-to-Zod generator you choose supports Prisma 7's `prisma-client` generator.
6. Flutter package choices (see section 4).
7. How to enable Code Mode.

# Mission: move Archon from Flutter + Railway to React Native + Northflank

You are a Claude Code framework architect working inside **Archon**, our framework of skills, agents, commands, rules, hooks, standards, patterns, scripts, templates and workflows for autonomous full-stack development.

Outcome: a project built with Archon after this change uses React Native (Android and iOS) and Northflank, produces secure and well-tested code by default, and never drifts back to Flutter, Railway or legacy APIs.

## Stack

- Mobile: React Native via Expo (new, replaces Flutter)
- Web: SvelteKit (SSR/SPA)
- API: Hono (REST/SSE), hosted on **Northflank** (new, replaces Railway)
- Edge: Cloudflare (WAF, DNS, caching, rate limiting)
- CI/CD and data: GitHub Actions, Postgres, Redis
- External LLM/embedding providers when needed

Archon already covers the technologies other than React Native and Northflank. Touch their standards only where this migration or a new major version makes them wrong or incomplete.

## Decisions already made

- Expo (current stable SDK), development builds, Expo Router, New Architecture, TypeScript strict.
- Northflank is driven by the **CLI through small custom skills**. Do not add the Northflank MCP server, do not install the official Northflank skill, and do not run `nf agent setup` (it installs both). The MCP and the full skill cost too many tokens for routine work.
- Flutter and Railway content is **archived with Archon's existing archive skill**, not deleted.

## Working without web search

You have no WebSearch. `archon-migration/reference/` holds facts verified on 29 December 2026. Treat it as newer than your training data, and read each file before the phase that uses it.

For anything the pack does not cover, use in this order:

1. `npm view <pkg> version dist-tags time peerDependencies engines`
2. Installed package types, READMEs and changelogs in `node_modules`
3. `northflank <command> --help` and `northflank command-overview`
4. `npx expo-doctor` and `npx expo install --check`

If none of these settles a fact, do not write it as fact. Mark it `UNVERIFIED:` in the artifact, state how to check it, and list it in your final report. Never invent a CLI flag, config key, template field or API.

Where the pack and the tool on this machine disagree, the tool wins. Report the difference.

Store the durable parts of the pack inside Archon as version-stamped reference files that the new skills load only when needed, so future sessions have them after `archon-migration/` is removed.

## Autonomy and stop points

Work through all phases without asking for approval between them. Create a branch and commit at the end of each phase. Do not push or merge.

Stop and ask only before:

- running anything that changes a real cloud resource, store listing or production data
- anything needing a login, secret or payment (ask me to do the login myself)
- a change that would remove a capability or weaken a guardrail Archon has today

## Phase 0: audit before editing

1. Read Archon's entry points, conventions, directory layout, archive skill, hooks, settings and existing tests. Follow Archon's conventions over the layout examples in this prompt.
2. Find every Flutter, Dart and Railway reference, including indirect ones: agent descriptions, command routing, stack detection, permission lists, hook matchers, CI templates, environment variable names.
3. Run Archon's existing tests or validators and record the baseline.
4. Check that Claude Code features you plan to rely on (skill frontmatter, path-scoped rules, hook events) work in the installed version (`claude --version`).
5. Write a short plan: what you will archive, add, change and leave alone, plus any flaws found. Then continue.

## Phase 1: archive Flutter and Railway

- Use the archive skill. Archived content must not be discoverable, auto-loaded or routed to.
- Before archiving, carry over anything that is not specific to Flutter or Railway (auth flow, offline behavior, accessibility, release checklist, deploy and rollback discipline).
- Repair every link, index, routing table and permission entry that pointed at archived items.
- Acceptance: searching the active framework for `flutter|dart|pubspec|railway` (case-insensitive) finds only the archive, history notes, or migration guidance.

## Phase 2: React Native

Read `reference/versions.md` and `reference/react-native.md`.

Create what Archon's structure calls for, such as:

- **Standards:** architecture and folder layout, TypeScript, navigation, server state vs client state, styling and theming, accessibility, performance, error handling and offline behavior, native modules and config plugins, releases and OTA updates.
- **Security standard** mapped to OWASP MASVS, covering every item in the security section of the reference.
- **Path-scoped rules** for mobile files so the guidance loads only when relevant.
- **Skills:** scaffold app; add screen/feature; add a dependency safely; upgrade Expo SDK; mobile security review; release readiness.
- **Templates:** app config, ESLint, tsconfig, Jest, a secure API client, secure storage wrapper, deep link validation, error boundary, Maestro flow, GitHub Actions workflows.
- **Agents:** update or add mobile implementer and reviewer roles. Give reviewers read-only tools.

Also update the SvelteKit, Hono and TypeScript standards using `reference/stack-changes.md`.

## Phase 3: Northflank

Read `reference/northflank.md` fully. Run `northflank command-overview` (install the pinned CLI locally if missing; no login is needed for help output).

- Build the small CLI-backed skills described there, sharing one wrapper script library.
- Add standards for service topology, networking, secrets, health checks, graceful shutdown, migrations, releases, rollback, backups, observability, cost and Cloudflare in front of Northflank.
- Add templates: multi-stage non-root Dockerfiles for Hono and SvelteKit `adapter-node`, `.dockerignore`, Northflank template skeletons (only fields you can verify), `northflank.yaml`, deploy workflow, health endpoints.
- Token budget: each new skill's `SKILL.md` stays under about 150 lines, with a one- or two-sentence description. Details go in reference files loaded on demand. Report the size of each.

## Phase 4: testing

Define one testing standard and make the implementer agents and workflows follow it.

| Layer | Web / API | Mobile |
|---|---|---|
| Static | tsc, `svelte-check`, ESLint, Prettier | tsc, ESLint (expo config), `expo-doctor` |
| Unit | Vitest | Jest with `jest-expo` |
| Component | Vitest browser mode or Testing Library | React Native Testing Library |
| Integration | real Postgres and Redis through Testcontainers, real migrations | screen + navigation + mocked network (MSW) |
| API / contract | Hono `app.request` or `testClient`; schema/OpenAPI checks against web and mobile clients | contract types shared with the API |
| E2E | Playwright | Maestro on Android and iOS |
| Deploy | post-deploy smoke test with rollback trigger | release-build smoke flow |

Requirements:

- Every endpoint tests success, validation failure, unauthenticated, forbidden (another user's object) and rate limit. SSE endpoints also test event format, heartbeat, client disconnect cleanup and reconnect with `Last-Event-ID`.
- LLM/embedding calls are faked in tests. Add a separate, opt-in, cost-capped evaluation suite for prompt behavior, and treat model output as untrusted input (schema validation, no unchecked tool execution).
- Bug fixes start with a test that fails for the reported reason.
- Set coverage floors on changed code and ratchet them; require thorough branch coverage for auth, authorization, payments and data deletion. Coverage alone is not evidence of quality: tests must assert behavior.
- Agents may not skip, delete or loosen a failing test, add `.only`, update snapshots blindly, or mock the unit under test to get green. A real test change needs a stated reason.
- "Done" means the checks ran and passed in this session, with the output to show it. A check that could not run (for example iOS E2E without macOS) is reported as not run.

## Phase 5: guardrails

Put each rule at the strongest layer that fits: **permission deny** and **hooks** for what must never happen, **CI** for what must never merge, **rules and standards** for judgment.

Block or require confirmation for:

- Northflank `delete`, `pause`, `patch`, `put`, `update`, `scale`, `restart`, `run template`, `exec`, `upload`, `forward`, production deploys and rollbacks. Cover `nf`, `northflank` and `npx @northflank/cli`.
- Commands that print secrets: secret values, addon credentials, runtime environment, build arguments. Block reads of `.env*`, `~/.northflank/`, keystores, `*.p8`, `*.p12`, `*.mobileprovision`, service account JSON.
- `git push --force`, committing secrets, dependency installs that bypass the lockfile or release-age rule, `eas submit` and `eas update` to production.
- Writing banned patterns (the legacy lists in the references).

Hook requirements:

- Parse the JSON input properly (no fragile string matching on raw input). Handle compound commands, `sh -c`, `env` prefixes and full paths.
- A security hook blocks with exit code 2 or an explicit deny. Exit code 1 does not block. If the hook itself cannot parse its input, it denies.
- Ship tests for every hook with allow and deny fixtures, including bypass attempts.
- Hooks are a safety net, not a security boundary. The real boundary is a least-privilege Northflank token or role, separate for staging and production, and GitHub environment protection. Document this.

Add CI gates: type check, lint, tests, secret scan, dependency audit with a lockfile-frozen install, container image scan, and third-party actions pinned to full commit SHAs with minimal `permissions:`. Resolve SHAs with `git ls-remote`.

## Phase 6: improve Archon

You may add, refactor or fix anything where you find a gap, contradiction, duplication, stale instruction or weak guardrail, even outside this migration.

- Fix it directly if it is low-risk and covered by a check.
- If it changes how we work, removes a capability or needs a large rewrite, record it as a proposal with the reason and leave it.
- Prefer deleting words to adding them. Rules that always load must be short and must earn their tokens. Each rule lives in one place and is linked from elsewhere.

Worth checking: overlapping agents or skills, vague skill descriptions that mis-trigger, instructions that no script or check enforces, missing threat-modeling step, missing accessibility and observability gates, resumability of long workflows.

## Phase 7: prove it works

1. Run every script and hook test. Run `bash -n` or the type checker on all scripts.
2. In a temporary directory outside the repo, scaffold a minimal Expo app, Hono API and SvelteKit app **from your new templates**. Install, type check, lint, test and build (container builds if Docker is available). Fix the templates, not just the scratch copy.
3. Test Northflank skills with a fake `northflank` executable that records arguments, and check every command and flag against `--help`. Do not touch a real account.
4. Start a fresh subagent with only the framework and ask it to (a) add an authenticated mobile screen with tests and (b) prepare a staging deploy as a dry run. Note where it goes wrong and fix the framework.
5. Re-run the Phase 1 search and the baseline tests.

## Final report

Keep it short: what changed (by area), what was archived, checks run with results, checks not run and why, `UNVERIFIED` items, deviations from the reference pack, improvement proposals, and the manual steps I must do (accounts, tokens, store setup, DNS).

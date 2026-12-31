I'll research current versions and best practices for the stack first, since your Claude Code can't search the web. Then I'll write the prompt and a reference file and zip them.

Facts file is done; now writing the main prompt in parts.

I've put together the prompt (`PROMPT.md`, about 8,600 words) and a research baseline (`VERSIONS_AND_FACTS.md`) in a zip with a short README. I haven't run the prompt through your Claude Code, so none of it is tested. The baseline is dated today, 19 December 2026, and is there because your Claude Code can't search the web.

To use it, drop both files into your framework repo and tell Claude Code to execute `PROMPT.md`. It starts with a read-only discovery phase and only stops to ask you if it finds a conflict with what already exists.

**Things the research changed from your brief:**
- **Prisma:** `npm install prisma` currently installs the Prisma 8 release candidate, not a stable release. The prompt pins to Prisma 7 and makes Prisma 8 a later decision.
- **Orval:** versions before 8.22 have critical vulnerabilities (code execution and SSRF via crafted OpenAPI specs). The prompt requires 8.22 or later and generation from a local spec file only.
- **SvelteKit 3:** it exists, probably stable, and it drops `svelte.config.js`, `$lib` and `$app/stores`. The guardrails are written for it.
- **Supabase:** it now has new API keys (`sb_publishable_`, `sb_secret_`) and asymmetric JWT signing keys, which replace the old `anon` and `service_role` keys. Prisma connects with a role that bypasses row-level security (RLS). The prompt therefore makes NestJS the only data gateway, with RLS deny-all as backup.
- **Svelte MCP:** the same package also works as a plain command line, so hooks can run its autofixer with no MCP token cost. The MCP server stays optional, with a one-time install nudge at session start.
- **NestJS 12:** it is ESM-first with Zod validation built in, so the prompt drops `class-validator` and defaults new projects to Vitest.

**What I added beyond your list:**
- A forms decision between Superforms and SvelteKit's new remote functions, which are public endpoints and need their own auth checks.
- A version-lock file with a refresh command, so Claude Code can re-verify versions locally.
- Error codes returned as RFC 9457 problem details and mapped to your shared `messages-enAU.json`, with a script that exports it to Flutter's localisation format.
- Spec-first features, policy-based authorization, an outbox pattern for side effects, and typed environment config.
- Supply-chain and CI hardening.
- Prompt-injection and cost guards for the AI features.
- Tests for the guardrails themselves, using good and bad code fixtures.
- Australian defaults: en-AU, AUD, GST, and the Sydney region.

**Not confirmed, so the prompt tells Claude Code to settle them locally:**
- How to switch on Code Mode. I found the feature but not the setting name. It's used where it fits and never made mandatory.
- Whether Superforms supports SvelteKit 3.
- Whether any maintained Prisma-to-Zod generator works with Prisma 7. If none does, the prompt has Claude Code write a small one.
- The Flutter state-management and Dart client generator choices.

Files are in the zip:
- framework-upgrade.zip
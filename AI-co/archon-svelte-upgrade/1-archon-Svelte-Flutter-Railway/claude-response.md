I'll run the self-test against the checkers first, then build the zip.

All 28 checks pass. I'll add the self-test to the instructions and zip everything.

I've built `claude-framework-upgrade.zip` (109 files), with a master prompt and the files your Claude Code should merge into your framework. The three checkers and the edit-guard hook pass their 28 self-test checks. I didn't run the remaining hooks, the ESLint config, the canonical Svelte and Nest templates, or the CI workflow, and the Svelte examples use placeholder imports.

**To use it:**
1. Unzip it into your framework repo.
2. Start Claude Code with `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`. Claude can't turn Code Mode on itself, so this has to be set before the session starts.
3. Tell it: "Read `claude-framework-upgrade/PROMPT.md` and execute it."

**What's in the zip:**
- **`PROMPT.md`:** a phased task (discovery, ADRs, guardrails, templates, codegen pipeline, tests, self-test, report). It tells Claude to merge rather than overwrite, and to check versions against official docs because Prisma 7, Zod 4 and nestjs-zod have changed recently.
- **`docs/`:** the development paradigms, a gap analysis of what you hadn't mentioned, library picks for Svelte and the wider stack, and Code Mode notes.
- **`framework/.claude/rules`:** 15 path-scoped guardrail files, including the Svelte 5 runes-only rules with a table of banned legacy syntax.
- **`framework/.claude/skills`:** 11 how-to skills.
- **`framework/.claude/agents`:** 6 subagents, including a Svelte auditor that fixes drift and a security reviewer.
- **`framework/.claude/commands`:** 10 slash commands, including `/verify`, `/new-feature` and `/audit-svelte`.
- **`framework/.claude/hooks` and `settings.snippet.json`:**
  - The edit guard blocks generated files, secrets, migration edits, `prisma-client-js` and legacy Svelte syntax.
  - The post-edit and Stop hooks run checks so Claude can self-correct.
  - The session-start hook recommends the Svelte MCP once.
- **`framework/templates`:**
  - 3 canonical Svelte components plus a form-action example.
  - An ESLint guardrail config for Svelte.
  - A Prisma 7 schema and an RLS migration.
  - A NestJS slice with its spec, a Playwright test, and CI.
  - The shared `messages-enAU.json`.
- **`framework/scripts`:** the Svelte legacy checker, the message-catalogue checker, and the self-test.

**Decisions I made that you may want to change:**
- **AI and RAG:** TypeScript rather than Python, with pgvector for retrieval.
- **Svelte MCP:** the CLI is the default (`npx @sveltejs/mcp ...`), so there's no standing token cost. The MCP server stays optional.
- **Authorization:** it lives in NestJS, with RLS as a backstop, because Prisma bypasses RLS.
- **Mobile:** your brief said "create mobile apps with , all with goo guardrails", so I assumed Flutter. Edit section 2 of `PROMPT.md` if you meant something else.

**Things to know:**
- **Version-dependent details:** I put in the current Prisma 7, Zod 4 and nestjs-zod patterns, but Claude is told to re-verify them. The Superforms adapter name and the contract-generator choice are the likeliest to need fixing.
- **Code Mode:** it's experimental and Anthropic may change or remove it. The framework falls back to scripts and subagents when it's off.
- **Additions beyond your brief:** the main ones are the Stripe store-billing-policy gate for mobile, NestJS-on-Vercel limits, supply-chain rules, prompt-injection defences and Australian privacy defaults. `docs/02-GAP-ANALYSIS.md` has the full list.

Files are in `claude-framework-upgrade.zip`.

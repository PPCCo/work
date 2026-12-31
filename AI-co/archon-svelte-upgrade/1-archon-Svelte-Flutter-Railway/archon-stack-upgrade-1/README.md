# Claude Code framework upgrade pack

## How to use

1. Copy this whole folder into (or next to) the repo that holds your Claude Code framework.
2. Start Claude Code **with Code Mode on** (experimental; needs a recent Claude Code build):
   ```bash
   CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
   ```
   To make it permanent, add to `~/.claude/settings.json`:
   ```json
   { "env": { "CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "1" } }
   ```
   Claude cannot switch Code Mode on for itself mid-session, so this has to be done by you before starting.
3. Tell Claude: **"Read `claude-framework-upgrade/PROMPT.md` and execute it."**
4. Review the ADRs and the self-test results it produces.

## Contents

| Path | Purpose |
|---|---|
| `PROMPT.md` | The master prompt (phased, with decisions and acceptance criteria) |
| `docs/01-PARADIGMS.md` | Development paradigms and strategies (Prisma-first contracts, messages, boundaries, etc.) |
| `docs/02-GAP-ANALYSIS.md` | Things you did not mention but should have |
| `docs/03-LIBRARY-RECOMMENDATIONS.md` | Svelte-ecosystem and wider library picks |
| `docs/04-CODE-MODE.md` | What Code Mode is, how the framework uses it, caveats |
| `framework/.claude/rules` | Path-scoped guardrails (security, Svelte 5, SvelteKit, NestJS, Prisma, contracts, Supabase, i18n, testing, Stripe, AI, Flutter, Redis, SEO/a11y, CI/Vercel, Code Mode) |
| `framework/.claude/skills` | On-demand how-to skills |
| `framework/.claude/agents` | Specialist subagents (auditors, reviewers, test engineer) |
| `framework/.claude/commands` | Slash commands |
| `framework/.claude/hooks` | Node hooks (edit guard, post-edit checks, session start, stop gate) |
| `framework/standards`, `templates`, `scripts` | Definition of done, architecture, canonical examples, CI, checkers |

## Caveats (read these)

- Everything here is a **strong draft**. The prompt makes Claude verify versions and APIs against official docs, because Prisma 7, Zod 4, Svelte 5 tooling and nestjs-zod 5 have all changed recently.
- Code Mode is experimental and may change or be removed in any release. The framework works without it, only with more tokens spent on bulk operations.
- You wrote "create mobile apps with , all with goo guardrails" — a word looks missing. I assumed **Flutter** (as stated earlier in your brief). If you meant something else, edit section 2 of `PROMPT.md`.
- Hook scripts and settings syntax are written for current Claude Code conventions; Claude is told to validate them against the installed version.

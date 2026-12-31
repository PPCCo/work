# Code Mode

**What it is.** Code Mode is an experimental Claude Code feature (opt-in) in which Claude writes JavaScript that makes several tool calls in one step — including MCP tools — uses one result in the next call, and returns only the part Claude needs to read. Without it, Claude requests each tool call (Bash, Read, Edit…) directly and reads every result before deciding the next step.

**Why it helps this framework.** Bulk work dominates framework upgrades and app scaffolding: auditing 80 Svelte files, regenerating and diffing contracts, applying the same edit across modules, running checks and summarising only failures. Code Mode keeps raw output out of context.

## Turning it on

Claude cannot enable it for itself. You start the session:

```bash
CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
```
or put `{"env": {"CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "1"}}` in `~/.claude/settings.json`. On first use Claude Code asks you to confirm and restarts; the banner then reads `Code Mode (experimental) is on`.

Facts to be aware of (as of the research for this pack):
- Requires a recent Claude Code version (docs cite v2.1.323+).
- A Code Mode session can only be resumed with Code Mode on.
- Anthropic states it may change or be removed in any release. Org admins can disable it via managed settings (`"CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "0"`).
- If you use `UserPromptSubmit` hooks, they can also run on code output — check they do not misfire.

## How the framework uses it

`framework/.claude/rules/code-mode.md` and the `code-mode-workflows` skill tell Claude **when** to write code that orchestrates tools:

Use it for: repo-wide audits (legacy Svelte syntax, missing keys, unprotected routes), bulk mechanical edits, running a matrix of checks and returning only failures, fixture-driven self-tests, large codegen verification, migrating many files, gathering facts across many files before a decision.

Don't use it for: a single small edit, anything needing human review before executing (destructive/irreversible operations, production credentials, payments), or tasks where reading the raw output *is* the point (reviewing a diff).

Safety: code Claude writes in Code Mode is still bound by permissions and hooks. Never embed secrets in scripts; never use it to bypass the protected-file hook.

## Fallback when Code Mode is off

Claude writes a small Node script under `scripts/` (or runs a Bash loop), runs it, and reads a summarised result; or delegates the sweep to a subagent. The SessionStart hook reports whether Code Mode is on.

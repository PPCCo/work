# Code Mode

I've heard about the architectural pattern, what Cloudflare calls "Code Mode" pattern, the pattern that Anthropic calls code execution, Programmatic Tool Calling.

I like the idea of "Code Mode" pattern (Programmatic Tool Calling), because the more ClaudeCode depends on external scripts, the less token usage there is.

I have a ClaudeCode framework with multiple agents, commands, patterns, skills, agents, scripts, etc. I add new skills occasionally.

Can you create a mega-prompt, that asks Claude to do a few things:

- evaluates the current framework and enhance the existing skills and commands to implements "Code Mode" pattern where possible and makes sense.
- When Claude is asked to create a new skills, it should use "Code Mode" pattern where possible
- Whenever Claude is asked to implement a task, or run a command or skill, to use "Code Mode" pattern where it makes sense.
- Also write new skill(s) for Code Mode if that would help along with the prompt.

---

Help me learn what is "Code Mode" in ClaudeCode, in the different context, like:
•⁠  ⁠using ClaudeCode directly in claude terminal
•⁠  ⁠in Claude skills
•⁠  ⁠when creating an MCP Server
•⁠  ⁠when building an agent

Yes. The main source of confusion is that "Code Mode" is not one single Claude Code feature. It describes an architectural pattern that appears differently depending on where code executes and what that code can call.
Anthropic calls the pattern code execution, Programmatic Tool Calling, or code execution with MCP. Anthropic explicitly notes that Cloudflare calls a similar architecture "Code Mode."

---

I'll write this as a markdown file you can paste into Claude Code or save in your repo.

Your mega-prompt is in `code-mode-mega-prompt.md`. Paste it into Claude Code from the root of the repo you want to convert.

It runs in phases, and Claude can't skip ahead:

1. **Verify:** Claude checks the current docs first, since this area changes fast. If the docs disagree with the prompt, the docs win.
2. **Audit (read-only):** Claude scores every skill, command and agent for how well it fits Code Mode, using a rubric that separates deterministic work from judgment work. It writes the results to `docs/code-mode-audit.md`, including what to leave alone.
3. **New `code-mode` skill and rule:** The skill holds a 6-step decision procedure, strict script conventions (compact output, `--help`, `--dry-run`, no secrets), starter templates, and an anti-patterns file. A short standing rule makes it apply to every task, command and skill run. It is referenced in one or two lines of `CLAUDE.md` so always-loaded context stays small.
4. **Refactor:** Claude extracts the deterministic steps into scripts, rewrites the skill prose to call them, tests each one, and logs the changes in `docs/code-mode-changes.md`.
5. **Make it stick:** Claude updates how new skills get created so they default to Code Mode.
6. **Measure:** Claude estimates before/after context cost and runs three representative workflows end to end.

Three design choices to be aware of:
- The audit lets Claude say "not a fit". Scripting judgment-heavy skills adds maintenance cost without saving tokens, so those are left alone.
- The prompt tells Claude to write the new skill itself, shaped by your repo's existing conventions, rather than handing you a generic one.
- Claude stops for your review after the audit if more than about 15 files are in scope. If you'd rather it run straight through, delete that line in Phase 1.

For a framework with many skills, I'd run it once per repo.
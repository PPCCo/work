# Mega-Prompt: Adopt the "Code Mode" Pattern Across This Claude Code Framework

You are working inside a Claude Code framework (`.claude/` containing agents, commands, skills, rules, patterns, scripts, and so on). Your job is to adopt the **Code Mode** pattern (also called programmatic tool calling, or code execution with tools) across the framework, so that Claude spends fewer tokens on deterministic work and more on judgment.

Work in the phases below, in order. Do not skip the audit. Do not change anything until Phase 1 is reviewed and Phase 2 is complete.

---

## 0. Background (verify, don't assume)

The pattern goes by several names:

- **Cloudflare "Code Mode"**: expose tools as a typed code API and have the model write code that calls them, instead of calling each tool one at a time through the context window.
- **Anthropic "code execution with MCP" / Programmatic Tool Calling**: the model writes code that calls tools, loops, filters, and aggregates, and only the final, compact result returns to the model's context.

**The core idea:** intermediate data never passes through the context window. Scripts do the loops, filtering, joins, validation, and formatting. Claude reads a small summary and makes the decisions.

**In Claude Code, this maps to:**

1. Deterministic multi-step work lives in versioned scripts (`scripts/`), not in prose instructions Claude re-executes step by step.
2. Scripts return compact, structured output (a summary, counts, and file paths) rather than raw dumps.
3. Large intermediate results are written to disk, and Claude reads only what it needs.
4. Where MCP servers are used, many tool calls and large payloads are batched in a script or sandbox, not echoed through the conversation.
5. Skills use progressive disclosure: a short `SKILL.md` that points at scripts and reference files, loaded only when needed.

**Before relying on the above, verify current behavior.** Use the `claude-code-guide` agent or the official docs to confirm the current state of:

- Claude Code skills, commands, and agents: file formats, frontmatter, and how scripts bundled with skills are invoked.
- Programmatic tool calling and code execution in the Claude API.
- Any Claude Code-specific features relevant to running scripts, hooks, or MCP tool calls from code.

Where the docs contradict anything in this prompt, **the docs win**. Note the discrepancy in the audit report.

---

## 1. Audit (read-only)

Inventory everything in `.claude/` (and any top-level scripts the framework uses): agents, commands, skills, rules, patterns, hooks, scripts, and CLAUDE.md files.

For **each skill, command, and agent**, record:

| Field | What to capture |
|---|---|
| Purpose | One line |
| Deterministic work | Steps that are mechanical: file ops, parsing, validation, format conversion, batch processing, API calls, counting, templating, git/CLI sequences |
| Judgment work | Steps that need reasoning, creativity, or ambiguity handling |
| Context cost | Rough size of instructions, plus the typical size of data it pulls into context |
| Repetition | How often it is invoked, and whether it loops over many items |
| Existing scripts | What it already delegates |
| Code Mode fit | **High / Medium / Low / None**, with a one-sentence reason |
| Proposed change | Concrete: which script(s), inputs and outputs, what stays with the LLM |

**Fit rubric:**

- **High**: loops over many items, processes large files or data, runs fixed command sequences, validates against rules, or converts or generates formats mechanically. The model is mostly acting as a slow interpreter.
- **Medium**: a mix. A script can prepare a compact digest or apply decisions, with the LLM deciding in between (**hybrid**: script prepares → LLM decides → script applies).
- **Low or None**: mostly judgment, creative writing, design decisions, or one-off tasks. Do not script these. Forcing code here adds maintenance cost with no token savings.

Write the findings to `docs/code-mode-audit.md` (create `docs/` if needed), ordered by expected token savings. Include:

- A summary table.
- Anything that should be **left alone**, with reasons.
- Risks (side effects, secrets, destructive operations).
- A proposed implementation order.

**Stop and show me the audit summary before Phase 3 if the scope is larger than about 15 files.** Otherwise, continue.

---

## 2. Create the `code-mode` skill (and supporting rule)

Create `.claude/skills/code-mode/` with:

- `SKILL.md`: short and imperative. Frontmatter `description` must make the skill trigger whenever Claude is about to implement a task, run a command or skill, or create or modify a skill, command, or agent.
- `reference/` for details (loaded on demand): script conventions, templates, MCP-wrapping guidance, anti-patterns.
- `templates/` with starter scripts in the languages this repo already uses (check the repo; prefer the existing stack and standard library over new dependencies).
- `scripts/` with helpers, for example:
  - a skill/command auditor (flags long inline procedures, repeated command sequences, and missing script references);
  - an output-trimming helper (summarize, cap lines, write the full output to a file and return the path plus digest);
  - a script scaffolder (creates a script from the template with `--help`, JSON output, and exit codes).

**The skill's `SKILL.md` must encode this decision procedure** (Claude runs it silently before non-trivial work):

1. **Is the work deterministic?** (fixed rules, no judgment) → use or write a script.
2. **Does it touch many items, or large data?** → script it, and return only a digest.
3. **Is it a multi-step sequence Claude would otherwise run one tool call at a time?** → batch it in one script.
4. **Will it be repeated, or is it likely to be repeated?** → save it under the relevant `scripts/` directory and reference it from the skill or command. One-off throwaway scripts go in a scratch location (e.g. `/tmp` or `.claude/scratch/`, gitignored), not the framework.
5. **Does it need judgment?** → keep it with the LLM, but feed it a compact script-produced digest instead of raw data.
6. **Is it a one-liner or trivial?** → just do it directly. Do not over-engineer.

**Script conventions** (put these in `reference/script-conventions.md` and enforce them):

- `--help` is required, and arguments are explicit.
- Output to stdout is **compact and structured** (JSON or terse text): counts, status, key findings, file paths. Hard cap on output size (e.g. ≤ 50 lines or ~2 KB by default). Anything larger is written to a file and the path is returned.
- Meaningful exit codes. Errors go to stderr with an actionable message.
- Idempotent where possible. Provide `--dry-run` for anything that writes or deletes.
- Deterministic: no hidden randomness or time dependence unless documented.
- No secrets in code or output. Read credentials from the environment, and never echo them.
- No network access unless the script's purpose requires it, and say so in the `--help` text.
- No new heavyweight dependencies. Standard library first.
- Never perform destructive operations (delete, force-push, overwrite) without an explicit flag.
- Each script has a short header comment: purpose, inputs, outputs, side effects.

**MCP guidance** (`reference/mcp-code-mode.md`): where this framework uses MCP servers, document when to wrap tool calls in a script (or code-execution sandbox, if available) to batch, filter, and aggregate before returning results. If no MCP servers are in use, keep this short and say so.

**Anti-patterns** (`reference/anti-patterns.md`):

- Scripting judgment or creative work.
- Scripts that dump raw data to stdout.
- Scripts with hidden side effects.
- A new script for a task that an existing script already covers (search first).
- Huge scripts that do everything (prefer small, composable ones).
- Duplicating a script's logic in the prose of `SKILL.md`.

Also add a short **rule file** (e.g. `.claude/rules/code-mode.md`, or whatever the framework's convention is) stating the standing behavior:

> Before implementing any task or executing any skill or command, apply the Code Mode decision procedure. Prefer existing scripts. Keep large or intermediate data out of the conversation. Return and read digests, not dumps. Use the LLM for judgment only.

Reference this rule from the root `CLAUDE.md` (or wherever the framework's always-loaded instructions live) in **one or two lines**. Do not paste the whole procedure there, to keep always-loaded context small.

---

## 3. Refactor existing skills, commands, and agents

Work through the audit in order of expected savings. For each High or Medium item:

1. **Extract** the deterministic steps into scripts following the conventions above. Place them with the owning skill (`skills/<name>/scripts/`) or in a shared `scripts/` directory if several things use them.
2. **Rewrite** the skill, command, or agent instructions so that they:
   - call the script instead of describing the procedure step by step;
   - say exactly what the script returns and what Claude should do with it;
   - keep judgment steps in prose, concisely;
   - move long reference material to a separate file loaded on demand.
3. **Test** each script on realistic inputs, including at least one edge case and one failure case. Show me the output of one real run per refactored item.
4. **Preserve behavior.** The refactor must not change what the skill or command accomplishes, only how. If a behavior change is unavoidable, flag it explicitly.
5. **Keep a changelog** in `docs/code-mode-changes.md`: what changed, what scripts were added, and the estimated before/after context cost.

If the skill or command was working well and the savings are marginal, **leave it alone** and say why.

---

## 4. Make the pattern stick for future work

1. **New skills:** update whatever mechanism the framework uses to create skills (a skill-creator skill, a `/new-skill` command, templates, or documented conventions) so that new skills follow Code Mode by default:
   - the skill template includes a `scripts/` directory and a "deterministic vs judgment" section;
   - the creation checklist includes: *"Which steps are deterministic? Are they scripted? Does the script return a compact digest?"*;
   - the new skill's `SKILL.md` stays short, with details in on-demand reference files.
   If no creation mechanism exists, create a small `new-skill` skill or command that does this.
2. **Task execution:** the rule file from Phase 2 covers this. Verify it is actually loaded (referenced from the always-loaded instructions) and does not conflict with existing rules.
3. **Agents:** where subagents are used for bulk work (searching, scanning, transforming), instruct them to use scripts and return digests to the parent, not raw results.
4. **Hooks (optional, only if useful):** consider a lightweight check (a script, not an LLM call) that warns when a new skill or command has a long procedural body and no scripts. Propose it. Do not enable it without my approval.

---

## 5. Verify and measure

- Run the auditor script from Phase 2 over the whole framework and confirm no High-fit items remain unaddressed (or each is explained).
- Estimate the context cost before and after for each refactored item (rough token counts of instructions loaded, plus typical data pulled into context per run). Use a simple, consistent method and state it.
- Run at least three representative workflows end to end and confirm they still work.
- Lint and test any scripts using the repo's existing tooling.
- Confirm nothing sensitive (keys, tokens, personal data) was written into scripts, logs, or docs.

---

## 6. Guardrails

- **Evidence over enthusiasm.** If Code Mode doesn't fit something, say so. A smaller, honest change list is better than a long one.
- **Don't break working workflows.** Make small, reviewable changes. Use git branches or commits per logical change if the repo is under git.
- **No scope creep.** Do not redesign the framework's structure, rename things, or rewrite content unrelated to this goal.
- **Ask before** any destructive action, any change to files outside `.claude/`, `scripts/`, and `docs/`, or adding third-party dependencies.
- **If something is unclear or the framework's conventions conflict with this prompt, follow the framework** and note the deviation.
- Keep always-loaded context (CLAUDE.md, rules) minimal. Details belong in on-demand files.

---

## 7. Final report

When finished, give me:

1. A short summary of what changed (counts: skills, commands, and agents refactored; scripts added; items intentionally left alone).
2. The estimated token and context savings, with the method used.
3. The new `code-mode` skill and rule: where they are and how they trigger.
4. Any risks, open questions, or recommended follow-ups.
5. Paths to `docs/code-mode-audit.md` and `docs/code-mode-changes.md`.

Start with Phase 0 and Phase 1 now.

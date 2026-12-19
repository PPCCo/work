# Folder structure Recommendations

In the context of best practices for Claude Code frameworks, i've been hearing a lot about having a good folder structure rather than having agents. People pushing this are mostly right about the principle and a bit overstated about the dichotomy. Folder structure and agents/commands/skills aren't really alternatives. The folder structure is the substrate, and the others are thin entry points on top of it.

## What the "folder structure first" argument actually is

Claude Code is good at navigating a repo it can understand. If the layout is predictable (`docs/`, `specs/`, `src/<domain>/`, a `CLAUDE.md` at each meaningful level), Claude can work out what to do from where files live, with no instructions needed. Instead of a `/write-chapter` command that encodes steps, you have a `chapters/` directory with a `_template.md` and a `README` stating the conventions, and the model infers the procedure.

The underlying claim: **structure is context that's always on, while agents, commands, and skills are context you have to invoke.**

## Benefits

- **Zero invocation cost.** Nothing to remember or trigger. Claude picks up conventions just by reading the tree.
- **Less token overhead.** Many agent and skill definitions bloat the context (skill descriptions and agent descriptions are loaded up front). A lean structure with nested `CLAUDE.md` files loads context only when Claude enters that directory.
- **Fewer moving parts to maintain.** Prompts-as-code rot quickly. A directory layout rots more slowly and is visible in `ls`.
- **Better generalization.** Rigid commands handle the case you anticipated. A well-organized repo lets Claude handle the cases you didn't.
- **Human-legible.** A new engineer benefits from the same structure. A pile of agent prompts helps only the model.
- **Model upgrades help you.** As models get better at inference, a clear structure benefits automatically, while elaborate scaffolding can become dead weight or even work against a stronger model.

## Drawbacks

- **Structure encodes the *what*, not the *how*.** A folder can tell Claude where things go, but not that "before publishing, run the compliance check, then the metadata validator, in that order." Multi-step procedures with required ordering need explicit instructions somewhere.
- **No isolation.** Agents (subagents) give you separate context windows, restricted tool sets, and parallelism. A folder layout gives you none of that. If you want a reviewer who hasn't seen the author's reasoning, you need a subagent.
- **Inference is probabilistic.** "Claude will figure it out" works 90% of the time. For anything where the other 10% is expensive (compliance, destructive operations, anything customer-facing), you want determinism.
- **Convention drift.** Structure only works if it's consistently followed. One messy corner of the repo teaches Claude the wrong pattern, and it will copy it.
- **Discoverability of capabilities.** Commands give you a menu (`/`), so you and teammates can see what the system can do. A folder layout gives you no equivalent.
- **Doesn't help with external actions.** Calling APIs, running pipelines, and tool permissions still need hooks, scripts, MCP, or settings.

## Where each mechanism earns its place

| Need | Best tool |
|---|---|
| "Where does X go, what are the conventions?" | Folder structure + nested `CLAUDE.md` |
| Repeatable multi-step procedure with a fixed order | Skill or command |
| Needs a clean context, a restricted toolset, or parallel work | Subagent |
| Must *always* happen (lint, block secrets, validate) | Hook, not a prompt |
| Long reference material, only sometimes relevant | Skill (loaded on demand) or a doc linked from `CLAUDE.md` |

A good rule of thumb: **start with structure, and add an agent, command, or skill only when you observe a specific failure.** If Claude keeps putting files in the wrong place, fix the structure or `CLAUDE.md`. If it keeps skipping a step, write a command. If its context fills up with noise from one task, delegate to a subagent. If something must never be skipped, make it a hook.

## Caveats

1. **It's a spectrum, not a choice.** The loudest advocates are reacting to over-engineered setups with 40 agents and 60 commands. The correction is "less scaffolding," not "none."
2. **Token cost cuts both ways.** Always-loaded descriptions for many skills and agents cost tokens on every turn, so a leaner setup is cheaper. But a sprawling `CLAUDE.md` is also always loaded. Push detail into nested files and load on demand.
3. **Naming matters more than people expect.** Structure only informs Claude if names are descriptive and consistent (`specs/`, `decisions/`, `fixtures/`, not `misc/` and `stuff2/`). Add a short README or `CLAUDE.md` in any directory where the convention isn't obvious.
4. **Index files help.** A top-level map ("here's what lives where and why") saves Claude exploratory reads, which cost tokens and time.
5. **Test it, don't trust it.** Compare the same task with and without the scaffolding. If the output is equal, delete the scaffolding.
6. **Domain matters.** Software repos have strong conventions Claude already knows (`src/`, `tests/`, framework layouts), so structure-first works very well. For less conventional work (content pipelines, multi-stage production workflows), the model has fewer priors and explicit procedures pay off more.

## My take

For most projects, the best setup is: a clean, conventional layout; a concise root `CLAUDE.md` plus nested ones where conventions differ; a handful of skills or commands for genuinely multi-step, order-sensitive workflows; subagents only where you need context isolation or parallelism (reviewers, researchers); and hooks for hard guarantees. Treat every agent and command as a liability you have to justify, because it must be maintained, can conflict with other instructions, and may become unnecessary as models improve.

If you tell me about the framework you're considering (how many agents and commands you have now, and where it misbehaves), I can suggest which pieces to collapse into structure and which to keep.
I have a ClaudeCode framework named Archon with skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, and workflows. The purpose of the framework is to use ClaudeCode to do full stack development in an automated and autonomous fashion. My current tech stack consists of: SvelteKit, Hono, Postgres, Drizzle, Redis, stripe, pg-boss, Resend, React Native (for Android & iOS apps), github actions, Northflank, and Cloudflare Pages (now unified under Cloudflare Workers). 

I have commands like `create-specifications/` command that generates detailed requirements specifications and functional specifications. While a single large requirements specifications document is fine because it is not read frequently. However, since I'm using ClaudeCode to implement the code, it is read frequently to create epics and tasks. Therefore I would like the functional specifications generated in `specs/` to be better organized, along with a manifest/schema and whatever will help ClaudeCode in referencing the specs more efficiently and not consume too many tokens.

I Imagine we can have a file structure and guidance for specs in a way that ClaudeCode knows which files to access. This would also prevent large files from polluting the context. The manifest could also mark the file types for example, whether to always read, or never read, only read when creating specs or implementing code.

But when I think of what files there could be, there could be so many, which again might be an context issue, and not all files would be applicable to all the projects. So this is a challenge how to structure the specs in an optimal way for ClaudeCode. Can you suggest what could be the best way to structure functional specifications? Right now a standard functional specifications file generated is around 1200 lines (~161kb) and the framework is working, so should I leave it like that or there is a better option?

These are the files/folders I can think of:

specs/
├── product/
│   ├── vision.md
│   ├── market-research.md
│   ├── customer-segments.md
│   ├── discovery-hypotheses.md
│   ├── interview-guide.md
│   ├── mvp-scope.md
│   ├── prd.md
│   ├── use-cases.md
│   ├── acceptance-criteria.md
│   ├── roadmap.md
│   ├── metrics.md
│   └── decision-log.md
├── domain/
│   ├── construction-domain-overview.md
│   ├── glossary.md
│   ├── variation-lifecycle.md
│   ├── approval-semantics.md
│   ├── contract-notice-rules.md
│   ├── claim-reconciliation.md
│   └── evidence-provenance.md
├── design/
│   ├── information-architecture.md
│   ├── user-flows.md
│   ├── screen-inventory.md
│   ├── design-system.md
│   └── accessibility.md
├── architecture/
│   ├── system-context.md
│   ├── application-architecture.md
│   ├── data-model.md
│   ├── api-contracts.md
│   ├── offline-sync.md
│   ├── approval-security.md
│   ├── evidence-storage.md
│   └── architecture-decisions/
├── compliance/
│   ├── regulatory-register.md
│   ├── privacy-and-retention.md
│   ├── signing-requirements.md
│   ├── threat-model.md
│   └── legal-review-log.md
├── commercial/
│   ├── business-model.md
│   ├── pricing-strategy.md
│   ├── sales-playbook.md
│   ├── outreach-templates.md
│   ├── partnership-strategy.md
│   ├── pilot-programme.md
│   └── website-brief.md
└── quality/
    ├── test-strategy.md
    ├── offline-test-scenarios.md
    ├── security-test-scenarios.md
    ├── financial-calculation-tests.md
    └── release-criteria.md

---
---
---
---

Can you create a prompt that would instruct my ClaudeCode to update my Archon framework. I'll run the prompt that you generate in Opus 5.5. Since you don't know about my existing Archon framework, but the ClaudeCode will have access and knowledge of it, add instructions for Claude to make sure the the relevant framework files are updated with this change and the change is aligned to the existing framework.

---

Paste this into Claude Code from the root of your Archon repo. It has Claude plan first and wait for your approval before changing anything.

````markdown
# Task: restructure how Archon generates and reads functional specifications

## Why
`create-specifications` produces one functional specification of about 1,200 lines
(~161 KB). It is read often when creating epics, tasks and code, so it costs far
more context than any one task needs. I want agents to load only the specs relevant
to the work, without missing any requirement. Archon already works, so keep what
works and fit this change into its existing conventions.

## Target design
This is the intent. Where Archon already has a convention for naming, layout,
frontmatter or scripting, follow it and tell me where you departed from this.

1. Functional specs are split by feature, not by document type:
   - `specs/INDEX.md`: generated map and entry point
   - `specs/shared/`: cross-cutting rules (glossary, roles and permissions,
     conventions, non-functional requirements)
   - `specs/features/<feature>.md`: behaviour, business rules, states, edge cases,
     acceptance criteria, and the data and API each feature touches. Aim for
     150-400 lines; use a folder only when a feature outgrows one file.
   - `specs/decisions/`: one short file per decision
2. Files are created only when there is real content. No empty placeholders, and
   nothing specific to one product or industry built into the framework.
3. Each spec has frontmatter: `id`, `summary`, `status`
   (draft | approved | superseded), `depends_on`.
4. A script generates `INDEX.md` from the frontmatter. It is never edited by hand.
5. Requirements have stable IDs that are never renumbered or reused. Epics and
   tasks list the exact spec files and requirement IDs to read, including shared ones.
6. A validation script fails on duplicate IDs, broken or missing dependencies,
   a stale index, and task references that don't resolve. It warns on oversized files.
7. The single requirements specification stays as it is.
8. Material that isn't needed for implementation (market research, commercial
   documents), if Archon generates any, lives outside `specs/`.
9. Specs are never `@`-imported into CLAUDE.md.

## Phase 1: investigate and plan (change nothing yet)
- Read the framework: commands, skills, agents, rules, hooks, standards, patterns,
  scripts, templates and workflows.
- Find everything that writes, reads or assumes the current functional spec,
  including indirect references such as hardcoded paths, section names, CI
  workflows and subagent prompts.
- Check the current Claude Code docs before relying on any feature (path-scoped
  rules, hooks, permissions, skill and command frontmatter).
- Generate a plan in `my-plans/` containing: each affected file and what changes in it; how existing
  projects with a single-file spec keep working or migrate; conflicts between this
  design and Archon; risks; and anything you would do differently, with reasons.

Then stop and wait for my approval.

## Phase 2: implement (after approval)
- Update every affected file so no instruction still describes the old layout.
  Prefer editing existing files to adding new ones, and state each rule in one place.
- Update the epic, feature and task commands, and the implementing agents, use the index and
  the task's references instead of reading all specs. If a referenced spec is
  missing or contradicts another, the agent reports it rather than guessing.
- When implementation changes behaviour, the workflow updates the affected spec and
  regenerates the index.

## Phase 3: verify
- The main verification will be done the next time I run `/create-specifications` 
  and `/create-epics` command, so in both command, pin a message that would be removed after verification.
  Also check whether all requirement are covered in the functional specs.
- Run the scripts, including cases that should fail, and show the results.
- The next time I run `/create-specifications`, verify that complete specifications were created according to the raw-requirements and there is no hallucination.
- The next time I run `/create-epics` command, verify that the epic is correctly created
  from the new specs and there is no hallucination. Also check whether it found every relevant requirement.
- Search the repo again for stale references.

Finish with a short report: files changed, verification results, anything not done, and how to roll back.
````

The step to read closely is the Phase 1 plan, especially the list of affected files. If a command or agent you know reads the spec is missing from it, say so before approving.
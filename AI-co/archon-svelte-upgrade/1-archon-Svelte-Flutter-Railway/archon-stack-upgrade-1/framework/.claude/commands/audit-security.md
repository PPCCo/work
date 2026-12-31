---
description: Security review of the current branch diff (or given paths) with scanners
argument-hint: [paths or "full"]
allowed-tools: Bash, Read, Grep, Glob, Agent
---

Run the `security-reviewer` agent on `${ARGUMENTS:-the diff against main}` and the `db-rls-reviewer` agent if schema/migrations changed. Combine into one prioritised findings table. Fix Critical/High findings in code (not in the reviewers) with tests that reproduce them, then re-run the reviewers.

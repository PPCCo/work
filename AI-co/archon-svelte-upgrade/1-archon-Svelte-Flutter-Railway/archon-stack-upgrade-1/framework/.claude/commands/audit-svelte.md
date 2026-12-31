---
description: Sweep the web app for Svelte 3/4 legacy syntax and idiom drift, fix it, and prove it clean
argument-hint: [path, default apps/web/src]
allowed-tools: Bash, Read, Edit, Grep, Glob, Agent
---

Delegate to the `svelte-auditor` agent with scope `${ARGUMENTS:-apps/web/src}`. Use Code Mode for the sweep if it is on. Finish with the summary (files changed, violations by rule, remaining issues) and the final clean output of the legacy check, ESLint and svelte-check.

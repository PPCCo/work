---
description: Accessibility (WCAG 2.2 AA) audit of web routes with fixes
argument-hint: [route or "all"]
allowed-tools: Bash, Read, Edit, Grep, Glob, Agent
---

Run the `a11y-seo-auditor` agent in accessibility mode for `${ARGUMENTS:-all routes}`. Include axe results from Playwright, keyboard-only walkthrough of each form, and fixes applied. Add/extend e2e axe tests for any route lacking one.

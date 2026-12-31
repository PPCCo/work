---
description: Implement a Flutter feature against the generated API client with tests and guardrails
argument-hint: <feature description>
allowed-tools: Bash, Read, Edit, Write, Grep, Glob, Agent
---

Use the `flutter-feature` skill. Feature: $ARGUMENTS

Ensure the API contract exists and `pnpm codegen` produced the Dart client; add message keys and regenerate ARB; implement domain → data → presentation with Riverpod; add unit, widget, golden (light/dark/large text) and one integration test; run `flutter analyze`, `dart format`, `flutter test`; run `security-reviewer` for token storage/deep links.

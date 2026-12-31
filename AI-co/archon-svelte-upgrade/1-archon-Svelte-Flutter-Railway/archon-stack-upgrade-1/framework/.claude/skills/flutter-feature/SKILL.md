---
name: flutter-feature
description: Implement a Flutter feature (Dart 3, Riverpod, go_router, generated API client, ARB localisation) with security and tests. Use when adding mobile screens, flows, API integration, auth, or release/CI setup for the mobile app.
---

# Flutter feature

Rules: `.claude/rules/flutter.md`, `.claude/rules/i18n.md`, `.claude/rules/stripe.md` (billing policy).

## Steps
1. Confirm the API contract and that `pnpm codegen` produced the Dart client; add message keys → regenerate ARB (`pnpm i18n:build`). Do not edit ARB/generated code.
2. Structure: `lib/features/<feature>/{domain,data,presentation}`; entity/state models immutable (freezed or chosen mapper); repository wraps generated client and maps problem+json → typed failures.
3. State: Riverpod providers (async notifiers); no business logic in widgets; navigation via typed `go_router` routes with auth redirect.
4. UI: Material 3 theme from design tokens; `const` widgets; semantics labels; 48dp targets; text scaling; loading/empty/error states; localised strings only.
5. Security: tokens in secure storage; no secrets in bundle; validate deep-link params; biometric gate for sensitive actions; release flags `--obfuscate --split-debug-info`.
6. Tests: unit (domain/repository with fakes), widget tests with provider overrides, golden tests (light/dark/large text) via `alchemist`, `integration_test` or Patrol/Maestro journey against local/staging backend.
7. Gate: `dart format --set-exit-if-changed .`, `flutter analyze`, `flutter test`; add to `pnpm check:mobile`.

## CI/release
GitHub Actions: analyze → test → build Android (debug on PR, signed release on tags). iOS via macOS runner or Codemagic/Fastlane; signing secrets in encrypted secrets only; flavors `dev/staging/prod`; Sentry symbol upload.

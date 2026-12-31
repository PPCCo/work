---
paths:
  - "apps/mobile/**"
  - "**/*.dart"
  - "**/pubspec.yaml"
---

# Flutter rules

## Architecture
- Feature-first folders (`lib/features/<feature>/{data,domain,presentation}`). Domain is pure Dart. Presentation depends on providers, not on data sources.
- State: Riverpod (decide generator vs manual via ADR, then be consistent). No `setState` beyond purely local ephemeral UI state. No global singletons except via providers.
- Navigation: `go_router` with typed routes and auth redirects. Deep links validated.
- Models: immutable (`freezed`/`dart_mappable`), sealed classes/pattern matching (Dart 3). No `dynamic`; no `!` null-assertions without justification.
- API: **generated** client from `openapi.json` + `dio` with interceptors (auth, request id, retry for idempotent calls, problem+json mapping). Never hand-write DTOs that exist in the contract.

## Security (OWASP MASVS)
- Tokens in `flutter_secure_storage` (Keychain/Keystore). Supabase PKCE flow. No secrets in the app bundle (anything shipped is public) — the publishable key only.
- Release builds: `--obfuscate --split-debug-info`; disable debug logging; consider certificate pinning for the API; root/jailbreak signals are advisory only. Validate/sanitise deep-link and push payloads.
- Biometric gate for sensitive actions via `local_auth`. Clear sensitive data on logout. `FLAG_SECURE`/screenshot protection on sensitive screens where appropriate.

## Quality
- Lints: `very_good_analysis`; `flutter analyze` must be clean; `dart format` and `dart fix --apply` before finishing.
- Localisation from generated ARB (see i18n rule). Accessibility: semantics labels, 48dp tap targets, dynamic type, contrast, screen-reader pass.
- Flavors: `dev`/`staging`/`prod` with separate bundle ids and config injected via `--dart-define-from-file` (non-secret only).
- Performance: `const` constructors, `ListView.builder`, avoid rebuild storms (select providers), profile in profile mode, image caching.
- Crash/error reporting via Sentry; no PII in events.

## Tests
Unit (domain, repositories with fake clients), widget tests with provider overrides, golden tests (`alchemist`) for key screens in light/dark and large text, `integration_test` or Patrol/Maestro for critical journeys against a local/staging backend. CI: analyze → test → build (Android debug at minimum) on every PR.

## Billing
See `stripe.md`: store-policy check and ADR required before adding any payment flow to the app.

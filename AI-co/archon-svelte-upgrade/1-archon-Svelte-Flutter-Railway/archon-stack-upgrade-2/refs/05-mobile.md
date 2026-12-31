# Mobile: Flutter (assumed; confirm first)

Extend the existing Flutter skill; do not create a second one.

## Changes older Flutter standards may miss
- 3.50: the Material and Cupertino libraries bundled with Flutter are deprecated in favor of
  the `material_ui` and `cupertino_ui` packages. New code uses the packages.
- 3.44: Swift Package Manager is the default for iOS/macOS instead of CocoaPods.
Verify both against the installed SDK and its migration notes before editing standards.

## Integration
- Dart API client generated from `openapi.json` by `pnpm gen`. Check generator support for the
  spec's OpenAPI version and discriminated unions in Phase 0.
- Native Google and Apple sign-in send an ID token to Better Auth. Other providers use the
  system browser with PKCE, never an embedded WebView.
- Session token mechanism: evaluate Better Auth's bearer plugin in an ADR; store only in
  Keychain/Keystore (`flutter_secure_storage`).
- Universal Links and App Links for callbacks and reset links.
- No provider secrets in the app. Server-side authorization is the only authorization.

## Quality and security
- One state-management choice, matching the existing skill; layered ui / domain / data.
- Offline and poor-network handling; timeouts and safe retries with idempotency keys.
- Localization from day one, accessibility (screen reader, text scaling, touch targets).
- Obfuscated release builds with split debug info; no sensitive logs; Sentry with PII scrubbing.
- Minimum-supported-version endpoint and an update prompt.

## Testing
Unit, widget, golden, `integration_test` against a local seeded API, and contract examples
shared with the web (see 01). Run on an iOS simulator and an Android emulator.

## Store readiness (verify current policy text; not researched)
In-app account deletion; privacy manifest and data safety form; Apple's login-services rule when
offering third-party sign-in; in-app purchase rules for digital goods (Stripe may not be
allowed); Android target API level. Signing keys stay in CI secrets; uploads need approval.

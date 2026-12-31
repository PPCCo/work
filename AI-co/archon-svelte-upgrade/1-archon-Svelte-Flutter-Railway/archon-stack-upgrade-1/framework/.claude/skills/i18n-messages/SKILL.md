---
name: i18n-messages
description: Add or change user-facing text using the shared messages JSON (messages-enAU.json), error-code mapping, and generated Paraglide/ARB artifacts. Use whenever UI text, validation messages, API errors, emails or accessibility labels are added or changed, or when a new locale is introduced.
---

# Messages workflow

Rules: `.claude/rules/i18n.md`.

1. Add keys to `packages/i18n/messages/messages-enAU.json` (`domain.feature.element`, ICU placeholders/plurals). Add the same keys to every other locale file (or `TODO_TRANSLATE` markers).
2. `node scripts/check-messages.mjs packages/i18n/messages` (parity + placeholders).
3. `pnpm i18n:build` → Paraglide messages (web) + ARB (Flutter).
4. Use `m.<key>()` in Svelte, `AppLocalizations` in Flutter. No literals.
5. New API error: add contract `code`, add `errors.<code>` message, add API test asserting the code, add UI test asserting displayed text.
6. New locale: add `messages-xxYY.json`, map in `locales.ts` (e.g. `enAU → en-AU`), update `hreflang`, run e2e in that locale for a smoke path, check pluralisation and date/number formats via `Intl`.
7. Lint rule/script flags literal text nodes in `.svelte` templates and `Text('...')` literals in Dart (allowlist for test ids/symbols).

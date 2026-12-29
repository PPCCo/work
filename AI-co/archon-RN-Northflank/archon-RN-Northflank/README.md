# Archon migration pack: React Native + Northflank

Snapshot date: **29 December 2026**

| File | What it is |
|---|---|
| `PROMPT.md` | The instructions for Claude Code |
| `reference/versions.md` | Verified versions, compatibility pins, store deadlines |
| `reference/react-native.md` | Expo/React Native standards and security facts |
| `reference/northflank.md` | Platform behavior, checked CLI commands, skill design |
| `reference/stack-changes.md` | SvelteKit 3, Hono 5 and TypeScript changes that affect existing Archon standards |

## How to run it

1. Unzip into your Archon repository root (it creates `archon-migration/`).
2. Commit or stash any open work.
3. Start Claude Code (Opus 5.5) in the repository and enter:

       Read archon-migration/PROMPT.md and carry it out.

4. When it finishes, review the branch and its report before merging.

## Things to decide or know first

- **Expo is assumed.** The pack uses React Native through Expo (development builds, Expo Router). If you want bare React Native CLI, change the "Decisions" section of `PROMPT.md`.
- **Expo SDK 59 is close.** It was in beta on 29 December, with stable planned for early January 2027. The prompt tells Claude to check which is `latest` when it runs.
- **Hono 5 and SvelteKit 3 are recent majors.** The prompt updates the framework standards for them but does not upgrade your existing applications.
- **If you have Hono in production,** check for the HEAD request denial-of-service fix (4.13.28 or 5.0.5) now, without waiting for this migration.

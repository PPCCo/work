# Versions and compatibility (verified 29 December 2026)

Source: npm registry, Node release schedule and official docs. Re-check with `npm view` before pinning.

## Policy

- "Latest stable" means the newest release that **the whole toolchain supports**, not the npm `latest` tag of each package.
- For anything in the Expo SDK or native, use `npx expo install <pkg>`, never `npm i <pkg>@latest`.
- No betas, release candidates or canaries.
- Do not install a release younger than the package manager's minimum release age (pnpm 11+ defaults to 1 day; we want at least 3 days, via `minimumReleaseAge: 4320`). An urgent security patch may be excluded from the delay by name and version.
- Commit lockfiles. CI installs with `--frozen-lockfile`.

## Traps on this date

| Package | npm `latest` | Use | Why |
|---|---|---|---|
| typescript | 7.1.2 | **6.0.x** | `typescript-eslint` 8.79 supports `<6.1.0`; the Expo SDK 58 template pins `~6.0.3` |
| react-native | 0.89.1 | **0.88.x** | Expo SDK 58 targets 0.88 (template pins 0.88.2) |
| react (mobile) | 19.3.1 | what `expo install` picks (template: 19.3.0) | must match the renderer |
| expo | 58.1.5 | 58.x | SDK 59 is beta (RN 0.89), stable planned early January 2027 |
| drizzle-orm | 0.45.4 | 0.45.x unless Archon says otherwise | 1.0 is still a release candidate |

**If `npm view expo dist-tags` shows 59.x as `latest` when you run:** install it in the scratch app, read its changelog and package changelogs, and use it only if `expo-doctor`, type check and tests pass. Otherwise stay on 58 and record why.

## Toolchain

| Item | Version |
|---|---|
| Node | 26 LTS (26.1 or later; Active LTS since 28 October 2026). Fall back to 24 LTS if a required tool fails. Corepack is not bundled with Node 25+ |
| pnpm | 12.x (12.31.0) |
| Expo SDK 58 minimums | Node 22.13, Xcode 26.4, Android min API 24, compile 37, target 36, iOS 16.4 |

## Libraries

| Area | Package | Version |
|---|---|---|
| Mobile | expo-router | 58.1.2 |
| | expo-secure-store | 58.0.4 |
| | @expo/app-integrity | 58.0.2 |
| | jest / jest-expo | 30.x / 58.0.18 |
| | @testing-library/react-native | 14.x (peer: `test-renderer` 1.x) |
| | eslint-config-expo | 58.0.4 |
| | eas-cli | 28.5.0 |
| | Maestro CLI | 2.14.0, from GitHub releases. The npm package named `maestro` is unrelated |
| | @tanstack/react-query | 5.109.0 |
| Web/API | @sveltejs/kit / adapter-node | 3.7.0 / 6.0.8 |
| | svelte / vite | 5.63.0 / 8.4.x |
| | hono / @hono/node-server | 5.0.6 / 2.2.0 |
| | zod | 4.6.x |
| Test | vitest / @playwright/test | 5.1.x / 1.66.x |
| | msw | 3.x (new major: check API from installed docs) |
| | testcontainers | 12.x |
| Ops | @northflank/cli | 0.17.0 (Node `>=22.13 <26` or `>=26.1`) |

Several of these were published within days of the snapshot, so the release-age rule may select one patch earlier.

## Store requirements

Confirm current rules in App Store Connect and Play Console before a release; I cannot guarantee these stay fixed.

- Google Play: new apps and updates target API 36 or higher (since 31 August 2026).
- Apple: uploads need Xcode 26+ and the 26 SDKs now; from April 2027, the 27 SDKs.
- Google Play: 16 KB memory page support for updates with native code, reported as enforced from 1 February 2027.
- CocoaPods trunk became read-only on 2 December 2026. Check that native dependencies are still released through a channel your build can use.

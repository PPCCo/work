# React Native (Expo) reference

Verified items come from Expo's SDK 58 release information and npm. The rest is engineering guidance to apply as standards.

## Project baseline

- Expo SDK with development builds. Expo Go is not the development target.
- Continuous Native Generation: configure through app config and config plugins; do not hand-edit or commit generated `ios/` and `android/` unless a project explicitly chooses to.
- Expo Router with typed routes. Strict TypeScript.
- Server state in TanStack Query; small client state only where needed. No server data copied into a global store.
- Validate everything from the network, deep links, push payloads and storage with a schema.
- Virtualized lists for long data. Measure on a release build and a low-end Android device.
- Accessibility: labels, roles, state, touch target size, dynamic text, reduced motion, screen reader E2E on key flows.

## Banned legacy patterns (SDK 58 / RN 0.87-0.88)

Enforce with ESLint `no-restricted-imports` / `no-restricted-syntax` first, hooks second.

| Do not use | Use |
|---|---|
| Deep imports from `react-native/Libraries/*` | root exports of `react-native` |
| `react-native-legacy-deep-imports` custom condition | Strict TypeScript API (the default) |
| `InteractionManager` | `requestIdleCallback` |
| root `Touchable` export, legacy `Touchable*` in new code | `Pressable` |
| `Modal` `animated` prop | `animationType` |
| `StatusBar` `backgroundColor`, `translucent`, `networkActivityIndicatorVisible` | edge-to-edge layout with safe area insets |
| `react-native/Libraries/Core/InitializeCore` | `react-native/setup-env` |
| `expo-router/react-navigation` imports | current Expo Router APIs |
| `withLayoutContext` | `integrateWithRouter` |
| `expo-router/unstable-native-tabs` | `expo-router/native-tabs` |
| `File.md5` (expo-file-system) | `File.digest()` |
| `SafeAreaView` from `react-native` | `react-native-safe-area-context` |
| `expo-av` | `expo-audio`, `expo-video` |
| class components, `PropTypes`, Flow, `.js` source | function components, TypeScript |
| old-architecture-only native libraries | New Architecture libraries |

Also note: `expo-file-system` `File.write()` is asynchronous in SDK 58, and `useColorScheme()` can return `null`.

## Security standard (map to OWASP MASVS)

**Secrets**
- Nothing shipped in the app is secret. `EXPO_PUBLIC_*` values and app config `extra` are readable by anyone.
- LLM, embedding, payment and admin keys live only on the API. The app calls our API.

**Storage and privacy**
- Tokens in `expo-secure-store`, with an explicit keychain accessibility option. Never in AsyncStorage, plain SQLite or MMKV, files or logs.
- Secure store is for small values. Handle read failure, key invalidation and reinstall (iOS keychain items can survive uninstall).
- Scrub tokens and personal data from logs, crash reports and analytics. Clear user data and query cache on logout.
- Exclude sensitive data from device backups. Hide sensitive screens from screenshots and the app switcher where the risk justifies it.
- Request the fewest permissions, at the moment of use, and block unused ones in app config. Keep store privacy declarations and iOS privacy manifests in step with dependencies.

**Authentication**
- OAuth/OIDC authorization code with PKCE through the system browser. No embedded WebView login, no client secret.
- Short-lived access tokens; rotating refresh tokens with reuse detection; server-side revocation.
- Biometrics unlock a key or secret. A boolean from a biometric prompt is not proof of identity to the server.
- The server enforces all authorization.

**Network**
- HTTPS only. No Android cleartext traffic, no iOS ATS exceptions, no disabled certificate checks.
- Certificate pinning only for a documented high-risk need, with backup pins and a rotation plan.

**Input surfaces**
- Prefer Universal Links and verified Android App Links. Treat custom scheme links as hostile: allow-list routes, validate parameters, never perform a state change or auth step from a link alone.
- WebView only when needed: origin allow-list, no untrusted JavaScript injection, no file access, validate every bridge message.

**Integrity and release**
- `@expo/app-integrity` (Play Integrity / App Attest) for high-value endpoints, verified on the server. Treat it as a risk signal.
- Release builds: no dev menu, debug logging or test endpoints. R8 is on by default for Android release builds in SDK 58; test the release build.
- Signing keys held by EAS or a secret manager, never in git.
- OTA updates: enable code signing, separate channels per environment, a runtime version policy (fingerprint), staged rollout and a rehearsed rollback. OTA carries JavaScript and assets only and must stay within store rules.

**Dependencies**
- Before adding one: maintenance, New Architecture support, native code and permissions it adds, install scripts, licence. Prefer Expo SDK modules.
- pnpm `allowBuilds` lists approved install scripts; never `dangerouslyAllowAllBuilds`. Set `trustPolicy: no-downgrade` and keep `blockExoticSubdeps` on.

## Testing notes

- `jest-expo` preset; its peers include `@react-native/jest-preset` matching the RN minor.
- React Native Testing Library 14 is a new major with async APIs. Read its installed docs before writing examples. Query by role and accessible name; `testID` is a fallback and serves Maestro.
- Maestro flows: sign in, main journey, deep link, offline and recovery, permission denied, logout clears data.
- iOS builds and simulators need macOS. On GitHub Actions use macOS runners or EAS, and run iOS E2E on a schedule or before release if cost requires it.

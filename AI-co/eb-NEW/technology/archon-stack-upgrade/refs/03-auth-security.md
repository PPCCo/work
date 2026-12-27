# Auth and security

## Better Auth baseline
- Version >= 1.7.32. It has had many advisories in 2026, including SSO authentication
  bypasses (fixed by 1.6.21) and later magic-link and rate-limit issues. Subscribe to
  advisories and treat auth updates as urgent.
- Sessions in Postgres. If Redis is used as secondary storage, keep `storeSessionInDatabase`
  on so a Redis wipe logs nobody out.
- Secure, HttpOnly, SameSite cookies; explicit `trustedOrigins`; encrypt stored OAuth tokens.
- Verify email before password login. MFA/passkeys for admins.
- Generate auth tables with the CLI matching your version (`npx auth@latest`), then review.

## Account linking (takeover risk)
Better Auth links by matching email by default. Require a verified email on **both** sides
before linking. Treat Facebook email as unverified. Never link on a placeholder address.

## Providers
- **Google**: one config accepts web, iOS and Android client ids (`clientId` array).
- **Apple**: the client secret is a JWT that **you** sign from the `.p8` key (Better Auth docs
  show `jose` in async provider config). Maximum lifetime 15,777,000 s. Generate it at
  runtime and alert before key problems. Email arrives only on first consent: persist it.
  Native iOS uses the bundle id as the token audience.
- **X**: may return no email. Map to `<id>@x.placeholder.invalid`, then require the user to add
  and verify a real address before email-dependent actions. Never send to placeholders.
- **Facebook**: same missing-email handling.
- **Keycloak / enterprise**: OIDC preferred, SAML where required.

## Tenant self-service SSO
Do not just expose `authClient.sso.register()`:
- org owners and admins only, re-authentication required, audit logged
- verify domain ownership (DNS) before routing users to the provider
- guard discovery and metadata URLs against SSRF (https, no private ranges, no redirects there)
- require signed assertions, check audience, recipient, expiry and replay
- reserved provider ids rejected; tests for cross-tenant sign-in

## Authorization
Deny by default. Every resource query is scoped by tenant in the repository layer. Consider
Postgres row-level security as a second barrier (ADR). Each route has tests for: anonymous,
wrong user, wrong tenant, wrong role, allowed.

## Rate limiting and origin protection
- Edge: one rule on auth paths. Read the real paths from the generated routes (Better Auth uses
  names like `/api/auth/sign-in/email`, not `/api/auth/login`).
- App: Redis limits (see 01). Align with Better Auth's own limiter so they do not conflict.
- Bot check (Cloudflare Turnstile) on signup and password reset, verified server-side.
- API reachable only through Cloudflare Tunnel; no public Railway domain. Only then trust
  `cf-connecting-ip`.

## Data and compliance (US audience; get legal advice)
Privacy notice, data export and deletion, retention periods, CCPA/CPRA and other state laws,
COPPA if children could use it, CAN-SPAM for marketing mail, ADA/WCAG, GDPR for EU users.
Audit log for security events.

## Supply chain and secrets
Committed lockfile; release cooldown (pnpm `minimumReleaseAge`, verify the key); install
scripts allow-listed; `pnpm audit` / OSV and secret scanning in CI; GitHub Actions pinned by
commit SHA; least-privilege tokens; no secrets in repo, images, client bundles or logs.

## Checklists to map tests against
OWASP ASVS, OWASP API Security Top 10, OWASP MASVS (mobile).

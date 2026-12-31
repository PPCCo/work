# Archon notifications pack (researched 31 Dec 2026)

## Use
1. Unzip into the root of your Archon repository (creates `archon-notifications-pack/`), on a
   new branch.
2. In Claude Code (Opus 5.5): "Read archon-notifications-pack/PROMPT.md and carry it out."
3. Afterwards, delete the pack folder or archive it; Archon should then own the adapted copies.

## Critical review of the ChatGPT design
Keep: provider adapters, Mobile Message first, one GSM-7 segment, no public shorteners,
receipts are not approval, email fallback.

| Issue | Change |
|---|---|
| Separate outbox plus worker plus optional Redis | pg-boss enqueued in the same transaction is the outbox |
| Recommends Sender.net, but its own table says Resend | Resend |
| "Do not retry uncertain sends" as a blanket rule | Resend and Mobile Message support idempotency keys for 24 h: replay safely inside that window; never for Twilio or push |
| `queued / accepted / failed` | adds suppressed, unknown, delivered |
| `costCents` | Mobile Message returns credits |
| Missing | consent, suppression, preferences, quiet hours, dedupe, caps, signed webhooks, push receipts and token cleanup, sender ID registration |
| SSE for in-app | fine for web; database is the source of truth; mobile uses push + refetch |

## Things that need your attention
- Australian branded SMS sender IDs must be registered, or they show as "Unverified".
- Mobile Message reaches Australian mobiles only. US customers need Twilio and 10DLC
  registration.
- Hono 5 shipped on 8 Dec 2026 with breaking changes. The prompt forbids a silent upgrade.
- pg-boss cannot run on Cloudflare Workers; it needs a Node worker (Northflank).

## Limits
The templates are tested but partial (see seed/templates/README.md). The hook is pattern-based
and can be bypassed; CI and the reviewer are the backstop. Provider prices and limits change;
compliance notes are not legal advice, and non-Australian law was not researched. Claude Code
hook and skill formats should be checked against what Archon already uses.

## Sources
mobilemessage.com.au/llms-full.txt, resend.com/docs, npm package type definitions, Expo docs,
acma.gov.au, twilio.com pricing, code.claude.com/docs/en/hooks, Hono v5 release notes.

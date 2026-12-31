# Messaging compliance (engineering checklist, not legal advice)

## Australia [researched Dec 2026]
- SMS Sender ID Register: since 1 July 2026, unregistered alphanumeric sender IDs display as
  "Unverified". Register each sender ID (1-11 characters) before launch; it must link to the
  business (name, trademark, or .au domain). Registration takes time. Number senders are
  unaffected.
- Spam Act 2003 (commercial messages): consent (express or properly inferred), clear sender
  identification, working unsubscribe actioned within 5 working days and usable for at least
  30 days, no login required. Our standard: apply opt-outs immediately; keep consent evidence
  (who, when, how, wording); never pre-tick; never message someone to ask for consent.

## Other markets [not researched for this pack: get advice before launch]
US: TCPA and carrier rules (10DLC/toll-free registration, quiet hours), CAN-SPAM.
EU/UK: GDPR/PECR. Canada: CASL.

## Always
Classify every notification type as security, transactional, reminder or marketing. Only
security messages may override user preferences and quiet hours. Nothing overrides a STOP or
a hard bounce/complaint suppression. A delivery receipt is not proof of legal service,
acceptance or approval; record approvals through an authenticated or signed action.

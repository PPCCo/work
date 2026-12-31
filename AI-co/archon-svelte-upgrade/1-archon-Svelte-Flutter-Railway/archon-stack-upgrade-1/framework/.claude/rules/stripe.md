---
paths:
  - "**/billing/**"
  - "**/stripe/**"
  - "**/*stripe*"
  - "**/webhooks/**"
---

# Stripe rules

- **Secrets server-side only.** Secret/restricted keys and webhook signing secret live in API env. Use **restricted keys** with the minimum permissions. Client gets only the publishable key.
- Pin the Stripe API version explicitly in the SDK client; upgrade deliberately via ADR.
- **Never trust the client for amounts, prices, currency or entitlements.** Server looks up Price IDs from its own config/DB, creates the Checkout Session/PaymentIntent/Subscription, and the client only receives the session URL/client secret.
- Prefer **Stripe Checkout** (hosted) or Payment Element; never handle raw card numbers; stay SAQ-A. Use the **Customer Portal** for subscription management.
- **Webhooks**: verify the `Stripe-Signature` header against the **raw body** (Nest `rawBody: true`, a dedicated route excluded from JSON parsing/zod body pipe). Reject on failure with 400 and log a security event. Handle events **idempotently**: insert `event.id` into `processed_stripe_events` (unique) in the same transaction as the effect; return 2xx quickly and do heavy work via the outbox/queue. Handle out-of-order and replayed events (fetch the latest object state from Stripe when in doubt).
- **Source of truth for entitlements** is the local DB updated from webhooks (`checkout.session.completed`, `invoice.paid`, `invoice.payment_failed`, `customer.subscription.updated/deleted`, `charge.refunded`/disputes). The success redirect page is informational only.
- Send **idempotency keys** on every mutating Stripe call that could be retried.
- Money in integer minor units with currency; AUD default; tax via Stripe Tax or documented GST handling; show GST-inclusive prices where required.
- Store only Stripe ids (customer, subscription, price) and derived status; never store card data.
- Test mode in all non-prod environments; keys differ per environment; live keys never in CI logs or preview deployments.
- Tests: webhook signature failure, replayed event, out-of-order events, failed payment, refund, subscription cancel, price tampering attempt.
- **Mobile**: digital goods/subscriptions inside iOS/Android apps generally must use the platform's in-app purchase billing; Stripe is for physical goods/real-world services (and regional exceptions). Check current App Store/Play policy and record an ADR before adding Stripe to the Flutter app; consider RevenueCat if IAP is needed.

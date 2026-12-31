---
name: stripe-payments
description: Implement Stripe payments safely — Checkout/Payment Element, subscriptions, Customer Portal, signed idempotent webhooks, entitlements, refunds and tests. Use when adding billing, pricing pages, subscriptions or any Stripe API/webhook code.
---

# Stripe payments

Rules: `.claude/rules/stripe.md` (read first). Verify current Stripe API/SDK docs and pin the API version.

## Flow (default: Stripe Checkout + Customer Portal)
1. Products/Prices defined in Stripe; their ids mapped in server config (`billing.config.ts`), never accepted from the client.
2. `POST /v1/billing/checkout-session` (authenticated): server resolves customer (create/find, store `stripeCustomerId`), creates Checkout Session with `client_reference_id` = our user/org id, `idempotencyKey`, success/cancel URLs from config; returns URL. Web redirects (SvelteKit action → `redirect(303, url)`).
3. `POST /v1/webhooks/stripe` (`@Public()`, raw body, no zod body pipe): verify signature → transaction { insert `processed_stripe_events` (unique id) ; apply effect } → 2xx. Duplicate id ⇒ 2xx no-op.
4. Effects update `subscriptions`/`entitlements` tables (status, price id, period end, cancel_at_period_end). Feature gating reads **our DB**.
5. `POST /v1/billing/portal-session` for plan changes/cancellation/invoices.
6. Emails/notifications for payment failures via outbox.

## Events to handle
`checkout.session.completed`, `invoice.paid`, `invoice.payment_failed`, `customer.subscription.created|updated|deleted`, `charge.refunded`, `charge.dispute.created`. Fetch the latest object from Stripe when ordering is uncertain.

## Tests (all required)
Bad/missing signature → 400; replayed event → no double effect; out-of-order events; failed payment → entitlement downgrade; refund; cancel at period end; tampered price id/amount from client ignored; Checkout session creation unauthenticated → 401; cross-tenant portal access → 403. Use test-mode fixtures signed with a test secret.

## Web UI
Pricing page displays prices from the server (AUD, GST handling), i18n keys, accessible buttons, loading/error states; never `@stripe/stripe-js` secrets; `Stripe.js` loaded from Stripe (not bundled) when Elements are used.

## Mobile
ADR required for store billing policy before any Flutter payment UI.

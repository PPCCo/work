---
description: Add or extend Stripe payments (checkout, subscriptions, webhooks, portal) following the Stripe rules
argument-hint: <what to sell / flow>
allowed-tools: Bash, Read, Edit, Write, Grep, Glob, Agent
---

Use the `stripe-payments` skill. Requirement: $ARGUMENTS

Hard gates: (1) server-defined prices only; (2) signed + idempotent webhooks with raw body; (3) entitlements driven by webhook state in our DB; (4) test mode everywhere except production; (5) if the flow touches the mobile app, record the App Store/Play billing-policy ADR first. Finish with security review of the diff and the full webhook test matrix (bad signature, replay, out-of-order, failed payment, refund, cancel, price tampering).

# About the Product (SubbieSync)

SubbieSync Technical Specification (AU Construction Variation & Claim Shield)

### Purpose & Scope

SubbieSync enables Australian trade subcontractors to capture on-site variations, timestamped photo proof, and fast written/electronic sign-offs so extra work is documented before or immediately after execution rather than lost in disputes.

### Domain & Regulatory Requirements

* **Written Proof & Time Bars:** In Australian construction contracts—and under **Building and Construction Industry Security of Payment** legislation (such as NSW's Security of Payment Act)—undocumented verbal variations and missed notice windows frequently cause disputes or rejected claims. SubbieSync should capture structured variation details (who instructed, when, scope description, photo evidence, pricing basis) and generate clean PDF variation records and payment-claim schedules.
* **Zero-Friction Supervisor Sign-Off:** Site supervisors and builders often will not download a new mobile app just to approve a variation. SubbieSync must send a secure, rate-limited link (via SMS/email) that opens a fast **SvelteKit web view** where the supervisor can inspect photos, scope, and price, and submit an electronic sign-off with timestamp and IP/device metadata.

### Core Workflows

1. **On-Site Variation Capture (React Native):** Subbie selects project, snaps timestamped photos, records a quick voice/text description of the extra work, enters estimated hours/materials/price, and saves locally if offline.
2. **Drafting & Scope Structuring (Hono + Redis Queue + LLM):** Converts rough voice/text notes into a clear scope summary, itemization draft, and variation reference number while preserving raw audio/text and photos untouched.
3. **Supervisor Approval Link (Cloudflare + SvelteKit + Hono):** Generates a short-lived signed token stored/validated with Redis + Postgres; supervisor reviews and signs in mobile browser; generates a tamper-evident PDF snapshot stored in object storage and notifies the subbie via SSE/push.
4. **Progress Claim & Accounting Sync (SvelteKit + Hono):** Aggregates approved/pending variations by project into a claim summary and exports invoices/line items to accounting tools (such as Xero).

### Postgres Schema Outline (SubbieSync)

* `businesses` (`id`, `abn`, `trade_category`, `default_hourly_cents`, `markup_pct`, `created_at`)
* `projects` (`id`, `business_id`, `name`, `head_contractor_name`, `supervisor_name`, `supervisor_contact`, `contract_ref`)
* `variations` (`id`, `project_id`, `business_id`, `number`, `instructed_by`, `instructed_at`, `title`, `scope_summary`, `amount_cents`, `status` [`draft`, `sent`, `approved`, `disputed`, `invoiced`], `created_at`)
* `variation_attachments` (`id`, `variation_id`, `storage_key`, `mime_type`, `captured_at`, `gps_lat`, `gps_lng`)
* `variation_approvals` (`id`, `variation_id`, `signer_name`, `signer_role`, `signed_at`, `ip_address`, `user_agent`, `pdf_storage_key`)

### Key Hono Endpoints & SSE Channels

* `POST /v1/projects/:id/variations` and `PATCH /v1/variations/:id`
* `POST /v1/variations/:id/attachments/presign` (returns short-lived signed upload URL for photos/audio)
* `POST /v1/variations/:id/send-approval` (creates signing token, sends SMS/email via provider, queues notification)
* `GET /v1/sign/:token` and `POST /v1/sign/:token/submit` (public-facing token-scoped approval flow protected by Cloudflare WAF + rate limiting)
* `GET /v1/stream/projects` (authenticated SSE stream pushing `variation.signed` and `variation.disputed` updates to the subbie app/web)

### Non-Functional & Security Requirements

* **Offline-First Mobile Queue:** Local SQLite/MMKV queue on React Native with exponential backoff and `Idempotency-Key` headers so spotty site signal never drops a variation.
* **Immutable Audit Trail:** Once signed, lock the approved variation record and store a generated PDF hash/snapshot so post-sign-off edits cannot silently alter what was approved.
* **MVP Scope Boundaries:** Include project setup, offline photo/voice variation creation, LLM scope/line-item drafting, zero-login web approval link, PDF export, and basic variation register. Defer complex multi-stage head-contractor portals, full progress-claim adjudication workflows, and deep ERP connectors to Phase 2+.

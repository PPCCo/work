# About the Product (ShiftGuard)

> NOTE: This is the initial research, and is superseded by all the other documents in this folder.

### Purpose & Scope

ShiftGuard helps small-to-medium Australian NDIS and home-care providers reconcile rostered shifts, voice/text shift notes, compliance checks, and SCHADS award rules before payroll and NDIS claiming.

### Domain & Regulatory Requirements

* **Incident Escalation Flagging:** Under NDIS Quality and Safeguards Commission rules, providers must notify reportable incidents within strict windows—typically **24 hours** for death, serious injury, abuse/neglect, or assault/unlawful contact, and **5 business days** for non-harm unauthorised restrictive practices or follow-up details. ShiftGuard must detect incident risk keywords/signals in shift notes, immediately surface a high-priority alert in the ops console, and track notification deadlines.
* **SCHADS Award & Payroll Reconciliation:** Under the Social, Community, Home Care and Disability Services Industry Award (SCHADS), rules cover minimum engagements, broken shifts, travel between clients, higher duties, penalty rates, and sleepover shifts/allowances (including Fair Work Commission sleepover updates taking effect from 1 June 2026). Because award rules and enterprise agreements vary, ShiftGuard should compute **rule-based pay/exception flags** deterministically in code—never via LLM math—and export clean timesheets to accounting systems such as **Xero Payroll AU (Timesheets 2.0)**.

### Core Workflows

1. **Field Shift Capture (React Native):** Support worker views assigned shift, checks in/out (with offline queue support), records a short voice note or typed summary, logs travel/expenses, and flags potential incidents.
2. **Note Structuring & Compliance Check (Hono + Redis Queue + LLM):** Worker audio/text is processed asynchronously into structured shift sections (support delivered, participant response, goals progress, risk/incident flags) and checked against missing required fields or expired worker clearances/checks.
3. **Exception Queue & Live Updates (SvelteKit + Hono SSE):** Coordinators work a prioritized exception queue (missing notes, unverified travel, overtime/sleepover anomalies, participant budget thresholds, incident alerts) pushed live over SSE.
4. **Payroll & Claim Export (Hono + Postgres + Xero API):** Approved shift lines lock into an immutable payroll batch and sync to Xero Payroll AU timesheets and CSV claim exports.

### Postgres Schema Outline (ShiftGuard)

* `organisations` (`id`, `abn`, `ndis_registration_status`, `timezone`, `created_at`)
* `users` (`id`, `org_id`, `role` [`admin`, `coordinator`, `worker`], `schads_level`, `employment_type`, `status`)
* `participants` (`id`, `org_id`, `code_or_ref`, `care_plan_notes`, `budget_cents_remaining`, `active`)
* `shifts` (`id`, `org_id`, `participant_id`, `worker_id`, `scheduled_start`, `scheduled_end`, `actual_start`, `actual_end`, `shift_type` [`standard`, `sleepover`, `broken`], `status`)
* `shift_notes` (`id`, `shift_id`, `org_id`, `raw_transcript`, `structured_json`, `incident_flag`, `incident_severity`, `approved_by`, `approved_at`)
* `payroll_exceptions` (`id`, `org_id`, `shift_id`, `rule_code`, `severity`, `details_json`, `resolved_by`, `resolved_at`)
* `audit_logs` (`id`, `org_id`, `actor_id`, `entity_type`, `entity_id`, `action`, `diff_json`, `created_at`)

### Key Hono Endpoints & SSE Channels

* `POST /v1/shifts/:id/check-in` and `POST /v1/shifts/:id/check-out` (idempotent via `Idempotency-Key` header)
* `POST /v1/shifts/:id/notes` (accepts text or audio upload reference, enqueues transcription + structuring job)
* `GET /v1/exceptions` and `POST /v1/exceptions/:id/resolve`
* `POST /v1/payroll-batches/export` (validates unresolved blockers, pushes timesheets / generates export)
* `GET /v1/stream/ops` (authenticated SSE stream emitting `exception.created`, `note.structured`, and `incident.flagged` events)

### Non-Functional & Security Requirements

* Encrypt sensitive care/incident fields at rest (application-level envelope encryption or column-level controls where appropriate) and enforce TLS everywhere.
* Maintain append-only `audit_logs` for every edit to shift times, notes, exception resolutions, and exported payroll batches.
* **MVP Scope Boundaries:** Include shift check-in/out, voice/text note structuring, incident keyword/risk flagging, exception queue, and Xero timesheet export. Defer full rostering optimization solvers, client/family portals, and complex multi-award custom enterprise engines to later phases.

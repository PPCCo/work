# CleanVerify — Product discovery, requirements and go-to-market strategy

**Decision document | 1 January 2027 | Australia first; US second | Four developers**

> Recommendation: **conditional GO to paid validation; not yet a GO to an unrestricted MVP build.** The original concept identifies a real category but not a vacant market. Build a narrow, privacy-conscious quality assurance layer that customers can deploy without replacing their workforce system. Earn the right to expand with five paid pilots.

## 1. Executive decision

CleanVerify helps commercial cleaning contractors turn agreed scopes of service into verifiable records, resolve exceptions, and deliver credible evidence to their clients. The product should be known for **client-ready cleaning QA without another workforce app**. A scan is evidence of a submission, not proof that the work actually happened or that a surface is sanitary.

The initial target: independent office and strata cleaning companies with approximately 8–50 contracted locations, 10–80 workers, multiple supervisors and recurring client reporting. Prioritise Sydney to keep onboarding and field observation cheap. Delay simultaneous US launch until the AU pilot demonstrates repeatability, then validate US-specific expectations, pricing and employment/privacy obligations.

### 1.1 What changed from the supplied concept

| Original assumption | Finding | Decision |
|---|---|---|
| Per-building/unlimited cleaners is a unique gap | Swept already charges by location; Janitorial Manager pricing also depends on buildings [S4, S5] | Retain as simple packaging; not differentiation |
| Zero-app QR is unique | Autonix explicitly offers browser QR/GPS/photo proof; SealAudit offers no-native-app cleaning checklists [S6, S7] | Compete on workflow outcomes, simplicity, privacy and evidence reliability |
| Full suites force rip-and-replace | Some buyers value all-in-one systems, including payroll and scheduling [S8] | Target only accounts with a gap in QA or client reporting; do not claim all competitors require replacement |
| Mandatory live photo/GPS stops deception | Static QR can be copied; GPS can be inaccurate/spoofed; browser file capture cannot reliably eliminate gallery uploads | Evidence confidence labels, exception paths, sample inspections; no surveillance guarantees |
| 30 languages + photographic AI in MVP | Translation correctness and consent matter more than breadth; image cannot establish disinfection | Start with English plus 2–3 languages chosen by pilot; human approval; no AI quality scoring |
| 8–10 weeks with six developers | Four developers with sales duties, offline/photo/security work | 8–10 weeks constrained pilot release is possible; 12–14 weeks realistic production hardening |
| 420 customers at US$219 in 24 months | Arithmetic is fine but acquisition and market denominators unverified | Model bottom-up; use paid conversion and retention as evidence |
| Lock-in via stickers | Makes switching harder but not a durable moat | Earn loyalty through reliable history, templates and reporting; offer export |

### 1.2 Evidence strength

- **Strong:** public procurement explicitly asks for quality monitoring, reports, inspection protocols and correction procedures. Edward River Council's cleaning RFT schedule 15 is direct evidence [S1]. WA government guidance describes both agreed qualitative inspection measures and quantitative reporting [S2]. A NSW education contract includes performance reporting, site records and rectification [S3]. This does not imply every small private tender has these requirements.
- **Strong:** established commercial market and fragmented workforce. JSA's ANZSCO-based 2025 survey reports 38% full-time share (versus 69% across occupations) and median hourly earnings A$33; NSW accounts for 28.6% of employment in the February 2026 series [S9]. US BLS reports US$17.71 median hourly wage in May 2025 and projected annual openings of ~321,800 across 2025–35, mostly replacement needs [S10]. These are occupation statistics, not counts of eligible firms or fully loaded costs.
- **Moderate:** competing products and publicly listed prices establish a paying category, not willingness to buy CleanVerify. Capterra reviews of Swept include positive views of centralised workflows and individual reports of slow/crashing app and reporting friction [S8]; old reviews are not representative or proof of current performance.
- **Weak/unverified:** price sensitivity, multilingual barriers, lost tenders, number of firms with 8–50 sites, and effectiveness of a verification layer. Validate from anonymised real records and observed work. Do not claim a dollar amount of loss from the supplied brief as a fact.

## 3. Market and segments

| Segment | Need and adoption | Initial priority |
|---|---|---|
| Offices / strata, 8–50 sites | Recurring scope, after-hours work, accessible buyer, repeated QA | P1 |
| Gym / retail chains | Repeated visits and supplies; possible large zone volume; privacy in changing rooms | P2; photo-free sensitive spaces |
| Multi-site contractors >50 sites | High value, procurement/security, integration, entrenched software | P2, one learning account only |
| Clinics, schools, aged care | Strong documentation but high photo/privacy/safety and infection-control risk | Later, only non-sensitive pilot areas by exception |
| Micro operators <8 sites | Lower reporting load, low price ceiling | Exclude except strong design partner |
| Residential/domestic / one-off cleaning | Different workflow and pricing | Exclude |
| Facility management buyers | Secondary beneficiaries, may influence contractor acquisition | Invite to interviews; enterprise buyer later |

Primary ICP qualification: multiple recurring sites, active exception/inspection process, at least monthly client-facing reporting, identifiable budget owner, existing spreadsheet/paper/chat or frustrating QA module, permission to place QR codes, enough field workers with phones or shared device, and one supervisor willing to champion pilot. Disqualify if needs payroll, labor compliance, medical-grade evidence, full workforce replacement, compulsory monitoring or free-only use. Avoid clients already satisfied with their platform.

### 3.1 TAM/SAM/SOM (planning sensitivity, not verified counts)

The brief's national firm totals and 45,000 addressable companies were not confirmed; occupation numbers cannot be converted directly into firms. Before investor use, retrieve ABS Counts of Australian Businesses by ANZSIC 7311 and employment size/state, noting industry grouping may mix activities; US Census CBP/SUSB NAICS 561720 establishments vs firms, size bands, remove domestic and non-employing where possible, estimate contractor multi-site share through interviews/directories. Avoid double-counting franchises and sites.

At proposed A$250 monthly ARPA, illustrative 1,000 / 3,000 / 8,000 eligible Australian firms imply A$3m / A$9m / A$24m annual serviceable ceiling. These are sensitivity assumptions, not market estimates. Near-term reachable market = manually identify 250 qualified operators in Sydney/Melbourne/Brisbane, test paid conversion; 10% penetration would be only 25 accounts. At 40 accounts × A$250 = A$10k MRR. The 47-name prospect list is a starting cohort, not qualified market size.

## 4. Competitor challenge

Public product pages accessed for this report; currency and billing cadence must be reconfirmed before commercial comparisons. USD where explicitly listed; '$' where page excerpt did not establish currency.

| Product | Current published evidence | CleanVerify opportunity / challenge |
|---|---|---|
| Swept [S4] | Optimize from $150/month and Scale $225/month, up to 15 locations, unlimited users; inspections, photos, checklists, GPS, language support; Scale client portal | Strong direct adjacent competitor. Narrower QA overlay must be meaningfully easier, not merely cheaper; do not claim per-seat |
| Janitorial Manager [S5] | Location/features/service-based price, small operations start at $1,000 (confirm cadence/currency); QR inspections and cleaning requests | SMB-friendly setup and transparent tiers, not QR novelty |
| Clean Smarts [S11] | $125/mo first 10 + $6/user; Expert $200 + $8/user, QR feedback, portal, photo tasks | Unlimited cleaner economics may help with casual crews; full suite may be better if replacing operations |
| CleanTasker [S12] | USD pricing, limited starter sites/user; photo verification, audits, roster, free client accounts, reports and portal depending tier | Strong overlap; compare actual workflow and support in Australia |
| Autonix [S6] | No-app QR, GPS and photo evidence, advertised $99/mo or $999/yr | Closest to proposed field workflow; benchmark whether actual recurring QA/corrective actions/client outcome are stronger |
| SealAudit [S7] | Browser QR, no sign-in for casual workers, checklists and exceptions | Direct concept competitor; need superior deployment and client experience |
| CleanCalendar Track [S13] | Scheduled zones, QR and mobile/PIN browser workflow | Confirms no-app is table stakes |
| SafetyCulture [S14] | General inspection platform with lighter-access seats | Strong configurable QA alternative; avoid blanket pricing claims |
| Paper/WhatsApp/spreadsheets | Familiar and low explicit fees | Main substitute, migration and duplication are real costs |

**Required competitive usability study:** use public demos/trials with synthetic scope, same 3 buildings/6 zones/2 cleaners/1 facility manager, compare time to first completed visit, clicks, poor reception recovery, unanswered exceptions, client access permissions, report generation, monthly total cost incl taxes/implementation. Ask 10 buyers what they already use and why they do not simply switch on QA. Do not misrepresent competitor or scrape account data.

Differentiation test: (1) in <30 minutes configure one simple site from an existing scope; (2) median additional worker diary effort <45 seconds per checklist submission, with a low-frequency risk-based sampling strategy; (3) find and share client-approved evidence in <2 minutes; (4) closed-loop actions without replacing roster/payroll. Each is a target, not a claim. If competitive trials match these and prospects won't pay, pivot to a reporting/exception integration bolt-on or stop.

## 5. Product discovery and validation

### 5.1 Hypotheses and acceptance thresholds

| Hypothesis | Test with real records | Go threshold (proposed) |
|---|---|---|
| Disputes and reporting are costly | Last complaint, last report, 4-week admin diary and contract renewal process | ≥8 of 15 qualified owners report recurring pain and can quantify 2+ hours/week across portfolio |
| Separate QA worth paying | Present actual pilot price after prototype; ask to sign/pay | 5 paid agreements, not just LOIs |
| Cleaner UX workable | Observe 10+ cleaners across language/device/network mixes | ≥80% of eligible obligations submitted after ramp-up; median added time ≤45 sec per submission |
| Client value | 5 facility manager interviews, one independent review per pilot | ≥4 of 5 pilot customers have a client review report and confirm it useful |
| Cost savings | Compare sample weekly report production and complaint lookup with baseline | ≥30% median reduction in admin time, no increase in serious missed issues |
| Sustainable | Onboarding log, support time, retention | ≥3 of 5 convert at standard or founder recurring tier; setup ≤2h per customer + site work; support trending <1h/account/month |

Sample biases: founder contacts, cleaner surveillance concerns, pilot novelty and customers with complaints are not representative. Monitor median + range, compare similar sites and windows, no claim of causation on churn/tenders from 30 days. Track explicit no-purchase reasons. Avoid designing to vocal prospects only.

### 5.2 Discovery interviews (ask for evidence, not agreement)

**Owner / operations:** Walk me through last threatened renewal. What did it cost, what evidence was missing, how did you respond? Show last two QA reports anonymised; how long and who? What tools are paid for and what modules unused? Who needs to approve a site/sticker? What would make a second system unacceptable? How much actual time can be redeployed? How did you handle the last out-of-scope request? Would you approve A$149 paid 45-day pilot? Who signs and when?

**Supervisor:** Show recent inspection and unresolved issue. Is a failed item assigned to someone? How are overdue tasks escalated? Who decides whether an issue is actually resolved? Where would false positives waste time? Is a schedule or checklist already maintained elsewhere?

**Cleaner (voluntary, paid-time session):** Show your normal start/finish workflow. Which instructions are unclear? Do you have data, shared device, gloves or poor coverage? Which tasks need an exception? How would you like to report a mistake? What monitoring feels excessive? Preferred language, text size, symbols? Observe prototype without coaching.

**Facility manager:** How do you judge quality at monthly review? Which evidence do you trust and which do you reject? What is sensitive or prohibited to photograph? How do you request rectification or extra work? Do you want PDF, digest or portal? Who can access? Would seeing open exceptions help or worry you?

**Tender consultant/supplier:** Which evidence is commonly requested? Which buyer types? What evidence can suppliers introduce without conflicts? Would you introduce two qualified businesses after seeing product? What commercial conditions apply?

## 6. Personas and jobs

| Persona | Job to be done | Success |
|---|---|---|
| Owner / director (buyer) | Protect reputation and efficiently show delivery | QA costs and high-risk accounts visible; renewals supported |
| Operations / QA manager (champion) | Know which agreed tasks need attention | No hidden exceptions, fast escalation and reports |
| Site supervisor | Inspect against scope; assign & verify | Mobile audit <10 minutes for typical checklist; due actions visible |
| Cleaner (daily user) | Understand required work and report blockers with little friction | No app/password per scan; paid work time, accessible instructions |
| Client facility manager | Confirm service and see issues resolved | Site-scoped summary, meaningful confidence and history |
| Finance/billing admin | Capture authorised extras | Export approved work request evidence (later), not payroll |
| Platform support | Troubleshoot without unrestricted data access | Tenant-specific diagnostics and auditable emergency access |

## 7. Product scope and roadmap

### Phase 0 — 2 weeks: paid discovery before broad development

One founder runs sales; another builds disposable clickable prototype with synthetic data and printable demonstration QR. Create a real pilot order form with transparent start date, payment conditional on delivery and refund if never launched; no collection of real photos until privacy/security gate. Interview 15 owners, 5 supervisors, 10 cleaners, 5 facility managers. Offer manual assisted reporting if necessary and disclose it. Five paid commitments or paid pilot invoices by day 30 is the goal; don't count vague interest. If fewer than 3 after 50 qualified conversations, revise offer before further build.

### Phase 1 — MVP release (8–10 weeks after discovery; harden to 12–14)

| ID | Feature / priority | User story and testable acceptance |
|---|---|---|
| CV01 | Tenant setup, site / client / zone (P0) | Owner creates sites, assigns client contacts and supervisors; archived zones cannot generate tasks; CSV import preview with row errors and dedup |
| CV02 | Templates and recurring scope (P0) | Configure daily/weekday/weekly obligations and local due window, per-zone exclusions, start/end, holidays/manual pause; each published revision freezes applicable translations and scoring; changes future only |
| CV03 | QR generation (P0) | PDF print sheet with human-readable zone and unique opaque random token; site-specific revoke/reprint; old token rejected; separate worker/public codes; no sensitive address/personal info encoded |
| CV04 | Worker access (P0) | Scan using camera opens responsive web page. Invite/code links worker identity with short PIN/passkey fallback; remembered device session, per-site membership, time-limited token; no account creation each scan; anonymous mode only if explicitly labelled team self-report |
| CV05 | Checklist + exceptions (P0) | Done/not done/not applicable/blocked with reason; outstanding required tasks prevented from being silently marked complete, submit idempotently; display task scope clearly; client may see incomplete |
| CV06 | Photo policy (P0) | Optional or required by task where allowed, compress to ~250–500KB, preview/remove, mark pending upload; no photo in sensitive zones; exception reason accepted when required proof impossible; no claim of guaranteed live capture |
| CV07 | Weak connectivity (P0) | Cache previously authorised checklist data, local encrypted/minimal queue where feasible; show pending/offline/sent/rejected; explicit manual retry on iOS; first scan offline may require supervisor fallback; revoke queued access at upload |
| CV08 | Supervisor inspection (P0) | Score each observable criterion pass/fail/N/A or configured scale; weight and N/A denominator documented; snapshot version; free note and photo; no worker self-check conflation |
| CV09 | Corrective actions (P0) | Source from blocked/missed obligation, failure or client issue logged by supervisor; owner, due, priority, status, resolution note/evidence, independent verification when required; reopen preserves history |
| CV10 | Exception dashboard (P0) | Filters by site, date, reason; overdue due windows and pending evidence; no negative inference from unavailable GPS; dedup alerts; assigned users see only their sites |
| CV11 | Client portal (P0) | Invited site-scoped viewer, report period, completion vs expected, inspected quality, open/resolved client-visible issues, approved photos only; no worker IDs/GPS/raw notes; link expires, can revoke; audit access |
| CV12 | Digest & PDF (P0) | Weekly/monthly reporting by site/local time with version, sample counts, unknowns, issue history; asynchronous generation, preview/release, signed link instead of sensitive attachment; email bounce and retry state |
| CV13 | Tender capability sheet (P1) | One-page templated branded explanation, demo records clearly marked, actual metrics only from approved data; PDF export; no certification badge |
| CV14 | Languages (P0) | English + pilot-selected 2–3 translated UI/task packs (e.g. Nepali, Spanish, Mandarin subject to interviews), approved translations, fallback, RTL if selected, icons plus text; no automatic instructions for hazardous cleaning |
| CV15 | Owner admin & billing (P0) | Manual invoice for pilot; Stripe hosted checkout/portal before self-serve, webhook reconciliation, entitlement/site cap; no card data stored, no destructive suspension |
| CV16 | Security, retention, export (P0) | Role/scope checks for all routes and files, event history, user revoke, customer export, data retention and deletion, restore drill; test cross-tenant attempts |
| CV17 | Optional GPS snapshot (P1 behind feature flag) | No background tracking; site policy and notice, approximate location only with explicit browser prompt, accuracy/time/radius check; uncertain, denied or offline routes to review; no payroll or disciplinary decisions |
| CV18 | Basic customer issue form (P1) | Invited viewer reports an issue with area/severity, optional safe photo; separate from public occupant code; link to corrective action; staff acknowledge |
| CV19 | Admin dashboard (P0) | Tenant provisioning, billing health, delivery failures, queue lag, support diagnostics with masked metadata; no default access to tenant evidence |

P0 = pilot-critical. P1 = only if validated with spare capacity. No public occupant feedback, native app, automated extra invoicing, SSO integration, complex score designer, full custom PDFs, workforce shift roster, or customer-facing AI in MVP. MVP should not be marketed as having Phase 2 features. Extra billable work can be measured manually via customer-approved requests in pilot, but no automatic invoice.

### Phase 2 — months 3–6, gated by conversion and usage

- Public occupant QR for feedback/restock, separately branded and tokenised, CAPTCHA/rate limits, PII warnings, spam triage, not anonymous access to cleaner tasks.
- Out-of-scope work: contract boundary reference; request → quote estimate → explicit client approval → delivery evidence → export to invoicing; amount/tax/currency, approved contact, cancellation and credit; no auto-billing.
- Repeat-failure and SLA alerts, root-cause tags, weekly digest improvements, report branding, configurable inspection sampling, comparison of sites with comparable scopes; export evidence pack by selected issue.
- Integrations: CSV roster import first; one connector (Deputy/Tanda/Connecteam or Xero) based on 5 customers requesting same integration. Use API scoped credentials, source provenance, failure handling and reconciliation; never write payroll data. Do not promise partner API rights before checking.
- User-approved translation suggestions/cached versioned translations; 5–10 languages if pilot demand.
- Device-independent NFC optional as alternative QR; avoid hardware lock-in.
- Image quality checks limited to blur/light/duplicate hints, opt-in and reviewed; no sanitation claim. Optional QR health check (last use / damaged tag).

### Phase 3 — months 7–12+ only on demand

Multi-branch and franchise hierarchies, SAML/OIDC SSO with SCIM if demanded, facility manager multi-contractor view (isolated agreements), custom domains, advanced retention controls, benchmark trends with opt-in aggregation, API/webhooks, single-region US deployment, configurable tender narratives and evidence bundles, enterprise audit/export. Healthcare/school templates only with qualified domain review and explicit customer suitability; do not claim infection control or ISO accreditation. Native Expo app only if browser offline limitations demonstrably block adoption; deployment costs and app stores are otherwise unnecessary.

### Explicit out of scope

Payroll, award calculations, wage/attendance enforcement, rostering/dispatch, accounting ledger, invoicing collection (except own subscription), chemical dosing advice, medical certification, facial recognition, employee productivity scoreboards, continuous GPS, CCTV, employer monitoring without lawful notice, automated disciplinary action, generic marketplace and mandatory customer app. Avoid AI-generated cleaning safety instructions.

## 8. User interface, navigation and reporting

### 8.1 Information architecture

```mermaid
flowchart TD
  O[Owner workspace] --> D[Overview: exceptions]
  O --> S[Sites and scopes]
  O --> I[Inspections]
  O --> A[Actions and client issues]
  O --> R[Reports and tender pack]
  O --> T[Team and access]
  O --> B[Settings and billing]
  C[Cleaner QR page] --> L[Language and site confirmation]
  L --> K[Checklist]
  K --> X[Exception or evidence]
  X --> Y[Submit / pending / receipt]
  P[Client portal] --> Q[Site summary]
  P --> U[Reports]
  P --> V[Open and resolved issues]
```

### 8.2 Screen requirements

| Screen | Layout / key actions |
|---|---|
| Owner overview | Header site/date filters, 4 cards: expected coverage, inspection pass rate with sample size, overdue actions, report delivery. Primary tab "Needs attention" grouped critical/due/late, site summary table; no rainbow chart overload |
| Sites list | Search, active/paused, client, site champion, overdue count, last report; add/import; no misleading universal site score |
| Site detail | Tabs: Scope, Zones & QR, Activity, Inspections, Actions, Reports, Access; visible draft/published versions; export QR |
| Template editor | Left task groups; right task config/frequency/evidence; preview mobile and translation; publish confirmation with effective date |
| Cleaner interface | Large zone label and shift/date; language switch, 44px+ tap targets, visible progress not gamified, task cards with done/blocked/not applicable, conditional photos, one submit bottom action, offline status and undo before submit; no hidden timers |
| Supervisor audit | Site/zone select, pass/fail/N/A buttons, fail reason and photo where authorised, save/resume; action assignment |
| Action inbox | Priority, issue/source, owner, SLA deadline, status; detail timeline, assign/respond/verify/reopen; client-visibility toggle with preview |
| Report builder | Select period/site, preview counts and confidence, select approved evidence, release; delivery history and resend |
| Client portal | One site selector only for assigned sites, summary of planned vs submitted obligations, inspection sample, open issues, response times, downloadable PDF; no raw GPS or employee details |
| Platform console | Tenant state, payment and email failures, queue age, storage and errors; explicit break-glass access with reason and approval; audit trails |

Accessibility: WCAG 2.2 AA design goal; keyboard/screen reader support, focus visible, high contrast, no colour-only statuses, RTL where needed, plain language, 44px target, device test on lower-end Android and Safari. Worker flow tested with gloves and bad reception; keep field effort low via grouped checklist and photo sampling rather than per-task/photo by default.

### 8.3 Metrics and reports

- **Coverage:** accepted obligation submissions / eligible obligations due; denominator excludes documented cancelled/paused windows, not regular missed tasks. Show submitted, late, blocked, missed, pending, waived separately.
- **Task declaration rate:** applicable completed items / applicable scheduled items; N/A/blocked separately; not quality assurance score.
- **Independent inspection pass:** weighted earned / eligible possible points; N/A excluded, disclose number of audited items/sites, period and version; no inference for unaudited zones.
- **Corrective actions:** open/overdue, median time from creation to verified closure; reopen rate, repeat issues; SLA due vs actual, calendar vs business time configured.
- **Evidence completeness:** submissions with policy-required evidence accepted / required; photos pending/rejected counted separately; confidence dimension not ranking of workers.
- **Client reporting:** delivered vs bounced, time to generate, portal views (aggregate, consent-aware); optional client rating with sample count.
- Weekly digest exception-first: upcoming/overdue critical, positive completed summary, report link, report period, 2–3 sample photos if approved. Monthly report includes coverage, independent inspections, issue aging, closure trend and notes. Tender pack uses real authorised periods or labelled sample.
- Owner alert preferences: missed window after grace, repeated failure over configured count, critical issue immediate to responsible on-duty manager, action SLA approaching, upload failure, report generation failure. Quiet hours, digest routine, dedup per event/window, escalation only once; no notifications to off-duty workers by default. Client notices limited to agreed visibility and service expectations.

## 9. Use cases and edge cases

### Core journey

```mermaid
sequenceDiagram
  participant M as Operations
  participant W as Cleaner browser
  participant API as CleanVerify
  participant S as Supervisor
  participant C as Client
  M->>API: Publish scope and QR
  W->>API: Scan + verify short session
  API-->>W: Applicable version and obligation
  W->>API: Submit responses and optional evidence
  API-->>W: Receipt or explicit pending
  API->>S: Exception requiring review
  S->>API: Assign and verify correction
  API->>M: Report ready for release
  M->>API: Approve snapshot
  API-->>C: Site-scoped link
```

| Case | Required behaviour |
|---|---|
| Same QR scanned twice / two workers | One obligation may accept multiple submissions as append-only revisions; distinct worker attestations; latest approved effective record; idempotency key prevents accidental duplicates |
| QR copied or tampered | Public code is locator not auth; membership required; validate token/version; revoke and replace; unusual patterns flagged for human review |
| No GPS, indoors, location inaccurate | Allow submit with "location unavailable/uncertain"; supervisor review; never falsely claim absence |
| Photo blocked or people present | Alternative attestation reason, no inappropriate photos; supervisor may accept exception; mandatory photo rule cannot override prohibited zones |
| Offline initial scan | If no prior cache, cannot safely identify zone; show offline guidance and supervisor fallback; never pretend saved. Previously authorised cached record queued, timestamp client/server distinguished |
| Upload interrupted, device lost or shared | Queue retry with bounded duration; visible pending; logout clears cached personal data, confirmation/warning for unsent submissions; support alternative record with provenance |
| Template revised during work | Record old version if valid obligation; review outdated attempt and avoid accidental loss; changes not retroactive |
| Overnight/weekend/DST | Site IANA timezone and window start date, handle overnight spans, DST duplicate/missing hour deterministically; prevent multiple obligations |
| Vacant/locked room | Blocked reason, not passed; action or documented waiver with manager identity |
| Client terminated / site archived | Stop future obligations/resend; revoke access promptly; retention/export under contract, preserve approved history |
| User leaves / contractor transfer | Revoke memberships/sessions immediately; historical pseudonym preserved where necessary |
| Client complaint disagrees with check | Keep both, investigate, record corrective action and resolution; never auto-dismiss due to photo |
| Inspection failure / urgent hazard | Escalate to supervisor, follow customer safety procedures; not an emergency dispatch system |
| Billing failure | Webhook reconciliation and grace, notice before limitations; allow export and access to past records; no deletion |
| Report sent to wrong contact | Revoke links, record incident, assess privacy notification; avoid embedded attachments by default |
| Data deletion/legal hold | Tenant-scoped policy, log approval, protect required hold, expiry deletion plus backups cycle |
| Public feedback abuse (P2) | Separate tokens, throttle, moderation, do not expose worker identities or lists |

## 10. AuthN, AuthZ and security requirements

Use established managed OIDC authentication (choose provider by pricing, regions, passkey/MFA, exportability and SLA). Do not build password store. Prefer passkeys for owners/admins with backup recovery codes; TOTP if unavailable. Client viewers use verified email magic links or passkeys; short-lived, one-time redemption server-side, session bound, no permanent bearer links. Workers use scoped invite / device session + PIN or passkey, rate-limited PINs, short session reauth on shared devices; no personal email required if employer issues ID. A QR is never an authorisation token by itself. If team-level mode allowed, label as anonymous/shared submission, no individual attribution. Reject expired/revoked scope; worker can resume current authorised task without repeated OTP. Tenant policies can strengthen authentication.

| Role | Scope | Permissions | MFA |
|---|---|---|---|
| Platform security admin | Platform | Provision tenant, manage service and incident; no routine evidence view | Mandatory phishing-resistant |
| Support operator | Assigned case | Masked metadata; time-bound approved impersonation only when necessary, read-only default | Mandatory |
| Tenant owner | Own company | Billing, admins, retention, reports, export, configure tenant | Mandatory |
| Tenant admin / ops | Own tenant or branches | Sites, users, scope, reports, actions; no owner transfer or billing unless granted | Mandatory |
| Site supervisor | Assigned sites | Inspect, task review, actions, approved evidence, release if granted | Mandatory (remembered trusted sessions) |
| Cleaner | Assigned site/zone obligations | Submit/update own draft, view own receipt; no team/client data | Not blanket; scoped session/PIN/passkey; step-up for device enrollment |
| Client manager/viewer | Explicit client-site assignment | View released reports, approved evidence, own issue requests (if enabled) | Optional by default; require tenant policy or high-risk client/export |
| Finance | Tenant billing only | Subscription and own billing/export; no worker photos | Mandatory |
| Public occupant (P2) | Specific feedback route | Submit only, no read | None; rate limit/abuse protection |

Deny by default; enforce tenant + role + resource/site + action on every API, SQL and object download; role names never enough. Model permissions separately (site.write, inspection.create, action.verify, report.release, evidence.view, roles.manage, billing.manage, export.create, retention.manage). Use short-lived signed object access after server authorisation, no public buckets. Postgres composite tenant keys + RLS defense in depth, including jobs and exports; server validates token issuer/audience and resolves tenant server-side. Verify cross-tenant IDs, client scope, role elevation, QR enumeration and cache boundaries with automated tests.

**Step-up (recent MFA/passkey required):** owner transfer, grant admin/supervisor or remove MFA, reset another user's factors, invite new client or bulk export sensitive data, change data retention, export/delete tenant, modify payment details, change SSO, access raw evidence via support, generate long-scope API keys. For destructive deletion require explicit typed confirmation and separate approval where possible, retention delay. Routine inspection/checklist/task assignment and read of released reports should be fast. Audit actors, time, resource, change/reason, never secrets. Rotate refresh tokens, revoke on membership change, HttpOnly Secure SameSite cookies, CSRF, CSP, rate limiting, redaction of logs. Use backup codes and verified recovery (no insecure email-only admin reset).

Privacy: collect only data needed for QA, no continuous tracking, no images of people, faces, screens, documents, children, patients, keys/access codes, or occupied bathrooms/changing rooms. Site-admin policy prohibiting photos in sensitive zones. Strip EXIF incl GPS from photos; keep separate minimal authorised location confidence (e.g. in/out/uncertain, accuracy band); server re-encode, verify image magic bytes and limits, scan uploads, quarantine unapproved evidence. Tenant privacy notice and worker access/correction mechanism; set retention by agreement (proposed raw photos 90 days, QA records 12 months, configurable lawful holds), deletion jobs incl old versions/backups lifecycle. Do not send identifiable evidence to LLMs. Client export excludes raw worker details. AU privacy obligations vary with circumstances; NSW workplace surveillance law includes notice requirements generally 14 days before covered surveillance unless agreed shorter, and additional tracking rules [S15, S16]. Obtain legal review and worker consultation prior to GPS/photo pilot; allow alternative device/method. Fair Work right to disconnect [S17]; no unpaid mandatory app work or after-hours alerts by default. US state-specific monitoring, employee privacy, data handling and communications rules must be reviewed before launch. No claim of legal compliance or certification.

## 11. Technical architecture

Recommend modular monolith with SvelteKit responsive app/PWA, Hono TypeScript API on Northflank, PostgreSQL, Cloudflare WAF/DNS/rate limit and private R2 object storage; Redis optional for ephemeral rate limits/cache, not source of truth. GitHub Actions, separate dev/staging/prod and secrets, CI migrations. One regional deployment initially, confirm provider data regions including backups/objects/translation/subprocessors before making AU residency commitments. Managed auth, Stripe Billing hosted, transactional sender (Postmark/Resend or existing provider only if transactional APIs and delivery webhooks appropriate); Sender for consented marketing separately, separate sending domain/reputation. No React Native initially. Avoid Kafka, microservices, Kubernetes, search cluster, embeddings, Temporal until justified.

```mermaid
flowchart LR
  W[Cleaner mobile browser] --> E[Cloudflare edge]
  O[Owner / supervisor web] --> E
  C[Client portal] --> E
  E --> S[SvelteKit]
  S --> A[Hono modular API]
  A --> I[Managed identity]
  A --> P[(PostgreSQL)]
  A --> R[(Private object storage)]
  A --> Q[(Job outbox in Postgres)]
  Q --> J[Background worker]
  J --> P
  J --> R
  J --> M[Transactional email]
  A --> B[Stripe hosted billing]
  B --> A
```

### 11.1 Modules and core model

Tenant, membership, actor, client, site, zone, QR token, scope template/version, task template, recurrence rule, obligation, submission/version, task response, evidence object, inspection/version, inspection result, action, action transition, client issue, report snapshot, delivery, audit event, subscription and entitlement. Every business row tenant-scoped; clients and sites mapping may be many-to-many only within tenant. Composite unique keys e.g. (tenant_id, zone_id, rule_id, local_window_start); optimistic concurrency on edits; immutable events + correction records rather than overwriting proof.

```mermaid
erDiagram
  TENANT ||--o{ SITE : owns
  TENANT ||--o{ MEMBERSHIP : grants
  CLIENT ||--o{ SITE : contracts
  SITE ||--o{ ZONE : contains
  ZONE ||--o{ QR_TOKEN : identifies
  ZONE ||--o{ OBLIGATION : schedules
  TEMPLATE_VERSION ||--o{ OBLIGATION : defines
  OBLIGATION ||--o{ SUBMISSION : receives
  SUBMISSION ||--o{ TASK_RESPONSE : declares
  SUBMISSION ||--o{ EVIDENCE : supports
  SITE ||--o{ INSPECTION : assessed
  SITE ||--o{ ACTION : remediates
  SITE ||--o{ REPORT_SNAPSHOT : reports
```

State machines:
- Obligation planned → open → accepted / blocked / missed / waived; late submission logged; not silently reclassifying historic missed record.
- Submission draft(local) → pending upload → accepted / rejected / superseded; immutable accepted evidence metadata.
- Action new → assigned → in_progress → resolved_pending_review → verified_closed; reopen links original; ignored only with reason.
- Report draft → reviewed → released → delivery pending → delivered/bounced; amendment new snapshot and previous version marked superseded.

### 11.2 API examples

REST JSON, OpenAPI validation (Zod/JSON schema), request IDs, pagination, idempotency keys and version preconditions; no need for realtime SSE until demand (manual refresh/poll dashboard initially).
- POST /v1/sites, /sites/import/preview, /zones, /templates/:id/publish, /zones/:id/qr/rotate
- GET /q/:opaqueToken (resolver only, no resource data prior to worker auth); POST /worker/session/exchange; GET /worker/obligations/:id
- POST /evidence/uploads (restricted size/content/type); direct PUT private signed URL; POST /evidence/:id/finalize checks hash/size/quarantine; POST /submissions using server-resolved membership and obligation version
- POST /inspections, /actions; PATCH /actions/:id with transition/ETag; POST /actions/:id/verify
- POST /reports/generate and /reports/:id/release; GET /client/sites/:id/reports; download token after scope check
- POST /billing/checkout; /webhooks/stripe (raw-body signature, unique event id; reconcile state), /webhooks/email (signature, replay protection).
- GET /exports, POST /exports; separate compliance-controlled deletion jobs.

### 11.3 Scheduling and retries

Postgres outbox inserted in same transaction as domain change; job table fields tenant_id, kind, payload reference, run_at, status, attempts, lease_expires, dedupe_key, last_error. Worker claims with FOR UPDATE SKIP LOCKED, idempotent handlers, exponential backoff + jitter, dead-letter/manual retry; scheduler uses durable cursor, local service windows converted to UTC, unique constraints for catch-up and DST. Report snapshots once per site + period + version; delivery key per channel/recipient/report. Metrics on oldest pending, retry, dead-letter. Use existing simple worker for short jobs; Temporal only when many multi-day workflows with complex external steps, signals, cancellation, compensation and recovery justify platform overhead. No unnecessary additions. R2 lifecycle and separate quarantine/approved keys.

### 11.4 Scale plan and nonfunctional requirements

| Measure | Pilot target / scale design |
|---|---|
| Mobile performance | p95 interactive under 3s on representative mid-tier phone/4G; API p95 <500ms excluding uploads; test weak network, not promises |
| Reliability | 99.5% service target pilot, 99.9% after operational maturity; maintenance disclosed; error budgets |
| Durability | Acknowledge evidence only after confirmed upload/accepted record; no silent data loss; RPO <24h, RTO <8h pilot via backups/restore drill; improve after scale |
| Data | 10k sites × 10 submissions/day = 100k/day, 3m/month; 1 photo at 300KB = ~900GB/month, ~2.7TB rolling 90 days. At 100k sites, 1m/day and ~9TB/month. Peak requests much higher than average (~1.2/s and ~11.6/s submissions respectively); simulate 20× burst and multipart requests |
| Millions of users | Staff count not concurrency. At 1m workers × 4 submissions/day = 4m/day (~46/s average, 20× burst ~926/s). 25% sampled photos × 300KB = 300GB/day; ~9TB/mo. Estimate separately by retention and policy; separate storage from compute |
| DB evolution | Start one managed primary, indexes (tenant, due/status/date), bounded page queries; pool connections; monthly partition large append-only tables only after measurement; read replica/materialised summary as demand, tenant noisy-neighbour quotas |
| Cost control | Direct signed object uploads, resize before transfer/reencode, preview thumbnails, lifecycle delete, email digest not per check, cached translation, asynchronous PDFs, per-site fair-use photo budgets; protect from upload abuse |
| Security and quality | automated tenant isolation, replay, expired token, role step-up, offline sync, duplicate upload, DST, snapshot/export and accessibility e2e; restore and load tests; alerts on p95/5xx, queue lag, delivery, spend and tenant errors |

Illustrative monthly costs (not provider quotes): prototype A$100–300; early SaaS A$300–900 for compute/DB, logs, transactional delivery, auth, storage, backups; per-account marginal target A$15–35 before founder support. At 10k sites, price photo storage as GB-month × verified regional rate plus operations, logs, backups, PDF CPU and email volume; include support as material cost. Provider quotes and security/data residency confirmation required before procurement. Stripe fees/FX/taxes extra. Avoid storing all full-resolution originals; control spend using photo sampling and retention with explicit customer terms.

## 12. Data collection and transformation strategy

**Yes:** operational data first-party, structured and audit-friendly. **No:** external scraping/data lake, RAG/embeddings, generic web collection, agents or autonomous decisioning required for MVP.

| Stage | Design |
|---|---|
| Ingest | Admin CSV/client scope, QR submissions, inspections, issue reports, optional approved photos, billing webhooks; source ID and version, tenant/site, local date/time, server receive time, actor, original language, device/offline flag, consent/policy version. Raw client upload temporarily staged with TTL, no indefinite raw corpus |
| Screen | Validate schema, tenant and permission, field lengths, enum, timezone, required items, content type/size, evidence policy. Reject malware/quarantine, block abusive traffic, no automatic medical image acceptance. Relevance: current contract zone/window/version; late/uncertain queued for review |
| Clean | Idempotency keys, duplicate checksum as hint only, normalised site/time/currency, CSV errors and mapping UI, missing values explicit unknown, don't fabricate or fill missing check; retain original/corrected provenance |
| Enrich | Deterministic derived metrics, flags for pending/late, quality confidence dimensions (verified account, receipt time, inspection, location availability, approved evidence), never a secret numeric employee score; tag issue type and template revision |
| Serve | Tenant/site scoped SQL queries and preaggregated daily summary when needed, immutable released report snapshot; filtered exports with audit. No vector DB. |
| Govern | Data dictionary, audit trail, retention by category, backup and restore, authorised exports, breach response, incident escalation, DPA/subprocessor list, cross-border review |

AI use: no AI agent needed. Translation in MVP can be professional/human reviewed UI strings and customer-approved templates; Phase 2 machine translation suggestions cached by (source text hash, locale, version), preserve original, reviewed edits, do not translate safety-critical content without professional approval. Optional blur/light/local duplicate checks improve evidence usability, no inference of cleanliness or identity. Later summaries may draft only from approved aggregated structured data, with references and approval, no hallucinated pass rates or compliance. Never send raw photos or worker identities to external models without separately approved safeguards. RAG only if customers later need search across hundreds of approved SOPs/tenders; implement SQL full text first.

## 13. Delivery plan for four developers

Assume 4 devs × 10 weeks = 40 dev-weeks gross, less founder sales/support ~8 = 32 net. Target 30 dev-weeks with tightly scoped P0 and buffer; 12–14 weeks if security/offline complexity or client demands grow. No simultaneous native app. Parallel but coordinated slices.

| Work | Dev-weeks |
|---|---:|
| Discovery prototype and architecture/security plan | 2 |
| Tenant auth/authz, site/zone/scope/recurrence/CSV | 6 |
| QR field UX, identity, languages, offline queue, evidence | 8 |
| Inspection, corrective actions, exception dashboard | 5 |
| Portal + snapshot PDF/email | 4 |
| Billing/manual onboarding + operator console/export | 2 |
| Test/load/accessibility/restore/privacy hardening | 5 |
| Total | 32 |

Weeks 1–2: discovery, test flows, data model and auth tests; 3–4: site/version/QR/worker vertical slice; 5–6: photo/weak connectivity, inspection/actions, first safe field deployment; 7–8: reporting/client UX, metrics, exports and billing; 9–10: progressively onboard 5, close critical tests and support. Weeks 11–14 if needed: harden, independent security review, self-serve onboarding. One founder owns product/sales 2 days/week; another customer success; rotate on-call. Gate: no real data until tenant isolation, permission tests, privacy notices, retention, backups and incident process are proven.

## 14. Business model and financial planning

Proposed AUD prices excluding GST (USD equivalents not FX conversions): Starter A$129/US$99 up to 10 active sites; Growth A$279/US$219 up to 30; Scale A$549/US$429 up to 75, A$6/US$5 per extra site. Validate price with real orders. Unlimited cleaner and client users subject to fair use, no per-person charge. Active site = operational building/service location with scheduled obligations, no fee for archived history; simple upgrade preview and monthly proration via billing provider; annual discount 10–15% after retention validated, not mandatory lock-in. Photo fair use limit should be based on actual load and clear; offer explicit storage add-on rather than surprise fees. Never depend on retention via data hostage.

Pilot: A$149 + GST for 45 days, up to three sites, setup assistance, QR print kit, two training sessions, weekly report and end-of-pilot ROI review, no renewals without explicit opt-in. Standard tier disclosed up front; first 5 get 20% off first 6 paid subscription months and A$149 credit against first invoice(s) only if converting within 14 days; cap combined discount at fee, no cash redemption, optional testimonial with separate consent. Refund if promised setup cannot be delivered by agreed date; no guarantee of contract wins, savings, or quality certification. Invoice manually using secure hosted payment, not card numbers. A deposit for pre-build should be refundable against failure to deliver and true delivery status clear. Alternative US pilot after localisation US$99 (test).

### 14.1 Unit economics and scenarios (illustrative, not forecasts)

ARPA A$240; variable hosting/email/storage/payment A$25 + support 0.5h × A$60 = A$30 = A$55; contribution A$185/account/mo (77%). Early founder support 1–2h means much worse margin. At A$750 fully loaded CAC, ~4.1 month contribution payback; 3% monthly logo churn rough steady-state contribution LTV A$185 / .03 = A$6,167 ignoring discounting/expansion; 5% churn A$3,700. No observed CAC/churn yet; calculate actual cohort and cash runway.

| Month 24 scenario | Paying accounts | ARPA | MRR | ARR run rate |
|---|---:|---:|---:|---:|
| Downside | 40 | A$200 | A$8,000 | A$96,000 |
| Base planning | 120 | A$240 | A$28,800 | A$345,600 |
| Upside | 300 | A$275 | A$82,500 | A$990,000 |

These are end-of-period run rates not cumulative revenue. At 3% churn, 120 accounts require ~4 replacements/month plus growth. 4 founders cannot sustainably do high-touch onboarding for hundreds without repeatable templates/channel or support. At A$185 contribution and assumed A$15k/mo cash overhead, break-even ~82 accounts before founders' salaries not included in overhead; if A$40k total fixed expense, ~217. Treat founder labor, taxes, payment fees, insurance, legal, support, development and marketing as real costs.

### 14.2 ROI model (calculator included separately)

Conservative illustration: 20 sites × 15 min admin saved/week/site × 52/12 × 65% realisation = 14.08 hours/month × A$55 = A$774.58. Added field effort 20 × 5 min/week × 52/12 × A$45 = A$325. Extra-work opportunity 4 × A$150 × 50% = A$300 potential invoice revenue × 35% contribution = A$105 (manual tracking or Phase 2); retention and tender wins default zero. A$279 fee, A$200 one-time setup. Recurring net A$275.58/month; first-year net A$3,107 (rounding), effective A$258.92/month; break-even fee about A$537.92/mo including setup amortisation, ROI ~42% of annual fees + field effort + setup; payback ~0.73 months if assumptions hold. Without extra work, recurring net ~A$171; no cash saving implied unless time is actually redeployed or costs reduced. Use local actual rates; AU A$45 field default is illustrative; actual loaded wage may differ; do not use for wage compliance. Retention only expected incremental contracts × attributable months × contribution margin, never full contract revenue. Avoid double counting rework/admin or baseline work already billed. See ZIP for exact formulas and inputs.

## 15. First five paying customers — founder-led outreach

Use the accompanying 47-account CSV, sourced from publicly listed business contact pages discovered during live research. Each is a prospect, not verified fit or consent. Priority A first 13–15 Sydney accounts. Check possible related companies (PHARO/No Time For Grime shared address) before dedup; verify current contact and site count on call; public contact addresses do not imply consent. Do not use an HR-only inbox, quote form or bypass stated solicitation restrictions. All uncontacted, no outreach executed.

### 15.1 Contact funnel and calendar

Proposed 30-day leading indicators: 47 researched accounts + at least 20 referrals/replenished leads if needed; 40–60 actual decision maker conversations across multiple rounds (not just dials), 15–20 qualified demos, 8 pilot proposals, 5 paid (target not forecast). If 47 names lead to only 20 conversations, 8 demos, 2 paid, extend prospect pool; don't treat lead list as guarantee.

- Week 1: build synthetic 3-zone demo and PDF, qualify 15 Sydney accounts; 5–8 calls/day (local business hours Tue–Thu 10–11:30 or 2–4), record reasons and consent; 5 owner interviews, 2 facilities interviews; Friday adjust offer.
- Week 2: 15–20 new accounts + callbacks; in-person onboarding for 1–2 willing Sydney prospects; make price explicit; 6 demos; send written pilot scope and secure invoice after approval.
- Week 3: remaining and referral calls; 6–8 demos, 3–5 proposals; seek introduction from each interested owner to one peer or client; secure 2–3 paid pilots.
- Week 4: close remaining proposals, schedule staggered onboardings, get client site/worker notice permissions, capture baseline metrics and payment; if not five, adjust qualification/pitch rather than add features blindly.
- Pilot 45 days after onboarding: baseline first week (prior reports + time diary), setup next, weekly check-in, mid-point field observation, end-of-pilot before/after and commercial renewal. Use consistent measured time periods.

### 15.2 Legal and respectful outreach

ACMA says consent is required before commercial electronic messages; express consent can be obtained on phone and should be recorded. Do not send an email just to obtain permission. Include sender identity/contact details and straightforward unsubscribe, honour promptly and within five business days [S18]. Ask for permission explicitly for initial material and up to two follow-ups; do not assume receptionist can consent on someone's behalf. Keep date/time, consenting person, permitted channel/address and scope, source, opt-outs; no purchased/scraped email lists, no automatic enrollment. Phone calls must follow applicable Do Not Call Register and industry telemarketing standards [S19]; verify eligibility, permitted hours and local time, identify caller/purpose, terminate immediately on request, no repeated unwanted calls. Consult compliance advice, especially before US outreach. Do not record calls without required notice/permission. CRM tags: researched, attempted, connected, qualified, consented, demo booked, proposal, paid, live, converted/lost, suppressed. Stop on opt-out/disinterest, do not use alternative channels to evade.

### 15.3 Receptionist script

"Hi, I'm [name], one of the founders of CleanVerify. We're developing a quality-reporting tool for commercial cleaning contractors, and I'm trying to find the person who manages inspections and client reporting. This is a business enquiry, not a cleaning quote. Is that your operations manager or owner? Would it be appropriate to speak with them for two minutes, or is there a better time?" If unavailable: "Could you tell me the appropriate way to reach that role? I won't send materials unless they agree to receive them." If not interested, thank them and suppress.

### 15.4 Decision maker call

"Hi [name], I'm [name]. We are working with commercial cleaning businesses on a simple problem: after-hours services can be hard to demonstrate when the client wants evidence. May I ask two questions? How do you currently collect cleaning checklist or inspection results, and how long does it take to prepare a client report or investigate a complaint?"

Listen; qualify site count, current vendor, recurring reporting, pain and permission. "We aren't replacing your payroll or rostering. CleanVerify is a proposed browser-based QA layer: scan a site QR, record a checklist or exception, supervisor resolves it, and clients see an approved report. We're inviting five businesses into a paid 45-day pilot, A$149 plus GST for up to three sites, with setup and weekly reviews. We're testing whether it saves real admin time, not promising you'll win a tender. Would a 15-minute demo using dummy data be useful? If you agree, can I email the one-page overview and up to two follow-ups about this pilot? You can opt out at any time. Which business email should I use?" Record consent exactly.

### 15.5 Objection responses

- "We already have Swept / SafetyCulture." Good; no need to duplicate if current QA works. Ask what reporting tasks still manual and compare with real workflow. If no gap, disqualify.
- "My cleaners won't use another app." Browser with simple session, pilot limited, no repeated password; observe in paid work time and remove unnecessary check steps.
- "QR can be faked." Correct. Proof of submitted record, not guarantee; independent spot checks, flags, review and timestamps.
- "We cannot photograph clients' sites." Respect policy; photo-free areas, alternative attestation/inspection. No tracking by default; client approval.
- "Too expensive." Calculate admin time minus extra work; if insufficient measured value, do not pressure.
- "Can you do payroll, timesheets, rostering?" No. Complement current systems; consider CSV later. 
- "Is the product ready?" Be honest about prototype, current release dates and manual assistance; no fake live customer or certification.
- "Free trial?" Offer a short demo, not unpaid bespoke deployment. Pilot fee tests willingness to pay, includes training and refundable delivery failure.

### 15.6 Three emails — send only with documented permission

**Email 1 — same day**
Subject: As discussed — CleanVerify 45-day pilot for [Company]

Hi [Name],

Thank you for speaking with me about [specific problem they described]. We're developing CleanVerify to help commercial cleaning contractors make site QA and client reporting easier, alongside existing payroll and rostering tools.

The proposed workflow is simple: cleaner scans a QR, records the relevant checklist or exception, a supervisor reviews issues, and the client receives an approved summary.

We're inviting five design partners for a 45-day paid pilot: A$149 + GST, covering up to three sites, guided setup, QR sheets, training and weekly reviews. We will measure reporting time and field effort against your current process. No automatic subscription renewal.

I've attached the pilot overview. Would [two times] suit a 15-minute demo?

[Founder name] | CleanVerify | [Business phone] | [Business address/contact]
If you prefer not to receive further emails about the pilot, reply 'unsubscribe'.

**Email 2 — 3–4 business days later if no response**
Subject: Example of a weekly cleaning QA report

Hi [Name],

Following up with a sample of the proposed report format. It distinguishes submitted checklists from supervisor inspection results and shows open corrective actions. The data is fictional, not a customer result.

If [Company] already has a process that does this well, there may be no need for CleanVerify. If compiling reports or chasing exceptions takes time, I'd be happy to compare the workflow with you in a short demo.

Would [time] work? The pilot is A$149 + GST for up to three sites and 45 days.

[Founder name] | CleanVerify | [Business phone] | [Business address/contact]
Reply 'unsubscribe' to stop further pilot emails.

**Email 3 — 7–10 business days after first, then stop**
Subject: Should I close the loop on CleanVerify?

Hi [Name],

I'll make this my final follow-up. If client reporting or inspection follow-up is a priority this quarter, we can show the proposed workflow and agree what a useful pilot would measure before you commit.

We are offering up to five paid pilot places, with guided setup and a review at the end. The A$149 + GST fee covers 45 days and up to three sites; ongoing subscription is a separate decision.

If this is not relevant, no problem. I won't send further follow-ups unless you ask.

[Founder name] | CleanVerify | [Business phone] | [Business address/contact]
Reply 'unsubscribe' to opt out of future pilot emails.

### 15.7 Demo playbook and pilot agreement checklist

15 min: 2 min pain/context; 4 min scan and exception; 3 min supervisor review; 3 min report and client permissions; 2 min ROI calculator with measured inputs; 1 min paid pilot next step. Use dummy building and photos, clearly labelled. Ask explicitly: "If we can support your three sites by [date], would you approve the pilot fee and choose your site champion?" Send scope, privacy/data terms, deliverable dates, price/GST, permitted uses, photo/GPS policy, notice plan, support hours, no automatic renewal, export/delete policy, cancellation/refund if missed delivery, feedback cadence, success measures. Obtain site authorisation and worker notices before installation. Do not promise testimonials or results. End review: show baseline and after metrics, acknowledge unknowns, ask choose tier or export/cancel.

### 15.8 Partners and channels (prospective, no relationships established)

| Organisation | Why / approach |
|---|---|
| BSCAA NSW [S20] | Peak association, member education and networking. Ask for 15-min feedback, offer neutral workshop on client QA evidence, request opt-in member introductions; don't ask for contact list |
| ISSA Oceania [S21] | Industry including contractors and suppliers. Attend event or educational webinar, demonstrate anonymised process; later exhibitor only after conversion |
| RapidClean [S22] | Cooperative with >70 stores across AU/NZ; ask nearby member store to refer two operators, co-create QR kit/training; no customer data sharing without consent |
| Facility Management Association of Australia | Potential client-side discovery and standards discussion; research appropriate local chapter, not first direct sales channel |
| Tender consultants / independent QA auditors | Show sample capability statement, seek feedback on evidence requirements; avoid implying certification or paid influence |
| Roster/accounting software consultants | Complement existing stack, test referrals with opt-in, no partnership claims before agreement |
| US: ISSA / BSCAI (later) | Validate American buyers and channel through local connections before marketing at scale |

Referral: offer existing contractors A$100 subscription credit after a referral pays 2 full months; no incentive to public procurement personnel; disclose referral relationship; no multi-tier commissions. Supplier partner option 10–15% of first-year net subscription receipts after refund window, capped, written terms, tracked attribution, no exclusivity or unauthorised contact lists. Do not pay before repeatable unit economics. Marketing: founder-led case study with written client approval and measured baselines; SEO for cleaning inspection reports and corrective actions, templates as opt-in lead magnet; paid search only after conversion and landing page validated. Avoid buying cold email lists, broad social ads and claims of guaranteed tender win.

## 17. Risks and go/no-go

| Risk | Signal | Mitigation / gate |
|---|---|---|
| Double-entry burden | More field time than admin saved | Limit tasks/photo sampling, CSV/import, integrate only demanded |
| Faked evidence | QR copies and disputed submissions | Membership, confidence labels, random independent audit, no claim proof of cleaning |
| Sensitive imagery/monitoring | Worker objection, client privacy policy | No-photo zones, optional location, notice, review, deletion; legal gate |
| Connectivity/device exclusion | Pending/failed tasks, staff without phone | Cached queue, supervisor/shared device option, alternative attestation |
| Misleading KPIs | Missing denominator or false pass | Explicit schedule and N/A/blocked/late, keep inspection separate, versioned reports |
| SaaS economics | Support-heavy onboarding and high media costs | Measure setup/support and photo volume; cap fair use, self-serve only after fit |
| Payment not converted | Pilot attendance without renewal | Publish price, paid pilot, clear decision and exit, no perpetual free custom work |
| Client asks for broader suite | Payroll/roster feature requests | Reject scope creep; integrate only with repeated need |
| Security incident | Cross-tenant access, leaked link, malicious photo | Least privilege, signed access, test isolation, audit, response drill |
| US expansion | State law/region/currency/sales complexity | Separate region and market discovery after AU success |

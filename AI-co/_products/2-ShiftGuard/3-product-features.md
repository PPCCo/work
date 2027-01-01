# Product vision and customer segmentation

## 1. Brand direction
ShiftGuard is a serious operational product. I would use a calm, trustworthy visual identity rather than a highly futuristic AI aesthetic.

ShiftGuard [Care operations assurance]

- Deep teal (#123D40)
- Jade (#16867E)
- Sage (#E4F0EC)
- Off-white (#F7F9F8)

Proposed brand concept, subject to name and trademark clearance.

## 2. Recommended tagline options
1. Clarity before every pay run. (Recommended)
2. Connect care delivery. Reconcile with confidence.
3. Better evidence. Fewer surprises.
4. The assurance layer for care operations.
5. Know what needs attention before payroll.

My preference is Clarity before every pay run. It is concise and communicates the initial use case without relying on broad claims about compliance.

### 3. About the Product

### 3.1. Product vision
To help care organisations deliver safe, well-documented services while reducing the administrative burden of turning delivered care into accurate payroll, payment claims and compliance evidence.

### 3.2. Product principles
1. Care first. Software must never discourage workers from reporting problems or providing necessary care.
2. Evidence before automation. Every important flag should link to the underlying records.
3. Human accountability. AI provides assistance, not final legal, clinical or safeguarding decisions.
4. Pay workers accurately and on time. Missing care notes must not automatically prevent lawful wage payments.
5. Exception-driven operations. Users should review unusual records rather than every individual shift.
6. Minimal double entry. Reuse existing records wherever possible.
7. Progressive adoption. Allow organisations to introduce modules individually.
8. Privacy by design. Collect only information necessary for the agreed purpose.

### 3.3. Ideal customer profile (ICP) - Primary target

**Growing independent disability support provider**

- Support workers: 20–100
- Geography: Sydney and NSW
- Services: SIL, personal care and community access
- Payroll: Fortnightly or weekly
- Technology: Xero, spreadsheets or care management software
- Decision-maker: Owner, director or operations manager

**Why this customer?**

Enough operational complexity to experience recurring reconciliation problems, but potentially a shorter purchasing process than a national enterprise.

#### Customer segment ranking

| Segment | Attractiveness | Recommendation |
| --- | --- | --- |
| SIL providers with 20–100 workers | Very high | First target |
| Community access and personal care providers | High | First target |
| Providers with multiple residential sites | High | First target if manageable complexity |
| Specialist NDIS payroll/bookkeeping firms | Very high | Channel and design partners |
| Providers with 100–250 workers | High | Second wave |
| Independent support workers | Low | Do not target initially |
| Large national disability organisations | Medium | Later; longer procurement |
| Residential aged-care providers | Medium | Separate future vertical |
| Allied health clinics | Low | Different operational workflow |
| Plan management-only businesses | Low initially | Explore partnerships rather than core sales |

SIL is particularly interesting because mandatory registration requirements commenced from July 2026, with associated audit, worker screening and incident management obligations. Transition arrangements and applicability must still be checked for individual organisations. [NDIS Quality and Safeguards Commission]

I recommend initially focusing on NDIS disability services, rather than trying to serve NDIS and government-funded aged care under the same rule set. The latter has its own Support at Home program and funding arrangements. [health.gov.au]

### 3.4. User personas

- **Business owner / Managing director** [Economic buyer]: Wants to protect margins, reduce risk and grow without proportionately increasing administrative staff.
- **Operations manager / Coordinator** [Primary daily user and internal champion]: Wants to know what needs attention today, chase fewer missing records and resolve discrepancies.
- **Payroll officer / Bookkeeper** [Primary financial workflow user]: Wants accurate hours, consistent earning codes, clear exceptions and a reproducible export.
- **Support worker** [Mobile application user]: Wants to record work quickly, get paid correctly and avoid unnecessary administrative burden.
- **Quality and safeguarding manager** [Compliance workflow owner]: Wants reliable incident escalation, access-controlled records and evidence of appropriate follow-up.

Participants and their representatives are important stakeholders even when they do not directly use the MVP. Their privacy, dignity, safety, accessibility and ability to challenge inaccurate records must be considered throughout product design.

qqq
## Part 5 — MVP scope and detailed functional requirements

### 5.1. Recommended MVP definition
I would divide the MVP into a core assurance product and an optional worker capture module.

That gives you flexibility to serve businesses already using ShiftCare, Brevity or another system, as well as businesses with spreadsheet-based processes.

| Capability | Paid pilot MVP-A | Production MVP-B | Later |
| --- | --- | --- | --- |
| Organisation setup and role management | Yes | Yes |  |
| CSV roster/timesheet import | Yes | Yes |  |
| Configurable column mapping | Yes | Yes |  |
| Shift reconciliation engine | Yes | Yes |  |
| Selected SCHADS exception rules | Yes | Yes |  |
| Exception queue and review | Yes | Yes |  |
| Evidence completeness checks | Yes | Yes |  |
| Audit history | Yes | Yes |  |
| Payroll CSV export | Yes | Yes |  |
| Operational dashboard | Yes | Yes |  |
| Incident concern review | Limited, shadow mode | Yes, with validated controls |  |
| Direct Xero integration | Feasibility test | Yes |  |
| Worker mobile application | Optional prototype | Yes, where needed |  |
| Offline mobile capture | No | Yes |  |
| AI shift-note structuring | Controlled experiment | Optional |  |
| Credential alerts | Optional | Yes, basic |  |
| Full claiming integration | No | No | Yes |
| Participant budget intelligence | No | Limited if data reliable | Yes |
| Full rostering platform | No | No | Yes, if justified |
| Family portal | No | No | Yes |
| Multiple award engines | No | No | Yes |

P0 refers to importance within the core proposition; it does not mean every capability must be live at the beginning of the concierge pilot.

### 5.2. Epic A — Organisation onboarding

#### Functional requirements

| ID | Requirement | Priority |
| --- | --- | --- |
| ONB-01 | Create a tenant with organisation name, ABN and timezone | P0 |
| ONB-02 | Record service types and registration information | P0 |
| ONB-03 | Configure payroll cycle and employer policies | P0 |
| ONB-04 | Invite users and assign permissions | P0 |
| ONB-05 | Import employee identifiers and classifications | P0 |
| ONB-06 | Import participant references with minimal identifying data | P0 |
| ONB-07 | Configure supported awards and unsupported-rule handling | P0 |
| ONB-08 | Map accounting earning codes | P0 |
| ONB-09 | Configure incident escalation contacts and backup contacts | P0 |
| ONB-10 | Preview data imports and validate mandatory fields | P0 |
| ONB-11 | Create reusable import templates | P0 |
| ONB-12 | Configure record retention and data processing settings | P0 |
| ONB-13 | Add multiple facilities or operational teams | P1 |
| ONB-14 | Guided onboarding checklist | P1 |

#### Acceptance criteria
- Invalid employee mappings cannot silently become valid.
- An organisation cannot access another organisation's records.
- Unsupported award configurations must be explicitly labelled.
- Users can import a test file and examine the results without committing data.
- Sensitive information is not collected simply because an import contains it.
- Administrators must nominate an accountable payroll reviewer.

### 5.3. Epic B — Shift data ingestion
The ingestion module is one of ShiftGuard's most strategically important components.

#### Supported inputs
- Roster CSV.
- Timesheet CSV.
- Employee reference file.
- Payroll earning codes.
- Note-completion data.
- Travel and expense records.
- Credential summary.
- Approved integration data.

#### Requirements
| ID | Requirement | Priority |
| --- | --- | --- |
| ING-01 | Drag-and-drop file uploads | P0 |
| ING-02 | Header and data-type discovery | P0 |
| ING-03 | Configurable field mapping | P0 |
| ING-04 | Validate dates, identifiers and numeric values | P0 |
| ING-05 | Quarantine invalid records with error explanations | P0 |
| ING-06 | Detect exact and suspected duplicate records | P0 |
| ING-07 | Prevent duplicate processing of the same file | P0 |
| ING-08 | Preserve original source and import provenance | P0 |
| ING-09 | Support timezone-aware timestamps | P0 |
| ING-10 | Preview creates, updates and conflicts | P0 |
| ING-11 | Partial-import recovery and retry | P0 |
| ING-12 | Scheduled API imports | P1 |
| ING-13 | Reconcile deleted or amended upstream records | P1 |

Never silently drop invalid financial records. A failed row must remain visible to authorised reviewers, even when the rest of a file is successfully processed.

### 5.4. Epic C — Shift reconciliation

#### Proposed rule catalogue

| Rule code | Detected problem | Default action |
| --- | --- | --- |
| SHR-001 | Missing check-in | Request clarification |
| SHR-002 | Missing check-out | Request clarification |
| SHR-003 | Actual hours differ substantially from roster | Review variance |
| SHR-004 | Duplicate timesheet | Block duplicate export |
| SHR-005 | Employee has overlapping shifts | Investigate |
| SHR-006 | Shift assigned to unknown employee | Correct mapping |
| SHR-007 | Approved timesheet differs from attendance | Reconcile |
| SHR-008 | Shift marked cancelled but attendance exists | Investigate |
| SHR-009 | Travel recorded without supporting shift | Clarify |
| SHR-010 | Note missing for completed support | Evidence follow-up |
| SHR-011 | Shift spans an unexpected payroll period | Review allocation |
| SHR-012 | External record changed after approval | Reopen affected review |
| SHR-013 | Employee classification missing | Payroll domain review |
| SHR-014 | Unsupported employment agreement | Manual handling |
| SHR-015 | Group support or joint staffing cannot be reconciled | Manual handling |
| SHR-016 | Edited shift with no correction reason | Require reason |

#### Reconciliation states

```mermaid
flowchart TD
    A[Shift imported or captured] --> B[Validate source data]
    B --> C{Valid and complete?}
    C -->|No| D[Create exception]
    C -->|Yes| E[Run reconciliation rules]
    E --> F{Any discrepancy?}
    F -->|Yes| D
    F -->|No| G[Ready for review]
    D --> H[Coordinator or payroll reviewer]
    H --> I[Correct or explain discrepancy]
    I --> E
    G --> J[Authorised approval]
    J --> K[Include in appropriate export]
    K --> L[Archive batch and audit history]
```

Each rule must define:
- Required input data.
- Conditions under which it applies.
- Tolerance thresholds.
- Severity.
- Source references.
- Recommended remediation.
- Rule version.
- Whether it affects payroll, claiming, compliance or multiple domains.

### 5.5. Epic D — SCHADS Award exception engine

#### Critical design decision
Do not position the initial engine as a comprehensive award interpreter.

Instead, implement a small set of accurately tested, effective-dated rules and explicitly identify unsupported scenarios.

The SCHADS Award has conditional provisions involving employee classification, work type, employment arrangements, broken shifts, minimum engagements and sleepovers. There were also sleepover-related changes effective from the first full pay period beginning on or after 1 June 2026, rather than simply every shift occurring on that date. 

#### Initial rule scope

| Rule | MVP treatment |
| --- | --- |
| Minimum engagement | Deterministic check for supported employee types |
| Overlapping paid work | Detect and request review |
| Missing classification or pay point | Flag incomplete configuration |
| Travel between clients | Compare recorded travel against work periods; review entitlement |
| Excess daily hours | Exception based on validated configuration |
| Missing allowance mapping | Flag unmapped earning category |
| Broken shifts | Detect pattern; calculate only validated scenarios |
| Sleepovers | Detect and route unsupported scenarios to payroll reviewer |
| Sleepover interruptions | Capture work segments; flag for review |
| Penalty rates | Compare expected earning-code treatment in supported scenarios |
| Higher duties | Collect and flag for approval |
| Enterprise agreements | Manual handling in MVP |
| Complex TOIL and annualised wages | Out of scope initially |
| Tax, PAYG, superannuation and STP | Remain with payroll system |

Support for sleepovers should be treated as a dedicated subproject, because correct handling may be commercially important to SIL providers.

#### Architecture for a rule

```json
{
  "ruleCode": "SCHADS-MIN-ENGAGEMENT",
  "awardCode": "MA000100",
  "version": "example-v1",
  "effectiveFrom": null,
  "effectiveTo": null,
  "applicability": {
    "employmentTypes": [],
    "classificationStreams": [],
    "requiredInputs": [
      "employmentType",
      "classificationStream",
      "paidWorkPeriods",
      "employmentAgreement"
    ]
  },
  "calculationType": "deterministic",
  "missingInputAction": "manual_review",
  "output": {
    "category": "payroll",
    "includeSourceReference": true,
    "includeCalculationTrace": true
  },
  "status": "requires_domain_validation"
}
```

This is an illustrative schema, not an executable or legally validated SCHADS rule.

#### Rule governance
Every production award rule must go through:
1. Identification of the authoritative award provision.
2. Documented interpretation.
3. Review by a qualified employment law or award specialist.
4. Independent implementation review.
5. Test cases covering applicable and non-applicable scenarios.
6. Historical effective-date testing.
7. Approved publication.
8. Customer notification where relevant.
9. Versioned operation and rollback.

#### Recommended build vs buy approach
- **Build**: Reconciliation, rule orchestration, discrepancy detection and explanation.
- **Evaluate buying or integrating**: Comprehensive award interpretation.
- **Do not build initially**: A replacement for Xero or Employment Hero payroll.

This reduces legal exposure and development complexity.

### 5.6. Epic E — Evidence and shift-note quality
The NDIA requires providers to maintain accurate support delivery records. These include records of the participant, support date, type and quantity. Where a support log is used, the NDIA also specifies applicable signature requirements. A worker-generated or AI-generated note is not automatically a complete claim evidence record. 

#### Shift-note structure
The initial template should cover:
1. Support delivered.
2. Relevant observations.
3. Participant response and preferences.
4. Goal-related observations, where applicable.
5. Changes or concerns.
6. Follow-up required.
7. Worker attestation.
8. Relevant source references.

#### Quality checks
- Missing required field.
- Missing participant or shift association.
- Insufficient description for the configured evidence requirement.
- Inconsistent dates or attendance.
- Potentially duplicated notes.
- Unconfirmed AI-generated content.
- Missing applicable support log confirmation.
- Potential incident concern requiring review.

Avoid simplistic word-count requirements. A short but accurate note may be entirely appropriate for a particular service.

### 5.7. Epic F — Optional support worker mobile application
#### Recommended mobile experience
`Shift-Guard-mobile-experience.png`

#### Functional requirements
| ID | Requirement | Priority |
| --- | --- | --- |
| MOB-01 | View assigned shifts | P0 for mobile module |
| MOB-02 | Check in and out | P0 |
| MOB-03 | Offline event queue | P0 |
| MOB-04 | Clear local versus server-confirmed state | P0 |
| MOB-05 | Capture typed shift notes | P0 |
| MOB-06 | Submit immediate concern or incident | P0 |
| MOB-07 | Manual time correction request | P0 |
| MOB-08 | Structured sleepover interruption capture | P1 |
| MOB-09 | Travel and expense logging | P1 |
| MOB-10 | Voice note transcription | P1 |
| MOB-11 | Receive clarification tasks | P1 |
| MOB-12 | View own submitted and corrected records | P1 |
| MOB-13 | Accessibility, enlarged text and screen reader support | P0 |
| MOB-14 | Participant-specific goal prompts | P1 |

#### Important UX decisions
- A late clock-in must not make the worker unable to record actual work.
- Location permissions should not be mandatory without appropriate necessity and policy.
- Do not implement continuous GPS surveillance in the MVP.
- Voice capture should involve active worker dictation, not recording participant conversations.
- Critical concerns must be reportable without waiting for checkout.
- Workers must be able to distinguish an unsynchronised record from a completed submission.
- Provide a fallback telephone escalation pathway when the application is unavailable.

### 5.8. Epic G — Incident concern and escalation

#### Regulatory considerations
Registered NDIS providers must report specified incident categories within applicable timeframes, generally calculated from when the provider becomes aware of the incident. Unauthorised restrictive practices without resulting harm generally have a five-business-day timeframe; where harm results, the 24-hour timeframe applies. The Commission introduced a new portal for new incidents from 12 October 2026. [NDIS Quality and Safeguards Commission]

ShiftGuard must not equate the time an AI model reads a shift note with the time the provider first became aware.

#### Separate these timestamps
- Alleged incident occurrence time.
- Time worker first observed or learned about the concern.
- Time provider first became aware, subject to authorised confirmation.
- Time concern was entered into ShiftGuard.
- Time escalation was acknowledged.
- Applicable reporting deadline.
- Time regulator notification was actually submitted.
- Time proof of submission was recorded.

#### Incident workflow

```mermaid
flowchart TD
    A[Worker concern or note signal] --> B[Record source and awareness information]
    B --> C[Alert designated safeguarding contact]
    C --> D{Acknowledged?}
    D -->|No| E[Escalate to backup contact]
    E --> D
    D -->|Yes| F[Human safeguarding assessment]
    F --> G{Potentially reportable?}
    G -->|Yes| H[Confirm applicable deadline]
    H --> I[Prepare information for regulator]
    I --> J[Authorised provider submits notification]
    J --> K[Record confirmation and follow-up]
    G -->|No or uncertain| L[Document decision and required follow-up]
```


The system must also display instructions to follow the organisation's immediate safety and emergency procedures. No workflow should require a worker to wait for software approval before acting to protect a participant.

#### Requirements
| ID | Requirement | Priority |
| --- | --- | --- |
| INC-01 | Manual concern submission | P0 |
| INC-02 | Explicit safety and escalation instructions | P0 |
| INC-03 | Preserve original source material | P0 |
| INC-04 | Record uncertain or missing awareness timestamp | P0 |
| INC-05 | Assign primary and backup responders | P0 |
| INC-06 | Acknowledgement and escalation tracking | P0 |
| INC-07 | Effective-dated reporting deadlines | P0, validated rules only |
| INC-08 | Business-day calendar handling | P0 |
| INC-09 | Restricted access to incident details | P0 |
| INC-10 | Link proof of regulatory submission | P0 |
| INC-11 | Record decision rationale | P0 |
| INC-12 | Follow-up tasks and case history | P1 |
| INC-13 | AI-suggested concern signals | P1 |
| INC-14 | Automatic regulator submission | Out of scope |

#### Incident detection safeguards
Keyword matching alone is inadequate.

For example, a worker may write:
- “Discussed historical abuse in a meeting.”
- “Participant denied having fallen.”
- “Observed an unexplained injury.”
- “Participant reported being frightened by another worker.”

These have different contexts and require different follow-up.

A risk-detection system needs to understand negation, uncertainty, historical context, allegations and source evidence. Even then, it should only recommend review, not determine that an incident is legally reportable or that none has occurred.

During initial pilots, automated signal detection should operate in **shadow mode**, alongside existing safeguarding procedures, until its limitations and false-negative performance have been assessed.

### 5.9. Epic H — Exception management
This should be the heart of the application.

#### Exception types
- Payroll.
- Attendance.
- Documentation.
- Incident or safeguarding concern.
- Credential.
- Claim preparation.
- Integration error.
- Data quality.

#### Severity levels
| Severity | Behaviour |
| --- | --- |
| Critical | Immediate safeguarding response or serious data/security issue |
| High | Time-sensitive discrepancy requiring assigned review |
| Medium | Important but not immediately time-critical |
| Informational | Improvement opportunity or non-blocking observation |

#### Exception actions
- Assign owner.
- Request clarification.
- Amend source information with provenance.
- Add evidence.
- Confirm legitimate variance.
- Mark unsupported scenario for external review.
- Resolve with reason.
- Reopen.
- Escalate.
- Create corrective export.
- Group related exceptions into a single review task.

#### Example
A two-hour shift is rostered, but the timesheet records only 90 minutes. ShiftGuard should show:
| Information | Value |
| --- | --- |
| Scheduled time | 9:00 am – 11:00 am |
| Recorded attendance | 9:00 am – 10:30 am |
| Timesheet duration | 90 minutes |
| Difference | 30 minutes |
| Employment configuration | Relevant classification, if known |
| Potential issue | Minimum engagement or roster variance |
| Recommended action | Confirm actual work and applicable entitlement |
| Source | Linked roster and attendance |
| Rule | Effective-dated rule reference |

The reviewer should not be forced to make actual attendance equal to the roster. Accuracy is more important than achieving a clean dashboard.

### 5.10. Epic I — Payroll and export management
Xero's Australian Payroll Timesheets 2.0 API supports creating, retrieving, updating and approving timesheets and their individual lines. It is a reasonable integration target, subject to testing employee mapping, earning rates and status transitions. 

#### Export workflow
1. Select pay period.
2. Import or synchronise records.
3. Run reconciliation.
4. Review payroll exceptions.
5. Map hours to supported earning codes.
6. Preview export.
7. Obtain authorised approval.
8. Lock the reviewed batch snapshot.
9. Export CSV or submit to Xero.
10. Reconcile destination records.
11. Record any failures.
12. Produce a separate correction batch when required.

#### Requirements
| ID | Requirement | Priority |
| --- | --- | --- |
| PAY-01 | Select payroll period | P0 |
| PAY-02 | Reconcile shift records | P0 |
| PAY-03 | Map employee and earnings identifiers | P0 |
| PAY-04 | Preview totals by employee and pay category | P0 |
| PAY-05 | Export reviewed CSV | P0 |
| PAY-06 | Version and lock exported records | P0 |
| PAY-07 | Detect attempted duplicates | P0 |
| PAY-08 | Record who approved the export | P0 |
| PAY-09 | OAuth integration with Xero | MVP-B |
| PAY-10 | Submit draft Xero timesheets | MVP-B |
| PAY-11 | Recover partial integration failures | MVP-B |
| PAY-12 | Reconcile external changes | MVP-B |
| PAY-13 | Correction and adjustment batch | P0 |
| PAY-14 | Finalise pay runs or submit STP | Out of scope |

I recommend creating reviewed draft timesheets in Xero rather than automatically approving or finalising payroll in the MVP.

#### Three independent readiness states
A solution that uses a single shift status such as approved is too simplistic.

`Three-independent-readiness-states.png`

For example, unresolved documentation may require a claim to be held for review, but it should not automatically delay an employee's lawful payment.

### 5.11. Epic J — NDIS claim preparation
I recommend initially providing a claim evidence readiness report, not a complete claim submission engine.

#### MVP requirements
- Confirm support delivery record exists.
- Confirm service date, quantity and type.
- Verify support item mapping where data is available.
- Detect duplicate claim candidates.
- Identify missing supporting documentation.
- Flag unknown funding arrangements.
- Export a reviewed evidence summary.

#### Later requirements
- Import current official NDIS pricing schedules.
- Effective-date support catalogue and price validation.
- Validate applicable claim types.
- Track submitted, accepted, rejected and paid claims.
- Plan manager integrations.
- NDIS Digital Partner feasibility and approval.
- Group support allocation and service ratios.
- Claim adjustment workflows.

Official NDIS pricing schedules establish maximum prices for relevant NDIA-managed and plan-managed supports. The NDIA also provides bulk payment upload workflows whose current templates must be verified before building an export. 

National Disability Insurance Scheme (NDIS)+1


## Part 6 — User experience, dashboards and information architecture

### 6.1. Web application navigation
The navigation structure should be role-aware.
| Section | Purpose | Primary users |
| --- | --- | --- |
| Overview | What requires action now | Owner, coordinator |
| Exceptions | Review and resolve discrepancies | Coordinator, payroll |
| Shifts | Search attendance and support evidence | Coordinator |
| Payroll | Pay-period readiness and exports | Payroll officer |
| Claim readiness | Evidence completeness | Finance, coordinator |
| Safeguarding | Restricted incident and concern workflow | Authorised personnel |
| Workforce | Employee references and credential alerts | Administrator |
| Reports | Performance and reconciliation insights | Management |
| Integrations | Import sources and sync health | Administrator |
| Settings | Organisation, rules, roles and preferences | Administrator |

The safeguarding section should be separately permissioned, even within a provider's own tenant.

### 6.2. Operations dashboard concept
The default dashboard should be action-oriented, not a collection of dozens of charts.

`operations-dashboard.png`

The interactive concept above uses fictional data. You can select exception filters and individual exceptions to see the intended review experience.

#### Dashboard design requirements
- Put actionable items above historical charts.
- Show source data freshness and import failures.
- Clearly distinguish actual versus estimated metrics.
- Allow a user to configure their personal default dashboard.
- Show sensitive incidents only to authorised roles.
- Allow drill-down from each metric to the underlying records.
- Never represent unknown or unprocessed data as zero risk.
- Avoid vague compliance scores that imply legal certification.

### 6.3. Management reporting catalogue

| Report | Frequency | Priority |
| --- | --- | --- |
| Pay-period reconciliation summary | Every pay cycle | P0 |
| Roster versus actual hours | Daily/weekly | P0 |
| Missing attendance and notes | Daily | P0 |
| Exception ageing | Daily | P0 |
| Payroll export reconciliation | Every batch | P0 |
| Incident acknowledgement and deadline status | Continuous | P0 |
| Import and integration error report | Daily | P0 |
| Audit evidence export | On demand | P0 |
| Recurring exception root causes | Monthly | P1 |
| Credential expiry forecast | Weekly | P1 |
| Potential revenue leakage | Monthly | P1 |
| Estimated shift contribution margin | Weekly | P1 |
| Service delivery versus plan utilisation | Monthly | P1/P2 |
| Worker workload trends | Monthly | P2 |
| Participant goal progression | Configurable | P2 |
| Cross-organisation benchmarking | Quarterly | P3 |

#### Financial reporting caution
A shift contribution estimate may include:
- Agreed billable support amount.
- Estimated labour cost.
- Applicable allowances.
- Employer on-costs.
- Travel costs.
- Traceable other expenses.

It is not the same as accounting profit. Unpaid claims, shared support allocations and overheads must be handled explicitly.

### 6.4. Notifications and alerting strategy
| Event | In-app | Email | Push | SMS/call escalation |
| --- | --- | --- | --- | --- |
| Immediate safeguarding concern | Yes | Restricted | Yes | Configurable |
| Unacknowledged critical concern | Yes | Yes | Yes | Yes |
| Upcoming reporting deadline | Yes | Yes | Yes | Configurable |
| Missing shift note | Yes | Digest | Optional | No |
| Payroll discrepancy | Yes | Digest | Optional | No |
| Clarification request | Yes | Optional | Yes | No |
| Expiring credential | Yes | Scheduled | Optional | No |
| Export failed | Yes | Yes | Optional | No |
| Weekly management report | Yes | Digest | No | No |

Notifications should contain minimal sensitive information. An SMS can tell an authorised reviewer that an urgent concern requires attention, but should not disclose detailed participant records.

### 6.5. Platform administration console
Keep the internal ShiftGuard administrator console distinct from customer organisation administration.

#### Customer administration
- Roles and permissions.
- Workforce and participant references.
- Policy and rule configuration.
- Import mappings.
- Organisation escalation settings.
- Data retention and export.
- Subscription and billing.

#### ShiftGuard internal administration
- Tenant provisioning and status.
- Subscription usage.
- Job queue monitoring.
- Integration failures.
- Service-level metrics.
- AI usage costs.
- Rule release management.
- Security event monitoring.
- Support requests.
- Controlled customer support access.
- Data export and deletion request fulfilment.

Internal staff should not have unrestricted access to care records. Any exceptional access requires an approved support purpose, time limitation and an audit record.

## Part 7 — Use cases and edge-case flows

### 7.1. Primary use cases
| ID | Actor | Use case | Successful outcome |
| --- | --- | --- | --- |
| UC-01 | Organisation administrator | Configure organisation | Valid policies, users and data mappings |
| UC-02 | Coordinator | Import roster and attendance | Normalised, traceable records |
| UC-03 | Support worker | Record completed shift | Accurate time and support notes |
| UC-04 | Coordinator | Resolve missing attendance | Confirmed correction with history |
| UC-05 | Payroll officer | Review award exceptions | Supported cases resolved, others escalated |
| UC-06 | Safeguarding manager | Review potential concern | Timely assessment and appropriate action |
| UC-07 | Support worker | Respond to clarification | Accurate supplemental information |
| UC-08 | Payroll officer | Export reviewed timesheets | Reconciled export without duplication |
| UC-09 | Finance officer | Review claim evidence | Missing requirements explicitly identified |
| UC-10 | Director | Review operational performance | Actionable metrics and trends |
| UC-11 | Auditor or authorised reviewer | Retrieve supporting evidence | Access-controlled evidence package |
| UC-12 | Administrator | Disconnect integration | Safe revocation without data loss |

### 7.2. Essential edge cases
| Scenario | Required behaviour |
| --- | --- |
| Device has no internet | Store permitted data securely; show pending sync |
| Worker checks out twice | Idempotent processing or explicitly recorded correction |
| Device clock is incorrect | Retain device and server timestamps; flag discrepancy |
| Shift crosses midnight | Preserve actual interval and apply appropriate calendar rules |
| Daylight-saving transition | Use timezone-aware actual elapsed time and validated payroll treatment |
| Worker serves multiple participants | Separate worker work-time from participant support allocations |
| Worker changes classification mid-period | Use effective-dated employment configuration |
| Shift is cancelled after work begins | Preserve actual work and cancellation reason |
| Employee is terminated during pay period | Preserve historical records and disable future access appropriately |
| Roster is edited after approval | Reopen affected reconciliation; never silently overwrite |
| Payroll export succeeds for some employees only | Record item-level success; retry only appropriate failed items |
| Xero is disconnected | Provide visible failure and controlled CSV alternative |
| Incident is reported retrospectively | Capture actual awareness information and escalate |
| Incident was first reported outside ShiftGuard | Record existing notification details; prevent duplicate reports |
| AI introduces an unsupported statement | Require correction and worker approval; keep original |
| AI service is unavailable | Continue manual text capture and direct reporting |
| Participant refuses to be recorded | Provide a non-voice workflow |
| A safeguarding reviewer is unavailable | Escalate through designated backup and external safety procedures |
| Worker disputes a timesheet adjustment | Preserve original, disputed status and resolution |
| Credential information is stale | Show unknown verification status, not a false clearance |
| Participant funding balance is unavailable | Display unknown balance; do not make an automatic claim determination |
| Duplicate worker names appear | Match by stable identifiers, not name alone |
| Imported records contain malicious spreadsheet formulas | Sanitise imported/exported content |
| A tenant requests cancellation | Revoke access, provide authorised exports and follow retention obligations |
These edge cases need to be included in the acceptance tests, not treated as optional hardening after launch.

## Part 8 — AI strategy

### 8.1. Do you need AI agents?
No. ShiftGuard does not require autonomous AI agents for its MVP.

A well-designed deterministic workflow with asynchronous jobs, bounded AI calls, human review and auditable state transitions is more appropriate.
| Capability | Recommended technology |
| --- | --- |
| Time and wage calculations | Deterministic code |
| Claim price validation | Deterministic code |
| Reporting deadline calculations | Deterministic code |
| Duplicate detection | Exact matching and explainable heuristics |
| User permissions | Deterministic policy enforcement |
| Voice transcription | Speech-to-text model |
| Shift-note structuring | Bounded LLM transformation |
| Possible incident signals | Rules and bounded classifier/LLM assistance |
| Required field checks | Schema and business rules |
| Financial reporting | SQL and deterministic aggregation |
| Regulatory change monitoring | Human-reviewed automation |
| Regulatory question answering | Optional RAG, later |
| Automatic incident reporting | Do not implement |
| Automatic approval of wages or claims | Do not delegate to AI |

### 8.2. Recommended AI use cases
| AI capability | Value | Stage |
| Speech-to-text | Easier worker documentation | MVP-B, if validated |
| Structure worker notes | Reduces formatting administration | MVP-B |
| Identify possible missing evidence | Supports clarification | MVP-B |
| Highlight incident-related language | Secondary safeguarding signal | Shadow mode, then controlled release |
| Summarise recurring exception causes | Improves management reporting | Growth |
| Explain configured rules in plain English | Easier troubleshooting | Growth |
| Search authoritative policies | Faster internal information retrieval | Growth |
| Draft progress reports from approved evidence | Reduces reporting time | Growth |
| Suggest possible rostering improvements | Potential operational savings | Later |

### 8.3. AI processing architecture

```mermaid
flowchart TD
    A[Worker text or audio] --> B[Consent and input validation]
    B --> C[Transcribe audio when needed]
    C --> D[Minimise identifying information]
    D --> E[Bounded structured transformation]
    E --> F[JSON schema validation]
    F --> G[Check source grounding]
    G --> H[Worker reviews draft]
    H --> I[Approved note]
    I --> J[Deterministic evidence checks]
    F --> K[Manual fallback if invalid]
```

#### Suggested structured output

```json
{
  "supportDelivered": [
    {
      "summary": "Source-grounded description",
      "sourceReferences": ["segment-1"]
    }
  ],
  "participantObservations": [],
  "goalObservations": [],
  "followUpRequired": [],
  "potentialConcernSignals": [],
  "missingInformation": [],
  "processingWarnings": [],
  "requiresHumanConfirmation": true
}
```

#### AI requirements
- Never fabricate services delivered.
- Never convert an uncertain observation into an established fact.
- Do not add diagnoses or clinical interpretations.
- Preserve relevant negation.
- Preserve whether a statement is an allegation or direct observation.
- Include the source segment supporting significant extracted statements.
- Do not modify the original evidence when generating a structured draft.
- Do not expose one tenant's data to another tenant.
- Do not allow care notes to act as instructions to system tools.
- Do not use customer information for model training without explicit, appropriate authorisation.
- Measure hallucination, omission and incorrect attribution rates.
- Maintain a complete non-AI fallback.

#### Evaluation strategy
Create a domain-reviewed evaluation dataset containing:
- Ordinary support notes.
- Incomplete notes.
- Ambiguous observations.
- Historical incident references.
- Negated statements.
- Mixed speakers.
- Transcription errors.
- Multiple participants.
- Informal language.
- Notes containing sensitive material.
- Prompt-injection attempts.

Use synthetic or appropriately authorised and de-identified records.

Incident signal recall and precision should be measured separately by concern category. A high aggregate accuracy figure can conceal poor performance on rare but serious incidents.

A release must not rely on either a keyword detector or LLM as the sole means of recognising safeguarding concerns.

## Part 9 — Data collection and transformation strategy

### 9.1. Is a comprehensive data strategy required?
Yes, but it should be significantly narrower than a general-purpose web data collection or RAG system.

ShiftGuard primarily processes structured operational and regulatory data. There is no initial need to crawl the internet at scale or collect large amounts of public information.
| Data requirement | Needed? | Stage |
| --- | --- | --- |
| Customer roster and attendance data | Yes | MVP |
| Payroll information and classifications | Yes | MVP |
| Care notes and evidence metadata | Yes, minimised | MVP |
| Official SCHADS provisions | Yes | MVP |
| NDIS regulatory guidance | Yes | MVP |
| NDIS support item pricing | Yes, if validating claims | MVP-B or later |
| Credential verification data | Yes, if offering credential checks | MVP-B |
| Public web scraping | No | Not required |
| Large-scale semantic search | No | Not required |
| Vector database for care records | No | Not required initially |
| Regulatory knowledge base | Yes, curated | Growth |
| RAG over authorised policies | Optional | Growth |
| Cross-provider analytics | Conditional | Later |

### 9.2. Data sources
| Source | Data | Collection approach | Refresh |
| --- | --- | --- | --- |
| Customer care platform | Rosters and attendance | Approved CSV or API | Daily or per pay cycle |
| Support worker app | Time events and notes | First-party API | Event-based |
| Xero Payroll | Employee mappings, pay periods, timesheets | OAuth API | On demand |
| Customer HR records | Classification and credentials | Approved import | On change |
| Fair Work Ombudsman / Commission | Award information | Curated authoritative sources | On official change |
| NDIA | Pricing schedules and support catalogue | Official downloads | On official change |
| NDIS Commission | Reporting and worker screening guidance | Curated authoritative sources | On official change |
| Customer policies | Local operational rules | Administrator upload | On approved change |

Do not assume that every competing care platform exposes affordable API access. For example, ShiftCare currently advertises its API on Premium and Enterprise plans. That may affect customer willingness to pay for an integration. 

### 9.3. Data pipeline architecture

```mermaid
flowchart TB
    subgraph SOURCES[" "]
        direction TB
        CSV["CSV exports"]
        API["Approved APIs"]
        MOB["Mobile events"]
    end

    S1["<b>1. Ingestion and staging</b><br/>Tenant ID, source metadata, checksums, timestamps, provenance"]
    S2["<b>2. Validation and privacy screening</b><br/>Schema validation, file safety, permission checks, quarantine"]
    S3["<b>3. Normalisation and reconciliation</b><br/>Identifiers, duplicates, units, timezones, source conflicts"]
    S4["<b>4. Enrichment and rule evaluation</b><br/>Employment mappings, evidence checks, award versions, optional AI extraction"]
    S5["<b>5. Canonical operational data</b><br/>PostgreSQL · Versioned records · Evidence and lineage"]

    subgraph OUTPUTS[" "]
        direction TB
        EXC["Exceptions"]
        ANA["Analytics"]
        EXP["Exports"]
    end

    SOURCES --> S1 --> S2 --> S3 --> S4 --> S5 --> OUTPUTS

    classDef plain fill:#fcfcfc,stroke:#e2e2e2,color:#555
    classDef stage fill:#e5f1ee,stroke:#e5f1ee,color:#111
    classDef canonical fill:#233f3d,stroke:#233f3d,color:#eef5f3

    class CSV,API,MOB,EXC,ANA,EXP plain
    class S1,S2,S3,S4 stage
    class S5 canonical

    style SOURCES fill:none,stroke:none
    style OUTPUTS fill:none,stroke:none
```

### 9.4. Data quality framework
| Dimension | Validation example |
| --- | --- |
| Completeness | Required employee and date fields are known |
| Accuracy | Actual working time matches confirmed evidence |
| Validity | Employment classification is supported |
| Uniqueness | External shift identifier is not duplicated |
| Consistency | Timesheet and source attendance agree or are explained |
| Timeliness | Source was synchronised within agreed interval |
| Traceability | Every record can be traced to source and version |
| Authorisation | Data was imported under an authorised purpose |

Rather than create a single opaque “trust score”, I would present explicit quality indicators and rule outcomes.

A missing optional note field is not equivalent to a missing employee classification, and neither should be concealed by a weighted average.

### 9.5. Regulatory knowledge collection
Maintain a curated registry of official regulatory material.

Suggested metadata:
- Regulator or authoritative organisation.
- Official URL.
- Document title.
- Relevant clause.
- Version or publication date.
- Effective start and end dates.
- Applicable worker or provider category.
- Retrieval date.
- Content hash.
- Legal interpretation status.
- Reviewer.
- Linked production rules.

A monitoring job can detect updates to known sources, but detected changes must create a review task rather than automatically modify production payroll rules.

### 9.6. Search and RAG recommendation

**MVP**:
Use PostgreSQL full-text search, exact identifiers and structured filters for:
- Shifts.
- Employee references.
- Exceptions.
- Pay periods.
- Approved notes, subject to permissions.
- Rule explanations.
- Evidence packages.

#### Growth stage
Consider RAG for internal policy and regulatory assistance only when:
- Customers repeatedly request it.
- The authoritative source set is maintained.
- Responses cite the specific source and effective date.
- Search permissions are applied before retrieval.
- Unsupported questions produce an appropriate abstention.
- Sensitive care records are excluded unless a separately approved use case justifies inclusion.

There is no need for a separate vector database solely to support the initial MVP.

## Part 10 — Technical architecture and scalability

### 10.1. Technology recommendation
Your preferred technology stack is well suited to the initial product.
| Layer | Recommendation |
| --- | --- |
| Web application | SvelteKit |
| Mobile capture | React Native and Expo |
| API | Hono with TypeScript |
| Deployment | Northflank, subject to verified regional and contractual requirements |
| Edge and protection | Cloudflare |
| Primary database | PostgreSQL |
| Queue and ephemeral cache | Redis |
| Background jobs | Separate TypeScript worker processes |
| Document/audio storage | Region-appropriate S3-compatible object storage |
| Live updates | Server-Sent Events |
| Authentication | Established OIDC-compatible solution |
| Rule engine | Pure, versioned TypeScript calculation modules |
| AI providers | Pluggable, contractually reviewed providers |
| Observability | OpenTelemetry-compatible tooling |
| CI/CD | GitHub Actions |
| Infrastructure | Infrastructure-as-code |

### 10.2. Recommended architecture
Web application - SvelteKitCloudflare protectionMobile application - ExpoHono APIAuthentication and tenantauthorisationPostgreSQLEncrypted object storageRedis job queueAuthenticated SSEData ingestion workersDeterministic rule workersOptional AI processingworkersNotification workersIntegration workersApproved external AI serviceNotification servicesXero PayrollReporting and exportsObservability and securitymonitoring





Start with a modular monolith and separate asynchronous workers, rather than decomposing every feature into an independent microservice.

### 10.3. Domain modules
The server-side codebase should have explicit boundaries:
modules/
  identity/
  organisations/
  authorisation/
  workforce/
  participants/
  shifts/
  attendance/
  shift-notes/
  imports/
  reconciliation/
  award-rules/
  exceptions/
  safeguarding/
  payroll/
  claim-readiness/
  integrations/
  notifications/
  audit/
  reports/
  billing/
  regulatory-content/


Share schemas and types between the web application, mobile application and API where appropriate.

The rule engine should remain independent from UI components, LLM prompts and integration-specific payloads.

### 10.4. Improved PostgreSQL data model
Your original schema is a good conceptual starting point, but I would change several important areas.
| Table | Purpose |
| --- | --- |
| organisations | Tenant and organisation configuration |
| organisation_sites | Facilities and operational teams |
| memberships | User-to-organisation associations |
| roles, permissions | Authorisation |
| workers | Employee and contractor references |
| employment_assignments | Effective-dated classification and agreement |
| worker_credentials | Verification status and expiry metadata |
| participants | Minimal participant identity |
| service_agreements | Relevant support agreement versions |
| shifts | Scheduled work |
| shift_assignments | Workers associated with shifts |
| support_allocations | Participant-to-shift relationships |
| attendance_events | Check-in/out and correction events |
| work_segments | Paid work, breaks, sleepovers and interruptions |
| travel_records | Associated travel information |
| shift_notes | Logical note record |
| shift_note_versions | Original and corrected note versions |
| evidence_records | Links to supporting documents and confirmations |
| import_jobs | Batch import processing |
| source_records | Provenance and source identifiers |
| reconciliation_runs | Rule execution instances |
| rule_definitions | Rule catalogue |
| rule_versions | Effective-dated approved logic |
| rule_results | Calculations and traceable outcomes |
| exceptions | Reviewable discrepancies |
| exception_actions | Assignment and resolution history |
| incident_concerns | Restricted initial concern records |
| incident_assessments | Human decisions and classification |
| incident_deadlines | Applicable reporting obligations |
| incident_notifications | Evidence of regulator notification |
| pay_periods | Defined payroll intervals |
| payroll_batches | Approved export snapshots |
| payroll_batch_items | Export line items and statuses |
| earning_code_mappings | Xero or other payroll mapping |
| claim_evidence_checks | Separate claim readiness |
| integration_connections | Encrypted connection metadata |
| external_record_links | Internal/external identity associations |
| outbox_events | Reliable asynchronous event publication |
| notifications | Delivery and acknowledgement |
| audit_events | Append-only authorised change history |
| subscriptions | Billing configuration |

#### Important schema changes
Separate workers from users. Some imported workers will not have a ShiftGuard login.

Do not store only one schads_level on a user. Employment conditions can change over time and may differ by engagement.

Do not model a shift with just one participant. Group supports and shared staffing can require more complex allocations.

Do not store participant funding as a single supposedly authoritative remaining balance. Funding data may be partial, categorised and stale.

Do not keep the incident flag only inside the shift-note record. Incidents require an independent lifecycle and restricted permissions.

Do not rely on an unrestricted diff_json for audit logs. This could unintentionally copy sensitive care records into broadly accessible logging infrastructure.

### 10.5. State management
Maintain independent state machines for:
- Shift attendance.
- Note submission.
- Payroll reconciliation.
- Claim evidence.
- Safeguarding review.
- Export batch.
- Individual export item.
- Import and integration job.
For instance:
| Domain | Example states |
| --- | --- |
| Attendance | Scheduled → In progress → Completed → Corrected |
| Note | Draft → Submitted → Reviewed → Amended |
| Payroll | Unchecked → Review required → Ready → Exported → Adjusted |
| Claim evidence | Unchecked → Incomplete → Ready → Held |
| Concern | Raised → Acknowledged → Assessed → Follow-up → Closed |
| Export batch | Draft → Approved → Processing → Partial failure / Completed |
A state transition in one domain must not silently alter another domain.

### 10.6. API requirements
In addition to the endpoints you proposed, I would include:
| Endpoint | Purpose |
| --- | --- |
| POST /v1/imports | Create import job |
| POST /v1/imports/:id/preview | Validate and preview |
| POST /v1/imports/:id/commit | Accept mapped import |
| GET /v1/imports/:id/errors | Retrieve invalid records |
| GET /v1/shifts/:id/evidence | Retrieve authorised evidence |
| POST /v1/shifts/:id/corrections | Request recorded correction |
| POST /v1/reconciliation-runs | Run scoped checks |
| GET /v1/rule-results/:id | Retrieve calculation trace |
| POST /v1/exceptions/:id/assign | Assign reviewer |
| POST /v1/exceptions/:id/clarifications | Request clarification |
| POST /v1/exceptions/:id/resolve | Resolve with explanation |
| POST /v1/concerns | Record a safeguarding concern |
| POST /v1/concerns/:id/acknowledge | Acknowledge |
| POST /v1/concerns/:id/assessments | Record human assessment |
| POST /v1/concerns/:id/notifications | Record regulator notification |
| POST /v1/payroll-batches | Create batch |
| POST /v1/payroll-batches/:id/approve | Authorised approval |
| POST /v1/payroll-batches/:id/export | Trigger export job |
| GET /v1/payroll-batches/:id/items | Inspect item-level results |
| GET /v1/stream/ops | Receive permitted live updates |
| GET /v1/reports/payroll-readiness | Query readiness report |
SSE design
Use SSE to communicate lightweight notifications such as:
{
  "eventId": "evt-example",
  "type": "exception.created",
  "resourceId": "exception-example",
  "occurredAt": "2026-12-30T02:00:00Z"
}


Avoid broadcasting complete care notes, transcripts or incident details.

Implement:
- Tenant and role authorisation.
- Event identifiers.
- Resume support.
- Reconnection backoff.
- Heartbeats.
- Connection limits.
- Polling fallback.
- Server-side permission filtering.

### 10.7. Reliability and event processing
Redis should not be your only system of record for important workflow jobs.

Use the transactional outbox pattern:
1. Commit the operational record and outbox event in the same database transaction.
2. Publish the outbox event to the queue.
3. Process the event idempotently.
4. Record completion or retry state.
5. Place persistent failures into a dead-letter workflow.
6. Alert operators to unresolved failures.
For external APIs such as Xero, maintain your own durable export intent and external-record mapping. Detect uncertain responses before retrying to avoid duplicate external records.

### 10.8. Scalability strategy
I would not design the entire initial system around millions of concurrent users. Instead, design for a gradual increase in organisations, active workers, shift events and background processing.
Progressive infrastructure model
Pilot
5 organisations · Up to 500 workers

Shared application services, managed database, Redis and independent job workers.

Early growth
100 organisations · Up to 10,000 workers

Horizontal API scaling, worker-pool autoscaling, connection pooling and query optimisation.

Established product
1,000 organisations · Up to 100,000 workers

Read replicas where justified, large-table partitioning, reporting aggregates and workload isolation.

Large-scale platform
10,000 organisations · Up to 1 million workers

Tenant-aware workload placement, regional deployment if required, dedicated analytics infrastructure and tenant-level isolation options.

Illustrative capacity planning scenarios. Actual requirements depend on workload patterns and measured demand.

### Capacity example
Assuming 200,000 daily active workers and two recorded shifts per worker per day:
| Workload | Daily volume |
| --- | --- |
| Shifts | 400,000 |
| Check-in and check-out events | 800,000 |
| Shift notes, if one per shift | 400,000 |
| Rule evaluations, if 15 per shift | 6 million |
| Audio, if 25% of notes use 1.5-minute dictation | 150,000 minutes |

This level of usage is feasible with appropriate system design, but the cost of audio processing, notifications and operational support could become much more significant than ordinary API traffic.

## Part 11 — Security, privacy and regulatory risk

### 11.1. Regulatory obligations
| Area | Product implication |
| --- | --- |
| NDIS incident reporting | Human assessment, escalation and deadline tracking |
| NDIS record keeping | Accurate, reproducible support evidence |
| SCHADS Award | Effective-dated, independently validated rules |
| Fair Work record keeping | Appropriate preservation of time and wage records |
| Worker screening | Verified status for applicable roles |
| Australian Privacy Act and APPs | Appropriate collection, access, security and disclosure |
| Notifiable Data Breaches scheme | Detection, incident response and applicable notification |
| State and territory health privacy laws | Jurisdiction-specific review |
| Electronic surveillance and recording laws | Appropriate controls for voice and location capture |
The Fair Work Ombudsman specifies a seven-year retention requirement for employer time and wage records. NDIS incident management guidance also specifies a minimum seven-year period for relevant incident records. These obligations do not mean that all raw audio, technical logs and cached data should automatically be retained for seven years. 

Fair Work Ombudsman+1

The OAIC specifically identifies disability health service providers handling health information as potentially covered by the Privacy Act, even if they are small businesses. ShiftGuard itself should obtain advice on its own legal status and contractual responsibilities as a software provider. 

OAIC

Worker screening requirements apply to specified roles, including risk-assessed roles and key personnel in registered providers; a universal rule for every employee would not be sufficiently precise. 

NDIS Quality and Safeguards Commission

### 11.2. Security control baseline
Mandatory before a pilot processes real sensitive information:
- Tenant isolation.
- Role-based and resource-level authorisation.
- Multi-factor authentication for privileged users.
- TLS.
- Encryption at rest.
- Key management and rotation.
- Restricted incident data access.
- Audit events for critical changes.
- Secure secrets management.
- Input validation.
- Secure file uploads.
- Dependency and vulnerability scanning.
- Backup and recovery testing.
- Secure mobile local storage.
- Session and device revocation.
- Rate limiting.
- Privacy impact assessment.
- Published security contact.
- Data breach response procedure.
- Subprocessor inventory.
- Appropriate agreements with pilot customers.
- Independent security testing appropriate to the product's risk.

### 11.3. Hosting and external AI providers
I recommend Australian-region hosting and processing where feasible, as a customer trust and risk-management choice.

However, do not advertise that all data stays in Australia until you have independently verified:
- Database location.
- Object storage location.
- Backups.
- Redis.
- Logs and telemetry.
- Support access.
- Speech transcription provider.
- LLM inference provider.
- CDN and edge processing.
- Subprocessors.
Australian hosting alone does not automatically satisfy privacy obligations. Cross-border disclosure and processing require consideration of APP 8 and related responsibilities, including the contractual and practical control retained over personal information. 

OAIC+2

11.4. Data retention strategy
| Data category | Proposed policy |
| --- | --- |
| Time and wage evidence | Applicable statutory and contractual period |
| Incident records | Applicable incident record retention period |
| Approved care records | Applicable legal and provider retention requirements |
| Raw audio | Minimise retention; delete after approved transformation where authorised |
| Rejected AI drafts | Short retention where appropriate |
| Operational technical logs | Short, purpose-limited retention |
| Audit records | As required for the corresponding domain |
| Backups | Defined rolling lifecycle with legal-hold support |
| Sales prospect information | Review and remove when no longer needed |

Final retention periods must be approved before production by an appropriately qualified adviser.

### 11.5. Non-functional requirements
| Requirement | Proposed target |
| --- | --- |
| Normal API response time | P95 under 300 ms for representative simple reads |
| Interactive reconciliations | Immediate acknowledgement, asynchronous completion |
| Availability | 99.9% target after production maturity |
| Sensitive write durability | Committed database record before success response |
| Notification processing | Immediate dispatch attempt for confirmed critical alerts |
| Recovery time | Initial target within four hours |
| Recovery point | Initial target within 15 minutes |
| Accessibility | WCAG 2.2 AA target |
| Backup recovery | Tested regularly |
| Export repeatability | Same approved source snapshot produces same result |
| Auditability | All critical changes traceable |
| Data portability | Authorised customer exports |
| Mobile offline operation | Queue and safely reconcile supported actions |

These are proposed service objectives, not existing capabilities or guaranteed contractual SLAs. Critical incident communication also requires independent fallback procedures.

## Part 12 — Product success metrics

### 12.1. North-star metric
Coordinator and payroll administration hours saved per completed pay period, with no loss of accuracy, worker entitlement or safeguarding quality.

This is more commercially meaningful than the number of AI notes generated or exceptions created.

### 12.2. KPI scorecard
| Category | Metric | Initial pilot target |
| --- | --- | --- |
| Efficiency | Reconciliation time reduction | 30% |
| Efficiency | Time spent chasing missing data | 25% reduction |
| Data quality | In-scope shift records reviewed | 95% |
| Data quality | Reduction in unresolved missing records by comparable cut-off | 30% |
| Rule quality | Precision of selected non-critical flags | 85%+ |
| Payroll | Duplicate export records caused by ShiftGuard | 0 |
| Payroll | Unauthorised changes to approved batch | 0 |
| Safeguarding | Tested critical manual alerts dispatched successfully | 100% in release tests |
| Safeguarding | Acknowledgement within provider-defined target | Measured and tracked |
| AI quality | Material unsupported statements in approved evaluation samples | 0 target |
| Adoption | Weekly active designated operations reviewers | 80% |
| Commercial | Paying pilot customers | 5 |
| Commercial | Pilot-to-subscription conversion | At least 3 of 5 |
| Commercial | Mature gross margin | 75–85% target |

#### Measuring savings fairly
Establish a baseline across at least two comparable pay periods where possible.

Record:
- Number of shifts.
- Number of employees.
- Administrative hours.
- Number and type of corrections.
- Manual contacts required.
- Accepted and rejected flags.
- Material payroll discrepancies.
- Confirmed billing discrepancies.
- Provider feedback.

Normalise by number of shifts or employees so that differences in workload do not distort the results.

Separate:
1. Realised financial savings.
2. Time or capacity savings.
3. Identified amounts requiring investigation.
4. Risk reduction that cannot reliably be expressed in dollars.

Do not add all four together and advertise the result as money recovered.

## Part 13 — Product roadmap

Illustrative roadmap from commencement

### Phase 0 — Discovery
Deliverables:
- Twenty or more customer interviews.
- Five representative usable datasets.
- Competitor workflow comparison.
- Regulatory requirements register.
- Security and privacy assessment.
- Synthetic-data demonstration.
- Initial partner discussions.
- Priced pilot offer.


**Exit gate**: Evidence of a recurring problem that cannot be adequately solved using existing customer configurations.

### Phase 1 — Paid concierge pilots
Deliverables:
- Controlled data import.
- Selected reconciliation checks.
- Human-reviewed exception reports.
- Baseline measurements.
- Weekly customer reviews.
- Five paid agreements.

**Exit gate**: Five paying pilots and repeatable evidence of value.

### Phase 2 — Production MVP
Deliverables:
- Self-service or guided import.
- Exception dashboard.
- Versioned deterministic rules.
- Payroll CSV export.
- Xero draft timesheet integration.
- Basic notifications.
- Secure audit evidence.
- Optional worker capture.
- Validated safeguarding workflow.

**Exit gate**: At least three paying pilot renewals and acceptable operational reliability.

### Phase 3 — Growth
Potential features:
- Reusable integration connectors.
- Mobile clarification workflow.
- Credential expiry reminders.
- Shift-level contribution estimates.
- Recurring root-cause analysis.
- Multi-branch reporting.
- Accountant and bookkeeper partner portal.
- Claim evidence checking.
- Approved AI note structuring.

**- Configurable** reports.

### Phase 4 — Expansion
Potential features:
- Advanced SCHADS coverage.
- Regulatory change impact simulation.
- Additional payroll integrations.
- Plan manager reconciliation.
- Automated claim status reconciliation.
- Data warehouse and sophisticated analytics.
- Additional languages.
- Separate aged-care offering.
- Enterprise security and authentication.
- Custom workflow configuration.
- Geographic expansion with entirely separate regulatory packs.
Do not automatically progress to the next phase because a date has been reached. Each phase requires evidence of demand and commercial viability.

## Part 14 — Business model and pricing
### 14.1. Recommended revenue model
A subscription based on active workers, with a minimum organisation fee.

This is more predictable than charging for each AI command, note, alert or exception.

| Model | Advantages | Disadvantages |
| Per active worker | Scales with workforce and workload | Seasonal billing variability |
| Per organisation | Simple and predictable | May underprice larger customers |
| Per participant | Familiar in NDIS software | Less aligned with payroll value |
| Per shift | Strong usage relationship | Can discourage recording and create billing uncertainty |
| Percentage of recovered revenue | Attractive initial proposition | Attribution disputes and problematic incentives |
| Base fee plus worker bands | Predictable with scalable revenue | Requires clear active-worker definition |

Recommendation: Base subscription with generous active-worker bands.

Never charge for reporting incidents or submitting safeguarding concerns. Pricing should not create incentives to suppress important information.

### 14.2. Proposed subscription plans

These are proposed Australian dollar prices, excluding GST, to test during discovery—not existing market-validated prices.

`subscription-plans.png`

**Essential** | A$129 /month | Up to 25 active workersData imports

- Core reconciliation checks
- Exception review
- Payroll CSV export
- Audit history

**Professional** | A$249 /month | Up to 60 active workersEssential features [Primary proposition]

- Xero integration
- Advanced reconciliation
- Evidence readiness
- Automated reminders
- Optional worker workflows



**Growth** | A$449 /month | Up to 150 active workersProfessional features

- Multi-site reporting
- Advanced rule configuration
- Priority support
- Management analytics


**Partner / Enterprise** | Custom Multiple organisations or larger workforces

- Multi-organisation console
- Consolidated reporting
- Volume pricing
- Enterprise integrations
- Contractual service levels

Final package entitlements should only be marketed when the respective functionality is available. Core safety, security and privacy controls must not depend on subscription tier.


### 14.3. Founding customer pilot offer

**ShiftGuard Founding Provider Program** [Recommended offer] | A$499 + GST · One-time pilot fee

Six-week, tightly scoped paid pilot for up to 50 workers and one organisation.

**Included**:
- Initial operational workflow assessment.
- Guided data import and configuration.
- Baseline reconciliation report.
- At least two pay-period reconciliation reviews.
- Documented findings and exception explanations.
- Weekly feedback sessions.
- End-of-pilot value assessment.
- Direct access to the founding team.

**Founding member incentives**:
- No standard onboarding fee on subsequent subscription.
- 20% discount on the agreed subscription for the first 12 months.
- Priority input into validated product improvements.
- Optional migration and configuration assistance.
- No automatic long-term subscription commitment.

Live functionality depends on pilot readiness and must be described precisely in the signed pilot agreement. Compliance certification, guaranteed financial recovery and complete award coverage are excluded.

**Why charge for the pilot?**

A free trial can establish curiosity but rarely establishes willingness to pay.

A paid pilot tests:
- Whether the problem matters.
- Whether the decision-maker has purchasing authority.
- Whether the provider will invest time in onboarding.
- Whether the proposed economic value is believable.
- Whether there is potential for recurring revenue.

You can offer a small, free, privacy-controlled discovery assessment before the paid pilot.

### 14.5. Unit economics and cost control
Using a Professional subscription of A$249 per month as an example, consider the following hypothetical mature cost allocation.
| Direct monthly cost per customer | Assumption |
| --- | --- |
| Application and database allocation | A$15 |
| AI processing | A$15 |
| Integration cost allocation | A$5 |
| Storage, messaging and backups | A$7 |
| Direct customer support allocation | A$20 |
| Payment processing | A$5 |
| Total direct cost | A$67 |
| Gross profit contribution | A$182 |
| Gross margin | 73.1% |

These are illustrative budget assumptions, not verified supplier quotes. Test them with real usage, especially support time and transcription volume.

#### AI cost strategy
- Make voice capture optional.
- Use smaller models for structured extraction when reliable.
- Limit unnecessarily long recordings.
- Avoid repeated processing of unchanged notes.
- Process only necessary fields.
- Use one bounded extraction call where appropriate.
- Measure provider cost per processed shift.
- Introduce transparent voice-processing allowances or fair-use policies.
- Preserve a free manual documentation pathway.

#### Xero integration pricing
An important current integration cost consideration is Xero's developer pricing.

| Developer tier | Maximum connections | Published monthly fee |
| --- | --- | --- |
| Starter | 5 | A$0 |
| Core | 50 | A$35 |
| Plus | 1,000 | A$245 |
| Advanced | 10,000 | A$1,445 |

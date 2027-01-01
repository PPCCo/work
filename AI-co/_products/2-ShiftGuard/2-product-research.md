# ShiftGuard — Product Discovery, MVP Requirements and Go-to-Market Strategy

https://chatgpt.com/c/6b34762f-1ff0-83ec-9471-63636021f75d

Target market: Australian NDIS disability support and care providers
Business model: B2B SaaS

Initial commercial milestone: Five paying pilot customers
Research date: 30 December 2026


## Part 1 — Executive assessment

### 1.1. Is ShiftGuard worth building?

There is credible evidence of financial pressure, administrative complexity and compliance obligations in the Australian disability services sector. However, ShiftGuard's proposed functionality overlaps substantially with existing care management platforms.

- Market need: Strong
- Original differentiation: Weak
- Technical feasibility: High
- Regulatory complexity: High
- Recurring revenue potential: Promising

My recommendation is to build ShiftGuard, but **substantially change its initial positioning and MVP boundaries**.

I would not initially build another end-to-end NDIS care management system.

Established platforms already provide:
- Staff rostering and scheduling.
- Mobile applications for support workers.
- Shift notes and progress reports.
- AI-assisted documentation.
- NDIS budget management and claiming.
- Incident management.
- Payroll and accounting integrations.
- Worker credential management.
- SCHADS Award checks.

Both ShiftCare and Brevity publicly advertise substantial portions of the original ShiftGuard feature set, including AI functionality. Brevity's recently launched platform even advertises AI incident checking, claim validation and payroll exception review. 

Consequently, AI-generated shift notes, incident detection and Xero integration alone are not sufficient competitive differentiators.

### 1.2. Recommended product positioning

ShiftGuard is a pre-payroll, care evidence and compliance assurance platform that helps disability service providers identify and resolve operational discrepancies before they become expensive problems.

Instead of asking customers to replace their existing software, initially offer to work alongside it.

The product should answer five questions that an operations manager, payroll manager or business owner cares about:

1. Did the support that was rostered actually take place?
2. Is there sufficient and accurate evidence of the support delivered?
3. Are there unresolved payroll discrepancies?
4. Is there anything that requires immediate compliance or safety attention?
5. Is the organisation ready to process payroll and prepare claims?

```mermaid
---
title: Recommended product model
---
flowchart TB
    subgraph INPUTS[" "]
        direction LR
        A["📅 <b>Roster data</b><br/>Existing care platform"]
        B["📋 <b>Care records</b><br/>Notes and attendance"]
        C["👥 <b>Employee data</b><br/>Payroll and policies"]
    end

    subgraph CORE["🛡️ ShiftGuard"]
        direction TB
        D["Reconciliation · Evidence checks · Exception detection · Human approval"]
        E["Payroll readiness"]
        F["Incident escalation"]
        G["Evidence completeness"]
        H["Audit trail"]

        D ~~~ E
        D ~~~ F
        E ~~~ G
        F ~~~ H
    end

    subgraph OUTPUTS[" "]
        direction LR
        I["👛 <b>Payroll</b><br/>Reviewed timesheets"]
        J["📄 <b>Claim preparation</b><br/>Evidence package"]
        K["📈 <b>Management</b><br/>Operational reporting"]
    end

    INPUTS --> CORE
    CORE --> OUTPUTS

    classDef card fill:#fcfcfc,stroke:#e2e2e2,color:#111
    classDef core fill:#1f3a3f,stroke:#1f3a3f,color:#cfeee8

    class A,B,C,I,J,K card
    class D,E,F,G,H core

    style CORE fill:#1f3a3f,stroke:#1f3a3f,color:#ffffff
    style INPUTS fill:transparent,stroke:transparent
    style OUTPUTS fill:transparent,stroke:transparent
```


This approach has several potential advantages:
- Less resistance to adoption.
- Less data migration.
- No requirement for every support worker to immediately change applications.
- A smaller initial development scope.
- A clearer financial benefit to the purchaser.
- Potential to partner with existing software and service businesses.
- A path towards eventually building a broader care operations platform, if customers demand one.

The potential disadvantage is dependence on access to third-party data. Obtaining sufficiently detailed roster, timesheet and care-note exports is therefore an early feasibility gate, not something to assume.

## Part 2 — Industry and market research

### 2.1. Australian NDIS market opportunity
The September 2026 NDIS quarterly report provides the following market indicators.

- Active registered providers nationally: 18,566
- Active registered providers serving NSW participants: 8,340
- Providers serving plan-managed participants: 213,603
- Service-provider payments via plan managers during the quarter: A$8.8bn

Source: September 2026 NDIS Quarterly Report and accompanying statistical tables. Provider counts across states overlap; they should not be added together to estimate the national market. [ndis.gov.au]

**Active registered providers by participant state [September 2026]**:

- NSW: 8,340
- VIC: 7,058
- QLD: 5,496
- WA: 2,711
- SA: 2,534
- TAS: 1,072
- ACT: 1,081

Source: NDIA, Table D.21. Counts reflect the participant's state, not necessarily the provider's headquarters.

Although the market looks large, most small individual or unregistered providers are unlikely to be attractive initial customers for ShiftGuard.

A company employing 50 support workers has considerably more need for reconciliation, supervision, payroll checks and exception management than an independent support worker serving two participants.

### 2.2. Evidence of financial pressure
The 2026 National Disability Services State of the Disability Sector and Workforce Census identified significant pressures among surveyed organisations.

- 91% Reported providing unfunded supports
- 79% Concerned about delivering NDIS services under current pricing arrangements
- 83% Identified gaps in participant plans
- 73% Identified required supports that were not funded
- 72% Identified planning delays, errors or reassessments

Source: NDS 2026 sector survey. These figures describe respondents, not all Australian providers. [nds.org.au]

**Product implication**: Providers are under pressure to improve operational efficiency, but the same financial pressure may make them reluctant to purchase additional software. ShiftGuard needs to demonstrate measurable savings rather than merely offer more functionality.

### 2.3. What problems are worth solving?
The following is a prioritised assessment. There is a distinction between evidence that a problem exists across the industry and evidence that customers would purchase ShiftGuard to solve it.

| Problem | Business impact | Evidence strength | MVP priority |
| --- | --- | --- | --- |
| Payroll preparation and manual reconciliation | Recurring administrative cost | Medium–High | P0 |
| Incorrect SCHADS Award interpretation | Underpayments, corrections, disputes | High | P0 |
| Incomplete support delivery records | Claim disputes and audit preparation | High | P0 |
| Late recognition of potential incidents | Participant safety and regulatory exposure | High | P0, limited scope |
| Missing or late shift notes | Coordinator follow-ups and incomplete records | Medium | P0 |
| Duplicate or inconsistent timesheets | Payroll errors and rework | Medium | P0 |
| Missed billable services | Revenue leakage | Medium | P1 |
| Expired worker credentials | Compliance and workforce disruption | High | P1 |
| Poor visibility into shift profitability | Financial performance | Medium | P1 |
| Unreliable participant budget estimates | Overservicing or unfunded support | High | P1 |
| Staff scheduling inefficiencies | Labour costs | High, but crowded market | P2 |
| Progress report preparation | Administrative burden | Medium | P2 |
| Family communication | Service experience | Not established for ShiftGuard | P3 |

**Priority definitions**:
- P0: Essential to the initial product proposition.
- P1: High-value additions after validation or where specifically required by pilot customers.
- P2: Growth-stage functionality.
- P3: Optional, subject to demonstrated demand.

None of the research so far establishes how frequently individual providers experience these problems, how much they lose, or whether their existing systems adequately resolve them. These are critical discovery questions.

### 2.4. Competitor analysis
| Competitor | Existing strengths | Threat to ShiftGuard |
| --- | --- | --- |
| ShiftCare | Rostering, mobile workforce, notes, payroll integration, AI, claims | Very high |
| Brevity | Comprehensive NDIS workflows, AI analysis, budgets, payroll, incidents and claims | Very high |
| Employment Hero | Payroll and deterministic award interpretation | High for payroll functionality |
| Xero Payroll | Payroll, accounting, timesheets and existing customer relationships | Complementary, but overlaps in payroll |
| Spreadsheets and manual reconciliation | Flexible, familiar, inexpensive | High for price-sensitive providers |
| Bookkeepers and payroll specialists | Trusted relationships and domain expertise | Potential competitor and channel partner |
ShiftCare currently advertises a Basic plan starting at $8 per user per month with annual billing, with AI included. Brevity uses participant-based pricing and offers tailored quotes for its packages. Employment Hero already offers automated award interpretation and rule testing. 

ShiftCare AU+2

What existing customers appear to dislike
Public ShiftCare reviews include requests for better incident report exports, more flexible client-associated documentation, and finer control over notifications. However, the retrieved Capterra review sample was predominantly positive, so it would be incorrect to conclude that most customers are dissatisfied. 

Capterra Australia 2026

The opportunity is not necessarily to replace software customers are unhappy with. It may be to solve the residual problems that remain even after they deploy good software.
### 2.5. Potential competitive differentiators
These are differentiation hypotheses to validate, rather than claims that competitors cannot deliver them.
| Differentiator | Customer value | Priority |
| --- | --- | --- |
| Independent cross-system reconciliation | Finds discrepancies between systems, not just within one system | Highest |
| No-migration onboarding | Reduces implementation cost and disruption | Highest |
| Explainable payroll exception detection | Helps payroll staff understand why a record requires review | Highest |
| Separate payroll, claims and compliance readiness | Prevents one workflow from incorrectly blocking another | Highest |
| Historical pay-period comparison | Identifies recurring causes of corrections | High |
| Audit evidence bundles | Reduces effort assembling supporting records | High |
| Managed initial reconciliation | Removes technical barriers for early customers | High |
| Worker clarification tasks | Reduces repeated calls and messages | High |
| Financial leakage analysis | Demonstrates direct measurable value | High |
| Multi-provider bookkeeper console | Allows one partner to manage several customers | High, after MVP |
| Regulatory change impact simulator | Shows which scenarios and records may be affected by rule changes | Later |
| Cross-provider benchmarking | Potential network advantage, subject to privacy and consent | Later |

My preferred differentiator is the combination of independent verification, explainability, low-disruption onboarding and measurable operational outcomes.




## Part 22 — Risks, caveats and mitigation strategy
| Risk | Impact | Likelihood assessment | Mitigation |
| --- | --- | --- | --- |
| Incumbents already meet customer needs | Critical | High | Validate residual problems before building |
| Limited willingness to pay | Critical | High | Paid pilots and measurable value |
| Third-party API access restricted | High | High | CSV-first approach and customer-specific integration spike |
| Duplicate data-entry burden | High | Medium | Import and reconciliation first |
| Incorrect award interpretation | Critical | High | Narrow rule scope, specialist validation and manual review |
| Missed safeguarding concerns | Critical | Medium–High | Existing reporting channels, manual escalation and shadow-mode AI |
| Excessive false alerts | High | High | Context checks, controlled thresholds and feedback |
| Sensitive data breach | Critical | Medium | Privacy-by-design controls and operational testing |
| Incorrect claim assumptions | High | Medium | Evidence readiness rather than automatic claims initially |
| Xero duplicate submissions | High | Medium | Idempotency, reconciliation and durable external mappings |
| AI hallucinations | High | Medium–High | Source grounding, structured output and human confirmation |
| Labour surveillance concerns | High | Medium | Limit geolocation, transparent policies and worker consultation |
| Unprofitable customer support burden | High | Medium–High | Standardised onboarding and usage metrics |
| Excessive founder development scope | High | High | Stage gates and strict feature boundaries |
| Regulatory changes | High | High | Curated change monitoring and versioned rules |
| Sales pipeline too small | High | High | Partner referrals and expand qualified outreach |
| Customers fail to provide usable data | Critical | Medium–High | Early sample-export validation |
| Liability exceeds commercial resources | Critical | Medium | Professional legal review and appropriate insurance |
| Product name conflict | Medium | Unknown | Trademark, business name and domain screening before launch |

The risk assessments are qualitative hypotheses. They should become a maintained risk register with owners, review dates, mitigation status and acceptance criteria.

The most significant risk remains commercial differentiation, not technical scalability.


## Part 25 — MVP release gate and final recommendation
Before ShiftGuard becomes a production tool used for real payroll or safeguarding workflows, verify the following.
Production readiness checklist
0/17

Commercial validation

- Five paid agreements
- Repeatable and measurable customer problem
- Viable import and integration path
- At least three customers interested in ongoing subscription

Domain validation

- Selected SCHADS rules independently reviewed
- Unsupported scenarios explicitly handled
- Incident workflow evaluated by safeguarding specialist
- Record keeping and evidence requirements documented

Security and reliability
- Tenant isolation and permission tests passed
- Privacy impact assessment completed
- Agreements and subprocessors reviewed
- Backup recovery and incident response tested
- External export retries and duplicate prevention tested

User experience
- Coordinator workflow validated
- Worker accessibility and correction flow tested
- Notification and escalation fallback tested
- Customers can export their authorised records

This is a planning checklist, not a certification that all regulatory or security obligations have been met.Copy checklist

My recommended first five actions

| Action | Owner | Timeframe |
| --- | --- | --- |
| Create a one-page ShiftGuard website and paid pilot offer | Product and frontend founders | Week 1 |
| Create a CRM using the 45 researched prospects | Sales/discovery founder | Week 1 |
| Build a synthetic-data reconciliation demonstration | Engineering team | Weeks 1–2 |
| Interview providers and specialist bookkeepers | All founders, coordinated | Weeks 1–3 |
| Obtain five priced pilot commitments before expanding the build | Product and sales founders | Target weeks 4–8 |

### What I would build first
If this were my product and I had your six-person technical team, I would build these seven capabilities first:
1. Secure, configurable CSV import.
2. A canonical shift and timesheet data model.
3. Deterministic reconciliation rules.
4. An excellent exception review queue.
5. Explainable payroll readiness and evidence reports.
6. Auditable approval and CSV export.
7. A guided paid-pilot onboarding workflow.

I would initially avoid making the following major investments:
- Full rostering software.
- A comprehensive SCHADS payroll engine.
- Autonomous AI agents.
- Large-scale RAG infrastructure.
- Automatic regulatory reporting.
- Direct NDIS claim submission.
- Aged-care-specific functionality.
- Family and participant portals.
- Complex enterprise architecture.

Those capabilities can be developed later if the market demonstrates a genuine need.

### Research limitations and outstanding decisions
This strategy incorporates live research covering government guidance, market statistics, competitors, customer reviews, publicly listed prospects and prospective partners. Nevertheless:
- No primary customer interviews have yet been conducted.
- No prospect has been contacted or confirmed as willing to participate.
- The 45 prospects are publicly sourced leads, not verified purchasing opportunities.
- Competitor features have been researched from published material, not comprehensive hands-on product testing.
- Proposed prices, conversion targets, development timelines and cost assumptions require validation.
- Award and incident rules require specialist review before production use.
- ShiftGuard's brand name, trademark availability and domain availability have not been checked.
- The screen designs are illustrative product concepts.
- The proposed add-on positioning and narrower MVP are deliberate changes I recommend to your original specification.

The biggest mistake would be spending months building a technically impressive NDIS platform only to find that providers already have adequate solutions or are unwilling to pay for an additional system.

The best next milestone is not a finished mobile application or a scalable infrastructure deployment. It is five providers paying to solve the same recurring, measurable operational problem.

Once that is established, your preferred technical stack and six-person team provide a strong basis for building ShiftGuard into a sustainable, scalable business.
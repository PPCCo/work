# CleanVerify — Product Discovery, Requirements & Go-to-Market Strategy
This document contains the product discovery for CleanVerify using your proposed concept as the starting point, conducting live market and competitor research, and developing a revised product vision, detailed requirements, technical architecture, commercial strategy and paid pilot programme.

My recommendation is to pursue CleanVerify, but with a more focused competitive positioning and an evidence-driven approach to development.

## 1. Complete deliverables

- **Product Discovery & Requirements Document** [`3-product-discovery.md`] - covering Mermaid diagrams, product requirements, architecture, security, discovery interviews, roadmap, pricing, marketing and sales strategy.
- **Customer-Facing Pilot Brochure** [`cleanverify-pilot-overview.pdf`] - Professionally designed PDF explaining the product, proposed workflow, pilot inclusions and price.
- **Sample Weekly Cleaning QA Report** [`cleanverify-sample-qa-report.pdf`] - An illustrative report demonstrating what cleaning contractors could provide to their clients.

## 2. Executive product recommendation

| Assessment area | Evaluation |
| --- | --- |
| Underlying business problem | Strong evidence |
| Technical feasibility | High |
| Competitive differentiation | Needs validation |
| MVP feasibility | High |
| Customer acquisition complexity | Medium |
| Recommended initial market | Sydney, Australia |
| Target customer | Commercial cleaners with 8–50 sites |
| Development team | Four developers |
| Estimated MVP development | 8–10 weeks |
| Production hardening | 12–14 weeks in total |

CleanVerify should position itself as:

`A lightweight cleaning quality assurance and client reporting platform that works alongside existing workforce management systems.`

It should not become another all-in-one commercial cleaning management system.

### 2.1 Important findings from competitor research
Several assumptions in the original proposal need revising.

| Proposed differentiator | Research finding |
| --- | --- |
| Per-site pricing | Swept already offers location-based pricing. |
| Unlimited cleaners | Swept already offers unlimited users. |
| Zero-app QR verification | Autonix and SealAudit already provide browser-based QR workflows. |
| Client transparency portal | Several established competitors offer similar portals. |
| Multilingual support | Already available in competing products. |
| QR-based photo evidence | Already offered by multiple competitors. |

Swept currently advertises plans starting at $150 per month for up to 15 locations, with a higher tier featuring client portals starting at $225 per month. 

Autonix advertises a no-app QR, GPS and photographic evidence solution starting at $99 per month. SealAudit also offers browser-based cleaning checklists and exception reporting. 

This does not invalidate CleanVerify. However, these capabilities alone are insufficient as competitive advantages.

CleanVerify needs to demonstrate that it can deliver substantially easier deployment, lower administrative effort, better exception resolution and more useful client-facing reports without requiring customers to replace their existing software.

### 2.2 Evidence supporting the opportunity
The strongest validation comes from actual procurement and contract-management requirements rather than software vendor marketing.

- Edward River Council's cleaning services tender requires inspection protocols, performance monitoring, corrective action procedures, communication and reporting. [edwardriver.nsw.gov.au]
- Western Australian government procurement guidance uses cleaning contracts as an example of agreements requiring both qualitative inspections and quantitative performance reporting. [wa.gov.au]
- A NSW Department of Education cleaning contract includes KPI reporting, inspections, rectification and maintaining accurate site records. [education.nsw.gov.au]
- Jobs and Skills Australia reports that only 38% of commercial cleaners in its 2025 data worked full-time, compared with 69% across all occupations. This supports designing for a predominantly part-time workforce. 

There is a demonstrable business need for quality assurance and reporting. The remaining question is whether customers will pay for a separate, specialised solution.

## 3. Recommended product vision

### Brand direction
![Brand direction](brand-direction.png)

CleanVerify - Make quality visible.

Cleaning quality assurance. Simplified reporting. Stronger client trust.

**Tagline options**:
1. Make quality visible. — Recommended
2. Show the work. Build client trust.
3. Cleaning quality assurance without another workforce app.
4. From completed tasks to confident clients.
5. Make every clean accountable.

### Proposed product workflow

```mermaid
flowchart TD
    A[Define client cleaning scope] --> B[Configure sites and zones]
    B --> C[Generate QR codes]
    C --> D[Cleaner scans QR code]
    D --> E[Complete checklist]
    E --> F{Exception identified?}
    F -->|Yes| G[Supervisor review]
    G --> H[Corrective action]
    H --> I[Verify resolution]
    F -->|No| J[QA evidence record]
    I --> J
    J --> K[Client transparency portal]
    J --> L[Weekly and monthly reports]
    K --> M[Client review and contract renewal]
    L --> M
```

One important product design principle is to distinguish between a cleaner declaring that a task is complete and a supervisor independently verifying the quality of the work.

A QR scan and photograph cannot conclusively prove that an area has been properly cleaned or sanitised.

## 4. Recommended phased product scope

### Phase 1 — MVP
- Site and zone management
- QR code generator
- Recurring cleaning scopes
- Mobile browser-based cleaner checklists
- Offline submission queue
- Photo evidence and exception handling
- Supervisor inspections
- Corrective action management
- Client transparency portal
- Automated reports and notifications
- Site-based subscription management
- Initial multilingual support

### Phase 2 — Revenue protection and expansion
- Additional billable work capture
- Client approval for extra cleaning services
- Public occupant QR feedback
- Supply replenishment requests
- Advanced SLA monitoring
- Workforce management integrations
- Automated translation suggestions
- Photo quality checks
- Advanced reporting

### Phase 3 — Enterprise and international expansion
- Franchise and multi-branch management
- Enterprise SSO and SCIM
- Facility management dashboards
- APIs and webhooks
- White-labelled client portals
- Advanced tender evidence packs
- US market expansion
- Industry-specific inspection templates

The complete document contains 19 identified MVP feature requirements, prioritisation, acceptance criteria, user stories, edge-case handling and deliberate exclusions.

## 5. Recommended business and pricing model

![pricing model](pricing-model.png)

**Starter**: A$129 Per monthUp to 10 sites

- Unlimited cleaners
- Client portals
- QA reporting


**Growth**: A$279 Per monthUp to 30 sites

- Unlimited cleaners
- Client portals
- QA reporting


**Scale**: A$549 Per monthUp to 75 sites

- Unlimited cleaners
- Client portals
- Additional sites A$6/site

Proposed prices exclude GST and remain subject to paid customer validation.

### 5.1 Illustrative 24-month revenue scenarios

| Scenario | Customers | Average monthly revenue/customer | ARR run rate |
| --- | --- | --- | --- |
| Downside | 40 | A$200 | A$96,000 |
| Base planning | 120 | A$240 | A$345,600 |
| Upside | 300 | A$275 | A$990,000 |

These are planning scenarios rather than forecasts. Customer acquisition costs, churn, operating costs, founder effort and market size still need validation.

## 6. Strategy for acquiring the first five paying customers
I recommend a paid, founder-assisted pilot programme rather than a completely free trial.

### Founding customer programme

A$149 + GST

45-day pilot · Up to three commercial sites

- Personalised onboarding and configuration
- Printable QR code sheets
- Cleaning scope and checklist setup
- Two training sessions
- Weekly performance reporting
- End-of-pilot ROI assessment
- No automatic subscription renewal

**Early-adopter incentive**:
- 20% discount for the first six subscription months.
- Pilot fee credited against subsequent subscription fees if they convert within 14 days.
- Direct access to the founding team.
- Opportunity to influence the product roadmap.

## 8. Technical architecture recommendation
I recommend keeping the infrastructure relatively simple, using the technologies your team already knows.

```mermaid
flowchart TD
    A[Cleaner Mobile Browser] --> CF[Cloudflare]
    B[Supervisor and Owner Portal] --> CF
    C[Client Portal] --> CF

    CF --> SK[SvelteKit Web Application]
    SK --> H[Hono API - Northflank]

    H --> PG[(PostgreSQL)]
    H --> R2[(Private Cloudflare R2)]
    H --> AUTH[Managed Authentication]
    H --> ST[Stripe Billing]

    PG --> W[Background Job Worker]
    W --> PDF[PDF Report Generation]
    W --> EM[Transactional Email]
    W --> NT[Alerts and Notifications]
```

| Technology | Recommendation |
| --- | --- |
| SvelteKit | Yes — responsive web application and PWA capabilities |
| React Native + Expo | Defer until browser limitations justify native apps |
| Hono + Northflank | Yes |
| PostgreSQL | Yes — primary database and durable job scheduling |
| Redis | Optional initially |
| Cloudflare R2 | Yes — private photographic evidence storage |
| Stripe Billing | Yes |
| Temporal | Not necessary for the MVP |
| Kafka | Not necessary |
| Microservices | Not necessary initially |
| AI agents | Not necessary for the MVP |
| Embeddings / RAG | Not necessary |
| Automated translation | Selective, with human review |
| AI photographic quality assessment | Phase 2, subject to validation |

The complete requirements document includes the entity relationship diagram, API structure, authentication and authorisation matrix, MFA and step-up requirements, scheduling and retries, offline synchronisation, data pipeline and scaling strategy for large user volumes.

## 9. Recommended immediate priorities
| Priority | Action | Success measure |
| --- | --- | --- |
| 1 | Prepare a demonstration prototype | End-to-end QR-to-client-report demonstration |
| 2 | Interview qualified commercial cleaners | Evidence of recurring, measurable QA problems |
| 3 | Contact priority Sydney prospects | Qualified decision-maker conversations |
| 4 | Acquire five paid pilot commitments | Actual payment or clearly documented conditional paid agreements |
| 5 | Build the constrained MVP | Avoid premature enterprise and workforce features |
| 6 | Measure pilot performance | At least 30% median reduction in administrative reporting time |
| 7 | Convert paid pilots | Target at least three of five to recurring subscriptions |
| 8 | Expand acquisition | Repeatable onboarding and demonstrated customer economics |

**Final assessment**:
CleanVerify has considerable advantages for a four-developer founding team: manageable technical complexity, a recurring B2B problem, relatively accessible business owners, and no immediate requirement for native mobile applications or expensive AI infrastructure.

Its greatest risk is commercial differentiation, not technical feasibility.

I would therefore prioritise acquiring the first five paying customers over building a comprehensive software platform. The product must earn its place alongside existing workforce management tools by demonstrating measurable improvements in quality reporting, exception handling and administrative efficiency.

The research does not establish the actual addressable market size, true customer willingness to pay or achievable contract retention improvements. I have treated those as hypotheses rather than repeating the unverified numbers in the original proposal.

The primary document for your team and AI development agents is:

cleanverify-product-discovery.md

It contains the complete Markdown-based product specification, research sources, Mermaid diagrams, technical recommendations, security requirements, website-generation prompt and commercial execution plan.